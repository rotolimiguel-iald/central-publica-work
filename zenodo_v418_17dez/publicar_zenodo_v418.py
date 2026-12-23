# -*- coding: utf-8 -*-
r"""Commit e push do espelho com o registro do depósito Zenodo da v418 (molde: work\zenodo_v413_21nov\publicar_zenodo_v413.py).
O operador depositou a v418 em 2026-12-17 e avisou o DOI (verbatim em
work\cunhagens_13out\OPERADOR_17dez_pode_seguir_ate_o_fim_zenodo_publicado_v418_doi_25323286_verbatim.txt).
Roda antes, com as funções da própria G1, as verificações do E09 e as pré-condições do E10 (nada fora do índice, nada sensível staged).
Os valores da mensagem são lidos: o DOI e a data do registro público guardado, as portas do REGISTRO_APLICADO_v418.json, os depósitos anteriores
do CITATION.cff, o pino do selo. Confere HEAD == origin/main depois do push. Sem --aplicar: só mostra a mensagem e as pré-condições."""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, motor, textos  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

APLICAR = "--aplicar" in sys.argv
TB = Path(r"C:\IALD\Artigo\the_boundary")
W = Path(__file__).resolve().parent
V = "v418"
ORDEM = (r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_16dez_estamos_rodando_a_v418_assim_que_o_handoff_chegar_atualize_tudo_"
         r"curta_depois_completa_verbatim.txt")
assert Path(ORDEM).is_file()
ctx = motor.Ctx(c=Caminhos({}), versao=V, data=None, sessao="site", ordem=ORDEM,
                coautor="Claude Opus 5.5 <noreply@anthropic.com>", rede=True, publicar=True, ensaio=False, aceitar_molde=False, saida=None,
                anterior=None, ator="claude-site-custodia", trabalho=None)
rec = json.loads((W / "API_RECORD_25323286.json").read_text(encoding="utf-8"))
reg = json.loads((W / "REGISTRO_APLICADO_v418.json").read_text(encoding="utf-8"))
doi, data = rec["doi"], rec["metadata"]["publication_date"]
assert reg["doi"] == doi and rec["metadata"]["version"] == V[1:]
dd, mm, aa = data[8:10], data[5:7], data[0:4]
cff = (TB / "CITATION.cff").read_text(encoding="utf-8")
assert re.search(r'^doi: "%s"$' % re.escape(doi), cff, re.M) and re.search(r'^version: "%s"$' % V, cff, re.M), "o CITATION.cff não cita o depósito da v418"
m1 = re.search(r'value: "(10\.5281/zenodo\.\d+)"\n    description: "the previous Zenodo version: (v\d+),', cff)
m2 = re.search(r'value: "(10\.5281/zenodo\.\d+)"\n    description: "an earlier Zenodo version: (v\d+),', cff)
assert m1 and m2, "as entradas dos depósitos anteriores não foram lidas do CITATION.cff"
pin16 = ctx.selo_nos["sha256"]["um.py"][:16]
assert ctx.selo_nos["um_version"] == V
# precisões da leitura da gerência c1 (17/12/2026): as duas portas num commit só (medido pelo emendar_portas_num_commit_so_v418.py) e a
# menção ao gerador do ESTADO, que é a única fonte que muda (as linhas são lidas do índice do git, não digitadas)
UNICO = reg["portas_no_commit"]
assert UNICO == reg["portas"]["PORTA.json"] and ("the two doors as of commit %s" % UNICO) in cff, "o CITATION.cff não traz a frase do commit único das portas"
_ns = subprocess.run(["git", "-C", str(TB), "diff", "--cached", "--numstat", "--", "tools/gerar_estado_atual.py"], capture_output=True, text=True).stdout.split()
# AO LADO (17/12/2026, v418): além da nota (só acréscimo), a citação do depósito ganha «(Version NNN)» nas duas linhas que a escrevem
# (lição 11 da v417). Aceita-se exatamente isso: as linhas removidas são as duas da citação antiga; as adicionadas, as duas novas e a nota.
_dif = subprocess.run(["git", "-C", str(TB), "diff", "--cached", "-U0", "--", "tools/gerar_estado_atual.py"], capture_output=True, text=True,
                      encoding="utf-8").stdout.splitlines()
