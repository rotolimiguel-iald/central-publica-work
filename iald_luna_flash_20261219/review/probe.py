from pathlib import Path
import json, hashlib,difflib,os
h=lambda f:hashlib.sha256(Path(f).read_bytes()).hexdigest()
a=Path('C:/IALD/projetos_pyhton/IALD')
rows=json.loads(Path('stage.json').read_bytes())
diff=''
for r in rows:
 k=r['key']; f=Path('stage')/k; b=a/k
 assert f.resolve()==Path(r['source']) and h(f)==r['after'] and (h(b) if os.path.lexists(b) else None)==r['before'], k
 compile(f.read_bytes(),k,'exec')
 diff+=''.join(difflib.unified_diff(b.read_text('utf-8').splitlines(True) if b.exists() else [],f.read_text('utf-8').splitlines(True),'original/'+k,'stage/'+k))
assert len(rows)==10 and diff==Path('stage.diff').read_text('utf-8')
pins={name+'_sha256':h(name+'.json') for name in ['stage','API','VISION']}
pins={k.lower():v for k,v in pins.items()}
pins.update(diff_sha256=h('stage.diff'),install_sha256=h('install.py'),suite_sha256=h('stage_test_responses.py'))
assert pins['stage_sha256']=='9d665e4e277df9a8bffce2e4820f43c330f31de9c570425cf6d03c12fd042748'
api=json.loads(Path('API.json').read_bytes())
assert all(x['status']=='PASS' for k in ['openai','mimo'] for x in api[k]) and json.loads(Path('VISION.json').read_bytes())['status']=='PASS'
results=[]
import sys,ast,types
from unittest.mock import Mock,patch
from types import SimpleNamespace as NS
sys.path.insert(0,str(Path('stage').resolve()))
import stage_test_responses as t
import iald_task_policy as policy
for q,want in [('oi',True),('haja luz',False),('prove um teorema',False),('pesquise na web',False)]:
 assert policy.flash_candidate([dict(role='user',content=q)])==want
assert not policy.flash_candidate(t.payload()['messages'])
app_memory=sys.modules['iald_app_memory']=Mock()
app_memory.project_messages=app_memory.thread_target=lambda x:x
app_memory.http_call=app_memory.call=lambda label,fn,*args,**kwargs:fn(*args,**kwargs)
sys.modules['iald_memoria_canonica']=Mock()
import iald_motores,iald_orcamento as b
task_session=NS(NAMES=set())
auth_log=log_request=Mock()
LLAMA_URL='offline'
AGENT_KEEPALIVE_SEC=2
AGENT_MAX_RESULT_CHARS=10000
_ROTULO_FERRAMENTA={}
def _com_keepalive(fn):
 yield from ()
 return fn()
loop=next(n for n in ast.parse(Path('stage/iald_web_server.py').read_bytes()).body if getattr(n,'name','')=='agent_loop')
exec(compile(ast.Module([loop],[]),'loop','exec'))
cfg=NS(timeout=10,janela=1050000,provedor='openai',precos=lambda m:(.1,.01,.5,.125),cota_usuario_usd=1,cota_global_usd=2)
b.input_estimates=lambda p:(100,100)
guard=Mock()
acc=b.ReservedAccount(guard,Mock(),cfg,'fixture',False,t.a.MODEL)
adapter=t.a.ResponsesAdapter('fixture')
motor=iald_motores.AdaptadorAgente(cfg,t.payload(),'offline',{},acc,True,adapter)
tool=Mock(return_value='result')
with patch.object(t.a.requests.Session,'post',side_effect=[t.upstream(t.complete(t.R,t.CALL)),t.upstream(t.complete(t.TEXT))]) as post:
 out=list(agent_loop(t.payload()['messages'],motor=motor,ferramentas=[t.TOOL],max_voltas=2,executar=tool))
 print(post.call_count,tool.call_count,guard.settle.call_count,out[-3:])
 assert tool.call_count==1 and guard.settle.call_count==2 and 'abc' in ''.join(out)
 assert post.call_args.kwargs['json']['input'][-1]['type']=='function_call_output'
 assert post.call_args.kwargs['json']['input'][2]==t.R
for model in ['other',t.a.MODEL+'-other']:
 with patch.object(t.a.requests.Session,'post',return_value=t.upstream(t.complete(t.TEXT,model=model))):
  charges=[]
  try:
   r=list(iald_motores.transmitir(lambda:t.a.ResponsesAdapter('fixture')(t.payload()),charges.append))
   status='returned'
  except Exception as ex:status=type(ex).__name__
  print(model,len(charges),status)

  results.append([model,len(charges),status])
assert results==[['other',1,'AdapterError'],['gpt-6-luna-other',1,'returned']]
with patch.object(t.a.requests.Session,'post',side_effect=[t.upstream(t.complete(t.CALL,model=t.a.MODEL+'-other')),t.upstream(t.complete(t.TEXT))]):
 tool.reset_mock()
 motor.enviar=t.a.ResponsesAdapter('fixture')
 list(agent_loop(t.payload()['messages'],motor=motor,ferramentas=[t.TOOL],max_voltas=2,executar=tool))
 assert tool.call_count==1
print(results,tool.call_count)
