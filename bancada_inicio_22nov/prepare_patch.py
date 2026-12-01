from activity import m,W
from pathlib import Path
import difflib
target=Path(r'C:\IALD\Bancada_Um\ferramentas\iniciar_persistente.py')
raw=target.read_bytes();assert m.sha(target)==m.read(W/'BASELINE.json')['startup']['sha256']
text=raw.decode('utf8'); newline='\r\n' if '\r\n' in text else '\n';text=text.replace('\r\n','\n')
insert='''
@contextlib.contextmanager
def startup_step(name):
    try:
        yield
    except Exception as exc:
        if not hasattr(exc, "bancada_step"):
            exc.bancada_step = name
        raise

class JobBasicLimits(ctypes.Structure):
    _fields_ = [("process_time", ctypes.c_longlong), ("job_time", ctypes.c_longlong),
                ("flags", ctypes.c_ulong), ("min_ws", ctypes.c_size_t),
                ("max_ws", ctypes.c_size_t), ("active", ctypes.c_ulong),
                ("affinity", ctypes.c_size_t), ("priority", ctypes.c_ulong),
                ("scheduling", ctypes.c_ulong)]

class JobExtendedLimits(ctypes.Structure):
    _fields_ = [("basic", JobBasicLimits), ("io", ctypes.c_ulonglong * 6),
                ("process_memory", ctypes.c_size_t), ("job_memory", ctypes.c_size_t),
                ("peak_process_memory", ctypes.c_size_t), ("peak_job_memory", ctypes.c_size_t)]

@startup_step("launch.job_policy")
def launch_flags():
    flags = subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
    k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    in_job = ctypes.c_int()
    if not k32.IsProcessInJob(ctypes.c_void_p(-1), None, ctypes.byref(in_job)):
        raise ctypes.WinError(ctypes.get_last_error())
    if in_job.value:
        limits = JobExtendedLimits()
        if not k32.QueryInformationJobObject(None, 9, ctypes.byref(limits), ctypes.sizeof(limits), None):
            raise ctypes.WinError(ctypes.get_last_error())
        policy = limits.basic.flags
        if policy & 0x1000:  # SILENT_BREAKAWAY_OK: Windows detaches automatically.
            return flags
        if policy & 0x0800:  # BREAKAWAY_OK: requesting it is permitted.
            return flags | subprocess.CREATE_BREAKAWAY_FROM_JOB
        # The measured Scheduler job has flags=0 and its child survives task exit.
        # Do not claim survival for a job explicitly configured to kill on close.
        require(not policy & 0x2000, "Job kills children on close and forbids breakaway")
    return flags

'''
needle='@contextlib.contextmanager\ndef start_lock():'
assert text.count(needle)==1;text=text.replace(needle,insert+needle)
for name,label in [('process','process.inspect'),('check_contract','verify.contract'),('verify_listener','verify.listener')]:
    needle='def '+name+'(';assert text.count(needle)==1;text=text.replace(needle,'@startup_step("'+label+'")\n'+needle)
old='''    flags = subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
    k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    in_job = ctypes.c_int()
    require(k32.IsProcessInJob(ctypes.c_void_p(-1), None, ctypes.byref(in_job)), "Cannot inspect launcher job")
    if in_job.value:
        flags |= subprocess.CREATE_BREAKAWAY_FROM_JOB'''
assert text.count(old)==1;text=text.replace(old,'    flags = launch_flags()')
old='''    with (STATE/"servidor.log").open("ab") as out, (STATE/"servidor_erros.log").open("ab") as err:
        return subprocess.Popen([*args, str(SERVER)], cwd=ROOT, env=env,
                                stdin=subprocess.DEVNULL, stdout=out, stderr=err, creationflags=flags)'''
new='''    with startup_step("launch.logs"), (STATE/"servidor.log").open("ab") as out, (STATE/"servidor_erros.log").open("ab") as err:
        with startup_step("launch.create_process"):
            return subprocess.Popen([*args, str(SERVER)], cwd=ROOT, env=env,
                                    stdin=subprocess.DEVNULL, stdout=out, stderr=err, creationflags=flags)'''
assert text.count(old)==1;text=text.replace(old,new)
text=text.replace('def launch(attempt=None):','@startup_step("launch.prepare")\ndef launch(attempt=None):')
text=text.replace('def verify_listener(expected, *, child=None, owner=None):','def verify_listener(expected, *, child=None, owner=None, check_admission=True):')
text=text.replace('            require(api("atividades").get("quiescing") is False, "Admission remains closed")','            if check_admission:  # Deployment guard; logon health uses contratos only.\n                require(api("atividades").get("quiescing") is False, "Admission remains closed")')
old='''    with start_lock():
        require(not PENDING.exists(), "Maintenance pending")
        expected = identity(MANIFEST.read_bytes())
        current = process()
        if current["state"] == "absent":
            verify_listener(expected, child=launch())
        else:
            verify_listener(expected, owner=current)'''
new='''    with startup_step("startup.lock"), start_lock():
        with startup_step("startup.manifest"):
            require(not PENDING.exists(), "Maintenance pending")
            expected = identity(MANIFEST.read_bytes())
        current = process()
        if current["state"] == "absent":
            verify_listener(expected, child=launch(), check_admission=False)
        else:
            verify_listener(expected, owner=current, check_admission=False)
        with startup_step("startup.maintenance"):
            require(not PENDING.exists(), "Maintenance appeared during startup")'''
assert text.count(old)==1;text=text.replace(old,new)
old='"iniciar_persistente:", type(exc).__name__, str(exc)[:180], file=f)'
new='"iniciar_persistente:", "step=" + getattr(exc, "bancada_step", "startup"),\n                  type(exc).__name__, "winerror=" + str(getattr(exc, "winerror", None)), str(exc)[:180], file=f)'
assert text.count(old)==1;text=text.replace(old,new)
staged=W/'staged';staged.mkdir(exist_ok=True)
m.write_new(staged/'iniciar_persistente.py',text.replace('\n',newline).encode('utf8'))
m.write_new(W/'PATCH.diff',''.join(difflib.unified_diff(raw.decode('utf8').splitlines(True),text.replace('\n',newline).splitlines(True),fromfile=str(target),tofile=str(staged/'iniciar_persistente.py'))).encode('utf8'))
print(m.evidence(staged/'iniciar_persistente.py'))
