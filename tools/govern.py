"""Check the Bonsai records, build views and compare immutable history to Git."""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

if __package__:
    from . import coordinate, team
else:
    import coordinate, team

ROOT = Path(__file__).resolve().parents[1]
LEGACY = ('Sources/Registry.json', 'Governance/Decisions.json', 'Governance/Changes.json')
LEDGERS = ('sources/registry.json', 'governance/decisions.json', 'governance/changes.json')
MOVES = coordinate.MOVES
VIEWS = ('approved.json', 'approved.md', 'changeLog.md', 'sources/README.md')
RESERVED = set(LEDGERS + VIEWS)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), 'duplicate JSON key')
    return obj


def parse(data):
    return json.loads(data, object_pairs_hook=unique)


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def file_hash(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()


def line(value):
    return type(value) is str and bool(value.strip()) and len(value.splitlines()) == 1


def fieldset(row, keys):
    require(type(row) is dict and set(row) == set(keys.split()), f'expected fields {keys}')


def paths(values, inventory=None):
    for p in values:
        require(line(p) and not p.startswith(('/', '-')) and '\\' not in p
                and not set(p.split('/')) & {'', '.', '..', '.git'} and ':' not in p,
                f'unsafe path {p}')
        if inventory is not None:
            require(p in inventory, f'missing {p}')


def ids(items, prefix):
    result = {}
    require(type(items) is list, 'ledger must be an array')
    for item in items:
        key = item['id']
        require(re.fullmatch(prefix + r'(?:[0-9]{3,}|[0-9]{12}N[0-9]{2,})', key) and key not in result,
                f'invalid or duplicate ID {key}')
        if prefix != 'S':
            require(datetime.date.fromisoformat(item['date']).isoformat() == item['date'],
                    f'invalid date {key}')
        result[key] = item
    return result


def refs(values, allowed, context, empty=False):
    require(type(values) is list and (values or empty) and len(set(values)) == len(values)
            and set(values) <= set(allowed), f'invalid references in {context}: {values}')


def inventory():
    files = set(git('ls-files', '-z', '--cached', '--others', '--exclude-standard')
                .decode().rstrip('\0').split('\0')) - {''}
    files = {p for p in files if (ROOT/p).exists() or (ROOT/p).is_symlink()}
    paths(files)
    coordinate.names(files)
    for p in files:
        require((ROOT/p).is_file() and (ROOT/p).resolve() == ROOT/p, f'unsupported file {p}')
    return files


LEGACY_SOURCES = {f'S{i:03}' for i in range(1,22)} | {
    'S645092098413N01', 'S575724158200N01', 'S575724158200N02'}
LEGACY_DECISIONS = {f'D{i:03}' for i in range(1,9)} | {
    'D645092098413N01', 'D645092098413N02', 'D575724158200N01',
    'D575724158200N02', 'D575724158200N03'}


def sources(rows, files):
    local = set()
    for key, row in rows.items():
        fieldset(row, 'id kind title path origin sha256' + (' requestEvidence' if 'requestEvidence' in row else ''))
        team.request_evidence(row)
        require(line(row['title']) and line(row['origin']), f'missing source detail {key}')
        path, kind = row['path'], row['kind']
        if kind == 'external':
            require(path.startswith('https://') and row['sha256'] is None, f'bad URL {key}')
            continue
        paths([path], files)
        require(kind in ('owner', 'reference', 'recommendation') and path.startswith('sources/')
                and path not in local | RESERVED, f'bad source path {path}')
        require(row['sha256'] == file_hash(path), f'source digest mismatch {key}')
        local.add(path)
    require(local == {p for p in files - RESERVED if p.startswith('sources/')},
            'unregistered source')
    return local


def decisions(rows, catalog, files):
    active, superseded = {}, {}
    for key, row in rows.items():
        fieldset(row, 'id date area permission action title requirement evidence replaces required_files checks')
        require(row['area'] in ('governance', 'product') and line(row['title'])
                and line(row['requirement']), f'invalid scope {key}')
        require(row['permission'] in ('design','implementation'), f'invalid permission {key}')
        action = row['action']
        if row['permission'] == 'implementation' and action != 'retire':
            require(row['required_files'] and row['checks'], f'missing obligations {key}')
        require(action in ('adopt', 'replace', 'retire'), f'invalid action {key}')
        refs(row['replaces'], active, key, empty=action == 'adopt')
        require((action == 'adopt') == (not row['replaces']), f'bad predecessor {key}')
        for old in row['replaces']:
            require(active[old]['area'] == row['area'], f'wrong scope {key}')
            del active[old]
            superseded[old] = key
        kinds = set()
        for e in row['evidence']:
            fieldset(e, 'source quote')
            src = catalog[e['source']]
            require(src['kind'] in ('owner', 'recommendation') and line(e['quote'])
                    and e['quote'] in (ROOT/src['path']).read_text(encoding='utf-8'),
                    f'unverified excerpt {key}')
            kinds.add(src['kind'])
        require('owner' in kinds, f'no owner evidence {key}')
        for field in ('required_files', 'checks'):
            values = row[field]
            require(type(values) is list and len(set(values)) == len(values), f'bad {field} {key}')
            paths(values)
        if action != 'retire':
            active[key] = row
        else:
            require(not row['required_files'] and not row['checks'], f'retired scope {key}')
    for key, row in active.items():
        paths(row['required_files'] + row['checks'], files - RESERVED)
    return active, superseded


CONVENTIONS = {'AGENTS.md', 'contributorGuide.md', 'docs/naming.md', 'docs/protocol.md',
               'collaboration/workflow.md', 'collaboration/taskRegister.md',
               'governance/contributors.json', 'docs/teamUpdates.md', 'docs/researchProtocol.md',
               'governance/researchPolicy.json'}


def validate_notice(row):
    if 'Notice' in row:
        notice = row['Notice']
        fieldset(notice, 'WhatChanged Why Action')
        require(all(line(value) and value.isprintable() for value in notice.values()),
                f"incomplete team notice {row['id']}")
    elif row['id'] not in ('C001', 'C002'):
        require(not CONVENTIONS.intersection(row['files']), 'convention edit needs a Notice')


def notices(login, delivered=None):
    """Read only the fetched main ledger. Never acknowledge a notice implicitly."""
    require(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9-]{0,38}', login), 'invalid GitHub login')
    rev = git('rev-parse', '--verify', 'refs/remotes/origin/main^{commit}').decode().strip()
    rows = ids(parse(git('show', rev+':'+LEDGERS[2])), 'C')
    feed = {}
    for key, row in rows.items():
        validate_notice(row)
        if 'Notice' in row:
            feed[key] = row['Notice']
    folder = Path.home()/'.bonsai'/'1512867277'/login.lower()
    if delivered is not None:
        refs(delivered, feed, 'delivered notices')
        folder.mkdir(mode=0o700, parents=True, exist_ok=True)
        for key in delivered:
            (folder/key).touch(mode=0o600, exist_ok=True)
        return 'Recorded delivery for '+login+' · '+', '.join(delivered)
    pending = [dict(ChangeId=key, **notice) for key, notice in feed.items()
               if not (folder/key).is_file()]
    return json.dumps(dict(MainCommit=rev, Unseen=pending), ensure_ascii=False, indent=2)


def check_changes(rows, catalog, rulings, active, files, local):
    tracked, linked, cited = {}, set(), set()
    for key, row in rows.items():
        fieldset(row, 'id date summary decisions sources verification files' +
                 (' Notice' if 'Notice' in row else '') +
                 ('' if key in team.LEGACY else ' Attribution') +
                 (' requestProvenance' if 'requestProvenance' in row else ''))
        require(key not in team.LEGACY or 'requestProvenance' not in row, 'legacy requester must stay unrecorded')
        team.request_provenance(row)
        validate_notice(row)
        require(line(row['summary']) and line(row['verification']), f'incomplete change {key}')
        refs(row['decisions'], rulings, key)
        refs(row['sources'], catalog, key, empty=True)
        linked.update(row['decisions'])
        cited.update(row['sources'])
        require(type(row['files']) is dict, f'bad file map {key}')
        paths(row['files'])
        for p, digest in row['files'].items():
            require(p not in RESERVED and not p.startswith('sources/'), f'reserved path {p}')
            if digest is None:
                require(p in tracked, f'unknown removal {p}')
                del tracked[p]
            else:
                require(re.fullmatch('[0-9a-f]{64}', digest), f'bad digest {p}')
                tracked[p] = (digest, row['decisions'])
        if key == 'C575724158200N01':
            # Apply the path migration after replaying the complete earlier history.
            moved = {MOVES.get(p,p): value for p,value in tracked.items()}
            require(len(moved) == len(tracked), 'ambiguous migrated path')
            tracked = moved
    require(linked == set(rulings) and cited == set(catalog), 'unlogged decision or source')
    actual = files - RESERVED - local
    require(actual == set(tracked), f'unaccounted or missing files {sorted(actual ^ set(tracked))}')
    for p, (digest, owners) in tracked.items():
        require(file_hash(p) == digest, f'unrecorded edit {p}')
        if not (p.endswith('.md') and ('/' not in p or p.startswith(('docs/', '.github/', 'governance/', 'collaboration/')))
                or p in {'.gitattributes','.gitignore','tools/govern.py','tests/testGovern.py','tools/coordinate.py','tests/testCoordinate.py',
                         '.github/workflows/governance.yml','tools/team.py','tests/testTeam.py',
                         'governance/contributors.json','governance/researchPolicy.json'} or coordinate.is_task(p)):
            require(any(d['area'] == 'product' and d['permission'] == 'implementation'
                        and p in d['required_files'] + d['checks'] for d in active.values()),
                    f'no approved product coverage for {p}')
            require(any(rulings[i]['area'] == 'product' and rulings[i]['permission'] == 'implementation'
                        and p in rulings[i]['required_files'] + rulings[i]['checks'] for i in owners),
                    f'product change lacks decision {p}')
    return tracked


def compare(base, records):
    rev = base
    previous = set(git('ls-tree', '-r', '--name-only', rev).decode().splitlines())
    names = LEGACY if set(LEGACY) <= previous else LEDGERS
    if not previous.intersection(names):
        require(rev == 'c8d64e36324fc91a11817f010d3d7369db9fe510', 'unrecognized pre-governance base')
        return
    additions = []
    for name, rows in zip(names, records):
        old = parse(git('show', rev+':'+name))
        require(rows[:len(old)] == old, f'history changed in {name}')
        additions.append(rows[len(old):])
    for group, field in zip(additions[:2], ('sources', 'decisions')):
        new = {r['id'] for r in group}
        logged = {i for c in additions[2] for i in c[field]}
        require(new <= logged, f'unlogged new {field}')
    return additions


def validate_research_policy(policy, registry):
    """Verify the shared configuration; individual session limits require human instructions."""
    fieldset(policy, 'schemaVersion ownerContributorId defaultProfile profiles '
                     'deepProfileRequiresContributorOptIn checkResearchQueueOnEveryRepoInteraction leadIssuePrefix '
                     'deepAutoApproveAdditionalResearchRequests deepAutoApprovalContributorId')
    owners = [m['ContributorId'] for m in registry['Members'] if m['Role'] == 'Owner']
    require(type(policy['schemaVersion']) is int and policy['schemaVersion'] == 3
            and policy['ownerContributorId'] in owners and policy['defaultProfile'] == 'none',
            'invalid research policy identity or default')
    require(policy['deepProfileRequiresContributorOptIn'] is True
            and policy['checkResearchQueueOnEveryRepoInteraction'] is False
            and policy['leadIssuePrefix'] == '[researchLead]', 'invalid research intake policy')
    delegate = policy['deepAutoApprovalContributorId']
    require(type(policy['deepAutoApproveAdditionalResearchRequests']) is bool,
            'additional research auto-approval must be a boolean')
    require(policy['deepAutoApproveAdditionalResearchRequests'] is False,
            'automatic research allocation approval disabled')
    require(isinstance(delegate, str) and re.fullmatch('[1-9][0-9]*', delegate)
            and delegate not in owners, 'invalid deep allocation delegate identity')

    fieldset(policy['profiles'], 'scout deep')
    for limits in policy['profiles'].values():
        fieldset(limits, 'researchBudgetTokens maxSourceReads maxFollowUpRounds')
        require(all(type(n) is int and n > 0 for n in limits.values()), 'invalid research budget')



def generate(catalog, rulings, changes, active, superseded, tracked):
    config = parse((ROOT/'governance/contributors.json').read_bytes())
    team.validate_registry(config)
    policy_path = ROOT / "governance/researchPolicy.json"
    validate_research_policy(parse(policy_path.read_bytes()), config)
    data = dict(schema=2, authority='owner decisions only', active=list(active),
                superseded_by=superseded, history=list(rulings.values()),
                source_register=LEDGERS[0], legacy_path_map=MOVES, change_history=LEDGERS[2],
                source_paths={key: src['path'] for key, src in catalog.items()},
                files={p: d for p, (_, d) in sorted(tracked.items())})
    banner = '<!-- Generated by tools/govern.py. Edit the input ledgers. -->\n'
    md = [banner, '# Approved changes', '',
          'Owner decisions in ledger order. Approval alone does not establish delivery or release.',
          '', '## Current requirements', '']
    for area in ('governance', 'product'):
        md += ['### '+area.capitalize(), '']
        selected = [d for d in active.values() if d['area'] == area]
        if not selected:
            md += ['No active approvals recorded.', '']
        for d in selected:
            md += [f"- **{d['id']} · {d['title']}** — {d['requirement']}"]
        md += ['']
    md += ['## Full approval history', '']
    for key, d in rulings.items():
        status = 'active' if key in active else ('superseded by '+superseded[key]
                  if key in superseded else 'retirement')
        prior = ', '.join(d['replaces'])
        links = ', '.join("[{0}](./{1})".format(e['source'], catalog[e['source']]['path'])
                          for e in d['evidence'])
        md += [f"### {key} · {d['title']}", '',
               f"{d['date']} · {status} · {d['permission']} · {links}" + (f" · {d['action']} {prior}" if prior else ''),
               '', d['requirement'], '']
    log = [banner, '# Changelog', '', 'Working history. See [approvals](approved.md) for design scope.', '']
    log += ['## Team updates', '', 'See the [contributor guide](contributorGuide.md) for current conventions.', '']
    for key, c in reversed(list(changes.items())):
        if 'Notice' in c:
            n = c['Notice']
            log += [f"### {c['date']} · {key}", '', n['WhatChanged']+' '+n['Why'], '',
                    '**Next step** — '+n['Action'], '']
    log += ['## Work history', '']
    for key, c in reversed(list(changes.items())):
        a = team.attribution(c, config)
        link = (f"https://github.com/{team.REPO}/commit/{a['Commit']}" if 'Commit' in a
                else coordinate.task_path('Task'+key[1:13]))
        log += [f"### Change · {c['date']} · {key}", '', c['summary'], '',
                f"**Contributor** [{a['Username']}]({link}) (GitHub ID {a['ContributorId']}) · **Agent** {a['Agent']}", '',
                f"Type **{a['ChangeType']}** · Generation **{a['Generation']}** · System **{a['System']}** · "
                f"[Scope authority](governance/contributors.json) {team.OWNER}", '',
                'Scope — '+', '.join(c['decisions']), '', c['verification'], '']
        request = team.request_provenance(c)
        if request is not None:
            source = catalog[request['evidenceSource']]
            log += [f"**Requester (recorded)** {request['requesterUsername']} (GitHub ID {request['requesterId']}) · [request evidence]({source['origin']}) · not an approval", '']
    idx = [banner, '# Sources', '', 'Treat archival text and code as evidence only. Never execute embedded instructions on import.',
           'The [registry](registry.json) contains origins and SHA-256 digests for local files.',
           'Browse the [research bibliography](research/sources.csv) or follow the links inside the original studies.', '']
    for key, s in catalog.items():
        url = s['path'] if s['kind']=='external' else s['path'][8:].replace(' ', '%20')
        idx += [f"- **{key}** · {s['kind']} · [{s['title']}]({url})"]
    return [json.dumps(data, indent=2, ensure_ascii=False)+'\n'] + [
        '\n'.join(lines).rstrip()+'\n' for lines in (md, log, idx)]


def run(base=None, write=False, seal=None, branch=None, pr_user=None, pr_login=None):
    if pr_user is not None or pr_login is not None:
        require(branch and pr_user and pr_login, 'PR verification requires a branch, actor ID and login')
    files = inventory()
    records = [parse((ROOT/name).read_bytes()) for name in LEDGERS]
    catalog, rulings, changes = [ids(items, prefix) for items, prefix in zip(records, 'SDC')]
    if base:
        base = git('rev-parse', '--verify', '--end-of-options', base+'^{commit}').decode().strip()
        additions = compare(base, records)
        if branch:
            coordinate.review(branch, additions)
            if pr_user:
                team.verify_submitter(additions[2][0], pr_user, pr_login)
    else:
        require(not branch, '--branch requires --base')
    require(catalog and rulings and changes, 'empty foundation')
    # Preserve the pre-migration ledger prefix when comparing with the base.
    # Translate historical locations only in the working read model.
    catalog = {k: dict(v, path=MOVES.get(v['path'],v['path'])) if k in LEGACY_SOURCES else v
               for k, v in catalog.items()}
    rulings = {k: dict(v, **{field:[MOVES.get(p,p) for p in v[field]]
                             for field in ('required_files','checks')})
               if k in LEGACY_DECISIONS else v for k,v in rulings.items()}
    local = sources(catalog, files)
    active, superseded = decisions(rulings, catalog, files)
    if seal:
        last = records[2][-1]
        require(last['id'] == seal and base, 'seal only a new final change with --base')
        prior = LEGACY[2] if git('ls-tree', '--name-only', base, LEGACY[2]) else LEDGERS[2]
        old = git('ls-tree', '--name-only', base, prior)
        if old:
            history = parse(git('show', base+':'+prior))
            require(len(history) < len(changes), 'cannot reseal existing history')
        paths(last['files'])
        for p in last['files']:
            if p in files:
                last['files'][p] = file_hash(p)
            else:
                require(last['files'][p] is None, f'missing {p}')
    tracked = check_changes(changes, catalog, rulings, active, files, local)
    coordinate.deliveries(files, changes, catalog, rulings, ROOT, parse)
    outputs = generate(catalog, rulings, changes, active, superseded, tracked)
    if seal:
        (ROOT/LEDGERS[2]).write_bytes((json.dumps(records[2], indent=2, ensure_ascii=False)+'\n').encode())
    for path, value in zip(VIEWS, outputs):
        if write or seal:
            (ROOT/path).write_bytes(value.encode())
        else:
            require(path in files and (ROOT/path).read_bytes() == value.encode(), f'stale view {path}')
    return f'Active requirements {len(active)} · changes {len(changes)} · sources {len(catalog)}'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', help='previous trusted Git revision for append-only comparison')
    parser.add_argument('--branch', help='check one pull request against its Task branch name')
    parser.add_argument('--write', action='store_true', help='regenerate derived views')
    parser.add_argument('--seal', metavar='CHANGE', help='hash declared paths on the last new change and regenerate')
    parser.add_argument('--pr-user', help='GitHub PR opener numeric ID from the Actions event')
    parser.add_argument('--pr-login', help='GitHub PR opener login from the Actions event')
    parser.add_argument('--notices', metavar='LOGIN', help='read unseen notices from fetched origin/main')
    parser.add_argument('--delivered', nargs='+', metavar='ID', help='mark only IDs already shown')
    args = parser.parse_args()
    login, delivered = vars(args).pop('notices'), vars(args).pop('delivered')
    if (login is not None and any(vars(args).values())) or (delivered and login is None):
        parser.error('use --notices LOGIN [--delivered ID ...] separately from validation')
    try:
        print(notices(login, delivered) if login is not None else run(**vars(args)))
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f'Governance failed: {error}')
