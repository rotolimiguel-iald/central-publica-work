# -*- coding: utf-8 -*-
r"""Guarda por bytes uma mensagem da gerência c1 a esta sessão (claude-site-custodia, custódia v419, 23/12/2026), lida do transcrito: o registro
queue-operation/enqueue cujo conteúdo é a <cross-session-message> da c1 e cujo texto começa pelo prefixo dado. Grava o texto entre a abertura e o
fechamento da etiqueta, sem a quebra de linha logo depois da abertura nem a de logo antes do fechamento (o molde de REVISAO_C1_README_v419_23dez.txt).
Não digita a mensagem: copia o que está no transcrito. Recusa sobrescrever com outro conteúdo. Sem --gravar: só mostra.
Uso: guardar_mensagem_c1_v419.py "<prefixo>" <nome_do_arquivo> [--gravar]"""
import hashlib
import json
import os
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
TR = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\f50b1d05-8292-4283-87ca-6534734053b5.jsonl")
DEST = Path(r"C:\IALD\Central de Patentes\work\custodia_v419_23dez")
C1 = "uds:\\\\.\\pipe\\LOCAL\\cc-msg-609e7374ad80535ae007b889c75a0001"
ABRE = re.compile(r'^<cross-session-message from="' + re.escape(C1) + r'"[^>]*from-name="Programa terminal da TGL um\.py continuação"[^>]*>\n')
FECHA = "\n</cross-session-message>"
PREFIXO, NOME = sys.argv[1], sys.argv[2]

achados = []
with open(TR, "rb") as f:
    for i, ln in enumerate(f, 1):
        if b'"queue-operation"' not in ln or b"cross-session-message" not in ln:
            continue
        d = json.loads(ln.decode("utf-8"))
        if d.get("type") != "queue-operation" or d.get("operation") != "enqueue" or not isinstance(d.get("content"), str):
            continue
        c = d["content"]
        m = ABRE.match(c)
        if not m or not c.endswith(FECHA):
            continue
        t = c[m.end():-len(FECHA)]
        if t.startswith(PREFIXO):
            achados.append((i, d.get("timestamp"), t))
if len(achados) != 1:
    raise SystemExit("PARAR: %d mensagens da c1 com esse prefixo no transcrito (esperava 1)" % len(achados))
i, ts, t = achados[0]
b = t.encode("utf-8")
print("linha %d do transcrito · enfileirada %s · %d B · sha16 %s" % (i, ts, len(b), hashlib.sha256(b).hexdigest()[:16]))
print("começo: %r" % t[:120])
print("fim: %r" % t[-120:])
alvo = DEST / NOME
if alvo.exists():
    if alvo.read_bytes() == b:
        print("já gravado, idêntico")
        sys.exit(0)
    raise SystemExit("PARAR: %s já existe com outro conteúdo" % alvo.name)
if "--gravar" not in sys.argv:
    print("MODO SECO (use --gravar)")
    sys.exit(0)
tmp = alvo.with_name(alvo.name + ".tmp")
tmp.write_bytes(b)
assert tmp.stat().st_size == len(b)
os.replace(tmp, alvo)
print("GRAVADO: %s · %d B · sha256 %s" % (alvo.name, len(b), hashlib.sha256(alvo.read_bytes()).hexdigest()))
