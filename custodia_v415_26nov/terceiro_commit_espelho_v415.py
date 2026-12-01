# -*- coding: utf-8 -*-
"""O TERCEIRO commit da custódia v415 no espelho (26/11/2026), pela ordem nova combinada com a gerência c1: ANTES do trecho final da Central.
(0) confere a árvore da prova corrigida no Nós (instalada pela gerência: sha256 83a03f79…), as decisões pinadas (a terceira nota e a errata do
    gate) e lê do HEAD do espelho os sha16 velhos da árvore, do LEDGER e do ESTADO;
(1) a árvore do Nós ao espelho (bytes conferidos; o espelho tem de estar na árvore velha antes);
(2) no LEDGER, logo depois do parágrafo da v415 publicado em 58ce0858 (que não se toca), o bloco AO LADO: as três notas (o Zenodo, o B(n), as
    bandeiras) e a errata do gate, cada uma em parágrafo próprio, com os textos das decisões (texto e sha256 conferidos);
(3) o bloco da v415 no gerador do ESTADO, refeito pelo molde (a terceira nota entra pelo bloco_gerar_estado);
(4) E05, E06, E08, E15 e E09, pelas funções da própria G1;
(5) a busca dos sha16 velhos no espelho (arquivos rastreados) e no site (textos de v3.0, fora .bak): qualquer resto PARA;
(6) só com --aplicar: as pré-condições do commit, o portão, o commit, o push, HEAD = origin/main, o pos_push e o raw dos três arquivos.
claude-site-custodia."""
import hashlib
import json
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, motor, site, textos, util  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

APLICAR = "--aplicar" in sys.argv
CEN = Path(r"C:\IALD\Central de Patentes")
TB = Path(r"C:\IALD\Artigo\the_boundary")
SITE = Path(r"C:\IALD\Site\tgl\v3.0")
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um") / "N\u00f3s"
W = CEN / "work" / "custodia_v415_26nov"
DEC = CEN / "work" / "custodia_G1" / "decisoes"
ARV_REL = "Um (absoluto) \u2014 Grande Atrator/A_PROVA_DA_QG_TGL_arvore.md"
ARV_NOVA = "83a03f795decf797765093eedf022aabafdd71eda480ce88b731c58e97245dd7"
ORDEM = r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_25nov_quando_a_v415_chegar_atualize_tudo_comecando_pelo_repositorio_e_custodia_verbatim.txt"
COAUTOR = "Claude Opus 5.5 <noreply@anthropic.com>"
ctx = motor.Ctx(c=Caminhos({}), versao="v415", data=None, sessao="site", ordem=ORDEM, coautor=COAUTOR, rede=False, publicar=False, ensaio=False,
                aceitar_molde=False, saida=None, anterior=None, ator="claude-site-custodia", trabalho=str(W))


def sha(b):
    return hashlib.sha256(b).hexdigest()


def git(*a, bytes_=False):
    r = subprocess.run(["git", "-c", "core.quotepath=off", "-C", str(TB), *a], capture_output=True)
    if bytes_:
        return r.returncode, r.stdout
    return r.returncode, r.stdout.decode("utf-8", "replace").strip(), r.stderr.decode("utf-8", "replace").strip()


def texto_decisao(nome):
    d = json.loads((DEC / nome).read_text(encoding="utf-8"))
    t = d.get("texto") or ""
    if d.get("versao") != "v415" or not t or sha(t.encode("utf-8")) != d.get("texto_sha256"):
        sys.exit("PARAR: a decisão %s não confere" % nome)
    return t


# (0)
arv_nos = (NOS / "A_PROVA_DA_QG_TGL_arvore.md").read_bytes()
if sha(arv_nos) != ARV_NOVA:
    sys.exit("PARAR: a árvore do Nós não é a corrigida (sha16 %s)" % sha(arv_nos)[:16])
velhos = {}
for rel in (ARV_REL, "LEDGER.md", "ESTADO_ATUAL.md"):
    rc, blob = git("show", "HEAD:" + rel, bytes_=True)
    assert rc == 0, rel
    velhos[rel] = sha(blob)[:16]
print("(0) árvore nova no Nós confere; sha16 velhos no HEAD:", velhos)
notas = [texto_decisao(n) for n in ("NOTA_AO_LADO_ESTADO_v415.json", "NOTA_AO_LADO_ESTADO_v415_02.json", "NOTA_AO_LADO_ESTADO_v415_03.json",
                                     "ERRATA_AO_LADO_LEDGER_v415.json")]

