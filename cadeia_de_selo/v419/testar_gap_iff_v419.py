# -*- coding: utf-8 -*-
"""testar_gap_iff_v419.py -- (gerencia c1, 21/12/2026, 00h5x; by hand) compiles apart, against the built box C:\\t\\k419\\final and read only,
the two CODE changes of table r7 before they enter the table:
  (1) Fronteira418.QWEN.ConexaoKMSGKLS: after the proof of `gapEspectralPolinomial_vale`, the lemma `gapEspectralPolinomial_iff`, which says
      what the statement says as typed: it is the positivity of the gap (`n` does not enter, and `p` need not be a polynomial);
  (2) Fronteira418.QWEN.MapaDeBloqueios: the string of the entry of the Hessian says that the theorem is the Hessian not semidefinite, and
      that the non convexity is the calculus step [KNOWN].
Each change is applied to the clean form (limpas\\), which already carries the earlier changes of the table; the old text must occur exactly
once at the start of a line, as the assembler asks. A `#print axioms` of the new lemma, and of `contagemBloqueios` (it reduces the list by
`decide`), is appended. The scratch files go to the folder of argument 1; lean is called directly with the search path of the box (argument
2, a file with LEAN_PATH); nothing is written under C:\\t. Each log is the compiler output followed by «rc=<rc> em <s> s».
usage: python -I -B -X utf8 testar_gap_iff_v419.py <scratch folder> <file with LEAN_PATH>"""
import hashlib
import os
import re
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import trocas_dos_novos_v419_r7 as R7   # noqa: E402  (the same texts the table will carry; importing writes nothing)

LEAN = os.path.expanduser(r"~\.elan\bin\lean.exe")
CASOS = [
    ("Fronteira418.QWEN.ConexaoKMSGKLS", "Fronteira418.QWEN.gapEspectralPolinomial_iff"),
    ("Fronteira418.QWEN.MapaDeBloqueios", "Fronteira418.QWEN.contagemBloqueios"),
]
out_dir, lp_file = sys.argv[1], sys.argv[2]
lean_path = open(lp_file, encoding="utf-8").read().strip()
assert lean_path and r"c:\t\k419\final" in lean_path.lower(), "not the search path of the box"
env = dict(os.environ, LEAN_PATH=lean_path)
os.makedirs(out_dir, exist_ok=True)
rc_total = 0
for mod, ver in CASOS:
    src = os.path.join(HERE, "limpas", "TGLExt", *mod.split(".")) + ".lean"
    s = open(src, "rb").read().decode("utf-8")
    assert "\r" not in s
    for de, para, _porque in R7.CODIGO[mod]:
        n = len(re.findall(r"(?m)^" + re.escape(de), s))
        assert n == 1, (mod, de, n)
        s = re.sub(r"(?m)^" + re.escape(de), lambda m, para=para: para, s, count=1)
    s = s.rstrip("\n") + "\n\n#print axioms %s\n" % ver
    fp = os.path.join(out_dir, mod.split(".")[-1] + "_r7.lean")
    open(fp, "wb").write(s.encode("utf-8"))
    t0 = time.time()
    r = subprocess.run([LEAN, fp], cwd=r"C:\t\k419\final", env=env, capture_output=True, timeout=1800)   # the box folder: elan reads its lean-toolchain
    dt = round(time.time() - t0)
    log = os.path.join(out_dir, mod.split(".")[-1] + "_r7_compilar.log")
    txt = ("# %s sha256 %s\n" % (fp, hashlib.sha256(s.encode("utf-8")).hexdigest()) + r.stdout.decode("utf-8", "replace")
           + r.stderr.decode("utf-8", "replace") + "rc=%d em %d s\n" % (r.returncode, dt))
    open(log, "wb").write(txt.encode("utf-8"))
    print("==", mod)
    print(txt[-1200:])
    rc_total |= r.returncode
sys.exit(rc_total)
