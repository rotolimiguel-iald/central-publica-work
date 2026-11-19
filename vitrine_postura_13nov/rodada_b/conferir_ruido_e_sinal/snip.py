# -*- coding: utf-8 -*-
"""Leitura apenas: imprime trechos curtos em torno de cada ocorrencia de um regex.
Uso: python snip.py <arquivo> <regex> [janela=160] [max=40] [linhas=a-b]
"""
import re
import sys

path = sys.argv[1]
pat = re.compile(sys.argv[2], re.IGNORECASE)
win = int(sys.argv[3]) if len(sys.argv) > 3 else 160
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 40
rng = None
if len(sys.argv) > 5:
    a, b = sys.argv[5].split("-")
    rng = (int(a), int(b))
n = 0
with open(path, "r", encoding="utf-8", errors="replace") as fh:
    for i, line in enumerate(fh, 1):
        if rng and not (rng[0] <= i <= rng[1]):
            continue
        for m in pat.finditer(line):
            s = max(0, m.start() - win)
            e = min(len(line), m.end() + win)
            print(f"{i}:{m.start()}: ...{line[s:e].strip()}...")
            n += 1
            if n >= mx:
                print("[max]")
                sys.exit(0)
print(f"[total impresso {n}]")
