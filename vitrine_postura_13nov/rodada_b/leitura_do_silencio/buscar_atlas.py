# -*- coding: utf-8 -*-
"""So leitura. Busca termos no Atlas e imprime linha e trecho curto.
Uso: buscar_atlas.py [--max N] [--w W] termo1 termo2 ..."""
import re, sys
P = r"C:\IALD\Central de Patentes\memory\TGL_ATLAS.md"
args = sys.argv[1:]
MAX, W = 15, 200
while args and args[0].startswith("--"):
    k = args.pop(0)
    if k == "--max": MAX = int(args.pop(0))
    elif k == "--w": W = int(args.pop(0))
txt = open(P, "rb").read().decode("utf-8", "replace").splitlines()
for t in args:
    rx = re.compile(t, re.I)
    n = 0; seen = set()
    print("=" * 20, t)
    for i, line in enumerate(txt, 1):
        m = rx.search(line)
        if not m: continue
        a = max(0, m.start() - W); z = min(len(line), m.end() + W)
        frag = line[a:z]
        if frag in seen: continue
        seen.add(frag); n += 1
        print(f"L{i}: ...{frag}...")
        if n >= MAX: print("(limite)"); break
