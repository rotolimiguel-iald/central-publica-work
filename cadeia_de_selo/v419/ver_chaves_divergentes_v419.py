# -*- coding: utf-8 -*-
"""ver_chaves_divergentes_v419.py -- read-only: prints, for the keys given, the verdict, all_verified and the
small fields of each key in three cores: the base (Nos), the first short run (r1, the .anterior file) and the
second short run (r2, the current file in C:\\t\\k419\\curta). Writes nothing.
Usage: python -X utf8 ver_chaves_divergentes_v419.py <key> [<key> ...]"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um_absoluto.json"
RUN = r"C:\t\k419\curta"
R2 = os.path.join(RUN, "um_absoluto.json")
R1 = [os.path.join(RUN, f) for f in sorted(os.listdir(RUN)) if f.startswith("um_absoluto.anterior_") and f.endswith(".json")]
SRC = [("base (Nos)", NOS)] + [("r1 " + os.path.basename(p), p) for p in R1] + [("r2 (atual)", R2)]


def small(v, depth=0):
    if isinstance(v, dict):
        out = {}
        for k, x in v.items():
            if isinstance(x, (dict, list)):
                s = json.dumps(x, ensure_ascii=False)
                out[k] = small(x, depth + 1) if len(s) <= 600 or depth < 1 and isinstance(x, dict) else ("<%s de %d bytes>" % (type(x).__name__, len(s)))
            else:
                out[k] = x if not isinstance(x, str) or len(x) <= 400 else x[:400] + "...<" + str(len(x)) + ">"
        return out
    if isinstance(v, list):
        s = json.dumps(v, ensure_ascii=False)
        return v if len(s) <= 600 else "<list de %d itens, %d bytes>" % (len(v), len(s))
    return v


cores = []
for name, p in SRC:
    with open(p, "rb") as f:
        cores.append((name, p, json.loads(f.read())["core"]))
for key in sys.argv[1:]:
    print("=" * 100)
    print("CHAVE", key)
    for name, p, c in cores:
        v = c.get(key)
        print("-" * 100)
        print(name, "|", p)
        if not isinstance(v, dict):
            print("  (nao e' dict)", type(v).__name__, json.dumps(v, ensure_ascii=False)[:300])
            continue
        print("  verdict      :", v.get("verdict"))
        print("  all_verified :", repr(v.get("all_verified")), "| has all_verified:", "all_verified" in v)
        print(json.dumps(small(v), ensure_ascii=False, indent=1)[:6000])
