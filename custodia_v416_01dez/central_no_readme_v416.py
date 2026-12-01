# -*- coding: utf-8 -*-
"""A Central no README do espelho (01/12/2026, claude-site-custodia; ordem do operador por bytes: work\\cunhagens_13out\\
OPERADOR_01dez_eu_quero_claro_no_readme_tambem_a_central_a_tgl_nao_e_so_teoria_e_aplicacao_pratica_verbatim.txt).
O README do the_boundary ganha a seção «The Central», logo depois dos três artigos: o que a Central é, onde está (o modo interativo no
site, o um.acom, os três repositórios, o PATENTES.md) e o convite ao teste em regime source-available. As frases vêm do README PUBLICADO
do central-publica (seções de abertura, «O vínculo patentário» e «Direitos»), em inglês e com a linha em português; nenhum número que
envelheça (contagem de arquivos, hash do um.acom) entra. As URLs são lidas dos remotos dos três repositórios e conferidas por HTTP.
Pelas funções da própria G1: (1) grava a parte readme_partes\\central.md e põe {{parte:central}} no molde; (2) E08, E15 e E09; (3) as
pré-condições do commit; (4) com --aplicar: commit e push, e HEAD = origin/main. Sem --aplicar: até (3), sem commit."""
import hashlib
import subprocess
import sys
import urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, motor, site, textos, util  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

APLICAR = "--aplicar" in sys.argv
TB = Path(r"C:\IALD\Artigo\the_boundary")
PUB = Path(r"C:\IALD\Central_publica")
W = Path(__file__).resolve().parent
ORDEM = (r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_01dez_daqui_a_pouco_chegara_a_custodia_da_v416_atualizar_tudo_um_py_primeiro_"
         r"depois_o_site_zenodo_no_caminho_verbatim.txt")
FALA = Path(r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_01dez_eu_quero_claro_no_readme_tambem_a_central_a_tgl_nao_e_so_teoria_e_"
            r"aplicacao_pratica_verbatim.txt")
assert FALA.is_file(), "a fala do operador não está gravada"
COAUTOR = "Claude Fable 5.2 <noreply@anthropic.com>"
ctx = motor.Ctx(c=Caminhos({}), versao="v416", data=None, sessao="site", ordem=ORDEM, coautor=COAUTOR, rede=False, publicar=False, ensaio=False,
                aceitar_molde=False, saida=None, anterior=None, ator="claude-site-custodia", trabalho=str(W))


def git(repo, *a):
    r = subprocess.run(["git", "--no-optional-locks", "-C", str(repo), *a], capture_output=True)
    return r.returncode, r.stdout.decode("utf-8", "replace").strip(), r.stderr.decode("utf-8", "replace").strip()


# ---------- as URLs: lidas dos remotos e conferidas por HTTP
urls = {}
for nome in ("central-publica", "central-publica-work", "central-publica-bancada"):
    rc, u, _ = git(PUB / nome, "remote", "get-url", "origin")
    assert rc == 0 and u.startswith("https://github.com/") and u.endswith("/%s.git" % nome), u
    urls[nome] = u[:-4]
rc, ramo, _ = git(PUB / "central-publica", "rev-parse", "--abbrev-ref", "HEAD")
rc, _, _ = git(PUB / "central-publica", "cat-file", "-e", "HEAD:PATENTES.md")
assert rc == 0 and ramo == "main"
SITE = ctx.c.URL_SITE.rstrip("/") + "/"
urls["site_central"] = SITE + "central/"
urls["um_acom"] = SITE + "central/um.acom"
urls["patentes"] = urls["central-publica"].replace("https://github.com/", "https://raw.githubusercontent.com/") + "/main/PATENTES.md"
for k, u in urls.items():
    req = urllib.request.Request(u, method="HEAD", headers={"User-Agent": "curl/8.9.1"})
    cod = urllib.request.urlopen(req, timeout=60).status
    assert cod == 200, (k, u, cod)
