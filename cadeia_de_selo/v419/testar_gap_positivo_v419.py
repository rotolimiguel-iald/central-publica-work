# -*- coding: utf-8 -*-
"""testar_gap_positivo_v419.py -- (gerencia c1, 20/12/2026, 22h5x; by hand) compiles, against the built box C:\\t\\k419\\final and read only, the
clean form of Fronteira418.QWEN.ConexaoKMSGKLS with the two CODE lines that would make `gapEspectralPolinomial` say something: as typed,
`∃ p : ℕ → ℕ, 1 / (p n : ℝ) ≤ gapEspectral c` holds with p = 0, because 1/0 = 0 in Lean; the change asks 0 < p n, and the proof gives the
positivity of the same constant p = ⌈1/β_TGL⌉. The scratch file goes to the session scratchpad (argument 1); lean is called directly with
the search path the box printed before (argument 2, a file with LEAN_PATH); nothing is written under C:\\t. A `#print axioms` of the theorem
is appended. The log is the compiler output followed by «rc=<rc> em <s> s».
usage: python -I -B -X utf8 testar_gap_positivo_v419.py <scratch folder> <file with LEAN_PATH>"""
import hashlib
import os
import re
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "limpas", "TGLExt", "Fronteira418", "QWEN", "ConexaoKMSGKLS.lean")
LEAN = os.path.expanduser(r"~\.elan\bin\lean.exe")
CODIGO = [
    ("  ∃ p : ℕ → ℕ, 1 / (p n : ℝ) ≤ gapEspectral c", "  ∃ p : ℕ → ℕ, 0 < p n ∧ 1 / (p n : ℝ) ≤ gapEspectral c"),
    ("  refine ⟨fun _ => ⌈1 / β_TGL c⌉₊, ?_⟩", "  refine ⟨fun _ => ⌈1 / β_TGL c⌉₊, Nat.ceil_pos.mpr (one_div_pos.mpr (β_TGL_pos c)), ?_⟩"),
]
out_dir, lp_file = sys.argv[1], sys.argv[2]
s = open(SRC, "rb").read().decode("utf-8")
assert "\r" not in s
for de, para in CODIGO:
    n = len(re.findall(r"(?m)^" + re.escape(de), s))
    assert n == 1, (de, n)
    s = re.sub(r"(?m)^" + re.escape(de), lambda m, para=para: para, s, count=1)
s = s.rstrip("\n") + "\n\n#print axioms Fronteira418.QWEN.gapEspectralPolinomial_vale\n"
os.makedirs(out_dir, exist_ok=True)
fp = os.path.join(out_dir, "ConexaoKMSGKLS_gap_positivo.lean")
open(fp, "wb").write(s.encode("utf-8"))
lean_path = open(lp_file, encoding="utf-8").read().strip()
assert lean_path and r"c:\t\k419\final" in lean_path.lower(), "not the search path of the box"
env = dict(os.environ, LEAN_PATH=lean_path)
t0 = time.time()
r = subprocess.run([LEAN, fp], cwd=r"C:\t\k419\final", env=env, capture_output=True, timeout=1800)   # the box folder: elan reads its lean-toolchain
dt = round(time.time() - t0)
log = os.path.join(out_dir, "ConexaoKMSGKLS_gap_positivo_compilar.log")
txt = ("# %s sha256 %s\n" % (fp, hashlib.sha256(s.encode("utf-8")).hexdigest()) + r.stdout.decode("utf-8", "replace")
       + r.stderr.decode("utf-8", "replace") + "rc=%d em %d s\n" % (r.returncode, dt))
open(log, "wb").write(txt.encode("utf-8"))
print(txt[-1500:])
sys.exit(r.returncode)
