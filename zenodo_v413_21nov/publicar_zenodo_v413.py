# -*- coding: utf-8 -*-
"""Commit e push do espelho com o registro do depósito Zenodo da v413 (molde: work\\zenodo_v412_19nov\\publicar_zenodo_v412.py).
O operador depositou a v413 em 2026-11-21 e avisou o DOI (verbatim em work\\zenodo_v413_21nov\\OPERADOR_21nov_publicado_no_zenodo_atualize_tudo_v413_verbatim.txt).
Roda antes, com as funções da própria G1, as verificações do E09 e as pré-condições do E10 (nada fora do índice, nada sensível staged).
Confere HEAD == origin/main depois do push. Sem --aplicar: só mostra a mensagem e as pré-condições."""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, motor, textos  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

APLICAR = "--aplicar" in sys.argv
TB = Path(r"C:\IALD\Artigo\the_boundary")
W = Path(r"C:\IALD\Central de Patentes\work\zenodo_v413_21nov")
ctx = motor.Ctx(c=Caminhos({}), versao="v413", data=None, sessao="site", ordem=None,
                coautor="Claude Opus 5.5 <noreply@anthropic.com>", rede=True, publicar=True, ensaio=False, aceitar_molde=False, saida=None,
                anterior=None, ator="claude-site-custodia", trabalho=r"C:\IALD\Central de Patentes\work\custodia_v413_preparo_20nov")
print("E09:", espelho._ap_e09(ctx))
pre = espelho._pre_e10(ctx)
if pre:
    sys.exit("pré-condição do commit falhou: %s" % pre)
texto = (
    "zenodo(v413): o deposito citavel passa a ser a v413 (10.5281/zenodo.24417552)\n\n"
    "O operador depositou a v413 no Zenodo em 21/11/2026. Os 15 arquivos do registro conferem por md5 com a API publica (lida e recalculada por script):\n"
    "13 com o Nos (um.py sha256 c2e67bf2657a063e..., o selo, o core, os artigos PT/EN, a forma canonica, o manifesto, o pilar quantico, o diario da\n"
    "linhagem, o desenho e a arvore da prova) e 2 portas da pasta Um (absoluto) - Grande Atrator (as duas no commit ca295d55, o da custodia da v413).\n"
    "CITATION.cff cita a v413 (a v412, 10.5281/zenodo.24367035, vira a versao anterior; a v411 passa a versao mais antiga); o resumo traz a escada\n"
    "e as declaracoes da v413, lidas do README e do PRIMORDIAL; nenhuma palavra nova.\n"
    "ESTADO_ATUAL, portas, frente do README, read-brief, llms e as partes em secoes/ regeradas por script; o LEDGER ganha a entrada datada, so acrescimo.\n"
    "Um deposito e arquivo, nao creditacao; o gate nao se moveu.\n\n"
    "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n")
viol = textos.portao(texto, {"c2e67bf2657a063e"}, rotulo="commit")
assert not viol, viol
print(texto)
if not APLICAR:
    print("MODO SECO")
    sys.exit(0)
msg = W / "commit_espelho_zenodo_v413.txt"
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
