# -*- coding: utf-8 -*-
r"""Registra no espelho o depósito da v418 no Zenodo (10.5281/zenodo.25323286), feito pelo operador em 2026-12-17 DEPOIS do commit e do push
da custódia (fala por bytes: work\cunhagens_13out\OPERADOR_17dez_pode_seguir_ate_o_fim_zenodo_publicado_v418_doi_25323286_verbatim.txt, sha16 lido abaixo).
Moldes: work\zenodo_v417_01dez\registrar_zenodo_v417.py (a estrutura) e work\zenodo_v413_21nov\registrar_zenodo_v413.py (o depósito depois
da custódia, com as duas portas da pasta do Um conferidas por commit). O que muda é medido, não presumido. Custódia v418, claude-site-custodia.
1. LÊ o registro público (API) e compara cada md5 com o local: os 14 do Nós (selados) e as 2 portas, cada uma com o commit do espelho que traz
   os bytes depositados. PARA se algum divergir ou se o registro não for o esperado.
2. Edita o CITATION.cff (o depósito vira v418; o anterior vira «versão anterior»; a «versão anterior» de hoje passa a «anterior mais antiga»),
   com a versão, o DOI, a data e o pino dos depósitos anteriores LIDOS do próprio CITATION.cff, e ACRESCENTA a entrada ao LEDGER.md (só
   acréscimo). Números do kernel lidos do PRIMORDIAL e do README, nunca digitados.
3. Backup de BYTES antes de tocar; temporário, conferência de tamanho, os.replace. Sem --aplicar nada é escrito (modo seco: mostra o diff)."""
import difflib, hashlib, json, os, re, subprocess, sys, time, urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import h0dn, textos  # noqa: E402

