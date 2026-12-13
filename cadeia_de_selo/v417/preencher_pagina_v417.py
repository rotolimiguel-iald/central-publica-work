# -*- coding: utf-8 -*-
"""preencher_pagina_v417.py -- writes the v417 page with its final counts, read (never typed) from PEDRAS_v417.json (the house modules,
the third-party files and the reference of the library), kernel\\FLAGS_v417.json (the ladder E0 -> E1) and the newest audit receipt of
the sandbox (the third-party declarations); E0 must be the ladder of the sealed v416 in Nós.

Before writing, it checks the page against the frozen sources: every house module must be named in the Portuguese and in the English
draft, and every name the drafts give in a list «(módulo(s) ...)» / «(module(s) ...)» must be a house module. A module without a sentence
stops the tool with the list (the page is written by hand; nothing is filled in automatically).

usage: python -I -B -X utf8 preencher_pagina_v417.py <draft_pt.md> <draft_en.md> [--saida <folder>] [--so-conferir]"""
import datetime
import glob
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
args = [a for a in sys.argv[1:] if a != "--so-conferir"]
SO = "--so-conferir" in sys.argv
SAIDA = None
if "--saida" in args:
    i = args.index("--saida")
    SAIDA = args[i + 1]
    del args[i:i + 2]
D = SAIDA or os.path.join(HERE, "o_que_fica_claro_v417")
os.makedirs(D, exist_ok=True)
P = json.load(open(os.path.join(HERE, "PEDRAS_v417.json"), encoding="utf-8"))
NOMES = [s["modulo"] for s in P["pedras"]]
LIB = P["biblioteca"]
faltas = {}
for src in args[:2]:
    t = open(src, encoding="utf-8").read()
    sem = [n for n in NOMES if not re.search(r"(?<![A-Za-z0-9_])%s(?![A-Za-z0-9_])" % re.escape(n), t)]
    citados = set()
    for m in re.finditer(r"\((?:módulos?|modules?) ([^)]*)\)", t):
        citados |= set(x.strip() for x in m.group(1).split(",") if re.fullmatch(r"\s*[A-Z][A-Za-z0-9_]*\s*", x))
    sobram = sorted(citados - set(NOMES))
    faltas[os.path.basename(src)] = {"sem_frase": sem, "citado_e_nao_existe": sobram}
    print("%s: modulos da casa %d | sem frase na pagina: %s | citados que nao existem: %s" % (os.path.basename(src), len(NOMES), sem or "-", sobram or "-"))
if any(v["sem_frase"] or v["citado_e_nao_existe"] for v in faltas.values()):
    raise SystemExit(3)
if SO:
    raise SystemExit(0)
F = json.load(open(os.path.join(HERE, "kernel", "FLAGS_v417.json"), encoding="utf-8"))
A = json.load(open(max(glob.glob(os.path.join(HERE, "kernel", "RECIBO_AUDIT_CANDIDATO_v417_*.json"))), encoding="utf-8"))
seal0 = json.load(open(os.path.join(NOS, "um_absoluto_selo.json"), "rb"))
core0 = json.load(open(os.path.join(NOS, "um_absoluto.json"), "rb"))["core"]
assert seal0["um_version"] == "v416"
e0, e1 = F["escada"]
assert e1 == e0 + len(F["flags"]) and e0 == core0["external_ladder"]["n_theorems_expected"] and all(F["checagens"].values())
assert sorted(F["por_modulo"]) == sorted(NOMES), "FLAGS_v417.json is not of the house modules of PEDRAS_v417.json"
assert F["log_sha256"] == A["log_sha256"] and F["de_terceiros"] == A["novas_de_terceiros"], "flags and audit receipt are of different sandbox passes"
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
for src, name, sep in ((args[0], "O_QUE_FICA_CLARO_v417.md", "."), (args[1], "O_QUE_FICA_CLARO_v417_en.md", ",")):
    t = open(src, encoding="utf-8").read()
    num = lambda x: "{:,}".format(x).replace(",", sep)      # the house writes 19.856 in Portuguese and 19,856 in English
    VAL = {"{N_CASA}": str(len(NOMES)), "{N_TERCEIROS}": str(len(P["terceiros"])), "{ESCADA0}": num(e0), "{ESCADA1}": num(e1),
           "{LIB_REPO}": LIB["repositorio"], "{LIB_COMMIT}": LIB["commit"], "{LIB_DATA}": LIB["data_do_commit"][:10],
           "{N_IMPORTS_TERCEIROS}": num(sum(x["imports_trocados"] for x in P["terceiros"])), "{N_DECL_TERCEIROS}": num(A["novas_de_terceiros"])}
    for k, v in VAL.items():
        assert t.count(k) >= 1, (src, k)
        t = t.replace(k, v)
    assert not re.search(r"\{[A-Z][A-Z_0-9]*\}", t), "a placeholder is left"
    p = os.path.join(D, name)
    b = t.encode("utf-8")
    if os.path.exists(p):
        old = open(p, "rb").read()
        if old != b:
            open("%s.bak_%s" % (p, STAMP), "wb").write(old)
    open(p + ".tmp", "wb").write(b)
    assert os.path.getsize(p + ".tmp") == len(b)
    os.replace(p + ".tmp", p)
    print(name, len(b), hashlib.sha256(b).hexdigest()[:16])
print("modulos da casa", len(NOMES), "| terceiros", len(P["terceiros"]), "| escada", e0, "->", e1, "| bandeiras", len(F["flags"]),
      "| declaracoes de terceiros", A["novas_de_terceiros"])
