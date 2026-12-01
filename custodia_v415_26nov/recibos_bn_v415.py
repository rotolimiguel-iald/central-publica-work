# -*- coding: utf-8 -*-
"""O SEGUNDO commit da custódia v415 no espelho: os recibos do B(n) da Bancada (B21 -> B22), a pedido da gerência c1
(work\\cadeia_de_selo\\v415\\HANDOFF_v415_ADENDO_01_BN_B22.md, sha16 79a645a7bec3ce92; o de acordo com este commit é o item 1 dele).
(0) confere o adendo e lê dele, por script, os quatro arquivos com o sha256 e o texto da nota ao lado;
(1) copia os três recibos e o pino para «Um (absoluto) — Grande Atrator»\\recibos_bancada_v415\\ (bytes conferidos; nunca sobrescreve);
(2) grava decisoes\\NOTA_AO_LADO_ESTADO_v415_02.json (o texto da gerência, verbatim, lido do adendo);
(3) refaz o bloco da v415 no gerador do ESTADO (as notas ao lado entram pelo bloco_gerar_estado);
(4) E05, E06 (varredura de sensíveis, git add -A, portas), E08 (ponto fixo), E15 e E09, pelas funções da própria G1;
(5) as pré-condições do commit (E10) e o portão de texto da mensagem;
(6) só com --aplicar: commit e push, e HEAD = origin/main;
(7) só com --aplicar: o raw do GitHub serve os quatro arquivos com o sha256 do adendo.
Sem --aplicar, para depois de (5) e nada vai ao ar. claude-site-custodia, 26/11/2026."""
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
W = CEN / "work" / "custodia_v415_26nov"
CAD = CEN / "work" / "cadeia_de_selo" / "v415"
AD = CAD / "HANDOFF_v415_ADENDO_01_BN_B22.md"
DEST_REL = "Um (absoluto) \u2014 Grande Atrator/recibos_bancada_v415"
DEST = TB / DEST_REL
DEC = CEN / "work" / "custodia_G1" / "decisoes" / "NOTA_AO_LADO_ESTADO_v415_02.json"
ORDEM = r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_25nov_quando_a_v415_chegar_atualize_tudo_comecando_pelo_repositorio_e_custodia_verbatim.txt"
COAUTOR = "Claude Opus 5.5 <noreply@anthropic.com>"
ctx = motor.Ctx(c=Caminhos({}), versao="v415", data=None, sessao="site", ordem=ORDEM, coautor=COAUTOR, rede=False, publicar=False, ensaio=False,
                aceitar_molde=False, saida=None, anterior=None, ator="claude-site-custodia", trabalho=str(W))


def sha(b):
    return hashlib.sha256(b).hexdigest()


def git(*a):
    r = subprocess.run(["git", "-c", "core.quotepath=off", "-C", str(TB), *a], capture_output=True)
    return r.returncode, r.stdout.decode("utf-8", "replace").strip(), r.stderr.decode("utf-8", "replace").strip()


def gravar_novo(p, b):
    """Grava só se não existir; se existir, só aceita bytes idênticos."""
    if p.exists():
        if p.read_bytes() != b:
            sys.exit("PARAR: já existe com bytes diferentes: %s" % p)
        return "já estava, idêntico"
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_bytes(b)
    if tmp.read_bytes() != b:
        sys.exit("PARAR: o temporário não confere: %s" % tmp)
    tmp.replace(p)
    if p.read_bytes() != b:
        sys.exit("PARAR: o arquivo gravado não confere: %s" % p)
    return "gravado"


# (0) o adendo, por script
ab = AD.read_bytes()
if not sha(ab).startswith("79a645a7bec3ce92"):
    sys.exit("PARAR: o adendo não é o que a gerência mandou (sha16 %s)" % sha(ab)[:16])
at = ab.decode("utf-8")
linhas = re.findall(r"^\|\s*(aplicação|parada|religamento|pino conjunto)\s*\|\s*`([^`]+)`\s*\|\s*`([0-9a-f]{64})`\s*\|", at, re.M)
if [x[0] for x in linhas] != ["aplicação", "parada", "religamento", "pino conjunto"]:
    sys.exit("PARAR: a tabela dos recibos do adendo não tem as quatro linhas esperadas: %s" % linhas)
notas = re.findall(r"^(> \*The B\(n\) of v415 \(beside, 26/11/2026\)\*:[^\r\n]+)", at, re.M)
if len(notas) != 1:
    sys.exit("PARAR: a nota ao lado não está uma vez no adendo")
texto_nota = notas[0]
print("(0) adendo conferido; 4 arquivos e a nota lidos dele")

# (1) os quatro arquivos no espelho
copiados = []
for papel, rel, pino in linhas:
    src = CAD / rel.replace("\\", "/")
    b = src.read_bytes()
    if sha(b) != pino:
        sys.exit("PARAR: %s (%s) não tem o sha256 do adendo" % (papel, src))
    est = gravar_novo(DEST / src.name, b)
    copiados.append((papel, src.name, pino, len(b)))
    print("(1)", papel, src.name, len(b), "B", pino[:16], "|", est)

