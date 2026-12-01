import json
from pathlib import Path
from activity import m,W
p=m.read(W/'PROBE_PARENT.json')
old=Path(r'C:\IALD\Central de Patentes\work\bancada_gpu_selector_v413_20261121\LOGON_TASK_TEST.json')
r=m.read(old)
assert p['job']['in_job'] and p['job']['limit_flags']==0
assert p['variants'][0]['winerror']==5 and p['variants'][1]['pid']>0
assert r['before']['pid']==r['after']['pid']==37880 and r['before']['state']=='listening'
out={'status':'CAUSE_REPRODUCED_IN_SCHEDULER','statute':'REAL','cause':'The scheduled pythonw belongs to a job with limit flags 0. Explicit CREATE_BREAKAWAY_FROM_JOB fails with WinError 5; identical bounded child without that flag starts and survives launcher/task completion.','historical_limit':'Old production log lacked stage; the matched failure was reproduced in an isolated same-principal Limited scheduler probe, not by stopping/restarting the live server.','old_test_scope':'Idempotence only; before/after same PID 37880 already listening. Not a cold start proof.','old_test':m.evidence(old),'probe':m.evidence(W/'PROBE_PARENT.json'),'survival':m.evidence(W/'PROBE_OBSERVED.txt'),'cold':m.evidence(W/'COLD_TEST.json'),'idempotence':m.evidence(W/'IDEMPOTENCE_TEST.json'),'cleanup':m.evidence(W/'CLEANUP_VERIFIED.json'),'change':'Query current job limits, request breakaway only when allowed, refuse kill-on-close without permitted escape; preserve lock/identity/CAS and label error stage. Logon health uses only contratos; deployment admission guard stays enabled by default.','limits':['Actual physical logon needs the next reboot; none was requested or performed.','Tests use isolated synthetic contracts/port48777, not a second production server.','Job policy query concerns the immediate job, not a universal guarantee across arbitrary nested job chains.','No universal long-duration child survival claim; observed bounded survival recorded per test.'],'official_references':['https://learn.microsoft.com/en-us/windows/win32/procthread/process-creation-flags','https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_basic_limit_information','https://learn.microsoft.com/en-us/windows/win32/api/jobapi2/nf-jobapi2-queryinformationjobobject']}
m.write_new(W/'DIAGNOSIS.json',out)
print(json.dumps({'status':out['status'],'receipt':m.evidence(W/'DIAGNOSIS.json')}))
