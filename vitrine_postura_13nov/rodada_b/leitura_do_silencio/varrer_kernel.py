# -*- coding: utf-8 -*-
# Leitura apenas: varre todos os .lean sob uma raiz (sem respeitar .gitignore),
# conta e lista linhas que casam com cada padrao.
import os, re, sys

ROOT = sys.argv[1]
PATS = sys.argv[2].split("||")
MAXL = int(sys.argv[3]) if len(sys.argv) > 3 else 25
WIN = int(sys.argv[4]) if len(sys.argv) > 4 else 170

files = []
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d != ".lake"]
    for f in fn:
        if f.endswith(".lean"):
            files.append(os.path.join(dp, f))
print("arquivos .lean:", len(files))
for pat in PATS:
    rx = re.compile(pat, re.IGNORECASE)
    hits = []
    for p in files:
        try:
            with open(p, "rb") as fh:
                t = fh.read().decode("utf-8", errors="replace")
        except Exception as e:
            print("FALHA leitura", p, e)
            continue
        for i, l in enumerate(t.splitlines(), 1):
            m = rx.search(l)
            if m:
                a = max(0, m.start() - WIN); b = min(len(l), m.end() + WIN)
                hits.append((os.path.relpath(p, ROOT), i, l[a:b].strip()))
    print("\n##### padrao %r : %d linhas" % (pat, len(hits)))
    for h in hits[:MAXL]:
        print("  %s:%d  %s" % h)
