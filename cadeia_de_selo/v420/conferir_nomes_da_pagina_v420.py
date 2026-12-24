# -*- coding: utf-8 -*-
"""conferir_nomes_da_pagina_v420.py -- (gerencia c1; by hand) read-only. Every code span of a page of the v420 must be a name the kernel has:
a module of the house (PEDRAS_PRS_v420.json), a declaration of one of the three clean forms (limpas\\TGLExt) or of the sealed kernel in Nós
(tgl_kernel\\TGLExt), or a name of the short list of the library (LIB), which must occur in the sources. A dotted name `Prefix.name` must be
declared as `name` in a file whose stem or whose namespace line carries the last component of the prefix.

A bare name declared in more than one sealed file and in no module of the v420 is printed as ambiguous (the page should give its prefix);
it is a failure too. A code span that is not a name (spaces, symbols) is a failure: the page keeps formulas outside code spans.

With --herdado <sealed page> (may be repeated) the code spans that the sealed page already carries are not judged: they are inherited text,
sealed with the version that wrote them; only the spans this version adds are judged.

usage: python -I -B -X utf8 conferir_nomes_da_pagina_v420.py [--herdado <sealed page>]... <page.md>...     (exit 0 only if every span has a home)"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
SELADO = os.path.join(NOS, "tgl_kernel", "TGLExt")
LIMPAS = os.path.join(HERE, "limpas", "TGLExt")
DECL = re.compile(r"(?m)^\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|partial|nonrec|scoped)\s+)*"
                  r"(?:theorem|lemma|def|abbrev|structure|inductive|class|instance|opaque)\s+([^\s:({\[]+)")
NAMESPACE = re.compile(r"(?m)^namespace\s+(\S+)")
NOME = re.compile(r"[A-Za-z_][A-Za-z0-9_.']*")
# names of the library (Mathlib) the pages may cite; each must occur in the sources read here
LIB = ("Turing.FinTM2", "Turing.TM2ComputableInTime", "Turing.TM2ComputableInPolyTime")
# bare names the sealed pages already use for one declaration, with the sealed file that is their home (asserted below)
ESTABELECIDOS = {"decideSAT": "AFronteiraNaLinguaClassica.lean", "AFronteira": "AFronteiraNaLinguaClassica.lean"}

P = json.load(open(os.path.join(HERE, "PEDRAS_PRS_v420.json"), encoding="utf-8"))
CASA = [s["modulo"] for s in P["pedras"]]


def ler(raiz):
    out = {}
    for d, _, fs in os.walk(raiz):
        for f in fs:
            if f.endswith(".lean"):
                p = os.path.join(d, f)
                out[os.path.relpath(p, raiz).replace(os.sep, "/")] = open(p, "rb").read().decode("utf-8")
    return out


SEL = ler(SELADO)
LIM = ler(LIMPAS)
assert len(SEL) > 3000 and len(LIM) == len(CASA), (len(SEL), len(LIM))
for m in CASA:
    assert m.replace(".", "/") + ".lean" in LIM, m
ONDE = {}          # last component of a declared name -> set of (source, rel)
PREF = {}          # rel -> the words a prefix may use for that file (stem, path parts, namespace components)
TEXTO = []
for fonte, arvore in (("v420", LIM), ("selado", SEL)):
    for rel, t in arvore.items():
        TEXTO.append(t)
        palavras = set(rel[:-5].split("/"))
        for ns in NAMESPACE.findall(t):
            palavras |= set(ns.split("."))
        PREF[(fonte, rel)] = palavras
        for nome in DECL.findall(t):
            ONDE.setdefault(nome.split(".")[-1], set()).add((fonte, rel))
            if "." in nome:
                PREF[(fonte, rel)] |= set(nome.split(".")[:-1])
TUDO = "\n".join(TEXTO)
MODULOS = {rel[:-5].replace("/", ".") for rel in list(SEL) + list(LIM)} | {rel[:-5].split("/")[-1] for rel in list(SEL) + list(LIM)}
for x in LIB:
    assert x in TUDO, "the library name %s does not occur in the sources" % x
for x, casa in ESTABELECIDOS.items():
    assert ("selado", casa) in ONDE.get(x, set()), "the established name %s is not declared in %s" % (x, casa)

ARGS = sys.argv[1:]
HERDADOS = set()
while "--herdado" in ARGS:
    _i = ARGS.index("--herdado")
    HERDADOS |= set(re.findall(r"`([^`]+)`", open(ARGS[_i + 1], encoding="utf-8").read()))
    del ARGS[_i:_i + 2]
ruim = 0
for pagina in ARGS:
    md = open(pagina, encoding="utf-8").read()
    todos = set(re.findall(r"`([^`]+)`", md))
    spans = sorted(todos - HERDADOS)
    if HERDADOS:
        print("%s: trechos herdados da pagina selada, nao julgados: %d" % (os.path.basename(pagina), len(todos & HERDADOS)))
    sem, amb, nao_nome, mods = [], [], [], []
    n420 = nsel = nmod = nlib = 0
    for s in spans:
        if not NOME.fullmatch(s):
            nao_nome.append(s)
            continue
        if s in LIB:
            nlib += 1
            continue
        if s in ESTABELECIDOS:
            nsel += 1
            continue
        pre, _, ult = s.rpartition(".")
        if not pre and any(c[0] == "v420" for c in ONDE.get(s, set())):
            if s in MODULOS:          # a name of the v420 that is also the stem of a sealed module: the page must give the prefix
                amb.append("%s (declarado na v420 e tambem nome de modulo selado)" % s)
            else:
                n420 += 1
            continue
        if s in MODULOS:
            nmod += 1
            mods.append(s)
            continue
        casas = ONDE.get(ult, set())
        if pre:
            casas = {c for c in casas if pre.split(".")[-1] in PREF[c]}
            if not casas:
                sem.append(s)
                continue
        if not casas:
            sem.append(s)
            continue
        if any(c[0] == "v420" for c in casas):
            n420 += 1
            continue
        if len(casas) > 1 and not pre:
            amb.append("%s (%d arquivos: %s)" % (s, len(casas), ", ".join(sorted(c[1] for c in casas)[:4])))
            continue
        nsel += 1
    print("%s: trechos de codigo %d | da v420 %d | do kernel selado %d | modulos %d | da biblioteca %d" % (
        os.path.basename(pagina), len(spans), n420, nsel, nmod, nlib))
    print("   modulos: %s" % (mods or "-"))
    print("   sem casa: %s" % (sem or "-"))
    print("   ambiguos sem prefixo: %s" % (amb or "-"))
    print("   nao sao nomes: %s" % (nao_nome or "-"))
    ruim += len(sem) + len(amb) + len(nao_nome)
sys.exit(1 if ruim else 0)
