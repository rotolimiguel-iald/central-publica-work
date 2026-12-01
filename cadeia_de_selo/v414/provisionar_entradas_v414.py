# -*- coding: utf-8 -*-
"""provisionar_entradas_v414.py -- the inputs that live beside the program (REV1 R01 plus four found by the source check).

Copies into the v414 run folder only, checked by sha256 on both ends, and adds them to the data manifest under `ao_lado`
(byte backup, temp, size check). Never writes in Nós and never overwrites a different file.
"""
import datetime
import hashlib
import json
import os
import shutil
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
RUN = r"C:\t\k414c\rodada"
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
ITEMS = [
    ("results.json", os.path.join(os.path.dirname(NOS), "results.json"), "reread", "bcb828091d4dff2b"),
    ("STOKES_A_Prova_do_Contorno.md", os.path.join(NOS, "STOKES_A_Prova_do_Contorno.md"), "reread", "9dc17cd4cfa67e74"),
    ("nivel2_mcmc/12_nivel2_frozen.json", os.path.join(NOS, "nivel2_mcmc", "12_nivel2_frozen.json"), "reread", "ab6dc0d8f975768e"),
    ("nivel2_mcmc/13_nivel2_resultado.json", os.path.join(NOS, "nivel2_mcmc", "13_nivel2_resultado.json"), "reread", "5580f7e45b06c3fc"),
    ("um_absoluto_forma_canonica.md", os.path.join(NOS, "um_absoluto_forma_canonica.md"), "input_then_output", None),
]


def rd(p):
    with open(p, "rb") as f:
        return f.read()


def sha(p):
    return hashlib.sha256(rd(p)).hexdigest()


seal = json.loads(rd(os.path.join(NOS, "um_absoluto_selo.json")))
assert seal["um_version"] == "v413", "the base in Nós is not v413"
assert not os.path.exists(os.path.join(RUN, "um_absoluto_selo.json")), "the run folder already has a seal"
rows = []
for rel, src, role, pin in ITEMS:
    h = sha(src)
    if pin:
        assert h.startswith(pin), ("source differs from the pin seen in the source check", rel)
    else:
        assert h == seal["sha256"][rel], ("source is not the sealed v413 artifact", rel)
    dst = os.path.join(RUN, *rel.split("/"))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.path.exists(dst):
        assert sha(dst) == h, ("a different file is already there", rel)
    else:
        shutil.copyfile(src, dst)
    assert sha(dst) == h == sha(src), ("copy differs", rel)
    rows.append({"rel": rel, "bytes": os.path.getsize(dst), "sha256": h, "papel": role})

P = os.path.join(HERE, "MANIFESTO_DADO_DA_RODADA_v414.json")
old = rd(P)
man = json.loads(old)
if man.get("ao_lado") != rows:
    man["ao_lado"] = rows
    new = json.dumps(man, ensure_ascii=False, indent=1).encode("utf-8")
    with open("%s.bak_%s" % (P, datetime.datetime.now().strftime("%Y%m%d_%H%M%S")), "wb") as f:
        f.write(old)
    with open(P + ".tmp", "wb") as f:
        f.write(new)
    assert os.path.getsize(P + ".tmp") == len(new) > len(old)
    os.replace(P + ".tmp", P)
for r in rows:
    print(r["papel"], r["bytes"], r["sha256"][:16], r["rel"])
print("manifesto", sha(P)[:16], "ao_lado", len(rows))
