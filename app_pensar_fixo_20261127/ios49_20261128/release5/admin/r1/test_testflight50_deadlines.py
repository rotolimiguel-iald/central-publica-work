"""Synthetic TestFlight 50 fixtures. All mutable paths are inside this admin directory."""
import copy
import json
import tempfile
import unittest
from contextlib import ExitStack
from pathlib import Path
from unittest.mock import patch
import update_testflight50_deadlines as writer

D = Path(__file__).resolve().parent
OBS = '2025-01-10T13:00:00Z'
BUILD = '5.0 (50)'

def encode(value):
    return json.dumps(value, ensure_ascii=False).encode()

def group(name, kind, count, label, exact):
    return dict(name=name, type=kind, status='Em testes', testers=count, expiry_label=label, exact_expiry=exact)

class AdminFixtures(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(dir=D)
        self.folder = Path(tmp.name).resolve()
        self.assertEqual(self.folder.parent, D)
        self.addCleanup(tmp.cleanup)
        stack = self.enterContext(ExitStack())
        for key, name in dict(TARGET='deadlines.json', DISTRIBUTION='DISTRIBUTION.json',
                              PLAN='ADMIN_PLAN.json', RESULT='RESULT.json').items():
            stack.enter_context(patch.object(writer, key, self.folder/name))
        self.input = dict(build=BUILD, observed_utc=OBS, groups=[
            group('IALD Piloto','external',8,'Expira em 82 dias',None),
            group('IALD Equipe','internal',2,'1 de fevereiro','2025-02-01T11:30:00-03:00')])
        self.previous = []
        for name in ('IALD Equipe','IALD Piloto'):
            self.previous.append(encode(dict(build='4.1 (47)', label=f'IALD 4.1 (47) — {name}',
                observed_utc='2025-01-01T13:00:00Z', status='Em testes', testers=1,
                expires_at='2025-01-31T12:00:00Z', custom='metadado anterior')))
        self.parts = [b' \r\n{"checked_at" : 123, "items": {\r\n "testflight_internal" : ',
            b', "outro" : {"x":"testflight_external: }", "k" : 1.0},\r\n "testflight_external": ',
            b'}, "comentario": "\\u0061"}\r\n']
        self.baseline = self.parts[0]+self.previous[0]+self.parts[1]+self.previous[1]+self.parts[2]
        writer.TARGET.write_bytes(self.baseline)

    def test_mask_and_independent_group_measurements(self):
        raw = writer.render(self.baseline, encode(self.input))
        items = json.loads(raw)['items']
        a, b = items['testflight_internal'], items['testflight_external']
        self.assertEqual((a['testers'], b['testers']), (2,8))
        self.assertEqual(a['expires_at'], '2025-02-01T11:30:00-03:00')
        self.assertIsNone(b['expires_at'])
        self.assertNotIn('expires_on', b)
        self.assertEqual(b['expiry_label'], 'Expira em 82 dias')
        self.assertEqual(b['custom'], 'metadado anterior')
        self.assertEqual(b['source_reference']['sha256'],writer.digest(encode(self.input)))
        self.assertEqual(a['source_reference'], b['source_reference'])
        # Compare the independent original byte segments around both JSON objects.
        self.assertTrue(raw.startswith(self.parts[0]) and raw.endswith(self.parts[2]))
        decoder = json.JSONDecoder()
        body = raw.decode()[len(self.parts[0]):]
        _, end = decoder.raw_decode(body)
        self.assertTrue(body[end:].encode().startswith(self.parts[1]))
        _, end2 = decoder.raw_decode(body[end+len(self.parts[1]):])
        self.assertEqual(body[end+len(self.parts[1])+end2:].encode(), self.parts[2])

    def test_calendar_date_and_timezone_precision(self):
        g=self.input['groups'][0]
        g.update(exact_expiry='2025-04-03', expiry_label='3 de abril', testers=0)
        row = lambda: json.loads(writer.render(self.baseline,encode(self.input)))['items']['testflight_external']
        self.assertEqual(row()['reported_expiry_date'],g['exact_expiry'])
        self.assertNotIn('expires_on',row())
        self.assertIsNone(row()['expires_at'])
        g['date_timezone']='UTC'
        self.assertEqual((row()['expires_on'],row()['date_timezone']),('2025-04-03','UTC'))
        self.assertIsNone(row()['expires_at'])

    def test_incomplete_or_contradictory_distribution(self):
        for path, invalid in [
            (('build',),'4.1 (50)'), (('observed_utc',),'2025-01-10'), (('observed_utc',),'2999-01-01T00:00Z'),
            (('observed_utc',),'2025-01-10T14:00:00+01:00'), (('groups',),[]),
            (('groups',0,'status'),''), (('groups',1,'status'),None),
            (('groups',0,'name'),'IALD Equipe'), (('groups',0,'type'),'internal'),
            (('groups',0,'testers'),True), (('groups',0,'testers'),-1), (('groups',0,'testers'),'6'),
            (('groups',0,'build'),'5.0 (49)'), (('groups',0,'exact_expiry'),'em 90 dias'),
            (('groups',0,'exact_expiry'),'2025-02-22T12:00:00'), (('groups',0,'exact_expiry'),'2025-02-30'),
            (('groups',1,'exact_expiry'),'2025-01-01T00:00:00Z')]:
            with self.subTest(path=path, invalid=invalid), self.assertRaises((ValueError,KeyError)):
                receipt=copy.deepcopy(self.input)
                node=receipt
                for k in path[:-1]: node=node[k]
                node[path[-1]]=invalid
                writer.render(self.baseline,encode(receipt))
        del self.input['groups'][0]['exact_expiry']
        with self.assertRaises(KeyError): writer.observed_groups(encode(self.input))

    def test_duplicate_key_and_newer_baseline(self):
        receipt=encode(self.input)
        with self.assertRaises(ValueError): writer.observed_groups(b'{"build":"5.0 (50)",'+receipt[1:])
        with self.assertRaises(ValueError): writer.render(self.baseline.replace(b'(47)',b'(51)'),receipt)
        with self.assertRaises(ValueError): writer.render(self.baseline.replace(b'2025-01-01',b'2025-01-11'),receipt)

    def test_missing_receipt_and_optimistic_guards(self):
        with self.assertRaises(FileNotFoundError): writer.prepare()
        self.assertFalse(writer.PLAN.exists())
        writer.DISTRIBUTION.write_bytes(encode(self.input))
        plan_hash=writer.prepare()
        self.assertEqual(writer.prepare(), plan_hash)
        with self.assertRaises(ValueError): writer.apply('0'*64)
        writer.DISTRIBUTION.write_bytes(encode(self.input)+b' ')
        with self.assertRaises(ValueError): writer.apply(plan_hash)
        writer.DISTRIBUTION.write_bytes(encode(self.input))
        writer.TARGET.write_bytes(self.baseline+b'\n')
        with self.assertRaises(ValueError): writer.apply(plan_hash)
        self.assertFalse(writer.RESULT.exists())
        self.assertEqual(writer.TARGET.read_bytes(), self.baseline+b'\n')

    def test_transaction_backup_and_replay(self):
        writer.DISTRIBUTION.write_bytes(encode(self.input))
        plan_hash=writer.prepare()
        self.assertEqual(writer.TARGET.read_bytes(),self.baseline)
        writer.apply(plan_hash)
        result=json.loads(writer.RESULT.read_bytes())
        self.assertEqual(result['plan_sha256'],plan_hash)
        self.assertEqual(result['after_sha256'],writer.digest(writer.TARGET.read_bytes()))
        self.assertEqual(Path(result['backup']).read_bytes(),self.baseline)
        with self.assertRaises(ValueError): writer.apply(plan_hash)

    def test_transaction_rolls_back_both_files(self):
        receipt=encode(self.input)
        after=writer.render(self.baseline,receipt)
        tmp=self.folder/'staged'
        tmp.write_bytes(after)
        def changed(): raise ValueError('synthetic drift before commit')
        with self.assertRaisesRegex(ValueError,'synthetic drift'):
            writer.commit_pair(tmp,self.baseline,after,{'synthetic':True},changed)
        self.assertFalse(writer.RESULT.exists())
        self.assertEqual(writer.TARGET.read_bytes(),self.baseline)


    def test_pending_group_is_outside_the_mask(self):
        self.input['groups'][0]['status']='Aguardando revisão'
        receipt=encode(self.input)
        after=writer.render(self.baseline,receipt)
        self.assertTrue(after.endswith(self.parts[1]+self.previous[1]+self.parts[2]))
        self.assertTrue(after.startswith(self.parts[0]))
        writer.DISTRIBUTION.write_bytes(receipt)
        writer.prepare()
        self.assertEqual(json.loads(writer.PLAN.read_bytes())['keys'],['testflight_internal'])
        self.input['groups']=self.input['groups'][1:]
        self.assertTrue(writer.render(self.baseline,encode(self.input)).endswith(
            self.parts[1]+self.previous[1]+self.parts[2]))

    def test_pending_internal_testing_external_and_none_testing(self):
        self.input['groups'][1]['status']='Processando'
        after=writer.render(self.baseline,encode(self.input))
        self.assertTrue(after.startswith(self.parts[0]+self.previous[0]+self.parts[1]))
        self.input['groups'][0]['status']='Aguardando revisão'
        with self.assertRaisesRegex(ValueError,'No observed group'):
            writer.render(self.baseline,encode(self.input))

    def test_partial_transaction_then_external_observation(self):
        with patch.object(writer,'RELEASE',self.folder), patch.object(writer,'D',self.folder), patch.object(writer,'SOURCE_SHA',None):
            self.input['groups'][0]['status']='Aguardando revisão'
            r1=self.folder/'DISTRIBUTION_R1.json'
            r1.write_bytes(encode(self.input))
            writer.select_receipt(r1.name)
            writer.apply(writer.prepare())
            first_result=writer.RESULT
            self.assertEqual(json.loads(first_result.read_bytes())['changed_keys'],['testflight_internal'])
            first=writer.TARGET.read_bytes()
            self.assertTrue(first.endswith(self.parts[1]+self.previous[1]+self.parts[2]))
            self.input['observed_utc']='2025-01-11T14:00Z'
            self.input['groups'][0]['status']='Em testes'
            self.input['groups'][1]['exact_expiry']=None
            r2=self.folder/'DISTRIBUTION_R2.json'
            r2.write_bytes(encode(self.input))
            writer.select_receipt(r2.name)
            writer.apply(writer.prepare())
            self.assertNotEqual(first_result,writer.RESULT)
            self.assertTrue(first_result.exists())
            self.assertEqual(json.loads(writer.RESULT.read_bytes())['changed_keys'],['testflight_external'])
            second=writer.TARGET.read_bytes()
            self.assertEqual(first.split(self.parts[1])[0],second.split(self.parts[1])[0])
            self.assertEqual(json.loads(second)['items']['testflight_internal']['expires_at'],'2025-02-01T11:30:00-03:00')
            with self.assertRaisesRegex(ValueError,'already current'): writer.prepare()
            with self.assertRaisesRegex(ValueError,'Unexpected receipt'): writer.select_receipt('../DISTRIBUTION.json')

if __name__ == '__main__':
    unittest.main(verbosity=2)