print("URLs conferidas (HTTP 200):", len(urls))
# as frases de origem estão no README publicado do central-publica
rc, rd, _ = git(PUB / "central-publica", "show", "HEAD:README.md")
for trecho in ("publicado como **source-available**", "lido, executado e verificado", "a reprodução comercial depende de autorização do depositante",
               "pedidos, não patentes concedidas", "em 22/10/2026", "as 16 patentes (código, execuções, selos), a Fronteira Teórica, o cofre e o kernel, o cockpit",
               "o runner (`runner/one_<dispositivo>.py`), o código FINAL autocontido (`<dispositivo>_FINAL.py`), as execuções (`results/`) e os selos (`seals/`)",
               "uma teoria científica não é patenteável"):
    assert trecho in rd, ("o README publicado da Central não traz", trecho)

PARTE = """## The Central · a Central: the theory applied, 16 devices, source-available `[REAL — read from the public repositories]`

**TGL is not only a theory: it is applied.** The operator’s Central de Patentes is open to the public (since 22/10/2026): the 16 devices with their code, executions and seals, the Theoretical Frontier, the vault and the kernel, and the cockpit. Each device folder `patents/<application>_<device>/` carries the runner (`runner/one_<device>.py`), the self-contained final code (`<device>_FINAL.py`), the executions (`results/`) and the seals (`seals/`); the technical text of each application (description, claims, abstract, drawings) is in `Patentes/`.

| where | what |
|---|---|
| [teoriadagravitacaoluminodinamica.com/central/](%(site_central)s) | the interactive mode of the Central, view-only: the operator’s cockpit as a portrait (patents, code, executions, Frontier, TGL) |
| [central/um.acom](%(um_acom)s) | the whole Central collapsed by the ACOM device into a single file; its key is public and is given in the README of `central-publica` |
| [central-publica](%(central-publica)s) · [work](%(central-publica-work)s) · [bancada](%(central-publica-bancada)s) | the three repositories of the Central, file by file; `INDICE_PUBLICO.json` gives the sha256 of each published file and `EXCLUSOES_PUBLICAS.json` says what stayed out and why |
| [`PATENTES.md`](%(patentes)s) | the patent link: the 16 applications (INPI number, title, filing date, PCT) |

**An invitation to test.** The Central is published as **source-available**, for reproducibility and scientific verification: the code may be **read, executed and verified**. The devices are the object of **patent applications** filed at INPI (Brazil) and under the PCT (WIPO): applications, not granted patents. Commercial reproduction depends on the applicant’s authorization; scientific and simulated reproduction of the theory is free (a scientific theory is not patentable).

*PT — **A TGL não é só teoria: é aplicação.** A Central de Patentes do operador está aberta ao público (desde 22/10/2026): os 16 dispositivos, com código, execuções e selos, a Fronteira Teórica, o cofre e o kernel, e o cockpit. **Um convite ao teste:** a Central é publicada como **source-available**, para reprodutibilidade e verificação científica; o código pode ser **lido, executado e verificado**. Os dispositivos são objeto de **pedidos de patente** depositados no INPI e no PCT (OMPI): pedidos, não patentes concedidas. A reprodução comercial depende de autorização do depositante; a reprodução científica e simulada da teoria é livre.*

""" % urls
conhecidos = set(textos.conhecidos_da_rodada(ctx))
v = textos.portao(PARTE, conhecidos, rotulo="readme:central")
assert not v, v

# ---------- (1) a parte e o molde
pd = TB / "tools" / "readme_pinado"
parte, molde = pd / "readme_partes" / "central.md", pd / "readme_template.md"
if not parte.is_file() or parte.read_text(encoding="utf-8") != PARTE:
    util.escrever_atomico(parte, PARTE.encode("utf-8"), backup=parte.is_file())
    print("(1) parte gravada:", parte.name, len(PARTE.encode("utf-8")), "B")
