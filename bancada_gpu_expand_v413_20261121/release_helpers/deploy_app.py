from pathlib import Path
from datetime import datetime,timezone
import os,sys,json,hashlib,uuid
W=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(W))
import activity
A=Path(r'C:\IALD\projetos_pyhton\IALD')
UPDATE=A/'canonical_releases/v410_608b7108977e/continuous_update'
sys.path.insert(0,str(UPDATE))
from maintenance import stopped_web,assert_quiesced,await_restart
from continuous_update_adapter import Adapter
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(name,data):
 p=W/'release'/name;raw=(json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode('utf8')
 if p.exists():
  if p.read_bytes()!=raw:raise RuntimeError('Receipt already exists with different content: '+name)
  return
 t=p.with_name(p.name+'.tmp_'+uuid.uuid4().hex)
 with t.open('xb') as f:f.write(raw);f.flush();os.fsync(f.fileno())
 if t.read_bytes()!=raw:raise RuntimeError('Receipt verification failed')
 t.rename(p)
def copy(src,dest,expected):
 data=src.read_bytes()
 if hashlib.sha256(data).hexdigest()!=expected:raise RuntimeError('Source changed')
 with dest.open('xb') as f:f.write(data);f.flush();os.fsync(f.fileno())
 if sha(dest)!=expected:raise RuntimeError('Copy mismatch')
def main():
 activity.check()
 planfile=W/'release'/'APP_PLAN.json';raw=planfile.read_bytes();plan=json.loads(raw)
 recovery=sys.argv[1]=='--recover';reviewed=sys.argv[2] if recovery else sys.argv[1]
 if hashlib.sha256(raw).hexdigest()!=reviewed:raise RuntimeError('Reviewed plan hash mismatch')
 rows=plan['files'];names={'iald_bench_catalog.py','iald_operator_bench.py'}
 if {Path(x['destination']).name for x in rows}!=names or len(rows)!=2:raise RuntimeError('Unexpected app targets')
 for r in rows:
  d=Path(r['destination']);s=Path(r['source'])
  if d.parent!=A or d.is_symlink() or s.is_symlink() or not s.resolve().is_relative_to(W):raise RuntimeError('Path mismatch')
  if sha(d) not in ({r['before'],r['after']} if recovery else {r['before']}) or sha(s)!=r['after']:raise RuntimeError('Baseline mismatch')
  compile(s.read_bytes(),str(d),'exec')
 adapter=Adapter(UPDATE/'config.json')
 if recovery:
  record=json.loads((W/'release'/'APP_RECOVERY_CONTEXT.json').read_bytes())
  if record['plan_sha256']!=reviewed:raise RuntimeError('Recovery plan changed')
  for r in rows:
   backup=Path(record['backups'][r['destination']]);d=Path(r['destination'])
   if backup!=d.with_name(d.name+'.bak_gpu2_'+record['stamp']) or sha(backup)!=r['before']:raise RuntimeError('Recovery backup mismatch')
  recover(rows,record['backups'],record['identity'],adapter,record['stamp']);return
 def quiet():
  if not adapter.quiet():raise RuntimeError('Active app tasks; no interruption')
 quiet(); stamp=datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S_%f');backups={}
 save('APP_INSTALL_INTENT.json',dict(plan_sha256=reviewed,stamp=stamp))
 with stopped_web(quiet) as ident:
  try:
   for r in rows:
    assert_quiesced();d=Path(r['destination'])
    if sha(d)!=r['before']:raise RuntimeError('Concurrent change')
    bak=d.with_name(d.name+'.bak_gpu2_'+stamp);copy(d,bak,r['before']);backups[str(d)]=str(bak)
   save('APP_RECOVERY_CONTEXT.json',dict(plan_sha256=reviewed,stamp=stamp,backups=backups,identity=ident))
   for r in rows:
    assert_quiesced();d=Path(r['destination']);s=Path(r['source'])
    if sha(d)!=r['before'] or sha(s)!=r['after']:raise RuntimeError('Concurrent change')
    t=d.with_name(d.name+'.tmp_'+stamp);copy(s,t,r['after'])
    if sha(d)!=r['before'] or sha(t)!=r['after']:raise RuntimeError('Concurrent change before replacement')
    os.replace(t,d)
   if not all(sha(r['destination'])==r['after'] for r in rows):raise RuntimeError('Installed mismatch')
   save('APP_INSTALLED.json',dict(plan_sha256=reviewed,backups=backups));ident['resume_allowed']=True
  except BaseException:
   try:
    for r in reversed(rows):
     assert_quiesced();d=Path(r['destination'])
     if sha(d)==r['after']:
      t=d.with_name(d.name+'.restore_'+stamp);copy(Path(backups[str(d)]),t,r['before'])
      if sha(d)!=r['after'] or sha(t)!=r['before']:raise RuntimeError('Rollback CAS mismatch')
      os.replace(t,d)
   finally:
    ident['resume_allowed']=all(sha(r['destination'])==r['before'] for r in rows)
    if not ident['resume_allowed']:save('APP_RECOVERY_INHERITED_SUSPENSION.json',dict(supervisor_pid=ident['supervisor_pid'],supervisor_created=ident['supervisor_created'],stamp=stamp))
   save('APP_ROLLBACK.json',dict(restored=ident['resume_allowed'],backups=backups));raise
 save('APP_INITIAL_WINDOW_RELEASED.json',dict(supervisor_pid=ident['supervisor_pid'],supervisor_created=ident['supervisor_created'],stamp=stamp))
 try:
  result=await_restart(ident)
 except Exception as exc:
  try:save('APP_STARTUP_FAILURE.json',dict(error_type=type(exc).__name__,identity=ident,backups=backups))
  finally:recover(rows,backups,ident,adapter,stamp)
  raise
 save('APP_RESTART.json',result);print(result['status'],result['http_status'])

def recover(rows,backups,ident,adapter,stamp):
 import psutil,time
 from maintenance import _has_script,_web_processes,_listeners
 parent=psutil.Process(ident['supervisor_pid'])
 def identity():
  if parent.create_time()!=ident['supervisor_created'] or not _has_script(parent,A/'start_iald_web.ps1'):raise RuntimeError('Supervisor changed during recovery')
  if not all(sha(r['destination']) in {r['before'],r['after']} for r in rows):raise RuntimeError('Installed files changed during recovery')
 def restore():
  identity()
  for r in reversed(rows):
   d=Path(r['destination']);t=d.with_name(d.name+'.recovery_'+stamp)
   if sha(d)==r['before']:continue
   if t.exists():
    if sha(t)!=r['before']:raise RuntimeError('Recovery temporary changed')
   else:copy(Path(backups[str(d)]),t,r['before'])
   if sha(d)!=r['after'] or sha(t)!=r['before']:raise RuntimeError('Recovery CAS mismatch')
   os.replace(t,d)
  if not all(sha(r['destination'])==r['before'] for r in rows):raise RuntimeError('Rollback verification failed')
 identity()
 terminal=W/'release'/'APP_STARTUP_ROLLBACK.json'
 if terminal.exists():
  previous=json.loads(terminal.read_bytes())
  if previous.get('status')!='PASS' or any(previous.get(k)!=ident[k] for k in ('supervisor_pid','supervisor_created','old_web_pid')) or not all(sha(r['destination'])==r['before'] for r in rows):raise RuntimeError('Terminal recovery differs')
  current=await_restart(ident)
  if current['new_web_pid']!=previous['new_web_pid']:raise RuntimeError('Recovered listener changed')
  return previous
 journal=W/'release'/'APP_RECOVERY_SUSPENSION.json'
 owner={k:ident[k] for k in ('supervisor_pid','supervisor_created')};owner['stamp']=stamp
 def phase(value):
  before=journal.read_bytes() if journal.exists() else None
  data=(json.dumps(dict(owner,phase=value),sort_keys=True)+'\n').encode()
  if before is not None:
   bak=journal.with_name(journal.name+'.bak_'+uuid.uuid4().hex)
   with bak.open('xb') as f:f.write(before);f.flush();os.fsync(f.fileno())
  temp=journal.with_name(journal.name+'.tmp_'+uuid.uuid4().hex)
  with temp.open('xb') as f:f.write(data);f.flush();os.fsync(f.fileno())
  if temp.read_bytes()!=data or (journal.read_bytes() if journal.exists() else None)!=before:raise RuntimeError('Suspension journal changed')
  os.replace(temp,journal)
 prior=json.loads(journal.read_bytes()) if journal.exists() else None
 if prior is not None and any(prior.get(k)!=v for k,v in owner.items()):raise RuntimeError('Suspension belongs to another transaction')
 if prior and prior['phase'] not in ('HELD','RELEASED'):raise RuntimeError('Uncertain suspension requires reconciliation')
 inherited=W/'release'/'APP_RECOVERY_INHERITED_SUSPENSION.json'
 if prior is None and inherited.exists():
  if json.loads(inherited.read_bytes())!=owner:raise RuntimeError('Inherited suspension owner differs')
  phase('HELD')
 elif not prior or prior['phase']=='RELEASED':
  released=W/'release'/'APP_INITIAL_WINDOW_RELEASED.json'
  if prior is None and (not released.exists() or json.loads(released.read_bytes())!=owner):raise RuntimeError('Original suspension ownership uncertain; no extra suspension')
  phase('SUSPEND_INTENT');parent.suspend();phase('HELD')
 restored=False
 try:
  if parent.status()!=psutil.STATUS_STOPPED:raise RuntimeError('Recovery supervisor not frozen')
  children=_web_processes();listeners=_listeners()
  if len(children)>1 or any(c.ppid()!=parent.pid for c in children):raise RuntimeError('Foreign web process')
  if any(c.pid not in {x.pid for x in children} for c in listeners):raise RuntimeError('Foreign web listener')
  child=children[0] if children else None
  suspended=False;terminated=False
  try:
   if child is not None:
    child.suspend();suspended=True
    if child.status()!=psutil.STATUS_STOPPED:raise RuntimeError('Child not frozen')
   if not adapter.quiet():raise RuntimeError('Active conversations during startup recovery')
   identity()
   if child is not None:child.terminate();child.wait(timeout=5);terminated=True
   if _web_processes() or _listeners():raise RuntimeError('Web process survived recovery stop')
   restore();restored=True
  finally:
   if suspended and not terminated:
    try:child.resume()
    except psutil.NoSuchProcess:pass
 finally:
  # Resume only a complete original or candidate release; retain suspension for a torn release.
  coherent=all(sha(r['destination'])==r['before'] for r in rows) or all(sha(r['destination'])==r['after'] for r in rows)
  if coherent:
   phase('RESUME_INTENT');parent.resume();phase('RELEASED')
 if not restored:raise RuntimeError('Original release not restored')
 result=await_restart(ident);save('APP_STARTUP_ROLLBACK.json',result)
if __name__=='__main__':main()
