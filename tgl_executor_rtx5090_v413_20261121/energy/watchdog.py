"""Windows supervisor for a benchmark child. No GPU or power management API."""
import ctypes as ct
from ctypes import wintypes as wt
import json
import subprocess
import sys
import time
from contextlib import contextmanager
from pathlib import Path


class BasicLimit(ct.Structure):
    _fields_ = [
        ("process_time", ct.c_int64), ("job_time", ct.c_int64), ("flags", wt.DWORD),
        ("min_ws", ct.c_size_t), ("max_ws", ct.c_size_t), ("active", wt.DWORD),
        ("affinity", ct.c_size_t), ("priority", wt.DWORD), ("scheduling", wt.DWORD),
    ]


class ExtendedLimit(ct.Structure):
    _fields_ = [("basic", BasicLimit), ("io", ct.c_uint64 * 6),
                ("process_mem", ct.c_size_t), ("job_mem", ct.c_size_t),
                ("peak_process_mem", ct.c_size_t), ("peak_job_mem", ct.c_size_t)]


@contextmanager
def owned_job(child):
    lib = ct.WinDLL("kernel32", use_last_error=True)
    def bind(name, args, result):
        fn = getattr(lib, name)
        fn.argtypes, fn.restype = args, result
        return fn
    create = bind("CreateJobObjectW", [ct.c_void_p, wt.LPCWSTR], wt.HANDLE)
    limit = bind("SetInformationJobObject", [wt.HANDLE, ct.c_int, ct.c_void_p, wt.DWORD], wt.BOOL)
    assign = bind("AssignProcessToJobObject", [wt.HANDLE, wt.HANDLE], wt.BOOL)
    close = bind("CloseHandle", [wt.HANDLE], wt.BOOL)
    handle = create(None, None)
    if not handle:
        raise ct.WinError(ct.get_last_error())
    try:
        info = ExtendedLimit()
        info.basic.flags = 0x2000  # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
        if not limit(handle, 9, ct.byref(info), ct.sizeof(info)) or not assign(handle, int(child._handle)):
            raise ct.WinError(ct.get_last_error())
        yield
    finally:
        if not close(handle):
            raise ct.WinError(ct.get_last_error())


def supervise(script: Path, task, deadline, guard):
    """Child blocks on stdin until ownership is established. Only that child is bound."""
    guard()
    deadline = min(deadline, time.monotonic() + 90)
    child = subprocess.Popen([sys.executable, "-B", "-X", "utf8", str(script), "_worker"],
                             stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                             creationflags=subprocess.CREATE_NO_WINDOW)
    try:
        with owned_job(child):
            message = json.dumps(task).encode()
            while True:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise TimeoutError("External worker/global deadline")
                try:
                    stdout, stderr = child.communicate(message, timeout=min(0.8, remaining))
                    break
                except subprocess.TimeoutExpired:
                    message = None
                    guard()
            if child.returncode:
                raise RuntimeError(stderr.decode("utf8", "replace")[-1800:])
            guard()
            return json.loads(stdout)
    finally:
        if child.poll() is None:
            child.kill()
        child.wait(timeout=10)
