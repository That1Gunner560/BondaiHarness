"""Exercise the shared board against local Git branches. No network access."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from tools import coordinate as c


class CollaborationTests(unittest.TestCase):
    def claim(self, number='123456789012', path='docs/researchPlan.md'):
        return dict(TaskId='Task'+number, Contributor='Example', Agent='ExampleAgent',
                    BaseCommit='a'*40, Updated='2026-12-26', Status='Review',
                    Scope='Document a research question', Paths=[path], DependsOn=[], Blockers=[],
                    Handoff=dict.fromkeys(c.DETAILS, 'Example'))

    def test_mixed_case_and_windows_paths(self):
        c.names(['docs/projectVision.md','tests/testGovern.py', 'README.md'])
        for bad in ['Docs/projectVision.md','docs/ProjectVision.md','docs/retry_Policy.md',
                    'docs/plan-A.md','docs/retry.JSON','docs/con.md','docs/../foo.md']:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                c.names([bad])
        with self.assertRaisesRegex(ValueError, 'case collision'):
            c.names(['docs/plan.md', 'DOCS/other.md'])

    def test_incomplete_handoff(self):
        row = self.claim()
        row['Handoff']['Checks'] = ''
        with self.assertRaisesRegex(ValueError, 'handoff'):
            c.validate(row, ready=True)

    def test_blocked_work(self):
        row = self.claim()
        row.update(Status='Blocked', Blockers=['Missing evidence'])
        c.validate(row)
        with self.assertRaises(ValueError):
            c.validate(row, ready=True)

    def test_claim_overlap(self):
        with self.assertRaisesRegex(ValueError, 'overlap'):
            c.collisions([self.claim(), self.claim('223456789012')])

    def test_branch_mismatch(self):
        additions = [[],[],[dict(id='C123456789012N01')]]
        c.review('Task123456789012', additions)
        with self.assertRaises(ValueError):
            c.review('Task223456789012', additions)

    def test_overreach_or_missing_dependency(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            path = c.FOLDER+'task123456789012.json'
            (root/path).parent.mkdir(parents=True)
            row = self.claim()
            (root/path).write_text(json.dumps(row))
            changed = {path:'a'*64, 'docs/other.md':'b'*64}
            changes = {'C123456789012N01':dict(files=changed, sources=[])}
            with self.assertRaisesRegex(ValueError, 'unclaimed'):
                c.deliveries({path}, changes, {}, {}, root, json.loads)
            row.update(DependsOn=['Task223456789012'])
            (root/path).write_text(json.dumps(row))
            with self.assertRaisesRegex(ValueError,'unmerged'):
                c.deliveries({path}, changes, {}, {}, root, json.loads)

    def test_parallel_ref_scan_and_merge(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(c,'ROOT',Path(temp)):
            c.git('init','-q','-b','main')
            c.git('config','user.name','Fixture')
            c.git('config','user.email','test@example.invalid')
            c.git('commit','-qm','baseline','--allow-empty')
            base = c.git('rev-parse','HEAD')
            c.git('update-ref','refs/remotes/origin/main',base)
            def publish(row):
                key = row['TaskId']
                c.git('switch','-q','--detach',base)
                path = c.ROOT/(c.task_path(key))
                path.parent.mkdir(parents=True,exist_ok=True)
                path.write_text(json.dumps(row))
                c.git('add','.')
                c.git('commit','-qm','claim')
                c.git('update-ref','refs/remotes/origin/'+key,'HEAD')
            with patch('builtins.print'):
                publish(self.claim())
                publish(self.claim('223456789012','docs/other.md'))
                self.assertEqual(len(c.board()), 2)
                publish(self.claim('223456789012'))
                self.assertEqual(len(c.board()), 2)  # parked overlap is advisory
                c.board(self.claim())
                active = self.claim('223456789012')
                active['Status'] = 'Active'
                publish(active)
                self.assertEqual(len(c.board()), 2)  # board does not stall unrelated work
                with self.assertRaisesRegex(ValueError, 'overlap'):
                    c.board(self.claim())
                c.board(self.claim('323456789012', 'docs/independent.md'))
                c.git('update-ref','refs/remotes/origin/main','HEAD')
                self.assertEqual([r['TaskId'] for r in c.board()], ['Task123456789012'])

    def test_task_id_and_storage_case_are_independent(self):
        self.assertEqual(c.task_path('Task123456789012'), 'collaboration/tasks/task123456789012.json')
        self.assertTrue(c.is_task(c.task_path('Task123456789012')))
        self.assertFalse(c.is_task('collaboration/tasks/Task123456789012.json'))

    def test_lower_camel_paths_and_exceptions(self):
        c.names(['AGENTS.md','README.md','sources/README.md','approved.json',
                 'docs/teamUpdates.md','sources/archive/bonsaiG0Probe.zip'])
        for path in ('Approved.json','Sources/archive/sample.zip','tools/Team.py',
                     'docs/RetryPolicy.md','tests/TestGovern.py','sources/archive/Old-Name.zip'):
            with self.subTest(path=path), self.assertRaisesRegex(ValueError,'lowerCamelCase'):
                c.names([path])


    def test_provenance_matches_receipt_change_and_pinned_reference(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); path=c.task_path('Task123456789012'); (root/path).parent.mkdir(parents=True)
            request=dict(requesterId='246554485',requesterUsername='That1Gunner560',evidenceSource='S123456789012N01')
            source_path='sources/research/requestReference.md'
            row=self.claim();row['Paths'].append(source_path);row['ContributorId']='58309536';row['requestProvenance']=request
            (root/path).write_text(json.dumps(row))
            url='https://github.com/That1Gunner560/BondaiHarness/issues/12#issuecomment-12345'
            catalog={request['evidenceSource']:dict(kind='reference',path=source_path,origin=url,
                     requestEvidence=dict(requesterId='246554485',requesterUsername='That1Gunner560',origin=url))}
            entry=dict(files={path:'a'*64},sources=[request['evidenceSource']],requestProvenance=request,
                       Attribution=dict(ContributorId='58309536',Username=row['Contributor'],Agent=row['Agent']), decisions=[])
            changes={'C123456789012N01':entry}
            c.validate(row,ready=True)
            c.deliveries({path},changes,catalog,{},root,json.loads)
            del entry['requestProvenance']
            with self.assertRaisesRegex(ValueError,'must match'):c.deliveries({path},changes,catalog,{},root,json.loads)
            entry['requestProvenance']=request
            catalog[request['evidenceSource']]['requestEvidence']['requesterId']='58309536'
            with self.assertRaisesRegex(ValueError,'identity differs'):c.deliveries({path},changes,catalog,{},root,json.loads)
            catalog[request['evidenceSource']]['requestEvidence']['requesterId']='246554485'
            entry['sources']=[]
            with self.assertRaisesRegex(ValueError,'scoped'):c.deliveries({path},changes,catalog,{},root,json.loads)
