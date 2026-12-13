# -*- coding: utf-8 -*-
"""conferir_caracteres_das_paginas_v417.py -- (READ-ONLY) the characters of the page drafts and of the P = nP pages that would have no LaTeX
form in the article: outside code spans, a character above U+017F must be one the generator maps (its MATH list, read from the generator's
source) or one of the dashes and quotes it lets through; inside a code span no character above U+017F may appear (a code span goes to
\\texttt as it is). Prints each offending character with a piece of its line. Exit 0 only if there is none.
usage: python -I -B -X utf8 conferir_caracteres_das_paginas_v417.py <file.md> [<file.md> ...]"""
import ast
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
g = open(os.path.join(HERE, "gerar_candidato_v417.py"), encoding="utf-8").read()
m = re.search(r"(?s)^MATH = (\[.*?\])\n\n", g, re.M)
MATH = [a for a, _ in ast.literal_eval(m.group(1))]
LIVRES = "–—’“”"
ruim = 0
for p in sys.argv[1:]:
    for i, ln in enumerate(open(p, encoding="utf-8").read().split("\n"), 1):
        for j, part in enumerate(re.split(r"(`[^`]+`)", ln)):
            if part.startswith("`"):
                bad = sorted({c for c in part if ord(c) > 0x17F})
                onde = "dentro de crases"
            else:
                s = part
                for a in MATH:
                    s = s.replace(a, "")
                bad = sorted({c for c in s if ord(c) > 0x17F and c not in LIVRES})
                onde = "no texto"
            if bad:
                ruim += 1
                print("%s:%d %s: %s | %s" % (os.path.basename(p), i, onde, " ".join("%s(U+%04X)" % (c, ord(c)) for c in bad), part[:90]))
print("paginas conferidas: %d | linhas com caractere sem forma: %d" % (len(sys.argv) - 1, ruim))
sys.exit(1 if ruim else 0)
