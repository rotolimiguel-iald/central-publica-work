# -*- coding: utf-8 -*-
"""gerar_pagina_R6.py -- page R6 (PT/EN) proposed from R5, after REV4: the exact reach of the input check (695 of 696, the
system font cache said), the artifacts of this run, and the Torsion biconditional over every profile. R5 stays untouched.
usage: python -B -X utf8 gerar_pagina_R6.py <scratch folder>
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
    ("entradas e selo",
     "As entradas que o rastreio do caminho principal achou, com o Lean e a GPU dublados, são conferidas por sha256 antes do cálculo, e o selo diz, de cada uma, se era a mesma e se é dado, resultado relido ou saída. O selo só aparece com o autoteste aprovado, cada artefato do contrato produzido nesta rodada e as duas testemunhas conferidas nos bytes da própria rodada.",
     "O rastreio do caminho principal, com o Lean e a GPU substituídos por dublês, achou 696 leituras de fora da pasta. São conferidas por sha256 antes do cálculo 695 delas, com o dado do cache e o que fica ao lado do programa; a exceção é o cache de fontes do sistema gráfico, que não é entrada da teoria. O selo diz, de cada entrada, se era a mesma e se é dado, resultado relido ou saída. As saídas de uma rodada anterior são postas de lado antes do cálculo, e o selo só aparece com o autoteste aprovado, os artefatos do contrato produzidos nesta rodada e as duas testemunhas conferidas nos bytes da própria rodada.",
     "The inputs found by tracing the main path, with Lean and the GPU doubled, are checked by sha256 before the computation, and the seal says, of each one, whether it was the same and whether it is data, re-read result or output. The seal appears only with the selftest passed, every artifact of the contract produced in this run, and the two witnesses checked on the run's own bytes.",
     "Tracing the main path, with Lean and the GPU stubbed out, found 696 reads outside the folder. 695 of them are checked by sha256 before the computation, together with the cache data and what lies beside the program; the exception is the font cache of the plotting system, which is not an input of the theory. The seal says, of each input, whether it was the same and whether it is data, re-read result or output. The outputs of an earlier run are moved aside before the computation, and the seal appears only with the selftest passed, the artifacts of the contract produced in this run, and the two witnesses checked on the run's own bytes."),
    ("TorcaoNaOndaPlana",
     "a onda chata tem o tensor de Einstein da onda curva sem torção de perfil (a′, c′) se, e só se, a′ + c′ = 2λ².",
     "a onda chata tem o tensor de Einstein da onda sem torção de perfil (a′, c′) se, e só se, a′ + c′ = 2λ².",
     "the flat wave has the Einstein tensor of the curved wave without torsion of profile (a′, c′) if, and only if, a′ + c′ = 2λ².",
     "the flat wave has the Einstein tensor of the wave without torsion of profile (a′, c′) if, and only if, a′ + c′ = 2λ²."),
]
FILES = {"pt": ("O_QUE_FICA_CLARO_v414_R5.md", "O_QUE_FICA_CLARO_v414_R6.md"),
         "en": ("O_QUE_FICA_CLARO_v414_R5_en.md", "O_QUE_FICA_CLARO_v414_R6_en.md")}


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
work = tempfile.mkdtemp(prefix="guarda_R6_", dir=sys.argv[1])
shutil.copyfile(r"C:\t\k414c\candidato_r4\um.py", os.path.join(work, "um.py"))
os.environ["TGL_NO_NETWORK"] = "1"
spec = importlib.util.spec_from_file_location("um_guarda_r6", os.path.join(work, "um.py"))
M = importlib.util.module_from_spec(spec)
sys.modules["um_guarda_r6"] = M
spec.loader.exec_module(M)
for lang, (dst, b) in pages.items():
    units = [x.lstrip("#- ").replace("**", "").replace("`", "") for x in b.decode("utf-8").split("\n") if x.strip()]
    g = M._v412_travessia("pagina:" + lang, units)
    assert g["ok"], (lang, g["violacoes"][:5])
    rec["paginas"][lang] = {"arquivo": dst, "sha256": hashlib.sha256(b).hexdigest(), "unidades": g["n_unidades"], "violacoes": len(g["violacoes"])}
for dst, b in pages.values():
    put_new(os.path.join(HERE, dst), b)
d = ["# Página R5 → R6: as frases que mudam", "", "Proposta da gerência c1, a ler antes da rodada. Todo o resto da R5 fica igual.", ""]
for i, c in enumerate(CHANGES, 1):
    d += ["## %d. %s" % (i, c[0]), "", "**Era:** " + c[1], "", "**Fica:** " + c[2], ""]
put_new(os.path.join(HERE, "DELTA_R5_R6.md"), "\n".join(d).encode("utf-8"))
put_new(os.path.join(HERE, "RECIBO_PAGINA_R6.json"), json.dumps(rec, ensure_ascii=False, indent=1).encode("utf-8"))
print(json.dumps(rec, ensure_ascii=False))
