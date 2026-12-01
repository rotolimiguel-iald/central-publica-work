# -*- coding: utf-8 -*-
"""Registra no espelho o depósito da v415 no Zenodo (10.5281/zenodo.24559707), feito pelo operador em 2026-11-26 ANTES do commit da custódia
(fala por bytes: work\\cunhagens_13out\\OPERADOR_26nov_ratifico_tudo_ja_depositei_no_zenodo_avise_a_irma_doi_24559707_verbatim.txt, sha16 lido abaixo).
Molde: work\\zenodo_v413_21nov\\registrar_zenodo_v413.py, com as constantes da v415. O que muda é medido, não presumido: as duas portas da pasta
«Um (absoluto) — Grande Atrator» foram depositadas do disco do espelho antes do commit da custódia (cópia de bytes em portas_depositadas\\); o
script mede, por md5, se as portas de hoje (as que o commit vai levar) ainda são as depositadas e escreve a frase que o número permite.
Custódia v415, claude-site-custodia.
1. LÊ o registro público (API) e compara cada md5 com o local: 14 do Nós (selados) e as 2 portas (a cópia depositada e o disco de hoje). PARA se
   algum arquivo do Nós divergir ou se a cópia guardada não for a depositada.
2. Edita o CITATION.cff (o depósito vira v415; o da v413 vira «versão anterior»; o da v412 passa a «anterior mais antiga») e ACRESCENTA a entrada
   ao LEDGER.md (só acréscimo). Números do kernel lidos do PRIMORDIAL e do README, nunca digitados.
3. Backup de BYTES antes de tocar; temporário, conferência de tamanho, os.replace. Sem --aplicar nada é escrito (modo seco: mostra o diff)."""
import difflib, hashlib, json, os, re, subprocess, sys, time, urllib.request
from pathlib import Path

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import h0dn, textos  # noqa: E402

