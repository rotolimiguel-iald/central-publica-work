# -*- coding: utf-8 -*-
"""medir_acentos_do_tex.py <tex> -- read-only: counts the accent commands of the TeX of the article by kind (accent, letter) and, for every kind
outside the common set of the language (the acute, grave, tilde and circumflex accents of Portuguese), prints each word with its context, so that
a typing slip in the source (an accent that makes no word) is seen before the converter shows it."""
import collections
import io
import re
import sys
import unicodedata

t = io.open(sys.argv[1], encoding="utf-8").read()
i = t.find("\\begin{document}")
body = t[i:] if i >= 0 else t
CMB = {"'": "\u0301", "`": "\u0300", "^": "\u0302", '"': "\u0308", "~": "\u0303"}
COMUM = set("áéíóúÁÉÍÓÚàÀãõÃÕâêôÂÊÔ")
rx = re.compile(r"(?<!\\)\\(['`^\"~])(?:\{([A-Za-z])\}|([A-Za-z])|(\\i)(?![A-Za-z])|\{(\\i)\})")
n = collections.Counter()
fora = []
for m in rx.finditer(body):
    letra = m.group(2) or m.group(3) or ("i" if (m.group(4) or m.group(5)) else "?")
    ch = unicodedata.normalize("NFC", letra + CMB[m.group(1)])
    n[ch] += 1
    if ch not in COMUM:
        a = body.rfind("\n", 0, m.start()) + 1
        lin = body.count("\n", 0, m.start()) + t.count("\n", 0, i if i >= 0 else 0) + 1
        fora.append((ch, lin, body[max(a, m.start() - 34):m.end() + 26].replace("\n", " ")))
print("acentos escritos por comando: %d | por letra: %s" % (sum(n.values()), " ".join("%s %d" % kv for kv in sorted(n.items(), key=lambda kv: -kv[1]))))
print("fora do conjunto comum: %d" % len(fora))
for ch, lin, ctx in fora:
    print("  %s | linha %d do TeX | ...%s..." % (ch, lin, ctx))
