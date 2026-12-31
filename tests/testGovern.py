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
        claim = dict(TaskId='Task123456789012', Contributor='Reviewer', ContributorId='12345', Agent='Test',
                     BaseCommit=g.git('rev-parse','HEAD').decode().strip(),
                     Updated='2026-12-26', Status='Review', Scope='Synthetic task',
                     Paths=list(changed) or ['state.md'], DependsOn=[], Blockers=[],
                     Handoff=dict.fromkeys(g.coordinate.DETAILS,'Fixture'))
        path = g.coordinate.task_path(claim['TaskId'])
        (self.root/path).parent.mkdir(parents=True,exist_ok=True)
        (self.root/path).write_text(json.dumps(claim))
        changed[path] = g.file_hash(path)
        self.edit(g.LEDGERS[2], lambda rows: rows.append(dict(
            {k:v for k,v in rows[-1].items() if k != 'Notice'}, id='C123456789012N01', files=changed, decisions=extra, sources=[],
            Attribution=dict(ContributorId='12345',Username='Reviewer',Agent='Test',
                             Generation='shared',System='tests',ChangeType='testing'))))

    def test_research_policy_defaults_validate(self):
        policy = json.loads((self.root/'governance/researchPolicy.json').read_bytes())
        registry = json.loads((self.root/'governance/contributors.json').read_bytes())
        g.validate_research_policy(policy, registry)
        self.assertLess(policy['profiles']['scout']['researchBudgetTokens'],
                        policy['profiles']['deep']['researchBudgetTokens'])

    def test_deep_auto_allocation_toggle_accepts_both_states(self):
        registry = json.loads((self.root/'governance/contributors.json').read_bytes())
        policy = json.loads((self.root/'governance/researchPolicy.json').read_bytes())
        for enabled in (True, False):
            policy['deepAutoApproveAdditionalResearchRequests'] = enabled
            g.validate_research_policy(policy, registry)

    def test_deep_auto_allocation_rejects_non_boolean(self):
        registry = json.loads((self.root/'governance/contributors.json').read_bytes())
        policy = json.loads((self.root/'governance/researchPolicy.json').read_bytes())
        for invalid in ('true', 1, None, [], {}):
            policy['deepAutoApproveAdditionalResearchRequests'] = invalid
            with self.subTest(invalid=invalid), self.assertRaisesRegex(ValueError, 'must be a boolean'):
                g.validate_research_policy(policy, registry)

    def test_deep_auto_allocation_rejects_owner_or_invalid_delegate(self):
        registry = json.loads((self.root/'governance/contributors.json').read_bytes())
        policy = json.loads((self.root/'governance/researchPolicy.json').read_bytes())
        for invalid in ('246554485', '', 'jdnm25', 58309536, '0'):
            policy['deepAutoApprovalContributorId'] = invalid
            with self.subTest(invalid=invalid), self.assertRaisesRegex(ValueError, 'invalid deep allocation delegate'):
                g.validate_research_policy(policy, registry)

    def test_research_budget_rejects_invalid_values(self):
        registry = json.loads((self.root/'governance/contributors.json').read_bytes())
        for invalid in (0, -1, True, 2.5, '4000'):
            policy = json.loads((self.root/'governance/researchPolicy.json').read_bytes())
            policy['profiles']['deep']['researchBudgetTokens'] = invalid
            with self.subTest(invalid=invalid), self.assertRaisesRegex(ValueError, 'invalid research budget'):
                g.validate_research_policy(policy, registry)

    def test_research_policy_requires_identity_and_opt_in(self):
        registry = json.loads((self.root/'governance/contributors.json').read_bytes())
        policy = json.loads((self.root/'governance/researchPolicy.json').read_bytes())
        policy['ownerContributorId'] = '999'
        with self.assertRaisesRegex(ValueError, 'invalid research policy identity'):
            g.validate_research_policy(policy, registry)
        policy['ownerContributorId'] = '246554485'
        policy['deepProfileRequiresContributorOptIn'] = False
        with self.assertRaisesRegex(ValueError, 'invalid research intake policy'):
            g.validate_research_policy(policy, registry)

    def test_research_convention_requires_notice(self):
        for name in ('docs/researchProtocol.md', 'governance/researchPolicy.json'):
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, 'needs a Notice'):
                g.validate_notice({'id':'C123456789012N01','files':{name:'x'}})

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
            g.run('HEAD', seal='C123456789012N01')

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
        (self.root/'sources/owner/infrastructureRequest20261226.txt').write_text('edited')
        with self.assertRaisesRegex(ValueError, 'source digest'):
            g.run()

    def test_exact_archive_replacements_only(self):
        rows = g.ids(g.parse((self.root/g.LEDGERS[0]).read_bytes()), 'S')
        self.assertEqual(len(g.RATING_REDACTIONS), 34)
        for key, (path, original, replacement) in g.RATING_REDACTIONS.items():
            with self.subTest(key=key):
                row = rows[key]
                self.assertEqual(row['path'], path)
                self.assertEqual(row['sha256'], original)
                self.assertNotEqual(original, replacement)
                self.assertEqual(g.file_hash(path), replacement)
                self.assertEqual(g.sources({key: row}, {path}), {path})
                with patch.object(g, 'file_hash', return_value=original):
                    with self.assertRaisesRegex(ValueError, 'digest mismatch'):
                        g.sources({key: row}, {path})
                with patch.object(g, 'file_hash', return_value='0'*64):
                    with self.assertRaisesRegex(ValueError, 'digest mismatch'):
                        g.sources({key: row}, {path})
                for edited in (dict(row, sha256=replacement), dict(row, path=path+'.bak'),
                               dict(row, kind='external')):
                    with self.assertRaisesRegex(ValueError, 'redaction identity mismatch'):
                        g.sources({key: edited}, {path})
                other = dict(row, id='S000')
                with self.assertRaisesRegex(ValueError, 'digest mismatch'):
                    g.sources({other['id']: other}, {path})

    def test_unlisted_research_file_rejects_modified_bytes(self):
        rows = g.parse((self.root/g.LEDGERS[0]).read_bytes())
        row = next(r for r in rows if r['path'].startswith('sources/research/') and
                   r['kind'] == 'recommendation' and r['id'] not in g.RATING_REDACTIONS)
        path = row['path']
        self.assertEqual(g.sources({row['id']: row}, {path}), {path})
        with (self.root/path).open('ab') as f:
            f.write(b'Unexpected edit.')
        with self.assertRaisesRegex(ValueError, 'digest mismatch'):
            g.sources({row['id']: row}, {path})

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
        new = dict(old, id='D123456789012N01', action='replace', replaces=[old['id']])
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
        self.edit(g.LEDGERS[1], lambda rows: rows.append(dict(rows[0], id='D123456789012N01')))
        with self.assertRaisesRegex(ValueError, 'unlogged'):
            g.run('HEAD')

    def test_document_change_and_seal(self):
        with (self.root/'state.md').open('a') as f:
            f.write('Follow-up note.\n')
        self.new_change(['D001'], {'state.md': None})
        g.run('HEAD', seal='C123456789012N01')
        g.run('HEAD')

    def test_design_only_cannot_grant_execution(self):
        (self.root/'feature.py').write_text('pass')
        def propose(rows):
            rows.append(dict(rows[0], id='D123456789012N01', area='product', permission='design',
                             required_files=['feature.py'], checks=[], replaces=[], action='adopt'))
        self.edit(g.LEDGERS[1], propose)
        self.new_change(['D123456789012N01'], {'feature.py': None})
        with self.assertRaisesRegex(ValueError, 'no approved product'):
            g.run('HEAD', seal='C123456789012N01')

    def test_authorized_file_and_regression_mapping(self):
        for path in ['feature.py', 'tests/testFeature.py']:
            (self.root/path).write_text('pass')
        def approve(rows):
            rows.append(dict(rows[0], id='D123456789012N01', area='product', permission='implementation',
                             required_files=['feature.py'], checks=['tests/testFeature.py'],
                             replaces=[], action='adopt'))
        self.edit(g.LEDGERS[1], approve)
        self.new_change(['D123456789012N01'], {'feature.py': None, 'tests/testFeature.py': None})
        g.run('HEAD', seal='C123456789012N01')
        g.run('HEAD')
        (self.root/'tests/testFeature.py').unlink()
        with self.assertRaisesRegex(ValueError, 'missing'):
            g.run('HEAD')

    def test_instruction_edit_requires_notice(self):
        self.new_change(['D001'], {'AGENTS.md': None})
        self.edit(g.LEDGERS[2], lambda rows: rows[-1].pop('Notice', None))
        with self.assertRaisesRegex(ValueError, 'needs a Notice'):
            g.run('HEAD', seal='C123456789012N01')

    def test_notice_requires_action(self):
        with self.assertRaisesRegex(ValueError, 'incomplete team notice'):
            g.validate_notice(dict(id='C003', Notice=dict(WhatChanged='New rule', Why='Impact', Action=' ')))

    def test_per_human_and_explicit_delivery(self):
        g.git('update-ref', 'refs/remotes/origin/main', 'HEAD')
        with patch.object(Path, 'home', return_value=self.root/'Private'):
            def pending(login):
                return [n['ChangeId'] for n in json.loads(g.notices(login))['Unseen']]
            first = pending('One')
            self.assertTrue(first)
            self.assertEqual(first, pending('One'))
            with self.assertRaises(ValueError):
                g.notices('One', [first[0], 'C001'])
            self.assertEqual(first, pending('One'))
            g.notices('One', first)
            self.assertEqual([], pending('one'))
            self.assertEqual(first, pending('Two'))
            with self.assertRaises(ValueError):
                g.notices('../One', first)

    def test_only_fetched_main_and_no_accidental_delivery(self):
        ref = 'refs/remotes/origin/main'
        g.git('update-ref', ref, 'HEAD')
        with patch.object(Path, 'home', return_value=self.root/'Private'):
            def pending():
                return [n['ChangeId'] for n in json.loads(g.notices('Two'))['Unseen']]
            before = pending()
            extra = 'C567812349012N01'
            self.edit(g.LEDGERS[2], lambda rows: rows.append(dict(
                id=extra, date='2026-12-26', files={},
                Notice=dict(WhatChanged='New process.', Why='Concurrent work.', Action='Review.'))))
            g.git('add', g.LEDGERS[2])
            g.git('-c','user.name=Fixture','-c','user.email=test@example.invalid','commit','-qm','next')
            self.assertEqual(before, pending())
            g.git('update-ref', ref, 'HEAD')
            g.notices('Two', before)
            self.assertEqual([extra], pending())

    def test_current_naming_decisions_and_links(self):
        data = json.loads((self.root/'approved.json').read_bytes())
        active = [r for r in data['history'] if r['id'] in data['active']]
        for previous in ('D008','D645092098413N01'):
            self.assertIn(previous, data['superseded_by'])
        for row in active:
            self.assertNotRegex(row['requirement'], r'(?i)uppercamelcase|\bUCC\b')
            for name in row['checks'] + row['required_files']:
                self.assertTrue((self.root/name).is_file(), name)


    def test_source_request_evidence_shape_rejects_unpinned_origin(self):
        # A typed reference remains subject to the existing exact source hash validation.
        path='sources/research/requestReference.md'
        p=self.root/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text('synthetic request evidence')
        url='https://github.com/That1Gunner560/BondaiHarness/issues/12#issuecomment-12345'
        row=dict(id='S123456789012N01',kind='reference',title='Example request',path=path,
                 origin=url,sha256=g.file_hash(path),requestEvidence=dict(
                     requesterId='246554485',requesterUsername='That1Gunner560',origin=url))
        self.assertEqual(g.sources({row['id']:row},{path}),{path})
        p.write_text('tampered')
        with self.assertRaisesRegex(ValueError,'digest mismatch'):
            g.sources({row['id']:row},{path})


    def test_request_provenance_end_to_end(self):
        # Synthetic source locator; no actual GitHub comment or identity authority is asserted.
        path='sources/research/requestReference.md'
        p=self.root/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text('synthetic request')
        url='https://github.com/That1Gunner560/BondaiHarness/issues/12#issuecomment-12345'
        source_id='S123456789012N01'
        request=dict(requesterId='246554485',requesterUsername='That1Gunner560',evidenceSource=source_id)
        source=dict(id=source_id,kind='reference',title='Synthetic reference',path=path,
                    origin=url,sha256=g.file_hash(path),requestEvidence=dict(
                        requesterId=request['requesterId'],requesterUsername=request['requesterUsername'],origin=url))
        self.edit(g.LEDGERS[0],lambda rows:rows.append(source))
        self.new_change(['D007'],{'state.md':g.file_hash('state.md')})
        task=g.coordinate.task_path('Task123456789012')
        def claim_update(row):
            row['requestProvenance']=request;row['Paths'].append(path)
        self.edit(task,claim_update)
        def change_update(rows):
            rows[-1]['requestProvenance']=request;rows[-1]['sources']=[source_id]
        self.edit(g.LEDGERS[2],change_update)
        g.run('HEAD',seal='C123456789012N01')
        g.run('HEAD',branch='Task123456789012',pr_user='12345',pr_login='Reviewer')
        log=(self.root/'changeLog.md').read_text()
        self.assertIn('**Requester (recorded)** That1Gunner560 (GitHub ID 246554485)',log)
        self.assertEqual(log.count('**Requester (recorded)**'), g.git('show','HEAD:changeLog.md').decode().count('**Requester (recorded)**')+1)
        self.edit(g.LEDGERS[0],lambda rows:rows[-1]['requestEvidence'].update(requesterId='58309536'))
        with self.assertRaisesRegex(ValueError,'identity differs'):
            g.run('HEAD',seal='C123456789012N01')
