# -*- coding: utf-8 -*-
"""Commit e push do espelho com a RODADA A das respostas do operador de 13/11/2026 (molde: publicar_vitrine_v411.py, commit 62ec2d75).
Resposta do operador pinada: OPERADOR_13nov_concordo_com_o_meio_o_campo_e_dual_sim_a_nota_a_calculadora_e_o_zenodo_verbatim.txt
(sha16 2772005945b946c1), itens 2 («sim»: a nota ao lado no bloco da custódia da v411) e 3 («concordo com sua recomendação»: a frase da
calculadora a uma casa). Verificador distinto, só de leitura: auditoria\\VEREDITO_VERIFICADOR_RODADA_A_13nov.md.
Roda antes, com as funções da própria G1, as verificações do E09, as conferências do E05 e do E08 (com a guarda do elo) e as pré-condições do
E10; confere o teste da errata. Confere HEAD == origin/main depois do push. Sem --aplicar: só mostra a mensagem e as pré-condições."""
import hashlib
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, h0dn, motor, textos  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

APLICAR = "--aplicar" in sys.argv
TB = Path(r"C:\IALD\Artigo\the_boundary")
W = Path(r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov")
RESP = W / "OPERADOR_13nov_concordo_com_o_meio_o_campo_e_dual_sim_a_nota_a_calculadora_e_o_zenodo_verbatim.txt"
assert hashlib.sha256(RESP.read_bytes()).hexdigest().startswith("2772005945b946c1"), "a resposta do operador mudou de bytes - PARAR"
ctx = motor.Ctx(c=Caminhos({}), versao="v411", data=None, sessao="site", ordem=str(RESP),
                coautor="Claude <noreply@anthropic.com>", rede=True, publicar=True, ensaio=False, aceitar_molde=False, saida=None,
                anterior=None, ator="claude-site-custodia", trabalho=str(W))
ver = W / "auditoria" / "VEREDITO_VERIFICADOR_RODADA_A_13nov.md"
if not ver.is_file():
    sys.exit("sem o veredito do verificador distinto (%s): não se publica" % ver.name)
l1 = ver.read_text(encoding="utf-8").strip().splitlines()[0]
print("verificador da rodada A:", l1, "| sha16", hashlib.sha256(ver.read_bytes()).hexdigest()[:16])
if "APROVADO" not in l1.upper() or "REPROVADO" in l1.upper():
    sys.exit("o verificador não aprovou: não se publica")


def git(*a, timeout=900):
    r_ = subprocess.run(["git", "-C", str(TB), *a], capture_output=True, text=True, timeout=timeout, encoding="utf-8", errors="replace")
    if r_.returncode != 0:
        sys.exit("git %s falhou: %s" % (" ".join(a), (r_.stderr or r_.stdout)[-600:]))
    return r_.stdout.strip()


# o que o verificador aprovou é o que está em staging: 268 caminhos, todos M, 13 fora das PORTA.json
def estado():
    # caminhos com acento ou espaço vêm entre aspas no porcelain; com core.quotepath=false só o espaço as traz
    return [ln[:3] + ln[3:].strip('"') for ln in git("-c", "core.quotepath=false", "status", "--porcelain").splitlines() if ln.strip()]


st = estado()
fora = sorted(ln[3:] for ln in st if not ln[3:].endswith("PORTA.json"))
ESPERADOS = sorted(["ESTADO_ATUAL.md", "PINO_README.json", "PRIMORDIAL.json", "README.md", "REGISTRO_FASE9_V2.md", "TUNEL.json", "read-brief.md",
                    "secoes/01-o-um-absoluto.md", "secoes/06-o-estatuto-da-gravidade-quantica.md", "secoes/07-o-programa-um-py.md",
                    "secoes/08-os-artigos-e-os-instrumentos.md", "tools/estatuto_h0dn.json", "tools/gerar_estado_atual.py"])
print("em staging: %d caminhos; fora das PORTA.json: %d" % (len(st), len(fora)))
if any(not ln.startswith("M  ") for ln in st):
    sys.exit("há caminho que não é «M» em staging (ou mudança fora do índice): %s" % [ln for ln in st if not ln.startswith("M  ")][:6])
if fora != ESPERADOS:
    sys.exit("o conjunto em staging não é o que o verificador conferiu (%d diferenças): %s" % (len(set(fora) ^ set(ESPERADOS)), sorted(set(fora) ^ set(ESPERADOS))[:8]))
if git("rev-parse", "HEAD") != git("rev-parse", "origin/main"):
    sys.exit("HEAD != origin/main antes do commit - PARAR")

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
# o E09 e as conferências não podem ter mudado o índice
st2 = estado()
if st2 != st:
    sys.exit("o índice mudou durante as conferências: %s" % sorted(set(st2) ^ set(st))[:8])
texto = (
    "vitrine(v411): a nota ao lado no bloco da custodia da v411 e a conta de bolso a uma casa (rodada A)\n\n"
    "Por resposta do autor de 13/11/2026 (pinada por sha256 na Central). Nenhum numero do registro mudou; o selo, o kernel e o gate nao se moveram.\n"
    "- ESTADO_ATUAL, a secao do teste: a conta de bolso com os numeros de capa passa a ser dita a uma casa. Com os numeros como impressos na pagina\n"
    "  ela da 5,75 e -0,89; com os valores sem arredondar, 5,76 e -0,90; a uma casa as duas contas coincidem;\n"
    "- ESTADO_ATUAL, o bloco da custodia da v411: uma nota datada, ao lado, diz que a linha da tabela e a nota de estatuto guardam a redacao de\n"
    "  12/11/2026 e que o estatuto de hoje esta no topo da pagina. Nada foi reescrito;\n"
    "- tools: gerar_estado_atual.py (a nota) e estatuto_h0dn.json (o texto da secao); PRIMORDIAL, PINO_README, read-brief, secoes e PORTAS\n"
    "  regerados por script (so hashes, tamanhos e faixas de bytes).\n"
    "Conferido por verificador distinto antes da publicacao.\n\n"
    "Co-Authored-By: Claude <noreply@anthropic.com>\n")
viol = textos.portao(texto, {"1203b1f9202020d6"}, rotulo="commit")
assert not viol, viol
assert all(ord(ch) < 128 for ch in texto), "a mensagem do commit é ASCII"
print(texto)
if not APLICAR:
    print("MODO SECO")
    sys.exit(0)
msg = W / "commit_espelho_rodada_a_v411.txt"
msg.write_text(texto, encoding="utf-8")
git("commit", "-q", "-F", str(msg))
print("commit:", git("log", "-1", "--format=%h %s")[:140])
git("push", "origin", "main")
h, o = git("rev-parse", "HEAD"), git("rev-parse", "origin/main")
assert h == o, (h, o)
print("push ok: HEAD == origin/main", h[:8])
