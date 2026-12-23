import json, time, os, sys, hashlib, tempfile, sqlite3, datetime, ast
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace
w=Path(__file__).resolve().parent
a=Path('C:/IALD/projetos_pyhton/IALD')
target=sys.argv[1]
d=a if target=='live' else w/target
sys.path[:0]=[str(d),str(a)]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def test(name,result):
 if not result:raise RuntimeError(name)
 results.append(name)
results=[]
raw=(w/(sys.argv[2]+'.json')).read_bytes()
rows=json.loads(raw)
for row in rows:
 test('sha '+row['key'],sha(d/row['key'])==row['after'])
 if row['key'].endswith('.py'):compile((d/row['key']).read_bytes(),row['key'],'exec')
import iald_auto_router as router,iald_jev_control as control,iald_app_providers as providers
import iald_task_policy as tp,iald_execution_guide as eg,iald_routing_metrics as metrics,iald_motores as engines
from iald_science_snapshot import ScienceSnapshot
import iald_openai_responses as adapter, iald_auto_recovery as recovery, iald_orcamento as budget
import iald_pilot,iald_task_session as ts,iald_app_memory as am
from unittest.mock import Mock
import re,threading,requests
test('correct paths',all(Path(v.__file__).parent==d for v in [router,providers,tp,eg,adapter,budget,engines]))
with patch.object(router,'ROOT',a):
 test('JEV availability',router._available(lambda:router.report(a)) and control.MODEL=='jev-1.16.0')
for dt,rate in [('2026-12-31T23:59:59+00:00',.021),('2027-01-01T00:00:00+00:00',.042)]:
 test(dt,control.input_cost(1000000,control.input_rate(datetime.datetime.fromisoformat(dt)))==rate)