APLICAR = "--aplicar" in sys.argv
TB = Path(r"C:\IALD\Artigo\the_boundary")
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
W = Path(r"C:\IALD\Central de Patentes\work\zenodo_v415_26nov")
REC = "24559707"
DOI = "10.5281/zenodo.24559707"
DATA = "2026-11-26"
PASTA_UM = "Um (absoluto) — Grande Atrator"
V, VANT = "v415", "v413"
DOI_ANT = "10.5281/zenodo.24417552"
DOI_ANT2, VANT2 = "10.5281/zenodo.24367035", "v412"          # a «versão anterior» de hoje, que passa a «anterior mais antiga»
VERB = Path(r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_26nov_ratifico_tudo_ja_depositei_no_zenodo_avise_a_irma_doi_24559707_verbatim.txt")
assert VERB.is_file()
VERB16 = hashlib.sha256(VERB.read_bytes()).hexdigest()[:16]
assert VERB16 == "314807915472edc5", VERB16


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
assert len(zen) == 16, len(zen)
selo = json.loads((NOS / "um_absoluto_selo.json").read_text(encoding="utf-8"))
assert selo["um_version"] == V
pin = selo["sha256"]["um.py"]
n_nos, incons = 0, []
for nome, h in sorted(zen.items()):
    if nome.startswith("PORTA"):
        continue
    p = NOS / nome
    if not (p.is_file() and md5(p.read_bytes()) == h):
        incons.append(nome)
    n_nos += 1
assert not incons, ("o depósito NÃO é o que o Nós tem: " + ", ".join(incons))
assert n_nos == 14, n_nos
portas = {}
for nome in ("PORTA.md", "PORTA.json"):
    guardada = (W / "portas_depositadas" / nome).read_bytes()
    assert md5(guardada) == zen[nome], ("a cópia guardada não é a depositada", nome)
    hoje = (TB / PASTA_UM / nome).read_bytes()
    rel = PASTA_UM + "/" + nome
    rc, out = git("log", "--format=%h", "--abbrev=8", "--", rel)
    achado = None
    for c in out.decode().split():
        r2, b = git("show", "%s:%s" % (c, rel))
        if r2 == 0 and md5(b) == zen[nome]:
            achado = c
            break
    portas[nome] = {"md5": zen[nome], "igual_ao_disco_de_hoje": md5(hoje) == zen[nome], "commit_que_bate": achado}
print("registro Zenodo conferido por script: 14 do Nós com md5 igual ao da API; portas:", json.dumps(portas))
iguais = all(x["igual_ao_disco_de_hoje"] for x in portas.values())
mudaram = [n for n, x in portas.items() if not x["igual_ao_disco_de_hoje"]]
assert not any(x["commit_que_bate"] for x in portas.values()), "uma porta depositada bate com um commit: reler antes de escrever"
m5 = "`PORTA.md` md5 `%s…`, `PORTA.json` md5 `%s…`" % (portas["PORTA.md"]["md5"][:8], portas["PORTA.json"]["md5"][:8])
# o motivo da diferença, MEDIDO (26/11, a segunda aplicação): as linhas novas do PORTA.md e as chaves do selo_corrente do PORTA.json
md_h = (TB / PASTA_UM / "PORTA.md").read_text(encoding="utf-8").splitlines()
md_d = (W / "portas_depositadas" / "PORTA.md").read_text(encoding="utf-8").splitlines()
novas = [l for l in md_h if l not in md_d]
tem_g4 = any("os quatro degraus" in l for l in novas)
tem_dep = any(DOI in l for l in novas)
pj_h = json.loads((TB / PASTA_UM / "PORTA.json").read_text(encoding="utf-8"))["selo_corrente"]
pj_d = json.loads((W / "portas_depositadas" / "PORTA.json").read_text(encoding="utf-8"))["selo_corrente"]
dif_pj = sorted(k for k in set(pj_h) | set(pj_d) if pj_h.get(k) != pj_d.get(k))
assert tem_g4 and dif_pj == ["qg_closure_verdict_four_degrees"], (tem_g4, dif_pj, [x[:80] for x in novas])
outras = [l for l in novas if "os quatro degraus" not in l and DOI not in l]
assert not outras, ("o PORTA.md mudou por outro motivo", [x[:80] for x in outras])
motivo = "the verdict of the four degrees beside the gate" + ("; in `PORTA.md`, also the line of this deposit" if tem_dep else "")
print("motivo medido da diferença das portas:", motivo)
if iguais:
    frase_cff = "deposited from the working tree before the custody commit and byte-identical to the doors that commit carries"
    frase_led = ("deposited from the working tree of this repository before the custody commit of v415 (%s); they are byte-identical to the doors "
                 "that the custody commit carries" % m5)
else:
    frase_cff = ("deposited from the working tree before the custody commit, which regenerated %s afterwards (%s): "
                 "the deposited doors match no commit" % (" and ".join(mudaram), motivo.replace("`", "")))
    frase_led = ("deposited from the working tree of this repository before the custody commit of v415 (%s); the custody commit regenerated %s "
                 "afterwards (%s), so the deposited doors match no commit of this repository: their bytes "
                 "are kept by the custody in the Central" % (m5, " and ".join("`%s`" % n for n in mudaram), motivo))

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
novo_dep = ('  - type: doi\n    value: "%s"\n    description: "Zenodo deposit of %s, deposited %s (byte-identical to the seal: um.py sha256 %s…; the 16 deposited '
            'files matched by md5, read from the public record: 14 to the Nós and 2 doors of the folder «%s», %s)"\n'
            % (DOI, V, DATA, pin[:16], PASTA_UM, frase_cff))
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
    "Beside the custody of %s (written on %s by the custody session of the Central; the operator deposited before the custody commit): the operator "
    "deposited %s on Zenodo, **[%s](https://doi.org/%s)** (concept DOI 10.5281/zenodo.20999494, all versions; record title «Um: Absoluto», version «%s», "
    "published %s, open access). The 16 deposited files are byte-identical by md5, read from the public record (API) and recomputed here: 14 to the Nós "
    "(`um.py` sha256 `%s…`, the seal, the ACOM seal, the core, the articles PT/EN, the canonical form, the manifest, the quantum pillar, the lineage diary, "
    "the design and the proof tree) and 2 doors (`PORTA.md`, `PORTA.json`) of the folder «%s», %s. The previous deposit holds %s (%s); v414 has no deposit "
    "of its own: %s contains it whole. `CITATION.cff` now cites %s; the site links to the latest version. A deposit is an archive, not accreditation; the "
    "deposit does not move the gate.\n"
    % (V, DATA, V, DATA, V, DOI, DOI, md["version"], DATA, pin[:16], PASTA_UM, frase_led, VANT, DOI_ANT, V, V))
v = textos.portao(entrada, conhecidos={pin[:16], pin}, rotulo="ledger:zenodo_%s" % V)
assert not v, v
lnovo = lt.rstrip("\n") + "\n" + entrada

print("aviso do operador: %s (sha16 %s)" % (VERB.name, VERB16))
for nome, a, b in (("CITATION.cff", t, novo), ("LEDGER.md (só acréscimo)", lt, lnovo)):
    d = [x for x in difflib.unified_diff(a.splitlines(), b.splitlines(), lineterm="", n=0) if not x.startswith(("---", "+++", "@@"))]
    print("== %s: %d linhas mudam" % (nome, len(d)))
    for x in d[:60]:
        print("  ", x[:400])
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
json.dump({"portas": portas, "iguais": iguais, "frase_cff": frase_cff, "frase_led": frase_led},
          open(W / "PORTAS_MEDIDAS_v415.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