mt = util.ler_texto(molde)
if "{{parte:central}}" not in mt:
    a = "\n\n{{bloco:mudou}}\n"
    assert mt.count(a) == 1 and "\r\n" not in mt, mt.count(a)
    util.escrever_atomico(molde, mt.replace(a, "\n\n{{parte:central}}{{bloco:mudou}}\n").encode("utf-8"), backup=True)
    print("(1) molde: {{parte:central}} posto antes de {{bloco:mudou}}")

# ---------- (2) regenerar
falhas = []
for nome, ap, conf in (("E08", espelho._ap_e08, espelho._conf_e08), ("E15", site._ap_e15, site._conf_e15)):
    r = ap(ctx)
    f = conf(ctx) if conf else []
    print("(2)", nome, "aplicado:", str(r)[:180], "| conferência:", "ok" if not f else f)
    falhas += f
if falhas:
    sys.exit("PARAR: conferência falhou")
print("(2) E09:", str(espelho._ap_e09(ctx))[:300])
rd_novo = (TB / "README.md").read_text(encoding="utf-8")
assert "## The Central · a Central" in rd_novo
print("(2) README:", len(rd_novo.encode("utf-8")), "B (teto 49.152)")

# ---------- (3) pré-condições do commit
pre = espelho._pre_e10(ctx)
if pre:
    sys.exit("PARAR: pré-condição do commit: %s" % pre)
f16 = hashlib.sha256(FALA.read_bytes()).hexdigest()[:16]
msg = ("readme(v416): a Central no README - a teoria aplicada, os 16 dispositivos e o convite ao teste em regime source-available\n\n"
       "Por ordem do operador de 01/12/2026 (fala por bytes na Central, sha16 %s): o README ganha a secao The Central, depois dos tres artigos, com o "
       "que a Central e (os 16 dispositivos com codigo, execucoes e selos, a Fronteira Teorica, o cofre e o kernel, o cockpit), onde esta (o modo "
       "interativo no site, o um.acom, os tres repositorios e o PATENTES.md) e os direitos: source-available, para reprodutibilidade e verificacao "
       "cientifica; pedidos de patente depositados no INPI e no PCT, nao patentes concedidas; a reproducao comercial depende de autorizacao do "
       "depositante. As frases sao as do README publicado do central-publica. Portas, README e o corpo do site regerados por script; E09 ok.\n\n"
       "Validade, nao creditacao; pedido de patente depositado nao e patente concedida.\n\nCo-Authored-By: %s\n" % (f16, COAUTOR))
v = textos.portao(msg, conhecidos | {f16}, rotulo="commit:central_no_readme")   # o sha16 da fala foi lido do arquivo nesta execução
assert not v, v
pm = W / "commit_espelho_central_no_readme_v416.txt"
pm.write_bytes(msg.encode("utf-8"))
rc, staged, _ = git(TB, "diff", "--cached", "--name-only")
print("(3) pré-condições ok; staged:", len(staged.splitlines()), "arquivos")
if not APLICAR:
    print("MODO SECO: sem commit (use --aplicar)")
    sys.exit(0)

# ---------- (4) commit e push
r = subprocess.run(["git", "-C", str(TB), "commit", "-q", "-F", str(pm)], capture_output=True)
if r.returncode != 0:
    sys.exit("PARAR: commit falhou: %s" % r.stderr.decode("utf-8", "replace")[-500:])
r = subprocess.run(["git", "-C", str(TB), "push", "-q", "origin", "HEAD:main"], capture_output=True)
if r.returncode != 0:
    sys.exit("PARAR: push falhou: %s" % r.stderr.decode("utf-8", "replace")[-500:])
subprocess.run(["git", "-C", str(TB), "fetch", "-q", "origin"], capture_output=True)
_, h, _ = git(TB, "rev-parse", "--short=8", "HEAD")
_, o, _ = git(TB, "rev-parse", "--short=8", "origin/main")
_, st, _ = git(TB, "status", "--porcelain")
print("(4) commit e push:", h, "| origin/main:", o, "| pendentes:", len(st.splitlines()))
sys.exit(0 if h == o and not st else 1)