# (1) a árvore
pa = TB / ARV_REL
atual = pa.read_bytes()
if atual == arv_nos:
    print("(1) a árvore do espelho já é a nova")
else:
    if sha(atual)[:16] != velhos[ARV_REL]:
        sys.exit("PARAR: a árvore do espelho não é nem a velha nem a nova")
    tmp = pa.with_name(pa.name + ".tmp")
    tmp.write_bytes(arv_nos)
    assert tmp.read_bytes() == arv_nos
    tmp.replace(pa)
    print("(1) a árvore nova no espelho:", len(arv_nos), "B")

# (2) o LEDGER: o bloco ao lado, depois do parágrafo da v415
pl = TB / "LEDGER.md"
lb = pl.read_bytes()
eol = "\r\n" if b"\r\n" in lb else "\n"
lt = lb.decode("utf-8")
MARCA = "*The gate sentence (beside, 26/11/2026)*"
if MARCA in lt:
    print("(2) o LEDGER já tem o bloco ao lado")
else:
    i = lt.find("### The custody \u2014 v415 (COMPLETE round)")
    assert i >= 0 and lt.count("### The custody \u2014 v415 (COMPLETE round)") == 1, "seção da v415 não achada uma vez"
    j = lt.find("Verdicts read from the sealed core:", i)
    k = lt.find(eol, j)
    assert j > i and k > j and "The gate did not move by this custody." in lt[j:k], "parágrafo da v415 não achado"
    bloco = eol + eol + (eol + eol).join(n.replace("\n", eol) for n in notas)
    nt = lt[:k] + bloco + lt[k:]
    nb = nt.encode("utf-8")
    util.escrever_atomico(pl, nb, backup=True)
    assert pl.read_bytes() == nb
    print("(2) o LEDGER ganhou o bloco ao lado:", len(lb), "->", len(nb), "B")

# (3) o bloco da v415 no gerador do ESTADO (a terceira nota)
gea = TB / "tools" / "gerar_estado_atual.py"
fonte = util.ler_texto(gea).replace("\r\n", "\n")
ini = fonte.find("    # custódia v415 (")
anc = espelho._ESTADO_ANCORA.search(fonte)
assert ini >= 0 and anc and anc.start() > ini, "bloco da v415 ou âncora não achados"
T = textos.construir(ctx)
assert not T.violacoes, T.violacoes
novo_bloco = espelho.bloco_gerar_estado(ctx, T, fonte[:ini] + fonte[anc.start():])
assert novo_bloco.find("The B(n) of v415 (beside") < novo_bloco.find("The gate flags (beside"), "a terceira nota não entrou depois da segunda"
nova_fonte = fonte[:ini] + novo_bloco + fonte[anc.start():]
eol2 = b"\r\n" if b"\r\n" in gea.read_bytes() else b"\n"
dados = nova_fonte.replace("\n", eol2.decode()).encode("utf-8")
if dados != gea.read_bytes():
    util.escrever_atomico(gea, dados, backup=True)
    util.py_compile_bytes(dados, "gerar_estado_atual.py")
    print("(3) bloco da v415 refeito no gerador do ESTADO:", len(dados), "B")
else:
    print("(3) o gerador do ESTADO já tinha o bloco")

# (4) regenerar
falhas = []
for nome, ap, conf in (("E05", espelho._ap_e05, espelho._conf_e05), ("E06", espelho._ap_e06, None), ("E08", espelho._ap_e08, espelho._conf_e08),
                       ("E15", site._ap_e15, site._conf_e15)):
    r = ap(ctx)
    f = conf(ctx) if conf else []
    print("(4)", nome, "aplicado:", str(r)[:200], "| conferência:", "ok" if not f else f)
    falhas += f
print("(4) E09:", str(espelho._ap_e09(ctx))[:300])
if falhas:
    sys.exit("PARAR: conferência falhou")
est = (TB / "ESTADO_ATUAL.md").read_text(encoding="utf-8")
assert est.count("The gate flags (beside, 26/11/2026)") == 1, "a terceira nota não entrou uma vez no ESTADO"

