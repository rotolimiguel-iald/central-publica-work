# -*- coding: utf-8 -*-
"""conferir_guarda_pagina_v419.py -- (gerencia c1, 20/12/2026; written by hand from v418\\conferir_guarda_pagina_v418.py, not derived) runs,
over the pages of the v419 BEFORE the candidate embeds them, the two guards that would refuse them later: (1) the phrase guard of the
sealed um.py (_v412_guarda_frases), unit by unit (each non-blank line of the page is one unit), with rule F43 freed as the v419 candidate
will free it: where the oracle is only denied (_v417_oraculo_negado, sealed) or lies inside one of the kernel names of
isencao_oraculo_v419.py (_v419_oraculo_em_nome, the text the candidate embeds); each unit is checked as written and in the TeX form of the
article (pagina_tex_v419.inline); (2) the portao of text of G1, rule 2: a sentence with «provada/proved» must carry a status word.
Before any page, five controls of the exemption (three must stay refused). Reads only; writes nothing. Exit 0 only when all is clean.
usage: python -I -B -X utf8 conferir_guarda_pagina_v419.py <page.md> [<page.md> ...]"""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pagina_tex_v419 as PT   # noqa: E402

UM = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um.py"
src = open(UM, "rb").read().decode("utf-8").replace("\r\n", "\n")
NS = {"__name__": "guarda_v419"}


def trecho(nome):
    for pre in ("\ndef %s(" % nome, "\n%s = " % nome, "\n%s=" % nome):
        i = src.find(pre)
        if i >= 0:
            i += 1
            m = re.compile(r"\n(?=[^\s#])").search(src, i + 1)
            return src[i: m.start() + 1 if m else len(src)]
    raise KeyError(nome)


exec(compile(trecho("_v412_guarda_frases"), "um.py (_v412_guarda_frases)", "exec"), NS)
for _ in range(400):
    try:
        NS["_v412_guarda_frases"]("aquecimento: P = nP nas classes do seu dicionario; na maquina de fita nao esta demonstrado.")
        break
    except NameError as e:
        m = re.search(r"name '([A-Za-z_][A-Za-z0-9_]*)' is not defined", str(e))
        assert m, e
        exec(compile(trecho(m.group(1)), "um.py (%s)" % m.group(1), "exec"), NS)
exec(compile(trecho("_v417_oraculo_negado"), "um.py (_v417_oraculo_negado)", "exec"), NS)
ISEN = os.path.join(HERE, "isencao_oraculo_v419.py")
exec(compile(open(ISEN, "rb").read().decode("utf-8"), "isencao_oraculo_v419.py", "exec"), NS)
_g412, _neg, _em = NS["_v412_guarda_frases"], NS["_v417_oraculo_negado"], NS["_v419_oraculo_em_nome"]
F43 = "F43_leitor_de_turing_sem_a_E28"


def guarda(u):
    """the crossing the v419 candidate will run: the inherited guard, with F43 freed where the oracle is only denied or only named"""
    return [v for v in _g412(u) if not (v[0] == F43 and (_neg(u) or _em(u)))]


# the controls: (text, must F43 be freed?)
CONTROLES = [("o oráculo decide SAT na fita", False),
             ("a palavra do par (`oracle_pair`) lê duas avaliações dadas", True),
             ("o teorema `oracle_pairs` não existe no kernel", False),
             ("o teorema \\texttt{oracle\\_\\allowbreak{}word} e o módulo \\texttt{Oficina418.OraculoPalavra}", True),
             ("`oracle_pair` mostra que há um oráculo", False)]
ruins = []
for t, livre in CONTROLES:
    tem = any(v[0] == F43 for v in _g412(t))
    solto = tem and not any(v[0] == F43 for v in guarda(t))
    if not tem or solto != livre:
        ruins.append((t, "F43 presente" if tem else "F43 ausente", "solta" if solto else "fica"))
print("controles da isencao: %d de %d certos" % (len(CONTROLES) - len(ruins), len(CONTROLES)))
for r in ruins:
    print("   CONTROLE ERRADO", r)
if ruins:
    sys.exit(2)

STATUS = re.compile(r"validade|validity|≠|creditação|creditacao|accreditation|creditation|judgement|nature", re.I)
bad = 0
for p in sys.argv[1:]:
    t = open(p, "rb").read().decode("utf-8").replace("\r\n", "\n")
    nv, np_, soltas = 0, 0, 0
    for i, ln in enumerate(t.split("\n"), 1):
        if not ln.strip():
            continue
        for forma, u in (("md", ln), ("tex", PT.inline(ln))):
            if any(v[0] == F43 for v in _g412(u)) and not _neg(u) and _em(u):
                soltas += 1
            for regra, trecho_ in guarda(u):
                nv += 1
                print("GUARDA %s linha %d (%s) %s | %s" % (os.path.basename(p), i, forma, regra, str(trecho_)[:160]))
        for s_ in re.split(r"(?<=[.;:!?])\s+", ln):
            if re.search(r"\b(PROVADA|PROVED|provada|proved)\b", s_) and not STATUS.search(s_):
                np_ += 1
                print("PORTAO %s linha %d | %s" % (os.path.basename(p), i, s_[:200]))
    print("== %s: guarda %d | portao %d | F43 solta pela isencao v419: %d unidade(s)" % (os.path.basename(p), nv, np_, soltas))
    bad += nv + np_
sys.exit(1 if bad else 0)
