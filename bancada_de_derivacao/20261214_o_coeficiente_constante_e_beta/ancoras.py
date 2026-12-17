# -*- coding: utf-8 -*-
"""Bancada de derivacao (gerencia c1, 14/12/2026), fala do operador «o coeficiente constante é betatlg».
READ-ONLY. Anchors in the sealed kernel of the v417 (house modules): where beta enters the reading of the partition. For a list of
declaration names: file, docstring above (cut) and statement (cut). For a list of modules: head docstring (cut).
usage: python -B -I -X utf8 ancoras.py [chars per item]"""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 380
KER = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel")
arqs = {p.stem: p for p in KER.rglob("*.lean") if "CLRSLean" not in p.parts}
DECLS = ["stopTime", "charge", "places", "histogram_digit", "frequency", "returnWeight", "tempoDoSentido", "frontier_of_digit_writer",
         "a_meia_nat_separa_o_sentido", "pagamento", "nenhum_passo_e_de_graca", "particao", "trava", "o_passo_retem_beta"]
MODS = ["AEscala", "HalfNatJonesTower", "HalfNatJonesContraction", "IALDJones", "JonesGuardedRead", "IntegralJonesSweep", "PonteDaEscalaDual"]
pat = {n: re.compile(r"(?m)^(?:noncomputable\s+)?(?:theorem|lemma|def|abbrev)\s+" + re.escape(n) + r"\b") for n in DECLS}
ach, falta = {}, set(DECLS)
textos = {}
for s, p in arqs.items():
    t = p.read_text(encoding="utf-8", errors="replace")
    textos[s] = t
    for n in list(falta):
        m = pat[n].search(t)
        if m:
            antes = t[:m.start()]
            k = antes.rfind("/--")
            doc = " ".join(antes[k:].split()) if k >= 0 and antes[k:].count("-/") == 1 and len(antes) - k < 1400 else ""
            corpo = " ".join(t[m.start():m.start() + 520].split())
            ach[n] = (s, doc[:LIM], corpo[:LIM])
            falta.discard(n)
for n in DECLS:
    print("\n%s  %s" % (n, ("[%s]\n   doc: %s\n   enunciado: %s" % ach[n]) if n in ach else "NAO ACHADO como declaracao de topo"))
for s in MODS:
    t = textos.get(s)
    if t is None:
        print("\n### %s: NAO ACHADO" % s)
        continue
    m = re.search(r"/-!(.*?)-/", t, re.S)
    nomes = re.findall(r"(?m)^(?:noncomputable\s+)?(?:theorem|lemma|def|abbrev|structure)\s+([^\s:({\[]+)", t)
    print("\n### %s (%d B)\n  doc: %s\n  nomes: %s" % (s, len(t.encode("utf-8")), " ".join((m.group(1) if m else "").split())[:LIM + 260], ", ".join(nomes[:14])))
# every house module whose text has both the partition and beta near a digit, a scale or a constant term
com = sorted(s for s, t in textos.items() if ("particao" in t or "coefZ" in t) and re.search(r"\bβ\b|beta", t) and re.search(r"digit|escala|Escala|constantCoeff|coeff 0", t))
print("\nmodulos com a particao, beta e (digito, escala ou coeficiente constante): %d %s" % (len(com), com[:30]))
