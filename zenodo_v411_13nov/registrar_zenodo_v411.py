# -*- coding: utf-8 -*-
"""Registra no espelho o depósito da v411 no Zenodo (10.5281/zenodo.24196546), feito pelo operador em 2026-11-13 (aviso citado por data e
sha16 392c8830fbfcb457: work\\zenodo_v411_13nov\\OPERADOR_13nov_publicado_no_nosso_zenodo_v411_verbatim.txt).
Molde: work\\zenodo_v409_08nov\\registrar_zenodo_v409.py (commit fdabff28 do espelho, zenodo(v409)). Custódia v411, claude-site-custodia.

1. LÊ o registro público (API do Zenodo) por script e compara cada checksum md5 com o arquivo local (13 do Nós + 2 portas da pasta
   «Um (absoluto) — Grande Atrator» do espelho, por commit); qualquer divergência PARA, visível.
2. Edita o CITATION.cff (o depósito vira v411; o da v409 vira «versão anterior») e ACRESCENTA a entrada ao LEDGER.md (só acréscimo).
   AO LADO do molde: a frase do resumo que dizia que β_TGL a 5 sigma estava pendente (falsa desde a abertura de 12/11) é trocada pelo
   painel RATIFICADO do README (marcador README_PAINEL_H0DN do handoff da v411), transliterado para ASCII por mapa mecânico e conferido
   (F67, números do registro, portão). Nenhuma palavra nova.
3. Backup de BYTES antes de tocar; temporário, conferência de tamanho, os.replace. Sem --aplicar nada é escrito (modo seco: mostra o diff)."""
import difflib, hashlib, json, os, re, subprocess, sys, time, urllib.request
from pathlib import Path

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import h0dn, textos  # noqa: E402  (o portão de texto e a F67 da G1)

APLICAR = "--aplicar" in sys.argv
TB = Path(r"C:\IALD\Artigo\the_boundary")
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
W = Path(r"C:\IALD\Central de Patentes\work\zenodo_v411_13nov")
REC = "24196546"
DOI = "10.5281/zenodo.24196546"
DATA = "2026-11-13"
PASTA_UM = "Um (absoluto) — Grande Atrator"
V, VANT = "v411", "v409"
DOI_ANT = "10.5281/zenodo.24053883"


def md5(b):
    return hashlib.md5(b).hexdigest()


def git(*a):
    r = subprocess.run(["git", "-C", str(TB), *a], capture_output=True)
    return r.returncode, r.stdout


# ---------- 1. o registro público, lido por script
req = urllib.request.Request("https://zenodo.org/api/records/" + REC, headers={"User-Agent": "iald-custodia/1.0"})
rec = json.loads(urllib.request.urlopen(req, timeout=60).read().decode("utf-8"))
assert rec["doi"] == DOI, rec["doi"]
assert rec["conceptdoi"] == "10.5281/zenodo.20999494", rec["conceptdoi"]
md = rec["metadata"]
assert md["version"].replace(" ", "").lower().lstrip("v") == V[1:], md["version"]
assert md["publication_date"] == DATA, md["publication_date"]
assert md["access_right"] == "open" and md["resource_type"]["type"] == "dataset"
zen = {f["key"]: f["checksum"].split(":", 1)[1] for f in rec["files"]}
assert len(zen) == 15, len(zen)
selo = json.loads((NOS / "um_absoluto_selo.json").read_text(encoding="utf-8"))
assert selo["um_version"] == V
pin = selo["sha256"]["um.py"]
n_nos, n_porta, incons = 0, 0, []
for nome, h in sorted(zen.items()):
    if nome.startswith("PORTA"):
        continue
    p = NOS / nome
    if not (p.is_file() and md5(p.read_bytes()) == h):
        incons.append(nome)
    n_nos += 1
commit_portas = {}
for nome in ("PORTA.md", "PORTA.json"):
    rel = PASTA_UM + "/" + nome
    rc, out = git("log", "--format=%h", "--abbrev=8", "--", rel)
    achado = None
    for c in reversed(out.decode().split()):                 # do mais antigo ao mais novo: o primeiro commit com os bytes depositados
        r2, b = git("show", "%s:%s" % (c, rel))
        if r2 == 0 and md5(b) == zen[nome]:
            achado = c
            break
    if not achado:
        incons.append(nome)
    commit_portas[nome] = achado
    n_porta += 1
