from pathlib import Path
import sys, json, tempfile, unittest, types, hashlib
from unittest.mock import Mock
root=Path(__file__).resolve().parent
src=Path('C:/IALD/projetos_pyhton/IALD')
stage=root/'stage'
def stub(name,**kwargs):
    m=sys.modules[name]=types.ModuleType(name)
    vars(m).update(kwargs)
    return m
def load(folder,name):
    m=stub(name)
    path=folder/(name+'.py')
    exec(compile(path.read_bytes(),str(path),'exec'),vars(m))
    return m
noop=lambda *a,**k:None
identity=lambda x:x
stub('requests')
stub('iald_jev_control')
stub('iald_monthly_wallet',Wallet=None,TERMINAL_STATUSES=())
stub('iald_memoria_canonica',payload_tokens=None)
stub('iald_motores',CPT=1)
stub('iald_task_session',NAMES=frozenset())
stub('iald_task_bridge',encode_task_result=None)
stub('iald_task_policy',DEEPSEEK_REVISION='test')
stub('iald_router_media_view',project_system_messages=identity)
stub('iald_app_memory',project_messages=identity,thread_target=identity,http_call=lambda _,fn,*a,**kw:fn(*a,**kw))
stub('iald_routing_metrics',stamp=noop)
stub('private_media_store',contains_refs=noop,contains_media=noop,reject_worker_media=noop,MediaError=ValueError)
wallet=load(src,'iald_wallet_runtime')
budget=load(src,'iald_orcamento')
p=load(stage,'iald_app_providers')
s=load(stage,'iald_app_spend')
p.adapter=lambda provider:types.SimpleNamespace(load_mimo=lambda:'fixture')
flash='mimo-v2.6-flash'
pro='mimo-v2.6-pro'
usage=dict(prompt_tokens=1000,completion_tokens=10,total_tokens=1010,prompt_tokens_details=dict(cached_tokens=700))
messages=[dict(role='system',content='fixed '*25000),dict(role='user',content='test')]
class Response:
    status_code=200
    def __init__(self,model,counts):
        self.model,self.counts=model,counts
    def iter_lines(self,**kw):
        yield 'data: '+json.dumps(dict(model=self.model,usage=self.counts,choices=[dict(delta=dict(content='ok'),finish_reason='stop')]))
        yield 'data: [DONE]'
    def close(self):pass

class Pilot(unittest.TestCase):
    def setUp(self):
        folder=tempfile.TemporaryDirectory(dir=root)
        self.addCleanup(folder.cleanup)
        self.ev=p.Evaluation(folder.name)
        self.ev.save=Mock()
        self.task=Mock()
        with wallet.bind(self.task):
            self.account=s.PublicAccount(folder.name,'a'*64,1,2,3)
    def call(self,model=None,reply=None,counts=usage):
        post=Mock(return_value=Response(reply or model or pro,counts))
        prefix=hashlib.sha256(messages[0]['content'].encode()).hexdigest()
        data=list(self.ev.stream('mimo',messages,[],None,memory_sha256=prefix,model_id=model,http_post=post,spending=self.account))
        record=self.ev.save.call_args.args[0]
        self.assertEqual(record['memory_sha256'],prefix)
        self.assertEqual(post.call_count,1,record)
        body=post.call_args.kwargs['json']
        self.assertEqual(body['messages'],messages)
        self.assertEqual(body['thinking'],{'type':'enabled'})
        self.assertNotIn('tools',body)
        self.assertEqual(body['model'],model or pro)
        self.assertIn(model or pro,str(data))
        with self.account.guard._connect() as db:
            row,=db.execute('SELECT model,cap,actual,status FROM calls').fetchall()
        self.assertEqual(row[0],model or pro)
        self.assertEqual(record['model'],row[0])
        self.assertEqual(self.task.begin_call.call_args.args[-1],row[0])
        return record,row,body
    def test_flash(self):
        record,row,body=self.call(flash)
        self.assertEqual(record['status'],'completed')
        self.assertAlmostEqual(row[1],(p.admission_input_bound(body)*.14+131072*.28)/1e6,14)
        self.assertAlmostEqual(row[2],.00004676,14)
        self.assertEqual(row[3],'settled')
        self.assertEqual(self.task.settle.call_args.args[1:],(row[2],'measured'))
    def test_default(self):
        record,row,_=self.call()
        self.assertAlmostEqual(row[2],.00014172,14)
        self.assertEqual(record['status'],'completed')
        self.assertNotIn(flash,p.MODELS)
    def test_wrong_identity(self):
        record,row,_=self.call(flash,reply=pro)
        self.assertEqual(record['error_code'],'unexpected_provider_model')
        self.assertEqual(row[1],row[2])
    def test_missing_usage(self):
        record,row,_=self.call(flash,counts=None)
        self.assertEqual(row[1],row[2])
        self.assertNotEqual(record['status'],'completed')
    def test_rejections(self):
        for kind in ('image_url','video_url','input_audio','text'):
            with self.assertRaises(ValueError):
                next(self.ev.stream('mimo',[dict(role='user',content=[dict(type=kind)])],[],None,memory_sha256='x',model_id=flash))
        for tools,names in [([{}],()),([],('task',))]:
            with self.assertRaises(ValueError):
                next(self.ev.stream('mimo',messages,tools,None,memory_sha256='x',model_id=flash,task_tool_names=names))
        for provider,model in [('deepseek',flash),('kimi',flash),('mimo','other')]:
            with self.assertRaises(ValueError):p.model_spec(provider,model)
        self.ev.save.assert_not_called()
    def test_reservation_checks(self):
        body=dict(model=flash,messages=messages,max_completion_tokens=10)
        for extra in [dict(tools=[]),dict(model='other'),dict(max_completion_tokens=131073)]:
            with self.assertRaises(budget.BudgetError):self.account.before('mimo',body|extra,200000)
        self.account.before('mimo',body,200000)
        with self.assertRaises(budget.BudgetError):self.account.settle(p.usage_cost('mimo',usage))
        self.account.settle(p.usage_cost('mimo',usage,model_id=flash))
        self.account.close()
    def test_cache(self):
        for hit,amount in [(0,.14),(1000000,.0028)]:
            u=dict(prompt_tokens=1000000,completion_tokens=0,total_tokens=1000000,prompt_tokens_details=dict(cached_tokens=hit))
            self.assertAlmostEqual(p.usage_cost('mimo',u,model_id=flash)['cost_estimate_usd'],amount)
        with self.assertRaises(ValueError):p.usage_cost('mimo',dict(u,prompt_tokens_details=dict(cached_tokens=1000001)),model_id=flash)
if __name__=='__main__':unittest.main(verbosity=2)
