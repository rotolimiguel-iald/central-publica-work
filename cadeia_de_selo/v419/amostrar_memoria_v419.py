# -*- coding: utf-8 -*-
"""amostrar_memoria_v419.py -- read-only sampler of the machine's memory during a run of the v419 chain.

Why: the short run r2 (21/12/2026) lost 8 negatives of the bench Lean controls to "failed to read file" in the
first parallel wave of 24 Lean processes; the hypothesis (not measured at the instant) is that the commit charge
was exhausted by the training and the native server. This sampler turns the hypothesis into a measurement.

Every PERIOD seconds, until DURATION seconds pass or the file <out>.parar exists, it appends one CSV line to <out>:
local time; available commit and commit limit (GiB, GlobalMemoryStatusEx); available physical memory (GiB);
number of lean.exe processes and the sum of their private bytes (GiB, GetProcessMemoryInfo).
It only reads. It starts, stops and changes nothing else.

Usage: python -B -X utf8 amostrar_memoria_v419.py <out.csv> <duration_s> [period_s]"""
import ctypes
import datetime
import os
import sys
import time
from ctypes import wintypes

GIB = float(2 ** 30)
k32 = ctypes.WinDLL("kernel32", use_last_error=True)
psapi = ctypes.WinDLL("psapi", use_last_error=True)


class MEMORYSTATUSEX(ctypes.Structure):
    _fields_ = [("dwLength", wintypes.DWORD), ("dwMemoryLoad", wintypes.DWORD),
                ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]


class PMC_EX(ctypes.Structure):
    _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD),
                ("PeakWorkingSetSize", ctypes.c_size_t), ("WorkingSetSize", ctypes.c_size_t),
                ("QuotaPeakPagedPoolUsage", ctypes.c_size_t), ("QuotaPagedPoolUsage", ctypes.c_size_t),
                ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t), ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                ("PagefileUsage", ctypes.c_size_t), ("PeakPagefileUsage", ctypes.c_size_t),
                ("PrivateUsage", ctypes.c_size_t)]


k32.OpenProcess.restype = wintypes.HANDLE
k32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
k32.CloseHandle.argtypes = [wintypes.HANDLE]
k32.QueryFullProcessImageNameW.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR, ctypes.POINTER(wintypes.DWORD)]
psapi.EnumProcesses.argtypes = [ctypes.POINTER(wintypes.DWORD), wintypes.DWORD, ctypes.POINTER(wintypes.DWORD)]
psapi.GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.POINTER(PMC_EX), wintypes.DWORD]
QUERY_LIMITED, VM_READ = 0x1000, 0x0010


def sistema():
    m = MEMORYSTATUSEX()
    m.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
    if not k32.GlobalMemoryStatusEx(ctypes.byref(m)):
        raise OSError("GlobalMemoryStatusEx failed: %d" % ctypes.get_last_error())
    return m.ullAvailPageFile / GIB, m.ullTotalPageFile / GIB, m.ullAvailPhys / GIB


def processos_lean():
    arr = (wintypes.DWORD * 8192)()
    need = wintypes.DWORD()
    if not psapi.EnumProcesses(arr, ctypes.sizeof(arr), ctypes.byref(need)):
        raise OSError("EnumProcesses failed: %d" % ctypes.get_last_error())
    n, priv, sem_acesso = 0, 0, 0
    for pid in arr[: need.value // ctypes.sizeof(wintypes.DWORD)]:
        if not pid:
            continue
        h = k32.OpenProcess(QUERY_LIMITED | VM_READ, False, pid) or k32.OpenProcess(QUERY_LIMITED, False, pid)
        if not h:
            continue
        try:
            buf = ctypes.create_unicode_buffer(1024)
            size = wintypes.DWORD(1024)
            if not k32.QueryFullProcessImageNameW(h, 0, buf, ctypes.byref(size)):
                continue
            if os.path.basename(buf.value).lower() != "lean.exe":
                continue
            n += 1
            pmc = PMC_EX()
            pmc.cb = ctypes.sizeof(PMC_EX)
            if psapi.GetProcessMemoryInfo(h, ctypes.byref(pmc), pmc.cb):
                priv += pmc.PrivateUsage
            else:
                sem_acesso += 1
        finally:
            k32.CloseHandle(h)
    return n, priv / GIB, sem_acesso


def main():
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    out, duracao = sys.argv[1], float(sys.argv[2])
    periodo = float(sys.argv[3]) if len(sys.argv) == 4 else 3.0
    parar = out + ".parar"
    assert not os.path.exists(out), ("refusing to overwrite", out)
    assert not os.path.exists(parar), ("a stop file is already there", parar)
    t0 = time.monotonic()
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("hora;commit_livre_gib;commit_limite_gib;fisica_livre_gib;n_lean;lean_privado_gib;lean_sem_acesso\n")
        f.flush()
        while time.monotonic() - t0 < duracao and not os.path.exists(parar):
            livre, limite, fisica = sistema()
            n, priv, sem = processos_lean()
            f.write("%s;%.2f;%.2f;%.2f;%d;%.2f;%d\n" % (datetime.datetime.now().strftime("%H:%M:%S"), livre, limite, fisica, n, priv, sem))
            f.flush()
            time.sleep(periodo)
    print("amostrador: fim", datetime.datetime.now().strftime("%H:%M:%S"), "parar" if os.path.exists(parar) else "duracao", flush=True)


if __name__ == "__main__":
    main()
