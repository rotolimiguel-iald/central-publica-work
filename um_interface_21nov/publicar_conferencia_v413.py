# -*- coding: utf-8 -*-
"""Publica no the_boundary, para a Interface do Um (claude-site-custodia, 21/11/2026), em dois commits:
 1) a segunda testemunha ACOM do selo v413 (Nós\\um_absoluto_selo_acom.json, gerada pelo um.py depois do selo), depois da guarda privada
    (EP.guarda_conta: zero marcadores, padrões nunca impressos);
 2) o MANIFESTO_DE_CONFERENCIA_v413.json (custodia_g1.manifesto_conferencia), gerado sobre o commit 1, para que as URLs por commit existam.
Antes de cada commit: E08 (portas <-> README <-> geradores), E09 e as pré-condições do E10, pelas funções da G1. Sem --aplicar, só mostra."""
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, manifesto_conferencia, motor, textos  # noqa: E402
from custodia_g1 import espelho_pares as EP  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

APLICAR = "--aplicar" in sys.argv
TB = Path(r"C:\IALD\Artigo\the_boundary")
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
W = Path(r"C:\IALD\Central de Patentes\work\um_interface_21nov")
SRC = NOS / "um_absoluto_selo_acom.json"
DST = TB / "Um (absoluto) — Grande Atrator" / "um_absoluto_selo_acom.json"
DOI = "10.5281/zenodo.24417552"
CO = "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def git(*a, timeout=900):
    r = subprocess.run(["git", "-C", str(TB), *a], capture_output=True, text=True, timeout=timeout)
    if r.returncode != 0:
        sys.exit("git %s falhou: %s" % (" ".join(a), (r.stderr or r.stdout)[-600:]))
    return r.stdout.strip()


ctx = motor.Ctx(c=Caminhos({}), versao="v413", data=None, sessao="site", ordem=None, coautor=CO.split(": ", 1)[1].strip(), rede=APLICAR,
                publicar=APLICAR, ensaio=False, aceitar_molde=False, saida=None, anterior=None, ator="claude-site-custodia",
                trabalho=r"C:\IALD\Central de Patentes\work\custodia_v413_preparo_20nov")


def portas_e_verificacoes():
    r = espelho._ap_e08(ctx)
    f = espelho._conf_e08(ctx)
    print("  E08:", str(r)[:120], "| conferência:", "ok" if not f else f)
    if f:
        sys.exit("E08 não conferiu")
    print("  E09:", espelho._ap_e09(ctx))
    pre = espelho._pre_e10(ctx)
    if pre:
        sys.exit("pré-condição do commit falhou: %s" % pre)


def commit(texto, rotulo, conhecidos=()):
    viol = textos.portao(texto, {"c2e67bf2657a063e", *conhecidos}, rotulo="commit")
    assert not viol, viol
    print(texto)
    if not APLICAR:
        return
    msg = W / ("commit_espelho_%s.txt" % rotulo)
    msg.write_text(texto, encoding="utf-8")
    git("commit", "-q", "-F", str(msg))
    print("  commit:", git("log", "-1", "--format=%h %s")[:120])
    git("push", "origin", "main")
    assert git("rev-parse", "HEAD") == git("rev-parse", "origin/main")
    print("  push ok:", git("rev-parse", "--short", "HEAD"))


# ---- 1) a segunda testemunha
priv = EP.carregar_marcadores_privados()
n = EP.guarda_conta(SRC, priv, ())
print("guarda privada sobre o sidecar: %s ocorrência(s) (padrões não impressos)" % n)
if n:
    sys.exit("o sidecar casa com a guarda: PARAR E AVISAR O OPERADOR")
REL = "Um (absoluto) — Grande Atrator/um_absoluto_selo_acom.json"
no_head = subprocess.run(["git", "-C", str(TB), "cat-file", "-e", "HEAD:" + REL], capture_output=True).returncode == 0
print("sidecar: Nós %s | espelho %s | no commit HEAD: %s" % (sha(SRC)[:16], (sha(DST)[:16] if DST.is_file() else "ausente"), no_head))
if not no_head:
    if not APLICAR:
        print("MODO SECO: copiaria o sidecar e faria o commit 1; o manifesto vem depois dele")
        sys.exit(0)
    if not (DST.is_file() and sha(DST) == sha(SRC)):
        shutil.copyfile(SRC, DST)
    assert sha(DST) == sha(SRC)
    portas_e_verificacoes()
    commit("espelho(v413): a segunda testemunha ACOM do selo (um_absoluto_selo_acom.json)\n\n"
           "O arquivo e gerado pelo proprio um.py depois do selo (a funcao do sidecar ACOM) e estava so no Nos; a Interface do Um o usa como\n"
           "segunda testemunha dos pinos do selo. Copiado byte a byte (sha256 %s...), depois da guarda privada (zero ocorrencias).\n"
           "Nao esta no mapa do selo: entra como informacao conferivel, nao como evidencia selada. Portas regeradas por script; E09 ok.\n\n%s"
           % (sha(SRC)[:16], CO), "sidecar_acom_v413", conhecidos={sha(SRC)[:16], sha(SRC)})

# ---- 2) o manifesto de conferência, sobre o commit que já tem o sidecar
m = manifesto_conferencia.montar("v413", DOI)
assert m["sidecar_acom"], "o manifesto não achou o sidecar no espelho"
p = manifesto_conferencia.gravar("v413", m)
print("manifesto: %s | %d B | sha16 %s | commit base %s" % (p.name, p.stat().st_size, sha(p)[:16], m["commit_the_boundary"][:8]))
portas_e_verificacoes()
commit("conferencia(v413): o manifesto de conferencia da Interface do Um (MANIFESTO_DE_CONFERENCIA_v413.json)\n\n"
       "Gerado por script (tools/custodia_g1/manifesto_conferencia.py, na Central): onde baixar cada artefato da v413 e o sha256 de cada um,\n"
       "lido do selo (14 artefatos pinados, cada um conferido contra o pino antes de entrar), mais o selo, o nucleo e a segunda testemunha ACOM.\n"
       "As URLs apontam para o commit %s (imutavel) e para o main. A ancora e o registro publico do Zenodo (10.5281/zenodo.24417552): o md5\n"
       "do selo e do um.py depositados; depois cada artefato pelo sha256 do selo. Conferir prova que os bytes publicados sao os selados; nao e\n"
       "rodar o um.py, nao move o gate. Portas regeradas por script; E09 ok.\n\n%s" % (m["commit_the_boundary"][:8], CO), "manifesto_conferencia_v413")
