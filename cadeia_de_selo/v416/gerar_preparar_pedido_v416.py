# -*- coding: utf-8 -*-
"""gerar_preparar_pedido_v416.py -- derives preparar_pedido_de_lancamento_v416.py (the author's receipt and the launch request the
launcher reads) from the v415 one: v415 -> v416 in every name, nothing else. The count is asserted and the result must compile.
usage: python -X utf8 -B gerar_preparar_pedido_v416.py"""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "v415", "preparar_pedido_de_lancamento_v415.py")
OUT = os.path.join(HERE, "preparar_pedido_de_lancamento_v416.py")
raw = open(SRC, "rb").read()
t = raw.decode("utf-8")
n = t.count("v415")
assert n == 11 and "v416" not in t, n
t2 = t.replace("v415", "v416")
compile(t2, OUT, "exec")
b = t2.encode("utf-8")
open(OUT + ".tmp", "wb").write(b)
assert os.path.getsize(OUT + ".tmp") == len(b)
os.replace(OUT + ".tmp", OUT)
print(os.path.basename(OUT), len(b), hashlib.sha256(b).hexdigest()[:16], "| base", hashlib.sha256(raw).hexdigest()[:16], "| v415->v416", n)
