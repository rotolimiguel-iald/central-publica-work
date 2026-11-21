# -*- coding: utf-8 -*-
"""Grava work\\custodia_G1\\decisoes\\TERMO_PRIVADO_ISENTO_v413.json a partir da ENTREGA da gerência (claude-site-custodia, 21/11/2026).
A lista de nomes exatos é copiada da entrega, na mesma ordem; o verbatim do operador é conferido por sha256 antes de gravar.
Escrita por temporário, com conferência de tamanho; não sobrescreve arquivo existente."""
import hashlib
import json
import os
import sys
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
ENT = CEN / "work" / "cadeia_de_selo" / "v413" / "ENTREGA_A_CUSTODIA_v413.json"
DST = CEN / "work" / "custodia_G1" / "decisoes" / "TERMO_PRIVADO_ISENTO_v413.json"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


if DST.exists():
    sys.exit("já existe: %s (não sobrescrevo)" % DST)
E = json.loads(ENT.read_text(encoding="utf-8"))
dec = [d for d in E["decisoes_do_operador"] if d.get("id") == "TERMO_PRIVADO_ISENTO_v413"]
if len(dec) != 1:
    sys.exit("a entrega não traz exatamente uma decisão TERMO_PRIVADO_ISENTO_v413")
d = dec[0]
fala = Path(d["fala"])
if sha(fala) != d["fala_sha256"]:
    sys.exit("o verbatim do operador não confere com o sha256 da entrega")
nomes = d["conteudo"]["nomes_exatos"]
if not nomes or any(not isinstance(s, str) or len(s) < 12 for s in nomes) or len(set(nomes)) != len(nomes):
    sys.exit("lista de nomes vazia, curta ou com duplicados")
prop = Path(d["conteudo"]["proposta"]["arquivo"])
out = {
    "schema": "iald.custodia.termo_privado_isento/v1",
    "versao": "v413",
    "quando": "2026-11-21",
    "quem": "claude-site-custodia",
    "ordem": fala.relative_to(CEN).as_posix(),
    "ordem_sha256": d["fala_sha256"],
    "pergunta": "[DECLARADO pela gerência c1, na entrega] " + d["conteudo"]["pergunta_da_gerencia"],
    "marcador": 28,
    "nomes_exatos": nomes,
    "alcance": "Só a v413 e só estes textos literais. Qualquer outro casamento do marcador 28 ou de outro marcador segue parando a custódia.",
    "origem": {
        "entrega": ENT.relative_to(CEN).as_posix(),
        "entrega_sha256": sha(ENT),
        "proposta": prop.relative_to(CEN).as_posix(),
        "proposta_sha256": sha(prop),
        "verificacao_da_gerencia": d["conteudo"].get("verificacao"),
        "regra_da_g1": d["conteudo"].get("regra_da_g1"),
    },
}
b = json.dumps(out, ensure_ascii=False, indent=1).encode("utf-8")
tmp = DST.with_suffix(".json.tmp")
tmp.write_bytes(b)
if tmp.stat().st_size != len(b):
    tmp.unlink()
    sys.exit("temporário truncado")
os.replace(tmp, DST)
print("gravado %s | %d B | sha16 %s | %d nomes | ordem %s" % (DST.name, DST.stat().st_size, sha(DST)[:16], len(nomes), out["ordem_sha256"][:16]))
