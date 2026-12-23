# -*- coding: utf-8 -*-
"""extrair_handoff_colado_v419.py -- (gerencia c1, 20/12/2026) copies, from the session transcript, the text the operator pasted on
20/12 (the handoff of the v419 written by the cloud session, with his own lines in it) to HANDOFF_v419_COLADO_PELO_OPERADOR_20dez.md,
byte for byte as the harness recorded it, and checks that each line of the operator's verbatim file occurs in it. Read-only on the transcript.
usage: python -I -B -X utf8 extrair_handoff_colado_v419.py"""
import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
T = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\6da8f00d-d44f-4888-a88d-fc9f73eead3d.jsonl")
V = Path(__file__).resolve().parent
FALA = Path(r"C:\IALD\Central de Patentes\work\cunhagens_13out"
            r"\OPERADOR_20dez_v419_o_fechamento_de_p_np_fronteira_igual_linguagem_incorporar_tudo_e_a_constante_da_luz_no_readme_verbatim.txt")
achados = []
for linha in T.open(encoding="utf-8"):
    try:
        o = json.loads(linha)
    except Exception:
        continue
    if o.get("type") != "user":
        continue
    c = (o.get("message") or {}).get("content")
    partes = [c] if isinstance(c, str) else [p.get("text", "") for p in (c or []) if isinstance(p, dict) and p.get("type") == "text"]
    for t in partes:
        if t.lstrip().startswith("# HANDOFF da v419"):
            achados.append((o.get("timestamp"), t))
assert len(achados) >= 1, "nao achei a mensagem colada"
ts, txt = achados[-1]
b = txt.encode("utf-8")
out = V / "HANDOFF_v419_COLADO_PELO_OPERADOR_20dez.md"
out.write_bytes(b)
assert out.read_bytes() == b
falta = [l for l in FALA.read_text(encoding="utf-8").splitlines() if l.strip() and l.strip() not in txt]
print("mensagens achadas: %d | usada a de %s | %d B | sha16 %s" % (len(achados), ts, len(b), hashlib.sha256(b).hexdigest()[:16]))
print("linhas da fala que NAO estao no texto colado: %d %s" % (len(falta), [f[:60] for f in falta]))
