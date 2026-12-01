# -*- coding: utf-8 -*-
"""Tira do cofre a cópia PARCIAL da cadeia de selo que o C3 de 26/11 11:41 deixou ao parar (11.750 arquivos, com os 11.314 dos testes do lançador
que a gerência depois tirou da cadeia), para o C3 de agora não deixar no cofre arquivo fora do próprio manifesto. Move (rename, mesmo volume),
nunca apaga, para work\\sobras_v415\\cofre_parcial_C3_1141\\, com um MANIFESTO (contagem, bytes, sha256 da lista). Podar ali é ato do LAR.
claude-site-custodia, 26/11/2026."""
import hashlib
import json
import os
from pathlib import Path

SRC = Path(r"C:\IALD\Central de Patentes\vault\originals_copy\um_unificado_v415\cadeia_de_selo_v415")
DST_DIR = Path(r"C:\IALD\Central de Patentes\work\sobras_v415\cofre_parcial_C3_1141")
DST = DST_DIR / "cadeia_de_selo_v415"
if not SRC.is_dir():
    raise SystemExit("PARAR: não há cópia parcial em " + str(SRC))
if DST.exists():
    raise SystemExit("PARAR: o destino já existe: " + str(DST))
arqs = sorted(p.relative_to(SRC).as_posix() for p in SRC.rglob("*") if p.is_file())
tot = sum((SRC / a).stat().st_size for a in arqs)
DST_DIR.mkdir(parents=True, exist_ok=True)
os.rename(SRC, DST)
assert DST.is_dir() and not SRC.exists()
depois = sorted(p.relative_to(DST).as_posix() for p in DST.rglob("*") if p.is_file())
assert depois == arqs, "a lista mudou no movimento"
man = {"o_que": ("a cópia parcial da cadeia de selo da v415 que o C3 de 26/11 11:41 deixou no cofre ao parar na guarda de ±50%; movida para cá antes "
                 "do C3 de novo, para o cofre não guardar arquivo fora do próprio manifesto. Nada foi apagado."),
       "de": str(SRC), "para": str(DST), "arquivos": len(arqs), "bytes": tot,
       "lista_sha256": hashlib.sha256("\n".join(arqs).encode("utf-8")).hexdigest(), "quem": "claude-site-custodia", "quando": "2026-11-26"}
(DST_DIR / "MANIFESTO_COFRE_PARCIAL_C3_1141.json").write_text(json.dumps(man, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("movidos", len(arqs), "arquivos,", tot, "B ->", DST)
