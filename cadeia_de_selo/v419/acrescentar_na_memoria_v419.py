# -*- coding: utf-8 -*-
"""acrescentar_na_memoria_v419.py -- (gerencia c1, 20/12/2026; by hand) inserts, beside, the text of a UTF-8 file (argument 1, LF only) into the
memory topic v419-preparacao-20dez.md, right before «**How to apply:**»; nothing of the topic is rewritten. Byte backup in the same folder
first; temp -> read back -> replace; the file must grow by exactly the block; the same text is never inserted twice.
usage: python -I -B -X utf8 acrescentar_na_memoria_v419.py <text file>"""
import datetime
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
P = r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory\v419-preparacao-20dez.md"
bloco = open(sys.argv[1], "rb").read().decode("utf-8")
assert "\r" not in bloco and bloco.strip()
b0 = open(P, "rb").read()
t = b0.decode("utf-8")
MARCA = "**How to apply:**"
assert t.count(MARCA) == 1 and bloco.strip() not in t
nl = "\r\n" if "\r\n" in t else "\n"
bloco = (bloco.rstrip("\n") + "\n\n").replace("\n", nl)
b1 = t.replace(MARCA, bloco + MARCA, 1).encode("utf-8")
assert len(b1) == len(b0) + len(bloco.encode("utf-8"))
bak = P + ".bak_%s" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
open(bak, "wb").write(b0)
assert open(bak, "rb").read() == b0
open(P + ".tmp", "wb").write(b1)
assert open(P + ".tmp", "rb").read() == b1
os.replace(P + ".tmp", P)
print("memoria: %d -> %d bytes | backup %s" % (len(b0), len(b1), os.path.basename(bak)))
