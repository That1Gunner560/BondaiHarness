"""Shared task claims, handoffs and lowerCamelCase rules. Only reads Git data."""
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
FOLDER = 'collaboration/tasks/'
SPECIAL = {'.gitignore', '.gitattributes', '.github/pull_request_template.md',
           '.github/workflows/governance.yml', 'README.md', 'AGENTS.md', 'sources/README.md'}
# Map only immutable pre-migration records. New submissions must use current paths.
OLD_TASKS = {'Task575724158200', 'Task645092098413'}
MOVES = {
    ".github/workflows/Governance.yml": ".github/workflows/governance.yml",
    "Approved.json": "approved.json",
    "Approved.md": "approved.md",
    "ChangeLog.md": "changeLog.md",
    "Collaboration/TaskRegister.md": "collaboration/taskRegister.md",
    "Collaboration/Tasks/Task575724158200.json": "collaboration/tasks/task575724158200.json",
    "Collaboration/Tasks/Task645092098413.json": "collaboration/tasks/task645092098413.json",
    "Collaboration/Workflow.md": "collaboration/workflow.md",
    "ContributorGuide.md": "contributorGuide.md",
    "Docs/Examples.md": "docs/examples.md",
    "Docs/Naming.md": "docs/naming.md",
    "Docs/ProjectVision.md": "docs/projectVision.md",
    "Docs/Protocol.md": "docs/protocol.md",
    "Docs/TeamUpdates.md": "docs/teamUpdates.md",
    "Governance/Changes.json": "governance/changes.json",
    "Governance/Contributors.json": "governance/contributors.json",
    "Governance/Decisions.json": "governance/decisions.json",
    "Governance/Queue.md": "governance/queue.md",
    "Sources/Archive/Bonsai-G0-Probe.zip": "sources/archive/bonsaiG0Probe.zip",
    "Sources/Archive/Bonsai-G2-Lab.html": "sources/archive/bonsaiG2Lab.html",
    "Sources/Archive/Bonsai-G2-Playbook.html": "sources/archive/bonsaiG2Playbook.html",
    "Sources/Archive/Bonsai-Research-Kit.zip": "sources/archive/bonsaiResearchKit.zip",
    "Sources/Archive/Bonsai-Research.pdf": "sources/archive/bonsaiResearch.pdf",
    "Sources/Archive/Bonsai-Subscription-Design.md": "sources/archive/bonsaiSubscriptionDesign.md",
    "Sources/Archive/Harness-Bench-v1.zip": "sources/archive/harnessBenchV1.zip",
    "Sources/Archive/Harness-Blueprint.md": "sources/archive/harnessBlueprint.md",
    "Sources/Archive/Harness-Conversation.md": "sources/archive/harnessConversation.md",
    "Sources/Archive/Harness-Documentation.zip": "sources/archive/harnessDocumentation.zip",
    "Sources/Archive/Harness-Implementation.md": "sources/archive/harnessImplementation.md",
    "Sources/Archive/Harness-Reference-Kit.zip": "sources/archive/harnessReferenceKit.zip",
    "Sources/Archive/Harness-Summary.md": "sources/archive/harnessSummary.md",
    "Sources/Owner/2026-12-26-infrastructure.txt": "sources/owner/infrastructureRequest20261226.txt",
    "Sources/Owner/CollaborationRequest.txt": "sources/owner/collaborationRequest.txt",
    "Sources/Owner/ContributorGuideRequest.txt": "sources/owner/contributorGuideRequest.txt",
    "Sources/Owner/SharedIdentityRequest.txt": "sources/owner/sharedIdentityRequest.txt",
    "Sources/README.md": "sources/README.md",
    "Sources/Registry.json": "sources/registry.json",
    "Sources/Research/SharedIdentityProposal.txt": "sources/research/sharedIdentityProposal.txt",
    "Sources/Research/Sources.csv": "sources/research/sources.csv",
    "State.md": "state.md",
    "Tests/TestCoordinate.py": "tests/testCoordinate.py",
    "Tests/TestGovern.py": "tests/testGovern.py",
    "Tests/TestTeam.py": "tests/testTeam.py",
    "Tools/Coordinate.py": "tools/coordinate.py",
    "Tools/Govern.py": "tools/govern.py",
    "Tools/Team.py": "tools/team.py",
    "STATE.md": "state.md",
    "tests/test_govern.py": "tests/testGovern.py",
    "sources/archive/Bonsai-G0-Probe.zip": "sources/archive/bonsaiG0Probe.zip",
    "sources/archive/Bonsai-G2-Lab.html": "sources/archive/bonsaiG2Lab.html",
    "sources/archive/Bonsai-G2-Playbook.html": "sources/archive/bonsaiG2Playbook.html",
    "sources/archive/Bonsai-Research-Kit.zip": "sources/archive/bonsaiResearchKit.zip",
    "sources/archive/Bonsai-Research.pdf": "sources/archive/bonsaiResearch.pdf",
    "sources/archive/Bonsai-Subscription-Design.md": "sources/archive/bonsaiSubscriptionDesign.md",
    "sources/archive/Harness-Bench-v1.zip": "sources/archive/harnessBenchV1.zip",
    "sources/archive/Harness-Blueprint.md": "sources/archive/harnessBlueprint.md",
    "sources/archive/Harness-Conversation.md": "sources/archive/harnessConversation.md",
    "sources/archive/Harness-Documentation.zip": "sources/archive/harnessDocumentation.zip",
    "sources/archive/Harness-Implementation.md": "sources/archive/harnessImplementation.md",
    "sources/archive/Harness-Reference-Kit.zip": "sources/archive/harnessReferenceKit.zip",
    "sources/archive/Harness-Summary.md": "sources/archive/harnessSummary.md",
    "sources/owner/2026-12-26-infrastructure.txt": "sources/owner/infrastructureRequest20261226.txt",
    "sources/owner/CollaborationRequest.txt": "sources/owner/collaborationRequest.txt",
    "sources/owner/ContributorGuideRequest.txt": "sources/owner/contributorGuideRequest.txt",
    "sources/owner/SharedIdentityRequest.txt": "sources/owner/sharedIdentityRequest.txt",
    "sources/research/SharedIdentityProposal.txt": "sources/research/sharedIdentityProposal.txt",
    "sources/research/Sources.csv": "sources/research/sources.csv"
}
SHARED = {'sources/registry.json', 'governance/decisions.json', 'governance/changes.json',
          'approved.json', 'approved.md', 'changeLog.md', 'sources/README.md'}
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
            rule = r'[a-z][A-Za-z0-9]*' + (r'(?:\.[a-z0-9]+)?' if index == len(parts)-1 else '')
            check(re.fullmatch(rule, part), f'lowerCamelCase required: {path}')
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
    if isinstance(record, dict) and 'requestProvenance' in record:
        fields.add('requestProvenance')
        if __package__:
            from . import team
        else:
            import team
        team.request_provenance(record)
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



