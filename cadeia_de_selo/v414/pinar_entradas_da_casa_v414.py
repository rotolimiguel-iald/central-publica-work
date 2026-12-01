# -*- coding: utf-8 -*-
"""pinar_entradas_da_casa_v414.py -- the reads the trace found outside the run folder and outside every pinned table of the
program: added to the data manifest under `casa` (real-case path, bytes, sha256), read in place by the program (option A).
Byte backup of the manifest; the system font cache of matplotlib is not an input of the theory and stays out, said here."""
import ast
import datetime
import glob
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(max(glob.glob(os.path.join(HERE, "RASTRO_ENTRADAS_v414_*.json"))), encoding="utf-8"))
MAN = json.load(open(os.path.join(HERE, "CANDIDATO_v414.json"), encoding="utf-8"))
with open(MAN["candidato"], "rb") as f:
    tree = ast.parse(f.read().decode("utf-8"))
tabled = set()
for n in tree.body:
    if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and isinstance(n.value, ast.Dict):
        for v in n.value.values:
            if isinstance(v, ast.Dict):
                for kk, vv in zip(v.keys, v.values):
                    if isinstance(kk, ast.Constant) and kk.value == "arquivo" and isinstance(vv, ast.Constant) and isinstance(vv.value, str):
                        tabled.add(os.path.normcase(os.path.abspath(vv.value)))
rows, out = [], []
for r in R["entradas"]:
    if not r["tipo"].startswith("FORA_DA_PASTA") or r["caminho"] in tabled:
        continue
    if os.sep + ".matplotlib" + os.sep in r["caminho"]:
        out.append(r["caminho"])
        continue
    real = os.path.realpath(r["caminho"])
    with open(real, "rb") as f:
        b = f.read()
    assert hashlib.sha256(b).hexdigest() == r["sha256"], ("changed since the trace", real)
    rows.append({"caminho": real, "bytes": len(b), "sha256": r["sha256"], "papel": "reread"})
rows.sort(key=lambda x: x["caminho"].lower())
P = os.path.join(HERE, "MANIFESTO_DADO_DA_RODADA_v414.json")
old = open(P, "rb").read()
m = json.loads(old)
if m.get("casa") != rows:
    m["casa"] = rows
    m["casa_fora"] = {"cache_de_fontes_do_matplotlib": len(out), "motivo": "cache do sistema, nao entrada da teoria"}
    new = json.dumps(m, ensure_ascii=False, indent=1).encode("utf-8")
    with open("%s.bak_%s" % (P, datetime.datetime.now().strftime("%Y%m%d_%H%M%S")), "wb") as f:
        f.write(old)
    with open(P + ".tmp", "wb") as f:
        f.write(new)
    assert os.path.getsize(P + ".tmp") == len(new) > len(old)
    os.replace(P + ".tmp", P)
print("casa", len(rows), "| fora (sistema)", len(out), "| ja' em tabela do programa", len(tabled))
