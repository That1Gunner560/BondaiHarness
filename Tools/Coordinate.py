"""Shared task claims, handoffs and UpperCamelCase rules. Only reads Git data."""
import argparse
import datetime
import json
from pathlib import Path
import re
import secrets
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
TASK = r'Task[0-9]{12}'
FOLDER = 'Collaboration/Tasks/'
SPECIAL = {'.gitignore', '.gitattributes', '.github/pull_request_template.md',
           '.github/workflows/Governance.yml', 'Sources/Owner/2026-12-26-infrastructure.txt'}
ORIGINALS = {'Bonsai-G0-Probe.zip', 'Bonsai-G2-Lab.html', 'Bonsai-G2-Playbook.html',
             'Bonsai-Research-Kit.zip', 'Bonsai-Research.pdf', 'Bonsai-Subscription-Design.md',
             'Harness-Bench-v1.zip', 'Harness-Blueprint.md', 'Harness-Conversation.md',
             'Harness-Documentation.zip', 'Harness-Implementation.md', 'Harness-Reference-Kit.zip',
             'Harness-Summary.md'}
SPECIAL.update('Sources/Archive/' + name for name in ORIGINALS)
SHARED = {'Sources/Registry.json', 'Governance/Decisions.json', 'Governance/Changes.json',
          'Approved.json', 'Approved.md', 'ChangeLog.md', 'Sources/README.md'}
DETAILS = ('Completed', 'Rationale', 'Assumptions', 'Checks', 'Risks', 'NextStep', 'References')


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def names(paths):
    seen = {}
    for path in paths:
        check(isinstance(path, str) and path, 'empty path')
        parts = path.split('/')
        for index, part in enumerate(parts):
            prefix = '/'.join(parts[:index+1])
            check(seen.setdefault(prefix.lower(), prefix) == prefix, f'case collision {prefix}')
            if path in SPECIAL:
                continue
            rule = r'[A-Z][A-Za-z0-9]*' + (r'(?:\.[a-z0-9]+)?' if index == len(parts)-1 else '')
            check(re.fullmatch(rule, part), f'UpperCamelCase required: {path}')
            check(not re.fullmatch(r'CON|NUL|PRN|AUX|COM[1-9]|LPT[1-9]', part.split('.')[0], re.I),
                  f'nonportable path {path}')


def line(value):
    return isinstance(value, str) and value.strip() and value.isprintable()


def validate(record, ready=False):
    fields = {'TaskId','Contributor','Agent','BaseCommit','Updated','Status','Scope',
              'Paths','DependsOn','Blockers','Handoff'}
    if isinstance(record, dict) and 'ContributorId' in record:
        fields.add('ContributorId')
        check(re.fullmatch('[1-9][0-9]*',record['ContributorId']), 'invalid contributor ID')
    check(isinstance(record, dict) and set(record) == fields, 'invalid task fields')
    key = record['TaskId']
    check(re.fullmatch(TASK, key), 'bad task ID')
    for field in ('Contributor','Agent','Scope'):
        check(line(record[field]), f'{key} missing {field}')
    check(re.fullmatch('[0-9a-f]{40}', record['BaseCommit']), f'{key} needs starting SHA')
    datetime.date.fromisoformat(record['Updated'])
    check(record['Status'] in ('Claimed','Active','Blocked','Review'), f'{key} invalid status')
    for field in ('Paths','DependsOn','Blockers'):
        items = record[field]
        check(isinstance(items, list) and all(line(p) for p in items)
              and len(set(items)) == len(items), f'{key} invalid {field}')
    check(record['Paths'] and all(p not in SHARED and not p.startswith(FOLDER)
                                  for p in record['Paths']), f'{key} needs exclusive paths')
    names(record['Paths'])
    check(all(re.fullmatch(TASK, d) and d != key for d in record['DependsOn']), 'bad dependency')
    check((record['Status'] == 'Blocked') == bool(record['Blockers']), 'inconsistent blockers')
    details = record['Handoff']
    check(isinstance(details, dict) and set(details) == set(DETAILS), 'bad handoff shape')
    if ready or record['Status'] == 'Review':
        check(record['Status'] == 'Review' and all(line(details[k]) for k in DETAILS),
              f'{key} needs review status and complete handoff')


def collisions(rows):
    held = {}
    for row in rows:
        validate(row)
        for p in row['Paths']:
            old = held.setdefault(p.casefold(), row['TaskId'])
            check(old == row['TaskId'], f'overlap on {p} between {old} and {row["TaskId"]}')


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True).strip()


def board(focus=None):
    # Never execute code from another branch. Read only its one expected JSON claim.
    base = 'refs/remotes/origin/main'
    git('rev-parse', '--verify', base)
    merged = set(git('ls-tree','-r','--name-only',base,'--',FOLDER).splitlines())
    rows = []
    for ref in git('for-each-ref','--format=%(refname)','refs/remotes/origin/Task*').splitlines():
        key = ref.rsplit('/', 1)[1]
        check(re.fullmatch(TASK, key), f'unrecognized task branch {ref}')
        path = FOLDER + key + '.json'
        if path in merged:
            continue
        row = json.loads(git('show', ref+':'+path))
        validate(row)
        check(row['TaskId'] == key, 'task and branch disagree')
        rows.append(row)
        print(key, row['Status'], row['Contributor'], row['Agent'], row['Updated'],
              row['Scope'], *row['Paths'], 'Dependencies', row['DependsOn'], 'Blockers', row['Blockers'])
    if not rows:
        print('No open Task branches in fetched origin refs.')
    if focus is None:
        collisions(rows)
    else:
        validate(focus)
        for row in rows:
            if row['TaskId'] != focus['TaskId']:
                collisions([focus, row])
    return rows


