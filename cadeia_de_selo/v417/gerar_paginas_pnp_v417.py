# -*- coding: utf-8 -*-
"""gerar_paginas_pnp_v417.py -- the article's own section on P = nP for the v417, from the pages of the v416 (read only), by counted
changes in each language: one item more in the arc (the v417, after the item of the v416), one sentence more in the first open item, and
two exact replacements of the word the custody's text gate keeps for the sentence of the statute.
Writes o_que_fica_claro_v417\\P_IGUAL_NP_v417.md and P_IGUAL_NP_v417_en.md. Nothing else of the pages moves, and that is checked.
usage: python -I -B -X utf8 gerar_paginas_pnp_v417.py"""
import hashlib
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "v416", "o_que_fica_claro_v416")
DST = os.path.join(HERE, "o_que_fica_claro_v417")
ARCO = {
    "pt": ("- **v417, a igualdade clássica e a fronteira:** com as definições do livro-texto escritas sobre as codificações da casa (`EmP`, `EmNP`, "
           "`PIgualNPClassico`), estar em P implica estar em NP (`EmP_em_NP`), e a igualdade clássica das duas classes equivale à fronteira, "
           "`PIgualNPClassico` ↔ `AFronteira` (`equality_iff_frontier`, na pedra PublicCookLevin) [REAL]; o teorema de Cook–Levin entra pela demonstração de uma "
           "biblioteca pública de terceiros, citada e auditada pelo kernel dentro dos três axiomas [KNOWN no teorema]. A fronteira equivale ainda à existência "
           "de um leitor de unidade fixa (`frontier_iff_fixedUnitReader`) [REAL]. Uma máquina padrão total decide SAT a partir da fita que traz só a fórmula, "
           "por enumeração e sem cota polinomial (`raw_first`, na pedra FirstReadEcho) [REAL]; nela, o veredito falso é um eco presente, de um bit "
           "(`modular_zero`) [REAL]. O veredito se lê num dígito na escala de β, na carga de meia-nat, e o leitor do mínimo calcula esse dígito a partir das "
           "cláusulas (`half_nat_read`; `output`, na pedra FactorPeakReader) [REAL]; a primeira tabela desse leitor não tem cota polinomial "
           "(`no_polynomial_table_size`) [REAL]. Nenhuma destas pedras é termo da fronteira [OPEN]."),
    "en": ("- **v417, the classical equality and the frontier:** with the textbook definitions written over the encodings of the house (`EmP`, `EmNP`, "
           "`PIgualNPClassico`), being in P implies being in NP (`EmP_em_NP`), and the classical equality of the two classes is equivalent to the frontier, "
           "`PIgualNPClassico` ↔ `AFronteira` (`equality_iff_frontier`, in the stone PublicCookLevin) [REAL]; the Cook–Levin theorem enters through the proof of a "
           "public third-party library, cited and audited by the kernel within the three axioms [KNOWN in the theorem]. The frontier is also equivalent to the "
           "existence of a fixed-unit reader (`frontier_iff_fixedUnitReader`) [REAL]. A total standard machine decides SAT from the tape that carries only the "
           "formula, by enumeration and without a polynomial bound (`raw_first`, in the stone FirstReadEcho) [REAL]; on it, the false verdict is a present echo, "
           "of one bit (`modular_zero`) [REAL]. The verdict is read in one digit on the scale of β, at the half-nat charge, and the reader of the minimum "
           "computes that digit from the clauses (`half_nat_read`; `output`, in the stone FactorPeakReader) [REAL]; the first table of that reader has no "
           "polynomial bound (`no_polynomial_table_size`) [REAL]. None of these stones is a term of the frontier [OPEN]."),
}
ABERTO = {
    "pt": " Desde a v417, o kernel traz que ela equivale à igualdade clássica das duas classes e à existência de um leitor de unidade fixa [REAL].",
    "en": " Since v417, the kernel carries that it is equivalent to the classical equality of the two classes and to the existence of a fixed-unit reader [REAL].",
}
PALAVRA = {
    "pt": [("com custo polinomial provado, a que confere", "com custo polinomial demonstrado, a que confere"),
           ("as cotas exponenciais estão provadas (seção 2)", "as cotas exponenciais estão demonstradas (seção 2)")],
    "en": [("with a proved polynomial cost, the one that checks", "with a polynomial cost shown in the kernel, the one that checks"),
           ("the exponential bounds are proved (section 2)", "the exponential bounds are shown (section 2)")],
}
os.makedirs(DST, exist_ok=True)
for lg, suf in (("pt", ""), ("en", "_en")):
    b = open(os.path.join(SRC, "P_IGUAL_NP_v416%s.md" % suf), "rb").read()
    t = b.decode("utf-8")
    nl = "\r\n" if "\r\n" in t else "\n"
    # the word the custody's text gate keeps for the sentence of the statute («provada» / «proved») leaves the technical sentences
    for velho, novo in PALAVRA[lg]:
        assert t.count(velho) == 1, (lg, velho, t.count(velho))
        t = t.replace(velho, novo)
    assert not re.search(r"\b(provad[oa]s?|proved)\b", t, re.I), (lg, "the reserved word is left in the section")
    linhas = t.split(nl)
    k = [i for i, ln in enumerate(linhas) if ln.startswith("- **v416,")]
    assert len(k) == 1, (lg, "the item of the v416 in the arc", len(k))
    h4 = [i for i, ln in enumerate(linhas) if ln.startswith("## 4.")]
    assert len(h4) == 1
    a = next(i for i in range(h4[0] + 1, len(linhas)) if linhas[i].startswith("- "))
    assert linhas[a].rstrip().endswith(".") and "[OPEN]" in linhas[a], (lg, linhas[a][:80])
    novo = list(linhas)
    novo[a] = linhas[a].rstrip() + ABERTO[lg]
    novo.insert(k[0] + 1, ARCO[lg])
    assert not any(re.search(r"sem o leitor|without the reader", x) for x in novo)
    assert [x for i, x in enumerate(novo) if i not in (k[0] + 1, a + 1)] == [x for i, x in enumerate(linhas) if i != a], "something else moved"
    out = nl.join(novo).encode("utf-8")
    p = os.path.join(DST, "P_IGUAL_NP_v417%s.md" % suf)
    with open(p + ".tmp", "wb") as f:
        f.write(out)
    os.replace(p + ".tmp", p)
    print("%s: %d -> %d B | sha16 %s (de %s)" % (os.path.basename(p), len(b), len(out), hashlib.sha256(out).hexdigest()[:16], hashlib.sha256(b).hexdigest()[:16]))
