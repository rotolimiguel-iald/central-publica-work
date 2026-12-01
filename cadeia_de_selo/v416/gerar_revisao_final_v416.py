# -*- coding: utf-8 -*-
"""gerar_revisao_final_v416.py -- derives revisao_final_v416.py (the manager's final review, after the installation and before the handoff)
from the v415 one: v415 -> v416 in every name and the run folder k415 -> k416. The mentions of the v412 (the top that stays in the body
of the article) are kept. Counts asserted; the result must compile.
usage: python -X utf8 -B gerar_revisao_final_v416.py"""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "v415", "revisao_final_v415.py")
OUT = os.path.join(HERE, "revisao_final_v416.py")
raw = open(SRC, "rb").read()
t = raw.decode("utf-8")
n415, n412, nk = t.count("v415"), t.count("v412"), t.count("k415")
assert (n415, n412, nk) == (29, 4, 1) and "v416" not in t and "v413" not in t and "v414" not in t, (n415, n412, nk)
t = t.replace("v415", "v416").replace("k415", "k416")
compile(t, OUT, "exec")
b = t.encode("utf-8")
open(OUT + ".tmp", "wb").write(b)
assert os.path.getsize(OUT + ".tmp") == len(b)
os.replace(OUT + ".tmp", OUT)
print(os.path.basename(OUT), len(b), hashlib.sha256(b).hexdigest()[:16], "| base", hashlib.sha256(raw).hexdigest()[:16], "| v415->v416", n415)