assert not incons, ("o depósito NÃO é o que o repositório tem: " + ", ".join(incons))
assert (n_nos, n_porta) == (13, 2)
cm_md, cm_json = commit_portas["PORTA.md"], commit_portas["PORTA.json"]
cm = "(PORTA.md as of commit %s, PORTA.json as of commit %s)" % (cm_md, cm_json)
print("registro Zenodo conferido por script: 13 do Nós + 2 portas (commit %s / %s) com md5 igual ao da API" % (cm_md, cm_json))

# ---------- números do kernel, lidos do PRIMORDIAL e do README (nunca digitados)
prim = json.loads((TB / "PRIMORDIAL.json").read_text(encoding="utf-8-sig"))
it = prim["itens"]
decl = it["kernel.declaracoes"]["valor"]
cab = (TB / "README.md").read_text(encoding="utf-8")
m_esc = re.search(r"ladder (\d+)/(\d+)", cab)
assert m_esc and m_esc.group(1) == m_esc.group(2), "escada não lida do README"
ESC = m_esc.group(1)
print("PRIMORDIAL: declarações", decl, "| escada (README):", ESC)

# ---------- o painel ratificado, do handoff, transliterado para ASCII por mapa mecânico
ho = (NOS / ("HANDOFF_%s_CUSTODIA.md" % V)).read_text(encoding="utf-8")
mp = re.search(r"<!-- INICIO_README_PAINEL_H0DN_%s -->\n(.*?)\n<!-- FIM_README_PAINEL_H0DN_%s -->" % (V, V), ho, flags=re.S)
assert mp, "marcador README_PAINEL_H0DN ausente no handoff - PARAR"
painel_en = mp.group(1).split("\n")[0]
assert painel_en.startswith("> **Hubble-ratio test H0DN × BG1**") and painel_en.endswith("none falsified."), painel_en[:80]
MAPA = [("> ", ""), ("**", ""), ("β = α√e", "beta = alpha*sqrt(e)"), ("β_TGL", "beta_TGL"), ("ΛCDM", "LCDM"), ("×", "x"), ("−", "-"), ("σ", " sigma")]
painel_ascii = painel_en
for a, b in MAPA:
    painel_ascii = painel_ascii.replace(a, b)
assert painel_ascii.isascii(), [c for c in painel_ascii if ord(c) > 127]
core = json.loads((NOS / "um_absoluto.json").read_text(encoding="utf-8"))["core"]
nome_reg, reg = h0dn.registro_aberto(core)
Vh = h0dn.valores(reg)
viol = h0dn.f67(painel_ascii) + [("portao", x) for x in textos.portao(painel_ascii, set(), rotulo="cff:abstract")]
assert not viol, viol
for num in ("6.11", "-0.61", "4.38"):
    assert num in painel_ascii
assert abs(Vh["primario"]["z_null"] - 6.11) < 0.005 and abs(Vh["primario"]["z_tgl"] + 0.61) < 0.005 and abs(Vh["cefeidas_livres"]["z_null"] - 4.38) < 0.005
print("painel ratificado em ASCII (%d B; F67 e portão: 0 violações; números do registro %s):\n   %s" % (len(painel_ascii), nome_reg, painel_ascii))

# ---------- 2. CITATION.cff
cff_p = TB / "CITATION.cff"
b0 = cff_p.read_bytes()
t = b0.decode("utf-8")
assert "\r\n" not in t


def uma(texto, a, b, rot):
    assert texto.count(a) == 1, (rot, texto.count(a))
    return texto.replace(a, b)


novo = t
novo = uma(novo, "The DOI below resolves to the deposited %s, byte-identical to the %s seal" % (VANT, VANT),
           "The DOI below resolves to the deposited %s, byte-identical to the %s seal" % (V, V), "message")
