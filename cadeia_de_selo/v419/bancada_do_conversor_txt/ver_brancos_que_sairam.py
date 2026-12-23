# -*- coding: utf-8 -*-
"""ver_brancos_que_sairam.py <txt_antes> <txt_depois> [n=40] -- read-only: for the lines that differ only in blanks, shows where a blank left
(the text around it in the first file), grouped by the characters right before and right after the blank, with counts."""
import collections
import io
import sys

A = io.open(sys.argv[1], encoding="utf-8").read().split("\n")
B = io.open(sys.argv[2], encoding="utf-8").read().split("\n")
N = int(sys.argv[3]) if len(sys.argv) > 3 else 40
assert len(A) == len(B)
grupos = collections.Counter()
ex = {}
total = 0
for a, b in zip(A, B):
    if a == b or a.replace(" ", "") != b.replace(" ", ""):
        continue
    i = j = 0
    while i < len(a):
        if j < len(b) and a[i] == b[j]:
            i += 1
            j += 1
            continue
        assert a[i] == " ", (a[max(0, i - 20):i + 20], b[max(0, j - 20):j + 20])
        k = (a[max(0, i - 2):i], a[i + 1:i + 3])
        grupos[k] += 1
        total += 1
        ex.setdefault(k, a[max(0, i - 28):i] + "␣" + a[i + 1:i + 28])
        i += 1
    assert j == len(b)
print("brancos que sairam: %d | grupos (2 antes, 2 depois): %d" % (total, len(grupos)))
for k, n in grupos.most_common(N):
    print("  %5d x  [%s␣%s]   %s" % (n, k[0], k[1], ex[k]))
