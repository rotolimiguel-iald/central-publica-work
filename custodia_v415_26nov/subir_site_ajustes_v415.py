# -*- coding: utf-8 -*-
"""A segunda subida do site da v415, depois do commit de ajustes (f17e9656) e da chave com a âncora do Zenodo (313b9b20), pelas funções da própria
G1: E16 (sitemap e manifesto), E17 (ensaio, o conjunto esperado), E18 (a subida) e E19 (o leitor de IA R1). Não passa pelo C3 (a cadeia de selo
está em obra pela gerência). Cada passo confere depois de aplicar; a primeira falha PARA. claude-site-custodia."""
import sys

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import motor, site  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

ORDEM = r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_25nov_quando_a_v415_chegar_atualize_tudo_comecando_pelo_repositorio_e_custodia_verbatim.txt"
ctx = motor.Ctx(c=Caminhos({}), versao="v415", data=None, sessao="site", ordem=ORDEM, coautor="Claude Opus 5.5 <noreply@anthropic.com>",
                rede=True, publicar=True, ensaio=False, aceitar_molde=False, saida=None, anterior=None, ator="claude-site-custodia",
                trabalho=r"C:\IALD\Central de Patentes\work\custodia_v415_26nov")
for nome, ap, conf, ja in (("E16", site._ap_e16, site._conf_e16, site._ja_e16), ("E17", site._ap_e17, None, site._ja_e17),
                           ("E18", site._ap_e18, None, site._ja_e18), ("E19", site._ap_e19, None, site._ja_e19)):
    r = ap(ctx)
    f = conf(ctx) if conf else []
    m = ja(ctx)
    print(nome, "aplicado:", str(r)[:260], "| conferência:", "ok" if not f else f, "| marca:", str(m)[:200])
    if f:
        sys.exit("PARAR em %s" % nome)