def start(args):
    rows = board()
    base = git('rev-parse', 'refs/remotes/origin/main')
    check(not git('status','--porcelain') and git('rev-parse','HEAD') == base,
          'start from clean, freshly fetched main')
    if __package__:
        from . import Team
    else:
        import Team
    uid, login = Team.account()
    check(not args.contributor or args.contributor.lower() == login.lower(),
          'requested contributor does not match the connected account')
    key = 'Task' + f'{secrets.randbelow(10**12):012d}'
    claim = dict(TaskId=key, Contributor=login, ContributorId=uid, Agent=args.agent, BaseCommit=base,
                 Updated=str(datetime.datetime.now(datetime.timezone.utc).date()), Status='Claimed',
                 Scope=args.scope, Paths=args.paths, DependsOn=args.depends, Blockers=[],
                 Handoff=dict.fromkeys(DETAILS, ''))
    collisions(rows + [claim])
    path = ROOT/(FOLDER + key + '.json')
    check(not path.exists() and key not in {r['TaskId'] for r in rows}, 'retry with fresh ID')
    git('switch','-c',key)
    path.parent.mkdir(exist_ok=True, parents=True)
    with path.open('x', encoding='utf8', newline='\n') as stream:
        stream.write(json.dumps(claim, indent=2, ensure_ascii=False)+'\n')
    print('Local claim only. Review, commit just this file and push before editing:', path.relative_to(ROOT))
    print('First change ID', 'C'+key[4:]+'N01')


def is_task(path):
    return re.fullmatch(FOLDER + TASK + r'\.json', path) is not None


def deliveries(files, changes, catalog, rulings, root, parse):
    """Check merged receipts in ledger order. A completed task has one final change."""
    receipts = {p for p in files if is_task(p)}
    finished = set()
    for key, entry in changes.items():
        if key in {'C001', 'C002'}:
            continue
        check(re.fullmatch(r'C[0-9]{12}N01', key), f'change needs a task ID: {key}')
        serial = key[1:13]
        name = 'Task' + serial
        path = FOLDER + name + '.json'
        check(path in receipts and path in entry['files'], f'missing receipt for {name}')
        row = parse((root/path).read_bytes())
        validate(row, ready=True)
        check(row['TaskId'] == name, f'mismatched receipt {path}')
        check(set(row['DependsOn']) <= finished, f'unmerged dependency for {name}')
        writes = set(entry['files']) - {path}
        check(not any(is_task(p) for p in writes), 'cannot rewrite another handoff')
        for source in entry['sources']:
            if source.startswith('S'+serial+'N') and catalog[source]['kind'] != 'external':
                writes.add(catalog[source]['path'])
        check(writes <= set(row['Paths']), f'unclaimed changes: {sorted(writes-set(row["Paths"]))}')
        if key != 'C645092098413N01':
            a = entry.get('Attribution', {})
            check(row.get('ContributorId') and
                  (row['ContributorId'], row['Contributor'], row['Agent']) ==
                  (a.get('ContributorId'), a.get('Username'), a.get('Agent')),
                  'attribution must match task ID, login and agent')
        finished.add(name)
    check(len(receipts) == len(finished), 'orphan task receipt')
    for records, prefix, limit, field in ((catalog,'S',21,'sources'), (rulings,'D',8,'decisions')):
        for key in records:
            if key in {f'{prefix}{i:03}' for i in range(1,limit+1)}:
                continue
            check(re.fullmatch(prefix+r'[0-9]{12}N[0-9]{2,}', key), f'unscoped ID {key}')
            change = 'C' + key[1:13] + 'N01'
            check(change in changes and key in changes[change][field], f'wrong task for {key}')


def review(branch, additions):
    check(re.fullmatch(TASK, branch) and
          [row['id'] for row in additions[2]] == ['C'+branch[4:]+'N01'],
          'PR must deliver one change matching its Task branch')
    for group in additions[:2]:
        check(all(r['id'][1:].startswith(branch[4:]+'N') for r in group),
              'PR includes IDs from another task')


def preflight(branch):
    check(re.fullmatch(TASK, branch), 'invalid task branch')
    row = json.loads((ROOT/(FOLDER+branch+'.json')).read_bytes())
    check(row['TaskId'] == branch, 'branch and receipt disagree')
    board(row)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest='action', required=True)
    commands.add_parser('Board')
    commands.add_parser('Check').add_argument('branch')
    new = commands.add_parser('Start')
    new.add_argument('--contributor', help='optional expected login, checked against gh api user')
    for arg in ('agent','scope'):
        new.add_argument('--'+arg, required=True)
    new.add_argument('--depends', action='append', default=[])
    new.add_argument('paths', nargs='+')
    args = cli.parse_args()
    try:
        if args.action == 'Check':
            preflight(args.branch)
        elif args.action == 'Start':
            start(args)
        else:
            board()
    except (ValueError, OSError, KeyError, TypeError, subprocess.CalledProcessError) as error:
        sys.exit(f'Coordination failed: {error}')
