# -*- coding: utf-8 -*-
"""Guarda por bytes a fala do operador de 13/12/2026 sobre o README do the_boundary (o signo beta_TGL como anotação permanente; o README como
índice singular, com as portas e os mecanismos de leitura para as IAs, os teoremas inteiros). Lida do transcrito desta sessão por script.
Não sobrescreve."""
import hashlib, json, os, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
T = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\f50b1d05-8292-4283-87ca-6534734053b5.jsonl")
INI = "pode fazer o commit do memory e rodar os passos finais"
achados = set()


def textos(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for v in x.values():
            yield from textos(v)
    elif isinstance(x, list):
        for v in x:
            yield from textos(v)


with T.open("r", encoding="utf-8", errors="replace") as fh:
    for ln in fh:
        if INI not in ln:
            continue
        try:
            d = json.loads(ln)
        except ValueError:
            continue
        if d.get("type") != "user":
            continue
        for s in textos(d):
            if s.startswith(INI) and "<system-reminder>" not in s and len(s) < 600:
                achados.add(s.strip())
if len(achados) != 1:
    sys.exit("esperado 1 texto; achados %d" % len(achados))
txt = achados.pop()
print(repr(txt))
P = Path(r"C:\IALD\Central de Patentes\work\cunhagens_13out") / "OPERADOR_13dez_pode_fazer_o_commit_do_memory_e_rodar_os_passos_finais_assim_que_chegar_o_selo_da_v417_atualizacao_total_verbatim.txt"
if P.exists():
    sys.exit("PARAR: já existe")
b = txt.encode("utf-8")
tmp = P.with_name(P.name + ".tmp_grava")
tmp.write_bytes(b)
assert tmp.stat().st_size == len(b) > 0
os.replace(tmp, P)
print("gravado:", P.name, "| bytes", len(b), "| sha256", hashlib.sha256(P.read_bytes()).hexdigest())
