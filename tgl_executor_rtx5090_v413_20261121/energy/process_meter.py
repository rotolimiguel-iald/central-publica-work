"""Optional, read-only NVML process observations; idle residents may own GPU contexts."""
import ctypes as ct
import os
import time


class ProcessInfo(ct.Structure):
    _fields_ = [("pid",ct.c_uint),("memory",ct.c_uint64),("gpu_instance",ct.c_uint),
                ("compute_instance",ct.c_uint)]


class Activity(ct.Structure):
    _fields_ = [("pid",ct.c_uint),("stamp_us",ct.c_uint64),("sm",ct.c_uint),("mem",ct.c_uint),
                ("encode",ct.c_uint),("decode",ct.c_uint)]


def query(meter, recent_since_us=None):
    activity = recent_since_us is not None
    row_type = Activity if activity else ProcessInfo
    symbol = "nvmlDeviceGetProcessUtilization" if activity else "nvmlDeviceGetComputeRunningProcesses_v3"
    fn = getattr(meter.lib, symbol, None)
    if fn is None:
        return dict(status="missing_symbol", rows=[])
    ptr = ct.POINTER
    args = [ct.c_void_p,ptr(row_type),ptr(ct.c_uint),ct.c_uint64] if activity else [
        ct.c_void_p,ptr(ct.c_uint),ptr(row_type)]
    fn.argtypes, fn.restype = args,ct.c_int
    capacity = 128
    while capacity <= 16384:
        count = ct.c_uint(capacity)
        values = (row_type*capacity)()
        rc = fn(meter.handle,values,ct.byref(count),recent_since_us) if activity else fn(
            meter.handle,ct.byref(count),values)
        if rc == 7:
            capacity = max(count.value,capacity*2)
            continue
        if rc == 6 and activity:
            return dict(status="no_samples",rows=[])
        if rc != 0:
            return dict(status=f"nvml_rc_{rc}",rows=[])
        if count.value > capacity:
            raise ValueError("NVML process count exceeds output capacity")
        if activity:
            rows = [dict(pid=r.pid,stamp_us=r.stamp_us,sm=r.sm,mem=r.mem,encode=r.encode,decode=r.decode)
                    for r in values[:count.value]]
        else:
            rows = [dict(pid=r.pid,used_bytes=None if r.memory==2**64-1 else r.memory)
                    for r in values[:count.value]]
        return dict(status="ok",rows=rows)
    return dict(status="buffer_limit",rows=[])


def window_activity(meter, start_us, end_us):
    result = query(meter,start_us)
    result["scope_us"] = [start_us,end_us]
    result["worker_pid"] = os.getpid()
    if end_us <= start_us:
        raise ValueError("System clock moved during process sampling")
    rows = [r for r in result["rows"] if start_us <= r["stamp_us"] <= end_us]
    result["rows"] = rows
    result["foreign_active_pids"] = sorted({r["pid"] for r in rows if r["pid"] != os.getpid() and any(
        0 < r[k] <= 100 for k in ("sm","mem","encode","decode"))})
    return result


def utc_us():
    return time.time_ns()//1000
