# -*- coding: utf-8 -*-
r"""Grava o registro da revisão independente do remendo do B1 (claude-site-custodia, 14/12/2026). Os hashes saem dos arquivos (as duas
cópias revistas, no scratchpad, e o quadro.py instalado); as contagens são as dos dois relatórios do revisor, que ficaram na conversa."""
import hashlib
import json
import os
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
D = CEN / "work" / "bancada_custodia_14dez"
Q = CEN / "tools" / "custodia_g1" / "quadro.py"
SP = Path(sys.argv[1])


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


c1, c2 = SP / "g1_teste_b1_20261214_185521" / "custodia_g1" / "quadro.py", SP / "g1_teste_b1_20261214_190538" / "custodia_g1" / "quadro.py"
bat = json.loads((D / "BATERIA_B1.json").read_text(encoding="utf-8"))
assert bat["quadro_sha256"] == sha(Q) and bat["falhas"] == 0
frase = ("duas rodadas de um revisor que não escreveu o remendo, sem achado alto nem médio; doze achados baixos, onze tratados (os quatro da "
         "segunda rodada entraram depois dela, sem terceira leitura, e estão cobertos pela bateria) e um deixado para a v418: comparar o deployment "
         "servido ao vivo com o do recibo, que hoje não tem resposta sã para validar.")
rec = {"esquema": "revisao_independente/1", "quando": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
       "objeto": "tools\\custodia_g1\\quadro.py: a leitura que a custódia faz da Bancada (B1 e a perna do recibo de sincronização)",
       "quadro_sha256": sha(Q), "bateria": {"checagens": bat["checagens"], "falhas": bat["falhas"], "pares_reais": bat["pares_reais"]},
       "revisor": "agente independente desta sessão (modelo Sonnet), só leitura; não escreveu o remendo",
       "rodadas": [
           {"n": 1, "sobre": str(c1), "sha256": sha(c1), "alta": 0, "media": 0, "baixa": 8, "tratados": 7,
            "deixado": "comparar o deployment_id servido ao vivo com o do manifesto novo do recibo (fora do remendo; a Bancada recusa hoje e não há "
                       "resposta sã real para validar a regra antes de torná-la condição)"},
           {"n": 2, "sobre": str(c2), "sha256": sha(c2), "alta": 0, "media": 0, "baixa": 4, "tratados": 4,
            "nota": "confirmou os sete consertos da primeira rodada; os quatro achados novos (a parte aplicacao comparada como nota, nomes de chave "
                    "limpos na nota, dígitos só ASCII nas regexes, recibo de produção que não é objeto) entraram depois e não tiveram terceira "
                    "leitura (a casa limita a duas rodadas por achado baixo); a bateria os cobre"}],
       "frase": frase}
p = D / "REVISAO_INDEPENDENTE_B1.json"
tmp = p.with_name(p.name + ".tmp")
tmp.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
os.replace(tmp, p)
print("gravado", p.name, "| quadro sha16", rec["quadro_sha256"][:16], "| rodada 1 sha16", rec["rodadas"][0]["sha256"][:16], "| rodada 2 sha16", rec["rodadas"][1]["sha256"][:16])
