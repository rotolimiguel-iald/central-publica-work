# -*- coding: utf-8 -*-
"""extrair_fala_20dez_noite_v419.py -- (gerencia c1, 20/12/2026, 22h3x; by hand) saves, by bytes, the operator's message of 20/12 night
(«avançamos bastante no PR do github ... Vamos absorver e incorporar tudo e veja o que vc consegue evoluir também») from the transcript of
this session (the JSONL the harness keeps), to work\\cunhagens_13out\\. Only a user message whose own text contains the marker is taken;
the text is written exactly as typed (no trimming beyond what the transcript holds). Refuses when the marker matches zero or more than
one distinct message, or when the target already exists with other bytes.
usage: python -I -B -X utf8 extrair_fala_20dez_noite_v419.py"""
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
T = r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\6da8f00d-d44f-4888-a88d-fc9f73eead3d.jsonl"
MARCA = "avançamos bastante no PR do github"
OUT = os.path.join(r"C:\IALD\Central de Patentes\work\cunhagens_13out",
                   "OPERADOR_20dez_noite_avancamos_bastante_no_pr_14_e_os_avancos_do_kimi_vamos_absorver_e_incorporar_tudo_verbatim.txt")


def textos(msg):
    c = msg.get("content")
    if isinstance(c, str):
        return [c]
    out = []
    for b in c or []:
        if isinstance(b, dict) and b.get("type") == "text" and isinstance(b.get("text"), str):
            out.append(b["text"])
    return out


achados = []
with open(T, "rb") as fh:
    for ln in fh:
        try:
            o = json.loads(ln)
        except ValueError:
            continue
        if o.get("type") != "user" or not isinstance(o.get("message"), dict) or o["message"].get("role") != "user":
            continue
        for t in textos(o["message"]):
            # the typed message begins with the marker; the compaction summaries only quote it inside a longer text
            if t.lstrip().startswith(MARCA):
                achados.append((o.get("timestamp", ""), t))
distintos = sorted(set(t for _, t in achados))
assert len(distintos) == 1, ("the marker must match exactly one distinct user text", len(distintos))
fala = distintos[0]
b = fala.encode("utf-8")
if os.path.exists(OUT):
    assert open(OUT, "rb").read() == b, "the target exists with other bytes"
else:
    open(OUT + ".tmp", "wb").write(b)
    assert open(OUT + ".tmp", "rb").read() == b
    os.replace(OUT + ".tmp", OUT)
print("ocorrencias: %d | quando: %s" % (len(achados), ", ".join(sorted(set(q for q, _ in achados)))))
print("%s | %d bytes | sha16 %s" % (os.path.basename(OUT), len(b), hashlib.sha256(b).hexdigest()[:16]))
print("sha256 %s" % hashlib.sha256(b).hexdigest())
print(fala)
