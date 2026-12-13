# -*- coding: utf-8 -*-
"""catalogo_v417.py -- (READ-ONLY) one entry per house module of the frozen v417 sources (the clean kernel forms): bytes, number of
theorems, the first sentence of the module docstring, the namespace, and the theorem names in order. With --json writes
CATALOGO_v417.json beside (name, statement cut, docstring) for every theorem.
usage: python -I -B -X utf8 catalogo_v417.py [--json] [--nomes N]"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(HERE)
P = json.load(open(os.path.join(V, "PEDRAS_v417.json"), encoding="utf-8"))
NN = int(sys.argv[sys.argv.index("--nomes") + 1]) if "--nomes" in sys.argv else 300
pat = re.compile(r"(?m)^(?P<doc>/--(?:[^-]|-(?!/))*-/\s*)?(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*(?P<k>theorem|lemma)\s+(?P<n>\S+)")
cat = []
for s in P["pedras"]:
    t = open(s["fonte_limpa"], encoding="utf-8").read()
    md = re.search(r"/-!(.*?)-/", t, re.S)
    doc = re.sub(r"\s+", " ", md.group(1)).strip() if md else ""
    ns = re.findall(r"(?m)^namespace\s+(\S+)", t)
    its = []
    ms = list(pat.finditer(t))
    for i, m in enumerate(ms):
        fim = ms[i + 1].start() if i + 1 < len(ms) else len(t)
        corpo = t[m.start("k"):fim]
        k = re.search(r":=|\bwhere\b", corpo)
        enun = re.sub(r"\s+", " ", corpo[:k.start()] if k else corpo).strip()
        d = re.sub(r"\s+", " ", (m.group("doc") or "").strip()[3:-2]).strip()
        its.append({"nome": m.group("n"), "enunciado": enun[:900], "doc": d[:500]})
    cat.append({"modulo": s["modulo"], "bytes": len(t.encode("utf-8")), "namespace": ns[:2], "doc": doc[:600], "teoremas": its,
                "imports": re.findall(r"(?m)^import\s+(\S+)", t)})
    nomes = ", ".join(x["nome"] for x in its)
    print("%-30s %6d B  teo %3d  ns %s\n      doc: %s\n      %s" % (s["modulo"], len(t.encode("utf-8")), len(its), ",".join(ns[:2]), doc[:230] or "-", nomes[:NN] + (" …" if len(nomes) > NN else "")))
if "--json" in sys.argv:
    out = os.path.join(HERE, "CATALOGO_v417.json")
    json.dump(cat, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("gravado:", out, "| modulos", len(cat), "| teoremas", sum(len(c["teoremas"]) for c in cat))
