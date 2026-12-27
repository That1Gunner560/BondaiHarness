"""Bonsai account discovery, shared notice receipts and contribution queries."""
import argparse
import base64
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
REPO = 'That1Gunner560/BondaiHarness'
REPOSITORY_ID = '1512867277'
OWNER = '246554485'
BRANCH = 'Notifications'
LEGACY = {'C001', 'C002', 'C645092098413N01'}
ATTR_FIELDS = ('ContributorId', 'Username', 'Agent', 'ChangeType', 'Generation', 'System')


def check(value, message):
    if not value:
        raise ValueError(message)


def identity(uid, login):
    check(isinstance(uid, str) and re.fullmatch('[1-9][0-9]*', uid), 'invalid numeric GitHub ID')
    check(isinstance(login, str) and re.fullmatch('[A-Za-z0-9][A-Za-z0-9-]{0,38}', login),
          'invalid GitHub login')
    return uid, login


def request_provenance(row):
    """Optional request metadata. Missing is unrecorded; never infer from attribution."""
    if 'requestProvenance' not in row:
        return None
    value = row['requestProvenance']
    check(isinstance(value, dict) and set(value) ==
          {'requesterId', 'requesterUsername', 'evidenceSource'},
          'invalid request provenance')
    identity(value['requesterId'], value['requesterUsername'])
    check(isinstance(value['evidenceSource'], str) and
          re.fullmatch(r'S[0-9]{12}N[0-9]{2,}', value['evidenceSource']),
          'request provenance needs a scoped evidence source')
    return value


def request_evidence(row):
    """Validate the declared identity and public evidence locator, not its remote author."""
    if 'requestEvidence' not in row:
        return None
    value = row['requestEvidence']
    check(isinstance(value, dict) and set(value) ==
          {'requesterId', 'requesterUsername', 'origin'},
          'invalid request evidence')
    identity(value['requesterId'], value['requesterUsername'])
    check(row.get('kind') == 'reference' and isinstance(value['origin'], str)
          and value['origin'] == row.get('origin') and
          re.fullmatch(r'https://github\.com/That1Gunner560/BondaiHarness/(?:issues|pull)/[1-9][0-9]*#issuecomment-[1-9][0-9]*', value['origin']),
          'request evidence needs a pinned public issue/PR comment reference')
    return value


def validate_registry(config):
    check(config['RepositoryId'] == REPOSITORY_ID and config['EnrollmentBranch'] == BRANCH
          and config['DefaultRole'] == 'Contributor', 'wrong registry or default role')
    check(set(config['HistoricalChanges']) == LEGACY and all(re.fullmatch('[0-9a-f]{40}', v)
          for v in config['HistoricalChanges'].values()), 'invalid legacy commit mapping')
    roles = config['Roles']
    check(roles['Contributor'] == dict(CanPropose=True, CanImplement=False, CanApprove=False,
                                      CanRelease=False), 'default enrollment must remain limited')
    check(roles['Owner'] == dict.fromkeys(roles['Contributor'], True), 'invalid owner role')
    seen = set()
    for member in config['Members']:
        uid, _ = identity(member['ContributorId'], member['Username'])
        check(uid not in seen and member['Role'] == ('Owner' if uid == OWNER else 'Contributor'),
              'duplicate ID or unauthorized role')
        seen.add(uid)
    check(OWNER in seen, 'missing owner')


def attribution(row, config):
    if row['id'] in LEGACY:
        check('Attribution' not in row, 'legacy metadata belongs in the registry')
        return dict(ContributorId=OWNER, Username='That1Gunner560',
                    Agent='Codex' if row['id'].endswith('N01') else 'Unrecorded',
                    ChangeType='Governance', Generation='Shared', System='Governance',
                    Commit=config['HistoricalChanges'][row['id']])
    a = row.get('Attribution')
    check(isinstance(a, dict) and set(a) == set(ATTR_FIELDS), 'missing or invalid Attribution')
    identity(a['ContributorId'], a['Username'])
    check(all(isinstance(v, str) and v.strip() and v.isprintable() and len(v) <= 100
              for v in a.values()), 'invalid attribution value')
    for field in ('ChangeType','Generation','System'):
        rule = r'[A-Z][A-Za-z0-9]*' if row['id'] == 'C575724158200N01' else r'[a-z][A-Za-z0-9]*'
        check(re.fullmatch(rule, a[field]), 'use LCC for '+field)
    return a