def check_live_overlaps(rows, focus=None):
    """Report every overlap; block only a focused task against an active writer.

    Parked claims still require explicit coordination before editing or merging.
    Board inspection itself never blocks independent work.
    """
    for row in rows:
        validate(row)
    if focus is not None:
        validate(focus)
        for peer in rows:
            if peer['TaskId'] == focus['TaskId']:
                continue
            if not {p.casefold() for p in focus['Paths']} & {p.casefold() for p in peer['Paths']}:
                continue
            print(f"Coordinate overlap: {focus['TaskId']} / {peer['TaskId']} ({peer['Status']})")
            if peer['Status'] in ('Claimed', 'Active'):
                collisions([focus, peer])
        return
    for index, row in enumerate(rows):
        for peer in rows[index+1:]:
            if {p.casefold() for p in row['Paths']} & {p.casefold() for p in peer['Paths']}:
                print(f"Coordinate overlap: {row['TaskId']} ({row['Status']}) / {peer['TaskId']} ({peer['Status']})")

def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True).strip()


def board(focus=None):
    # Never execute code from another branch. Read only its one expected JSON claim.
    base = 'refs/remotes/origin/main'
    git('rev-parse', '--verify', base)
    merged = set(git('ls-tree','-r','--name-only',base,'--',FOLDER,'Collaboration/Tasks/').splitlines())
    rows = []
    for ref in git('for-each-ref','--format=%(refname)','refs/remotes/origin/Task*').splitlines():
        key = ref.rsplit('/', 1)[1]
        check(re.fullmatch(TASK, key), f'unrecognized task branch {ref}')
        path = task_path(key)
        if path in merged or 'Collaboration/Tasks/'+key+'.json' in merged:
            continue
        row = json.loads(git('show', ref+':'+path))
        validate(row)
        check(row['TaskId'] == key, 'task and branch disagree')
        rows.append(row)
        print(key, row['Status'], row['Contributor'], row['Agent'], row['Updated'],
              row['Scope'], *row['Paths'], 'Dependencies', row['DependsOn'], 'Blockers', row['Blockers'])
    if not rows:
        print('No open Task branches in fetched origin refs.')
    check_live_overlaps(rows, focus)
    return rows


