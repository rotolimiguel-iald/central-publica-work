# -*- coding: utf-8 -*-
"""Commit e push do espelho com a errata da vitrine de 13/11/2026 (molde: work\\zenodo_v411_13nov\\publicar_zenodo_v411.py, commit f770aab8).
Ordem e ratificação do operador de 13/11 (verbatims sha16 334a33537f6fc30e, 9e637085557d08a8 e 648c74720e526d7f); de acordo e travas da
gerência c1; verificador distinto com veredito em auditoria\\VEREDITO_VERIFICADOR_VITRINE_13nov.md. Roda antes, com as funções da própria G1,
as verificações do E09, as conferências do E05 e do E08 (com a guarda do elo) e as pré-condições do E10 (nada fora do índice, nada sensível
staged); confere o teste da errata. Confere HEAD == origin/main depois do push. Sem --aplicar: só mostra a mensagem e as pré-condições."""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, h0dn, motor, textos  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

APLICAR = "--aplicar" in sys.argv
TB = Path(r"C:\IALD\Artigo\the_boundary")
W = Path(r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov")
ctx = motor.Ctx(c=Caminhos({}), versao="v411", data=None, sessao="site",
                ordem=str(W / "OPERADOR_13nov_a_vitrine_defende_o_resultado_com_evidencia_verbatim.txt"),
                coautor="Claude <noreply@anthropic.com>", rede=True, publicar=True, ensaio=False, aceitar_molde=False, saida=None,
                anterior=None, ator="claude-site-custodia", trabalho=str(W))
ver = W / "auditoria" / "VEREDITO_VERIFICADOR_VITRINE_13nov.md"
if not ver.is_file():
    sys.exit("sem o veredito do verificador distinto (%s): não se publica" % ver.name)
l1 = ver.read_text(encoding="utf-8").strip().splitlines()[0]
print("verificador:", l1)
if "REPROVADO" in l1.upper():
    sys.exit("o verificador reprovou: não se publica")
# as correções dos achados foram aplicadas DEPOIS do veredito: um segundo verificador distinto conferiu só o delta
ver_d = W / "auditoria" / "VEREDITO_VERIFICADOR_VITRINE_13nov_DELTA.md"
if not ver_d.is_file():
    sys.exit("sem o veredito do delta (%s): não se publica" % ver_d.name)
l2 = ver_d.read_text(encoding="utf-8").strip().splitlines()[0]
print("verificador do delta:", l2)
if "REPROVADO" in l2.upper():
    sys.exit("o verificador do delta reprovou: não se publica")
print("E09:", espelho._ap_e09(ctx))
conf = espelho._conf_e05(ctx) + espelho._conf_e08(ctx)
if conf:
    sys.exit("conferência do E05/E08 falhou: %s" % conf)
g = h0dn.guarda_do_elo(h0dn.superficies_de_texto(TB))
if g:
    sys.exit("a guarda do elo achou: %s" % g)
r = subprocess.run([sys.executable, "-B", "-X", "utf8", str(W / "testar_vitrine_13nov.py")], capture_output=True, text=True, encoding="utf-8", errors="replace")
print("teste da errata:", r.stdout.strip().splitlines()[-1])
if r.returncode != 0:
    sys.exit("o teste da errata falhou")
pre = espelho._pre_e10(ctx)
if pre:
    sys.exit("pré-condição do commit falhou: %s" % pre)
texto = (
    "vitrine(v411): a vitrine diz o resultado no termo do autor, com as duas linhas (errata ao lado da custodia)\n\n"
    "Por ordem e ratificacao do autor de 13/11/2026 (os textos e a tabela de origem deles estao pinados por sha256 na Central). Nenhum numero mudou;\n"
    "o selo, o kernel e o gate nao se moveram. Todo texto novo e' bloco ratificado ou composicao de oracoes ratificadas, conferida por verificador distinto.\n"
    "- README: o painel do resultado do teste H0DN x BG1 (EN e PT), a linha do estatuto, o fecho dos tres apoios e a linha dos ritos; o registro da\n"
    "  Fase 9 V2 vai, sem mudar letra, para junto da tabela dos ritos; o bloco do nucleo foi revisto e o texto anterior fica inteiro no LEDGER.md;\n"
    "- ESTADO_ATUAL: a secao do teste (o que foi testado, a ordem dos atos, a emenda as claras, as linhas de estresse) antes das sete ressalvas;\n"
    "  o titulo da secao que abrigava o resultado; a linha 2 da tabela dos tres apoios;\n"
    "- read-brief, llms.txt, as oito partes em secoes/, CITATION.cff, REGISTRO_FASE9_V2.md: a frase do elo fechado no lugar do fator aberto, o\n"
    "  resultado com as duas linhas e o caminho para as sete ressalvas;\n"
    "- tools: estatuto_h0dn.json v2 e o gancho v2 nos tres geradores (trocas por chave e por superficie, fail-closed).\n"
    "O LEDGER ganha a entrada datada, so acrescimo. A creditacao nao e' nossa: e' da academia.\n\n"
    "Co-Authored-By: Claude <noreply@anthropic.com>\n")
viol = textos.portao(texto, {"1203b1f9202020d6"}, rotulo="commit")
assert not viol, viol
print(texto)
if not APLICAR:
    print("MODO SECO")
    sys.exit(0)
msg = W / "commit_espelho_vitrine_v411.txt"
msg.write_text(texto, encoding="utf-8")


def git(*a, timeout=900):
    r_ = subprocess.run(["git", "-C", str(TB), *a], capture_output=True, text=True, timeout=timeout)
    if r_.returncode != 0:
        sys.exit("git %s falhou: %s" % (" ".join(a), (r_.stderr or r_.stdout)[-600:]))
    return r_.stdout.strip()


git("commit", "-q", "-F", str(msg))
print("commit:", git("log", "-1", "--format=%h %s")[:140])
git("push", "origin", "main")
h, o = git("rev-parse", "HEAD"), git("rev-parse", "origin/main")
assert h == o, (h, o)
print("push ok: HEAD == origin/main", h[:8])