def verify_submitter(row, uid, login):
    a = row['Attribution']
    check((uid, login.casefold()) == (a['ContributorId'], a['Username'].casefold()),
          'PR account differs from the submitted attribution')
    if 'governance/contributors.json' in row['files']:
        check(uid == OWNER, 'owner submission required for authority changes')


def history(rows, config, filters):
    validate_registry(config)
    result = []
    for row in reversed(rows):
        a = attribution(row, config)
        request = request_provenance(row)
        requester = filters.get('requesterId')
        matches_request = not requester or (request is not None and request['requesterId'] == requester)
        if matches_request and all(not v or a[k].casefold() == v.casefold()
                                   for k,v in filters.items() if k != 'requesterId'):
            result.append(dict(ChangeId=row['id'], Date=row['date'], **a, Summary=row['summary'],
                               AuthorityId=OWNER, Decisions=row['decisions'], Verification=row['verification'],
                               requestProvenance=request))
    return result


class Conflict(Exception):
    pass


def api(path, data=None, missing=False):
    cmd = ['gh','api','--hostname','github.com',path]
    if data is not None:
        cmd += ['--method','PUT','--input','-']
    result = subprocess.run(cmd, input=None if data is None else json.dumps(data),
                            capture_output=True, text=True, timeout=30)
    if result.returncode:
        if missing and 'HTTP 404' in result.stderr:
            return None
        if data and any(code in result.stderr for code in ('HTTP 409','HTTP 422')):
            raise Conflict()
        raise ValueError('GitHub request failed. Recheck access and remote state before retrying.')
    return json.loads(result.stdout)


def account():
    user = api('user')
    check(user.get('type') == 'User', 'use a personal GitHub account')
    return identity(str(user['id']),user['login'])


def contents(path, ref, missing=False):
    blob = api(f'repos/{REPO}/contents/{path}?ref={quote(ref, safe="")}', missing=missing)
    if blob is None:
        return None, None
    check(blob['encoding'] == 'base64' and blob['type'] == 'file', 'expected a file')
    return json.loads(base64.b64decode(blob['content'])), blob['sha']


def receipt_path(uid):
    check(re.fullmatch('[1-9][0-9]*', uid), 'invalid account')
    return f'contributors/user{uid}.json'


def validate_receipt(row, uid):
    check(set(row) == {'ContributorId','Username','Delivered','Acknowledged'}
          and row['ContributorId'] == uid, 'wrong receipt identity or unexpected fields')
    identity(uid, row['Username'])
    for field in ('Delivered','Acknowledged'):
        check(isinstance(row[field],dict), 'invalid receipt map')
        for key, stamp in row[field].items():
            check(re.fullmatch(r'C[0-9]{12}N01',key) and
                  datetime.fromisoformat(stamp).tzinfo is not None, 'invalid receipt')
    check(set(row['Acknowledged']) <= set(row['Delivered']), 'acknowledgment precedes delivery')


def read_receipt(uid, login, ref=BRANCH):
    row, sha = contents(receipt_path(uid), ref, missing=True)
    if row is None:
        row = dict(ContributorId=uid, Username=login, Delivered={}, Acknowledged={})
    validate_receipt(row, uid)
    return row, sha


def sync(uid, login, feed, mode, ids, writable):
    """Re-read after conflicts. An idempotent retry never drops another session's receipt."""
    identity(uid, login)
    check(mode in ('Check','Delivered','Acknowledged'), 'not an approval channel')
    check((mode == 'Check') == (not ids) and len(set(ids)) == len(ids) and set(ids) <= feed.keys(),
          'specify only distinct, published notices for this operation')
    check(writable or mode == 'Check', 'read-only access. Use the private fallback.')
    path = receipt_path(uid)
    for attempt in range(4):
        row, sha = read_receipt(uid,login)
        dirty = not sha or row['Username'] != login
        row['Username'] = login
        if mode == 'Acknowledged':
            check(set(ids) <= row['Delivered'].keys(), 'deliver before acknowledging')
        for key in ids:
            if key not in row[mode]:
                row[mode][key] = datetime.now(timezone.utc).isoformat(timespec='seconds')
                dirty = True
        if dirty and writable:
            check(account() == (uid, login), 'GitHub account changed')
            data = dict(branch=BRANCH, message=f'{mode} · GitHub account {uid}',
                        content=base64.b64encode((json.dumps(row,indent=2)+'\n').encode()).decode())
            if sha:
                data['sha'] = sha
            try:
                api(f'repos/{REPO}/contents/{path}',data=data)
            except Conflict:
                continue
            row, sha = read_receipt(uid,login)
            check(sha and row['Username'] == login and (not ids or set(ids) <= row[mode].keys()), 'verify receipt on GitHub')
        return row
    raise ValueError('Concurrent edits persisted. No forced write. Refresh and verify.')


