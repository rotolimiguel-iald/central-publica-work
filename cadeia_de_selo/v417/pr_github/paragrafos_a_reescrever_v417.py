# -*- coding: utf-8 -*-
"""paragrafos_a_reescrever_v417.py -- (READ-ONLY) writes PARAGRAFOS_A_REESCREVER_v417.txt: for each comment of the branch's new kernel
modules that still carries a word of process after the mechanical rule, the paragraphs (chunks between blank lines, after the rule) that
carry it, whole, with the module and the first line number. Lines where the only hit is the mathematical word are marked [mat?] by a
simple pattern, to be judged by reading. usage: python -I -B -X utf8 paragrafos_a_reescrever_v417.py"""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ver_comentarios_do_pr_v417 import segmentos  # noqa: E402
from residuo_dos_comentarios_v417 import S1, HIST  # noqa: E402

NOVOS = r"C:\t\v417_pr\kernel_novos\TGLExt"
MAT = re.compile(r"operador (?:linear|LINEAR|modular|nulo|idempotente|cont[ií]nuo|de consci[eê]ncia|em `|`S`)|como operador|no operador|todo operador|um operador|[Oo] operador de consci", re.I)
FALSO = re.compile(r"\bentrega(?:r|m)? (?:sa[ií]da|`|uma testemunha)|ainda n[aã]o terminou|em qualquer ordem")
out, n_par = [], 0
for f in sorted(os.listdir(NOVOS)):
    if not f.endswith(".lean"):
        continue
    t = open(os.path.join(NOVOS, f), "rb").read().decode("utf-8").replace("\r\n", "\n")
    pos = 0
    for k, s in segmentos(t):
        ini = t.count("\n", 0, pos) + 1
        pos += len(s)
        if k == "code":
            continue
        u = S1.sub("", s)
        # paragraphs with their starting line
        ln0, par = ini, []
        chunks = []
        for i, ln in enumerate(u.split("\n")):
            if ln.strip() == "":
                if par:
                    chunks.append((ln0, par))
                par = []
            else:
                if not par:
                    ln0 = ini + i
                par.append(ln)
        if par:
            chunks.append((ln0, par))
        for ln0, par in chunks:
            hits = []
            for ln in par:
                ws = [w.group(0) for w in HIST.finditer(ln)]
                ws = [w for w in ws if not (w.lower() == "operador" and MAT.search(ln)) and not (w.lower().startswith("entreg") and FALSO.search(ln))
                      and not (w.lower() == "ainda não" and FALSO.search(ln)) and not (w.lower() == "ordem" and FALSO.search(ln))]
                hits += ws
            if hits:
                n_par += 1
                out.append("=== %d [%s:%d] %s\n%s\n" % (n_par, f[:-5], ln0, sorted(set(h.lower() for h in hits)), "\n".join(par)))
open(os.path.join(HERE, "PARAGRAFOS_A_REESCREVER_v417.txt"), "w", encoding="utf-8").write("\n".join(out))
print("paragrafos a reescrever: %d | gravado PARAGRAFOS_A_REESCREVER_v417.txt (%d B)" % (n_par, sum(len(x) for x in out)))
