# -*- coding: utf-8 -*-
"""conferir_guarda_pagina_v418.py -- (gerencia c1) runs, over the pages of the v418 BEFORE the candidate embeds them, the two guards that
would refuse them later: (1) the phrase guard of the sealed um.py (_v412_guarda_frases, the one the program runs over its own article
section, raising ValueError on any violation), unit by unit (each non-blank line of the page is one unit: a title, a paragraph or a list
item); (2) the portao of text of G1, rule 2 (the composer of the handoff applies it to the README blocks): a sentence with
«provada/proved» must carry a status word. Reads only; writes nothing. Exit code 0 only when both are clean.
usage: python -I -B -X utf8 conferir_guarda_pagina_v418.py <page.md> [<page.md> ...]"""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
UM = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um.py"
src = open(UM, "rb").read().decode("utf-8").replace("\r\n", "\n")
NS = {"__name__": "guarda_v417"}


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
_g412, _neg = NS["_v412_guarda_frases"], NS["_v417_oraculo_negado"]


def guarda(u):
    """the crossing of the v417 (_v417_travessia), unit by unit: the inherited guard, with F43 freed where the oracle is only denied"""
    return [v for v in _g412(u) if not (v[0] == "F43_leitor_de_turing_sem_a_E28" and _neg(u))]
STATUS = re.compile(r"validade|validity|≠|creditação|creditacao|accreditation|creditation|judgement|nature", re.I)
bad = 0
for p in sys.argv[1:]:
    t = open(p, "rb").read().decode("utf-8").replace("\r\n", "\n")
    nv, np_ = 0, 0
    for i, ln in enumerate(t.split("\n"), 1):
        if not ln.strip():
            continue
        for regra, trecho_ in guarda(ln):
            nv += 1
            print("GUARDA %s linha %d %s | %s" % (p.rsplit("\\", 1)[-1], i, regra, str(trecho_)[:160]))
        for s_ in re.split(r"(?<=[.;:!?])\s+", ln):
            if re.search(r"\b(PROVADA|PROVED|provada|proved)\b", s_) and not STATUS.search(s_):
                np_ += 1
                print("PORTAO %s linha %d | %s" % (p.rsplit("\\", 1)[-1], i, s_[:200]))
    print("== %s: guarda %d | portao %d" % (p.rsplit("\\", 1)[-1], nv, np_))
    bad += nv + np_
sys.exit(1 if bad else 0)
