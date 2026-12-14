# -*- coding: utf-8 -*-
"""achar_fala_v417.py -- (READ-ONLY) where a phrase sits in the session transcript: for each line that carries it, the type of the entry
and the path of every string field that contains the phrase, with the length of that string. To find a message the operator sent in
the middle of a turn, which is not stored as an ordinary user entry.
usage: python -I -B -X utf8 achar_fala_v417.py "<phrase>" """
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")
TR = r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\6da8f00d-d44f-4888-a88d-fc9f73eead3d.jsonl"
FRASE = sys.argv[1]


def anda(o, caminho):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from anda(v, caminho + "/" + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from anda(v, caminho + "/%d" % i)
    elif isinstance(o, str) and FRASE in o:
        yield caminho, len(o), o[:60].replace("\n", " ")


n = 0
with open(TR, "rb") as f:
    for i, raw in enumerate(f):
        if FRASE.encode("utf-8") not in raw:
            continue
        o = json.loads(raw.decode("utf-8"))
        n += 1
        print("linha %d | type %s | isMeta %s | chaves %s" % (i, o.get("type"), o.get("isMeta"), sorted(o)[:14]))
        for c, ln, ini in anda(o, ""):
            print("    %s (%d) %s" % (c, ln, ini))
print("linhas com a frase:", n)
