# -*- coding: utf-8 -*-
# Juiz: so leitura. Acha trechos num arquivo e da o numero de linha por split('\n') e por splitlines().
import sys
p = sys.argv[1]
t = open(p, "rb").read().decode("utf-8", "replace")
A = t.split("\n")
B = t.splitlines()
print("linhas split(\\n):", len(A), " splitlines():", len(B))
for pat in sys.argv[2:]:
    na = [i + 1 for i, l in enumerate(A) if pat in l]
    nb = [i + 1 for i, l in enumerate(B) if pat in l]
    print("=" * 80)
    print("TRECHO:", pat)
    print("  split(\\n):", na[:12])
    print("  splitlines():", nb[:12])
    for i in na[:3]:
        l = A[i - 1]
        k = l.find(pat)
        print("   [%d] ...%s..." % (i, l[max(0, k - 150):k + len(pat) + 150].replace("\r", "")))
