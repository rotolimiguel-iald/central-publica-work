# -*- coding: utf-8 -*-
"""medir_macros_proprias.py <artigo.tex> <artigo.txt> -- read-only: counts, in the body of the article, the uses of the macros the article
itself defines (those that add text in the PDF), shows examples in the TeX and how the same stretch reads in the TXT."""
import io
import re
import sys

tex = io.open(sys.argv[1], encoding="utf-8").read()
txt = io.open(sys.argv[2], encoding="utf-8").read()
i = tex.index("\\begin{document}")
pre, body = tex[:i], tex[i:]
print("preambulo: %d caracteres | corpo: %d caracteres" % (len(pre), len(body)))
defs = re.findall(r"\\(?:providecommand|newcommand|renewcommand)\*?\{\\([A-Za-z@]+)\}", pre)
print("macros definidas no preambulo:", defs)
for m in defs:
    us = [x.start() for x in re.finditer(r"\\" + m + r"(?![A-Za-z])", body)]
    print("  \\%s: %d usos no corpo" % (m, len(us)))
    for p in us[:3]:
        print("      TeX: ...%s..." % body[max(0, p - 50):p + 70].replace("\n", " "))
for alvo in ("KNOWN-EXTERNO", "BW 1975/76, cunhas", "CornerFamily", "KNOWN-COMPOSED"):
    for mm in list(re.finditer(re.escape(alvo), txt))[:2]:
        print("  TXT[%s]: ...%s..." % (alvo, txt[max(0, mm.start() - 60):mm.end() + 30].replace("\n", " ")))
