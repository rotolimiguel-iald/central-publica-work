# -*- coding: utf-8 -*-
"""preencher_pagina_v416.py -- writes the v416 page with its final counts, read (never typed) from PEDRAS_v416.json (the number of
new modules) and kernel\\FLAGS_v416.json (the ladder E0 -> E1); E0 must be the ladder of the sealed v415 in Nós.
usage: python -X utf8 preencher_pagina_v416.py <draft_pt.md> <draft_en.md> [--saida <folder>]
Writes o_que_fica_claro_v416\\O_QUE_FICA_CLARO_v416.md and _en.md (byte backup of the previous ones, temp, size check), or the
two files in <folder> when --saida is given (a test that does not touch the pages of fixed name)."""
import datetime
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
args = sys.argv[1:]
SAIDA = None
if "--saida" in args:
    i = args.index("--saida")
    SAIDA = args[i + 1]
    del args[i:i + 2]
D = SAIDA or os.path.join(HERE, "o_que_fica_claro_v416")
os.makedirs(D, exist_ok=True)
P = json.load(open(os.path.join(HERE, "PEDRAS_v416.json"), encoding="utf-8"))
F = json.load(open(os.path.join(HERE, "kernel", "FLAGS_v416.json"), encoding="utf-8"))
seal0 = json.load(open(os.path.join(NOS, "um_absoluto_selo.json"), "rb"))
core0 = json.load(open(os.path.join(NOS, "um_absoluto.json"), "rb"))["core"]
assert seal0["um_version"] == "v415"
n = len(P["pedras"])
e0, e1 = F["escada"]
assert e1 == e0 + len(F["flags"]) and e0 == core0["external_ladder"]["n_theorems_expected"] and all(F["checagens"].values())
assert sorted(F["por_modulo"]) == sorted(s["modulo"] for s in P["pedras"]), "FLAGS_v416.json is not of the stones of PEDRAS_v416.json"
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
for src, name, sep in ((args[0], "O_QUE_FICA_CLARO_v416.md", "."), (args[1], "O_QUE_FICA_CLARO_v416_en.md", ",")):
    t = open(src, encoding="utf-8").read()
    for k in ("{N_MODULOS}", "{E0}", "{E1}"):
        assert t.count(k) == 1, (src, k, t.count(k))
    num = lambda x: "{:,}".format(x).replace(",", sep)      # the house writes 19.856 in Portuguese and 19,856 in English
    t = t.replace("{N_MODULOS}", str(n)).replace("{E0}", num(e0)).replace("{E1}", num(e1))
    # the lists of the executor's modules, by folder of origin, read from the manifest of the frozen sources (never typed)
    mep = os.path.join(HERE, "MANIFESTO_FONTES_DO_EXECUTOR_v416.json")
    if "{MODS:" in t:
        arqs = json.load(open(mep, encoding="utf-8"))["arquivos_do_executor"]
        em_p = set(s["modulo"] for s in P["pedras"])
        for pasta in sorted(set(a["pasta_de_origem"] for a in arqs)):
            k = "{MODS:%s}" % pasta
            nomes = [a["arquivo"][:-5] for a in arqs if a["pasta_de_origem"] == pasta]
            assert all(x in em_p for x in nomes), (pasta, [x for x in nomes if x not in em_p])
            if k in t:
                assert t.count(k) == 1, (src, k)
                t = t.replace(k, ", ".join(nomes))
    assert "{" not in t, "a placeholder is left"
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
print("modulos", n, "| escada", e0, "->", e1, "| bandeiras", len(F["flags"]), "| por modulo", F["por_modulo"])
