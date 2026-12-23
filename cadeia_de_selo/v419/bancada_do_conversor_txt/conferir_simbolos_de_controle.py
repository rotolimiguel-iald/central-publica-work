# -*- coding: utf-8 -*-
"""conferir_simbolos_de_controle.py <txt_antes> <txt_depois> -- read-only: checks that the second conversion is the first one with the control
symbols read (the accent of a letter, the caret, the number sign, the ampersand, the bars of the norm, the spacing of a formula, the line break
followed by a blank) and nothing else: with those replacements made on the first text, the two are equal when blanks and line breaks are left
out. Where they still differ it shows every place (up to 30), and it counts what is left of a backslash in the second one."""
import collections
import difflib
import io
import re
import sys
import unicodedata

a = io.open(sys.argv[1], encoding="utf-8").read()
b = io.open(sys.argv[2], encoding="utf-8").read()
print("linhas: %d -> %d | caracteres: %d -> %d" % (a.count("\n") + 1, b.count("\n") + 1, len(a), len(b)))
CMB = {"'": "\u0301", "`": "\u0300", "^": "\u0302", '"': "\u0308", "~": "\u0303"}
n = collections.OrderedDict()
e, k = re.subn(r"\\(['`^\"~])([A-Za-z])", lambda m: unicodedata.normalize("NFC", m.group(2) + CMB[m.group(1)]), a)
n["acento"] = k
for old, new in (("\\^", "^"), ("\\#", "#"), ("\\&", "&"), ("\\|", "‖"), ("\\;", ""), ("\\!", ""), ("\\ ", ""), ("\\\n", "")):
    n[old] = e.count(old)
    e = e.replace(old, new)
print("trocas feitas no texto de antes:", ", ".join("%r %d" % (kk, v) for kk, v in n.items()))
na = re.sub(r"\s+", "", e)
nb = re.sub(r"\s+", "", b)
if na == nb:
    print("IGUAIS sem contar brancos e quebras de linha: a segunda conversao e' a primeira com os simbolos de controle lidos, e mais nada")
else:
    la, lb = re.split(r"(?<=[.;:])", na), re.split(r"(?<=[.;:])", nb)
    sm = difflib.SequenceMatcher(None, la, lb, autojunk=False)
    k = 0
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        k += 1
        if k <= 30:
            print("  DIFERE: antes [%s] | depois [%s]" % ("".join(la[i1:i2])[:150], "".join(lb[j1:j2])[:150]))
    print("lugares diferentes:", k)
sob = collections.Counter(m.group(0) for m in re.finditer(r"\\.", b))
print("barras invertidas que sobram na segunda: %d | %s" % (sum(sob.values()), ", ".join("%r %d" % kv for kv in sob.most_common(12))))
sys.exit(0 if na == nb else 1)
