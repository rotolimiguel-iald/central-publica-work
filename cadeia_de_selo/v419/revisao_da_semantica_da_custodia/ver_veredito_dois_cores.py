# -*- coding: utf-8 -*-
"""ver_veredito_dois_cores.py <core_a.json> <core_b.json> <registro> -- read only: the segments of the verdict of one record that
are only in one of the two cores, and the other keys of the record whose values differ (values cut)."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
a = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
b = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
ka = a.get("core") if isinstance(a.get("core"), dict) else a
kb = b.get("core") if isinstance(b.get("core"), dict) else b
nome = sys.argv[3]
ra, rb = ka.get(nome) or {}, kb.get(nome) or {}
sa, sb = str(ra.get("verdict") or "").split("__"), str(rb.get("verdict") or "").split("__")
print("veredito A (%d segmentos), B (%d segmentos)" % (len(sa), len(sb)))
print("so' em A:", [s for s in sa if s not in sb])
print("so' em B:", [s for s in sb if s not in sa])
for k in sorted(set(ra) | set(rb)):
    if k != "verdict" and ra.get(k) != rb.get(k):
        va = json.dumps(ra.get(k), ensure_ascii=False, sort_keys=True)
        vb = json.dumps(rb.get(k), ensure_ascii=False, sort_keys=True)
        i = next((j for j in range(min(len(va), len(vb))) if va[j] != vb[j]), min(len(va), len(vb)))
        print("chave %s difere (A %d car., B %d car.); a partir do caractere %d:" % (k, len(va), len(vb), i))
        print("   A: ...%s" % va[max(0, i - 80):i + 160])
        print("   B: ...%s" % vb[max(0, i - 80):i + 160])
