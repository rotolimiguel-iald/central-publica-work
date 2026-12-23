"""Commit da Central (17/12/2026, claude-site-custodia): as três ferramentas remendadas na custódia da v418 (revisadas e aprovadas pela
gerência c1: work\\cadeia_de_selo\\v418\\REVISAO_DA_GERENCIA_REMENDOS_E_ZENODO_v418_17dez.md) e a PORTA.json pública dos teoremas de terceiros
do cofre, que ficou fora do commit custodia(v418) pela guarda da lista negra e que a exceção autorizada pelo operador agora admite.
1. Tira do .git/info/exclude local as duas linhas que a custódia pôs às 07:10 (volta aos bytes do backup exclude.bak_20261217_071052, conferido:
   o atual = backup + exatamente as duas linhas).
2. `git add` só dos quatro caminhos; commit com pathspec explícito (nada do índice alheio entra); confere o conteúdo do commit; push.
Sem --aplicar, só mostra."""
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import central, textos  # noqa: E402

APLICAR = "--aplicar" in sys.argv
CEN = Path(r"C:\IALD\Central de Patentes")
W = Path(__file__).resolve().parent
EXC = CEN / ".git" / "info" / "exclude"
EXC_BAK = CEN / ".git" / "info" / "exclude.bak_20261217_071052"
PORTA = ("vault/originals_copy/um_unificado_v418/cadeia_de_selo_v418/v418/congelado_20261214_140612/ramo_do_autor/LEITURA/teoremas/"
         "terceiros/PORTA.json")
FERR = ["tools/custodia_g1/central.py", "tools/custodia_g1/espelho_pares.py", "tools/custodia_g1/quadro.py"]
CAMINHOS = FERR + [PORTA]
BASE = {"tools/custodia_g1/central.py": "c05ef4a75a264caf", "tools/custodia_g1/espelho_pares.py": "f053c775810bf8e1",
        "tools/custodia_g1/quadro.py": "80e43ddacd70f5df"}
FALAS = [CEN / "work" / "cunhagens_13out" / n for n in (
    "OPERADOR_17dez_nao_ha_proibicao_de_publicar_arquivos_de_terceiros_publicos_referenciados_o_registro_verdadeiro_separa_plagio_de_citacao_verbatim.txt",
    "OPERADOR_17dez_sim_as_regras_das_ferramentas_foram_criadas_pela_ia_sao_relativas_a_nossa_necessidade_ja_estava_autorizado_verbatim.txt")]


def git(*a, ok=True):
    r = subprocess.run(["git", "--literal-pathspecs", "-C", str(CEN), *a], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
    if ok and r.returncode != 0:
        sys.exit("git %s falhou: %s" % (" ".join(a), (r.stderr or r.stdout)[-500:]))
    return r.stdout


def sha16(b):
    return hashlib.sha256(b).hexdigest()[:16]


# a base de cada ferramenta em HEAD é o estado de antes do remendo da custódia (o diff é só da custódia)
for f, h in BASE.items():
    hb = subprocess.run(["git", "-C", str(CEN), "show", "HEAD:" + f], capture_output=True).stdout
    assert sha16(hb) == h, (f, sha16(hb), h)
# o exclude: atual = backup + as duas linhas da custódia
e1, e0 = EXC.read_bytes(), EXC_BAK.read_bytes()
extra = e1[len(e0):]
assert e1.startswith(e0) and extra.count(b"\n") == 2 and PORTA.encode("utf-8") in extra and b"claude-site-custodia" in extra, extra[:200]
# a exceção da lista negra admite a porta, e só ela entre os quatro
assert not central._na_lista_negra(PORTA) and all(not central._na_lista_negra(f) for f in FERR)
assert (CEN / PORTA).is_file()
fs = [sha16(p.read_bytes()) for p in FALAS]
texto = (
    "ferramentas(17/12): a custodia da v418 - a falta de dicionario de falas vazio, a excecao estreita da lista negra para a porta publica dos\n"
    "teoremas de terceiros no cofre, e a porta que ficou fora do commit da custodia\n\n"
    "- tools/custodia_g1/espelho_pares.py: a partir da v418, _VK_VERBATINS2 ausente no um.py nao e falta quando todos os registros _vK com\n"
    "  veredito tem verbatim vazio (o dicionario mapearia nada); _VK_FONTES segue exigido. Dito em P.avisos.\n"
    "- tools/custodia_g1/central.py: o termo terceiros da LISTA_NEGRA deixa de barrar so a pasta publica LEITURA/teoremas/terceiros/ dentro do\n"
    "  cofre (os teoremas da biblioteca citada, CLRS-Lean); os outros termos seguem valendo ali. Pela palavra do operador por bytes: arquivo\n"
    "  publico de terceiros, citado, nao e proibido (sha16 %s), e as guardas das ferramentas sao relativas a necessidade da casa (sha16 %s).\n"
    "- tools/custodia_g1/quadro.py: o B1 le a Bancada pelo contrato dela (remendo de 14/12, das sugestoes do Codex da Interface no canal da\n"
    "  Bancada), guardado para este commit.\n"
    "- vault/.../congelado_20261214_140612/ramo_do_autor/LEITURA/teoremas/terceiros/PORTA.json: a porta publica que o commit custodia(v418)\n"
    "  deixou de fora pela guarda; entra agora, inteira, como esta no cofre e no the_boundary.\n"
    "Os tres remendos foram revisados e aprovados pela gerencia c1 (construtor diferente do revisor).\n\n"
    "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n" % (fs[0], fs[1]))
viol = textos.portao(texto, set(fs), rotulo="commit_ferramentas_v418")
assert not viol, viol
print(texto)
if not APLICAR:
    print("MODO SECO")
    sys.exit(0)
tmp = EXC.with_name("exclude.tmp")
tmp.write_bytes(e0)
assert tmp.stat().st_size == len(e0)
os.replace(tmp, EXC)
print("exclude devolvido ao backup:", len(e0), "B")
for p in CAMINHOS:
    git("add", "--", p)
staged = set(git("diff", "--cached", "--name-only").splitlines())
assert set(CAMINHOS) <= staged, set(CAMINHOS) - staged
msg = W / "commit_ferramentas_17dez.txt"
msg.write_text(texto, encoding="utf-8", newline="\n")
pf = W / "pathspec_ferramentas_17dez.nul"
pf.write_bytes(b"\0".join(c.encode("utf-8") for c in CAMINHOS) + b"\0")
git("commit", "-q", "-F", str(msg), "--pathspec-from-file=%s" % pf, "--pathspec-file-nul")
no_commit = set(git("diff-tree", "--no-commit-id", "--name-only", "-r", "HEAD").splitlines())
assert no_commit == set(CAMINHOS), no_commit ^ set(CAMINHOS)
print("commit:", git("log", "-1", "--format=%h %s")[:140])
git("push", "origin", "HEAD")
h, o = git("rev-parse", "HEAD").strip(), git("rev-parse", "@{u}").strip()
assert h == o, (h, o)
print("push ok:", h[:9])
