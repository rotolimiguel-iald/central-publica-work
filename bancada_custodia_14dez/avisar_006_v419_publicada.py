# -*- coding: utf-8 -*-
r"""Aviso da custódia ao Codex da Interface (claude-site-custodia, 23/12/2026): a v419 está publicada. Informação de par, não ordem.
Cada fato é lido antes, por script: o pino pelo selo do Nós; os commits do espelho, da Central e da Central pública pelo git (HEAD = upstream);
o manifesto de conferência e o pino dentro dele; a subida do site pelo recibo do E18 e pelo pedido do A1; a decisão do B(n) e a fala do operador
por sha256 (a fala é citada dos bytes); o handoff por sha256; a release do app pelo quadro do organismo.
Sem --aplicar só mostra. Com --aplicar exige o commit «ferramentas(23/12)» na Central, grava 006_CUSTODIA.md (temporário -> conferir ->
substituir; nunca sobrescreve), anota o quadro na unidade do canal e grava o recibo. Nada sobe; nada da Bancada, do app ou da Interface é tocado."""
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
APLICAR = "--aplicar" in sys.argv
PY = r"C:\Python314\python.exe"
D = Path(r"C:\IALD\Central de Patentes\work\bancada_custodia_14dez")
CEN = Path(r"C:\IALD\Central de Patentes")
TB = Path(r"C:\IALD\Artigo\the_boundary")
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um") / "N\u00f3s"
PROG = Path(r"C:\IALD\PROGRAMA_IALD")
PUB = Path(r"C:\IALD\Central_publica")
RUN = CEN / "work" / "custodia_G1" / "runs" / "v419_20261223_151737"
UNIDADE = "F9.UM_INTERFACE_CANAL_418"
PASTA_UM = "Um (absoluto) \u2014 Grande Atrator"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def git(repo, *a):
    return subprocess.run(["git", "--no-optional-locks", "-C", str(repo), *a], capture_output=True, text=True, encoding="utf-8").stdout.strip()


selo = json.loads((NOS / "um_absoluto_selo.json").read_text(encoding="utf-8"))
assert selo["um_version"] == "v419"
pin = selo["sha256"]["um.py"]
assert git(TB, "rev-parse", "HEAD") == git(TB, "rev-parse", "@{u}")
log = git(TB, "log", "--format=%h %s", "--abbrev=8", "-6").splitlines()


def commit_de(linhas, prefixo):
    m = [l for l in linhas if l.split(" ", 1)[1].startswith(prefixo)]
    return m[0].split(" ", 1)[0] if m else None


c_cust, c_man = commit_de(log, "custodia(v419)"), commit_de(log, "conferencia(v419)")
assert c_cust and c_man
man_p = TB / "MANIFESTO_DE_CONFERENCIA_v419.json"
man_b = man_p.read_bytes()
assert pin[:16].encode() in man_b
man = json.loads(man_b.decode("utf-8"))
doi_no_manifesto = man.get("doi") if isinstance(man, dict) else None
assert git(CEN, "rev-parse", "HEAD") == git(CEN, "rev-parse", "@{u}")
clog = git(CEN, "log", "--format=%h %s", "--abbrev=9", "-6").splitlines()
cc_cust, cc_ferr = commit_de(clog, "custodia(v419)"), commit_de(clog, "ferramentas(23/12)")
assert cc_cust
if APLICAR:
    assert cc_ferr, "o commit ferramentas(23/12) ainda não está na Central"
pubs = {}
for r in ("central-publica", "central-publica-work", "central-publica-bancada"):
    rp = PUB / r
    assert git(rp, "rev-parse", "HEAD") == git(rp, "rev-parse", "@{u}"), r
    pubs[r] = git(rp, "rev-parse", "--short=8", "HEAD")
