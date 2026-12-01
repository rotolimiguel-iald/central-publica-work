"""Run the one installed logon task once, without restarting its healthy server."""
from pathlib import Path
import sys, json, subprocess, time, datetime
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W/'deployment_helpers'))
import iniciar_persistente as rt
def ps(command):
    p=subprocess.run([str(rt.PS),'-NoProfile','-NonInteractive','-Command',command],capture_output=True,timeout=40,creationflags=subprocess.CREATE_NO_WINDOW)
    if p.returncode: raise RuntimeError('Task Scheduler command failed')
    return json.loads(p.stdout) if p.stdout.strip() else None
def state():
    return ps("$ErrorActionPreference='Stop'; $t=Get-ScheduledTask -TaskPath '\\' -TaskName 'IALD Bancada Um'; $i=$t | Get-ScheduledTaskInfo; @{state=[string]$t.State;enabled=$t.Settings.Enabled;last_run=$i.LastRunTime.ToUniversalTime().ToString('o');last_result=$i.LastTaskResult} | ConvertTo-Json -Compress")
def save(name,obj):
    raw=(json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode()
    t=W/(name+'.tmp')
    with t.open('xb') as f:f.write(raw)
    if t.read_bytes()!=raw:raise RuntimeError('Receipt mismatch')
    t.rename(W/name)
if __name__=='__main__':
    before=rt.process(); prior=state()
    if before['state']!='listening' or not prior['enabled'] or prior['state']!='Ready':raise RuntimeError('Initial state not ready')
    report=dict(before=before,task_before=prior,scope='Execução manual do gatilho instalado; não é reboot/logon físico',started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
    save('LOGON_TASK_TEST_INTENT.json',report)
    try:
        ps("$ErrorActionPreference='Stop'; Start-ScheduledTask -TaskPath '\\' -TaskName 'IALD Bancada Um'")
        deadline=time.monotonic()+50
        while True:
            current=state()
            if current['last_run']!=prior['last_run'] and current['state']=='Ready':break
            if time.monotonic()>deadline:raise RuntimeError('Task completion uncertain; do not repeat')
            time.sleep(1)
        report.update(task_after=current,after=rt.process())
        if current['last_result']!=0 or not rt.same_process(report['before'],report['after']):raise RuntimeError('Task failed or duplicate process')
        rt.check_contract(rt.identity(rt.MANIFEST.read_bytes()))
        report['status']='PASS'
    except Exception as exc:
        report.update(status='FAIL',error=str(exc));raise
    finally:save('LOGON_TASK_TEST.json',report)
    print(report['status'],current['last_result'],report['after']['pid'])
