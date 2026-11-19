# -*- coding: utf-8 -*-
"""Sonda só de leitura (13/11/2026): para cada trecho VELHO candidato, em que chaves do estatuto_tres_apoios.ler() ele aparece (e quantas
vezes) e quantas vezes aparece em cada superfície publicada. Nada é gravado."""
import sys
from pathlib import Path

TB = Path(r"C:\IALD\Artigo\the_boundary")
V = Path(r"C:\IALD\Site\tgl\v3.0")
sys.path.insert(0, str(TB / "tools"))
import estatuto_tres_apoios as est  # noqa: E402

E = est.ler(TB)
CHAVE = {
    "linha_pt": "o que a natureza decide não se prova: o fator decisivo aberto é β_TGL na natureza a 5σ",
    "cartao_en": "what nature decides is not proved",
    "regua_curta_en": "what nature decides is not proved",
    "tabela_v2": "**current: the Unique Word Test** (V2)",
    "tabela_atual": ", not reached (4.44 < 5)",
    "tabela_v1": "Phase 9’s frozen verdict reads",
    "p2_cauda": " Pinning Phase 9’s readers by sha256 lifts its `INCONCLUSIVE_SYSTEMATICS`, but under its V1 it would still not discriminate (z_disc 4.28 < 5).",
}
for nome, velho in CHAVE.items():
    onde = {k: v.count(velho) for k, v in E.items() if isinstance(v, str) and velho in v}
    print("%-14s %s" % (nome, onde))
SUP = {
    TB / "read-brief.md": ["What nature decides is not proved: P2 — β_TGL in nature at ≥ 5σ — is the decisive open factor. From ESTADO_ATUAL «What is NOT proved»",
                           "o que a natureza decide não se prova — o fator decisivo aberto é β_TGL na natureza a 5σ",
                           "> Nature: z_disc = 4.44 (calibrated; one-sided p 4.4e-06), below the 5σ accreditation step, which was not reached (4.44 < 5); z_δ = -1.48, NOT_FALSIFIED_POWERED."],
    V / "llms.txt": ["a leitura corrente da natureza (z_disc com o p e a linha dos 5 sigma) e a V1\n  historica separada",
                     "O fator decisivo aberto e beta_TGL na natureza a 5 sigma."],
    V / "llms-full.txt": ["O elo pendente, dito: beta_TGL na natureza a 5 sigma."],
    V / "index.md": ["**O elo pendente, dito:** `β_TGL` na natureza a 5σ. Enquanto não houver, **não se credita**"],
    TB / "llms.txt": ["o fator decisivo aberto e' beta_TGL na natureza a 5 sigma"],
    V / "index.html": ["what nature decides is not proved (NOT_FALSIFIED ≠ CONFIRMED)"],
    TB / "ESTADO_ATUAL.md": ["What is NOT proved · o que NÃO está provado"],
}
for p, velhos in SUP.items():
    t = p.read_bytes().decode("utf-8").replace("\r\n", "\n")
    for velho in velhos:
        print("%-28s %d x  %r" % (p.name if p.parent != V else "site/" + p.name, t.count(velho), velho[:70]))
print("chaves str do estatuto:", sum(isinstance(v, str) for v in E.values()), "| não-str:", sorted(k for k, v in E.items() if not isinstance(v, str))[:30])