_menos = [x[1:] for x in _dif if x.startswith("-") and not x.startswith("---")]
_mais = [x[1:] for x in _dif if x.startswith("+") and not x.startswith("+++")]
assert len(_ns) == 3 and _ns[1] == str(len(_menos)) == "2", ("o gerador do ESTADO mudou além do esperado", _ns)
assert all("Um: Absoluto [Dataset]" in x for x in _menos), ("removida linha que não é a da citação antiga", _menos)
assert sum("Um: Absoluto (Version %s) [Dataset]" in x for x in _mais) == 2, ("as duas linhas da citação nova não estão no índice", _mais)
GER_MAIS = int(_ns[0]) - 2
print("E09:", str(espelho._ap_e09(ctx))[:300])
pre = espelho._pre_e10(ctx)
if pre:
    sys.exit("pré-condição do commit falhou: %s" % pre)
texto = (
    "zenodo(%s): o deposito citavel passa a ser a %s (%s)\n\n"
    "O operador depositou a %s no Zenodo em %s/%s/%s. Os %d arquivos do registro conferem por md5 com a API publica (lida e recalculada por script):\n"
    "%d com o Nos (um.py sha256 %s..., o selo, o selo ACOM, o core, os artigos PT/EN (o EN em texto; o PDF EN selado nao esta no registro), a forma canonica, o manifesto, o pilar quantico, o diario da\n"
    "linhagem, o desenho e a arvore da prova) e 2 portas da pasta Um (absoluto) - Grande Atrator (as duas no commit %s, o do manifesto de\n"
    "conferencia da %s).\n"
    "CITATION.cff cita a %s (a %s, %s, vira a versao anterior; a %s passa a versao mais antiga); o resumo traz a escada\n"
    "e as declaracoes da %s, lidas do README e do PRIMORDIAL; nenhuma palavra nova.\n"
    "ESTADO_ATUAL (com a nota ao lado do paragrafo do status, que e do handoff e nao se mexe; a nota entra pelo gerador,\n"
    "tools/gerar_estado_atual.py, +%d linhas; a citacao do deposito no ESTADO passa a trazer (Version NNN), duas linhas trocadas), portas, frente do README, read-brief, llms e as partes em secoes/ e em LEITURA/ regeradas por\n"
    "script; o LEDGER ganha a entrada datada, so acrescimo.\n"
    "Um deposito e arquivo, nao creditacao; o deposito nao move o gate.\n\n"
    "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"
    % (V, V, doi, V, dd, mm, aa, reg["n_arquivos"], reg["do_nos"], pin16, UNICO, V,
       V, m1.group(2), m1.group(1), m2.group(2), V, GER_MAIS))
viol = textos.portao(texto, {pin16}, rotulo="commit")
assert not viol, viol
print(texto)
if not APLICAR:
    print("MODO SECO")
    sys.exit(0)
msg = W / "commit_espelho_zenodo_v418.txt"
msg.write_text(texto, encoding="utf-8", newline="\n")


def git(*a, timeout=900):
    r = subprocess.run(["git", "-C", str(TB), *a], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    if r.returncode != 0:
        sys.exit("git %s falhou: %s" % (" ".join(a), (r.stderr or r.stdout)[-600:]))
    return r.stdout.strip()


git("commit", "-q", "-F", str(msg))
print("commit:", git("log", "-1", "--format=%h %s")[:140])
git("push", "origin", "main")
h, o = git("rev-parse", "HEAD"), git("rev-parse", "origin/main")
assert h == o, (h, o)
print("push ok: HEAD == origin/main", h[:8])
