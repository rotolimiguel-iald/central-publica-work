# -*- coding: utf-8 -*-
"""gerar_pagina_R7.py -- page R7 (PT/EN) proposed from R6, after REV5: what the seal records of each checked path, the two
identity sentences in the form of the type (reading of y is d and the norms agree), and the polynomial as a sufficient real
threshold. R6 stays untouched. usage: python -B -X utf8 gerar_pagina_R7.py <scratch folder>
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
    ("o que o selo registra",
     "O selo diz, de cada entrada, se era a mesma e se é dado, resultado relido ou saída.",
     "O selo registra, de cada caminho conferido, o estado antes do cálculo e o papel previsto; depois do cálculo, lista o cache por papel e as fontes à parte.",
     "The seal says, of each input, whether it was the same and whether it is data, re-read result or output.",
     "The seal records, of each checked path, its state before the computation and its intended role; after the computation, it lists the cache by role and the sources apart."),
    ("IdentidadeVerbal",
     "com NOME lido como norma e LEITURA como projeção ortogonal, entradas por definição, mesma leitura e mesmo nome são identidade.",
     "com NOME lido como norma e LEITURA como projeção ortogonal, entradas por definição, se a leitura de A é D e A e D têm o mesmo nome, então A = D.",
     "with NAME read as norm and READING as orthogonal projection, inputs by definition, same reading and same name are identity.",
     "with NAME read as norm and READING as orthogonal projection, inputs by definition, if the reading of A is D and A and D have the same name, then A = D."),
    ("IdentidadeVerbalPisoDeHilbert",
     "em qualquer espaço com produto interno, se a leitura é projeção ortogonal e a norma é a mesma, há identidade.",
     "em qualquer espaço com produto interno, se a projeção ortogonal de y é d e ‖y‖ = ‖d‖, então y = d.",
     "in any inner product space, if the reading is an orthogonal projection and the norm is the same, there is identity.",
     "in any inner product space, if the orthogonal projection of y is d and ‖y‖ = ‖d‖, then y = d."),
    ("o limiar do custo",
     "O polinômio é fixo: n·ln 2/β, uniforme para toda CNF de n variáveis, com β fixado antes da entrada",
     "O limiar real suficiente é fixo: n·ln 2/β, uniforme para toda CNF de n variáveis, com 0 < β < 1 fixado antes da entrada; basta todo orçamento inteiro k > n·ln 2/β",
     "The polynomial is fixed: n·ln 2/β, uniform for every CNF on n variables, with β fixed before the input",
     "The sufficient real threshold is fixed: n·ln 2/β, uniform for every CNF on n variables, with 0 < β < 1 fixed before the input; every integer budget k > n·ln 2/β suffices"),
]
FILES = {"pt": ("O_QUE_FICA_CLARO_v414_R6.md", "O_QUE_FICA_CLARO_v414_R7.md"),
         "en": ("O_QUE_FICA_CLARO_v414_R6_en.md", "O_QUE_FICA_CLARO_v414_R7_en.md")}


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
work = tempfile.mkdtemp(prefix="guarda_R7_", dir=sys.argv[1])
shutil.copyfile(r"C:\t\k414c\candidato_r5\um.py", os.path.join(work, "um.py"))
os.environ["TGL_NO_NETWORK"] = "1"
spec = importlib.util.spec_from_file_location("um_guarda_r7", os.path.join(work, "um.py"))
M = importlib.util.module_from_spec(spec)
sys.modules["um_guarda_r7"] = M
spec.loader.exec_module(M)
for lang, (dst, b) in pages.items():
    units = [x.lstrip("#- ").replace("**", "").replace("`", "") for x in b.decode("utf-8").split("\n") if x.strip()]
    g = M._v412_travessia("pagina:" + lang, units)
    assert g["ok"], (lang, g["violacoes"][:5])
    rec["paginas"][lang] = {"arquivo": dst, "sha256": hashlib.sha256(b).hexdigest(), "unidades": g["n_unidades"], "violacoes": len(g["violacoes"])}
for dst, b in pages.values():
    put_new(os.path.join(HERE, dst), b)
d = ["# Página R6 → R7: as frases que mudam", "", "Proposta da gerência c1, a ler antes da rodada. Todo o resto da R6 fica igual.", ""]
for i, c in enumerate(CHANGES, 1):
    d += ["## %d. %s" % (i, c[0]), "", "**Era:** " + c[1], "", "**Fica:** " + c[2], ""]
put_new(os.path.join(HERE, "DELTA_R6_R7.md"), "\n".join(d).encode("utf-8"))
put_new(os.path.join(HERE, "RECIBO_PAGINA_R7.json"), json.dumps(rec, ensure_ascii=False, indent=1).encode("utf-8"))
print(json.dumps(rec, ensure_ascii=False))
