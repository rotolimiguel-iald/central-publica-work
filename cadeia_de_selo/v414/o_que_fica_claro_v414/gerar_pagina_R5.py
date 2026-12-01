# -*- coding: utf-8 -*-
"""gerar_pagina_R5.py -- page R5 (PT/EN) proposed from R4, after REV3: the reach of 'listed', the reach of the input check,
the artifacts of this run, and the wedges by the transformations of the type. R4 stays untouched. Every replacement occurs
exactly once; the inherited phrase guard runs over every unit. R5 is a PROPOSAL until the author reads it.
usage: python -B -X utf8 gerar_pagina_R5.py <scratch folder>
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
    ("arquivo alheio",
     "um fonte Lean, arquivo de projeto ou manifesto alheio na pasta é listado e não conta.",
     "um fonte Lean, arquivo de projeto ou manifesto alheio na árvore formal, fora da pasta de compilação, é listado e não conta.",
     "a foreign Lean source, project file or manifest in the folder is listed and does not count.",
     "a foreign Lean source, project file or manifest in the formal tree, outside the build folder, is listed and does not count."),
    ("entradas e selo",
     "As entradas que a rodada lê, levantadas pelo próprio caminho do programa, são conferidas por sha256 antes do cálculo, e o selo diz, de cada uma, se era a mesma e se é dado, resultado relido ou saída. O selo só aparece depois do autoteste e das duas testemunhas, conferidas nos bytes da própria rodada.",
     "As entradas que o rastreio do caminho principal achou, com o Lean e a GPU dublados, são conferidas por sha256 antes do cálculo, e o selo diz, de cada uma, se era a mesma e se é dado, resultado relido ou saída. O selo só aparece com o autoteste aprovado, cada artefato do contrato produzido nesta rodada e as duas testemunhas conferidas nos bytes da própria rodada.",
     "The inputs the run reads, surveyed along the program's own path, are checked by sha256 before the computation, and the seal says, of each one, whether it was the same and whether it is data, re-read result or output. The seal appears only after the selftest and the two witnesses, checked on the run's own bytes.",
     "The inputs found by tracing the main path, with Lean and the GPU doubled, are checked by sha256 before the computation, and the seal says, of each one, whether it was the same and whether it is data, re-read result or output. The seal appears only with the selftest passed, every artifact of the contract produced in this run, and the two witnesses checked on the run's own bytes."),
    ("CunhasCovariantes",
     "pelo grupo de Poincaré gerado (Lorentz gerado e translações), e a condição térmica do vácuo de Fock se transporta para o fluxo da cunha transformada. A habitação do posto isotrópico é formal.",
     "pelas transformações de Poincaré do tipo (Lorentz gerado e translações), e a condição térmica do vácuo de Fock se transporta para o fluxo da cunha transformada. O posto isotrópico é habitado, formalmente, para os referenciais da rede.",
     "by the generated Poincaré group (generated Lorentz and translations), and the thermal condition of the Fock vacuum is transported to the flow of the transformed wedge. The habitation of the isotropic post is formal.",
     "by the Poincaré transformations of the type (generated Lorentz and translations), and the thermal condition of the Fock vacuum is transported to the flow of the transformed wedge. The isotropic post is inhabited, formally, for the frames of the net."),
]
FILES = {"pt": ("O_QUE_FICA_CLARO_v414_R4.md", "O_QUE_FICA_CLARO_v414_R5.md"),
         "en": ("O_QUE_FICA_CLARO_v414_R4_en.md", "O_QUE_FICA_CLARO_v414_R5_en.md")}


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
work = tempfile.mkdtemp(prefix="guarda_R5_", dir=sys.argv[1])
shutil.copyfile(r"C:\t\k414c\candidato_r3\um.py", os.path.join(work, "um.py"))
os.environ["TGL_NO_NETWORK"] = "1"
spec = importlib.util.spec_from_file_location("um_guarda_r5", os.path.join(work, "um.py"))
M = importlib.util.module_from_spec(spec)
sys.modules["um_guarda_r5"] = M
spec.loader.exec_module(M)
for lang, (dst, b) in pages.items():
    units = [x.lstrip("#- ").replace("**", "").replace("`", "") for x in b.decode("utf-8").split("\n") if x.strip()]
    g = M._v412_travessia("pagina:" + lang, units)
    assert g["ok"], (lang, g["violacoes"][:5])
    rec["paginas"][lang] = {"arquivo": dst, "sha256": hashlib.sha256(b).hexdigest(), "unidades": g["n_unidades"], "violacoes": len(g["violacoes"])}
for dst, b in pages.values():
    put_new(os.path.join(HERE, dst), b)
d = ["# Página R4 → R5: as frases que mudam", "", "Proposta da gerência c1, a ler antes da rodada. Todo o resto da R4 fica igual.", ""]
for i, c in enumerate(CHANGES, 1):
    d += ["## %d. %s" % (i, c[0]), "", "**Era:** " + c[1], "", "**Fica:** " + c[2], ""]
put_new(os.path.join(HERE, "DELTA_R4_R5.md"), "\n".join(d).encode("utf-8"))
put_new(os.path.join(HERE, "RECIBO_PAGINA_R5.json"), json.dumps(rec, ensure_ascii=False, indent=1).encode("utf-8"))
print(json.dumps(rec, ensure_ascii=False))