def status(row, feed):
    return dict(ContributorId=row['ContributorId'], Username=row['Username'],
                Unseen=[key for key in feed if key not in row['Delivered']],
                Delivered=list(row['Delivered']), Acknowledged=list(row['Acknowledged']))


def remote(args):
    uid, login = account()
    if args.command in ('Delivered','Acknowledged'):
        check(uid == args.expected, 'account changed since the briefing')
    repo = api('repos/'+REPO)
    check(str(repo['id']) == REPOSITORY_ID, 'wrong repository')
    rev = api('repos/'+REPO+'/commits/main')['sha']
    rows,_ = contents('governance/changes.json',rev)
    config,_ = contents('governance/contributors.json',rev)
    validate_registry(config)
    feed = {r['id']:r['Notice'] for r in rows if 'Notice' in r}
    snapshot = api('repos/'+REPO+'/commits/'+BRANCH)['sha']
    if args.command == 'Status':
        directory = api(f'repos/{REPO}/contents/contributors?ref={snapshot}')
        results = []
        for item in directory:
            match = re.fullmatch(r'user([1-9][0-9]*)\.json', item['name'])
            if match:
                row,_ = contents(receipt_path(match[1]),snapshot)
                validate_receipt(row, match[1])
                results.append(status(row, feed))
        return dict(MainCommit=rev, NotificationsCommit=snapshot, Registered=results)
    writable = bool(repo.get('permissions',{}).get('push')) and not args.read_only
    if not writable:
        check(args.command != 'Acknowledged', 'shared acknowledgment needs write access')
        row = sync(uid, login, feed, 'Check', [], False)
        folder = Path.home()/'.bonsai'/REPOSITORY_ID/('User'+uid)
        check(all(re.fullmatch(r'C[0-9]{12}N01', k) for k in feed), 'invalid notice ID')
        if args.command == 'Delivered':
            check(set(args.ids) <= feed.keys(), 'unknown notice')
            folder.mkdir(mode=0o700,parents=True,exist_ok=True)
            for key in args.ids:
                (folder/key).touch(mode=0o600, exist_ok=True)
    else:
        row = sync(uid, login, feed, args.command, args.ids, writable)
    role = next((m['Role'] for m in config['Members'] if m['ContributorId']==uid),config['DefaultRole'])
    result = status(row, feed)
    if not writable:
        result['PrivateDeliveries'] = [k for k in feed if (folder/k).is_file()]
        result['Unseen'] = [k for k in result['Unseen'] if k not in result['PrivateDeliveries']]
    result.update(MainCommit=rev, Role=role, SharedWrites=writable,
                  Notices=[dict(ChangeId=k,**feed[k]) for k in result['Unseen']])
    return result


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cmd = cli.add_subparsers(dest='command', required=True)
    cmd.add_parser('Status')
    for action in ('Check','Delivered','Acknowledged'):
        sub = cmd.add_parser(action)
        sub.set_defaults(ids=[], read_only=False)
        if action != 'Acknowledged':
            sub.add_argument('--read-only', action='store_true')
        if action != 'Check':
            sub.add_argument('--expected',required=True)
            sub.add_argument('ids',nargs='+')
    hist = cmd.add_parser('History')
    for key in ATTR_FIELDS:
        hist.add_argument('--'+key)
    hist.add_argument('--requesterId')
    args = cli.parse_args()
    try:
        if args.command == 'History':
            result = history(json.loads((ROOT/'governance/changes.json').read_bytes()),
                             json.loads((ROOT/'governance/contributors.json').read_bytes()),
                             {k:getattr(args,k) for k in (*ATTR_FIELDS, 'requesterId')})
        else:
            result = remote(args)
        print(json.dumps(result,indent=2,ensure_ascii=False))
    except (ValueError, TypeError, KeyError, OSError, subprocess.SubprocessError) as error:
        sys.exit(f'Team check failed: {error}')
