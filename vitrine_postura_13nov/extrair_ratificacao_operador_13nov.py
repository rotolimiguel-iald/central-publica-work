# -*- coding: utf-8 -*-
"""Extrai do transcrito desta sessão, por script (nunca redigitado), a RATIFICAÇÃO do operador de 13/11/2026 às cinco decisões da vitrine
(o painel em português; o termo em inglês; a atribuição datada; o corte do bloco antigo do README; o registro da Fase 9 V2 na tabela dos
ritos) e grava como veio. Arquivo novo ('xb'); imprime bytes e sha256. Não toca o transcrito. 13/11/2026, claude-site-custodia."""
import hashlib, json, sys
from pathlib import Path

TR = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\f50b1d05-8292-4283-87ca-6534734053b5.jsonl")
MARCA = "ratifico como está o texto"
DST = Path(r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov\OPERADOR_13nov_ratifico_como_esta_o_texto_as_cinco_decisoes_da_vitrine_verbatim.txt")
cands = []
with TR.open("r", encoding="utf-8") as f:
    for n, ln in enumerate(f, 1):
        if MARCA not in ln:
            continue
        try:
            o = json.loads(ln)
        except ValueError:
            continue
        m = o.get("message") if isinstance(o, dict) else None
        if isinstance(m, dict) and m.get("role") == "user":
            c = m.get("content")
            ts = [c] if isinstance(c, str) else [b.get("text", "") for b in (c or []) if isinstance(b, dict) and b.get("type") == "text"]
            cands += [(n, t) for t in ts if t.strip().startswith(MARCA)]
assert cands, "ratificação não achada no transcrito - PARAR"
n, t = sorted(cands, key=lambda x: len(x[1]))[0]
print("linha %d do transcrito, %d caracteres:\n%s" % (n, len(t), t))
if "--gravar" in sys.argv:
    b = t.encode("utf-8")
    with DST.open("xb") as fh:
        fh.write(b)
    print("gravado:", DST.name, "|", len(b), "B | sha256", hashlib.sha256(b).hexdigest())
