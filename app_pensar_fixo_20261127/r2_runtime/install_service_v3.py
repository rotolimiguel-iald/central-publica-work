"""Single-service transaction. No scheduler edits or external HTTP."""
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import time
from contextlib import closing
from datetime import datetime, timezone

import psutil
import win32api
import win32com.client

D = Path(__file__).resolve().parent
W = D.parent
ROOT = Path(r'C:\IALD\TGL_IALD_NATIVE_QWEN5090')
APP = Path(r'C:\IALD\projetos_pyhton\IALD')
DEST = ROOT/'06_runtime_iald/servir_pub011.py'
VENV = ROOT/'.venv/Scripts/python.exe'
HOST = '127.0.0.1'
PORT = 18081
NAME = 'IALD-Nativa-R2-PUB011'
LAUNCHER = r'C:\LAR_MIGUEL\servico.py'
LOG = r'C:\LAR_MIGUEL\logs\tarefas\iald_nativa_r2_pub011.log'
SHELL = r'C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe'
PY = r'C:\Python312\python.exe'
FRAME = (f"& '{VENV}' -B -X utf8 -u '{DEST}' --port 18081 >> "
         f"'{ROOT / '12_logs/servico_r2.log'}' 2>&1; exit $LASTEXITCODE")
PS_ARGS = ['powershell.exe','-NoProfile','-NonInteractive','-Command',FRAME]
LAUNCH_ARGS = [LAUNCHER,'--nome','iald_nativa_r2_pub011','--log',LOG,'--',*PS_ARGS]
CHILD_ARGS = ['-B','-X','utf8','-u',str(DEST),'--port','18081']
TASK_EXE = r'C:\Python314\pythonw.exe'
DATABASE = APP/'.iald_runtime/chat_jobs/jobs.sqlite3'
TAG = datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S_%f')
BACKUP = DEST.with_name(DEST.name+'.bak_'+TAG)

def require(value, message):
    if not value:
        raise RuntimeError(message)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def read(path):
    return json.loads(path.read_bytes())

def exclusive(path, raw):
    with path.open('xb') as f:
        f.write(raw)
        f.flush()
        os.fsync(f.fileno())
    require(path.read_bytes() == raw, 'Written bytes differ')

def record(name, **fields):
    exclusive(D/(name+'.json'), (json.dumps(fields,ensure_ascii=False,indent=2)+'\n').encode())

def queue():
    with closing(sqlite3.connect(DATABASE.as_uri()+'?mode=ro',uri=True,timeout=1)) as db:
        active, = db.execute("select count(*) from jobs where status not in "
                             "('completed','failed','cancelled','interrupted','expired')").fetchone()
    require(active == 0,'A chat job is active or unknown')

def sockets(idle=True):
    conns = [c for c in psutil.net_connections('tcp') if c.laddr.port==PORT]
    if idle:
        require(all(c.status in ('LISTEN','TIME_WAIT') for c in conns),'R2 connection in use')
    listeners = [c for c in conns if c.status=='LISTEN']
    require(len(listeners)<=1 and all(c.laddr.ip==HOST for c in listeners),'Ambiguous R2 listener')
    return listeners[0].pid if listeners else None

def task():
    s = win32com.client.Dispatch('Schedule.Service')
    s.Connect()
    t = s.GetFolder('\\').GetTask(NAME)
    actions = t.Definition.Actions
    require(t.Path=='\\'+NAME and actions.Count==1,'Unexpected task/action')
    a=actions.Item(1)
    expected = (f'"{LAUNCHER}" --nome iald_nativa_r2_pub011 --log "{LOG}" -- '
                f'"powershell.exe" -NoProfile -NonInteractive -Command "{FRAME}"')
    require(a.Type==0 and a.Path==TASK_EXE and a.Arguments==expected,'Unexpected scheduled action')
    return t

def process_chain(p):
    require(p.is_running() and p.exe()==PY and p.cmdline()==[PY,*CHILD_ARGS],'Wrong runtime')
    v=p.parent()
    require(v and v.exe()==str(VENV) and v.cmdline()==[str(VENV),*CHILD_ARGS],'Wrong venv')
    ps=v.parent()
    require(ps and ps.exe()==SHELL and ps.cmdline()==PS_ARGS,'Wrong launcher shell')
    wrap=ps.parent()
    require(wrap and wrap.exe()==TASK_EXE and wrap.cmdline()==[TASK_EXE,*LAUNCH_ARGS],'Wrong wrapper')
    instances=task().GetInstances(0)
    require(instances.Count==1 and instances.Item(1).EnginePID==wrap.pid,'Wrong scheduler instance')
    return p

