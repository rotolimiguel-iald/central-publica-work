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

def deny(event, args):
 if event in ('socket.connect', 'socket.getaddrinfo','socket.sendto','socket.sendmsg'):raise PermissionError("offline")
sys.addaudithook(deny)
import iald_operator_bench as op
ctx=op.routing_context({'admin':True,'classe_usuario':'operador'},'luiz')
assert ctx
with tempfile.TemporaryDirectory() as td:
 root=Path(td)
 snap=ScienceSnapshot.capture(a/'iald_nucleo_fixo.json')
 simple='Traduza para inglês: O dia está bonito.'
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
   opts=[prefer,'claude-sonnet']+(['kimi','nativa'] if owner else [])
   choice,receipt=router.choose(q,opts,operator_context=ctx if owner else None,root=root,post=fake_post,model_ids={'openai':tp.LUNA_RESPONSES} if prefer=='openai' else None,science_snapshot=snap,pilot_user='luiz' if owner else None,flash_text=True)
   test('route '+str(i),choice==prefer and receipt['selected_model']==expected and receipt['science_identity']==snap.check() and len(sent)==i+1)
   test('charge '+str(i),receipt['estimated_cost_usd']==control.input_cost(336,receipt['input_usd_per_million']))
   test('no Claude '+str(i),'claude-sonnet' not in sent[-1]['questions']['executor']['criteria'])
   test('eligible managers '+str(i),not owner or sent[-1]['state']['iald_control'] is not None and 'kimi' not in receipt['candidates'] and 'nativa' not in receipt['candidates'])
   router.route_instruction(receipt)

print(json.dumps(dict(status='PASS',cases=len(sent),checks=len(results),network='offline',scope='synthetic role, no account data, mock JEV, no provider')))
