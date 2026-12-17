"""Local resource governor. No change to clocks, firmware, services or model residency."""
import os,subprocess,time,threading,shutil
from pathlib import Path
_GUARD=threading.Lock()
_cache=None
_start=time.monotonic()

def read_gpu():
    binary=Path('C:/Windows/System32/nvidia-smi.exe')
    try:
        out=subprocess.run([str(binary),'--query-gpu=name,memory.free,utilization.gpu,power.draw,temperature.gpu',
            '--format=csv,noheader,nounits'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,
            check=True,timeout=1.25,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        name,free,busy,watts,temp=[x.strip() for x in out.stdout.decode('ascii').strip().split(',')]
        if not ('RTX 5090' in name and 0<=int(free)<=40000 and 0<=int(busy)<=100 and 0<float(watts)<1600 and 0<int(temp)<130):return None
        return dict(free_mib=int(free),usage=int(busy),temperature_c=int(temp),power_w=float(watts))
    except (ValueError,subprocess.SubprocessError,OSError):return None

def status():
    global _cache
    with _GUARD:
        now=time.monotonic()
        if _cache and now-_cache[0]<5:return dict(_cache[1])
        try:
            import psutil
            available=psutil.virtual_memory().available//1048576
            free=shutil.disk_usage(Path(__file__).parent).free//1048576
        except Exception:available=free=None
        gpu=read_gpu()
        data=dict(ram_mib=available,disk_mib=free,gpu=gpu,local_policy='one_cpu_cnf_at_a_time',
            gpu_admission='profiling_only' if gpu and gpu['free_mib']>=4096 and gpu['usage']<30 and gpu['temperature_c']<75 else 'reserved',
            native='preserve_resident_model',bench='disabled_for_pilot',power_scope='instantaneous_only')
        _cache=(now,data)
        return dict(data)

def admit(n):
    # Conservative ceiling, no GPU sampling in the hot path.
    if type(n)!=int or not 0<=n<=20:return False
    if n<14:return True
    try:
        import psutil
        return psutil.virtual_memory().available>=1024*1024*1024 and psutil.cpu_percent(interval=None)<95
    except Exception:return False
