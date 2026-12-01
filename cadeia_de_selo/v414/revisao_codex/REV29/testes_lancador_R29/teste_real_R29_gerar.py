# -*- coding: utf-8 -*-
"""c1: the R29 real test from the R28 one, plus: the gate's own expression, on the real PowerShell, does not take a name with a
no-break space before um.py and takes um.py received as an argument after a tab (Z101); in the log the detached launchers
wrote, every line carries the PID of its process and the first line of each detached launcher is its own start (Z102: the
position, not only the presence)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "teste_real_R28.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:80], t.count(a))
    t = t.replace(a, b)


once('"""c1: the R28 helpers on the real machine', '"""c1: the R29 helpers on the real machine')
once('L = types.ModuleType("lanc_real28")\nL.__file__ = os.path.join(HERE, "lanc_real28.py")',
     'L = types.ModuleType("lanc_real29")\nL.__file__ = os.path.join(HERE, "lanc_real29.py")')
once('d = tempfile.mkdtemp(prefix="emjob_teste28_", dir=HERE)', 'd = tempfile.mkdtemp(prefix="emjob_teste29_", dir=HERE)')
once('c = tempfile.mkdtemp(prefix="saida28_", dir=HERE)', 'c = tempfile.mkdtemp(prefix="saida29_", dir=HERE)')
once('e2 = tempfile.mkdtemp(prefix="desprende28_", dir=HERE)', 'e2 = tempfile.mkdtemp(prefix="desprende29_", dir=HERE)')
once('pd = tempfile.mkdtemp(prefix="pipe28_", dir=HERE)', 'pd = tempfile.mkdtemp(prefix="pipe29_", dir=HERE)')
once('''# Z97: the detached launcher's first line of the log is its own start
seen97 = open(logp, encoding="utf-8").read() if os.path.exists(logp) else ""
first97 = [x for x in seen97.splitlines() if "launcher started: pid" in x]
ok("Z97: o lancador desprendido registra o proprio inicio, com o PID, antes dos portoes",
   len(first97) >= 3 and all("detached from the calling session" in x for x in first97), first97[:1])
print("falhas:", bad)''', r'''# Z101: the gate's own expression on the real PowerShell: a no-break space is part of a name, a tab separates arguments
rc101, n101 = L.ps("$t = [char]9; $n = [char]160; $p = @([pscustomobject]@{CommandLine='python.exe um.py'}, "
                   "[pscustomobject]@{CommandLine=('python.exe' + $t + 'um.py')}, "
                   "[pscustomobject]@{CommandLine=('python.exe C:/x/foo' + $n + 'um.py')}, "
                   "[pscustomobject]@{CommandLine=('python.exe' + $n + 'um.py')}, "
                   "[pscustomobject]@{CommandLine=('python.exe tarefa.py' + $t + 'um.py')}, "
                   "[pscustomobject]@{CommandLine='python.exe forum.py'}); '#' + @($p | Where-Object { %s }).Count + '/' + "
                   "@($p | Where-Object { %s }).Count" % (L.OTHER_UM_PRED, L.UNREADABLE_PRED))
ok("Z101: no PowerShell real, um nome com espaco inseparavel antes de um.py nao e' tomado; um.py depois de tabulacao e' (tambem como argumento)",
   rc101 == 0 and n101 == "#3/0", (rc101, n101, L.OTHER_UM_PRED))
# Z97 + Z102: every line of the log carries the PID of its process; the first line of each detached launcher is its own start
import re as _re
lines97 = (open(logp, encoding="utf-8").read() if os.path.exists(logp) else "").splitlines()
tag97 = [_re.match(r"^\d{4}-\d\d-\d\d \d\d:\d\d:\d\d \[(\d+)\] ", x) for x in lines97]
starts97 = [(i_, int(tag97[i_].group(1))) for i_, x in enumerate(lines97) if tag97[i_] and "launcher started: pid" in x]
first_of = {}
for i_, m_ in enumerate(tag97):
    if m_ and int(m_.group(1)) not in first_of:
        first_of[int(m_.group(1))] = i_
detached97 = sorted({pid_ for _, pid_ in starts97})
ok("Z97/Z102: toda linha do log leva o PID de quem a escreveu, e a primeira linha de cada lancador desprendido e' o seu proprio inicio",
   all(tag97) and len(starts97) >= 3 and len(detached97) >= 3
   and all("detached from the calling session" in lines97[i_] and ("launcher started: pid %d " % pid_) in lines97[i_] for i_, pid_ in starts97)
   and all("launcher started: pid %d " % pid_ in lines97[first_of[pid_]] for pid_ in detached97),
   (len(lines97), len(starts97), [lines97[first_of[pid_]][20:70] for pid_ in detached97][:3]))
print("falhas:", bad)''')
open(os.path.join(HERE, "teste_real_R29.py"), "w", encoding="utf-8").write(t)
print("teste real R29 pronto")
