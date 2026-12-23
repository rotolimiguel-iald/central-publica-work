# -*- coding: utf-8 -*-
"""validar_entradas_r8_v419.py -- (gerencia c1, 21/12/2026, 02h3x; by hand; READ ONLY) checks a JSON file of proposed replacements for
the r8 table (module comments and headers), the page R8 (PT and EN) or the register R5, before the manager reviews them. It writes nothing.
  modulos  : {"cabecalhos": [{"modulo","de","para","achado"}], "trocas": [{"modulo","de","para","vezes","achado"}]}
             a header entry: `de` occurs once in the header the table writes (trocas_v419.json -> cabecalhos -> modulo), and the entries
             of the same module apply in order; a comment entry: `de` (whitespace flexible) occurs `vezes` times in the clean form
             limpas\\TGLExt\\<modulo>.lean and is not inside the header the table writes; entries of one module apply in order on the
             clean form. New text: no angular quotes, no word of process (the gate of the assembler), no author mark, no β literal.
  pagina   : {"trocas": [{"pt_de","pt_para","en_de","en_para","achado"}]}  applied in order to the R7 drafts: each old text occurs exactly
             once in its language at the moment it applies; the new text adds no angular quotes; the code spans of pt_para and en_para
             are the same multiset; no β literal.
  registro : {"limites": [{"comeca_com","novo","achado"}], "sufixo": [{"de","para","achado"}]}  each `comeca_com` starts exactly one
             limit of TEXTO_DO_REGISTRO_v419.json; each `de` occurs once in the verdict suffix; no angular quotes; no β literal.
usage: python -I -B -X utf8 validar_entradas_r8_v419.py modulos|pagina|registro <file.json>"""
import collections
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import montar_prs_v419 as M   # noqa: E402  (module level only reads files)

D = os.path.join(HERE, "o_que_fica_claro_v419")
R7 = {"pt": os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R7.md"), "en": os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R7_en.md")}
REG = os.path.join(D, "TEXTO_DO_REGISTRO_v419.json")
BETA = re.compile(r"0[.,]0120313|0[.,]01203\d")
CODE = re.compile(r"`([^`]+)`")
erros = []


def flex(s):
    return re.compile(r"\s+".join(re.escape(w) for w in s.split()))


def novo_ok(onde, de, para, comentario):
    if para.count("«") > de.count("«") or para.count("»") > de.count("»"):
        erros.append((onde, "new text adds angular quotes"))
    if BETA.search(para):
        erros.append((onde, "beta literal"))
    if comentario:
        g = M.GATE.search(M.ISENTO.sub("", para))
        if g:
            erros.append((onde, "word of process in a comment: %r" % g.group(0)))
        a = M.AUTOR.search(para)
        if a:
            erros.append((onde, "author mark in a comment: %r" % a.group(0)))


def modulos(E):
    T = json.loads(open(os.path.join(HERE, "trocas_v419.json"), "rb").read())
    cabs = {}
    for i, e in enumerate(E.get("cabecalhos", [])):
        mod = e["modulo"]
        cab = cabs.setdefault(mod, T["cabecalhos"].get(mod))
        if cab is None:
            erros.append((i, "module has no header in the table", mod))
            continue
        c = cab.count(e["de"])
        if c != 1:
            erros.append(("cabecalho %d" % i, mod, "old text occurs %d times in the header" % c, e["de"][:80]))
            continue
        cabs[mod] = cab.replace(e["de"], e["para"])
        novo_ok("cabecalho %d %s" % (i, mod), e["de"], e["para"], True)
    limpas = {}
    for i, e in enumerate(E.get("trocas", [])):
        mod = e["modulo"]
        fp = os.path.join(HERE, "limpas", "TGLExt", *mod.split(".")) + ".lean"
        if not os.path.isfile(fp):
            erros.append(("troca %d" % i, "no clean form", mod))
            continue
        txt = limpas.setdefault(mod, open(fp, "rb").read().decode("utf-8"))
        c = len(flex(e["de"]).findall(txt))
        if c != e["vezes"]:
            erros.append(("troca %d" % i, mod, "old text occurs %d times, entry says %d" % (c, e["vezes"]), e["de"][:80]))
            continue
        if mod in T["cabecalhos"] and flex(e["de"]).search(T["cabecalhos"][mod]):
            erros.append(("troca %d" % i, mod, "old text is inside the header the table writes: use a header entry", e["de"][:80]))
            continue
        limpas[mod] = flex(e["de"]).sub(lambda m, p=e["para"]: p, txt)
        novo_ok("troca %d %s" % (i, mod), e["de"], e["para"], True)
    print("modulos: %d cabecalhos, %d trocas" % (len(E.get("cabecalhos", [])), len(E.get("trocas", []))))


def pagina(E):
    txt = {k: open(p, "rb").read().decode("utf-8") for k, p in R7.items()}
    for i, e in enumerate(E["trocas"]):
        for k in ("pt", "en"):
            de, para = e[k + "_de"], e[k + "_para"]
            c = txt[k].count(de)
            if c != 1:
                erros.append(("troca %d" % i, k, "old text occurs %d times" % c, de[:90]))
                continue
            txt[k] = txt[k].replace(de, para)
            novo_ok("troca %d %s" % (i, k), de, para, False)
        if collections.Counter(CODE.findall(e["pt_para"])) != collections.Counter(CODE.findall(e["en_para"])):
            erros.append(("troca %d" % i, "PT and EN new texts carry different code spans",
                          sorted(set(CODE.findall(e["pt_para"])) ^ set(CODE.findall(e["en_para"])))))
    print("pagina: %d trocas" % len(E["trocas"]))


def registro(E):
    R = json.loads(open(REG, "rb").read())
    lims = R.get("limites") or R.get("limits")
    assert isinstance(lims, list), ("the register has no list of limits", sorted(R))
    for i, e in enumerate(E.get("limites", [])):
        c = sum(1 for x in lims if x.startswith(e["comeca_com"]))
        if c != 1:
            erros.append(("limite %d" % i, "starts %d limits" % c, e["comeca_com"][:80]))
        novo_ok("limite %d" % i, "", e["novo"], False)
    suf = R["veredito_sufixo"]
    for i, e in enumerate(E.get("sufixo", [])):
        if suf.count(e["de"]) != 1:
            erros.append(("sufixo %d" % i, "occurs %d times in the suffix" % suf.count(e["de"]), e["de"]))
        novo_ok("sufixo %d" % i, e["de"], e["para"], False)
    print("registro: %d limites, %d trocas no sufixo" % (len(E.get("limites", [])), len(E.get("sufixo", []))))


modo, arq = sys.argv[1], sys.argv[2]
E = json.loads(open(arq, "rb").read().decode("utf-8"))
{"modulos": modulos, "pagina": pagina, "registro": registro}[modo](E)
for x in erros:
    print("ERRO", x)
print("OK" if not erros else "%d erros" % len(erros))
sys.exit(1 if erros else 0)
