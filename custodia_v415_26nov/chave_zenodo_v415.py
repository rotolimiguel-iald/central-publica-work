# -*- coding: utf-8 -*-
"""A chave de conferência da v415 com a âncora do Zenodo (26/11/2026, claude-site-custodia; achado e pedido da gerência c1): roda o E12B da G1,
que agora lê o DOI do CITATION.cff quando o depósito citado é desta versão e do mesmo pino do selo, regera, confere (E08, E09), faz o commit e o
push da chave. Depois confere HEAD = origin/main e lê a âncora do manifesto publicado."""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, motor  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

TB = Path(r"C:\IALD\Artigo\the_boundary")
ORDEM = r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_25nov_quando_a_v415_chegar_atualize_tudo_comecando_pelo_repositorio_e_custodia_verbatim.txt"
ctx = motor.Ctx(c=Caminhos({}), versao="v415", data=None, sessao="site", ordem=ORDEM, coautor="Claude Opus 5.5 <noreply@anthropic.com>",
                rede=True, publicar=True, ensaio=False, aceitar_molde=False, saida=None, anterior=None, ator="claude-site-custodia",
                trabalho=r"C:\IALD\Central de Patentes\work\custodia_v415_26nov")
print("E12B:", str(espelho._ap_e12b(ctx))[:400])


def git(*a):
    return subprocess.run(["git", "-C", str(TB), *a], capture_output=True).stdout.decode("utf-8").strip()


git("fetch", "-q", "origin")
print("HEAD", git("rev-parse", "--short=8", "HEAD"), "| origin/main", git("rev-parse", "--short=8", "origin/main"), "| pendentes:", len(git("status", "--porcelain").splitlines()))
m = json.loads(git("show", "HEAD:MANIFESTO_DE_CONFERENCIA_v415.json"))
print("chave publicada: doi", m.get("doi"), "| âncora", json.dumps(m.get("ancora"), ensure_ascii=False)[:300])