m_cab = re.search(r'version: "%s"\ndate-released: "([0-9-]{10})"\ndoi: "%s"' % (VANT, re.escape(DOI_ANT)), novo)
assert m_cab, "cabeçalho do depósito anterior não encontrado"
DATA_ANT = m_cab.group(1)
novo = novo.replace(m_cab.group(0), 'version: "%s"\ndate-released: "%s"\ndoi: "%s"' % (V, DATA, DOI), 1)
antigo_dep = re.search(r'  - type: doi\n    value: "%s"\n    description: "Zenodo deposit of %s, deposited %s \(byte-identical to the seal: um\.py sha256 ([0-9a-f]{16})…[^\n]*\n'
                       % (re.escape(DOI_ANT), VANT, DATA_ANT), novo)
assert antigo_dep, "entrada do depósito anterior não encontrada"
PIN_ANT = antigo_dep.group(1)
novo_dep = ('  - type: doi\n    value: "%s"\n    description: "Zenodo deposit of %s, deposited %s (byte-identical to the seal: um.py sha256 %s…; the 15 deposited '
            'files matched by md5, read from the public record: 13 to the Nós and 2 doors to the folder «%s» of the repository %s)"\n'
            % (DOI, V, DATA, pin[:16], PASTA_UM, cm))
novo = novo.replace(antigo_dep.group(0), novo_dep, 1)
# a v409 vira «versão anterior»; a v401 passa a «anterior mais antiga»
a_ant = '  - type: doi\n    value: "10.5281/zenodo.23649800"\n    description: "the previous Zenodo version: v401,'
b_ant = ('  - type: doi\n    value: "%s"\n    description: "the previous Zenodo version: %s, deposited %s (um.py sha256 %s…)"\n'
         '  - type: doi\n    value: "10.5281/zenodo.23649800"\n    description: "an earlier Zenodo version: v401,' % (DOI_ANT, VANT, DATA_ANT, PIN_ANT))
novo = uma(novo, a_ant, b_ant, "anterior")
m_est = re.search(r"\(%s on ([0-9-]{10}); the Zenodo deposit holds %s\)" % (V, VANT), novo)
assert m_est, "descrição do ESTADO_ATUAL não encontrada"
novo = novo.replace(m_est.group(0), "(%s on %s; the Zenodo deposit holds %s)" % (V, m_est.group(1), V), 1)
novo = uma(novo, "the Zenodo deposit %s holds %s (%s…)" % (DOI_ANT, VANT, PIN_ANT), "the Zenodo deposit %s holds %s (%s…, the same pin)" % (DOI, V, pin[:16]), "pino")
m_abs = re.search(r"\(at %s: ladder of\s+(\d+)/(\d+) theorems clean, (\d+) audited declarations, (axioms in \{propext, Classical\.choice, Quot\.sound\}, zero sorry); the\s+"
                  r"previous deposit, v\d+, had a ladder of \d+/\d+ and \d+ audited declarations\)" % VANT, novo)
assert m_abs and m_abs.group(1) == m_abs.group(2), "resumo (abstract) do depósito anterior não encontrado"
novo = novo.replace(m_abs.group(0), "(at %s: ladder of\n  %s/%s theorems clean, %d audited declarations, %s; the\n  previous deposit, %s, had a ladder of %s/%s and %s audited declarations)"
                    % (V, ESC, ESC, decl, m_abs.group(4), VANT, m_abs.group(1), m_abs.group(1), m_abs.group(3)), 1)
# a frase «pendente» do resumo, falsa desde 12/11: sai; entra o painel ratificado em ASCII (linhas de até ~112 colunas, recuo de 2)
velha = "  confirmation by outside observers (creditation) is refused, and beta_TGL in nature at 5 sigma is pending. The seal\n"
assert novo.count(velha) == 1, "frase «is pending» do resumo não encontrada uma vez"
palavras, linhas, cur = ("confirmation by outside observers (creditation) is refused. " + painel_ascii + " The seal").split(" "), [], "  "
for w in palavras:
    if len(cur) + len(w) + 1 > 114 and cur.strip():
        linhas.append(cur.rstrip())
        cur = "  "
    cur += w + " "
