# -*- coding: utf-8 -*-
"""Refaz o bloco da custódia no gerador do ESTADO_ATUAL (a nota ao lado da gerência c1, 26/11/2026) e regenera E05 → E08 → E09, pelas funções
da própria G1. O LEDGER não se mexe (o E04 vê a marca dele e pula). Também iguala a cópia da pedra genérica do runner à da G1 (S4).
Backup de bytes do estado de agora antes de tocar. Nenhum ato para fora. claude-site-custodia."""
import hashlib
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, motor  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

TB = Path(r"C:\IALD\Artigo\the_boundary")
CEN = Path(r"C:\IALD\Central de Patentes")
ORDEM = r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_25nov_quando_a_v415_chegar_atualize_tudo_comecando_pelo_repositorio_e_custodia_verbatim.txt"
TS = time.strftime("%Y%m%d_%H%M%S")


def gravar(p, dados):
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_bytes(dados)
    assert tmp.stat().st_size == len(dados)
    os.replace(tmp, p)


# a pedra: a cópia do runner igual à da G1
src = (CEN / "tools" / "custodia_g1" / "generico" / "custodia_generica.py").read_bytes()
dst = CEN / "fronteira_tgl" / "runner" / "custodia_generica.py"
(dst.with_name(dst.name + ".bak_" + TS + "_S4")).write_bytes(dst.read_bytes())
gravar(dst, src)
print("pedra: runner == G1:", dst.read_bytes() == src, hashlib.sha256(src).hexdigest()[:16])

g = TB / "tools" / "gerar_estado_atual.py"
bak = TB / "tools" / "gerar_estado_atual.py.bak_20261126_101003"
(g.with_name(g.name + ".bak_" + TS + "_antes_da_nota")).write_bytes(g.read_bytes())
gravar(g, bak.read_bytes())
print("gerar_estado_atual.py restaurado ao estado de antes do E04:", g.stat().st_size, "B")

ctx = motor.Ctx(c=Caminhos({}), versao="v415", data=None, sessao="site", ordem=ORDEM,
                coautor="Claude Opus 5.5 <noreply@anthropic.com>", rede=False, publicar=False, ensaio=False, aceitar_molde=False, saida=None,
                anterior=None, ator="claude-site-custodia", trabalho=r"C:\IALD\Central de Patentes\work\custodia_v415_26nov")
r = espelho._ap_e04(ctx)
f = espelho._conf_e04(ctx)
print("E04:", {k: v for k, v in r.items() if k in ("gerar_estado_atual", "LEDGER", "CITATION", "TEXTO_PUBLICO")}, "| conferência:", "ok" if not f else f)
if f:
    sys.exit(1)
falhas = []
for nome, ap, conf in (("E05", espelho._ap_e05, espelho._conf_e05), ("E08", espelho._ap_e08, espelho._conf_e08)):
    r = ap(ctx)
    f = conf(ctx) if conf else []
    print(nome, "aplicado:", str(r)[:200], "| conferência:", "ok" if not f else f)
    falhas += f
print("E09:", str(espelho._ap_e09(ctx))[:300])
sys.exit(1 if falhas else 0)