def endpoint(path, body=None, timeout=5):
    with closing(http.client.HTTPConnection(HOST,PORT,timeout=timeout)) as c:
        raw=None if body is None else json.dumps(body,ensure_ascii=False).encode()
        c.request('GET' if raw is None else 'POST',path,raw,{'Content-Type':'application/json'})
        r=c.getresponse()
        require(r.status==200,f'{path} returned HTTP {r.status}')
        return json.loads(r.read())

def props(wanted, model):
    obj=endpoint('/props')
    pin=read(APP/'iald_r2_pins.json')['runtime']
    require(obj['model']==obj['model_alias']==model and all(obj.get(k)==v for k,v in pin.items()),
            'R2 identity mismatch')
    require((obj.get('pensar_chat') is True)==wanted and obj['tools'] is False
            and obj['default_generation_settings']['n_ctx']==4096
            and obj['modalities']=={'vision':False,'audio':False},'Unexpected R2 capabilities')
    return obj

def swap(old,new,label):
    require(DEST.resolve(strict=True)==DEST and DEST.read_bytes()==old,'Destination CAS mismatch')
    tmp=DEST.with_name(DEST.name+'.'+TAG+'.'+label+'.tmp')
    exclusive(tmp,new)
    require(DEST.read_bytes()==old,'Destination changed before replace')
    os.replace(tmp,DEST)

def replace_live(p,old,new,label,listener=True):
    # A held kernel handle cannot be redirected to a process that reuses this PID.
    # Suspended only after idle; a connection arriving during preflight cancels the swap.
    h=win32api.OpenProcess(0x100000|1|0x1000,False,p.pid)
    stopped=False
    swapped=False
    try:
        process_chain(p)
        queue()
        require(sockets()==(p.pid if listener else None),'Listener changed')
        p.suspend()
        try:
            process_chain(p)
            queue()
            require(sockets()==(p.pid if listener else None),'Listener changed while frozen')
            swap(old,new,label)
            swapped=True
            require(DEST.read_bytes()==new,'Changed after replace')
            queue()
            require(sockets()==(p.pid if listener else None),'Connection or listener changed')
            win32api.TerminateProcess(h,0)  # Existing launcher exits normally, no failure restart.
            stopped=True
        finally:
            if not stopped:
                try:
                    if swapped:
                        swap(new,old,label+'_undo')
                finally:
                    p.resume()
        p.wait(timeout=15)
    finally:
        h.Close()

class StartupPending(RuntimeError):
    pass

def startup_sample(stage, start, t, pid, child):
    sample = dict(stage=stage,elapsed_s=round(time.monotonic()-start,1),task_state=t.State,
                  instances=t.GetInstances(0).Count,listener=pid)
    if child:
        sample.update(pid=child.pid,created=child.create_time(),age_s=round(time.time()-child.create_time(),1),
                      read_MiB=round(child.io_counters().read_bytes/1048576),
                      rss_MiB=round(child.memory_info().rss/1048576),
                      cpu_s=round(sum(child.cpu_times()[:2]),1))
    with (D/'R2_STARTUP_PROGRESS_V3.jsonl').open('a',encoding='utf8') as f:
        f.write(json.dumps(sample)+'\n')
    print(json.dumps(sample),flush=True)

def observe_children(instances):
    # A registered task can briefly outlive its launcher. Inspection has no side effects.
    try:
        owner_pid=instances.Item(1).EnginePID
        if not owner_pid:
            return None
        leader=psutil.Process(owner_pid)
        if leader.exe()!=TASK_EXE or leader.cmdline()!=[TASK_EXE,*LAUNCH_ARGS]:
            raise StartupPending('Scheduled owner identity ambiguous; observation suspended')
        children=leader.children(recursive=True)
    except psutil.NoSuchProcess:
        return None
    child=None
    for item in children:
        try:
            if item.name().lower()=='python.exe' and item.cmdline()==[PY,*CHILD_ARGS]:
                if child is not None:
                    raise StartupPending('Multiple R2 children; no process touched')
                child=process_chain(item)
        except psutil.NoSuchProcess:
            continue
    return child