# (5) os sha16 velhos não podem ficar citados
restos = []
rc, lista, _ = git("ls-files")
for rel in lista.splitlines():
    p = TB / rel
    if p.suffix.lower() not in (".md", ".json", ".txt", ".html", ".cff", ".xml", ".py") or not p.is_file():
        continue
    t = p.read_text(encoding="utf-8", errors="replace")
    for alvo, h in velhos.items():
        if h in t:
            restos.append("espelho:%s cita %s (%s)" % (rel, h, alvo))
for p in SITE.rglob("*"):
    if p.is_file() and p.suffix.lower() in (".md", ".txt", ".html", ".json", ".xml") and ".bak" not in p.name:
        t = p.read_text(encoding="utf-8", errors="replace")
        for alvo, h in velhos.items():
            if h in t:
                restos.append("site:%s cita %s (%s)" % (p.relative_to(SITE).as_posix(), h, alvo))
if restos:
    print("(5) RESTOS de sha16 velho:")
    for x in restos[:30]:
        print("     ", x)
    sys.exit("PARAR: sha16 velho ainda citado")
print("(5) nenhum sha16 velho da árvore, do LEDGER ou do ESTADO citado no espelho nem no site")

# (6) o commit
pre = espelho._pre_e10(ctx)
if pre:
    sys.exit("PARAR: pré-condição do commit: %s" % pre)
msg = ("custodia(v415): a arvore da prova corrigida, o LEDGER e o ESTADO com as notas e a errata ao lado\n\n"
       "Terceiro commit da custodia da v415, combinado com a gerencia c1 e feito antes do trecho final da Central:\n"
       "- a arvore da prova corrigida pela gerencia c1 (adendo 02 do handoff), instalada no Nos com os bytes da candidata: ela traz o veredito dos "
       "quatro degraus ao lado do gate e o degrau da prova final, e a linha da v415 diz o que o core diz;\n"
       "- no LEDGER, ao lado do paragrafo da v415 (que fica como estava), as tres notas (o deposito no Zenodo, o B(n) da Bancada, as 18 bandeiras "
       "calculadas) e a errata do gate, com a leitura em vigor: o gate alcancou o degrau da prova final pelos dois caminhos que o programa calcula; o "
       "degrau existe por decisao do operador de 24/11/2026, e os quatro degraus ficam ao lado, sem mudanca; e validade, nao creditacao;\n"
       "- no ESTADO_ATUAL, a terceira nota ao lado (as 18 bandeiras).\n"
       "As mensagens de commit ja empurradas que traziam a leitura antiga do gate (58ce0858, f17e9656) nao se corrigem; a errata do LEDGER fica no lugar "
       "delas. Portas, ESTADO e o corpo do site regerados por script; E09 ok; nenhum sha16 velho citado.\n\n"
       "Validade, nao creditacao.\n\nCo-Authored-By: %s\n" % COAUTOR)
v = textos.portao(msg, set(textos.conhecidos_da_rodada(ctx)) | set(velhos.values()), rotulo="commit:terceiro")
assert not v, v
pm = W / "commit_espelho_terceiro_v415.txt"
pm.write_bytes(msg.encode("utf-8"))
rc, staged, _ = git("diff", "--cached", "--name-only")
print("(6) pré-condições ok; staged:", len(staged.splitlines()), "arquivos; não PORTA.json:", [x for x in staged.splitlines() if not x.endswith("PORTA.json")])
if not APLICAR:
    print("MODO SECO: sem commit (use --aplicar)")
    sys.exit(0)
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
print("(6) commit e push:", h, "| origin/main:", o, "| pendentes:", len(st.splitlines()))
if not (h == o and not st):
    sys.exit("PARAR: HEAD diferente de origin/main ou árvore suja")
base = "https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/"
ruins = []
for rel in (ARV_REL, "LEDGER.md", "ESTADO_ATUAL.md"):
    alvo = sha((TB / rel).read_bytes())
    ok = False
    for _i in range(8):
        try:
            with urllib.request.urlopen(urllib.request.Request(base + urllib.parse.quote(rel), headers={"User-Agent": "iald-custodia"}), timeout=30) as r:
                ok = sha(r.read()) == alvo
        except Exception as e:  # noqa: BLE001
            print("   raw falhou:", rel, repr(e)[:100])
        if ok:
            break
        time.sleep(30)
    print("(6) raw", rel, "confere" if ok else "NÃO CONFERE (o CDN pode estar velho)")
    if not ok:
        ruins.append(rel)
sys.exit(1 if ruins else 0)
