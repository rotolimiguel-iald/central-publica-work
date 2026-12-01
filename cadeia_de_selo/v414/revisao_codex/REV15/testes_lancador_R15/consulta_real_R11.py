# -*- coding: utf-8 -*-
"""c1: the R11 queries in the real PowerShell, read only -- a normal reading, and the same strings with the cmdlet
shadowed by a function that throws (the reviewer's method). Nothing is stopped, started or written."""
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
import hashlib as _h
_F = os.path.join(r"C:\IALD\Central de Patentes\work\cadeia_de_selo", "v414", "rodada_v414.py")
print('fonte testada:', _F, 'sha256', _h.sha256(open(_F, 'rb').read()).hexdigest(), flush=True)
TASK = "IALD Llama Server"
NATIVE = "llama-server"


def ps(cmd, timeout=120):
    r = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", cmd], capture_output=True, timeout=timeout)
    return r.returncode, r.stdout.decode("utf-8", "replace").strip()


Q = {
    "listening": "$ErrorActionPreference = 'Stop'; try { $c = @(Get-NetTCPConnection -State Listen | Where-Object { $_.LocalPort -eq %d }); "
                 "'#' + $c.Count } catch { 'ERRO'; exit 1 }",
    "owners": "$ErrorActionPreference = 'Stop'; try { $c = @(Get-NetTCPConnection -State Listen | Where-Object { $_.LocalPort -eq %d }); "
              "'#' + ((@($c | ForEach-Object { $p = Get-Process -Id $_.OwningProcess; '{0}*{1}*{2}' -f $p.Id, $p.ProcessName, $p.Path }) "
              "| Sort-Object -Unique) -join '|') } catch { 'ERRO'; exit 1 }",
    "servers": "$ErrorActionPreference = 'Stop'; try { '#' + @(Get-Process | Where-Object { $_.ProcessName -eq '" + NATIVE + "' }).Count } "
               "catch { 'ERRO'; exit 1 }",
    "pid_alive": "$ErrorActionPreference = 'Stop'; try { '#' + @(Get-Process | Where-Object { $_.Id -eq %d }).Count } catch { 'ERRO'; exit 1 }",
    "task_state": "$ErrorActionPreference = 'Stop'; try { $t = @(Get-ScheduledTask | Where-Object { $_.TaskName -eq '%s' }); "
                  "if ($t.Count -eq 0) { '#ABSENT' } elseif ($t.Count -eq 1) { '#' + $t[0].State } else { 'ERRO'; exit 1 } } catch { 'ERRO'; exit 1 }",
}
SHADOW = {
    "Get-NetTCPConnection": "function Get-NetTCPConnection { throw [System.UnauthorizedAccessException]::new('simulado') }; ",
    "Get-Process": "function Get-Process { throw [System.UnauthorizedAccessException]::new('simulado') }; ",
    "Get-ScheduledTask": "function Get-ScheduledTask { throw [System.UnauthorizedAccessException]::new('simulado') }; ",
    "Get-ProcessNotFound": "function Get-Process { Write-Error -Category ObjectNotFound -Message 'simulado' }; ",
}
print("real 8081 listening:", ps(Q["listening"] % 8081))
print("real 8099 listening:", ps(Q["listening"] % 8099))
o = ps(Q["owners"] % 8081)
print("real 8081 owners:", (o[0], re.sub(r"\*[^|]*", "*<caminho>", o[1])))
print("real 8099 owners:", ps(Q["owners"] % 8099))
print("real servers:", ps(Q["servers"]))
print("real pid_alive(self):", ps(Q["pid_alive"] % os.getpid()))
print("real pid_alive(4000000000 ausente):", ps(Q["pid_alive"] % 4000000000))
print("real task_state:", ps(Q["task_state"] % TASK))
print("real task_state(tarefa inexistente):", ps(Q["task_state"] % "IALD tarefa que nao existe 414"))
for k, q in (("listening", Q["listening"] % 8081), ("owners", Q["owners"] % 8081)):
    print("sombra Get-NetTCPConnection ->", k, ps(SHADOW["Get-NetTCPConnection"] + q))
for k, q in (("servers", Q["servers"]), ("pid_alive", Q["pid_alive"] % os.getpid()), ("owners", Q["owners"] % 8081)):
    print("sombra Get-Process ->", k, ps(SHADOW["Get-Process"] + q))
    print("sombra Get-Process ObjectNotFound ->", k, ps(SHADOW["Get-ProcessNotFound"] + q))
print("sombra Get-ScheduledTask -> task_state", ps(SHADOW["Get-ScheduledTask"] + Q["task_state"] % TASK))
# the "another um.py running" query, read from the launcher itself so the tested string is the shipped one
src = open(r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\rodada_v414.py", encoding="utf-8").read()
seen = []
ns = {"__name__": "probe_win32", "__file__": os.path.join(os.path.dirname(os.path.abspath(__file__)), "probe_win32.py")}
exec(compile(src, "lancador", "exec"), ns)
i = src.index('    rc, n = ps("$ErrorActionPreference = \'Stop\'; try { $p = @(Get-CimInstance Win32_Process')   # the R13 query: python.exe and pythonw.exe, null command lines
j = src.index("\n    if rc != 0 or n != \"#0/0\":", i)
stmt = src[i:j].strip()
for label, prefix in (("real", ""), ("sombra Get-CimInstance", "function Get-CimInstance { throw [System.UnauthorizedAccessException]::new('simulado') }; ")):
    ns["ps"] = lambda c, timeout=120, prefix=prefix: ps(prefix + c, timeout)
    exec(stmt, ns)
    print(label, "-> outro um.py rodando:", (ns["rc"], ns["n"]))
