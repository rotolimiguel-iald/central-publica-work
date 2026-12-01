# -*- coding: utf-8 -*-
"""O commit de AJUSTES da v415, depois da publicação, a pedido da gerência c1 (26/11/2026): o ponteiro dos quatro degraus no banner do README, a
régua do PORTA.md da raiz com o degrau da prova final, a nota ao lado do item 3 da errata do ESTADO, a ordem de leitura do ESTADO em ordem crescente
e o motivo da fatia 04 com a versão. Pelas funções da própria G1: (1) remenda o bloco da v415 no gerador do ESTADO com o bloco novo (as duas notas
ao lado); (2) E05, E08, E15 e E09; (3) as pré-condições do commit (E10); (4) commit e push, e HEAD = origin/main. Sem --aplicar: só até (3).
claude-site-custodia."""
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, motor, site, textos, util  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

APLICAR = "--aplicar" in sys.argv
TB = Path(r"C:\IALD\Artigo\the_boundary")
W = Path(r"C:\IALD\Central de Patentes\work\custodia_v415_26nov")
ORDEM = r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_25nov_quando_a_v415_chegar_atualize_tudo_comecando_pelo_repositorio_e_custodia_verbatim.txt"
COAUTOR = "Claude Opus 5.5 <noreply@anthropic.com>"
ctx = motor.Ctx(c=Caminhos({}), versao="v415", data=None, sessao="site", ordem=ORDEM, coautor=COAUTOR, rede=False, publicar=False, ensaio=False,
                aceitar_molde=False, saida=None, anterior=None, ator="claude-site-custodia", trabalho=str(W))


def git(*a):
    r = subprocess.run(["git", "-C", str(TB), *a], capture_output=True)
    return r.returncode, r.stdout.decode("utf-8", "replace").strip(), r.stderr.decode("utf-8", "replace").strip()


# (1) o bloco da v415 no gerador do ESTADO, refeito pelo molde (com as notas ao lado das decisões)
gea = TB / "tools" / "gerar_estado_atual.py"
fonte = util.ler_texto(gea).replace("\r\n", "\n")
ini = fonte.find("    # custódia v415 (")
anc = espelho._ESTADO_ANCORA.search(fonte)
assert ini >= 0 and anc and anc.start() > ini, "bloco da v415 ou âncora não achados"
T = textos.construir(ctx)
assert not T.violacoes, T.violacoes
novo_bloco = espelho.bloco_gerar_estado(ctx, T, fonte[:ini] + fonte[anc.start():])
assert "Beside item 3 of the errata above" in novo_bloco and "The Zenodo deposit (beside, 26/11/2026)" in novo_bloco
nova_fonte = fonte[:ini] + novo_bloco + fonte[anc.start():]
eol = b"\r\n" if b"\r\n" in gea.read_bytes() else b"\n"
dados = nova_fonte.replace("\n", eol.decode()).encode("utf-8")
util.escrever_atomico(gea, dados, backup=True)
util.py_compile_bytes(dados, "gerar_estado_atual.py")
print("(1) bloco da v415 refeito no gerador do ESTADO:", len(dados), "B")

# (2) regenerar
falhas = []
for nome, ap, conf in (("E05", espelho._ap_e05, espelho._conf_e05), ("E08", espelho._ap_e08, espelho._conf_e08), ("E15", site._ap_e15, site._conf_e15)):
    r = ap(ctx)
    f = conf(ctx) if conf else []
    print("(2)", nome, "aplicado:", str(r)[:180], "| conferência:", "ok" if not f else f)
    falhas += f
print("(2) E09:", str(espelho._ap_e09(ctx))[:300])
if falhas:
    sys.exit("PARAR: conferência falhou")

# (3) pré-condições do commit
pre = espelho._pre_e10(ctx)
if pre:
    sys.exit("PARAR: pré-condição do commit: %s" % pre)
msg = ("ajustes(v415): o pedido da gerencia c1 depois da publicacao - o ponteiro dos quatro degraus no banner do README, a regua do PORTA.md com o "
       "degrau da prova final, a nota ao lado do item 3 da errata, a ordem de leitura crescente e a fatia 04 com a versao do motivo\n\n"
       "O banner do README ganha o ponteiro da gerencia (four degrees unchanged, beside (row 10)). A regua do PORTA.md da raiz troca a frase que "
       "envelheceu com o degrau da prova final pelo texto da gerencia, composto do bloco TEXTO_PUBLICO_README_PT_GATE_v415 do handoff. O ESTADO_ATUAL "
       "ganha a nota ao lado do item 3 da errata (a raiz TGLExt.lean, que importa os modulos novos, muda em toda versao que acrescenta modulos; texto da "
       "gerencia), e a ordem de leitura passa a ser a que a frase diz (menor primeiro). A fatia 04 diz «na v356 o gate nao se moveu». Portas, README, "
       "secoes, ESTADO e o corpo do site regerados por script; E09 ok.\n\nValidade, nao creditacao; o gate so se moveu pelo degrau da prova final, por "
       "decisao do operador.\n\nCo-Authored-By: %s\n" % COAUTOR)
v = textos.portao(msg, textos.conhecidos_da_rodada(ctx), rotulo="commit:ajustes")
assert not v, v
pm = W / "commit_espelho_ajustes_v415.txt"
pm.write_bytes(msg.encode("utf-8"))
rc, staged, _ = git("diff", "--cached", "--name-only")
print("(3) pré-condições ok; staged:", len(staged.splitlines()), "arquivos")
if not APLICAR:
    print("MODO SECO: sem commit (use --aplicar)")
    sys.exit(0)

# (4) commit e push
rc, out, err = git("commit", "-q", "-F", str(pm))
if rc != 0:
    sys.exit("PARAR: commit falhou: %s" % err[-500:])
rc, out, err = git("push", "-q", "origin", "HEAD:main")
if rc != 0:
    sys.exit("PARAR: push falhou: %s" % err[-500:])
git("fetch", "-q", "origin")
_, h, _ = git("rev-parse", "--short=8", "HEAD")
_, o, _ = git("rev-parse", "--short=8", "origin/main")
_, st, _ = git("status", "--porcelain")
print("(4) commit e push:", h, "| origin/main:", o, "| pendentes:", len(st.splitlines()))
sys.exit(0 if h == o and not st else 1)
