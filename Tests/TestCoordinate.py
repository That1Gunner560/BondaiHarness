"""Exercise the shared board against local Git branches. No network access."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from Tools import Coordinate as c


class CollaborationTests(unittest.TestCase):
    def claim(self, number='123456789012', path='Docs/ResearchPlan.md'):
        return dict(TaskId='Task'+number, Contributor='Example', Agent='ExampleAgent',
                    BaseCommit='a'*40, Updated='2026-12-26', Status='Review',
                    Scope='Document a research question', Paths=[path], DependsOn=[], Blockers=[],
                    Handoff=dict.fromkeys(c.DETAILS, 'Example'))

    def test_mixed_case_and_windows_paths(self):
        c.names(['Docs/ProjectVision.md','Tests/TestGovern.py', 'README.md'])
        for bad in ['docs/ProjectVision.md','Docs/projectVision.md','Docs/Retry_Policy.md',
                    'Docs/Plan-A.md','Docs/Retry.JSON','Docs/Con.md','Docs/../Foo.md']:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                c.names([bad])
        with self.assertRaisesRegex(ValueError, 'case collision'):
            c.names(['Docs/Plan.md', 'DOCS/Other.md'])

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
            path = c.FOLDER+'Task123456789012.json'
            (root/path).parent.mkdir(parents=True)
            row = self.claim()
            (root/path).write_text(json.dumps(row))
            changed = {path:'a'*64, 'Docs/Other.md':'b'*64}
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
                path = c.ROOT/(c.FOLDER + key + '.json')
                path.parent.mkdir(parents=True,exist_ok=True)
                path.write_text(json.dumps(row))
                c.git('add','.')
                c.git('commit','-qm','claim')
                c.git('update-ref','refs/remotes/origin/'+key,'HEAD')
            with patch('builtins.print'):
                publish(self.claim())
                publish(self.claim('223456789012','Docs/Other.md'))
                self.assertEqual(len(c.board()), 2)
                publish(self.claim('223456789012'))
                with self.assertRaisesRegex(ValueError,'overlap'):
                    c.board()
                c.git('update-ref','refs/remotes/origin/main','HEAD')
                self.assertEqual([r['TaskId'] for r in c.board()], ['Task123456789012'])
