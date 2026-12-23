# -*- coding: utf-8 -*-
"""Read-only: the shape of TEXTO_DO_REGISTRO_v419.json (keys, sizes, the head of each entry of the lists, the verdict suffix).
usage: python -I -B -X utf8 ver_registro.py <TEXTO_DO_REGISTRO_v419.json> [width of the heads] [key to print in full]"""
import hashlib
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")
b = open(sys.argv[1], "rb").read()
r = json.loads(b.decode("utf-8"))
w = int(sys.argv[2]) if len(sys.argv) > 2 else 150
print("bytes", len(b), "sha16", hashlib.sha256(b).hexdigest()[:16])
if len(sys.argv) > 3:
    v = r[sys.argv[3]]
    if isinstance(v, list):
        for i, x in enumerate(v):
            print("[%d] %s" % (i, x))
    else:
        print(v)
    sys.exit(0)
for k, v in r.items():
    if isinstance(v, list):
        print("== %s: %d entradas" % (k, len(v)))
        for i, x in enumerate(v):
            s = x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)
            print("   [%d] (%d) %s" % (i, len(s), s[:w]))
    elif isinstance(v, str):
        print("== %s (%d): %s" % (k, len(v), v[:w * 4]))
    else:
        print("== %s: %s" % (k, json.dumps(v, ensure_ascii=False)[:w * 2]))
