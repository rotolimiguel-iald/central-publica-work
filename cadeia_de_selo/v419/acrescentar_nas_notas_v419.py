# -*- coding: utf-8 -*-
"""acrescentar_nas_notas_v419.py -- (gerencia c1, 20/12/2026; by hand) inserts the text of a UTF-8 file (argument 1, LF only) into
NOTAS_DA_MONTAGEM_v419.md right before «## A fazer, nesta ordem» (the end of the last section of what was done). Nothing is rewritten:
corrections go beside. Byte backup first; temp -> read back -> replace; the file must grow by exactly the inserted bytes; the same text
is never inserted twice.
usage: python -I -B -X utf8 acrescentar_nas_notas_v419.py <text file>"""
import datetime
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(V, "NOTAS_DA_MONTAGEM_v419.md")
bloco = open(sys.argv[1], "rb").read().decode("utf-8")
assert "\r" not in bloco and bloco.strip()
bloco = bloco.rstrip("\n") + "\n\n"
b0 = open(P, "rb").read()
t = b0.decode("utf-8")
MARCA = "## A fazer, nesta ordem\n\n"
assert t.count(MARCA) == 1 and bloco.strip() not in t
b1 = t.replace(MARCA, bloco + MARCA, 1).encode("utf-8")
assert len(b1) == len(b0) + len(bloco.encode("utf-8"))
bak = P + ".bak_%s" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
open(bak, "wb").write(b0)
assert open(bak, "rb").read() == b0
open(P + ".tmp", "wb").write(b1)
assert open(P + ".tmp", "rb").read() == b1
os.replace(P + ".tmp", P)
print("NOTAS: %d -> %d bytes | backup %s" % (len(b0), len(b1), os.path.basename(bak)))
