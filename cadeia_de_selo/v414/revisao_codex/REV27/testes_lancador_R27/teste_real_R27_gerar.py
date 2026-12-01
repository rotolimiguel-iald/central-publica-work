# -*- coding: utf-8 -*-
"""c1: the R27 real test from the R26 one, plus Z93 on the real PowerShell: the gate's predicate for an unreadable command line
(null, empty or blank) is in the launcher's query, and real PowerShell counts all three synthetic forms as unreadable and a
normal command line as readable."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "teste_real_R26.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:80], t.count(a))
    t = t.replace(a, b)


once('"""c1: the R26 helpers on the real machine', '"""c1: the R27 helpers on the real machine')
once('L = types.ModuleType("lanc_real26")\nL.__file__ = os.path.join(HERE, "lanc_real26.py")',
     'L = types.ModuleType("lanc_real27")\nL.__file__ = os.path.join(HERE, "lanc_real27.py")')
once('d = tempfile.mkdtemp(prefix="emjob_teste26_", dir=HERE)', 'd = tempfile.mkdtemp(prefix="emjob_teste27_", dir=HERE)')
once('c = tempfile.mkdtemp(prefix="saida26_", dir=HERE)', 'c = tempfile.mkdtemp(prefix="saida27_", dir=HERE)')
once('e2 = tempfile.mkdtemp(prefix="desprende26_", dir=HERE)', 'e2 = tempfile.mkdtemp(prefix="desprende27_", dir=HERE)')
once('pd = tempfile.mkdtemp(prefix="pipe26_", dir=HERE)', 'pd = tempfile.mkdtemp(prefix="pipe27_", dir=HERE)')
once('''print("falhas:", bad)''', '''# Z93: the gate's predicate for an unreadable command line, on the real PowerShell
PRED = "[string]::IsNullOrWhiteSpace($_.CommandLine)"
rc93, n93 = L.ps("$p = @([pscustomobject]@{CommandLine=$null}, [pscustomobject]@{CommandLine=''}, [pscustomobject]@{CommandLine='   '}, "
                 "[pscustomobject]@{CommandLine='python.exe x.py'}); '#' + @($p | Where-Object { %s }).Count" % PRED)
ok("Z93: a consulta do portao usa o predicado, e o PowerShell real conta nula, vazia e em branco como ilegiveis (e a normal nao)",
   PRED in SRC and rc93 == 0 and n93 == "#3", (rc93, n93))
print("falhas:", bad)''')
open(os.path.join(HERE, "teste_real_R27.py"), "w", encoding="utf-8").write(t)
print("teste real R27 pronto")