def start(args):
    rows = board()
    base = git('rev-parse', 'refs/remotes/origin/main')
    check(not git('status','--porcelain') and git('rev-parse','HEAD') == base,
          'start from clean, freshly fetched main')
    if __package__:
        from . import team
    else:
        import team
    uid, login = team.account()
    check(not args.contributor or args.contributor.lower() == login.lower(),
          'requested contributor does not match the connected account')
    key = 'Task' + f'{secrets.randbelow(10**12):012d}'
    claim = dict(TaskId=key, Contributor=login, ContributorId=uid, Agent=args.agent, BaseCommit=base,
                 Updated=str(datetime.datetime.now(datetime.timezone.utc).date()), Status='Claimed',
                 Scope=args.scope, Paths=args.paths, DependsOn=args.depends, Blockers=[],
                 Handoff=dict.fromkeys(DETAILS, ''))
    check_live_overlaps(rows, claim)
    path = ROOT/(task_path(key))
    check(not path.exists() and key not in {r['TaskId'] for r in rows}, 'retry with fresh ID')
    git('switch','-c',key)
    path.parent.mkdir(exist_ok=True, parents=True)
    with path.open('x', encoding='utf8', newline='\n') as stream:
        stream.write(json.dumps(claim, indent=2, ensure_ascii=False)+'\n')
    print('Local claim only. Review, commit just this file and push before editing:', path.relative_to(ROOT))
    print('First change ID', 'C'+key[4:]+'N01')


def task_path(key):
    return FOLDER + key.lower() + '.json'


def is_task(path):
    return re.fullmatch(FOLDER + TASK.lower() + r'\.json', path) is not None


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
        path = task_path(name)
        changed = {MOVES.get(p,p) for p in entry['files']} if name in OLD_TASKS else set(entry['files'])
        check(path in receipts and path in changed, f'missing receipt for {name}')
        row = parse((root/path).read_bytes())
        if name in OLD_TASKS:
            row['Paths'] = [MOVES.get(p,p) for p in row['Paths']]
        validate(row, ready=True)
        check(row['TaskId'] == name, f'mismatched receipt {path}')
        check(set(row['DependsOn']) <= finished, f'unmerged dependency for {name}')
        writes = changed - {path}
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
        if 'requestProvenance' in row or 'requestProvenance' in entry:
            if __package__:
                from . import team
            else:
                import team
            request = team.request_provenance(row)
            check(request is not None and request == team.request_provenance(entry),
                  'task and change request provenance must match')
            source_id = request['evidenceSource']
            check(source_id.startswith('S'+serial+'N') and source_id in entry['sources']
                  and source_id in catalog, 'request evidence must be scoped to the task and change')
            evidence = team.request_evidence(catalog[source_id])
            check(evidence is not None and evidence['requesterId'] == request['requesterId']
                  and evidence['requesterUsername'].casefold() == request['requesterUsername'].casefold(),
                  'request evidence identity differs from request provenance')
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
    row = json.loads((ROOT/(task_path(branch))).read_bytes())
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
