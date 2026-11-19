# -*- coding: utf-8 -*-
"""Regenera as superfícies do espelho e do site depois do registro do depósito Zenodo da v411 (CITATION.cff e LEDGER.md mudaram): ESTADO_ATUAL
(E05), o laço portas <-> README <-> geradores (E08), o corpo/gêmeo Markdown do site (E15) e as verificações (E09), pelas funções da própria G1
e com o mesmo contexto do custodiar.py. Molde: work\\zenodo_v409_08nov\\regerar_superficies.py e regerar_superficies_2.py (o E13 e o E14 ficam de
fora: o selo não mudou). A marca desses passos só olha números citados, por isso dizem «já aplicado» com a fonte mudada. Nenhum ato para fora."""
import sys

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, motor, site  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

ctx = motor.Ctx(c=Caminhos({}), versao="v411", data=None, sessao="site",
                ordem=r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_12nov_quando_o_rito_rodar_por_completo_emita_o_handoff_para_a_sessao_irma_verbatim.txt",
                coautor="Claude <noreply@anthropic.com>", rede=False, publicar=False, ensaio=False, aceitar_molde=False, saida=None,
                anterior=None, ator="claude-site-custodia", trabalho=r"C:\IALD\Central de Patentes\work\custodia_v411_13nov")
falhas = []
for nome, ap, conf in (("E05", espelho._ap_e05, espelho._conf_e05), ("E08", espelho._ap_e08, espelho._conf_e08), ("E15", site._ap_e15, site._conf_e15)):
    r = ap(ctx)
    f = conf(ctx) if conf else []
    print(nome, "aplicado:", str(r)[:170], "| conferência:", "ok" if not f else f)
    falhas += f
print("E09:", espelho._ap_e09(ctx))
sys.exit(1 if falhas else 0)
