from pathlib import Path
import json, hashlib,difflib,os
h=lambda f:hashlib.sha256(Path(f).read_bytes()).hexdigest()
a=Path('C:/IALD/projetos_pyhton/IALD')
rows=json.loads(Path('stage3.json').read_bytes())
diff=''
for r in rows:
 k=r['key']; f=Path('stage3')/k; b=a/k
 assert f.resolve()==Path(r['source']) and h(f)==r['after'] and (h(b) if os.path.lexists(b) else None)==r['before'], k
 compile(f.read_bytes(),k,'exec')
 diff+=''.join(difflib.unified_diff(b.read_text('utf-8').splitlines(True) if b.exists() else [],f.read_text('utf-8').splitlines(True),'original/'+k,'stage/'+k))
assert len(rows)==10 and diff==Path('stage3.diff').read_text('utf-8')
pins={name+'_sha256':h(('stage3' if name=='stage' else name)+'.json') for name in ['stage','API','VISION']}
pins={k.lower():v for k,v in pins.items()}
pins.update(diff_sha256=h('stage3.diff'),install_sha256=h('install.py'),suite_sha256=h('stage3_test_responses.py'))
assert pins['stage_sha256']=='947334ca81996878c8ba785ca49ad101f01595f6a5a6f67ce20eaa124d2029a7'
api=json.loads(Path('API.json').read_bytes())
assert all(x['status']=='PASS' for k in ['openai','mimo'] for x in api[k]) and json.loads(Path('VISION.json').read_bytes())['status']=='PASS'
results=[]
import sys,ast,types
from unittest.mock import Mock,patch
from types import SimpleNamespace as NS
sys.path.insert(0,str(Path('stage3').resolve()))
sys.path.insert(1,str(Path.cwd()))
import stage3_test_responses as t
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
loop=next(n for n in ast.parse(Path('stage3/iald_web_server.py').read_bytes()).body if getattr(n,'name','')=='agent_loop')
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
assert all(n==0 and status=='AdapterError' for model,n,status in results)
assert guard.settle.call_count==2
for event in [t.complete(t.CALL,model=t.a.MODEL+'-other'),t.complete(t.CALL,model='other'),dict(type='response.failed',response=dict(model='other',usage=t.U)),t.complete(t.CALL,dict(t.CALL,call_id='b'))]:
 with patch.object(t.a.requests.Session,'post',return_value=t.upstream(event)) as p:
  tool.reset_mock()
  guard=Mock()
  motor.conta=b.ReservedAccount(guard,Mock(),cfg,'fixture',False,t.a.MODEL)
  motor.enviar=t.a.ResponsesAdapter('fixture')
  try:list(agent_loop(t.payload()['messages'],motor=motor,ferramentas=[t.TOOL],max_voltas=2,executar=tool))
  except t.a.AdapterError as exc: print(str(exc))
  assert not tool.called and not p.call_args.kwargs['json']['parallel_tool_calls']
  if event['response']['model']!=t.a.MODEL:assert not guard.settle.called
user=dict(role='user',content='oi')
for content,want in [('ui',True),('ui '+iald_motores.MARCA_LUPA,False)]:
 assert policy.flash_candidate([dict(role='system',content=content),user])==want
assert not policy.flash_candidate([user,user])
decision=dict(work_path='answer',scientific_mode='other',low_confidence=False,memory_action='use_loaded')
for confidence,want in [(.699,False),(.7,True)]:
 assert policy.flash_decision('conversation',decision,dict(strategy='direct',confidence=confidence),'new')==want
assert pins['install_sha256']==json.loads(Path('review/REVIEW.json').read_bytes())['install_sha256']
print('OK')
import subprocess,re
suite_counts={}
for label in ['responses','luna','flash']:
 path=Path('stage3_test_'+label+'.py')
 pins[label+'_test_sha256']=h(path)
 wrapper="""import runpy,tempfile,sys
from pathlib import Path
original=tempfile.TemporaryDirectory
def local(*a,**kw):
 kw['dir']=str(Path('review').resolve())
 return original(*a,**kw)
tempfile.TemporaryDirectory=local
sys.argv=sys.argv[1:]
runpy.run_path(sys.argv[0],run_name='__main__')
"""
 proc=subprocess.run([sys.executable,'-P','-B','-X','utf8','-c',wrapper,str(path)],capture_output=True)
 log=proc.stderr.decode('utf8')
 print(label,proc.returncode,log[-380:])
 assert proc.returncode==0
 suite_counts[label]=int(re.search(r'Ran (\d+) tests',log)[1])
assert suite_counts==dict(responses=13,luna=11,flash=7)
doc=dict(status='PASS',**pins,revision=2,tests=dict(files=10,baseline=9,new_absent=1,diff_exact=True,offline_suites=suite_counts,serial_loop=dict(rounds=2,tools=1,settlements=2,encrypted_replay=True),identity=results,invalid_model_tool_calls=0,wrong_failed_usage_rejected=True,web_parallel_rejected=True,initial_system=True,search_excluded=True,confidence_boundary=[0.699,0.7],installer_unchanged=True),findings=[],limits=['SSE, ferramenta, ACOM e guard simulados no loop. Carteira sintetica nas suites. Sem rede ou servidor.', 'Politica de iPhone e JEV em codigo, sem aparelho ou conversa real. API e VISION sao recibos anteriores. install.py apenas leitura.', 'A reserva anterior ao replay nao mede separadamente o raciocinio reenviado. Nao se inferem custo faturado nem garantia de janela.'])
