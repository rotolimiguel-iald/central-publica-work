# -*- coding: utf-8 -*-
"""promover_custodia_v413.py -- gerencia c1, 21/11/2026: promove os depositos da custodia da v413 (C13/C16) da fila da memoria, no precedente da
v412 (19/11): (1) os SETE de topico, por `memoria.py promover <id> --para <topico>` (backup de bytes, append AO LADO, re-pino); (2) RECUSA a troca
«custodiado» da linha do indice (a «publicada» a contem; precedente v402/v412); (3) promove a troca «publicada» ao MEMORY_2.md (o deposito,
verbatim, com a ANTIGA e a NOVA); (4) com a fila\\PAUSA_VIGIA.json desta gerencia: troca a linha do HANDOFF v413 no MEMORY.md pela forma
PUBLICADA compacta (no molde da v412), a linha da Missao com a v413 PUBLICADA, e comprime a linha do teste H0DN x BG1 (as cifras seguem no N0 da
torre e no topico); as tres antigas VERBATIM ao MEMORY_2.md; confere <= 24.000 B e <= 195 linhas ANTES de escrever; depois `memoria.py pinar`.
Uso: promover_custodia_v413.py [--seco]"""
import json, os, re, subprocess, sys, time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
M = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
MEMPY = M / "fila" / "memoria.py"
PY = r"C:\Python314\python.exe"
SECO = "--seco" in sys.argv
ENV = dict(os.environ, MEMORIA_GERENCIA="claude-c1")
STAMP = time.strftime("%Y%m%d_%H%M%S")
TOPICOS = [("claude-site/20261121_052236_custodia_v413_site_sessao_estado", "site-sessao-estado.md"),
           ("claude-site/20261121_052237_custodia_v413_fronteira_teorica", "tgl-fronteira-teorica.md"),
           ("claude-site/20261121_052237_custodia_v413_central_estado", "central-de-patentes-estado.md"),
           ("claude-site/20261121_052237_custodia_v413_dispositivos", "dispositivos-formula-completa.md"),
           ("claude-site/20261121_052237_custodia_v413_handoff_custodiado", "handoff-v413-custodia.md"),
           ("claude-site/20261121_052433_custodia_v413_publicada_handoff", "handoff-v413-custodia.md"),
           ("claude-site/20261121_052433_custodia_v413_publicada_central", "central-de-patentes-estado.md")]
CUST = "claude-site/20261121_052238_custodia_v413_indice_custodiado"
PUBL = "claude-site/20261121_052433_custodia_v413_indice_publicada"


def mem(*a):
    if SECO:
        print("SECO:", " ".join(a)); return {"ok": True}
    r = subprocess.run([PY, "-B", "-X", "utf8", str(MEMPY)] + list(a), capture_output=True, stdin=subprocess.DEVNULL, env=ENV, timeout=300)
    out = r.stdout.decode("utf-8", "replace")
    try:
        j = json.loads(out)
    except ValueError:
        j = {"ok": False, "erro": out[-400:] + r.stderr.decode("utf-8", "replace")[-400:]}
    assert j.get("ok") is True, (a[:2], j)
    return j


def nl_de(raw):
    return "\r\n" if raw.count(b"\r\n") > raw.count(b"\n") // 2 else "\n"


# o deposito da troca publicada: a NOVA linha proposta (para os numeros)
dep = (M / "fila" / "depositos" / (PUBL + ".md")).read_text(encoding="utf-8")
nova_prop = re.search(r"NOVA:\s*\n(- \[HANDOFF v413 [^\n]+)", dep).group(1)
tb = re.search(r"the_boundary `([0-9a-f]+)`", nova_prop).group(1)
ce = re.search(r"Central `([0-9a-f]+)`", nova_prop).group(1)
cf = re.search(r"conferência final (\d+/\d+)", nova_prop).group(1)
pin = re.search(r"· `([0-9a-f]{16})`$", nova_prop.strip()).group(1)
# (1) os topicos
for i, alvo in TOPICOS:
    j = mem("promover", i, "--para", alvo)
    print("(1) promovido", i.split("/", 1)[1], "->", alvo)
