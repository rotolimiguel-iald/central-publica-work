# -*- coding: utf-8 -*-
"""ver_dependentes_v419.py -- (gerencia c1) READ-ONLY. For the colliding modules whose text DIFFERS from the counterpart (or that hold
names of their own), prints: the namespaces they open, the direct importers among the new modules, and for each name that differs,
which importers mention its last component. Input: LEVANTAMENTO_UNIAO.json and COMPARACAO_RETRATOS_v419.json.
usage: python -B -I -X utf8 ver_dependentes_v419.py"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
V = Path(__file__).resolve().parent
cong = sorted(p for p in V.glob("congelado_prs_*") if (p / "MANIFESTO_PRS.json").is_file())[-1]
LEV = json.loads((cong / "LEVANTAMENTO_UNIAO.json").read_text(encoding="utf-8"))
CMP = json.loads((V / "COMPARACAO_RETRATOS_v419.json").read_text(encoding="utf-8"))
man = json.loads((cong / "MANIFESTO_PRS.json").read_text(encoding="utf-8"))
fonte = {it["rel"]: cong / ("pr" + n) / it["rel"] for n in ("1", "11", "12") for it in man["prs"][n]["arquivos"] if it["rel"] in LEV["modulos"]}
imp_por = {r: [o for o, i in LEV["modulos"].items() if r in i["deps"]] for r in LEV["modulos"]}
for rel, c in sorted(CMP.items()):
    if c["classe"] == "SO_COM_O_AGREGADO" or (c["diferentes"] == 0 and c["so_neste"] == 0):
        continue
    t = fonte[rel].read_text(encoding="utf-8")
    nss = sorted(set(re.findall(r"(?m)^namespace\s+(\S+)", t)))
    print("\n== %s [%s] nomes %d iguais %d diferentes %d so_neste %d | namespaces %s" % (rel[7:-5], c["classe"], c["nomes"], c["identicos"], c["diferentes"], c["so_neste"], nss))
    print("   contraparte identica:", c["contraparte_identica"])
    print("   importado diretamente por:", [o[7:-5] for o in imp_por[rel]])
    for nm in c["exemplos_diferentes"]:
        curto = nm.split(".")[-1]
        quem = [o[7:-5] for o in imp_por[rel] if re.search(r"\b%s\b" % re.escape(curto), fonte[o].read_text(encoding="utf-8"))]
        print("   difere %-50s mencionado por importadores: %s" % (nm, quem))
for rel in sorted(CMP):
    if CMP[rel]["diferentes"] == 0 and CMP[rel]["so_neste"] == 0:
        print("SHIM %-38s -> %s | importado por %d" % (rel[7:-5], CMP[rel]["contraparte_identica"], len(imp_por[rel])))
