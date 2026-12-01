# -*- coding: utf-8 -*-
"""gerar_pagina_R9.py -- page R9 (PT/EN) proposed from R8, after REV7: external copies checked (some bytes also embedded),
the pinned outputs moved aside, and the right wedge. R8 stays untouched. usage: python -B -X utf8 gerar_pagina_R9.py <scratch folder>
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
    ("cópias externas",
     "Os insumos externos inventariados nesta rodada não estão dentro do programa.",
     "A rodada confere por sha256 as cópias externas dos insumos que lê; alguns desses bytes também estão embutidos no programa, como os do teste H0DN.",
     "The external inputs inventoried in this run are not inside the program.",
     "The run checks by sha256 the external copies of the inputs it reads; some of those bytes are also embedded in the program, such as those of the H0DN test."),
    ("saídas pinadas",
     "As saídas de uma rodada anterior são postas de lado antes do cálculo,",
     "As saídas pinadas de uma rodada anterior são postas de lado antes do cálculo,",
     "The outputs of an earlier run are moved aside before the computation,",
     "The pinned outputs of an earlier run are moved aside before the computation,"),
    ("cunha direita",
     "para o fluxo da cunha transformada.",
     "para o fluxo da cunha direita transformada.",
     "to the flow of the transformed wedge.",
     "to the flow of the transformed right wedge."),
]
FILES = {"pt": ("O_QUE_FICA_CLARO_v414_R8.md", "O_QUE_FICA_CLARO_v414_R9.md"),
         "en": ("O_QUE_FICA_CLARO_v414_R8_en.md", "O_QUE_FICA_CLARO_v414_R9_en.md")}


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
        assert t.count(c[col]) == 1, (lang, c[0], t.count(c[col]))
        t = t.replace(c[col], c[col + 1])
    pages[lang] = (dst, t.encode("utf-8"))
work = tempfile.mkdtemp(prefix="guarda_R9_", dir=sys.argv[1])
shutil.copyfile(r"C:\t\k414c\candidato_r7\um.py", os.path.join(work, "um.py"))
os.environ["TGL_NO_NETWORK"] = "1"
spec = importlib.util.spec_from_file_location("um_guarda_r9", os.path.join(work, "um.py"))
M = importlib.util.module_from_spec(spec)
sys.modules["um_guarda_r9"] = M
spec.loader.exec_module(M)
for lang, (dst, b) in pages.items():
    units = [x.lstrip("#- ").replace("**", "").replace("`", "") for x in b.decode("utf-8").split("\n") if x.strip()]
    g = M._v412_travessia("pagina:" + lang, units)
    assert g["ok"], (lang, g["violacoes"][:5])
    rec["paginas"][lang] = {"arquivo": dst, "sha256": hashlib.sha256(b).hexdigest(), "unidades": g["n_unidades"], "violacoes": len(g["violacoes"])}
for dst, b in pages.values():
    put_new(os.path.join(HERE, dst), b)
d = ["# Página R8 → R9: as frases que mudam", "", "Proposta da gerência c1, a ler antes da rodada. Todo o resto da R8 fica igual.", ""]
for i, c in enumerate(CHANGES, 1):
    d += ["## %d. %s" % (i, c[0]), "", "**Era:** " + c[1], "", "**Fica:** " + c[2], ""]
put_new(os.path.join(HERE, "DELTA_R8_R9.md"), "\n".join(d).encode("utf-8"))
put_new(os.path.join(HERE, "RECIBO_PAGINA_R9.json"), json.dumps(rec, ensure_ascii=False, indent=1).encode("utf-8"))
print(json.dumps(rec, ensure_ascii=False))
