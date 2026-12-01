# -*- coding: utf-8 -*-
"""c1: the R19 real test from the R18 one: in the real run folder, with the run's environment and this Python, the program's own
pdflatex lookup lands on the executable the launcher's preflight uses (Z57); PowerShell is the system's (Z59)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "teste_real_R18.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:80], t.count(a))
    t = t.replace(a, b)


once('"""c1: the R18 helpers on the real machine', '"""c1: the R19 helpers on the real machine')
once('L = types.ModuleType("lanc_real18")\nL.__file__ = os.path.join(HERE, "lanc_real18.py")',
     'L = types.ModuleType("lanc_real19")\nL.__file__ = os.path.join(HERE, "lanc_real19.py")')
once('d = tempfile.mkdtemp(prefix="emjob_teste18_", dir=HERE)', 'd = tempfile.mkdtemp(prefix="emjob_teste19_", dir=HERE)')
once('c = tempfile.mkdtemp(prefix="saida18_", dir=HERE)', 'c = tempfile.mkdtemp(prefix="saida19_", dir=HERE)')
once('e2 = tempfile.mkdtemp(prefix="desprende18_", dir=HERE)', 'e2 = tempfile.mkdtemp(prefix="desprende19_", dir=HERE)')
once('''ok("nenhum homonimo dos auxiliares na pasta da rodada nem na pasta deste Python", L.helper_homonyms() == [], L.helper_homonyms())''',
     '''ce = L.candidate_tex_exe()
ok("na pasta real da rodada, a busca do proprio programa acha o mesmo pdflatex do teste previo",
   ce is not None and os.path.normcase(ce) == os.path.normcase(tx), (L.RUN, ce, tx))
ok("o PowerShell e' o do sistema, por caminho absoluto", bool(L.POWERSHELL) and os.path.isabs(L.POWERSHELL) and os.path.isfile(L.POWERSHELL),
   L.POWERSHELL)''')
open(os.path.join(HERE, "teste_real_R19.py"), "w", encoding="utf-8").write(t)
print("teste real R19 pronto")
