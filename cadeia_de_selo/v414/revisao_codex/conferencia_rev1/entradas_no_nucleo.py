# -*- coding: utf-8 -*-
"""c1, read-only: inputs the sealed v413 core says it read, and absolute paths into the live tree that the candidate carries."""
import collections
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
with open(os.path.join(NOS, "um_absoluto.json"), encoding="utf-8") as f:
    core = json.load(f)
hit = collections.defaultdict(list)


def walk(x, w):
    if isinstance(x, dict):
        for k, v in x.items():
            walk(v, w + "." + k)
    elif isinstance(x, list):
        for v in x:
            walk(v, w)
    elif isinstance(x, str) and 3 < len(x) < 300 and re.match(r"^[A-Za-z]:[\\/]", x):
        p = os.path.normpath(x)
        if "Haja_Luz" in p and "\\cache\\" not in p:
            hit[p].append(w[:100])


walk(core, "")
print("== caminhos no nucleo selado:", len(hit))
for p, w in sorted(hit.items())[:70]:
    print(" ", "ok " if os.path.exists(p) else "---", p.split("Haja_Luz\\")[-1][:120], "<-", w[0], len(w))

seen = collections.Counter()
rx = re.compile(r"[A-Za-z]:[\\/]{1,4}IALD[\\/]{1,4}Artigo[\\/]{1,4}Haja_Luz[^\"'\n<>|*?]{0,160}")
with open(r"C:\t\k414c\candidato\um.py", encoding="utf-8") as f:
    for line in f:
        for m in rx.finditer(line):
            v = re.sub(r"[\\/]+", "/", m.group(0))
            seen["/".join(v.split("/")[:8])] += 1
print("== caminhos absolutos da arvore viva no candidato:", sum(seen.values()))
for k, v in sorted(seen.items())[:70]:
    print(" ", v, k)
