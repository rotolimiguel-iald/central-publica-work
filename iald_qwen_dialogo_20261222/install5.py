"""Targeted rollout via the existing web supervisor. Never manages any other service."""
from pathlib import Path
import os, sys, types, json, hashlib, re, time
def need(b,code):
 if not b: raise RuntimeError(code)
def sha(f):
 need(f.resolve(strict=True)==f and f.is_file() and not f.is_symlink(),'UNSAFE_PATH')
 return hashlib.sha256(f.read_bytes()).hexdigest()
def get(f):return json.loads(f.read_bytes())
w=Path(__file__).resolve().parent
c=w.parent
prior=c/'iald_nativa_qwen_20261222'
a=Path('C:/IALD/projetos_pyhton/IALD')
engine=c/'iald_jev_kernel_ram_20261215/release/wallet_install.py'
pilot=get(c/'iald_v418_20261217/pilot/PLAN.json')
need(sha(engine)==pilot['engine_sha256'] and sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize,'ENGINE')
e=types.ModuleType('engine');e.__file__=str(engine)
exec(compile(engine.read_bytes(),str(engine),'exec'),e.__dict__)
need(e.APP==a,'PATH')
tx,m=e.runtime()
paths={'iald_web_server.py'}
action,version,review_ref,verify_ref,plan_hash,review_hash,verify_hash=sys.argv[1:]
need(version=='stage5' and action in ('preflight','apply') and re.fullmatch('stage[0-9]*',version),'ACTION')
plan=w/(version+'.json')
serial=version[5:]
review=w/('review/REVIEW'+serial+'.json')
verify=w/('VERIFIED'+serial+'.json')
need(review_ref=='review/REVIEW'+serial+'.json' and verify_ref=='VERIFIED'+serial+'.json','LABELS')
need(review_hash!=verify_hash and not review.samefile(verify),'DISTINCT')
def test_evidence():
 doc=get(verify)
 need(doc['target']==version and doc['suite_sha256']==sha(w/('verify'+serial+'.py')),'TEST_TARGET')
 tests=doc['tests']
 need(isinstance(tests,list) and doc['n']==len(tests) and
       {'tool barrier','no repeat on disconnect','blank is not success','private owner only',
       'max window','no markup dispatch','release untouched','intro does not match compound'}<=set(tests),'TEST_COVERAGE')
 check_gpu()
def check_gpu():
 import urllib.request
 gate=get(prior/'GPU_REVIEW.json')
 run=prior/'max01/RUN.json'
 pins=get(prior/'ACTIVE_GPU.json')
 need(gate['status']=='PASS' and sha(prior/'maxgpu.py')==gate['controller_sha256'] and sha(run)==pins['run']['sha256'],'GPU_PIN')
 need(sha(prior/'max01/READY.json')==pins['ready']['sha256'] and not (prior/'max01/RESTORED.json').exists(),'GPU_STATE')
 op=urllib.request.build_opener(urllib.request.ProxyHandler({}))
 def read_local(endpoint):
  with op.open('http://127.0.0.1:18855/'+endpoint,timeout=6) as r:
   need(r.status==200 and r.url=='http://127.0.0.1:18855/'+endpoint,'LOCAL_ONLY')
   return json.load(r)
 slot,=read_local('slots')
 props=read_local('props')
 need(not slot['is_processing'] and slot['n_ctx']==1048576 and props['model_alias']==get(run)['alias'],'TRIAL_CHANGED_OR_BUSY')
 need(read_local('lora-adapters')[0]['scale']==1,'ADAPTER_CHANGED')

test_evidence()
need(sha(plan)==plan_hash and sha(review)==review_hash and sha(verify)==verify_hash,'PINS')
rows=get(plan)
need(len(rows)==len(paths) and {r['key'] for r in rows}==paths,'SCOPE')
need(all(r['before'] for r in rows),'BEFORE')
targets=[(a/r['key'],w/version/r['key'],r['before'],r['after']) for r in rows if r['before']]
nucleus=a/'iald_nucleo_fixo.json'
science=get(nucleus)['science_snapshot']
need(sha(nucleus)==pilot['science_sha256'],'SCIENCE')
need(get(review)['install_sha256']==sha(Path(__file__).resolve()) and get(review)['diff_sha256']==sha(w/(version+'.diff')),'REVIEW_PINS')
need(get(nucleus)['selected_science_identity']['release']=='v418','RELEASE')
untouched={f:sha(a/f) for f in e.R4_KEYS if f not in paths}
def verify_runtime(active):
 need(sha(nucleus)==pilot['science_sha256'] and sha(Path(science['path']))==science['sha256'],'SCIENCE')
 for path,h in untouched.items():need(sha(a/path)==h,'PILOT_PIN')
 for dest,_,original,replacement in targets:
  need(sha(dest)==(replacement if active else original),'FILE_CHANGED_'+dest.name)
