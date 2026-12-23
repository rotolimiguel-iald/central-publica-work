# -*- coding: utf-8 -*-
"""ver_enunciados_R4_v419.py -- (gerencia c1, 20/12/2026, night, by hand; reads only) the second pass of ver_enunciados_v419.py, for the
page R4: for every code span of the NEW text of R4 (the lines of RASCUNHO_O_QUE_FICA_CLARO_v419_R4.md that R3 does not have) that is a
declaration of a module the same line names, the doc comment above it and its statement up to ':=' / 'where' / ' by' (at most 16 lines);
and, for the modules given on the command line, their first /-! header. Statements already printed in ENUNCIADOS_DOS_NOVOS_v419.txt are
skipped. Read from the clean forms (limpas\\TGLExt).
usage: python -I -B -X utf8 ver_enunciados_R4_v419.py <out.txt> [Module.Name ...]"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "limpas", "TGLExt")
D = os.path.join(HERE, "o_que_fica_claro_v419")
CODE = re.compile(r"`([^`]+)`")


def ler(p):
    return open(p, "rb").read().decode("utf-8").replace("\r\n", "\n")


def caminho(mod):
    return os.path.join(BASE, *mod.split(".")) + ".lean"


def enunciado(linhas, n):
    k = next((i for i, ln in enumerate(linhas) if re.match(
        r"\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable)\s+)*(?:theorem|lemma|def|abbrev|structure|inductive|class|instance)\s+"
        r"(?:[\w.]*\.)?%s(?![\w'])" % re.escape(n), ln)), None)
    if k is None:
        return None
    doc, j = [], k - 1
    while j >= 0 and linhas[j].strip() and not re.match(r"\s*(?:theorem|lemma|def |abbrev|end|namespace|structure)", linhas[j]):
        doc.insert(0, linhas[j])
        j -= 1
        if len(doc) > 10:
            break
    corpo = []
    for ln in linhas[k:k + 16]:
        corpo.append(ln)
        if ":=" in ln or ln.rstrip().endswith((" by", " where")):
            break
    return (["   | " + x for x in doc] if "/-" in "".join(doc) else []) + ["   " + x for x in corpo]


def main():
    r3 = set(ler(os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R3.md")).split("\n"))
    r4 = ler(os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R4.md")).split("\n")
    ja = set(re.findall(r"(?m)^-- (\S+)$", ler(os.path.join(HERE, "ENUNCIADOS_DOS_NOVOS_v419.txt"))))
    modulos = {os.path.relpath(os.path.join(dp, f), BASE)[:-5].replace(os.sep, ".")
               for dp, _, fs in os.walk(BASE) for f in fs if f.endswith(".lean")}
    out, nao, feitos = [], [], set()
    for ln in r4:
        if ln in r3:
            continue
        ss = CODE.findall(ln)
        mods = [s for s in ss if s in modulos]
        for s in ss:
            if s in modulos or s in ja or s in feitos:
                continue
            achou = False
            for m in mods:
                e = enunciado(ler(caminho(m)).split("\n"), s)
                if e:
                    out += ["-- %s  [%s]" % (s, m)] + e
                    achou = True
                    break
            feitos.add(s)
            if not achou:
                nao.append((s, mods[:2]))
    for m in sys.argv[2:]:
        src = ler(caminho(m))
        i = src.find("/-!")
        f = src.find("-/", i)
        out += ["=" * 100, "CABECALHO " + m] + ["   " + x for x in src[i:f + 2].split("\n")]
    out += ["=" * 100, "sem enunciado no modulo da linha (nomes do kernel ou de outro item): %s" % nao]
    open(sys.argv[1], "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("ok |", len(feitos), "nomes novos vistos |", len(nao), "sem enunciado no modulo da linha")


if __name__ == "__main__":
    main()
