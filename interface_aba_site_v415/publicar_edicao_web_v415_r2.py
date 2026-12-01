# -*- coding: utf-8 -*-
r"""[RODADA 2, 26/11/2026 ~15h25: a edição e452258 da ordem 012, refeita com o link do release interface-do-um-0.5.0-v415, manifesto da gerência 086573551f…] A edição web v415 da Interface do Um para site\um, depois da revisão da gerência c1 (mensagem de 26/11/2026 ~14h35: «a edição web do commit
b9a8048 está revisada e de acordo para subir ao site com a aba "Interface Um.py"»), no rito de 22/11 (copiar_edicao_web_para_o_site_22nov.py):
(0) o manifesto da gerência (EDICAO_WEB_v415_CONFERIDA_PELA_GERENCIA_20261126_152158.json, sha256 021e86b9…) por script;
(1) a interface no HEAD b9a8048, com a árvore rastreada limpa;
(2) dist-web == o manifesto, arquivo a arquivo (caminho, bytes, sha256), sem arquivo a mais nem a menos; senão PARA e diz;
(3) a guarda privada da G1 sobre a edição (site._guarda_da_interface_web);
(4) os diffs de texto contra site\um (o que está no ar), gravados para a leitura da custódia;
SEM --aplicar, para aqui. COM --aplicar: (5) backup de bytes de site\um FORA do site; (6) cópia do que mudou (temporário -> conferir ->
substituir); nada se apaga: a chave MANIFESTO_DE_CONFERENCIA_v413.json, que não é da edição nova, fica (decisão da custódia); (7) site\um ==
dist-web + a chave v413 intacta; (8) a guarda de novo, sobre site\um. A subida é à parte (E16 a E19). claude-site-custodia, 26/11/2026."""
import difflib
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import motor, site  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

APLICAR = "--aplicar" in sys.argv
UI = Path(r"C:\IALD\um_interface")
SRC = UI / "dist-web"
DST = Path(r"C:\IALD\Site\tgl\v3.0\um")
W = Path(r"C:\IALD\Central de Patentes\work\interface_aba_site_v415")
MAN = Path(r"C:\IALD\Central de Patentes\work\um_interface_v415_26nov\EDICAO_WEB_v415_CONFERIDA_PELA_GERENCIA_20261126_152158.json")
HEAD = "e4522584aa5b60a48c6de9963292ae065b2823e8"
FICA = {"MANIFESTO_DE_CONFERENCIA_v413.json"}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def ler(raiz):
    return {p.relative_to(raiz).as_posix(): p.read_bytes() for p in sorted(raiz.rglob("*")) if p.is_file()}


def git(*a):
    return subprocess.run(["git", "-C", str(UI), *a], capture_output=True, text=True, check=True).stdout.strip()


# (0) o manifesto da gerência
mb = MAN.read_bytes()
if sha(mb) != "086573551f1cdfc2a07b626def858cc6d949c6cf3fd9fd9d8f1f36dd73cf330b":
    sys.exit("PARAR: o manifesto da gerência não é o da mensagem (sha256 %s)" % sha(mb)[:16])
M = json.loads(mb.decode("utf-8"))
lista = M.get("arquivos") or M.get("files") or M.get("lista")
if isinstance(lista, dict):
    lista = [dict(caminho=k, **(v if isinstance(v, dict) else {"sha256": v})) for k, v in lista.items()]
esperado = {}
for a in lista or []:
    cam = a.get("caminho") or a.get("path") or a.get("arquivo")
    esperado[cam] = (a.get("bytes"), a.get("sha256"))
print("(0) manifesto da gerência:", len(esperado), "arquivos,", sum(int(b or 0) for b, _ in esperado.values()), "B | chaves do topo:", sorted(M)[:12])
if len(esperado) != 23:
    sys.exit("PARAR: o manifesto não tem 23 arquivos")

# (1) a interface
if git("rev-parse", "HEAD") != HEAD:
    sys.exit("PARAR: o HEAD da interface não é o revisado (%s)" % git("rev-parse", "HEAD")[:12])
