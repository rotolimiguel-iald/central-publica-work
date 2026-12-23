# -*- coding: utf-8 -*-
"""comparar_pedras_v419.py -- (gerencia c1, 20/12/2026; by hand) compares two files of stones (PEDRAS_PRS_v419.json and a backup of it):
the modules added, removed, and those whose clean kernel form (sha256_limpa) or frozen source (git_blob) changed. Reads only.
usage: python -I -B -X utf8 comparar_pedras_v419.py <old stones json> <new stones json>"""
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")
a = {p["rel"]: p for p in json.load(open(sys.argv[1], encoding="utf-8"))["pedras"]}
b = {p["rel"]: p for p in json.load(open(sys.argv[2], encoding="utf-8"))["pedras"]}
print("velho %d | novo %d" % (len(a), len(b)))
print("acrescentados:", sorted(set(b) - set(a)))
print("retirados:", sorted(set(a) - set(b)))
for r in sorted(set(a) & set(b)):
    d = [k for k in ("sha256_limpa", "git_blob") if a[r].get(k) != b[r].get(k)]
    if d:
        print("mudou:", r, d)
