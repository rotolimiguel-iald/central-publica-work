# -*- coding: utf-8 -*-
"""Grava work\\custodia_G1\\decisoes\\ORDEM_DE_ATUALIZACAO_20nov.json: a regra de atualização do operador (20/11/2026), presa por sha256
às três falas dele (bytes nesta pasta). Escrita por temporário; recusa sobrescrever um arquivo diferente."""
import hashlib
import json
import os
from datetime import datetime
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
P = CEN / "work" / "custodia_v413_preparo_20nov"
ALVO = CEN / "work" / "custodia_G1" / "decisoes" / "ORDEM_DE_ATUALIZACAO_20nov.json"
FALAS = [
    ("ordem", "OPERADOR_20nov_ordem_de_atualizacao_e_handoff_desassistido_v413_verbatim.txt"),
    ("bancada_pode_ser_antes", "OPERADOR_20nov_bancada_pode_ser_antes_do_app_verbatim.txt"),
    ("gerencia_corrige_a_bancada", "OPERADOR_20nov_a_gerencia_ja_estava_corrigindo_a_bancada_verbatim.txt"),
]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


falas = []
for papel, nome in FALAS:
    f = P / nome
    b = f.read_bytes()
    assert b and not b.startswith(b"\xef\xbb\xbf"), ("fala vazia ou com BOM", nome)
    falas.append({"papel": papel, "caminho": str(f.relative_to(CEN)), "sha256": sha(f), "bytes": len(b)})

d = {
    "esquema": "decisao_do_operador/1",
    "id": "ORDEM_DE_ATUALIZACAO_20nov",
    "vale_desde": "v413",
    "permanente": True,
    "regra": ["repositório do the_boundary", "README", "site", "portas e todas as conexões", "app", "bancada", "central privada", "central pública"],
    "flexibilidade": "a Bancada pode vir antes do app (e antes de tudo), se a ordem conflitar; o B(n) é da gerência, na cadeia, antes da entrega",
    "onde_vale_no_codigo": "tools\\custodia_g1\\motor.py montar_plano; tools\\custodia_g1\\quadro.py A1 e B1",
    "falas": falas,
    "gravado_por": "claude-site-custodia",
    "gravado_em": datetime.now().astimezone().isoformat(timespec="seconds"),
}
novo = json.dumps(d, ensure_ascii=False, indent=1).encode("utf-8")
if ALVO.exists():
    velho = json.loads(ALVO.read_text(encoding="utf-8"))
    if [x["sha256"] for x in velho["falas"]] == [x["sha256"] for x in falas]:
        print("já gravada, as mesmas falas:", ALVO)
        raise SystemExit(0)
    raise SystemExit("RECUSO: %s existe com outras falas; correção vai ao lado" % ALVO)
tmp = ALVO.with_suffix(".json.tmp")
tmp.write_bytes(novo)
assert tmp.stat().st_size == len(novo)
os.replace(tmp, ALVO)
print("gravada:", ALVO, "| sha256", sha(ALVO)[:16])
for x in falas:
    print("  %-28s %s  %s" % (x["papel"], x["sha256"][:16], x["caminho"]))
