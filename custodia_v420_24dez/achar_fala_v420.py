# -*- coding: utf-8 -*-
"""Acha na transcrição desta sessão o registro humano com a ordem da v420 e mostra os bytes (só leitura)."""
import hashlib
import json
import sys

T = sys.argv[1]
ALVO = "Logo, logo, chegar"
achados = []
with open(T, "rb") as f:
    for n, linha in enumerate(f, 1):
        if ALVO.encode("utf-8") not in linha:
            continue
        try:
            d = json.loads(linha)
        except ValueError:
            continue
        if d.get("type") != "user":
            continue
        m = d.get("message") or {}
        c = m.get("content")
        textos = [c] if isinstance(c, str) else [b.get("text") for b in (c or []) if isinstance(b, dict) and b.get("type") == "text"]
        for t in textos:
            if isinstance(t, str) and t.startswith(ALVO):
                achados.append((n, d.get("timestamp"), d.get("origin") or d.get("userType"), t))
for n, ts, origem, t in achados:
    b = t.encode("utf-8")
    print(json.dumps({"linha": n, "carimbo": ts, "origem": origem, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest(), "texto": t}, ensure_ascii=False))
print("achados:", len(achados))