linhas.append(cur.rstrip())
novo = novo.replace(velha, "\n".join(linhas) + "\n", 1)
assert "holds %s" % VANT not in novo and "deposited %s," % VANT not in novo.replace("the previous Zenodo version: %s, deposited" % VANT, "")
assert "is pending" not in novo
dep = re.search(r"Zenodo deposit of (v\d+), deposited (\d{4}-\d\d-\d\d) \(byte-identical to the seal: um\.py sha256 ([0-9a-f]{16})", novo)
assert dep and dep.groups() == (V, DATA, pin[:16]), dep and dep.groups()
# o resumo inteiro (bloco dobrado do YAML) lido como UM bloco: F67 e portão
resumo = re.search(r"^abstract: >\n((?:  [^\n]*\n)+)", novo, re.M).group(1)
resumo_1 = " ".join(x.strip() for x in resumo.splitlines())
v_res = h0dn.f67(resumo_1) + [("portao", x) for x in textos.portao(resumo_1, {pin[:16], pin}, rotulo="cff:abstract")]
assert not v_res, v_res
try:
    import yaml
    y = yaml.safe_load(novo)
    assert y["doi"] == DOI and y["version"] == V and painel_ascii in " ".join(y["abstract"].split()), "o YAML lido não traz o esperado"
    print("YAML do CITATION.cff novo: lê (doi %s, version %s; o resumo traz o painel inteiro)" % (y["doi"], y["version"]))
except ImportError:
    print("(sem PyYAML: a forma do YAML não foi conferida por biblioteca)")

# ---------- 3. LEDGER.md (só acréscimo, no fim)
led_p = TB / "LEDGER.md"
l0 = led_p.read_bytes()
lt = l0.decode("utf-8")
assert "### The Zenodo deposit of %s" % V not in lt
entrada = (
    "\n### The Zenodo deposit of %s (%s)\n\n"
    "Beside the custody of %s (written on %s by the custody session of the Central, after the operator’s deposit): the operator deposited %s on Zenodo, "
    "**[%s](https://doi.org/%s)** (concept DOI 10.5281/zenodo.20999494, all versions; record title «Um: Absoluto», version «%s», published %s, open access). "
    "The 15 deposited files are byte-identical by md5, read from the public record (API) and recomputed here: 13 to the Nós (`um.py` sha256 `%s…`, the seal, the core, "
    "the articles PT/EN, the canonical form, the manifest, the quantum pillar, the lineage diary, the design and the proof tree) and 2 doors (`PORTA.md`, `PORTA.json`) "
    "to the folder «%s» of this repository (`PORTA.md` as of commit `%s`, `PORTA.json` as of commit `%s`: the custody commit of %s). "
    "The previous deposit holds %s (%s). `CITATION.cff` now cites %s; "
    "the site links to the latest version. A deposit is an archive, not accreditation; the gate did not move.\n"
    % (V, DATA, V, DATA, V, DOI, DOI, md["version"], DATA, pin[:16], PASTA_UM, cm_md, cm_json, V, VANT, DOI_ANT, V))
v = textos.portao(entrada, conhecidos={pin[:16], pin}, rotulo="ledger:zenodo_%s" % V)
assert not v, v
lnovo = lt.rstrip("\n") + "\n" + entrada

# ---------- mostra o diff; só grava com --aplicar
for nome, a, b in (("CITATION.cff", t, novo), ("LEDGER.md (só acréscimo)", lt, lnovo)):
    d = [x for x in difflib.unified_diff(a.splitlines(), b.splitlines(), lineterm="", n=0) if not x.startswith(("---", "+++", "@@"))]
    print("== %s: %d linhas mudam" % (nome, len(d)))
    for x in d[:60]:
        print("  ", x[:260])
if not APLICAR:
    print("MODO SECO: nada foi escrito (use --aplicar)")
    sys.exit(0)
ts = time.strftime("%Y%m%d_%H%M%S")
for p, b_old, txt, rot in ((cff_p, b0, novo, "zenodo_%s" % V), (led_p, l0, lnovo, "zenodo_%s" % V)):
    bak = p.with_name(p.name + ".bak_" + ts + "_" + rot)
    bak.write_bytes(b_old)
    assert bak.read_bytes() == b_old
    nb = txt.encode("utf-8")
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_bytes(nb)
    assert tmp.stat().st_size == len(nb)
    os.replace(tmp, p)
    assert p.read_bytes() == nb and len(nb) > len(b_old)
    print("gravado", p.name, len(b_old), "->", len(nb), "| backup", bak.name)
