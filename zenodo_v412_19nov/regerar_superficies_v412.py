# -*- coding: utf-8 -*-
"""Regenera as superfícies do espelho e do site depois do registro do depósito Zenodo da v412 (CITATION.cff e LEDGER.md mudaram): ESTADO_ATUAL
(E05), o laço portas <-> README <-> geradores (E08), o corpo/gêmeo Markdown do site (E15) e as verificações (E09), pelas funções da própria G1
e com o mesmo contexto do custodiar.py (ordem padrão, a mesma da custódia v412). Molde: work\\zenodo_v411_13nov\\regerar_superficies_v411.py
(o E13 e o E14 ficam de fora: o selo não mudou). Nenhum ato para fora."""
import sys

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, motor, site  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

ctx = motor.Ctx(c=Caminhos({}), versao="v412", data=None, sessao="site", ordem=None,
                coautor="Claude Opus 5.5 <noreply@anthropic.com>", rede=False, publicar=False, ensaio=False, aceitar_molde=False, saida=None,
                anterior=None, ator="claude-site-custodia", trabalho=r"C:\IALD\Central de Patentes\work\custodia_v412_19nov")
falhas = []
for nome, ap, conf in (("E05", espelho._ap_e05, espelho._conf_e05), ("E08", espelho._ap_e08, espelho._conf_e08), ("E15", site._ap_e15, site._conf_e15)):
    r = ap(ctx)
    f = conf(ctx) if conf else []
    print(nome, "aplicado:", str(r)[:170], "| conferência:", "ok" if not f else f)
    falhas += f
print("E09:", espelho._ap_e09(ctx))
sys.exit(1 if falhas else 0)
