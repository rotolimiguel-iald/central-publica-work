# -*- coding: utf-8 -*-
"""Leitura apenas: trechos em torno de ocorrencias de regex, sem repetir trechos identicos.
Uso: python snip2.py <arquivo> <regex> [janela=160] [max=40]
"""
import re
import sys

path = sys.argv[1]
pat = re.compile(sys.argv[2], re.IGNORECASE)
win = int(sys.argv[3]) if len(sys.argv) > 3 else 160
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 40
seen = set()
n = 0
dup = 0
with open(path, "r", encoding="utf-8", errors="replace") as fh:
    for i, line in enumerate(fh, 1):
        for m in pat.finditer(line):
            s = max(0, m.start() - win)
            e = min(len(line), m.end() + win)
            snip = line[s:e].strip()
            key = snip
            if key in seen:
                dup += 1
                continue
            seen.add(key)
            print(f"{i}:{m.start()}: ...{snip}...")
            n += 1
            if n >= mx:
                print("[max]")
                sys.exit(0)
print(f"[total {n}; repetidos omitidos {dup}]")