APLICAR = "--aplicar" in sys.argv
TB = Path(r"C:\IALD\Artigo\the_boundary")
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um") / "N\u00f3s"
W = Path(__file__).resolve().parent
REC = "25323286"
DOI = "10.5281/zenodo.25323286"
DATA = "2026-12-17"
V = "v418"
CONCEITO = "10.5281/zenodo.20999494"
PASTA_UM = "Um (absoluto) \u2014 Grande Atrator"
VERB = Path(r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_17dez_pode_seguir_ate_o_fim_zenodo_publicado_v418_doi_25323286_verbatim.txt")
assert VERB.is_file()
VERB16 = hashlib.sha256(VERB.read_bytes()).hexdigest()[:16]
assert DOI in VERB.read_text(encoding="utf-8"), "a fala do operador não traz o DOI"
DO_NOS = ["A_PROVA_DA_QG_TGL_arvore.md", "DESENHO_DO_FECHAMENTO_QG.md", "MEMORIA_DA_LINHAGEM.md", "um.py", "um_absoluto.json",
          "um_absoluto_en.txt", "um_absoluto_forma_canonica.md", "um_absoluto_manifest.md", "um_absoluto_pilar_quantico.json", "um_absoluto_pt.pdf",
          "um_absoluto_pt.txt", "um_absoluto_selo.json", "um_absoluto_selo_acom.json"]     # a lista que a frase do LEDGER enumera; conferida abaixo (v418: o operador depositou 13 do Nós; o um_absoluto_en.pdf selado não está no registro, e a frase diz isso)


def md5(b):
    return hashlib.md5(b).hexdigest()


def md5_arquivo(p):
    h = hashlib.md5()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def git(*a):
    r = subprocess.run(["git", "--no-optional-locks", "-C", str(TB), *a], capture_output=True)
    return r.returncode, r.stdout


# ---------- 1. o registro público, lido por script
req = urllib.request.Request("https://zenodo.org/api/records/" + REC, headers={"User-Agent": "curl/8.9.1"})
rec = json.loads(urllib.request.urlopen(req, timeout=60).read().decode("utf-8"))
assert rec["doi"] == DOI, rec["doi"]
assert rec["conceptdoi"] == CONCEITO, rec["conceptdoi"]
md = rec["metadata"]
assert md["version"].replace(" ", "").lower().lstrip("v") == V[1:], md["version"]
assert md["publication_date"] == DATA, md["publication_date"]
assert md["access_right"] == "open" and md["resource_type"]["type"] == "dataset"
assert md["title"] == "Um: Absoluto", md["title"]
zen = {f["key"]: f["checksum"].split(":", 1)[1] for f in rec["files"]}
N = len(zen)
portas_dep = sorted(k for k in zen if k.startswith("PORTA"))
do_nos = sorted(k for k in zen if not k.startswith("PORTA"))
assert do_nos == sorted(DO_NOS) and portas_dep == ["PORTA.json", "PORTA.md"], (do_nos, portas_dep)
N_NOS, N_PORTA = len(do_nos), len(portas_dep)
selo = json.loads((NOS / "um_absoluto_selo.json").read_text(encoding="utf-8"))
assert selo["um_version"] == V
pin = selo["sha256"]["um.py"]
incons = [nome for nome in do_nos if not ((NOS / nome).is_file() and md5_arquivo(NOS / nome) == zen[nome])]
assert not incons, ("o depósito NÃO é o que o Nós tem: " + ", ".join(incons))
assert hashlib.sha256((NOS / "um.py").read_bytes()).hexdigest() == pin
commit_portas, assunto = {}, {}
for nome in portas_dep:
    rel = PASTA_UM + "/" + nome
    rc, out = git("log", "--format=%h", "--abbrev=8", "--", rel)
    achado = None
    for c in reversed(out.decode().split()):                 # do mais antigo ao mais novo: o primeiro commit com os bytes depositados
        r2, b = git("show", "%s:%s" % (c, rel))
        if r2 == 0 and md5(b) == zen[nome]:
            achado = c
            break
    assert achado, "a porta depositada %s não bate com nenhum commit do espelho" % nome
    commit_portas[nome] = achado
    assunto[nome] = git("log", "-1", "--format=%s", achado)[1].decode("utf-8", "replace").strip()
cm_md, cm_json = commit_portas["PORTA.md"], commit_portas["PORTA.json"]
# o que cada commit é, lido do assunto dele (nunca digitado)
assert assunto["PORTA.md"].startswith("custodia(%s):" % V), assunto["PORTA.md"][:80]
assert assunto["PORTA.json"].startswith("conferencia(%s):" % V), assunto["PORTA.json"][:80]
cm = "(PORTA.md as of commit %s, PORTA.json as of commit %s)" % (cm_md, cm_json)
print("registro Zenodo conferido por script: %d do Nós + %d portas (commit %s / %s) com md5 igual ao da API" % (N_NOS, N_PORTA, cm_md, cm_json))

# ---------- números do kernel, lidos do PRIMORDIAL e do README (nunca digitados)
prim = json.loads((TB / "PRIMORDIAL.json").read_text(encoding="utf-8-sig"))
decl = prim["itens"]["kernel.declaracoes"]["valor"]
cab = (TB / "README.md").read_text(encoding="utf-8")
m_esc = re.search(r"ladder (\d+)/(\d+)", cab)
assert m_esc and m_esc.group(1) == m_esc.group(2), "escada não lida do README"
ESC = m_esc.group(1)
assert prim["versao"] == V, prim["versao"]
print("PRIMORDIAL: declarações", decl, "| escada (README):", ESC)

# ---------- 2. CITATION.cff
cff_p = TB / "CITATION.cff"
b0 = cff_p.read_bytes()
t = b0.decode("utf-8")
assert "\r\n" not in t
# os depósitos anteriores, LIDOS do próprio CITATION.cff (L16: nada de DOI digitado)
m_cab = re.search(r'version: "(v\d+)"\ndate-released: "([0-9-]{10})"\ndoi: "(10\.5281/zenodo\.\d+)"', t)
assert m_cab, "cabeçalho do depósito corrente não encontrado"
VANT, DATA_ANT, DOI_ANT = m_cab.groups()
assert VANT != V and DOI_ANT != DOI, "o CITATION.cff já cita este depósito"
m_prev = re.search(r'  - type: doi\n    value: "(10\.5281/zenodo\.\d+)"\n    description: "the previous Zenodo version: (v\d+),', t)
assert m_prev, "a entrada «the previous Zenodo version» não foi encontrada"
DOI_ANT2, VANT2 = m_prev.groups()
print("depósito corrente no CITATION: %s (%s, %s) | versão anterior de hoje: %s (%s)" % (VANT, DOI_ANT, DATA_ANT, VANT2, DOI_ANT2))


def uma(texto, a, b, rot):
    assert texto.count(a) == 1, (rot, texto.count(a))
    return texto.replace(a, b)


novo = t
novo = uma(novo, "The DOI below resolves to the deposited %s, byte-identical to the %s seal" % (VANT, VANT),
           "The DOI below resolves to the deposited %s, byte-identical to the %s seal" % (V, V), "message")
novo = novo.replace(m_cab.group(0), 'version: "%s"\ndate-released: "%s"\ndoi: "%s"' % (V, DATA, DOI), 1)
antigo_dep = re.search(r'  - type: doi\n    value: "%s"\n    description: "Zenodo deposit of %s, deposited %s \(byte-identical to the seal: um\.py sha256 ([0-9a-f]{16})…[^\n]*\n'
                       % (re.escape(DOI_ANT), VANT, DATA_ANT), novo)
assert antigo_dep, "entrada do depósito anterior não encontrada"
PIN_ANT = antigo_dep.group(1)
novo_dep = ('  - type: doi\n    value: "%s"\n    description: "Zenodo deposit of %s, deposited %s (byte-identical to the seal: um.py sha256 %s…; the %d deposited '
            'files matched by md5, read from the public record: %d to the Nós and %d doors to the folder «%s» of the repository %s)"\n'
            % (DOI, V, DATA, pin[:16], N, N_NOS, N_PORTA, PASTA_UM, cm))
novo = novo.replace(antigo_dep.group(0), novo_dep, 1)
a_ant = '  - type: doi\n    value: "%s"\n    description: "the previous Zenodo version: %s,' % (DOI_ANT2, VANT2)
b_ant = ('  - type: doi\n    value: "%s"\n    description: "the previous Zenodo version: %s, deposited %s (um.py sha256 %s…)"\n'
         '  - type: doi\n    value: "%s"\n    description: "an earlier Zenodo version: %s,' % (DOI_ANT, VANT, DATA_ANT, PIN_ANT, DOI_ANT2, VANT2))
novo = uma(novo, a_ant, b_ant, "anterior")
m_est = re.search(r"\(%s on ([0-9-]{10}); the Zenodo deposit holds %s\)" % (V, VANT), novo)
assert m_est, "descrição do ESTADO_ATUAL não encontrada"
novo = novo.replace(m_est.group(0), "(%s on %s; the Zenodo deposit holds %s)" % (V, m_est.group(1), V), 1)
novo = uma(novo, "the Zenodo deposit %s holds %s (%s…)" % (DOI_ANT, VANT, PIN_ANT), "the Zenodo deposit %s holds %s (%s…, the same pin)" % (DOI, V, pin[:16]), "pino")
m_abs = re.search(r"\(at %s:(\s+)ladder(\s+)of(\s+)(\d+)/(\d+)(\s+)theorems(\s+)clean,(\s+)(\d+)(\s+)audited(\s+)declarations,"
                  r"(\s+axioms\s+in\s+\{propext,\s+Classical\.choice,\s+Quot\.sound\},\s+zero\s+sorry;\s+the\s+previous\s+deposit,\s+)(v\d+)"
                  r"(,\s+had\s+a\s+ladder\s+of\s+)(\d+)/(\d+)(\s+and\s+)(\d+)(\s+audited\s+declarations\))" % VANT, novo)
assert m_abs and m_abs.group(4) == m_abs.group(5), "resumo (abstract) do depósito anterior não encontrado"
g = m_abs.groups()
esc_ant, decl_ant = g[3], g[8]
assert g[12] == VANT2, ("o resumo citava outro depósito anterior", g[12])
novo_abs = ("(at %s:%sladder%sof%s%s/%s%stheorems%sclean,%s%d%saudited%sdeclarations,%s%s%s%s/%s%s%s%s"
            % (V, g[0], g[1], g[2], ESC, ESC, g[5], g[6], g[7], decl, g[9], g[10], g[11], VANT, g[13], esc_ant, esc_ant, g[16], decl_ant, g[18]))
novo = novo.replace(m_abs.group(0), novo_abs, 1)
assert "holds %s" % VANT not in novo and "deposited %s," % VANT not in novo.replace("the previous Zenodo version: %s, deposited" % VANT, "")
dep = re.search(r"Zenodo deposit of (v\d+), deposited (\d{4}-\d\d-\d\d) \(byte-identical to the seal: um\.py sha256 ([0-9a-f]{16})", novo)
assert dep and dep.groups() == (V, DATA, pin[:16]), dep and dep.groups()
assert textos.deposito_zenodo.__doc__                                       # a função que todos os geradores usam para ler esta linha
resumo = re.search(r"^abstract: >\n((?:  [^\n]*\n)+)", novo, re.M).group(1)
resumo_1 = " ".join(x.strip() for x in resumo.splitlines())
v_res = h0dn.f67(resumo_1) + [("portao", x) for x in textos.portao(resumo_1, {pin[:16], pin}, rotulo="cff:abstract")]
assert not v_res, v_res
try:
    import yaml
    y = yaml.safe_load(novo)
    assert y["doi"] == DOI and y["version"] == V, "o YAML lido não traz o esperado"
    print("YAML do CITATION.cff novo: lê (doi %s, version %s)" % (y["doi"], y["version"]))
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
    "**[%s](https://doi.org/%s)** (concept DOI %s, all versions; record title «Um: Absoluto», version «%s», published %s, open access). "
    "The %d deposited files are byte-identical by md5, read from the public record (API) and recomputed here: %d to the Nós (`um.py` sha256 `%s…`, the seal, "
    "the ACOM seal, the core, the articles PT/EN (the EN article as text; its PDF, sealed in the Nós, is not in this deposit), the canonical form, the manifest, the quantum pillar, the lineage diary, the design and the proof tree) and "
    "%d doors (`PORTA.md`, `PORTA.json`) to the folder «%s» of this repository (`PORTA.md` as of commit `%s`, the custody commit of %s; `PORTA.json` as of "
    "commit `%s`, the commit of the conference manifest of %s). The previous deposit holds %s (%s). `CITATION.cff` now cites %s; the site links to the latest "
    "version. A deposit is an archive, not accreditation; the deposit does not move the gate.\n"
    % (V, DATA, V, DATA, V, DOI, DOI, CONCEITO, md["version"], DATA, N, N_NOS, pin[:16], N_PORTA, PASTA_UM, cm_md, V, cm_json, V, VANT, DOI_ANT, V))
v = textos.portao(entrada, conhecidos={pin[:16], pin}, rotulo="ledger:zenodo_%s" % V)
assert not v, v
lnovo = lt.rstrip("\n") + "\n" + entrada

print("aviso do operador: %s (sha16 %s)" % (VERB.name, VERB16))
for nome, a, b in (("CITATION.cff", t, novo), ("LEDGER.md (só acréscimo)", lt, lnovo)):
    d = [x for x in difflib.unified_diff(a.splitlines(), b.splitlines(), lineterm="", n=0) if not x.startswith(("---", "+++", "@@"))]
    print("== %s: %d linhas mudam" % (nome, len(d)))
    for x in d[:60]:
        print("  ", x[:420])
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
    assert p.read_bytes() == nb and (len(nb) > len(b_old) or p.name == "CITATION.cff")
    print("gravado", p.name, len(b_old), "->", len(nb), "| backup", bak.name)
json.dump({"doi": DOI, "n_arquivos": N, "do_nos": N_NOS, "portas": {"PORTA.md": cm_md, "PORTA.json": cm_json}, "fala_sha16": VERB16},
          open(W / "REGISTRO_APLICADO_v418.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
