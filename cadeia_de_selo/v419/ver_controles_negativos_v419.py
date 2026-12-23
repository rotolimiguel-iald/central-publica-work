# -*- coding: utf-8 -*-
"""ver_controles_negativos_v419.py -- read-only: compares, control by control, the bench_lean_controls results
of the base core (Nos), the first short run (r1, the .anterior file) and the second short run (r2, current file
in C:\\t\\k419\\curta), and prints every control whose result differs, with all its fields. Writes nothing."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um_absoluto.json"
RUN = r"C:\t\k419\curta"
R2 = os.path.join(RUN, "um_absoluto.json")
R1 = [os.path.join(RUN, f) for f in sorted(os.listdir(RUN)) if f.startswith("um_absoluto.anterior_") and f.endswith(".json")][-1]


def load(p):
    with open(p, "rb") as f:
        return json.loads(f.read())["core"]["bench_lean_controls"]


B, A1, A2 = load(NOS), load(R1), load(R2)
print("forma de um resultado:", json.dumps(B["results"][0], ensure_ascii=False)[:800])
print("dev_status base:", json.dumps(B["dev_status"], ensure_ascii=False)[:1200])
print("dev_status r2  :", json.dumps(A2["dev_status"], ensure_ascii=False)[:1200])


def key(r):
    if isinstance(r, dict):
        return r.get("control") or json.dumps(r, sort_keys=True)[:120]
    if isinstance(r, list):
        return r[0]
    return str(r)


def strip(r):
    # drop the fields that change from run to run without meaning (times)
    if isinstance(r, dict):
        return {k: v for k, v in r.items() if k not in ("runtime_s", "elapsed_s", "seconds", "t", "tempo_s")}
    return r


mb = {key(r): r for r in B["results"]}
m1 = {key(r): r for r in A1["results"]}
m2 = {key(r): r for r in A2["results"]}
print("n resultados base/r1/r2:", len(mb), len(m1), len(m2))
n = 0
for k in sorted(set(mb) | set(m1) | set(m2)):
    b, x1, x2 = mb.get(k), m1.get(k), m2.get(k)
    if json.dumps(strip(x2), sort_keys=True) != json.dumps(strip(b), sort_keys=True):
        n += 1
        print("=" * 100)
        print("CONTROLE", k)
        print(" base:", json.dumps(b, ensure_ascii=False)[:1500])
        print(" r1  :", json.dumps(x1, ensure_ascii=False)[:1500])
        print(" r2  :", json.dumps(x2, ensure_ascii=False)[:3000])
print("controles com resultado diferente da base:", n)