def reopen(wanted, model, allow_launch=True):
    stage='candidate' if wanted else 'original'
    begin=time.monotonic()
    next_sample=begin
    last_child=None
    requested=False
    ready_since=None
    while time.monotonic()-begin<1200:
        t=task()
        instances=t.GetInstances(0)
        count=instances.Count
        if count>1:
            raise StartupPending('Multiple scheduled instances; no process touched')
        pid=sockets(False)
        if pid:
            try:
                p=process_chain(psutil.Process(pid))
                result=props(wanted,model)
                startup_sample(stage,begin,t,pid,p)
                return p,result
            except psutil.NoSuchProcess:
                time.sleep(1)
                continue
        child=observe_children(instances) if count else None
        now=time.monotonic()
        if child and child!=last_child:
            last_child=child
            next_sample=begin
        if count==0 and t.State==3:
            if ready_since is None:
                ready_since=now
            elif allow_launch and not requested and last_child is None and now-ready_since>=2:
                # Re-read the registered action, task state, instances and listener before Run.
                verified=task()
                if verified.State==3 and verified.GetInstances(0).Count==0 and sockets(False) is None:
                    requested=True
                    try:
                        verified.Run(None)
                    except Exception as exc:
                        print('Run outcome uncertain; observing same task:', type(exc).__name__,flush=True)
        else:
            ready_since=None
        if now>=next_sample:
            try:
                startup_sample(stage,begin,t,pid,child)
            except psutil.NoSuchProcess:
                # The read-only progress sampler can also straddle launcher exit.
                pass
            next_sample=now+30
        time.sleep(1)
    if task().GetInstances(0).Count:
        raise StartupPending('20-minute readiness window elapsed with the existing task running')
    raise RuntimeError('No running R2 task after 20-minute observation')

def reconcile_original(before,model):
    old=read(D/'R2_INSTALL_INTENT_V2.json')
    require(DEST.read_bytes()==before and Path(old['backup']).read_bytes()==before and
            old['before']==sha(before) and not (D/'R2_PROBE_INTENT.json').exists(),
            'Old recovery bytes or previous inference state differ')
    running,initial=reopen(False,model,allow_launch=False)
    for _ in range(3):
        time.sleep(2)
        queue()
        require(sockets()==running.pid and process_chain(running)==running and
                props(False,model)==initial and DEST.read_bytes()==before,'Original not stable')
    end=time.monotonic()+20
    while not (D/'R2_INSTALL_FAILURE_V2.json').is_file() and time.monotonic()<end:
        time.sleep(.5)
    require((D/'R2_INSTALL_FAILURE_V2.json').is_file(),'Earlier transaction not reconciled')
    state=task()
    record('R2_ORIGINAL_RECONCILED_V3',status='HEALTHY',pid=running.pid,
           created=running.create_time(),task_state=state.State,instances=state.GetInstances(0).Count,
           last_task_result=state.LastTaskResult,props=initial,original_sha256=sha(before),
           previous_backup_verified=True,observations=4,task_started_by_reconciliation=False)
    print('ORIGINAL_STABLE',running.pid,flush=True)

def rollback(before,after,model):
    require(BACKUP.read_bytes()==before and DEST.read_bytes()==after,'Rollback CAS mismatch')
    queue()
    pid=sockets()
    if pid:
        replace_live(process_chain(psutil.Process(pid)),after,before,'restore')
    else:
        t=task()
        instances=t.GetInstances(0)
        if instances.Count:
            require(instances.Count==1,'Multiple running launchers')
            children=psutil.Process(instances.Item(1).EnginePID).children(recursive=True)
            matches=[p for p in children if p.name().lower()=='python.exe' and p.cmdline()==[PY,*CHILD_ARGS]]
            require(len(matches)==1,'Startup still changing; rollback needs reconciliation')
            replace_live(process_chain(matches[0]),after,before,'restore',listener=False)
        else:
            require(t.State==3 and sockets() is None,'Rollback task not idle/ready')
            swap(after,before,'restore')
    p,oldprops=reopen(False,model)
    require(DEST.read_bytes()==before,'Rollback bytes differ')
    return dict(pid=p.pid,sha256=sha(before),model=oldprops['model'])

