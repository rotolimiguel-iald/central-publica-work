# -*- coding: utf-8 -*-
"""Publica no the_boundary a correção do L02 feita pela gerência c1 em 21/11/2026 (tools/gerar_estado_atual.py, _reordenar_pagina, e o
ESTADO_ATUAL.md regerado; rota seq 2223). claude-site-custodia: o commit e o push do the_boundary são da custódia.
Antes: E08 (laço portas <-> README <-> geradores do site) e E15 (corpo do site) pelas funções da G1, E09 (portas e guarda do selo) e as
pré-condições do E10; confere que o ESTADO_ATUAL.md revisado (sha256 da rota 2223) não mudou. Sem --aplicar, só mostra."""
import hashlib
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, motor, site, textos  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

APLICAR = "--aplicar" in sys.argv
TB = Path(r"C:\IALD\Artigo\the_boundary")
W = Path(r"C:\IALD\Central de Patentes\work\custodia_v413_preparo_20nov")
ESTADO_REVISADO = "7a42594068c5ab98e8a946e781a3d262d6bc42a5f2566ed0274163e5bb53380a"
GERADOR_REVISADO = "f3f4c529c9345ede93a74087f6e65262160ab36a10702f20c8edd734be5a252e"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


assert sha(TB / "ESTADO_ATUAL.md") == ESTADO_REVISADO, "o ESTADO_ATUAL.md não é o revisado"
assert sha(TB / "tools" / "gerar_estado_atual.py") == GERADOR_REVISADO, "o gerador não é o revisado"
ctx = motor.Ctx(c=Caminhos({}), versao="v413", data=None, sessao="site", ordem=None,
                coautor="Claude Opus 5.5 <noreply@anthropic.com>", rede=APLICAR, publicar=APLICAR, ensaio=False, aceitar_molde=False, saida=None,
                anterior=None, ator="claude-site-custodia", trabalho=str(W))
falhas = []
for nome, ap, conf in (("E08", espelho._ap_e08, espelho._conf_e08), ("E15", site._ap_e15, site._conf_e15)):
    r = ap(ctx)
    f = conf(ctx) if conf else []
    print(nome, "aplicado:", str(r)[:170], "| conferência:", "ok" if not f else f)
    falhas += f
if falhas:
    sys.exit("conferência falhou: %s" % falhas)
print("E09:", espelho._ap_e09(ctx))
assert sha(TB / "ESTADO_ATUAL.md") == ESTADO_REVISADO, "o laço mudou o ESTADO_ATUAL.md revisado: PARAR"
pre = espelho._pre_e10(ctx)
if pre:
    sys.exit("pré-condição do commit falhou: %s" % pre)
st = subprocess.run(["git", "-C", str(TB), "diff", "--cached", "--stat"], capture_output=True, text=True).stdout.strip().splitlines()
print("no índice:", st[-1] if st else "(nada)")
texto = (
    "estado_atual: a ordem de leitura no topo e a linhagem das custodias no fim (L02)\n\n"
    "A correcao e da gerencia c1 (21/11/2026; Mapa de Rotas seq 2223, que a registra como ordem do operador; a fala nao esta em bytes).\n"
    "tools/gerar_estado_atual.py ganha _reordenar_pagina: o cabecalho; Reading order (caractere 816, antes perto de 330 mil); Direct doors\n"
    "e Reproduce it; o estado na ordem relativa de antes; no fim, a secao nova The lineage of the seals and custodies, com os blocos do\n"
    "arco e de cada custodia intactos e na mesma ordem; a frase de fecho. A funcao recusa gravar se cortar ou duplicar linha.\n"
    "Conferido pela custodia contra o HEAD, como multiconjunto de linhas: sai 1 (above vira below) e entram 3, mais linhas em branco.\n"
    "Portas, README e o corpo do site regerados por script (E08, E15); E09: portas sem erro e guarda do selo ok. O selo nao mudou.\n\n"
    "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n")
viol = textos.portao(texto, {"c2e67bf2657a063e"}, rotulo="commit")
assert not viol, viol
print(texto)
if not APLICAR:
    print("MODO SECO")
    sys.exit(0)
msg = W / "commit_espelho_l02_v413.txt"
msg.write_text(texto, encoding="utf-8")


def git(*a, timeout=900):
    r = subprocess.run(["git", "-C", str(TB), *a], capture_output=True, text=True, timeout=timeout)
    if r.returncode != 0:
        sys.exit("git %s falhou: %s" % (" ".join(a), (r.stderr or r.stdout)[-600:]))
    return r.stdout.strip()


git("commit", "-q", "-F", str(msg))
print("commit:", git("log", "-1", "--format=%h %s")[:140])
git("push", "origin", "main")
h, o = git("rev-parse", "HEAD"), git("rev-parse", "origin/main")
assert h == o, (h, o)
print("push ok: HEAD == origin/main", h[:8])