test('invalid response rejected',not router._available(lambda:[dict(utc=datetime.datetime.now(datetime.UTC).isoformat(),requested_model=control.MODEL,status='selected',model='wrong')]))
test('historical report is not activation',not router._available(lambda:[dict(utc=datetime.datetime.now(datetime.UTC).isoformat(),requested_model=control.MODEL,status='failed_or_uncertain')]))
test('DeepSeek version',providers.MODELS['deepseek']['model_version']==tp.DEEPSEEK_REVISION=='DeepSeek-V4.1-Flash-1214' and providers.MODELS['deepseek']['model']=='deepseek-flash')
test('fresh aliases and billing',providers.usage_cost('deepseek',dict(prompt_tokens=1000000,prompt_cache_hit_tokens=500000,completion_tokens=1000000,total_tokens=2000000))['cost_estimate_usd']==1.353)
test('no Claude auto',tp.automatic_candidates(['claude-sonnet','claude-haiku','deepseek'])==['deepseek'])
test('mimo pro',providers.MODELS['mimo']['model']=='mimo-v2.6-pro')
ids={'openai':'gpt-5.6-luna'}
cap=tp.capability_catalog(['deepseek','openai','kimi','mimo'],ids)
test('no tools with thinking for Luna',not any(cap['openai'][k] for k in ['source_tools','task_manager','artifact_tools','text_delegation']))
test('Luna text', 'openai' in tp.eligible_managers(['deepseek','openai'],'conversation'))
test('Luna guard',all('openai' not in tp.eligible_managers(['deepseek','openai'],task) for task in tp.TASKS if task!='conversation'))
test('DeepSeek revision advertised',cap['deepseek']['documented_revision']==tp.DEEPSEEK_REVISION)
test('scope',not cap['deepseek']['operator_bench'] and cap['deepseek']['app_tool_limit_per_turn']==providers.MAX_TOOLS)
with tempfile.TemporaryDirectory() as td:
 root=Path(td)
 path=root/'.iald_runtime/app_evaluation/metrics.sqlite3';path.parent.mkdir(parents=True)
 db=sqlite3.connect(path);db.execute('create table turns(data text)')
 counts=dict(image=0,video=0,audio=0)
 row=dict(status='completed',provider='deepseek',model='deepseek-flash',task='research',modality_counts=counts,task_source=metrics.VERSION,elapsed_seconds=0.1,calls=[dict(cost_estimate_usd=.03)])
 db.executemany('insert into turns values(?)',[(json.dumps(v),) for v in [row,dict(row,documented_revision='DeepSeek-V4.1-Flash-1017'),dict(row,documented_revision=tp.DEEPSEEK_REVISION,elapsed_seconds=2.7)]])
 db.commit();db.close()
 stats=router.observations(['deepseek'],root,task='research',modality_counts=counts)['providers']['deepseek']
 test('historical observations isolated',stats['paired_samples']==1 and stats['median_seconds']==2.7)
 snap=ScienceSnapshot.capture(a/'iald_nucleo_fixo.json')
 test('v418',snap.check()['release']=='v418' and len(snap.routing_memory()[0])==8000)

 test('same fixed prefix',hashlib.sha256(snap.prefix.encode()).hexdigest()==json.loads((w/'PAIR_INTENT.json').read_bytes())['memory_sha256'])
 tree=ast.parse((d/'iald_web_server.py').read_text('utf-8-sig'))
 env=dict(iald_motores=engines,AGENT_KEEPALIVE_SEC=2,task_session=ts,MAX_AGENT_LOOPS=4,LLAMA_URL='unused',_ROTULO_FERRAMENTA={},task_bridge=providers,app_memory=am,req_lib=requests,app_recovery=recovery,AGENT_MAX_RESULT_CHARS=2000,log_request=Mock(),auth_log=Mock(),json=json,threading=threading,time=time)
 def wait(fn,**kwargs):
  if False:yield
  return fn()
 env['_com_keepalive']=wait
 for node in tree.body:
  if isinstance(node,ast.FunctionDef) and node.name in ('agent_loop','_enable_luna_responses'):
   exec(compile(ast.Module(body=[node],type_ignores=[]),'web','exec'),env)
 cfg=engines.carregar_config({'IALD_OPENAI_MODELO':'gpt-5.6-luna','IALD_OPENAI_MODELO_OPERADOR':'gpt-5.6-luna','IALD_OPENAI_ESFORCO_PENSAR':'none'}.get)
 cfg.modelo=cfg.modelo_operador='gpt-5.6-luna'
 cfg.url_base='https://api.openai.com/v1'
 env['_enable_luna_responses'](cfg)
 test('server upgrade',cfg.modelo==cfg.modelo_operador==tp.LUNA_RESPONSES==engines.LUNA6 and engines.chat_thinking_effort(cfg,cfg.modelo)=='low')
 test('no tools implicit',not tp.tool_managers(['openai']) and tp.tool_managers(['openai'],dict(openai=cfg.modelo))==['openai'])
 test('Luna reasoning scope',tp.capability_catalog(['openai'],dict(openai=cfg.modelo))['openai']['task_manager'] and not tp.capability_catalog(['openai'],dict(openai=cfg.modelo),worker=True)['openai']['task_manager'])
 test('Luna 6 short and long',abs(engines.luna6_cost(272001,0,0,cfg.precos(cfg.modelo),{})-.06800025)<1e-8)
 test('manual pro',providers.model_spec('mimo')['model']=='mimo-v2.6-pro')
 simple='Traduza para inglês: O dia está bonito.'
 def user(q):return dict(role='user',content=q)
 test('pilot narrow inclusion',all(tp.flash_candidate([user(q)]) for q in [simple,'Quem é o autor da TGL?','Olá!']))
 system=dict(role='system',content='Orientações de chat da IALD.')
 test('first message from iOS',tp.flash_candidate([system,user(simple)]))
 test('search disabled for flash',not tp.flash_candidate([dict(system,content=engines.MARCA_LUPA),user(simple)]))
 test('no short science proxy',not any(tp.flash_candidate([user(q)]) for q in ['Haja luz','Explique TGL','Resuma em uma frase: a TGL.','Resolva a gravidade quântica','Análise do escritório','Calcule 2+2','E depois?','Qual é o valor da Meia-Nat? Explique a derivação.']))
 test('context kept on Pro',not tp.flash_candidate([user('TGL'),user('Oi')]) and not tp.flash_candidate([user([dict(type='image_url')])]))
 sent=[]
 def fake_post(url,headers,json,**kw):
  sent.append(json)
  assert json['model']==control.MODEL
  answers={}
  for name,q in json['questions'].items():
   opts=list(q['criteria'])
   chosen={'scientific_mode':mode,'work_path':desired,'executor':prefer,'memory_action':mem,'collaboration':'direct'}.get(name)
   if chosen not in opts:chosen=opts[0]
   answers[name]=dict(choice=chosen,type='choice',confidence=1.,probabilities={k:float(k==chosen) for k in opts})
  return SimpleNamespace(status_code=200,json=lambda:dict(model=control.MODEL,answers=answers,usage=dict(input_tokens=336)))
 stub=SimpleNamespace(availability=lambda:{'status':'ready'},_key=lambda:'simulated',ENDPOINT='simulated',validate_prompt=lambda p:True)
 with patch.object(router,'backend',return_value=stub),patch.object(router,'available',return_value=True),patch.object(iald_pilot,'allowed',side_effect=lambda user,feature:user=='luiz'),patch.object(iald_pilot,'is_pinned',return_value=False),patch.object(router.wallet_runtime,'routing_begin',return_value=None),patch.object(router.app_memory,'http_call',side_effect=lambda k,call,*args,**kwargs:call(*args,**kwargs)):
  for i,(prefer,q,owner,mem,desired,mode,expected) in enumerate([
    ('mimo',simple,True,'use_loaded','answer','other',tp.FLASH),
    ('mimo',simple,False,'use_loaded','answer','other','mimo-v2.6-pro'),
    ('mimo',simple,True,'verify_sources','answer','other','mimo-v2.6-pro'),
    ('mimo','Haja Luz',True,'use_loaded','answer','other','mimo-v2.6-pro'),
    ('mimo',simple,True,'use_loaded','answer','mathematical_solution','mimo-v2.6-pro'),
    ('mimo',simple,True,'use_loaded','retrieve','other','mimo-v2.6-pro'),
    ('mimo','Crie uma planilha',True,'use_loaded','create_artifact','other','mimo-v2.6-pro'),
    ('openai','Pesquise nas fontes',True,'verify_sources','retrieve','explanation',tp.LUNA_RESPONSES),
    ('openai','Crie uma planilha',False,'use_loaded','create_artifact','other',tp.LUNA_RESPONSES),
    ('deepseek','Analise o relatório',False,'use_loaded','answer','other','deepseek-flash')]):
   opts=[prefer,'claude-sonnet']
   choice,receipt=router.choose(q,opts,root=root,post=fake_post,model_ids={'openai':cfg.modelo} if prefer=='openai' else None,science_snapshot=snap,pilot_user='luiz' if owner else None,flash_text=True)
   test('route '+str(i),choice==prefer and receipt['selected_model']==expected and receipt['science_identity']==snap.check() and len(sent)==i+1)
   test('charge '+str(i),receipt['estimated_cost_usd']==control.input_cost(336,receipt['input_usd_per_million']))
   test('no Claude '+str(i),'claude-sonnet' not in sent[-1]['questions']['executor']['criteria'])
   router.route_instruction(receipt)
 fixtures=dict(__file__=str(w/'adapter/test_responses.py'))
 exec((w/'adapter/test_responses.py').read_text('utf-8').split('class Tests')[0],fixtures)
 session=Mock()
 session.post.side_effect=[fixtures['upstream'](fixtures['complete'](fixtures['R'],fixtures['CALL'])),fixtures['upstream'](fixtures['complete'](fixtures['TEXT']))]
 acc=Mock()
 tool=Mock(return_value='abc')
 base=fixtures['payload']()
 base['messages'][0]['content']=snap.prefix
 base['reasoning_effort']='low'
 engine=engines.AdaptadorAgente(cfg,base,adapter.URL,{},acc,enviar=adapter.ResponsesAdapter('synthetic-no-key'),provedor='openai')
 with patch.object(adapter.requests,'Session',return_value=session),patch.object(am,'http_call',side_effect=lambda k,call,*args,**kwargs:call(*args,**kwargs)),patch.object(am,'call',side_effect=lambda k,call,*args,**kwargs:call(*args,**kwargs)),patch.object(am,'tool_result',return_value=None):
  output=list(env['agent_loop'](base['messages'],motor=engine,ferramentas=[fixtures['TOOL']],executar=tool))
 test('web agent two calls',session.post.call_count==2 and acc.uso.call_count==2 and acc.iniciar_chamada.call_count==2 and tool.call_count==1)
 test('web agent stream',any('abc' in str(f) for f in output) and '[DONE]' in output[-1])
 test('web agent confidential',all('opaque-fixture' not in str(f) for f in output))
 for idx,c in enumerate(session.post.call_args_list):
  z=c.kwargs['json']
  test('web agent full '+str(idx),z['input'][0]['content']==snap.prefix and not z['store'] and z['reasoning']['effort']=='low' and z['truncation']=='disabled' and not z['parallel_tool_calls'])
 test('encrypted reasoning continued',z['input'][-1]['type']=='function_call_output' and z['input'][-3]['encrypted_content']=='opaque-fixture')
 if target=='live':test('actual routing available',router.available() and router.catalog_available())
 print(json.dumps(dict(status='PASS',target=target,n=len(results),tests=results,stage_sha256=hashlib.sha256(raw).hexdigest(),science=snap.check(),routing_model=control.MODEL,routing_calls_simulated=len(sent))))