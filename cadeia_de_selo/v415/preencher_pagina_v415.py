# -*- coding: utf-8 -*-
"""preencher_pagina_v415.py -- writes the v415 page with its final counts, read (never typed) from PEDRAS_v415.json (the
number of new modules) and kernel\\FLAGS_v415.json (the ladder E0 -> E1), and the section of the single gate from the sealed
v413 (the four-degree verdict in the seal; the H0DN x BG1 register in the core) and from the gate's own code
(gate_prova_final_v415.py: the verdict of the final degree, computed by the same function the um.py runs).
usage: python -X utf8 preencher_pagina_v415.py <draft_pt.md> <draft_en.md> [--saida <folder>]
Writes o_que_fica_claro_v415\\O_QUE_FICA_CLARO_v415.md and _en.md (byte backup of the previous ones, temp, size check), or the
two files in <folder> when --saida is given (a test that does not touch the pages of fixed name)."""
import datetime
import hashlib
import importlib.util
import json
import math
import os
import re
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
D = SAIDA or os.path.join(HERE, "o_que_fica_claro_v415")
os.makedirs(D, exist_ok=True)
P = json.load(open(os.path.join(HERE, "PEDRAS_v415.json"), encoding="utf-8"))
F = json.load(open(os.path.join(HERE, "kernel", "FLAGS_v415.json"), encoding="utf-8"))
n = len(P["pedras"])
e0, e1 = F["escada"]
assert e1 == e0 + len(F["flags"]) and e0 == 18742
fmt = lambda x: "{:,}".format(x).replace(",", ".")      # the house writes 18.742 in Portuguese

# ---- the single gate: read from the sealed v413 and computed by the gate's own code
seal0 = json.load(open(os.path.join(NOS, "um_absoluto_selo.json"), "rb"))
core0 = json.load(open(os.path.join(NOS, "um_absoluto.json"), "rb"))["core"]
assert seal0["um_version"] == "v413"
GATE4 = seal0["qg_closure_verdict"]
assert GATE4 == ((core0.get("qg_closure") or {}).get("gate") or {}).get("verdict")
spec = importlib.util.spec_from_file_location("gate_prova_final_v415", os.path.join(HERE, "gate_prova_final_v415.py"))
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
NS = {"re": re, "math": math, "json": json, "os": os, "OUT": None, "FORMAL_DIR": None, "_find_lake": lambda: None, "run_process_checked": None}
exec(compile(G.funcs(), "gate_funcs", "exec"), NS)
rec = core0.get("h0dn_bg1_v411") or {}
nat = NS["_v415_nature_flag"](rec)
GATE = NS["_v415_evaluate_final_proof"](GATE4, nat["flag"], bool(G.COMPUTATIONAL_TERMS))["verdict"]
pr = (rec.get("values") or {}).get("primario") or {}
cef = rec.get("linha_ao_lado_cefeidas_livres") or {}
z = {"Z_NULO": pr.get("z_null"), "Z_K": pr.get("z_tgl"), "Z_CEF": cef.get("z_null")}
assert all(isinstance(v, float) and math.isfinite(v) for v in z.values()), z
assert nat["n_sigma"] == int(math.floor(z["Z_NULO"]))
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
for src, name, sep in ((args[0], "O_QUE_FICA_CLARO_v415.md", "."), (args[1], "O_QUE_FICA_CLARO_v415_en.md", ",")):
    t = open(src, encoding="utf-8").read()
    for k in ("{N_MODULOS}", "{E0}", "{E1}", "{GATE}", "{GATE4}", "{N_SIGMA}", "{Z_NULO}", "{Z_K}", "{Z_CEF}"):
        assert t.count(k) == 1, (src, k, t.count(k))
    num = (lambda x: fmt(x)) if sep == "." else (lambda x: "{:,}".format(x))
    dec = (lambda x: ("%.2f" % x).replace("-", "\u2212").replace(".", ",")) if sep == "." else (lambda x: ("%.2f" % x).replace("-", "\u2212"))
    t = t.replace("{N_MODULOS}", str(n)).replace("{E0}", num(e0)).replace("{E1}", num(e1))
    t = t.replace("{GATE}", GATE).replace("{GATE4}", GATE4).replace("{N_SIGMA}", str(nat["n_sigma"]))
    for k, v in z.items():
        t = t.replace("{%s}" % k, dec(v))
    assert "{" not in t.replace("{0,1}", ""), "a placeholder is left"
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
print("modulos", n, "| escada", e0, "->", e1, "| bandeiras", len(F["flags"]), "| gate", GATE, "| natureza", nat["flag"], nat["n_sigma"],
      "| computacao (termos pinados)", len(G.COMPUTATIONAL_TERMS))
