"""Read-only NVML telemetry for a single device identified by UUID."""
import ctypes as c
import time
from pathlib import Path
import os

class Memory(c.Structure):
    _fields_ = [(name,c.c_ulonglong) for name in ("total","free","used")]
class Usage(c.Structure):
    _fields_ = [(name,c.c_uint) for name in ("gpu","memory")]

class Monitor:
    def __init__(self, uuid):
        self.lib = c.WinDLL(str(Path(os.environ["SystemRoot"])/"System32"/"nvml.dll"))
        self.call("nvmlInit_v2")
        self.handle = c.c_void_p()
        self.call("nvmlDeviceGetHandleByUUID",uuid.encode("ascii"),c.byref(self.handle))
    def call(self, name, *args):
        err = getattr(self.lib,name)(*args)
        if err:
            raise RuntimeError(f"{name} returned {err}")
    def sample(self):
        t=time.perf_counter()
        mem=Memory()
        usage=Usage()
        def val(name,*args):
            result=c.c_uint()
            self.call(name,self.handle,*args,c.byref(result))
            return result.value
        self.call("nvmlDeviceGetMemoryInfo",self.handle,c.byref(mem))
        self.call("nvmlDeviceGetUtilizationRates",self.handle,c.byref(usage))
        return dict(t=t, temp_c=val("nvmlDeviceGetTemperature",0),sm_mhz=val("nvmlDeviceGetClockInfo",1),
                    watts=val("nvmlDeviceGetPowerUsage")/1000,gpu_pct=usage.gpu,free_mib=mem.free/1048576)
    def close(self):
        self.call("nvmlShutdown")

