# -*- coding: utf-8 -*-
"""gerar_pagina_R10.py -- page R10 (PT/EN) proposed from R9, after REV9: the file types the formal hash recognizes, the
pinned external inputs, and the Tetelestai implication for the post transported by a linear isometry.
R9 stays untouched. usage: python -B -X utf8 gerar_pagina_R10.py <scratch folder>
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
    ("tipos reconhecidos",
     "um fonte Lean, arquivo de projeto ou manifesto alheio na árvore formal, fora da pasta de compilação, é listado e não conta.",
     "um arquivo .lean, lakefile.toml, lean-toolchain, README.md ou lake-manifest.json alheio na árvore formal, fora da pasta de compilação, é listado e não conta.",
     "a foreign Lean source, project file or manifest in the formal tree, outside the build folder, is listed and does not count.",
     "a foreign .lean file, lakefile.toml, lean-toolchain, README.md or lake-manifest.json in the formal tree, outside the build folder, is listed and does not count."),
    ("insumos pinados",
     "A rodada confere por sha256 as cópias externas dos insumos que lê;",
     "A rodada confere por sha256 as cópias externas dos insumos pinados;",
     "The run checks by sha256 the external copies of the inputs it reads;",
     "The run checks by sha256 the external copies of the pinned inputs;"),
    ("isometria linear",
     "se a leitura de um transportado por isometria devolve o posto, o transportado é o posto.",
     "se a leitura do posto transportado por uma isometria linear devolve o posto, o transportado é o posto.",
     "if the reading of what an isometry transported returns the post, the transported one is the post.",
     "if the reading of the post transported by a linear isometry returns the post, the transported one is the post."),
]
FILES = {"pt": ("O_QUE_FICA_CLARO_v414_R9.md", "O_QUE_FICA_CLARO_v414_R10.md"),
         "en": ("O_QUE_FICA_CLARO_v414_R9_en.md", "O_QUE_FICA_CLARO_v414_R10_en.md")}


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
work = tempfile.mkdtemp(prefix="guarda_R10_", dir=sys.argv[1])
shutil.copyfile(r"C:\t\k414c\candidato_r9\um.py", os.path.join(work, "um.py"))
os.environ["TGL_NO_NETWORK"] = "1"
spec = importlib.util.spec_from_file_location("um_guarda_r10", os.path.join(work, "um.py"))
M = importlib.util.module_from_spec(spec)
sys.modules["um_guarda_r10"] = M
spec.loader.exec_module(M)
for lang, (dst, b) in pages.items():
    units = [x.lstrip("#- ").replace("**", "").replace("`", "") for x in b.decode("utf-8").split("\n") if x.strip()]
    g = M._v412_travessia("pagina:" + lang, units)
    assert g["ok"], (lang, g["violacoes"][:5])
    rec["paginas"][lang] = {"arquivo": dst, "sha256": hashlib.sha256(b).hexdigest(), "unidades": g["n_unidades"], "violacoes": len(g["violacoes"])}
for dst, b in pages.values():
    put_new(os.path.join(HERE, dst), b)
d = ["# Página R9 → R10: as frases que mudam", "", "Proposta da gerência c1, a ler antes da rodada. Todo o resto da R9 fica igual.", ""]
for i, c in enumerate(CHANGES, 1):
    d += ["## %d. %s" % (i, c[0]), "", "**Era:** " + c[1], "", "**Fica:** " + c[2], ""]
put_new(os.path.join(HERE, "DELTA_R9_R10.md"), "\n".join(d).encode("utf-8"))
put_new(os.path.join(HERE, "RECIBO_PAGINA_R10.json"), json.dumps(rec, ensure_ascii=False, indent=1).encode("utf-8"))
print(json.dumps(rec, ensure_ascii=False))
