# -*- coding: utf-8 -*-
"""Commit e push do espelho com o registro do depósito Zenodo da v411 (molde: work\\zenodo_v409_08nov\\publicar_zenodo_v409.py, commit fdabff28).
O operador depositou a v411 em 2026-11-13 e avisou o DOI (verbatim sha16 392c8830fbfcb457). Roda antes, com as funções da própria G1, as
verificações do E09 e as pré-condições do E10 (nada fora do índice, nada sensível staged). Confere HEAD == origin/main depois do push.
Sem --aplicar: só mostra a mensagem e as pré-condições."""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, motor, textos  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

APLICAR = "--aplicar" in sys.argv
TB = Path(r"C:\IALD\Artigo\the_boundary")
W = Path(r"C:\IALD\Central de Patentes\work\zenodo_v411_13nov")
ctx = motor.Ctx(c=Caminhos({}), versao="v411", data=None, sessao="site",
                ordem=r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_12nov_quando_o_rito_rodar_por_completo_emita_o_handoff_para_a_sessao_irma_verbatim.txt",
                coautor="Claude <noreply@anthropic.com>", rede=True, publicar=True, ensaio=False, aceitar_molde=False, saida=None,
                anterior=None, ator="claude-site-custodia", trabalho=r"C:\IALD\Central de Patentes\work\custodia_v411_13nov")
print("E09:", espelho._ap_e09(ctx))
pre = espelho._pre_e10(ctx)
if pre:
    sys.exit("pré-condição do commit falhou: %s" % pre)
texto = (
    "zenodo(v411): o deposito citavel passa a ser a v411 (10.5281/zenodo.24196546)\n\n"
    "O operador depositou a v411 no Zenodo em 13/11/2026. Os 15 arquivos do registro conferem por md5 com a API publica (lida e recalculada por script):\n"
    "13 com o Nos (um.py sha256 1203b1f9202020d6..., o selo, o core, os artigos PT/EN, a forma canonica, o manifesto, o pilar quantico, o diario da\n"
    "linhagem, o desenho e a arvore da prova) e 2 portas da pasta Um (absoluto) - Grande Atrator (as duas no commit dc61e0c0, o da custodia da v411).\n"
    "CITATION.cff cita a v411 (a v409, 10.5281/zenodo.24053883, vira a versao anterior). No resumo do CITATION a frase que dava o passo dos 5 sigma\n"
    "como pendente (falsa desde a abertura de 12/11) sai, e entra o painel ratificado do README (marcador README_PAINEL_H0DN do handoff),\n"
    "transliterado para ASCII por mapa mecanico e conferido contra o registro selado; nenhuma palavra nova.\n"
    "ESTADO_ATUAL, portas, frente do README, read-brief, llms e as partes em secoes/ regeradas por script; o LEDGER ganha a entrada datada, so acrescimo.\n"
    "Um deposito e arquivo, nao creditacao; o gate nao se moveu.\n\n"
    "Co-Authored-By: Claude <noreply@anthropic.com>\n")
viol = textos.portao(texto, {"1203b1f9202020d6"}, rotulo="commit")
assert not viol, viol
print(texto)
if not APLICAR:
    print("MODO SECO")
    sys.exit(0)
msg = W / "commit_espelho_zenodo_v411.txt"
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
