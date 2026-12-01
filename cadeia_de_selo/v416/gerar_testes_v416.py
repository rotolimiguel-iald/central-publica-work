# -*- coding: utf-8 -*-
"""gerar_testes_v416.py -- derives the launcher test battery of the v416 (testes_lancador_v416\\testes_v416.py) from the v415
battery, by the same mapping that derives the launcher: v415 -> v416 (names, chain folder, sandbox), v413 -> v415 (the sealed base
the launcher pins), k415 -> k416. The inherited case of an earlier run's marker keeps its name and its file in the test folder.
usage: python -X utf8 -B gerar_testes_v416.py"""
import ast
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "v415", "testes_lancador_v415", "testes_v415.py")
OUTD = os.path.join(HERE, "testes_lancador_v416")
OUT = os.path.join(OUTD, "testes_v416.py")
raw = open(SRC, "rb").read()
t = raw.decode("utf-8")
nl = "\r\n" if "\r\n" in t else "\n"
t = t.replace(nl, "\n")
assert "\x00" not in t
n415, n413, k415 = t.count("v415"), t.count("v413"), t.count("k415")
t = t.replace("v415", "\x00").replace("v413", "v415").replace("\x00", "v416").replace("k415", "k416")
assert "v413" not in t and "k415" not in t
left = sorted(set(ln.strip()[:120] for ln in t.splitlines() if "v414" in ln))
ast.parse(t)
os.makedirs(OUTD, exist_ok=True)
out = t.replace("\n", nl).encode("utf-8")
open(OUT + ".tmp", "wb").write(out)
os.replace(OUT + ".tmp", OUT)
print("testes_v416.py", len(out), hashlib.sha256(out).hexdigest()[:16], "| base", hashlib.sha256(raw).hexdigest()[:16],
      "| v415->v416 %d, v413->v415 %d, k415->k416 %d | linhas com v414 que ficam: %d" % (n415, n413, k415, len(left)))
