# -*- coding: utf-8 -*-
"""acrescentar_item_afazer_v419.py -- (gerencia c1, 21/12/2026; by hand) inserts the text of a UTF-8 file (argument 1, LF only) as the new
FIRST item of the list «## A fazer, nesta ordem» of NOTAS_DA_MONTAGEM_v419.md, right after the heading; the older items stay as they are.
Nothing is rewritten: corrections go beside. Byte backup first; temp -> read back -> replace; the file must grow by exactly the inserted
bytes; the same text is never inserted twice.
usage: python -I -B -X utf8 acrescentar_item_afazer_v419.py <text file>"""
import datetime
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(V, "NOTAS_DA_MONTAGEM_v419.md")
item = open(sys.argv[1], "rb").read().decode("utf-8")
assert "\r" not in item and item.strip()
item = item.rstrip("\n") + "\n"
b0 = open(P, "rb").read()
t = b0.decode("utf-8")
MARCA = "## A fazer, nesta ordem\n\n"
assert t.count(MARCA) == 1 and item.strip() not in t
b1 = t.replace(MARCA, MARCA + item, 1).encode("utf-8")
assert len(b1) == len(b0) + len(item.encode("utf-8"))
bak = P + ".bak_%s_antes_do_item" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
open(bak, "wb").write(b0)
assert open(bak, "rb").read() == b0
tmp = P + ".tmp"
open(tmp, "wb").write(b1)
assert open(tmp, "rb").read() == b1
os.replace(tmp, P)
assert open(P, "rb").read() == b1
print("item inserido: %d -> %d B | backup %s" % (len(b0), len(b1), os.path.basename(bak)))
