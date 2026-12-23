# -*- coding: utf-8 -*-
"""ver_nao_aplicados_r8_v419.py -- (gerencia c1, 21/12/2026, 03h0x; by hand; READ ONLY) prints, for each drafter of the r8 drafting run, the
list of findings it did not turn into entries, with its reason, from the run's journal (one JSON result per line). Writes nothing.
usage: python -I -B -X utf8 ver_nao_aplicados_r8_v419.py <journal.jsonl>"""
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")


def achar(o, chave):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == chave:
                yield v
            else:
                yield from achar(v, chave)
    elif isinstance(o, list):
        for v in o:
            yield from achar(v, chave)


for linha in open(sys.argv[1], "rb").read().decode("utf-8").splitlines():
    if not linha.strip():
        continue
    r = json.loads(linha)
    if r.get("type") != "result":
        continue
    rotulo = r.get("label") or r.get("key") or "?"
    for lista in achar(r, "nao_aplicados"):
        print("=== %s: %d" % (rotulo, len(lista) if isinstance(lista, list) else -1))
        for item in (lista if isinstance(lista, list) else [lista]):
            print("  - " + (json.dumps(item, ensure_ascii=False) if not isinstance(item, str) else item)[:400])