def guard(active):
 verify_runtime(active)
 test_evidence()
 for file,h in [(plan,plan_hash),(review,review_hash),(verify,verify_hash)]:
  need(sha(file)==h,'PIN_CHANGED')
 for file in (review,verify):
  doc=get(file)
  need(doc['stage_sha256']==plan_hash and doc['status']=='PASS','NOT_APPROVED')
 for row in rows:
  stage=w/version/row['key']
  need(str(stage)==row['source'] and sha(stage)==row['after'],'STAGE')
  if stage.suffix=='.py':compile(stage.read_bytes(),str(stage),'exec')
def main():
 guard(False)
 agg=e.snapshot(a)
 need(len(m._listeners())==len(m._web_processes())==1,'IDENTITY')
 current=m._web_processes()[0]
 need(current.pid==m._listeners()[0].pid and m._has_script(current.parent(),a/'start_iald_web.ps1'),'WRONG_PROCESS')
 need(not (w/'R5_INSTALL_INTENT.json').exists(),'ALREADY_STARTED')
 tag=tx.stamp()
 backups=tx.backups_for(targets,tag)
 need(all(not os.path.lexists(x) for x in backups.values()),'BACKUP_CONFLICT')
 if action=='preflight':
  print('PASS preflight, idle, active listener',current.pid)
  return
 state=dict(plan_sha256=plan_hash,review_sha256=review_hash,verify_sha256=verify_hash,stamp=tag,
            financial_before=agg,backups=[str(b) for b in backups.values()],science_sha256=sha(nucleus))
 def note(name,**kw):e.emit(w/('R5_'+name+'.json'),dict(state,**kw))
 def before():
  guard(False);e.unchanged(agg,e.snapshot(a))
 def after():
  guard(True)
  for file,_,h,_ in targets:need(sha(backups[file])==h,'BACKUP')
  e.unchanged(agg,e.snapshot(a))
 def rollback(quiet):
  try:
   quiet()
   tx.restore(targets,backups,quiet)
   quiet();verify_runtime(False)
  except BaseException as problem:
   note('RESTORE_PENDING',reason=type(problem).__name__)
   raise
 def proof(owner,active):
  receipt=m.await_restart(owner,timeout=240)
  need(receipt['status']=='PASS' and receipt['http_status']==200 and receipt['new_web_pid']!=owner['old_web_pid'],'HEALTH')
  pid=receipt['new_web_pid']
  regs=list((a/'.iald_runtime/pilot').glob('startup_'+str(pid)+'_*.json'))
  regs=[f for f in regs if f.stat().st_mtime>=state['started']-2]
  reg,=regs
  verify_runtime(active)
  e.verify_registration(get(reg),pid,[dict(key=k,after=sha(a/k)) for k in e.R4_KEYS])
  boot,=[f for f in (a/'.iald_runtime/pilot').glob('lean_'+str(pid)+'_*_boot.json') if f.stat().st_mtime>=state['started']-2]
  b=get(boot)
  need(b['pid']==pid and b['ready'] is True and b['release']=='v418' and b['manifest']==science['sha256'] and b['blocks']>0,'BOOT')
  receipt.update(boot=b,registration=sha(reg))
  return receipt
 state['started']=time.time()
 note('INSTALL_INTENT')
 quiet=m.assert_quiesced
 with m.stopped_web(before) as owner:
  try:
   quiet();before()
   tx.apply_frozen(targets,backups,tag,quiet)
   after();quiet()
   note('BYTES',verified=True)
   owner['resume_allowed']=True
  except BaseException:
   rollback(quiet);owner['resume_allowed']=True
   note('RESTORED_BEFORE_START')
   raise
 try:
  result=proof(owner,True)
 except BaseException as ex:
  note('UNVERIFIED',reason=type(ex).__name__)
  control={'phase':'preflight','supervisor_held':False}
  try:
   def recovery_check():
    verify_runtime(True)
    for file,_,h,_ in targets:need(sha(backups[file])==h,'BACKUP')
    e.unchanged(agg,e.snapshot(a))
   recovery_check()
   identity=e._recover_startup(owner,recovery_check,rollback,control)
   recovered=proof(identity,False)
   note('ROLLBACK',receipt=recovered)
  except BaseException as recovery_error:
   note('RECOVERY_PENDING',reason=type(recovery_error).__name__,recovery=control)
   raise
  raise
 note('WEB_STARTED',receipt=result)
 final=e.snapshot(a)
 note('INSTALLED',receipt=result,matched=agg==final,financial_after=final)
 print('PASS',result['new_web_pid'],result['boot'],agg==final)
if __name__=='__main__':main()