# (2) a decisão da nota ao lado
dec = {"schema": "iald.custodia.nota_ao_lado_estado/v1", "versao": "v415", "quando": "2026-11-26",
       "de": ("gerência c1 (sessão central-de-patentes-53), %s (sha16 %s), item 2: «Texto da gerência, sem voltar a mim»"
              % (AD.name, sha(ab)[:16])),
       "onde": "ESTADO_ATUAL.md, logo abaixo da nota do depósito (decisoes\\NOTA_AO_LADO_ESTADO_v415.json), ao lado do parágrafo do status do handoff",
       "por_que": ("o parágrafo do status foi escrito no handoff, com o B(n) dispensado; a Bancada passou à v415 em 26/11/2026, depois desta custódia "
                   "(B21-v413-GPU3 -> B22-v415-20261126-R1), e os três recibos entram em recibos_bancada_v415/ no segundo commit da custódia"),
       "texto": texto_nota, "texto_sha256": sha(texto_nota.encode("utf-8"))}
print("(2) decisão:", gravar_novo(DEC, (json.dumps(dec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")), DEC.name)

# (3) o bloco da v415 no gerador do ESTADO, refeito pelo molde (com as notas ao lado)
gea = TB / "tools" / "gerar_estado_atual.py"
fonte = util.ler_texto(gea).replace("\r\n", "\n")
ini = fonte.find("    # custódia v415 (")
anc = espelho._ESTADO_ANCORA.search(fonte)
assert ini >= 0 and anc and anc.start() > ini, "bloco da v415 ou âncora não achados"
T = textos.construir(ctx)
assert not T.violacoes, T.violacoes
novo_bloco = espelho.bloco_gerar_estado(ctx, T, fonte[:ini] + fonte[anc.start():])
i1, i2 = novo_bloco.find("The Zenodo deposit (beside, 26/11/2026)"), novo_bloco.find("The B(n) of v415 (beside, 26/11/2026)")
assert 0 <= i1 < i2, "as duas notas ao lado não estão no bloco, na ordem"
nova_fonte = fonte[:ini] + novo_bloco + fonte[anc.start():]
eol = b"\r\n" if b"\r\n" in gea.read_bytes() else b"\n"
dados = nova_fonte.replace("\n", eol.decode()).encode("utf-8")
if dados != gea.read_bytes():
    util.escrever_atomico(gea, dados, backup=True)
    util.py_compile_bytes(dados, "gerar_estado_atual.py")
    print("(3) bloco da v415 refeito no gerador do ESTADO:", len(dados), "B")
else:
    print("(3) o gerador do ESTADO já tinha o bloco")

# (4) regenerar pelas funções da G1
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
assert est.count(texto_nota) == 1 and est.find("The Zenodo deposit (beside, 26/11/2026)") < est.find(texto_nota), "a nota não entrou uma vez, abaixo da do depósito"
m16 = site._ja_e16(ctx)
print("(4) o site depois do E15 (marca do E16):", m16.estado, "-", m16.detalhe[:200])

# (5) pré-condições do commit e a mensagem
pre = espelho._pre_e10(ctx)
if pre:
    sys.exit("PARAR: pré-condição do commit: %s" % pre)
lista = "\n".join("- %s: %s (%d bytes, sha256 %s)" % (p, n, t, s[:16]) for p, n, s, t in copiados)
msg = ("custodia(v415): os recibos do B(n) da Bancada (B21 -> B22) em recibos_bancada_v415 e a nota ao lado no ESTADO\n\n"
       "Segundo commit da custodia da v415, a pedido da gerencia c1 (work/cadeia_de_selo/v415/HANDOFF_v415_ADENDO_01_BN_B22.md, sha16 %s): a "
       "Bancada passou a v415 em 26/11/2026, depois da custodia (B21-v413-GPU3 -> B22-v415-20261126-R1), e os tres recibos e o pino conjunto entram em "
       "recibos_bancada_v415/, com os bytes e o sha256 do adendo:\n%s\n\n"
       "O ESTADO_ATUAL ganha a nota ao lado do paragrafo do status, logo abaixo da nota do deposito (texto da gerencia). Portas, ESTADO e o corpo do "
       "site regerados por script; E09 ok.\n\n"
       "O B(n) confere identidade; nao decide nada da teoria, do selo nem do gate. Validade, nao creditacao.\n\nCo-Authored-By: %s\n"
       % (sha(ab)[:16], lista, COAUTOR))
conhecidos = set(textos.conhecidos_da_rodada(ctx)) | {sha(ab)[:16]} | {s[:16] for _p, _n, s, _t in copiados}   # calculados aqui, dos bytes
v = textos.portao(msg, conhecidos, rotulo="commit:recibos_bn")
assert not v, v
pm = W / "commit_espelho_recibos_bn_v415.txt"
pm.write_bytes(msg.encode("utf-8"))
rc, staged, _ = git("diff", "--cached", "--name-only")
print("(5) pré-condições ok; staged:", len(staged.splitlines()), "arquivos")
for x in staged.splitlines():
    print("     ", x)
if not APLICAR:
    print("MODO SECO: sem commit (use --aplicar)")
    sys.exit(0)

# (6) commit e push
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

# (7) o raw serve os quatro arquivos
base = "https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/"
ruins = []
for papel, nome, pino, _t in copiados:
    url = base + urllib.parse.quote(DEST_REL + "/" + nome)
    ok = False
    for _i in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "iald-custodia"}), timeout=30) as r:
                ok = sha(r.read()) == pino
        except Exception as e:  # noqa: BLE001
            print("   (7) leitura falhou:", nome, repr(e)[:120])
        if ok:
            break
        time.sleep(20)
    print("(7) raw", nome, "sha256 confere" if ok else "NÃO CONFERE")
    if not ok:
        ruins.append(nome)
sys.exit(1 if ruins else 0)
