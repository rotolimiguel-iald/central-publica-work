# -*- coding: utf-8 -*-
"""c1: the R18 real test from the R17 one: the caller started with no console at all (pythonw.exe, sys.stdout None) still
relaunches the launcher detached and exits with 30, and the detached launcher reads the request by its absolute path (Z54, Z55)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "teste_real_R17.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:80], t.count(a))
    t = t.replace(a, b)


once('"""c1: the R17 helpers on the real machine', '"""c1: the R18 helpers on the real machine')
once('L = types.ModuleType("lanc_real17")\nL.__file__ = os.path.join(HERE, "lanc_real17.py")',
     'L = types.ModuleType("lanc_real18")\nL.__file__ = os.path.join(HERE, "lanc_real18.py")')
once('d = tempfile.mkdtemp(prefix="emjob_teste17_", dir=HERE)', 'd = tempfile.mkdtemp(prefix="emjob_teste18_", dir=HERE)')
once('c = tempfile.mkdtemp(prefix="saida17_", dir=HERE)', 'c = tempfile.mkdtemp(prefix="saida18_", dir=HERE)')
once('e2 = tempfile.mkdtemp(prefix="desprende17_", dir=HERE)', 'e2 = tempfile.mkdtemp(prefix="desprende18_", dir=HERE)')
once('''ok("pedido relativo de outra pasta: o lancador desprendido o procura na pasta do chamador",''',
     '''ok("pedido relativo de outra pasta: o lancador desprendido, na sua propria pasta, le o pedido pelo caminho absoluto",''')
once('''print("falhas:", bad)''', '''# Z54: the caller with no console at all (pythonw.exe: sys.stdout is None)
PYW = os.path.join(os.path.dirname(sys.executable), "pythonw.exe")
n_cons = len([f for f in os.listdir(e2) if f.startswith("rodada_v414_lancador_console_")])
q = subprocess.run([PYW, "-X", "utf8", os.path.join(e2, "rodada_v414.py"), "--revisao", "pedido_relativo.json"],
                   capture_output=True, cwd=sub, timeout=120, env=env_s)
seen3 = ""
for _ in range(60):
    seen3 = open(logp, encoding="utf-8").read() if os.path.exists(logp) else ""
    if seen3.count("launcher failed before the run record") >= 3:
        break
    time.sleep(1)
last3 = [x for x in seen3.splitlines() if "launcher failed before the run record" in x][-1:]
cons3 = [f for f in os.listdir(e2) if f.startswith("rodada_v414_lancador_console_")]
ok("sem console nenhum (pythonw): o chamador se relanca desprendido e sai com 30; o desprendido le o pedido e grava no log",
   q.returncode == 30 and seen3.count("relaunched detached") >= 3 and bool(last3) and "JSONDecodeError" in last3[0]
   and len(cons3) == n_cons + 1 and q.stdout == b"" and q.stderr == b"",
   (q.returncode, seen3.count("relaunched detached"), last3[0][-120:] if last3 else None, len(cons3), n_cons, q.stderr[:200]))
# Z55 on the real machine: the helpers by absolute path from the absolute PATH directories, and no homonym in the run folder
tx, nv = L.trusted_exe("pdflatex"), L.trusted_exe("nvidia-smi")
ok("auxiliares por caminho absoluto: pdflatex e nvidia-smi achados so' em diretorios absolutos do PATH",
   bool(tx) and bool(nv) and os.path.isabs(tx) and os.path.isabs(nv) and os.path.isfile(tx) and os.path.isfile(nv)
   and L.tex_cmd("t.tex")[0] == tx, (tx, nv))
ok("nenhum homonimo dos auxiliares na pasta da rodada nem na pasta deste Python", L.helper_homonyms() == [], L.helper_homonyms())
print("falhas:", bad)''')
open(os.path.join(HERE, "teste_real_R18.py"), "w", encoding="utf-8").write(t)
print("teste real R18 pronto")
