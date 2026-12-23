# -*- coding: utf-8 -*-
"""ver_registro_pilar.py <um_absoluto.json> [<um_absoluto.json> ...] -- read only: for each core file, the record of the reused
quantum pillar (quantum_pillar_reuse_v386) and the record of the reproducibility (quantum_pillar_reproducibility_v385), key by key,
with long values cut; and, when two files are given, the keys of the first record whose values differ between the two."""
import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
NOMES = ("quantum_pillar_reuse_v386", "quantum_pillar_reproducibility_v385")


def curto(v, n=260):
    s = json.dumps(v, ensure_ascii=False, sort_keys=True)
    return s if len(s) <= n else s[:n] + "... (%d car.)" % len(s)


def achar(core, nome):
    c = core.get("core") if isinstance(core.get("core"), dict) else core
    return c.get(nome)


regs = []
for a in sys.argv[1:]:
    p = Path(a)
    raw = p.read_bytes()
    core = json.loads(raw.decode("utf-8"))
    print("=" * 20, a, "|", len(raw), "B | sha16", hashlib.sha256(raw).hexdigest()[:16], "| um_version:", (core.get("um_version") or (core.get("core") or {}).get("um_version")))
    par = {}
    for nome in NOMES:
        r = achar(core, nome)
        par[nome] = r
        print("---", nome, "|", type(r).__name__, "|", (len(r) if isinstance(r, dict) else ""))
        if isinstance(r, dict):
            for k in sorted(r):
                print("   %s: %s" % (k, curto(r[k])))
    regs.append(par)
if len(regs) == 2:
    for nome in NOMES:
        a, b = regs[0][nome] or {}, regs[1][nome] or {}
        dif = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
        print("=== chaves de", nome, "que diferem entre os dois:", dif)
