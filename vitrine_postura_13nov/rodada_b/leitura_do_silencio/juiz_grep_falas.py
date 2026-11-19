# -*- coding: utf-8 -*-
# Juiz: so leitura. Procura palavras nas falas por bytes (OPERADOR_*verbatim*.txt) sob work\.
import os, re, hashlib, sys
W = r"C:\IALD\Central de Patentes\work"
pats = sys.argv[1:]
rx = [re.compile(p, re.I) for p in pats]
hits = {p: [] for p in pats}
n = 0
for root, ds, fs in os.walk(W):
    for f in fs:
        if f.startswith("OPERADOR_") and "verbatim" in f and f.endswith(".txt"):
            p = os.path.join(root, f)
            n += 1
            try:
                b = open(p, "rb").read()
            except Exception as e:
                print("!! FALHA", p, e); continue
            t = b.decode("utf-8", "replace")
            for pat, r in zip(pats, rx):
                for m in r.finditer(t):
                    s = max(0, m.start() - 120); e = min(len(t), m.end() + 120)
                    ln = t.count("\n", 0, m.start()) + 1
                    hits[pat].append((p, ln, hashlib.sha256(b).hexdigest()[:16], t[s:e].replace("\n", " ")))
print("falas varridas:", n)
for pat in pats:
    print("=" * 90)
    print("PADRAO", pat, "->", len(hits[pat]))
    seen = set()
    for p, ln, h, ctx in hits[pat]:
        print("  %s:%d (sha16 %s)" % (p.replace(W, "work"), ln, h))
        print("     ...%s..." % ctx)
