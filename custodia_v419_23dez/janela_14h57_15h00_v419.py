# -*- coding: utf-8 -*-
r"""Procura, nas raízes de ORIGEM dos pares do espelho (as mesmas que espelho_pares.montar_pares lê), pastas e arquivos cuja data de escrita
caiu na janela entre as duas leituras do E03 (23/12/2026, 14h56 a 15h01). Apagar ou renomear um arquivo muda a data da pasta que o contém
(NTFS); criar ou editar muda a do arquivo. Só leitura (claude-site-custodia, pedido da gerência c1)."""
import argparse
import os
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
sys.path.insert(0, str(CEN / "tools"))
import custodiar  # noqa: E402
from custodia_g1 import espelho_pares as EP  # noqa: E402

a = argparse.Namespace(raiz=None, versao="v419", data=None, sessao="site da Central", ordem=None, coautor=None, rede=False, ensaio=False,
                       aceitar_molde=False, saida=None, anterior=None, ator="claude-site-custodia", trabalho=None)
ctx = custodiar._ctx(a)
c = ctx.c
INI = datetime(2026, 12, 23, 14, 56, 0).timestamp()
FIM = datetime(2026, 12, 23, 15, 1, 0).timestamp()

raizes = {"TUNEL": c.TUNEL, "NOS (topo)": c.NOS, "PILAR": c.NOS / "quantum_pillar", "CS v419": c.CS / "v419"}
for sub in EP.CACHE_PASTAS:
    raizes["CACHE " + "/".join(sub)] = c.CACHE_NOS.joinpath(*sub)
for origem, sub, _ in EP.PREREGISTROS:
    raizes["PREREGISTRO " + origem] = c.BU / "investigacao" / origem
for origem, sub, _ in EP.FASES:
    raizes["FASE " + origem] = c.BU / "investigacao" / origem
for pasta, nomes, sub in EP.CONGELADOS:
    raizes["ORDEM " + pasta] = c.CEN / pasta

achou = 0
for nome, r in raizes.items():
    if not r.is_dir():
        print("(sem pasta) %s: %s" % (nome, r))
        continue
    profundo = nome != "NOS (topo)"
    it = [r] + ([Path(dp) / d for dp, dns, _ in os.walk(r) for d in dns] if profundo else [])
    for d in it:
        try:
            m = d.stat().st_mtime
        except OSError:
            continue
        if INI <= m <= FIM:
            achou += 1
            print("PASTA  [%s] %s  %s" % (nome, d, datetime.fromtimestamp(m).strftime("%H:%M:%S")))
    arqs = (Path(dp) / f for dp, _, fs in os.walk(r) for f in fs) if profundo else (p for p in r.iterdir() if p.is_file())
    for p in arqs:
        try:
            m = p.stat().st_mtime
        except OSError:
            continue
        if INI <= m <= FIM:
            achou += 1
            print("ARQ    [%s] %s  %s" % (nome, p, datetime.fromtimestamp(m).strftime("%H:%M:%S")))
print("itens na janela:", achou)
