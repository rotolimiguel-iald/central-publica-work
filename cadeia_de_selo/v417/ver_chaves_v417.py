# -*- coding: utf-8 -*-
"""ver_chaves_v417.py -- (READ-ONLY) the top-level keys of JSON files, each with its type and a short value: to write a tool against the
real names of a receipt instead of remembered ones.
usage: python -I -B -X utf8 ver_chaves_v417.py <file.json> [<file.json> ...] [--fundo N]"""
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")
FUNDO = int(sys.argv[sys.argv.index("--fundo") + 1]) if "--fundo" in sys.argv else 1
ARQ = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith("--") and sys.argv[i - 1] != "--fundo"]


def curto(v, n):
    if isinstance(v, dict):
        if n <= 0:
            return "{%d chaves: %s}" % (len(v), ", ".join(list(v)[:8]))
        return "{" + "; ".join("%s: %s" % (k, curto(x, n - 1)) for k, x in list(v.items())[:14]) + ("; ..." if len(v) > 14 else "") + "}"
    if isinstance(v, list):
        return "[%d] %s" % (len(v), json.dumps(v[:3], ensure_ascii=False)[:110])
    return json.dumps(v, ensure_ascii=False)[:110]


for p in ARQ:
    d = json.load(open(p, encoding="utf-8"))
    print("==", p)
    for k, v in (d.items() if isinstance(d, dict) else enumerate(d[:5])):
        print("  %s (%s): %s" % (k, type(v).__name__, curto(v, FUNDO - 1)))
