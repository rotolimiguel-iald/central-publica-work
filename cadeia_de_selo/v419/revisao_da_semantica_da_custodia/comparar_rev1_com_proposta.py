# -*- coding: utf-8 -*-
"""comparar_rev1_com_proposta.py <proposta.json> <rev1_no_cofre.json> -- read only.
Says, path by path, what differs between the proposal the manager reviewed and the rev1 the custody wrote, and prints in full
the values of the paths that differ (the motive, the reviewer line, the status and whatever else changed)."""
import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
pa, pb = Path(sys.argv[1]), Path(sys.argv[2])
a = json.loads(pa.read_text(encoding="utf-8"))
b = json.loads(pb.read_text(encoding="utf-8"))
print("proposta: %d B, sha16 %s" % (pa.stat().st_size, hashlib.sha256(pa.read_bytes()).hexdigest()[:16]))
print("rev1:     %d B, sha16 %s" % (pb.stat().st_size, hashlib.sha256(pb.read_bytes()).hexdigest()[:16]))


def walk(x, y, path, out):
    if isinstance(x, dict) and isinstance(y, dict):
        for k in sorted(set(x) | set(y)):
            if k not in x:
                out.append((path + "/" + k, "<ausente na proposta>", y[k]))
            elif k not in y:
                out.append((path + "/" + k, x[k], "<ausente na rev1>"))
            else:
                walk(x[k], y[k], path + "/" + k, out)
    elif isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
        for i, (u, v) in enumerate(zip(x, y)):
            walk(u, v, "%s[%d]" % (path, i), out)
    elif x != y:
        out.append((path, x, y))


dif = []
walk(a, b, "", dif)
print("caminhos que diferem: %d" % len(dif))
for path, x, y in dif:
    print("=" * 100)
    print("CAMINHO: %s" % path)
    print("--- na proposta:")
    print(json.dumps(x, ensure_ascii=False, indent=1) if not isinstance(x, str) else x)
    print("--- na rev1:")
    print(json.dumps(y, ensure_ascii=False, indent=1) if not isinstance(y, str) else y)
