from pathlib import Path
from datetime import datetime, timezone
from unittest.mock import MagicMock as Mock, patch
import json, sys, hashlib, unittest, tempfile
from types import SimpleNamespace
root=Path(__file__).resolve().parent
stage=root/'stage'
sys.path.insert(0,str(stage))
for name in ('monthly_wallet','router_media_view','bootstrap_intent','app_memory','task_policy','execution_guide','adaptive_routing','routing_metrics','media_budget','pilot'):
    sys.modules['iald_'+name]=Mock()
import iald_jev_control as c
import iald_wallet_runtime as wallet
import iald_auto_router as r
from iald_auto_router import task_policy as t, router_media_view as view
model='jev-1.16.0'
legacy='jev-1.13.0'
stamp='2026-12-31T23:59:59.999999Z'
next_year='2027-01-01T00:00:00Z'
def answer(keys):
    choice=next(iter(keys))
    return dict(type='choice',confidence=1,choice=choice,probabilities={k:int(k==choice) for k in keys})

class Offline(unittest.TestCase):
    def setUp(self):
        r.backend=Mock()
        self.backend=r.backend.return_value
        self.backend.availability.return_value={'status':'ready'}
        self.backend._key.return_value='synthetic'
        self.row=dict(utc=stamp,status='selected',requested_model=model,model=model)
    def health(self,*rows):
        return r._available(lambda:rows)
    def test_manifest(self):
        for name,record in json.loads((root/'manifest.json').read_bytes()).items():
            blob=(stage/name).read_bytes()
            self.assertEqual(hashlib.sha256(blob).hexdigest(),record['stage'])
            if name.endswith('.py'):
                compile(blob,name,'exec')
                self.assertNotIn(legacy.encode(),blob)
                self.assertEqual(hashlib.sha256((Path('C:/IALD/projetos_pyhton/IALD')/name).read_bytes()).hexdigest(),record['original'])
    def test_probe(self):
        self.assertTrue(self.health())
        self.assertTrue(r.available() and r.catalog_available())
        self.assertTrue(self.health(self.row))
    def test_disabled(self):
        self.backend.availability.return_value={'status':'disabled'}
        self.assertFalse(self.health(self.row))
    def test_missing_probe(self):
        with patch.object(r,'ROOT',root):
            self.assertFalse(self.health(self.row))
            self.assertFalse(self.health(dict(self.row,model=legacy)))
    def test_changed_probe(self):
        d=json.loads((root.parent/'JEV_PROBE.json').read_bytes())
        for field,value in [('model',legacy),('status','failed'),('input_tokens',True),('timestamp','invalid'),('http_status',403),('response_sha256','a'*64)]:
            with patch.object(Path,'read_bytes',return_value=json.dumps(dict(d,**{field:value})).encode()):
                self.assertFalse(self.health(self.row))
    def test_legacy(self):
        self.assertFalse(self.health(dict(self.row,model=legacy)))
        self.assertFalse(self.health(dict(self.row,requested_model=legacy)))
        self.assertTrue(self.health(dict(self.row,utc='2026-01-01T00:00:00Z',model=legacy)))
    def test_connection(self):
        failed=dict(self.row,status='failed_or_uncertain',error_type='Timeout')
        self.assertFalse(self.health(failed,self.row))
        refusal=dict(failed,error_type='BudgetRefusal',connection_health=dict(status='response_received',http_status=200,model=model,response_sha256='a'*64))
        self.assertTrue(self.health(refusal,self.row))
        refusal['connection_health']['model']=legacy
        self.assertFalse(self.health(refusal,self.row))
    def test_permissions(self):
        self.assertFalse(r.manual_allowed({'active':True},'synthetic'))
        self.assertFalse(r.allowed({'bloqueado':True},'synthetic'))
        with self.assertRaises(ValueError):r.choose('fixture',[])
    def test_schema(self):
        body=dict(model=model,state={},questions=c.questions())
        c.check_payload(body)
        with self.assertRaises(c.ControlError):c.check_payload(dict(body,model=legacy))
        with self.assertRaises(c.ControlError):c.check_payload(dict(body,state={'s':'x'*32001}))
        with self.assertRaises(c.ControlError):c.resolve({},['mimo'],'test',False)
        with self.assertRaises(ValueError):r.parse_answer(dict(model=model,answers=dict(executor=answer(['other']))),['mimo'])
    def test_clock(self):
        self.assertEqual(c.input_rate(datetime.fromisoformat('2026-12-31T21:00:00-03:00')),0.042)
        with self.assertRaises(ValueError):c.input_rate(datetime(2026,12,31))
        with self.assertRaises(ValueError):c.input_cost(True,.021)
    def simulate(self,at=stamp,returned=model,count=336,change=False):
        task=Mock()
        task.routing_state.return_value={}
        t.model_identities.return_value={'mimo':'fixture'}
        t.automatic_candidates.side_effect=lambda x:x
        t.eligible_managers.side_effect=lambda x,*a:x
        t.tool_managers.side_effect=lambda x:x
        t.executor_criteria.return_value={'mimo':'fixture'}
        t.delivery_steps.return_value=[]
        t.capability_catalog.return_value={}
        r.routing_metrics.partition.return_value={}
        r.routing_metrics.category.return_value='test'
        r.bootstrap_intent.classify.return_value=None
        r.execution_guide.VERSION='fixture'
        r.execution_guide.routing_guide.return_value={}
        r.execution_guide.strategy_question.return_value={'criteria':{'direct':'fixture'}}
        r.execution_guide.resolve_strategy.return_value={}
        r.adaptive_routing.select.return_value=('mimo',{})
        r.observations=Mock(return_value={})
        view.assert_public_body=Mock()
        view.routing_state.return_value=None
        view.prepare_body.side_effect=lambda body,*a:body
        sys.modules['iald_pilot'].attach.return_value=None
        sys.modules['iald_pilot'].allowed.return_value=False
        contract=dict(release='test',schema=c.SCHEMA,source_sha256='1'*64)
        snapshot=SimpleNamespace(jev_control=contract,check=lambda:{},routing_memory=lambda:('fixture',dict(release='test',release_source_sha256='1'*64)))
        def respond(*args,**kwargs):
            body=kwargs['json']
            self.assertEqual(body['model'],model)
            answers={k:answer(q['criteria']) for k,q in body['questions'].items()}
            return SimpleNamespace(status_code=200,json=lambda:dict(model=returned,answers=answers,usage=dict(input_tokens=count,output_tokens=900)))
        r.app_memory.http_call=Mock(side_effect=respond)
        with tempfile.TemporaryDirectory(dir=root) as tmp, wallet.bind(task),patch.object(c,'contract_state',side_effect=[contract,dict(contract,release='changed') if change else contract]),patch.object(r,'datetime',wraps=datetime) as clock:
            clock.now.return_value=datetime.fromisoformat(at)
            try:
                r.choose('fixture',['mimo'],root=Path(tmp),post=Mock(),science_snapshot=snapshot)
            except ValueError as exc:
                if returned==model and type(count) is int and not change:raise
                self.assertRegex(str(exc),'unverified_router_model|Invalid routing usage|Canonical control changed')
            r.app_memory.http_call.assert_called_once()
            receipt,=r.report(Path(tmp))
            self.assertEqual(task.begin_call.call_args.args[1:],(receipt['reservation_usd'],'jev',model))
            self.assertEqual(receipt['reservation_usd'],c.input_cost(receipt['admission']['request_bytes'],receipt['input_usd_per_million']))
            self.assertEqual(task.settle.call_args.args[0],task.begin_call.call_args.args[0])
            if type(count) is int and returned==model:
                self.assertEqual(task.settle.call_args.args[1:],(receipt['estimated_cost_usd'],'measured'))
            else:
                self.assertEqual(len(task.settle.call_args.args),1)
                self.assertEqual(receipt['estimated_cost_usd'],receipt['reservation_usd'])
            return receipt
    def test_promo(self):
        result=self.simulate()
        self.assertEqual(result['estimated_cost_usd'],0.000007056)
        self.assertEqual(result['status'],'selected')
        self.assertFalse(result['control']['authorization_granted'])
    def test_normal(self):
        self.assertEqual(self.simulate(next_year)['estimated_cost_usd'],0.000014112)
    def test_old_response(self):
        self.assertEqual(self.simulate(returned=legacy)['status'],'failed_or_uncertain')
    def test_invalid_usage(self):
        self.assertEqual(self.simulate(count=True)['status'],'failed_or_uncertain')
    def test_control_change(self):
        self.assertEqual(self.simulate(change=True)['status'],'failed_or_uncertain')

if __name__=='__main__':
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(Offline)
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    (root/'tests.json').write_bytes(json.dumps(dict(tests=result.testsRun,passed=result.wasSuccessful(),manifest_sha256=hashlib.sha256((root/'manifest.json').read_bytes()).hexdigest(),errors=[str(t) for t,_ in result.errors+result.failures]),indent=2).encode())
    sys.exit(not result.wasSuccessful())
