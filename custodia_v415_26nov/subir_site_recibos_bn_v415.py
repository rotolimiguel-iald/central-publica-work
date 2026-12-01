# -*- coding: utf-8 -*-
"""A terceira subida do site da v415, depois do SEGUNDO commit da custódia no espelho (1adc5b54: os recibos do B(n) da Bancada, B21 -> B22, e a
nota ao lado no ESTADO; HANDOFF_v415_ADENDO_01_BN_B22.md da gerência c1), pelas funções da própria G1: E12 (o raw serve o que o selo descreve),
E15 refeito depois do commit (o corpo do site com as contagens novas), E16 (sitemap e manifesto), E17 (ensaio, o conjunto esperado), E18 (a
subida) e E19 (o leitor de IA R1). Cada passo confere depois de aplicar; a primeira falha PARA. claude-site-custodia, 26/11/2026."""
import sys

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, motor, site  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

ORDEM = r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_25nov_quando_a_v415_chegar_atualize_tudo_comecando_pelo_repositorio_e_custodia_verbatim.txt"
ctx = motor.Ctx(c=Caminhos({}), versao="v415", data=None, sessao="site", ordem=ORDEM, coautor="Claude Opus 5.5 <noreply@anthropic.com>",
                rede=True, publicar=True, ensaio=False, aceitar_molde=False, saida=None, anterior=None, ator="claude-site-custodia",
                trabalho=r"C:\IALD\Central de Patentes\work\custodia_v415_26nov")
# AO LADO (26/11/2026 ~13h45): o E12 saiu da lista. O pos_push.py deu INCONCLUSIVO, sem divergência: a API do GitHub respondeu 403 (rate limit)
# para os 19 artefatos e o raw serve o esperado em todos. Guardei o log em work\custodia_v415_26nov\E12_pos_push_INCONCLUSIVO_api_rate_limit_1adc5b54.log
# e confirmei a chegada do commit pelo git (ls-remote main = 1adc5b54). O E12 se refaz quando a API voltar; a subida do site não depende dela.
for nome, ap, conf, ja in (("E15", site._ap_e15, site._conf_e15, site._ja_e15),
                           ("E16", site._ap_e16, site._conf_e16, site._ja_e16), ("E17", site._ap_e17, None, site._ja_e17),
                           ("E18", site._ap_e18, None, site._ja_e18), ("E19", site._ap_e19, None, site._ja_e19)):
    r = ap(ctx)
    f = conf(ctx) if conf else []
    ctx.limpar()
    m = ja(ctx)
    print(nome, "aplicado:", str(r)[:260], "| conferência:", "ok" if not f else f, "| marca:", m.estado, "-", m.detalhe[:200])
    if f or m.estado not in ("APLICADO", "SUPERADO", "SUPERADO_REL"):
        sys.exit("PARAR em %s" % nome)
