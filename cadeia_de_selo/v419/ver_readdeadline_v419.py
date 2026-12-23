# -*- coding: utf-8 -*-
"""ver_readdeadline_v419.py -- (gerencia c1, 20/12/2026; diagnostic, reads only) checks the page sentence «Existencia418.Limits.ReadDeadline
repete, no seu espaco de nomes, os enunciados dos seis modulos do fecho ja no kernel (OFecho*, OPrazoDoFecho, ODoisLadosEmPrazo); Fecho418.ReadPR
e Fecho418.NoCut repetem parte deles»: for each v419 module, which sealed modules hold a declaration with the same last name and the same
statement text (whitespace collapsed), and how many of its declarations have no such counterpart."""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt"
NOVOS = ["Existencia418/Limits/ReadDeadline", "Fecho418/ReadPR", "Fecho418/NoCut"]
DECL = re.compile(r"(?m)^(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*(theorem|lemma|def|abbrev|structure|inductive|instance)\s+([^\s:(\[{]+)")


def blocos(txt):
    """last name -> statement text up to ':=' (or the next declaration), whitespace collapsed"""
    ms = list(DECL.finditer(txt))
    out = {}
    for i, m in enumerate(ms):
        fim = ms[i + 1].start() if i + 1 < len(ms) else len(txt)
        corpo = txt[m.start():fim]
        enun = corpo.split(":=", 1)[0]
        enun = re.sub(r"^\S+\s+\S+", "", enun.strip())
        out[m.group(2).split(".")[-1]] = re.sub(r"\s+", " ", enun).strip()
    return out


selado = {}
for dp, _, fs in os.walk(NOS):
    for f in fs:
        if f.endswith(".lean") and re.match(r"(OFecho|OPrazoDoFecho|ODoisLadosEmPrazo)", f):
            rel = os.path.relpath(os.path.join(dp, f), NOS)[:-5].replace(os.sep, ".")
            selado[rel] = blocos(open(os.path.join(dp, f), "rb").read().decode("utf-8"))
print("modulos selados do fecho achados: %d %s" % (len(selado), sorted(selado)))
for n in NOVOS:
    b = blocos(open(os.path.join(HERE, "limpas", "TGLExt", *n.split("/")) + ".lean", "rb").read().decode("utf-8"))
    por, sem = {}, []
    for nm, en in b.items():
        donos = [m for m, d in selado.items() if d.get(nm) == en]
        for m in donos:
            por[m] = por.get(m, 0) + 1
        if not donos:
            sem.append(nm)
    print("%s: %d declaracoes; com enunciado igual no selado: %d; por modulo selado: %s; sem par: %d %s"
          % (n, len(b), len(b) - len(sem), por, len(sem), sem[:12]))
