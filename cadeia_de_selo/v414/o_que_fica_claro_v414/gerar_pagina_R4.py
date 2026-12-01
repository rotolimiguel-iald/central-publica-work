# -*- coding: utf-8 -*-
"""gerar_pagina_R4.py -- page R4 (PT/EN) proposed from R3: the program no longer reads any published key (that is the
interface's), and the sentences that REV2 found wider than the type. R3 stays untouched. Every replacement occurs exactly
once; the inherited phrase guard runs over every unit. R4 is a PROPOSAL until the author reads it.
usage: python -B -X utf8 gerar_pagina_R4.py <scratch folder>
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
     "um arquivo alheio na pasta é listado e não conta.",
     "um fonte Lean, arquivo de projeto ou manifesto alheio na pasta é listado e não conta.",
     "a foreign file in the folder is listed and does not count.",
     "a foreign Lean source, project file or manifest in the folder is listed and does not count."),
    ("dado externo",
     "É conferido por sha256 antes do cálculo, e o selo diz, de cada entrada, se era a mesma e se é dado, resultado relido ou saída.",
     "As entradas que a rodada lê, levantadas pelo próprio caminho do programa, são conferidas por sha256 antes do cálculo, e o selo diz, de cada uma, se era a mesma e se é dado, resultado relido ou saída. O selo só aparece depois do autoteste e das duas testemunhas, conferidas nos bytes da própria rodada.",
     "It is checked by sha256 before the computation, and the seal says, of each input, whether it was the same and whether it is data, re-read result or output.",
     "The inputs the run reads, surveyed along the program's own path, are checked by sha256 before the computation, and the seal says, of each one, whether it was the same and whether it is data, re-read result or output. The seal appears only after the selftest and the two witnesses, checked on the run's own bytes."),
    ("releitura",
     "Em outro computador basta a releitura. O programa calcula a própria chave, lê a chave custodiada e a aceita se, e só se, for a mesma, pelas duas testemunhas: o SHA-256 e a ACOM Mirror Crypto embutida. A releitura não recalcula e não acrescenta: tem a mesma identidade.",
     "O programa não lê chave publicada. Para quem não roda o programa, quem lê a chave custodiada é a interface do Um.",
     "On another computer the re-reading suffices. The program computes its own key, reads the custodied key and accepts it if, and only if, it is the same, by the two witnesses: SHA-256 and the embedded ACOM Mirror Crypto. The re-reading does not recompute and does not add: it has the same identity.",
     "The program does not read any published key. For whoever does not run the program, the one that reads the custodied key is the interface of the One."),
    ("IdentidadeVerbalNoTetelestai",
     "Com ao menos uma solução e um leitor do fundo dado, do tempo do Tetelestai em diante o quadrado da norma do resíduo da queda do estado uniforme é no máximo β vezes a partição normalizada [REAL; INPUT o leitor do fundo].",
     "Nas atribuições de n bits, com ao menos uma de custo zero, um leitor do fundo dado e t ≥ 0, do tempo do Tetelestai em diante o quadrado da norma do resíduo da queda do estado uniforme é no máximo β vezes a partição normalizada em 2t [REAL; INPUT o leitor do fundo].",
     "With at least one solution and a given ground reader, from the time of Tetelestai on the squared norm of the residue of the fall of the uniform state is at most β times the normalized partition [REAL; INPUT the ground reader].",
     "On the assignments of n bits, with at least one of zero cost, a given ground reader and t ≥ 0, from the time of Tetelestai on the squared norm of the residue of the fall of the uniform state is at most β times the normalized partition at 2t [REAL; INPUT the ground reader]."),
    ("CunhasCovariantes",
     "pelo grupo de Poincaré gerado, e a condição térmica do vácuo se transporta.",
     "pelo grupo de Poincaré gerado (Lorentz gerado e translações), e a condição térmica do vácuo de Fock se transporta para o fluxo da cunha transformada.",
     "by the generated Poincaré group, and the thermal condition of the vacuum is transported.",
     "by the generated Poincaré group (generated Lorentz and translations), and the thermal condition of the Fock vacuum is transported to the flow of the transformed wedge."),
    ("ADirecaoEDado",
     "e a luz não tem tamanho próprio.",
     "e a luz não tem tamanho próprio: o tamanho quadrático do covetor nulo da onda, e de toda reescala dele, é zero.",
     "and light has no size of its own.",
     "and light has no size of its own: the quadratic size of the null covector of the wave, and of every rescaling of it, is zero."),
    ("ADirecaoEDado, inglês",
     None, None,
     "on the flat metric, with the tracial torsion of a constant datum,",
     "on the flat metric, with the trace torsion of a constant datum,"),
    ("ANormalDaTelaDeLuz",
     "para 0 ≤ β ≤ 1 e ℓ ≠ 0, o peso sen² da fase é β, e fica igual na troca acoplada da amplitude λ por λ/s e da escala ℓ por sℓ, com s ≠ 0.",
     "para 0 ≤ β ≤ 1 e ℓ ≠ 0, com a amplitude da Ponte λ = θ_M(β)/(3ℓ), o peso sen² da fase é β, e fica igual na troca acoplada de λ por λ/s e de ℓ por sℓ, com s ≠ 0.",
     "for 0 ≤ β ≤ 1 and ℓ ≠ 0, the sin² weight of the phase is β, and stays the same under the coupled change of amplitude λ to λ/s and of scale ℓ to sℓ, with s ≠ 0.",
     "for 0 ≤ β ≤ 1 and ℓ ≠ 0, with the amplitude of the Bridge λ = θ_M(β)/(3ℓ), the sin² weight of the phase is β, and stays the same under the coupled change of λ to λ/s and of ℓ to sℓ, with s ≠ 0."),
    ("o que este texto não diz",
     "Não diz que a releitura recalcule.",
     "Não diz que o programa leia chave publicada.",
     "It does not say that the re-reading recomputes.",
     "It does not say that the program reads any published key."),
]
FILES = {"pt": ("O_QUE_FICA_CLARO_v414_R3.md", "O_QUE_FICA_CLARO_v414_R4.md"),
         "en": ("O_QUE_FICA_CLARO_v414_R3_en.md", "O_QUE_FICA_CLARO_v414_R4_en.md")}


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

work = tempfile.mkdtemp(prefix="guarda_R4_", dir=sys.argv[1])
shutil.copyfile(r"C:\t\k414c\candidato_r2\um.py", os.path.join(work, "um.py"))
os.environ["TGL_NO_NETWORK"] = "1"
spec = importlib.util.spec_from_file_location("um_guarda_r4", os.path.join(work, "um.py"))
M = importlib.util.module_from_spec(spec)
sys.modules["um_guarda_r4"] = M
spec.loader.exec_module(M)
for lang, (dst, b) in pages.items():
    units = [x.lstrip("#- ").replace("**", "").replace("`", "") for x in b.decode("utf-8").split("\n") if x.strip()]
    g = M._v412_travessia("pagina:" + lang, units)
    assert g["ok"], (lang, g["violacoes"][:5])
    rec["paginas"][lang] = {"arquivo": dst, "sha256": hashlib.sha256(b).hexdigest(), "unidades": g["n_unidades"], "violacoes": len(g["violacoes"])}
for dst, b in pages.values():
    put_new(os.path.join(HERE, dst), b)
d = ["# Página R3 → R4: as frases que mudam", "", "Proposta da gerência c1, a ler antes da rodada. Todo o resto da R3 fica igual.", ""]
for i, c in enumerate(CHANGES, 1):
    era, fica = (c[1], c[2]) if c[1] else (c[3], c[4])
    d += ["## %d. %s" % (i, c[0]), "", "**Era:** " + era, "", "**Fica:** " + fica, ""]
put_new(os.path.join(HERE, "DELTA_R3_R4.md"), "\n".join(d).encode("utf-8"))
put_new(os.path.join(HERE, "RECIBO_PAGINA_R4.json"), json.dumps(rec, ensure_ascii=False, indent=1).encode("utf-8"))
print(json.dumps(rec, ensure_ascii=False, indent=1))
