"""Exercise two GitHub users and interleaved sessions with a fake Contents API."""
import base64
import copy
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from tools import team as t

A, B = 'C123456789012N01', 'C223456789012N01'
FEED = {A: {}, B: {}}


class TeamTests(unittest.TestCase):
    def setUp(self):
        self.user = ('12','One')
        self.db = {}
        self.writes = 0
        self.race = False
        api = patch.object(t, 'api', self.api)
        api.start()
        self.addCleanup(api.stop)
        self.config = json.loads((t.ROOT/'governance/contributors.json').read_text())
        self.rows = json.loads((t.ROOT/'governance/changes.json').read_text())

    def api(self,path,data=None,missing=False):
        if path == 'user':
            return dict(id=int(self.user[0]),login=self.user[1],type='User')
        name = path.split('?')[0].split('/contents/')[1]
        if data is None:
            self.assertTrue(path.endswith('?ref=Notifications'))
            return copy.deepcopy(self.db.get(name))
        self.assertEqual(data['branch'],'Notifications')
        if self.race:
            self.race = False
            self.sync('Delivered',[B])
        if self.db.get(name,{}).get('sha') != data.get('sha'):
            raise t.Conflict()
        self.writes += 1
        self.db[name] = dict(sha=str(self.writes), type='file', encoding='base64', content=data['content'])

    def sync(self,mode='Check',ids=None,writable=True):
        return t.sync(*self.user,FEED,mode,ids or [],writable)

    def test_automatic_enrollment_idempotent_and_rename(self):
        self.assertFalse(self.sync()['Delivered'])
        self.sync()
        self.assertEqual(1,self.writes)
        self.sync('Delivered',[A])
        self.user = '12','Renamed'
        self.assertIn(A,self.sync()['Delivered'])
        self.assertEqual(1,len(self.db))
        self.assertEqual('Renamed',self.sync()['Username'])

    def test_separate_ids_and_duplicate_delivery(self):
        self.sync('Delivered',[A])
        self.sync('Delivered',[A])
        self.assertEqual(1,self.writes)
        self.user = '13','Two'
        self.assertEqual([A,B],t.status(self.sync(),FEED)['Unseen'])

    def test_no_silent_ack_or_approval(self):
        with self.assertRaises(ValueError):
            self.sync('Acknowledged',[A])
        self.assertFalse(self.sync('Delivered',[A])['Acknowledged'])
        self.assertIn(A,self.sync('Acknowledged',[A])['Acknowledged'])
        with self.assertRaises(ValueError):
            self.sync('Approved',[A])

    def test_unknown_notice_and_readonly(self):
        self.sync(writable=False)
        with self.assertRaises(ValueError):
            self.sync('Delivered',[A],False)
        with self.assertRaises(ValueError):
            self.sync('Delivered',[A,'C999'])
        self.assertFalse(self.db)

    def test_account_changed(self):
        with self.assertRaisesRegex(ValueError,'account changed'):
            t.sync('14','Other',FEED,'Delivered',[A],True)
        self.assertFalse(self.db)

    def test_concurrent_create(self):
        self.race = True
        self.assertEqual({A,B},set(self.sync('Delivered',[A])['Delivered']))

    def test_concurrent_edit(self):
        self.sync()
        self.race = True
        self.assertEqual({A,B},set(self.sync('Delivered',[A])['Delivered']))

    def test_no_receipt_authority(self):
        with self.assertRaises(ValueError):
            t.validate_receipt(dict(ContributorId='12',Username='One',Role='Owner',Delivered={},Acknowledged={}),'12')
        self.config['Roles']['Contributor']['CanApprove'] = True
        with self.assertRaises(ValueError):
            t.validate_registry(self.config)

    def test_history_and_pr_identity(self):
        result = t.history(self.rows,self.config,dict(ContributorId=t.OWNER,Agent='codex',Generation='Shared'))
        self.assertIn('C645092098413N01',[r['ChangeId'] for r in result])
        row = dict(Attribution=dict(ContributorId='12', Username='One'),files={})
        t.verify_submitter(row,'12','One')
        with self.assertRaises(ValueError):
            t.verify_submitter(row,'13','One')
        row['files']['governance/contributors.json']=None
        with self.assertRaises(ValueError):
            t.verify_submitter(row,'12','One')

    def test_remote_commands_and_private_fallback(self):
        import tempfile
        from argparse import Namespace
        original = self.api
        def service(path,data=None,missing=False):
            if path == 'repos/'+t.REPO:
                return dict(id=1512867277, permissions=dict(push=True))
            if '/commits/' in path:
                return dict(sha='a'*40)
            if '/contents/governance/' in path:
                body = self.rows if 'changes.json' in path else self.config
                return dict(type='file',encoding='base64',content=base64.b64encode(
                    json.dumps(body).encode()).decode(),sha='a'*40)
            if '/contents/contributors?' in path:
                return [dict(name='user12.json')]
            if path.endswith('?ref='+'a'*40):
                path = path.partition('?')[0]+'?ref=Notifications'
            return original(path,data,missing)
        def call(command='Check',ids=None,private=False):
            return t.remote(Namespace(command=command,ids=ids or [],expected='12',read_only=private))
        with patch.object(t,'api',service),tempfile.TemporaryDirectory() as tmp,patch.object(
                Path,'home',return_value=Path(tmp)):
            pending=call(private=True)['Unseen']
            self.assertIn('C645092098413N01',pending)
            call('Delivered',pending,True)
            self.assertFalse(call(private=True)['Unseen'])
            self.assertFalse(self.db)
            self.assertEqual(call()['Role'],'Contributor')
            self.assertEqual(call()['Unseen'],pending)
            call('Delivered',pending)
            self.assertFalse(call()['Unseen'])
            self.assertFalse(call('Status')['Registered'][0]['Unseen'])
            call('Acknowledged',pending)
            self.assertEqual(call()['Acknowledged'],pending)

    def test_stale_rename_verification(self):
        self.sync()
        old = copy.deepcopy(self.db)
        self.user='12','Renamed'
        def stale(path,data=None,missing=False):
            value = self.api(path,data,missing)
            if data:
                self.db=old
            return value
        with patch.object(t,'api',stale), self.assertRaisesRegex(ValueError,'verify receipt'):
            self.sync()

    def test_receipt_and_new_classifications_use_lower_camel(self):
        self.assertEqual(t.receipt_path('12'), 'contributors/user12.json')
        a = dict(ContributorId='12',Username='One',Agent='Example',
                 ChangeType='codeReview',Generation='g1',System='taskBoard')
        row = dict(id='C101010101010N01',Attribution=a)
        self.assertEqual(t.attribution(row, self.config), a)
        a['System'] = 'TaskBoard'
        with self.assertRaisesRegex(ValueError, 'LCC'):
            t.attribution(row,self.config)


    def test_request_provenance_is_distinct_from_submitter(self):
        row = copy.deepcopy(self.rows[-1])
        row['Attribution'] = dict(ContributorId='58309536',Username='jdnm25',Agent='dot',
                                  ChangeType='testing',Generation='shared',System='tests')
        request = dict(requesterId='246554485',requesterUsername='That1Gunner560',
                       evidenceSource='S123456789012N01')
        row['requestProvenance'] = request
        self.assertEqual(t.history([row],self.config,{'requesterId':'246554485'})[0]['requestProvenance'],request)
        self.assertEqual(t.history([row],self.config,{'ContributorId':'58309536'})[0]['requestProvenance'],request)
        self.assertEqual(t.history([row],self.config,{'requesterId':'58309536'}),[])
        self.assertIsNone(t.history(self.rows,self.config,{})[-1]['requestProvenance'])
        t.verify_submitter(row,'58309536','jdnm25')
        with self.assertRaises(ValueError):
            t.verify_submitter(row,'246554485','That1Gunner560')
        row['files']['governance/contributors.json'] = None
        with self.assertRaises(ValueError):
            t.verify_submitter(row,'58309536','jdnm25')

    def test_request_provenance_shape_and_unrecorded(self):
        self.assertIsNone(t.request_provenance({}))
        for value in (None,{},dict(requesterId='not-numeric',requesterUsername='That1Gunner560',evidenceSource='S123456789012N01'),
                      dict(requesterId='246554485',requesterUsername='bad name',evidenceSource='S123456789012N01'),
                      dict(requesterId='246554485',requesterUsername='That1Gunner560',evidenceSource='S001'),
                      dict(requesterId='246554485',requesterUsername='That1Gunner560',evidenceSource='S123456789012N01',approved=True)):
            with self.subTest(value=value), self.assertRaises(ValueError):
                t.request_provenance({'requestProvenance':value})

    def test_request_evidence_needs_exact_public_comment_reference(self):
        url='https://github.com/That1Gunner560/BondaiHarness/issues/12#issuecomment-12345'
        row=dict(kind='reference',origin=url,requestEvidence=dict(requesterId='246554485',
                 requesterUsername='That1Gunner560',origin=url))
        self.assertEqual(t.request_evidence(row),row['requestEvidence'])
        for invalid in ('https://example.com/issues/12#issuecomment-12345',
                        'https://github.com/That1Gunner560/BondaiHarness/issues/12',
                        url+'?secret=x'):
            bad=copy.deepcopy(row);bad['origin']=bad['requestEvidence']['origin']=invalid
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):t.request_evidence(bad)
        row['kind']='owner'
        with self.assertRaises(ValueError):t.request_evidence(row)
