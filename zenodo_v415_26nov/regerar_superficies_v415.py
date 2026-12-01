# -*- coding: utf-8 -*-
"""Regenera as superfícies do espelho na custódia da v415 pelas funções da própria G1 (molde: work\\zenodo_v413_21nov\\regerar_superficies_v413.py):
o _ja_e08 só confere pinos e números, e não vê geradores mudados (as duas correções da gerência c1 de 26/11) nem o registro do depósito Zenodo
no CITATION.cff e no LEDGER.md. Uso: regerar_superficies_v415.py [--e05] — com --e05 regenera também o ESTADO_ATUAL (E05) antes do laço.
Roda E08 (o laço portas ⇄ README ⇄ geradores, que termina em git add -A) e E09 (as verificações). O E13–E15 do site ficam para a rodada
--publicar (o site ainda não subiu a v415). Nenhum ato para fora. claude-site-custodia."""
import sys

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, motor  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

ORDEM = r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_25nov_quando_a_v415_chegar_atualize_tudo_comecando_pelo_repositorio_e_custodia_verbatim.txt"
ctx = motor.Ctx(c=Caminhos({}), versao="v415", data=None, sessao="site", ordem=ORDEM,
                coautor="Claude Opus 5.5 <noreply@anthropic.com>", rede=False, publicar=False, ensaio=False, aceitar_molde=False, saida=None,
                anterior=None, ator="claude-site-custodia", trabalho=r"C:\IALD\Central de Patentes\work\custodia_v415_texto_26nov")
falhas = []
passos = ([("E05", espelho._ap_e05, espelho._conf_e05)] if "--e05" in sys.argv else []) + [("E08", espelho._ap_e08, espelho._conf_e08)]
for nome, ap, conf in passos:
    r = ap(ctx)
    f = conf(ctx) if conf else []
    print(nome, "aplicado:", str(r)[:200], "| conferência:", "ok" if not f else f)
    falhas += f
print("E09:", str(espelho._ap_e09(ctx))[:300])
sys.exit(1 if falhas else 0)