if git("status", "--porcelain", "--untracked-files=no"):
    sys.exit("PARAR: a árvore rastreada da interface está suja")
print("(1) interface no HEAD %s, árvore rastreada limpa" % HEAD[:7])

# (2) dist-web == manifesto
novo = ler(SRC)
ruins = sorted(set(novo) ^ set(esperado))
ruins += [k for k in sorted(set(novo) & set(esperado)) if (len(novo[k]), sha(novo[k])) != (int(esperado[k][0]), esperado[k][1])]
if ruins:
    sys.exit("PARAR: dist-web não bate com o manifesto da gerência: %s" % ruins[:10])
print("(2) dist-web == manifesto da gerência: %d arquivos, %d B" % (len(novo), sum(map(len, novo.values()))))

# (3) a guarda privada sobre a edição
ctx = motor.Ctx(c=Caminhos({}), versao="v415", sessao="site", ator="claude-site-custodia",
                trabalho=r"C:\IALD\Central de Patentes\work\custodia_v415_26nov")
site._guarda_da_interface_web(ctx, SRC)
print("(3) guarda privada sobre a edição: 0 ocorrências")

# (4) os diffs contra o que está em site\um (o ar)
velho = ler(DST)
mud = [k for k in novo if k in velho and velho[k] != novo[k]]
ent = [k for k in novo if k not in velho]
fic = [k for k in velho if k not in novo]
if set(fic) - FICA:
    sys.exit("PARAR: site\\um tem arquivo que a edição nova não traz, fora da chave v413: %s" % sorted(set(fic) - FICA))
dd = W / "diffs_edicao_web_v415_r2"
dd.mkdir(parents=True, exist_ok=True)
mais = menos = 0
for k in mud + ent:
    a = velho.get(k, b"").decode("utf-8", "replace").splitlines(True)
    b = novo[k].decode("utf-8", "replace").splitlines(True)
    d = list(difflib.unified_diff(a, b, "ar/" + k, "nova/" + k, n=1))
    mais += sum(1 for x in d if x.startswith("+") and not x.startswith("+++"))
    menos += sum(1 for x in d if x.startswith("-") and not x.startswith("---"))
    (dd / (k.replace("/", "__") + ".diff")).write_text("".join(d), encoding="utf-8")
print("(4) mudam %d, entram %d, ficam sem par %s | %d linhas a mais, %d a menos | diffs em %s" % (len(mud), len(ent), fic, mais, menos, dd))
print("     mudam:", mud)
print("     entram:", ent)
if not APLICAR:
    print("MODO SECO: site\\um não foi tocado (use --aplicar)")
    sys.exit(0)

# (5) backup de bytes de site\um fora do site
bk = W / ("site_um_antes_r2_%s" % time.strftime("%Y%m%d_%H%M%S"))
for rel, b in velho.items():
    q = bk / rel
    q.parent.mkdir(parents=True, exist_ok=True)
    q.write_bytes(b)
assert ler(bk) == velho, "o backup não confere"
# (6) a cópia
n = 0
for rel, b in novo.items():
    if velho.get(rel) == b:
        continue
    q = DST / rel
    q.parent.mkdir(parents=True, exist_ok=True)
    tmp = q.with_name(q.name + ".tmp_custodia")
    tmp.write_bytes(b)
    assert tmp.read_bytes() == b
    os.replace(tmp, q)
    n += 1
# (7) site\um == dist-web + a chave v413 intacta
agora = ler(DST)
assert {k: v for k, v in agora.items() if k not in FICA} == novo, "site\\um != dist-web"
assert all(agora[k] == velho[k] for k in FICA if k in velho), "a chave v413 mudou"
# (8) a guarda sobre site\um
site._guarda_da_interface_web(ctx)
print("(5-8) copiados %d | site\\um == dist-web (%d arquivos) + %s intacta | guarda 0 | backup %s" % (n, len(novo), sorted(FICA), bk.name))
