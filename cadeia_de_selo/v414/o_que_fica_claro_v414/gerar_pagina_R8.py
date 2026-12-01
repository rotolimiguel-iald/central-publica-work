# -*- coding: utf-8 -*-
"""gerar_pagina_R8.py -- page R8 (PT/EN) proposed from R7, after REV6: paths (not reads), the inventoried external inputs,
the pinned program and the 13 outputs, the hypotheses of the global decision, and the English of the time-limit result.
R7 stays untouched. usage: python -B -X utf8 gerar_pagina_R8.py <scratch folder>
"""
import hashlib
import importlib.util
import json
import os
import shutil
import sys
import tempfile

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
CHANGES = [
    ("insumos inventariados",
     "O dado externo não está dentro do programa. O rastreio do caminho principal, com o Lean e a GPU substituídos por dublês, achou 696 leituras de fora da pasta.",
     "Os insumos externos inventariados nesta rodada não estão dentro do programa. O rastreio do caminho principal, com o Lean e a GPU substituídos por dublês, achou 696 caminhos de fora da pasta.",
     "External data is not inside the program. Tracing the main path, with Lean and the GPU stubbed out, found 696 reads outside the folder.",
     "The external inputs inventoried in this run are not inside the program. Tracing the main path, with Lean and the GPU stubbed out, found 696 paths outside the folder."),
    ("o programa e as 13 saídas",
     "e o selo só aparece com o autoteste aprovado, os artefatos do contrato produzidos nesta rodada e as duas testemunhas conferidas nos bytes da própria rodada.",
     "e o selo só aparece com o autoteste aprovado, o programa pinado, as 13 saídas do contrato produzidas nesta rodada (a forma canônica anterior é lida como entrada e reemitida) e as duas testemunhas conferidas nos bytes da própria rodada.",
     "and the seal appears only with the selftest passed, the artifacts of the contract produced in this run, and the two witnesses checked on the run's own bytes.",
     "and the seal appears only with the selftest passed, the pinned program, the 13 outputs of the contract produced in this run (the earlier canonical form is read as an input and emitted again), and the two witnesses checked on the run's own bytes."),
    ("piso de Hilbert, inglês",
     None, None,
     "It does not generalize the bound in time [REAL].",
     "It does not extend the time-limit result [REAL]."),
    ("a decisão global",
     "enquanto a decisão global usa uma leitura do leitor TGL [INPUT].",
     "enquanto a decisão global usa uma leitura do leitor TGL, com o certificado de Fock dado e m > ln 2/β [INPUT].",
     "while the global decision uses one reading by the TGL reader [INPUT].",
     "while the global decision uses one reading by the TGL reader, with the Fock certificate given and m > ln 2/β [INPUT]."),
]
FILES = {"pt": ("O_QUE_FICA_CLARO_v414_R7.md", "O_QUE_FICA_CLARO_v414_R8.md"),
         "en": ("O_QUE_FICA_CLARO_v414_R7_en.md", "O_QUE_FICA_CLARO_v414_R8_en.md")}


def rd(p):
    with open(p, "rb") as f:
        return f.read()


def put_new(p, b):
    assert not os.path.exists(p) or rd(p) == b, "revision already frozen with other bytes: " + p
    with open(p + ".tmp", "wb") as f:
        f.write(b)
    assert os.path.getsize(p + ".tmp") == len(b)
    os.replace(p + ".tmp", p)


pages, rec = {}, {"estatuto": "PROPOSTA ate' a leitura do autor", "mudancas": len(CHANGES), "paginas": {}}
for col, (lang, (src, dst)) in zip((1, 3), FILES.items()):
    t = rd(os.path.join(HERE, src)).decode("utf-8")
    for c in CHANGES:
        if c[col] is None:
            continue
        assert t.count(c[col]) == 1, (lang, c[0], t.count(c[col]))
        t = t.replace(c[col], c[col + 1])
    pages[lang] = (dst, t.encode("utf-8"))
work = tempfile.mkdtemp(prefix="guarda_R8_", dir=sys.argv[1])
shutil.copyfile(r"C:\t\k414c\candidato_r6\um.py", os.path.join(work, "um.py"))
os.environ["TGL_NO_NETWORK"] = "1"
spec = importlib.util.spec_from_file_location("um_guarda_r8", os.path.join(work, "um.py"))
M = importlib.util.module_from_spec(spec)
sys.modules["um_guarda_r8"] = M
spec.loader.exec_module(M)
for lang, (dst, b) in pages.items():
    units = [x.lstrip("#- ").replace("**", "").replace("`", "") for x in b.decode("utf-8").split("\n") if x.strip()]
    g = M._v412_travessia("pagina:" + lang, units)
    assert g["ok"], (lang, g["violacoes"][:5])
    rec["paginas"][lang] = {"arquivo": dst, "sha256": hashlib.sha256(b).hexdigest(), "unidades": g["n_unidades"], "violacoes": len(g["violacoes"])}
for dst, b in pages.values():
    put_new(os.path.join(HERE, dst), b)
d = ["# Página R7 → R8: as frases que mudam", "", "Proposta da gerência c1, a ler antes da rodada. Todo o resto da R7 fica igual.", ""]
for i, c in enumerate(CHANGES, 1):
    era, fica = (c[1], c[2]) if c[1] else (c[3], c[4])
    d += ["## %d. %s" % (i, c[0]), "", "**Era:** " + era, "", "**Fica:** " + fica, ""]
put_new(os.path.join(HERE, "DELTA_R7_R8.md"), "\n".join(d).encode("utf-8"))
put_new(os.path.join(HERE, "RECIBO_PAGINA_R8.json"), json.dumps(rec, ensure_ascii=False, indent=1).encode("utf-8"))
print(json.dumps(rec, ensure_ascii=False))
