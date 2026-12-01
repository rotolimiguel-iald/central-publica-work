import ctypes,json,sys,time
from activity import m,W
from fixture_launcher import load
mode=sys.argv[1].upper();run=m.read(W/(mode+'_RUN.json'));task=m.read(W/(mode+'_TASK.json'))
assert run['result']=='PASS' and task['state']==3 and task['lastResult']==0
assert run['finished']<time.time()-10,'Observe child at least ten seconds after task payload returned'
k=ctypes.WinDLL('kernel32',use_last_error=True);k.OpenProcess.restype=ctypes.c_void_p
k.WaitForSingleObject.argtypes=[ctypes.c_void_p,ctypes.c_ulong];k.CloseHandle.argtypes=[ctypes.c_void_p]
handle=k.OpenProcess(0x100000,False,run['runner_pid'])
if handle:
    try:assert k.WaitForSingleObject(handle,0)==0,'Launcher is still running'
    finally:k.CloseHandle(handle)
else:assert ctypes.get_last_error()==87,'Cannot establish launcher exit'
h=load();current=h.process();assert current['state']=='listening' and h.same_process(current,run['after'])
h.check_contract(h.identity(h.MANIFEST.read_bytes()))
launches=[json.loads(x) for x in (h.STATE/'launches.jsonl').read_text().splitlines()]
assert len(launches)==1 and launches[0]['pid']==current['pid']
requests=[json.loads(x) for x in (h.STATE/'requests.jsonl').read_text().splitlines()]
assert all(x['method']=='GET' and x['path']=='/api/contratos' for x in requests)
result={'result':'PASS','kind':mode,'run':m.evidence(W/(mode+'_RUN.json')),'scheduler':m.evidence(W/(mode+'_TASK.json')),'runner_exited':True,'child_alive_after_task_seconds':time.time()-run['finished'],'child':current,'launch_count':len(launches),'health_paths':sorted({x['path'] for x in requests}),'fixture_only':True,'physical_logon_tested':False}
m.write_new(W/(mode+'_TEST.json'),result);print(json.dumps(result))
