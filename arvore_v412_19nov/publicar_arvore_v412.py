# -*- coding: utf-8 -*-
"""Commit e push do espelho com a árvore da prova reemitida para a v412 (molde: work\\zenodo_v412_19nov\\publicar_zenodo_v412.py).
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
W = Path(r"C:\IALD\Central de Patentes\work\arvore_v412_19nov")
ctx = motor.Ctx(c=Caminhos({}), versao="v412", data=None, sessao="site", ordem=None,
                coautor="Claude Opus 5.5 <noreply@anthropic.com>", rede=True, publicar=True, ensaio=False, aceitar_molde=False, saida=None,
                anterior=None, ator="claude-site-custodia", trabalho=r"C:\IALD\Central de Patentes\work\custodia_v412_19nov")
print("E09:", espelho._ap_e09(ctx))
pre = espelho._pre_e10(ctx)
if pre:
    sys.exit("pré-condição do commit falhou: %s" % pre)
texto = (
    "arvore(v412): a arvore da prova da QG reemitida para a v412 (o pos-rito nao a tinha regerado)\n\n"
    "A_PROVA_DA_QG_TGL_arvore.md (documento declarado, fora do hash do selo; o selo e o manifesto nao a citam) tinha subido na custodia da v412 ainda\n"
    "com o titulo da v411. A gerencia c1 a reemitiu com arvore_da_prova.py v412 a partir do selo e do kernel em disco (sha256 e6ea15e475eb2dff...);\n"
    "mudam 8 linhas, so o que a versao muda: o titulo, a data, o pino do um.py, os bytes, a escada 17786/17786, as 43468 declaracoes, as 1920 fontes\n"
    "formais e o \"lido do selo v412\"; os dois AUSENTE sao os mesmos da v411. O deposito do Zenodo da v412 (10.5281/zenodo.24367035) guarda a\n"
    "arvore anterior; uma versao nova no Zenodo e ato do operador. O LEDGER ganha a entrada ao lado (so acrescimo); portas, ESTADO_ATUAL e\n"
    "superficies regeradas por script. O selo nao mudou; o gate nao se moveu.\n\n"
    "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n")
viol = textos.portao(texto, {"3e741dcaa58ef2b8", "e6ea15e475eb2dff"}, rotulo="commit")
assert not viol, viol
print(texto)
if not APLICAR:
    print("MODO SECO")
    sys.exit(0)
msg = W / "commit_espelho_arvore_v412.txt"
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
