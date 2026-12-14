# -*- coding: utf-8 -*-
"""guardar_fala_v417.py -- (gerencia c1) a speech of the operator taken BY BYTES from the session transcript (never retyped): the user
message that carries the phrase, the shortest one that is not a summary. Writes it verbatim under work\\cunhagens_13out with the given
name and prints the sha16 read from the written file.
usage: python -I -B -X utf8 guardar_fala_v417.py "<phrase of the speech>" <OPERADOR_..._verbatim.txt> [--max N]"""
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
TR = r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\6da8f00d-d44f-4888-a88d-fc9f73eead3d.jsonl"
CUN = r"C:\IALD\Central de Patentes\work\cunhagens_13out"
FRASE, NOME = sys.argv[1], sys.argv[2]
MAX = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 3000
assert re.fullmatch(r"OPERADOR_[0-9]{2}[a-z]{3}_[a-z0-9_]+_verbatim\.txt", NOME), NOME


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
        if o.get("type") == "queue-operation" and isinstance(o.get("content"), str) and FRASE in o["content"]:
            ach.append((len(o["content"]), o.get("timestamp"), o["content"]))     # a message sent in the middle of a turn: its own entry, his bytes
            continue
        if o.get("type") != "user" or o.get("isCompactSummary") or o.get("isMeta"):
            continue
        for t in textos(o.get("message")):
            if FRASE in t and "<system-reminder>" not in t and "<task-notification>" not in t:
                ach.append((len(t), o.get("timestamp"), t))
assert ach, "a fala nao foi achada na transcricao"
ach.sort(key=lambda x: x[0])
n, quando, t = ach[0]
assert n < MAX, (n, t[:120])
print("achadas %d | a mais curta: %d caracteres, %s\n---\n%s\n---" % (len(ach), n, quando, t))
dst = os.path.join(CUN, NOME)
b = t.encode("utf-8")
if os.path.isfile(dst):
    assert open(dst, "rb").read() == b, "ja existe com outros bytes"
else:
    with open(dst + ".tmp_c1", "wb") as f:
        f.write(b)
    os.replace(dst + ".tmp_c1", dst)
print("gravada: %s | %d B | sha16 %s" % (NOME, len(b), hashlib.sha256(open(dst, "rb").read()).hexdigest()[:16]))
