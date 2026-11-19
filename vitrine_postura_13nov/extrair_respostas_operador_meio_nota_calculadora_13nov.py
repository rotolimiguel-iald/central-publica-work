# -*- coding: utf-8 -*-
"""Extrai do transcrito desta sessão, por script (nunca redigitado), a resposta do operador de 13/11/2026 às quatro decisões que ficaram com
ele depois da publicação da vitrine: (1) escrever o ½ no box do site, com a leitura dele sobre o nome do campo (cunhagem); (2) sim à nota ao
lado no bloco da v411 do ESTADO_ATUAL; (3) a frase da calculadora; (4) o Zenodo (não entendeu o que mudaria) e o orquestrador de volta.
Arquivo novo ('xb'); imprime bytes e sha256. Não toca o transcrito. 13/11/2026, claude-site-custodia."""
import hashlib, json, sys
from pathlib import Path

TR = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\f50b1d05-8292-4283-87ca-6534734053b5.jsonl")
MARCA = "1) concordo com sua sugestao. quanto ao nome do campo"
DST = Path(r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov\OPERADOR_13nov_concordo_com_o_meio_o_campo_e_dual_sim_a_nota_a_calculadora_e_o_zenodo_verbatim.txt")
cands = []
with TR.open("r", encoding="utf-8") as f:
    for n, ln in enumerate(f, 1):
        if MARCA not in ln:
            continue
        try:
            o = json.loads(ln)
        except ValueError:
            continue
        if isinstance(o, dict) and o.get("type") == "queue-operation" and isinstance(o.get("content"), str) and o["content"].strip().startswith(MARCA):
            cands.append((n, o["content"]))
            continue
        m = o.get("message") if isinstance(o, dict) else None
        if isinstance(m, dict) and m.get("role") == "user":
            c = m.get("content")
            ts = [c] if isinstance(c, str) else [b.get("text", "") for b in (c or []) if isinstance(b, dict) and b.get("type") == "text"]
            cands += [(n, t) for t in ts if t.strip().startswith(MARCA)]
assert cands, "a resposta não foi achada no transcrito como fala do usuário - PARAR"
n, t = sorted(cands, key=lambda x: len(x[1]))[0]
print("linha %d do transcrito, %d caracteres:\n%s" % (n, len(t), t))
if "--gravar" in sys.argv:
    b = t.encode("utf-8")
    with DST.open("xb") as fh:
        fh.write(b)
    print("gravado:", DST.name, "|", len(b), "B | sha256", hashlib.sha256(b).hexdigest())