def main():
    plan_raw=(D/'PINS.json').read_bytes()
    plan=json.loads(plan_raw)
    review_path=W/'R2_REVIEW.json'
    review=read(review_path)
    test=D/'test_chat.py'
    src=D/'servir_pub011.py'
    require(Path(plan['target'])==DEST and Path(plan['source'])==src and
            all(f.resolve(strict=True)==f for f in (DEST,src,test)), 'Wrong plan paths')
    before,after=DEST.read_bytes(),src.read_bytes()
    require(review['verdict']=='PASS' and review['unit']=='F9.APP_PENSAR_FIXO_20261127'
            and review['pins_sha256']==sha(plan_raw) and
            review['before']==plan['before']==sha(before) and
            review['after']==plan['after']==sha(after) and before!=after
            and review['test_sha256']==sha(test.read_bytes()),'Review/CAS mismatch')
    test_result=subprocess.run([str(VENV),'-B','-X','utf8',str(test)],capture_output=True,
        env={**os.environ,'CUDA_VISIBLE_DEVICES':'-1','HF_HUB_OFFLINE':'1','TRANSFORMERS_OFFLINE':'1'},
        timeout=150,check=True)
    checked=json.loads(test_result.stdout)
    require(checked['status']=='PASS' and checked['weights_loaded'] is False,'Offline test failed')
    regression=read(D/'R2_WATCHER_TESTS.json')
    require(regression['status']=='PASS' and regression['installer_sha256']==sha(Path(__file__).read_bytes())
            and regression['test_sha256']==sha((D/'test_watcher.py').read_bytes()),'Watcher tests not matched')
    model=read(APP/'iald_r2_pins.json')['runtime']['model']
    reconcile_original(before,model)
    queue()
    p=process_chain(psutil.Process(sockets() or 0))
    initial=props(False,model)
    time.sleep(.5)
    queue()
    require(sockets()==p.pid,'Listener or traffic changed')
    require(review==read(review_path) and plan_raw==(D/'PINS.json').read_bytes() and
            sha(test.read_bytes())==review['test_sha256'] and after==src.read_bytes(),'Inputs changed')
    record('R2_INSTALL_INTENT_V3',utc=TAG,pins_sha256=sha(plan_raw),review_sha256=sha(review_path.read_bytes()),
           old_pid=p.pid,old_created=p.create_time(),model=model,before=sha(before),after=sha(after),
           backup=str(BACKUP),queue_active=0,active_connections=0,tests=checked)
    exclusive(BACKUP,before)
    try:
        replace_live(p,before,after,'install')
        require(DEST.read_bytes()==after,'Installed hash mismatch')
        fresh,identity=reopen(True,model)
        require(fresh!=p,'Old process still running')
        record('R2_PROPS_READY',model=model,pid=fresh.pid,created=fresh.create_time(),props=identity,
               installed_sha256=sha(DEST.read_bytes()),backup_sha256=sha(BACKUP.read_bytes()))
        print('R2_PROPS_READY',model,fresh.pid,flush=True)
        queue()
        require(sockets()==fresh.pid,'Cannot start synthetic test while R2 is busy')
        request={'messages':[{'role':'user','content':'Quanto é 6 × 7? Responda apenas com o número.'}],
                 'chat_template_kwargs':{'enable_thinking':True}}
        prompt=endpoint('/apply-template',request)['prompt']
        require(prompt.endswith('<think>\n') and request['messages'][0]['content'] in prompt,'Template mismatch')
        record('R2_TEMPLATE_READY',template_sha256=sha(prompt.encode()),open_think=True,model=model)
        queue()
        require(sockets()==fresh.pid,'R2 busy before inference')
        record('R2_PROBE_INTENT',model=model,max_tokens=256,stream=False,attempts=1,question='6 × 7')
        start=time.monotonic()
        response=endpoint('/v1/chat/completions',dict(request,model=model,temperature=0,
                          max_tokens=256,stream=False),timeout=300)
        answer=response['choices'][0]['message']['content']
        usage=response['usage']
        correct=(response['model']==model and re.fullmatch(r'42[.]?',answer.strip()) is not None)
        record('R2_INFERENCE_RESULT',model=response['model'],elapsed_s=round(time.monotonic()-start,3),
               correct=correct,answer=answer.strip() if correct else None,answer_sha256=sha(answer.encode()),
               usage=usage,finish_reason=response['choices'][0]['finish_reason'])
        require(correct,'Unexpected arithmetic result')
        require(sockets(False)==fresh.pid and process_chain(fresh)==fresh and DEST.read_bytes()==after,'Post-test drift')
        record('R2_DEPLOYMENT',status='PASS',model=model,old_pid=p.pid,pid=fresh.pid,pensar_chat=True,
               original_sha256=sha(before),installed_sha256=sha(after),backup=str(BACKUP),
               pins_sha256=sha(plan_raw),tests=checked,template='R2_TEMPLATE_READY.json',
               inference='R2_INFERENCE_RESULT.json',props='R2_PROPS_READY.json',task=NAME)
        print('PASS',flush=True)
    except StartupPending as exc:
        record('R2_LOAD_PENDING_V3',reason=str(exc),target_sha256=sha(DEST.read_bytes()),backup=str(BACKUP))
        raise
    except BaseException as exc:
        record('R2_INITIAL_ERROR_V3',error_type=type(exc).__name__,reason=str(exc),sha256=sha(DEST.read_bytes()))
        failure=dict(status='FAILED',reason=f'{type(exc).__name__}: {exc}',backup=str(BACKUP))
        try:
            if DEST.read_bytes()==after:
                failure['restored']=rollback(before,after,model)
            elif DEST.read_bytes()==before:
                require(sockets(False)==p.pid and p.is_running(),'Original running identity differs')
                failure['original_active']=True
            else:
                raise RuntimeError('Destination changed externally; no overwrite')
        except Exception as recovery:
            failure['reconciliation_required']=str(recovery)
        record('R2_INSTALL_FAILURE_V3',**failure)
        raise

if __name__=='__main__':
    main()
