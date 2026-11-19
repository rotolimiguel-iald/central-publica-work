# -*- coding: utf-8 -*-
# Leitura apenas: extrai janelas de texto em torno de padroes em arquivos dados.
import re, sys, hashlib, io

def sha16(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()[:16]

def janelas(path, pats, win=220, maxper=40, lines=None):
    with open(path, "rb") as f:
        raw = f.read()
    txt = raw.decode("utf-8", errors="replace")
    ls = txt.splitlines()
    print("=== %s  sha16=%s  linhas=%d" % (path, sha16(path), len(ls)))
    rx = re.compile(pats, re.IGNORECASE)
    n = 0
    for i, l in enumerate(ls, 1):
        if lines and i not in lines:
            continue
        for m in rx.finditer(l):
            a = max(0, m.start() - win); b = min(len(l), m.end() + win)
            print("--- l.%d col %d: ...%s..." % (i, m.start(), l[a:b]))
            n += 1
            if n >= maxper:
                return
    print("total janelas:", n)

if __name__ == "__main__":
    path = sys.argv[1]
    pats = sys.argv[2]
    win = int(sys.argv[3]) if len(sys.argv) > 3 else 220
    maxper = int(sys.argv[4]) if len(sys.argv) > 4 else 40
    lines = None
    if len(sys.argv) > 5:
        lines = set(int(x) for x in sys.argv[5].split(","))
    janelas(path, pats, win, maxper, lines)
