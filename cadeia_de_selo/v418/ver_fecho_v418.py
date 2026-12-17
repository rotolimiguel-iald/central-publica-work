# -*- coding: utf-8 -*-
"""ver_fecho_v418.py -- (READ-ONLY) the closure of the named modules: for every sub-folder module inside it, who imports it (inside the
closure); and the declarations that two modules of the closure both define with the same full name (read from the clean forms: the
`namespace` lines and the top-level names), which would stop one root from importing both.
usage: python -I -B -X utf8 ver_fecho_v418.py"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
V = Path(__file__).resolve().parent
cong = sorted(p for p in V.glob("congelado_prs_*") if (p / "LEVANTAMENTO_UNIAO.json").is_file())[-1]
L = json.loads((cong / "LEVANTAMENTO_UNIAO.json").read_text(encoding="utf-8"))
fecho, info = set(L["fecho"]), L["modulos"]
quem = defaultdict(list)
for r in fecho:
    for d in info[r]["deps"]:
        quem[d].append(r)
print("modulos de subpasta no fecho e quem os importa (dentro do fecho):")
for r in sorted(r for r in fecho if r.count("/") > 1):
    print("  %-44s pr%s <- %s" % (r[7:-5], info[r]["pr"], [q[7:-5] for q in quem.get(r, [])] or "(nomeado)"))
nomes = defaultdict(list)
for r in sorted(fecho):
    t = (V / "limpas" / r).read_text(encoding="utf-8")
    t = re.sub(r"/-.*?-/", " ", t, flags=re.S)
    t = re.sub(r"--[^\n]*", "", t)
    ns = []
    for ln in t.split("\n"):
        m = re.match(r"\s*namespace\s+(\S+)", ln)
        if m:
            ns.append(m.group(1)); continue
        m = re.match(r"\s*end\s+(\S+)\s*$", ln)
        if m and ns and ns[-1].split(".")[-1] == m.group(1).split(".")[-1]:
            ns.pop(); continue
        m = re.match(r"(?:@\[[^\]]*\]\s*)*(?:private\s+|protected\s+|noncomputable\s+)*(?:theorem|lemma|def|abbrev|structure|inductive|instance|class)\s+([^\s:({\[]+)", ln)
        if m and not ln.lstrip().startswith("private"):
            nomes[".".join(ns + [m.group(1)])].append(r)
dup = {n: rs for n, rs in nomes.items() if len(set(rs)) > 1}
pares = defaultdict(int)
for n, rs in dup.items():
    for a in sorted(set(rs)):
        for b in sorted(set(rs)):
            if a < b:
                pares[(a[7:-5], b[7:-5])] += 1
print("\nnomes definidos em dois modulos do fecho: %d | pares de modulos em choque: %d" % (len(dup), len(pares)))
for (a, b), n in sorted(pares.items(), key=lambda kv: -kv[1])[:30]:
    print("  %3d nomes iguais: %s  x  %s" % (n, a, b))