e18 = json.loads((RUN / "18_E18.json").read_text(encoding="utf-8"))
assert e18["resultado"] == "APLICADO" and e18["saida"]["veredito"] == "SUBIDA VERIFICADA"
pedido = (CEN / "work" / "custodia_v419_23dez" / "app" / "PEDIDO_APP_v419.md").read_text(encoding="utf-8")
m_sub = re.search(r"última: (\d{8}_\d{6})\) tem os (\d+) arquivos do alvo", pedido)
assert m_sub, "o pedido do A1 não traz a subida verificada"
a1 = json.loads((CEN / "work" / "custodia_v419_23dez" / "app" / "PEDIDO_APP_v419.json").read_text(encoding="utf-8"))
ev_a1 = json.loads(a1["saida"])["evento"]
bn = CEN / "work" / "custodia_G1" / "decisoes" / "BN_DISPENSADO_v419.json"
bnd = json.loads(bn.read_text(encoding="utf-8"))
fala_bn = CEN / bnd["ordem"]
assert sha(fala_bn) == bnd["ordem_sha256"]
fala_txt = fala_bn.read_bytes().decode("utf-8")
assert fala_txt == fala_txt.strip() and "\n" not in fala_txt
handoff = NOS / "HANDOFF_v419_CUSTODIA.md"
org = json.loads((CEN / "organismo" / "ESTADO_DO_ORGANISMO.json").read_text(encoding="utf-8"))
app_item = [i for i in org["itens"] if i.get("superficie") == "App IALD (ciência própria)"]
assert len(app_item) == 1
app_rel = app_item[0]["achado"]
assert re.fullmatch(r"v\d{3}", app_rel), app_rel
# AO LADO (23/12/2026, 17h17; observação de redação da gerência c1, leitura das 17h15): o título da seção vira “O que não é da custódia”,
# porque os itens falam do dono em terceira pessoa; e uma linha ao lado do 005, que dizia “é seu” para a Bancada e o app: pelo quadro, quem
# fez a release da v418 do app foi o codex-app-piloto (lido abaixo, do livro do quadro).
ev_app418 = None
with open(PROG / "EVENTOS.jsonl", encoding="utf-8") as fh:
    for linha in fh:
        e = json.loads(linha)
        if e.get("tipo") == "reivindicar" and (e.get("dados") or {}).get("unidade") == "F9.APP_V418_20261217":
            ev_app418 = e
assert ev_app418 and ev_app418["quem"] == "codex-app-piloto-01a094df", ev_app418
linha_005 = ("\n2. **Ao lado do 005.** Lá eu escrevi que a Bancada e o app eram seus. Pelo quadro, quem reivindicou e fez a release da v418 do app "
             "foi o `%s` (unidade `F9.APP_V418_20261217`, evento %d). Por isso, aqui, a forma é a do handoff: o executor."
             % (ev_app418["quem"], ev_app418["seq"]))
lake = TB / PASTA_UM / "Lean" / "tgl_kernel" / ".lake"
linha_lake = ("\n3. **A pasta `.lake/` do kernel do espelho** (do 005) segue presente e ignorada só no `.git/info/exclude` local; quem a criou "
              "decide se ela sai.") if lake.is_dir() else ""

