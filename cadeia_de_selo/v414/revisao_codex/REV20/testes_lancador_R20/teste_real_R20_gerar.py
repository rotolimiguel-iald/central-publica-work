# -*- coding: utf-8 -*-
"""c1: the R20 real test from the R19 one: the TeX preflight takes the absolute path compared at the gate (Z63); the
identification and the three passes run on that very executable."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "teste_real_R19.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:80], t.count(a))
    t = t.replace(a, b)


once('"""c1: the R19 helpers on the real machine', '"""c1: the R20 helpers on the real machine')
once('L = types.ModuleType("lanc_real19")\nL.__file__ = os.path.join(HERE, "lanc_real19.py")',
     'L = types.ModuleType("lanc_real20")\nL.__file__ = os.path.join(HERE, "lanc_real20.py")')
once('d = tempfile.mkdtemp(prefix="emjob_teste19_", dir=HERE)', 'd = tempfile.mkdtemp(prefix="emjob_teste20_", dir=HERE)')
once('c = tempfile.mkdtemp(prefix="saida19_", dir=HERE)', 'c = tempfile.mkdtemp(prefix="saida20_", dir=HERE)')
once('e2 = tempfile.mkdtemp(prefix="desprende19_", dir=HERE)', 'e2 = tempfile.mkdtemp(prefix="desprende20_", dir=HERE)')
once('''ok("pdflatex identificado", L.tex_options() is not None, L.tex_options())
ok("teste previo do TeX dentro do job, pelo selo pinado (preambulo)", L.tex_works() is True)
ok("teste previo do TeX dentro do job, pelo selo pinado (artigo, dois passes)", L.article_compiles() is True)
L.SEAL["sha256"] = "0" * 64
ok("com o selo fora do pino, o teste previo do TeX recusa", L.tex_works() is False and L.article_compiles() is False)''',
     '''TX = L.trusted_exe("pdflatex")
ok("pdflatex identificado, pelo caminho absoluto comparado", L.tex_options(TX) is not None, (TX, L.tex_options(TX)))
ok("teste previo do TeX dentro do job, pelo selo pinado (preambulo)", L.tex_works(TX) is True)
ok("teste previo do TeX dentro do job, pelo selo pinado (artigo, dois passes)", L.article_compiles(TX) is True)
L.SEAL["sha256"] = "0" * 64
ok("com o selo fora do pino, o teste previo do TeX recusa", L.tex_works(TX) is False and L.article_compiles(TX) is False)''')
once('''   and L.tex_cmd("t.tex")[0] == tx, (tx, nv))''', '''   and L.tex_cmd("t.tex", tx)[0] == tx, (tx, nv))''')
open(os.path.join(HERE, "teste_real_R20.py"), "w", encoding="utf-8").write(t)
print("teste real R20 pronto")
