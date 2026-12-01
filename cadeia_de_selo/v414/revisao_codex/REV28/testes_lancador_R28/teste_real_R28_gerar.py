# -*- coding: utf-8 -*-
"""c1: the R28 real test from the R27 one, plus: the gate's own expression for another run, on the real PowerShell, finds um.py
after a tab and before a tab, and does not find names that only contain it (Z96); the detached launcher's first line of the log
is its own start, with its PID (Z97)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "teste_real_R27.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:80], t.count(a))
    t = t.replace(a, b)


once('"""c1: the R27 helpers on the real machine', '"""c1: the R28 helpers on the real machine')
once('L = types.ModuleType("lanc_real27")\nL.__file__ = os.path.join(HERE, "lanc_real27.py")',
     'L = types.ModuleType("lanc_real28")\nL.__file__ = os.path.join(HERE, "lanc_real28.py")')
once('d = tempfile.mkdtemp(prefix="emjob_teste27_", dir=HERE)', 'd = tempfile.mkdtemp(prefix="emjob_teste28_", dir=HERE)')
once('c = tempfile.mkdtemp(prefix="saida27_", dir=HERE)', 'c = tempfile.mkdtemp(prefix="saida28_", dir=HERE)')
once('e2 = tempfile.mkdtemp(prefix="desprende27_", dir=HERE)', 'e2 = tempfile.mkdtemp(prefix="desprende28_", dir=HERE)')
once('pd = tempfile.mkdtemp(prefix="pipe27_", dir=HERE)', 'pd = tempfile.mkdtemp(prefix="pipe28_", dir=HERE)')
once('''print("falhas:", bad)''', '''# Z96: the gate's own expression for another run, on the real PowerShell
rc96, n96 = L.ps("$t = [char]9; $p = @([pscustomobject]@{CommandLine='python.exe um.py'}, [pscustomobject]@{CommandLine=('python.exe' + $t + 'um.py')}, "
                 "[pscustomobject]@{CommandLine='python.exe C:/x/um.py'}, [pscustomobject]@{CommandLine=('python.exe um.py' + $t + 'arg')}, "
                 "[pscustomobject]@{CommandLine='python.exe forum.py'}, [pscustomobject]@{CommandLine='python.exe um.pyc'}, "
                 "[pscustomobject]@{CommandLine='python.exe C:/x/sum.py'}); '#' + @($p | Where-Object { %s }).Count + '/' + "
                 "@($p | Where-Object { %s }).Count" % (L.OTHER_UM_PRED, L.UNREADABLE_PRED))
ok("Z96: a expressao do portao, no PowerShell real, acha um.py depois e antes de tabulacao e nao acha forum.py, um.pyc nem sum.py",
   rc96 == 0 and n96 == "#4/0" and "% (OTHER_UM_PRED, UNREADABLE_PRED))" in SRC, (rc96, n96, L.OTHER_UM_PRED))   # the gate's query is built from these very constants
# Z97: the detached launcher's first line of the log is its own start
seen97 = open(logp, encoding="utf-8").read() if os.path.exists(logp) else ""
first97 = [x for x in seen97.splitlines() if "launcher started: pid" in x]
ok("Z97: o lancador desprendido registra o proprio inicio, com o PID, antes dos portoes",
   len(first97) >= 3 and all("detached from the calling session" in x for x in first97), first97[:1])
print("falhas:", bad)''')
open(os.path.join(HERE, "teste_real_R28.py"), "w", encoding="utf-8").write(t)
print("teste real R28 pronto")
