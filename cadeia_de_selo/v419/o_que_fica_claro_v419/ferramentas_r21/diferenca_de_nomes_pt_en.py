"""Read-only: the code spans whose number of occurrences differs between the Portuguese and the English page, with the line of
each occurrence. usage: python -I -B -X utf8 diferenca_de_nomes_pt_en.py <pt.md> <en.md>"""
import collections
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")


def conta(p):
    with open(p, "rb") as f:
        linhas = f.read().decode("utf-8").split("\n")
    c, onde = collections.Counter(), collections.defaultdict(list)
    for i, ln in enumerate(linhas, 1):
        for sp in re.findall(r"`[^`]+`", ln):
            c[sp] += 1
            onde[sp].append(i)
    return c, onde


a, oa = conta(sys.argv[1])
b, ob = conta(sys.argv[2])
dif = sorted(k for k in set(a) | set(b) if a[k] != b[k])
print("trechos de codigo: pt %d | en %d | com contagem diferente: %d" % (sum(a.values()), sum(b.values()), len(dif)))
for k in dif:
    print("%s | pt %d nas linhas %s | en %d nas linhas %s" % (k, a[k], oa[k], b[k], ob[k]))
