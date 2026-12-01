# -*- coding: utf-8 -*-
"""A subida da edição web v415 da Interface do Um (site\\um, HEAD b9a8048, revisada pela gerência c1) e da aba «Interface Um.py» na barra do
index.html (ordem do operador de 26/11), pelas funções da própria G1: E16 (sitemap e manifesto), E17 (ensaio: o conjunto esperado; um/ só sai
da conta se for byte a byte a edição web ou a chave oficial da versão; a guarda privada roda sobre um/), E18 (a subida, com a guarda de novo)
e E19 (o leitor de IA R1). Cada passo confere depois de aplicar; a primeira falha PARA. claude-site-custodia, 26/11/2026."""
import sys

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import motor, site  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

ORDEM = r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_26nov_ja_mandei_a_bancada_e_o_app_para_o_codex_a_interface_pronta_vai_a_irma_o_site_tera_aba_interface_um_py_verbatim.txt"
ctx = motor.Ctx(c=Caminhos({}), versao="v415", data=None, sessao="site", ordem=ORDEM, coautor="Claude Opus 5.5 <noreply@anthropic.com>",
                rede=True, publicar=True, ensaio=False, aceitar_molde=False, saida=None, anterior=None, ator="claude-site-custodia",
                trabalho=r"C:\IALD\Central de Patentes\work\custodia_v415_26nov")
for nome, ap, conf, ja in (("E16", site._ap_e16, site._conf_e16, site._ja_e16), ("E17", site._ap_e17, None, site._ja_e17),
                           ("E18", site._ap_e18, None, site._ja_e18), ("E19", site._ap_e19, None, site._ja_e19)):
    r = ap(ctx)
    f = conf(ctx) if conf else []
    ctx.limpar()
    m = ja(ctx)
    print(nome, "aplicado:", str(r)[:300], "| conferência:", "ok" if not f else f, "| marca:", m.estado, "-", m.detalhe[:220])
    if f or m.estado not in ("APLICADO", "SUPERADO", "SUPERADO_REL"):
        sys.exit("PARAR em %s" % nome)
