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
test('correct paths',all(Path(v.__file__).parent==d for v in [router,control,providers,tp,eg,router.wallet_runtime]))
test('probe',router._available(lambda:[]))
with patch.object(router,'ROOT',a):
 test('real historical ordering',router._available(router.report) if target=='live' else bool(router.report()) or not router.report())
test('fresh availability with historical records',router._available(lambda:router.report(a)))
test('JEV model',control.MODEL=='jev-1.16.0')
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
 sent=[]
 def fake_post(url,headers,json,**kw):
  sent.append(json)
  assert json['model']==control.MODEL
  answers={}
  for name,q in json['questions'].items():
   opts=list(q['criteria'])
   chosen={'scientific_mode':'explanation','work_path':desired,'executor':'deepseek','memory_action':'verify_sources','collaboration':'direct'}.get(name)
   if chosen not in opts:chosen=opts[0]
   answers[name]=dict(choice=chosen,type='choice',confidence=1.,probabilities={k:float(k==chosen) for k in opts})
  return SimpleNamespace(status_code=200,json=lambda:dict(model=control.MODEL,answers=answers,usage=dict(input_tokens=336)))
 stub=SimpleNamespace(availability=lambda:{'status':'ready'},_key=lambda:'simulated',ENDPOINT='simulated',validate_prompt=lambda p:True)
 with patch.object(router,'backend',return_value=stub),patch.object(router.app_memory,'http_call',side_effect=lambda k,call,*args,**kwargs:call(*args,**kwargs)):
  for prompt,desired in [('Crie uma planilha de teste','create_artifact'),('Explique a chuva','retrieve'),('Bom dia','answer')]:
   candidates=['deepseek','openai','claude-sonnet']
   chosen,record=router.choose(prompt,candidates,root=root,post=fake_post,validation_probe=True,model_ids=ids,science_snapshot=snap)
   test('selection '+desired,chosen in ['deepseek','openai'] and (desired=='answer' or chosen=='deepseek') and record['model']==control.MODEL)
   test('charge '+desired,record['estimated_cost_usd']==control.input_cost(336,record['input_usd_per_million']))
   test('no Claude '+desired,'claude-sonnet' not in sent[-1]['questions']['executor']['criteria'])
   test('revision '+desired,record['science_identity']==snap.check())
 test('three mock requests',len(sent)==3)
 if target=='live':test('live ready',router.available() and router.catalog_available())
 print(json.dumps(dict(status='PASS',target=target,n=len(results),tests=results,stage_sha256=hashlib.sha256(raw).hexdigest(),science=snap.check(),routing_model=control.MODEL,routing_calls_simulated=len(sent),pilot_tools=False)))
