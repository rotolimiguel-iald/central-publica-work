# -*- coding: utf-8 -*-
"""gerar_pagina_R3.py -- page R3 (PT/EN) proposed from R2: only the sentences that said more than the type or than the code.

R2 stays untouched. Every replacement occurs exactly once; everything else is byte for byte. The inherited phrase guard
of the program is run over every changed sentence. R3 is a PROPOSAL until the author reads it.
usage: python -B -X utf8 gerar_pagina_R3.py <scratch folder>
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
    ("dado externo",
     "Entra conferido por sha256, e o selo lista cada entrada como executada ou relida.",
     "É conferido por sha256 antes do cálculo, e o selo diz, de cada entrada, se era a mesma e se é dado, resultado relido ou saída.",
     "It enters checked by sha256, and the seal lists each input as executed or re-read.",
     "It is checked by sha256 before the computation, and the seal says, of each input, whether it was the same and whether it is data, re-read result or output."),
    ("IdentidadeVerbal",
     "LEITURA como projeção, entradas por definição, mesma leitura e mesmo nome são identidade, e a identidade é o que sobrevive à queda.",
     "LEITURA como projeção ortogonal, entradas por definição, mesma leitura e mesmo nome são identidade. Para um transporte unitário, numa queda com taxa zero na diagonal e positiva fora dela, se o que sobra é o posto, o transportado já era o posto.",
     "READING as projection, inputs by definition, same reading and same name are identity, and identity is what survives the fall.",
     "READING as orthogonal projection, inputs by definition, same reading and same name are identity. For a unitary transport, in a fall with zero rate on the diagonal and positive rate off it, if what is left is the post, the transported one already was the post."),
    ("IdentidadeVerbalNoTetelestai",
     "no espaço do Tetelestai, a leitura devolve o Nome, e a partir do tempo do Tetelestai o que resta é no máximo β vezes a partição [REAL].",
     "no espaço do Tetelestai, se a leitura de um transportado por isometria devolve o posto, o transportado é o posto. Com ao menos uma solução e um leitor do fundo dado, do tempo do Tetelestai em diante o quadrado da norma do resíduo da queda do estado uniforme é no máximo β vezes a partição normalizada [REAL; INPUT o leitor do fundo].",
     "in the space of Tetelestai the reading returns the Name, and from the time of Tetelestai on what remains is at most β times the partition [REAL].",
     "in the space of Tetelestai, if the reading of what an isometry transported returns the post, the transported one is the post. With at least one solution and a given ground reader, from the time of Tetelestai on the squared norm of the residue of the fall of the uniform state is at most β times the normalized partition [REAL; INPUT the ground reader]."),
    ("IdentidadeVerbalPisoDeHilbert",
     "a mesma implicação vale em qualquer espaço com produto interno [REAL].",
     "em qualquer espaço com produto interno, se a leitura é projeção ortogonal e a norma é a mesma, há identidade. Não generaliza o limite no tempo [REAL].",
     "the same implication holds in any inner product space [REAL].",
     "in any inner product space, if the reading is an orthogonal projection and the norm is the same, there is identity. It does not generalize the bound in time [REAL]."),
    ("EquacaoDeCampoDaQuedaNaOndaPlana",
     "existe uma onda plana curva em que a queda satisfaz juntas as hipóteses do teorema de área e a equação de campo. O perfil é escolhido:",
     "no ansatz da onda plana, com η ≠ 0, s₀ ≠ 0 e custo não constante, existe uma onda curva em que a queda satisfaz juntas as hipóteses do teorema de área e a equação de campo. Para η < 0 é só formal. O perfil é escolhido:",
     "there is a curved plane wave in which the fall satisfies together the hypotheses of the area theorem and the field equation. The profile is chosen:",
     "in the plane wave ansatz, with η ≠ 0, s₀ ≠ 0 and non-constant cost, there is a curved wave in which the fall satisfies together the hypotheses of the area theorem and the field equation. For η < 0 it is only formal. The profile is chosen:"),
    ("ADirecaoEDado",
     "com a direção da torção como dado, o tamanho do dado decide",
     "na métrica plana, com a torção tracial de um dado constante, o tamanho do dado decide",
     "with the direction of torsion as a datum, the size of the datum decides",
     "on the flat metric, with the tracial torsion of a constant datum, the size of the datum decides"),
    ("ANormalDaTelaDeLuz",
     "o peso refletido da fase é β, igual em toda reescala.",
     "para 0 ≤ β ≤ 1 e ℓ ≠ 0, o peso sen² da fase é β, e fica igual na troca acoplada da amplitude λ por λ/s e da escala ℓ por sℓ, com s ≠ 0.",
     "the reflected weight of the phase is β, the same under every rescaling.",
     "for 0 ≤ β ≤ 1 and ℓ ≠ 0, the sin² weight of the phase is β, and stays the same under the coupled change of amplitude λ to λ/s and of scale ℓ to sℓ, with s ≠ 0."),
    ("APonteDaImpedancia",
     "a forma de impedâncias do artigo é o perfil do kernel, e a máxima transferência de potência do circuito resistivo é teorema. Não são tipadas a força dobrada nem a Primeira Lei",
     "com impedâncias reais positivas, a forma de impedâncias do artigo é o perfil do kernel, e a máxima transferência de potência do circuito resistivo, com a fonte fixa, é teorema. Não são tipadas a força dobrada do artigo nem a Primeira Lei",
     "the impedance form of the article is the profile of the kernel, and the maximum power transfer of the resistive circuit is a theorem. The doubled force and the First Law are not typed",
     "with positive real impedances, the impedance form of the article is the profile of the kernel, and the maximum power transfer of the resistive circuit, with the source fixed, is a theorem. The doubled force of the article and the First Law are not typed"),
    ("TorcaoNaOndaPlana",
     "a onda chata tem o tensor de Einstein de uma onda curva sem torção. A amplitude e a escala entram",
     "de amplitude λ, a onda chata tem o tensor de Einstein da onda curva sem torção de perfil (a′, c′) se, e só se, a′ + c′ = 2λ². Com λ ≠ 0 esse tensor não é nulo. A amplitude e a escala entram",
     "the flat wave has the Einstein tensor of a curved wave without torsion. Amplitude and scale are inputs",
     "of amplitude λ, the flat wave has the Einstein tensor of the curved wave without torsion of profile (a′, c′) if, and only if, a′ + c′ = 2λ². With λ ≠ 0 that tensor is not zero. Amplitude and scale are inputs"),
]
FILES = {"pt": ("O_QUE_FICA_CLARO_v414_R2.md", "O_QUE_FICA_CLARO_v414_R3.md"),
         "en": ("O_QUE_FICA_CLARO_v414_R2_en.md", "O_QUE_FICA_CLARO_v414_R3_en.md")}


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
    raw = rd(os.path.join(HERE, src)).decode("utf-8")
    t = raw
    for c in CHANGES:
        assert t.count(c[col]) == 1, (lang, c[0], t.count(c[col]))
        t = t.replace(c[col], c[col + 1])
    assert sum(a != b for a, b in zip(raw.split("\n"), t.split("\n"))) == len(CHANGES), lang
    pages[lang] = (dst, t.encode("utf-8"))

work = tempfile.mkdtemp(prefix="guarda_R3_", dir=sys.argv[1])
shutil.copyfile(r"C:\t\k414c\candidato\um.py", os.path.join(work, "um.py"))
os.environ["TGL_NO_NETWORK"] = "1"
spec = importlib.util.spec_from_file_location("um_guarda", os.path.join(work, "um.py"))
M = importlib.util.module_from_spec(spec)
sys.modules["um_guarda"] = M
spec.loader.exec_module(M)
for lang, (dst, b) in pages.items():
    units = [x.lstrip("#- ").replace("**", "").replace("`", "") for x in b.decode("utf-8").split("\n") if x.strip()]
    g = M._v412_travessia("pagina:" + lang, units)
    assert g["ok"], (lang, g["violacoes"][:5])
    rec["paginas"][lang] = {"arquivo": dst, "sha256": hashlib.sha256(b).hexdigest(), "unidades": g["n_unidades"],
                            "violacoes": len(g["violacoes"])}
for dst, b in pages.values():
    put_new(os.path.join(HERE, dst), b)

d = ["# Página R2 → R3: as frases que mudam", "", "Proposta da gerência c1, a ler antes da rodada. Todo o resto da página fica igual.", ""]
for i, c in enumerate(CHANGES, 1):
    d += ["## %d. %s" % (i, c[0]), "", "**Era:** " + c[1], "", "**Fica:** " + c[2], ""]
put_new(os.path.join(HERE, "DELTA_R2_R3.md"), "\n".join(d).encode("utf-8"))
put_new(os.path.join(HERE, "RECIBO_PAGINA_R3.json"), json.dumps(rec, ensure_ascii=False, indent=1).encode("utf-8"))
print(json.dumps(rec, ensure_ascii=False, indent=1))
