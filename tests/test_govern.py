"""Run isolated destructive checks on a temporary Git copy of the records."""
from pathlib import Path
import json
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from tools import govern as g


class GovernanceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for name in g.inventory():
            target = self.root/name
            target.parent.mkdir(exist_ok=True, parents=True)
            shutil.copyfile(g.ROOT/name, target)
        switch = patch.object(g, 'ROOT', self.root)
        switch.start()
        self.addCleanup(switch.stop)
        g.git('init', '-q')
        g.git('add', '-f', '.')
        g.git('-c', 'user.name=Fixture', '-c', 'user.email=test@example.invalid',
              'commit', '-qm', 'baseline')

    def edit(self, name, operation):
        path = self.root/name
        obj = json.loads(path.read_bytes())
        operation(obj)
        path.write_text(json.dumps(obj), encoding='utf-8')

    def new_change(self, extra, changed):
        self.edit(g.LEDGERS[2], lambda rows: rows.append(dict(
            rows[-1], id='C90000', files=changed, decisions=extra, sources=[])))

    def test_clean_base_and_reproducible_views(self):
        g.run('HEAD', write=True)
        g.run('HEAD')
        self.assertFalse(g.git('diff', '--name-only'))

    def test_cannot_rewrite_history(self):
        for name in g.LEDGERS:
            with self.subTest(name=name):
                self.edit(name, lambda rows: rows.pop(0))
                with self.assertRaisesRegex(ValueError, 'history changed'):
                    g.run('HEAD', write=True)
                g.git('restore', name)

    def test_lost_file(self):
        (self.root/'AGENTS.md').unlink()
        with self.assertRaisesRegex(ValueError, 'missing'):
            g.run()

    def test_unrecorded_existing_edit(self):
        (self.root/'README.md').write_text('unreviewed')
        with self.assertRaisesRegex(ValueError, 'unrecorded edit'):
            g.run()

    def test_new_code_even_if_logged(self):
        (self.root/'runtime.py').write_text('pass')
        self.new_change(['D001'], {'runtime.py': None})
        with self.assertRaisesRegex(ValueError, 'no approved product'):
            g.run('HEAD', seal='C90000')

    def test_reference_is_not_approval(self):
        self.edit(g.LEDGERS[1], lambda rows: rows[0].update(
            evidence=[dict(source='S009', quote='Goal')]))
        with self.assertRaisesRegex(ValueError, 'unverified excerpt'):
            g.run()

    def test_missing_owner_quote(self):
        self.edit(g.LEDGERS[1], lambda rows: rows[0].update(
            evidence=[dict(source='S001', quote='imaginary approval')]))
        with self.assertRaisesRegex(ValueError, 'unverified excerpt'):
            g.run()

    def test_damaged_original(self):
        (self.root/'sources/owner/2026-12-26-infrastructure.txt').write_text('edited')
        with self.assertRaisesRegex(ValueError, 'source digest'):
            g.run()

    def test_unregistered_source(self):
        (self.root/'sources/new.txt').write_text('unlogged')
        with self.assertRaisesRegex(ValueError, 'unregistered source'):
            g.run()

    def test_stale_views(self):
        for name in g.VIEWS:
            with self.subTest(name=name):
                (self.root/name).write_text('old')
                with self.assertRaisesRegex(ValueError, 'stale view'):
                    g.run()
                g.git('restore', name)

    def test_replace_preserves_history(self):
        # Synthetic copy. The validator checks structure, not intent.
        data = json.loads((self.root/'approved.json').read_bytes())
        old = next(d for d in data['history'] if d['id'] in data['active'])
        new = dict(old, id='D90000', action='replace', replaces=[old['id']])
        self.edit(g.LEDGERS[1], lambda rows: rows.append(new))
        self.new_change([new['id']], {})
        g.run('HEAD', write=True)
        g.run('HEAD')
        newdata = json.loads((self.root/'approved.json').read_bytes())
        self.assertIn(old, newdata['history'])
        self.assertNotIn(old['id'], newdata['active'])
        self.assertEqual(newdata['superseded_by'][old['id']], new['id'])

    def test_duplicate_id(self):
        self.edit(g.LEDGERS[1], lambda rows: rows.append(rows[0]))
        with self.assertRaisesRegex(ValueError, 'duplicate ID'):
            g.run()

    def test_reseal_history(self):
        last = json.loads((self.root/g.LEDGERS[2]).read_bytes())[-1]['id']
        with self.assertRaisesRegex(ValueError, 'cannot reseal'):
            g.run('HEAD', seal=last)

    def test_unlogged_approval(self):
        self.edit(g.LEDGERS[1], lambda rows: rows.append(dict(rows[0], id='D90000')))
        with self.assertRaisesRegex(ValueError, 'unlogged'):
            g.run('HEAD')

    def test_document_change_and_seal(self):
        with (self.root/'STATE.md').open('a') as f:
            f.write('Follow-up note.\n')
        self.new_change(['D001'], {'STATE.md': None})
        g.run('HEAD', seal='C90000')
        g.run('HEAD')

    def test_design_only_cannot_grant_execution(self):
        (self.root/'feature.py').write_text('pass')
        def propose(rows):
            rows.append(dict(rows[0], id='D90000', area='product', permission='design',
                             required_files=['feature.py'], replaces=[], action='adopt'))
        self.edit(g.LEDGERS[1], propose)
        self.new_change(['D90000'], {'feature.py': None})
        with self.assertRaisesRegex(ValueError, 'no approved product'):
            g.run('HEAD', seal='C90000')

    def test_authorized_file_and_regression_mapping(self):
        for path in ['feature.py', 'tests/test_feature.py']:
            (self.root/path).write_text('pass')
        def approve(rows):
            rows.append(dict(rows[0], id='D90000', area='product', permission='implementation',
                             required_files=['feature.py'], checks=['tests/test_feature.py'],
                             replaces=[], action='adopt'))
        self.edit(g.LEDGERS[1], approve)
        self.new_change(['D90000'], {'feature.py': None, 'tests/test_feature.py': None})
        g.run('HEAD', seal='C90000')
        g.run('HEAD')
        (self.root/'tests/test_feature.py').unlink()
        with self.assertRaisesRegex(ValueError, 'missing'):
            g.run('HEAD')
