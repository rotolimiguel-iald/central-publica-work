"""Commit e push da errata ao lado dos textos do Zenodo da v418 (17/12/2026, claude-site-custodia). O índice é o que o E06/E08 deixaram
(regerar_superficies_v418.py); confere a pré-condição do commit (espelho._pre_e10), passa a mensagem pelo portão e confere HEAD == origin/main
depois do push. Sem --aplicar, só mostra."""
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
ORDEM = (r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_17dez_pode_seguir_ate_o_fim_zenodo_publicado_v418_doi_25323286_verbatim.txt")
ctx = motor.Ctx(c=Caminhos({}), versao="v418", data=None, sessao="site", ordem=ORDEM, coautor="Claude Opus 5.5 <noreply@anthropic.com>",
                rede=True, publicar=True, ensaio=False, aceitar_molde=False, saida=None, anterior=None, ator="claude-site-custodia", trabalho=None)


def git(*a, timeout=900):
    r = subprocess.run(["git", "-C", str(TB), *a], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    if r.returncode != 0:
        sys.exit("git %s falhou: %s" % (" ".join(a), (r.stderr or r.stdout)[-600:]))
    return r.stdout.strip()


staged = git("diff", "--cached", "--name-only").splitlines()
for f in ("CITATION.cff", "LEDGER.md", "tools/gerar_estado_atual.py", "ESTADO_ATUAL.md"):
    assert f in staged, ("não está no índice", f)
assert not any(".lake/" in x or ".bak_" in x for x in staged)
pin16 = ctx.selo_nos["sha256"]["um.py"][:16]
pre = espelho._pre_e10(ctx)
if pre:
    sys.exit("pré-condição do commit falhou: %s" % pre)
texto = (
    "errata(v418): os textos do Zenodo dizem que o PDF EN selado nao esta no deposito; a fonte pinada de fora, dita no LEDGER\n\n"
    "Errata ao lado, pela leitura da gerencia c1 (nenhum erro de fato, uma imprecisao). O LEDGER e o commit 5654db42 ja diziam que o deposito\n"
    "10.5281/zenodo.25323286 traz 13 arquivos do Nos e nao traz o PDF do artigo EN, selado no Nos; o CITATION.cff e a nota ao lado do ESTADO\n"
    "nao diziam. Agora dizem: a description do DOI e a nota (pelo gerador, tools/gerar_estado_atual.py) trazem a ressalva, e o message do\n"
    "CITATION.cff diz que cada arquivo depositado e identico byte a byte ao seu par selado. O LEDGER ganha a entrada da errata, so acrescimo,\n"
    "com a fonte pinada que fica de fora do mapa (631 de 632): kh_n1_v392 de _V392_FONTES, de proposito, porque o arquivo da casa ja nao\n"
    "tem os bytes que o um.py pina e publicar outros no lugar seria falso; o arquivo regravado entra pela _V393_FONTES e esta publicado.\n"
    "ESTADO_ATUAL, portas, frente do README, read-brief, llms e as partes regeradas por script. Pino do selo %s.\n"
    "Um deposito e arquivo, nao creditacao; o deposito nao move o gate.\n\n"
    "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n" % pin16)
viol = textos.portao(texto, {pin16}, rotulo="commit")
assert not viol, viol
print(texto)
print("no índice: %d arquivos" % len(staged))
if not APLICAR:
    print("MODO SECO")
    sys.exit(0)
msg = W / "commit_espelho_errata_zenodo_v418.txt"
msg.write_text(texto, encoding="utf-8", newline="\n")
git("commit", "-q", "-F", str(msg))
print("commit:", git("log", "-1", "--format=%h %s")[:140])
git("push", "origin", "main")
h, o = git("rev-parse", "HEAD"), git("rev-parse", "origin/main")
assert h == o, (h, o)
print("push ok: HEAD == origin/main", h[:8])
