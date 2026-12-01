# -*- coding: utf-8 -*-
"""Regenera as superfícies do espelho na custódia da v416 pelas funções da própria G1 (molde: work\\zenodo_v415_26nov\\regerar_superficies_v415.py):
o _ja_e08 só confere pinos e números, e não vê a parte fixa do README mudada (a língua do leitor da v416 em p_igual_np.md) nem o teto novo
do README (decisão do operador de 01/12/2026, decisoes\\TETO_README_v416.json). Uso: regerar_superficies_v416.py [--e05].
Roda E08 (o laço portas ⇄ README ⇄ geradores, que termina em git add -A) e E09 (as verificações). Nenhum ato para fora. claude-site-custodia."""
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, motor  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

ORDEM = (r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_01dez_daqui_a_pouco_chegara_a_custodia_da_v416_atualizar_tudo_um_py_primeiro_"
         r"depois_o_site_zenodo_no_caminho_verbatim.txt")
ctx = motor.Ctx(c=Caminhos({}), versao="v416", data=None, sessao="site", ordem=ORDEM,
                coautor="Claude Fable 5.2 <noreply@anthropic.com>", rede=False, publicar=False, ensaio=False, aceitar_molde=False, saida=None,
                anterior=None, ator="claude-site-custodia", trabalho=None)
falhas = []
passos = ([("E05", espelho._ap_e05, espelho._conf_e05)] if "--e05" in sys.argv else []) + [("E08", espelho._ap_e08, espelho._conf_e08)]
for nome, ap, conf in passos:
    r = ap(ctx)
    f = conf(ctx) if conf else []
    print(nome, "aplicado:", str(r)[:200], "| conferência:", "ok" if not f else f)
    falhas += f
if not falhas:
    print("E09:", str(espelho._ap_e09(ctx))[:400])
sys.exit(1 if falhas else 0)
