# -*- coding: utf-8 -*-
"""(r4, 26/11/2026 ~17h30: só o C7, depois do runner r4 e da pedra r4, que a varredura dirigida pediu e a gerência c1 ratificou; a camada e os
dispositivos não mudaram.) Refaz o C7 (o runner, duas execuções) e o C9..C12 (os 16 dispositivos, os 16 FINAL, o ledger) da v415, depois dos consertos que a verificação
independente pediu e a gerência c1 ratificou (o runner v78 e a camada v415 do módulo comum mudaram). As marcas de «já aplicado» desses passos
olham só a existência do resultado, então G1 não os refaria sozinha: chamam-se os aplicadores e as conferências da própria G1, na ordem, e a
primeira falha PARA. Cada aplicador grava o seu recibo. claude-site-custodia, 26/11/2026."""
import sys
import time

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import central, motor  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

ORDEM = r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_25nov_quando_a_v415_chegar_atualize_tudo_comecando_pelo_repositorio_e_custodia_verbatim.txt"
ctx = motor.Ctx(c=Caminhos({}), versao="v415", data=None, sessao="site", ordem=ORDEM, coautor="Claude Opus 5.5 <noreply@anthropic.com>",
                rede=False, publicar=False, ensaio=False, aceitar_molde=False, saida=None, anterior=None, ator="claude-site-custodia",
                trabalho=r"C:\IALD\Central de Patentes\work\custodia_v415_26nov")
for nome in ("c7",):
    ap = getattr(central, "_ap_" + nome)
    conf = getattr(central, "_conf_" + nome, None)
    ja = getattr(central, "_ja_" + nome)
    t0 = time.time()
    r = ap(ctx)
    f = conf(ctx) if conf else []
    ctx.limpar()
    m = ja(ctx)
    print(nome.upper(), "aplicado em %.0fs:" % (time.time() - t0), str(r)[:300], "| conferência:", "ok" if not f else f, "| marca:", m.estado, "-", m.detalhe[:200], flush=True)
    if f or not m.satisfeita:
        sys.exit("PARAR em %s" % nome.upper())
print("C7 refeito (r4)")
