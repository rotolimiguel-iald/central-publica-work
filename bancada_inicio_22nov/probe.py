"""Harmless Scheduler probe: bounded children, no network, no production calls."""
import ctypes as c
from ctypes import wintypes as w
import json, os, subprocess, sys, time
from pathlib import Path
W=Path(__file__).resolve().parent
class Basic(c.Structure):
    _fields_=[('process_time',c.c_longlong),('job_time',c.c_longlong),('flags',w.DWORD),('min_ws',c.c_size_t),('max_ws',c.c_size_t),('active',w.DWORD),('affinity',c.c_size_t),('priority',w.DWORD),('scheduling',w.DWORD)]
class Extended(c.Structure):
    _fields_=[('basic',Basic),('io',c.c_ulonglong*6),('process_memory',c.c_size_t),('job_memory',c.c_size_t),('peak_process_memory',c.c_size_t),('peak_job_memory',c.c_size_t)]
def write(name,data):
    p=W/name; t=p.with_suffix('.tmp'); t.write_text(json.dumps(data,indent=2),encoding='utf8'); os.replace(t,p)
def job():
    k=c.WinDLL('kernel32',use_last_error=True)
    in_job=w.BOOL()
    if not k.IsProcessInJob(c.c_void_p(-1),None,c.byref(in_job)): raise c.WinError(c.get_last_error())
    info=Extended()
    if in_job.value and not k.QueryInformationJobObject(None,9,c.byref(info),c.sizeof(info),None): raise c.WinError(c.get_last_error())
    return {'in_job':bool(in_job.value),'limit_flags':info.basic.flags,'limit_hex':hex(info.basic.flags),'struct_bytes':c.sizeof(info)}
if len(sys.argv)>1 and sys.argv[1]=='child':
    label=sys.argv[2]; start=time.time()
    while time.time()-start<180 and not (W/'PROBE_STOP').exists():
        write('PROBE_CHILD_'+label+'.json',{'pid':os.getpid(),'parent':os.getppid(),'start':start,'heartbeat':time.time(),'job':job()})
        time.sleep(1)
    write('PROBE_EXIT_'+label+'.json',{'pid':os.getpid(),'ended':time.time()})
else:
    result={'pid':os.getpid(),'exe':sys.executable,'start':time.time(),'job':job(),'variants':[]}
    try:
        for label,extra in [('breakaway',subprocess.CREATE_BREAKAWAY_FROM_JOB),('inherit',0)]:
            row={'label':label,'flags':subprocess.DETACHED_PROCESS|subprocess.CREATE_NEW_PROCESS_GROUP|extra}
            try:
                p=subprocess.Popen([sys.executable,'-X','utf8',str(Path(__file__)),'child',label],cwd=W,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,creationflags=row['flags'])
                row['pid']=p.pid
            except OSError as e:
                row.update(error=type(e).__name__,winerror=e.winerror,message=str(e))
            result['variants'].append(row)
        result['end']=time.time()
    except Exception as e: result['fatal']=repr(e)
    write('PROBE_PARENT.json',result)
