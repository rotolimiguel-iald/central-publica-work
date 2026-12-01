# -*- coding: utf-8 -*-
"""O pilar quântico CALCULADO nesta rodada da v415 no cofre, AO LADO do um_unificado_v415 (que não se toca), em pasta nova
vault\\originals_copy\\pilar_quantico_v415\\<run>\\ (achado V415-P03 da verificação independente: a única cópia da execução estava na área
temporária do rito, C:\\t\\k415). Lê do selo do cofre o run_dir e os três sha256 pinados (resultado, detalhes, referência de CPU), copia a pasta
inteira por bytes, confere os três contra o selo e grava um MANIFESTO. Nunca sobrescreve. claude-site-custodia, 26/11/2026."""
import hashlib
import json
import os
import sys
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
COFRE = CEN / "vault" / "originals_copy" / "um_unificado_v415"
DEST0 = CEN / "vault" / "originals_copy" / "pilar_quantico_v415"


def sha(b):
    return hashlib.sha256(b).hexdigest()


sl = json.loads((COFRE / "um_absoluto_selo.json").read_text(encoding="utf-8"))
q = sl.get("quantum_pillar_v384") or {}
rd = Path(q.get("run_dir") or "")
if q.get("mode") != "COMPUTE" or not rd.is_dir():
    sys.exit("PARAR: o selo não aponta uma execução calculada nesta rodada, ou a pasta não existe: %s" % rd)
pinos = {"result.json": q.get("result_sha256"), "details.jsonl": q.get("details_sha256"), "cpuref.json": q.get("cpuref_sha256")}
dest = DEST0 / rd.name
if dest.exists():
    sys.exit("PARAR: já existe " + str(dest))
arqs = sorted(p for p in rd.rglob("*") if p.is_file())
for nome, pino in pinos.items():
    p = rd / nome
    if not p.is_file() or sha(p.read_bytes()) != pino:
        sys.exit("PARAR: %s não tem o sha256 do selo" % nome)
dest.mkdir(parents=True)
itens = []
for p in arqs:
    rel = p.relative_to(rd).as_posix()
    b = p.read_bytes()
    q2 = dest / rel
    q2.parent.mkdir(parents=True, exist_ok=True)
    tmp = q2.with_name(q2.name + ".tmp")
    tmp.write_bytes(b)
    assert tmp.read_bytes() == b
    tmp.replace(q2)
    itens.append({"arquivo": rel, "bytes": len(b), "sha256": sha(b), "pinado_no_selo": rel in pinos})
for nome, pino in pinos.items():
    assert sha((dest / nome).read_bytes()) == pino
man = {"schema": "iald.custodia.pilar_quantico_ao_lado/v1", "versao": "v415", "quando": "2026-11-26", "por": "claude-site-custodia",
       "o_que": ("a execução do pilar quântico calculada nesta rodada (mode COMPUTE), copiada da área temporária do rito para o cofre, AO LADO do "
                 "um_unificado_v415 (que não se sobrescreve); os três arquivos pinados no selo (quantum_pillar_v384) conferem por sha256"),
       "achado": "V415-P03 da verificação independente (work\\custodia_v415_26nov\\VERIFICACAO_INDEPENDENTE_v415\\)",
       "origem": str(rd), "run_id": q.get("run_id"), "chave": q.get("key"), "arquivos": itens,
       "le_se": "[COMPUTED]: cálculo do sistema aberto da teoria, não medição; não decide nada do gate. Validade, não creditação."}
mb = (json.dumps(man, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
(DEST0 / "MANIFESTO_PILAR_QUANTICO_v415.json").write_bytes(mb)
print("copiados %d arquivos (%d B) para %s | 3 pinos do selo conferem | manifesto %d B sha16 %s"
      % (len(itens), sum(i["bytes"] for i in itens), dest, len(mb), sha(mb)[:16]))
