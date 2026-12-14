# -*- coding: utf-8 -*-
"""Guarda por bytes a fala do operador de 13/12/2026 que tira a postagem do X da sessão de custódia. A fala chegou no meio do turno: o transcrito
a guarda como «queue-operation» (campo content), não como mensagem «user». Lida do transcrito por script. Não sobrescreve."""
import hashlib, json, os, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
T = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\f50b1d05-8292-4283-87ca-6534734053b5.jsonl")
INI = "não se preocupe mais com postagem do X"
achados = set()
with T.open("r", encoding="utf-8", errors="replace") as fh:
    for ln in fh:
        if INI not in ln:
            continue
        try:
            d = json.loads(ln)
        except ValueError:
            continue
        if d.get("type") == "queue-operation" and isinstance(d.get("content"), str) and d["content"].startswith(INI):
            achados.add(d["content"].strip())
if len(achados) != 1:
    sys.exit("esperado 1 texto; achados %d" % len(achados))
txt = achados.pop()
print(repr(txt))
P = Path(r"C:\IALD\Central de Patentes\work\cunhagens_13out") / "OPERADOR_13dez_nao_se_preocupe_mais_com_postagem_do_x_isso_fica_para_outra_sessao_verbatim.txt"
if P.exists():
    sys.exit("PARAR: já existe")
b = txt.encode("utf-8")
tmp = P.with_name(P.name + ".tmp_grava")
tmp.write_bytes(b)
assert tmp.stat().st_size == len(b) > 0
os.replace(tmp, P)
print("gravado:", P.name, "| bytes", len(b), "| sha256", hashlib.sha256(P.read_bytes()).hexdigest())
