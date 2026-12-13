# -*- coding: utf-8 -*-
"""guardar_fala_13dez.py -- (gerencia c1) the operator's order of 13/12/2026, taken BY BYTES from the session transcript (never retyped):
the user message that carries the phrase, the shortest one that is not a summary. Writes it verbatim under work\\cunhagens_13out and prints
the sha16 read from the written file. usage: python -I -B -X utf8 guardar_fala_13dez.py [--so-ver]"""
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
TR = r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\6da8f00d-d44f-4888-a88d-fc9f73eead3d.jsonl"
CUN = r"C:\IALD\Central de Patentes\work\cunhagens_13out"
FRASE = "chegou o momento de concluirmos"
NOME = "OPERADOR_13dez_chegou_o_momento_de_concluirmos_a_v417_antes_de_rodar_vamos_conferir_montar_e_examinar_o_que_falta_verbatim.txt"


def textos(msg):
    c = (msg or {}).get("content")
    if isinstance(c, str):
        yield c
    elif isinstance(c, list):
        for b in c:
            if isinstance(b, dict) and b.get("type") == "text" and isinstance(b.get("text"), str):
                yield b["text"]


ach = []
with open(TR, "rb") as f:
    for raw in f:
        if FRASE.encode("utf-8") not in raw:
            continue
        try:
            o = json.loads(raw.decode("utf-8"))
        except Exception:   # noqa: BLE001
            continue
        if o.get("type") != "user" or o.get("isCompactSummary") or o.get("isMeta"):
            continue
        for t in textos(o.get("message")):
            if FRASE in t:
                ach.append((len(t), o.get("timestamp"), t))
assert ach, "a fala nao foi achada na transcricao"
ach.sort(key=lambda x: x[0])
n, quando, t = ach[0]
print("achadas %d mensagens do usuario com a frase; a mais curta: %d caracteres, %s" % (len(ach), n, quando))
assert n < 1500 and t.lstrip().startswith(FRASE), (n, t[:120])
print("---\n%s\n---" % t)
if "--so-ver" in sys.argv:
    sys.exit(0)
dst = os.path.join(CUN, NOME)
b = t.encode("utf-8")
if os.path.isfile(dst):
    assert open(dst, "rb").read() == b, "ja existe com outros bytes"
    print("ja estava gravada")
else:
    tmp = dst + ".tmp_c1"
    open(tmp, "wb").write(b)
    assert open(tmp, "rb").read() == b
    os.replace(tmp, dst)
print("gravada: %s | %d B | sha16 %s" % (NOME, len(b), hashlib.sha256(open(dst, "rb").read()).hexdigest()[:16]))
