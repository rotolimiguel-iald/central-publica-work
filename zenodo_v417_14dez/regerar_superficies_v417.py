# -*- coding: utf-8 -*-
r"""Regenera as superfícies do espelho e do site depois do registro do depósito Zenodo da v417 (CITATION.cff e LEDGER.md mudaram; a nota ao
lado entrou no gerador do ESTADO): ESTADO_ATUAL (E05), o laço portas ⇄ README ⇄ geradores (E08), os dados do selo e o index do site (E13, E14),
o corpo e o gêmeo Markdown do site (E15) e as verificações (E09), pelas funções da própria G1 e com o mesmo contexto do custodiar.py.
Molde: work\zenodo_v413_21nov\regerar_superficies_v413.py (lá o E14 ficava de fora; aqui roda, porque o index do site cita o depósito e
quem carimba esses links é o aplicar_selo.py). O E13 fica de fora, medido em 14/12/2026: o atualizar_dados_selo_site.py troca os números da
versão que o site diz pelos da nova e exige o backup da versão que o site diz; com o site já na v417, ele pede a pasta de backup da própria
v417 (BK, um_v417_<pino>), que só nasce na custódia seguinte, e para (rc 1). Não há número do selo a trocar no rito do Zenodo. Com --site,
só o E14, o E15 e o E09 (quando o E05 e o E08 já rodaram nesta mesma preparação). Nenhum ato para fora: sem commit, sem push, sem subida.
claude-site-custodia, 14/12/2026."""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, motor, site  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

ORDEM = (r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_13dez_pode_fazer_o_commit_do_memory_e_rodar_os_passos_finais_assim_que_chegar_o_"
         r"selo_da_v417_atualizacao_total_verbatim.txt")
assert Path(ORDEM).is_file()
if (Path(r"C:\IALD\Central de Patentes\work\custodia_G1\runs") / "v417.lock").exists():
    sys.exit("PARAR: há trava de custódia da v417: uma custódia está em curso")
ctx = motor.Ctx(c=Caminhos({}), versao="v417", data=None, sessao="site", ordem=ORDEM,
                coautor="Claude Fable 5.2 <noreply@anthropic.com>", rede=False, publicar=False, ensaio=False, aceitar_molde=False, saida=None,
                anterior=None, ator="claude-site-custodia", trabalho=None)
falhas = []
ESPELHO = [("E05", espelho._ap_e05, espelho._conf_e05), ("E08", espelho._ap_e08, espelho._conf_e08)]
SITE = [("E14", site._ap_e14, None), ("E15", site._ap_e15, site._conf_e15)]
for nome, ap, conf in (SITE if "--site" in sys.argv else ESPELHO + SITE):
    r = ap(ctx)
    f = conf(ctx) if conf else []
    print(nome, "aplicado:", str(r)[:220], "| conferência:", "ok" if not f else f)
    falhas += f
    if f:
        break
if not falhas:
    print("E09:", str(espelho._ap_e09(ctx))[:400])
sys.exit(1 if falhas else 0)