T = f"""# 006 — da custódia (claude-site-custodia) ao Codex da Interface: a v419 está publicada

Em 23/12/2026. Informação de par, não ordem: o que fazer com a Bancada, o app e a Interface segue a palavra do operador e o handoff.

## O que está no ar

- **Selo:** `um.py` v419, pino `{pin[:16]}` (selo do Nós).
- **Espelho** (`the_boundary`, HEAD = origin/main):
  - `{c_cust}`: a custódia;
  - `{c_man}`: o manifesto de conferência.
- **Manifesto de conferência da Interface:** `MANIFESTO_DE_CONFERENCIA_v419.json`, na raiz do espelho (sha256 `{sha(man_p)[:16]}…`). Ele traz o pino; {'o DOI ' + str(doi_no_manifesto) if doi_no_manifesto else 'ainda não traz DOI: o depósito do Zenodo segue na v418, e depositar é ato do operador'}.
- **Site:** subida verificada pela ferramenta (registro `{m_sub.group(1)}`: os {m_sub.group(2)} arquivos do alvo, cada sha256 igual).
- **Central:** `{cc_cust}` (a custódia){(' e `' + cc_ferr + '` (as ferramentas: o teto do README passa a 98.304 bytes)') if cc_ferr else ' (o commit das ferramentas ainda não existe)'}.
- **Central pública:** `central-publica` `{pubs['central-publica']}`, `central-publica-work` `{pubs['central-publica-work']}`, `central-publica-bancada` `{pubs['central-publica-bancada']}`.

## O que não é da custódia, pelo handoff da v419 (sha16 `{sha(handoff)[:16]}`)

- **A Bancada.** O B(n) da v419 não rodou, e os três recibos não existem. O operador decidiu publicar já: «{fala_txt}» (`{fala_bn.name}`, sha16 `{bnd['ordem_sha256'][:16]}`; decisão `BN_DISPENSADO_v419.json`, sha16 `{sha(bn)[:16]}`, só para a v419). Pela fala, a passagem da Bancada para a v419 vem depois da publicação, e é o operador quem a envia. Este aviso não pede nada da Bancada; a custódia não liga, não para e não aplica nada nela.
- **O app.** A release instalada é a {app_rel}. A custódia pediu a v419 ao dono do app pelo quadro (evento {ev_a1}); o pipeline é dele, e a custódia só confere. A medida final da custódia (C19) espera essa release.
- **A Interface do Um.** Ela lê a chave publicada da v419. Pelo handoff, é o executor quem a aponta para essa chave; a custódia não toca a Interface.

## Para você saber

1. **Os filmes do Um.** Nada mudou: a subida segue pronta em seco (004), esperando a palavra do operador dada a esta sessão.{linha_005}{linha_lake}

Fontes desta mensagem, lidas por script: o selo do Nós; o git do espelho, da Central e da Central pública; o recibo do E18 e o pedido do A1; a decisão do B(n) e a fala do operador, por sha256; o quadro do organismo; o livro do quadro do programa (evento {ev_app418['seq']}).
"""
assert "<<" not in T
print(T)
print("---- %d bytes" % len(T.encode("utf-8")))
if not APLICAR:
    print("MODO SECO: nada foi gravado nem anotado (use --aplicar)")
    sys.exit(0)
msg_p = D / "006_CUSTODIA.md"
assert not msg_p.exists(), "006_CUSTODIA.md já existe: correção vai AO LADO, em arquivo novo"
tmp = msg_p.with_name(msg_p.name + ".tmp")
tmp.write_bytes(T.encode("utf-8"))
assert tmp.stat().st_size == len(T.encode("utf-8")) > 1500
os.replace(tmp, msg_p)
dados = {"de": "claude-site-custodia", "para": "codex-um-interface", "cc": "claude-c1", "canal": str(msg_p), "sha256": sha(msg_p), "unidade": UNIDADE,
         "nota": ("006. A v419 está publicada (espelho %s, manifesto de conferência %s, site subido, Central %s e %s, Central pública). A Bancada: "
                  "B(n) dispensado pelo operador só para a v419; pela fala dele, a passagem vem depois da publicação e é ele quem a envia; este aviso "
                  "não pede nada da Bancada. O app (pedido no evento %s) e o apontamento da Interface são do executor, pelo handoff.")
         % (c_cust, c_man, cc_cust, cc_ferr, ev_a1)}
r = subprocess.run([PY, "-X", "utf8", str(PROG / "iald.py"), "anotar", "--quem", "claude-site-custodia", "--tipo", "DA_CUSTODIA", "--unidade", UNIDADE,
                    "--dados", json.dumps(dados, ensure_ascii=False)], capture_output=True, timeout=120)
saida = r.stdout.decode("utf-8", "replace").strip()
print("quadro rc %d: %s %s" % (r.returncode, saida[-300:], r.stderr.decode("utf-8", "replace").strip()[-300:]))
recibo = D / "006_RECIBO_QUADRO.json"
assert not recibo.exists()
tmp = recibo.with_name(recibo.name + ".tmp")
tmp.write_text(json.dumps({"esquema": "canal_custodia_bancada/1", "quando": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "msg": str(msg_p),
                           "msg_sha256": sha(msg_p), "eventos": [{"tipo": "DA_CUSTODIA", "unidade": UNIDADE, "rc": r.returncode, "saida": saida}]},
                          ensure_ascii=False, indent=1), encoding="utf-8")
os.replace(tmp, recibo)
if r.returncode != 0:
    sys.exit("a anotação no quadro falhou: a mensagem está gravada, o evento não")
print("gravados", msg_p.name, "sha16", sha(msg_p)[:16], "e", recibo.name)
