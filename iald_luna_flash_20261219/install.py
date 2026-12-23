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
a=Path('C:/IALD/projetos_pyhton/IALD')
engine=c/'iald_jev_kernel_ram_20261215/release/wallet_install.py'
pilot=get(c/'iald_v418_20261217/pilot/PLAN.json')
need(sha(engine)==pilot['engine_sha256'] and sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize,'ENGINE')
e=types.ModuleType('engine');e.__file__=str(engine)
exec(compile(engine.read_bytes(),str(engine),'exec'),e.__dict__)
need(e.APP==a,'PATH')
tx,m=e.runtime()
paths={'iald_motores.py','iald_orcamento.py','iald_memoria_canonica.py','iald_app_spend.py','iald_app_providers.py','iald_openai_responses.py','iald_task_policy.py','iald_execution_guide.py','iald_auto_router.py','iald_web_server.py'}
action,version,review_ref,verify_ref,plan_hash,review_hash,verify_hash=sys.argv[1:]
need(action in ('preflight','apply') and re.fullmatch('stage[0-9]*',version),'ACTION')
plan=w/(version+'.json')
review=w/review_ref
verify=w/verify_ref
need(sha(plan)==plan_hash and sha(review)==review_hash and sha(verify)==verify_hash,'PINS')
rows=get(plan)
need(len(rows)==len(paths) and {r['key'] for r in rows}==paths,'SCOPE')
newrow,=[r for r in rows if r['before'] is None]
new=a/newrow['key']
need(new.name=='iald_openai_responses.py' and newrow['after']==sha(w/version/new.name),'ADAPTER')
targets=[(a/r['key'],w/version/r['key'],r['before'],r['after']) for r in rows if r['before']]
nucleus=a/'iald_nucleo_fixo.json'
science=get(nucleus)['science_snapshot']
need(sha(nucleus)==pilot['science_sha256'],'SCIENCE')
need(get(w/'VISION.json')['status']=='PASS' and all(v['status']=='PASS' for k in ('mimo','openai') for v in get(w/'API.json')[k]),'API')
need(get(review)['api_sha256']==sha(w/'API.json') and get(review)['diff_sha256']==sha(w/(version+'.diff')),'REVIEW_PINS')
need(get(nucleus)['selected_science_identity']['release']=='v418','RELEASE')
untouched={f:sha(a/f) for f in e.R4_KEYS if f not in paths}
def guard(active):
 for file,h in [(plan,plan_hash),(review,review_hash),(verify,verify_hash)]:
  need(sha(file)==h,'PIN_CHANGED')
 for file in (review,verify):
  doc=get(file)
  need(doc['stage_sha256']==plan_hash and doc['status']=='PASS','NOT_APPROVED')
 need(sha(nucleus)==pilot['science_sha256'] and sha(Path(science['path']))==science['sha256'],'SCIENCE')
 for path,h in untouched.items():need(sha(a/path)==h,'PILOT_PIN')
 for row in rows:
  stage=w/version/row['key']
  need(str(stage)==row['source'] and sha(stage)==row['after'],'STAGE')
  if stage.suffix=='.py':compile(stage.read_bytes(),str(stage),'exec')
  dest=a/row['key']
  wanted=row['after'] if active else row['before']
  if wanted is None:need(not os.path.lexists(dest),'PROBE_CONFLICT')
  else:need(sha(dest)==wanted,'FILE_CHANGED_'+dest.name)
def main():
 guard(False)
 agg=e.snapshot(a)
 need(len(m._listeners())==len(m._web_processes())==1,'IDENTITY')
 current=m._web_processes()[0]
 need(current.pid==m._listeners()[0].pid and m._has_script(current.parent(),a/'start_iald_web.ps1'),'WRONG_PROCESS')
 need(not (w/'INSTALL_INTENT.json').exists(),'ALREADY_STARTED')
 tag=tx.stamp()
 backups=tx.backups_for(targets,tag)
 need(all(not os.path.lexists(x) for x in backups.values()),'BACKUP_CONFLICT')
 if action=='preflight':
  print('PASS preflight, idle, active listener',current.pid)
  return
 state=dict(plan_sha256=plan_hash,review_sha256=review_hash,verify_sha256=verify_hash,stamp=tag,
            financial_before=agg,backups=[str(b) for b in backups.values()],science_sha256=sha(nucleus))
 def note(name,**kw):e.emit(w/(name+'.json'),dict(state,**kw))
 def before():
  guard(False);e.unchanged(agg,e.snapshot(a))
 def after():
  guard(True)
  for file,_,h,_ in targets:need(sha(backups[file])==h,'BACKUP')
  e.unchanged(agg,e.snapshot(a))
 def rollback(quiet):
  quiet()
  tx.restore(targets,backups,quiet)
  if os.path.lexists(new):
   need(sha(new)==newrow['after'],'EXTERNAL_CHANGE')
   quiet()
   new.rename(new.with_name(new.name+'.disabled_'+tag))
  guard(False)
 def proof(owner,active):
  receipt=m.await_restart(owner,timeout=240)
  need(receipt['status']=='PASS' and receipt['http_status']==200 and receipt['new_web_pid']!=owner['old_web_pid'],'HEALTH')
  pid=receipt['new_web_pid']
  regs=list((a/'.iald_runtime/pilot').glob('startup_'+str(pid)+'_*.json'))
  regs=[f for f in regs if f.stat().st_mtime>=state['started']-2]
  reg,=regs
  guard(active)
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
   tmp=new.with_name(new.name+'.tmp_'+tag)
   tx.copy_new(w/version/new.name,tmp,newrow['after'])
   quiet();tmp.rename(new)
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
   after()
   identity=e._recover_startup(owner,after,rollback,control)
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
