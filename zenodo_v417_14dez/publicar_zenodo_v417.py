# -*- coding: utf-8 -*-
r"""Commit e push do espelho com o registro do depósito Zenodo da v417 (molde: work\zenodo_v413_21nov\publicar_zenodo_v413.py).
O operador depositou a v417 em 2026-12-14 e avisou o DOI (verbatim em
work\cunhagens_13out\OPERADOR_14dez_segue_a_publicacao_do_zenodo_v417_doi_25188940_verbatim.txt).
Roda antes, com as funções da própria G1, as verificações do E09 e as pré-condições do E10 (nada fora do índice, nada sensível staged).
Os valores da mensagem são lidos: o DOI e a data do registro público guardado, as portas do REGISTRO_APLICADO_v417.json, os depósitos anteriores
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
V = "v417"
ORDEM = (r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_13dez_pode_fazer_o_commit_do_memory_e_rodar_os_passos_finais_assim_que_chegar_o_"
         r"selo_da_v417_atualizacao_total_verbatim.txt")
assert Path(ORDEM).is_file()
ctx = motor.Ctx(c=Caminhos({}), versao=V, data=None, sessao="site", ordem=ORDEM,
                coautor="Claude Fable 5.2 <noreply@anthropic.com>", rede=True, publicar=True, ensaio=False, aceitar_molde=False, saida=None,
                anterior=None, ator="claude-site-custodia", trabalho=None)
rec = json.loads((W / "API_RECORD_25188940.json").read_text(encoding="utf-8"))
reg = json.loads((W / "REGISTRO_APLICADO_v417.json").read_text(encoding="utf-8"))
doi, data = rec["doi"], rec["metadata"]["publication_date"]
assert reg["doi"] == doi and rec["metadata"]["version"] == V[1:]
dd, mm, aa = data[8:10], data[5:7], data[0:4]
cff = (TB / "CITATION.cff").read_text(encoding="utf-8")
assert re.search(r'^doi: "%s"$' % re.escape(doi), cff, re.M) and re.search(r'^version: "%s"$' % V, cff, re.M), "o CITATION.cff não cita o depósito da v417"
m1 = re.search(r'value: "(10\.5281/zenodo\.\d+)"\n    description: "the previous Zenodo version: (v\d+),', cff)
m2 = re.search(r'value: "(10\.5281/zenodo\.\d+)"\n    description: "an earlier Zenodo version: (v\d+),', cff)
assert m1 and m2, "as entradas dos depósitos anteriores não foram lidas do CITATION.cff"
pin16 = ctx.selo_nos["sha256"]["um.py"][:16]
assert ctx.selo_nos["um_version"] == V
# precisões da leitura da gerência c1 (14/12/2026): as duas portas num commit só (medido pelo emendar_portas_num_commit_so_v417.py) e a
# menção ao gerador do ESTADO, que é a única fonte que muda (as linhas são lidas do índice do git, não digitadas)
UNICO = reg["portas_no_commit"]
assert UNICO == reg["portas"]["PORTA.json"] and ("the two doors as of commit %s" % UNICO) in cff, "o CITATION.cff não traz a frase do commit único das portas"
_ns = subprocess.run(["git", "-C", str(TB), "diff", "--cached", "--numstat", "--", "tools/gerar_estado_atual.py"], capture_output=True, text=True).stdout.split()
assert len(_ns) == 3 and _ns[1] == "0" and int(_ns[0]) > 0, ("o gerador do ESTADO não está no índice como só acréscimo", _ns)
GER_MAIS = int(_ns[0])
print("E09:", str(espelho._ap_e09(ctx))[:300])
pre = espelho._pre_e10(ctx)
if pre:
    sys.exit("pré-condição do commit falhou: %s" % pre)
texto = (
    "zenodo(%s): o deposito citavel passa a ser a %s (%s)\n\n"
    "O operador depositou a %s no Zenodo em %s/%s/%s. Os %d arquivos do registro conferem por md5 com a API publica (lida e recalculada por script):\n"
    "%d com o Nos (um.py sha256 %s..., o selo, o selo ACOM, o core, os artigos PT/EN, a forma canonica, o manifesto, o pilar quantico, o diario da\n"
    "linhagem, o desenho e a arvore da prova) e 2 portas da pasta Um (absoluto) - Grande Atrator (as duas no commit %s, o do manifesto de\n"
    "conferencia da %s).\n"
    "CITATION.cff cita a %s (a %s, %s, vira a versao anterior; a %s passa a versao mais antiga); o resumo traz a escada\n"
    "e as declaracoes da %s, lidas do README e do PRIMORDIAL; nenhuma palavra nova.\n"
    "ESTADO_ATUAL (com a nota ao lado do paragrafo do status, que e do handoff e nao se mexe; a nota entra pelo gerador,\n"
    "tools/gerar_estado_atual.py, +%d linhas), portas, frente do README, read-brief, llms e as partes em secoes/ e em LEITURA/ regeradas por\n"
    "script; o LEDGER ganha a entrada datada, so acrescimo.\n"
    "Um deposito e arquivo, nao creditacao; o deposito nao move o gate.\n\n"
    "Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\n"
    % (V, V, doi, V, dd, mm, aa, reg["n_arquivos"], reg["do_nos"], pin16, UNICO, V,
       V, m1.group(2), m1.group(1), m2.group(2), V, GER_MAIS))
viol = textos.portao(texto, {pin16}, rotulo="commit")
assert not viol, viol
print(texto)
if not APLICAR:
    print("MODO SECO")
    sys.exit(0)
msg = W / "commit_espelho_zenodo_v417.txt"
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
