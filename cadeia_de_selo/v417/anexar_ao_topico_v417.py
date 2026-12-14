# -*- coding: utf-8 -*-
"""anexar_ao_topico_v417.py -- (gerencia c1) appends a block AO LADO to a memory topic: backup of BYTES in the same folder, writing by
temporary, the line ends of the file kept, the size checked to have grown; idempotent by the marker of the block's first line.
usage: python -B -X utf8 anexar_ao_topico_v417.py <topic file name in the memory folder> <text file with the block>"""
import re
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
MEM = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
p = MEM / sys.argv[1]
bloco = Path(sys.argv[2]).read_bytes().decode("utf-8").replace("\r\n", "\n").strip("\n")
m = re.search(r"<!-- [a-z0-9_]+ -->", bloco.split("\n")[0])
assert m, "the first line of the block must carry its marker"
raw = p.read_bytes()
if m.group(0).encode() in raw:
    print("JA ESTA:", p.name)
    raise SystemExit(0)
nl = "\r\n" if raw.count(b"\r\n") > raw.count(b"\n") // 2 else "\n"
novo = raw.rstrip(b"\r\n") + (nl * 2).encode() + bloco.replace("\n", nl).encode("utf-8") + nl.encode()
assert len(novo) > len(raw)
p.with_name(p.name + ".bak_" + time.strftime("%Y%m%d_%H%M%S") + "_c1").write_bytes(raw)
tmp = p.with_name(p.name + ".tmp_c1")
tmp.write_bytes(novo)
assert tmp.read_bytes() == novo
tmp.replace(p)
print("%s: %d -> %d B" % (p.name, len(raw), len(novo)))