# (2) recusa a «custodiado»
mem("recusar", CUST, "--motivo", "superada pela troca PUBLICADA (%s): a linha do indice recebe so' a PUBLICADA, que contem o CUSTODIADO (precedente da v402 e da v412)" % PUBL)
print("(2) recusado", CUST.split("/", 1)[1])
# (3) a «publicada» ao MEMORY_2.md (verbatim)
mem("promover", PUBL, "--para", "MEMORY_2.md")
print("(3) promovido ao MEMORY_2.md", PUBL.split("/", 1)[1])
# (4) o MEMORY.md
idx, idx2 = M / "MEMORY.md", M / "MEMORY_2.md"
pausa = M / "fila" / "PAUSA_VIGIA.json"
if not SECO:
    assert pausa.is_file() and "claude-c1" in json.loads(pausa.read_text(encoding="utf-8")).get("quem", ""), "sem a pausa da gerencia"
raw = idx.read_bytes(); nl = nl_de(raw); L = raw.decode("utf-8").split(nl)


def um(prefixo):
    ii = [k for k, x in enumerate(L) if x.startswith(prefixo)]
    assert len(ii) == 1, (prefixo, len(ii))
    return ii[0]


TROCAS = [
    ("- [HANDOFF v413 ", "- [HANDOFF v413 — a ponte de Cook–Levin e a inclinação do Nome](handoff-v413-custodia.md) — **21/11: PUBLICADA e CUSTODIADA** (the_boundary `%s`; Central `%s`; conferência final %s) · `%s`" % (tb, ce, cf, pin)),
    ("- [Missão: mover a última flag do um.py]", None),
    ("- **[O TESTE H0DN × BG1 — 5σ (06–13/11)](h0dn-bg1-teste-5sigma-06nov.md)**",
     "- **[O TESTE H0DN × BG1 — 5σ (06–13/11)](h0dn-bg1-teste-5sigma-06nov.md)** — primário 6,11σ contra o nulo e −0,61 contra K; Cefeidas livres 4,38 ao lado; validade, não creditação · íntegra no MEMORY_2.md (movidas 14 e 21/11)"),
]
movidas = []
for pre, nova in TROCAS:
    k = um(pre)
    antiga = L[k]
    if nova is None:
        nova = antiga.replace("18498/18498; custódia em curso**", "18498/18498 e PUBLICADA**")
        assert nova != antiga, "a linha da missao nao tem o trecho esperado"
    for alvo_ in re.findall(r"\]\(([^)]+\.md)\)", antiga):
        assert alvo_ in nova, ("o ponteiro perderia um link", alvo_)
    if pre != "- [HANDOFF v413 ":
        movidas.append(antiga)          # a antiga do HANDOFF v413 ja' esta' verbatim no MEMORY_2.md pelo deposito promovido em (3)
    L[k] = nova
novo = nl.join(L).encode("utf-8")
n_l = len([x for x in L])
print("(4) MEMORY.md: %d B -> %d B; %d linhas (limites 24000 B, 195 linhas)" % (len(raw), len(novo), n_l))
if len(novo) > 24000 or n_l > 196:
    raise SystemExit("RECUSO: passaria do teto; nada escrito no MEMORY.md")
if SECO:
    print("SECO: nada escrito"); sys.exit(0)
raw2 = idx2.read_bytes(); nl2 = nl_de(raw2)
bloco = ("<!-- indice_21nov_movidas_na_publicacao_v413 -->" + nl2 + "- (21/11, gerência c1, regra dos dois arquivos: na troca da linha do HANDOFF v413 para PUBLICADA, estas linhas saíram VERBATIM do MEMORY.md; no índice ficou a forma curta)" + nl2 + nl2.join(movidas))
novo2 = raw2.rstrip(b"\r\n") + (nl2 * 2).encode() + bloco.encode("utf-8") + nl2.encode()
for p, b_, a_ in ((idx2, novo2, raw2), (idx, novo, raw)):
    p.with_name(p.name + ".bak_" + STAMP + "_c1pub").write_bytes(a_)
    tmp = p.with_name(p.name + ".tmp_c1pub"); tmp.write_bytes(b_); assert tmp.read_bytes() == b_; tmp.replace(p)
print("(4) escrito: MEMORY_2.md %d -> %d B; MEMORY.md %d -> %d B (backups .bak_%s_c1pub)" % (len(raw2), len(novo2), len(raw), len(novo), STAMP))
