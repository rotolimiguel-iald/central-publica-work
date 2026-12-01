# -*- coding: utf-8 -*-
"""c1, 26/11/2026: the sealed v415 enters the memory surfaces that did not know it, by ADDITION only (findings L02, L04, L05, L09 and L11 of
the custody's independent verification of 26/11):
  (1) the index tool (..\\atlas_indice.py): the header mold no longer writes a fixed word about the gate and shows both verdicts read from
      the seal; the ledger rows are read by the file stem, so a display name with an escaped underscore is no longer missed;
  (2) TGL_ATLAS.md: a note BESIDE the re-anchor of 26/11 (the word INTOCADO came from the mold and is false for v415), pointers beside the
      blocks written on 25/11 for the candidate, a note beside the v415 row of III.D (75 -> 78 modules) and the record of the seal in section X;
  (3) TGL_CORE_MEMORY.md and the mission topic: the block of the sealed v415.
Every number and hash is read from the files. Byte backups beside each file; temp -> size check -> replace; nothing is removed: after
writing, taking the inserted blocks out gives back the previous bytes.
usage: registrar_v415_selada_nas_superficies_26nov.py [--ensaio]   (--ensaio prints what would be written and writes nothing)"""
import datetime
import glob
import hashlib
import json
import os
import py_compile
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
ENSAIO = "--ensaio" in sys.argv
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
QUANDO = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
C = r"C:\IALD\Central de Patentes"
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
ESP = r"C:\IALD\Artigo\the_boundary"
MEM = r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory"
V5 = os.path.join(C, "work", "cadeia_de_selo", "v415")
TOOL = os.path.join(C, "work", "cadeia_de_selo", "atlas_indice.py")
ATLAS = os.path.join(C, "memory", "TGL_ATLAS.md")
CORE = os.path.join(C, "memory", "TGL_CORE_MEMORY.md")
MISSAO = os.path.join(MEM, "missao-ultima-flag-um-py.md")
CUN = os.path.join(C, "work", "cunhagens_13out")
rd = lambda p: open(p, "rb").read()
sha = lambda b: hashlib.sha256(b).hexdigest()
s16 = lambda p: sha(rd(p))[:16]
br = lambda x, n=2: ("%." + str(n) + "f") % x


def gravar(p, b0, b1, inserted=None):
    """byte backup beside, temp -> size check -> replace; with `inserted`, checks that only additions were made"""
    assert len(b1) > len(b0), p
    if inserted is not None:
        t = b1.decode("utf-8")
        for blk in inserted:
            assert t.count(blk) == 1, "bloco inserido nao e' unico: %r" % blk[:60]
            t = t.replace(blk, "", 1)
        assert t.encode("utf-8") == b0, "a escrita nao e' so' acrescimo: %s" % p
    if ENSAIO:
        print("   [ensaio] %s: %d -> %d B (nada gravado)" % (os.path.basename(p), len(b0), len(b1)))
        return
    bak = p + ".bak_" + STAMP
    assert not os.path.exists(bak)
    with open(bak, "wb") as fh:
        fh.write(b0)
    assert rd(bak) == b0
    with open(p + ".tmp", "wb") as fh:
        fh.write(b1)
    assert os.path.getsize(p + ".tmp") == len(b1)
    os.replace(p + ".tmp", p)
    print("   %s: %d -> %d B | backup %s" % (os.path.basename(p), len(b0), len(b1), os.path.basename(bak)))


# ------------------------------------------------------------------ the facts, read from the files
seal_b = rd(os.path.join(NOS, "um_absoluto_selo.json"))
seal = json.loads(seal_b)
core = json.loads(rd(os.path.join(NOS, "um_absoluto.json")))["core"]
um_b = rd(os.path.join(NOS, "um.py"))
assert seal["um_version"] == "v415" and seal["sha256"]["um.py"] == sha(um_b)
UM16, UMFULL = sha(um_b)[:16], sha(um_b)
GATE, FOUR = seal["qg_closure_verdict"], seal["qg_closure_verdict_four_degrees"]
assert GATE.startswith("TGL_QG_FINAL_PROOF__") and FOUR.startswith("TGL_QG_MODEL_FORMALLY_CLOSED__")
k = seal["estatuto_da_prova_v391"]["prova_1_kernel"]
NT = k["n_theorems_clean"]
assert NT == k["n_theorems_expected"]
km = json.loads(rd(os.path.join(NOS, "tgl_kernel_proof_manifest.json")))
NFF, NAX = len(km.get("formal_files_sha256") or {}), len(km.get("axiom_report") or {})
fp = core["final_proof_v415"]
nat, comp, ev = fp["nature"], fp["computation"], fp["evaluation"]
assert ev["verdict"] == GATE and ev["verdict_four_degrees"] == FOUR and nat["flag"] is True and ev["by_computation"] is True
h0 = core["h0dn_bg1_v411"]
z_free = h0["linha_ao_lado_cefeidas_livres"]["z_null"]
z_prim = nat["z_null"]
assert z_prim >= 5 > z_free
src = um_b.decode("utf-8")
ledger = re.findall(r'^\s+\("(v\d{3})", "[^"]+", "TGLExt/([A-Za-z0-9_]+)\.lean", None, None\),', src, flags=re.M)
strict = re.findall(r'^\s+\("(v\d{3})", "([A-Za-z0-9_]+)", "TGLExt/[A-Za-z0-9_]+\.lean", None, None\),', src, flags=re.M)
m415 = [m for v, m in ledger if v == "v415"]
m414 = [m for v, m in ledger if v == "v414"]
s415 = [m for v, m in strict if v == "v415"]
missed = [m for m in m415 if m not in s415]
KTX = os.path.join(NOS, "tgl_kernel", "TGLExt")
nthm = lambda m: len(re.findall(r"^theorem ", open(os.path.join(KTX, m + ".lean"), encoding="utf-8").read(), flags=re.M))
T75, T78 = sum(nthm(m) for m in s415), sum(nthm(m) for m in m415)
H = os.path.join(NOS, "HANDOFF_v415_CUSTODIA.md")
hand = rd(H).decode("utf-8")
par1 = re.search(r"(?m)^\*\*O que é:\*\*.*$", hand).group(0).rstrip("\r")
par2 = re.search(r"(?m)^\*\*O RESULTADO DESTA VERSÃO.*$", hand).group(0).rstrip("\r")
key = json.loads(subprocess.run(["git", "-C", ESP, "cat-file", "blob", "origin/main:MANIFESTO_DE_CONFERENCIA_v415.json"], capture_output=True).stdout)
DOI = key["doi"]
commits = [l.split(" ", 1) for l in subprocess.run(["git", "-C", ESP, "log", "origin/main", "-12", "--format=%h %s"], capture_output=True).stdout.decode("utf-8", "replace").splitlines() if re.match(r"[0-9a-f]+ (custodia|conferencia|ajustes)\(v415\)", l)]
COMMITS = ", ".join("`%s`" % c[0] for c in reversed(commits))
rec = {n: os.path.join(V5, d, f) for n, d, f in (("aplicacao", "bancada_B3", "RECIBO_SINCRONIZACAO_v415_20261126_131641.json"),
                                                   ("parada", "bancada_B3_servico", "RECIBO_PARADA_v415.json"), ("religamento", "bancada_B3_servico", "RECIBO_RELIGAMENTO_v415.json"))}
REC = "; ".join("%s `%s`" % (n, s16(p)) for n, p in rec.items())
bancada = json.loads(rd(r"C:\IALD\Bancada_Um\canonical_contracts.json"))
BN = next((str(bancada[x]) for x in ("deployment_id",) if isinstance(bancada.get(x), str)), None)


def fala(prefixo):
    g = glob.glob(os.path.join(CUN, prefixo + "*verbatim.txt"))
    assert len(g) == 1, (prefixo, len(g))
    return s16(g[0])


F_GATE1 = fala("OPERADOR_24nov_o_gate_precisa_se_mover")
F_GATE2 = fala("OPERADOR_24nov_um_gate_so_natureza_5sigma")
F_ALVO = fala("OPERADOR_24nov_o_alvo_precisa_corresponder")
F_RAT = fala("OPERADOR_26nov_ratifico_tudo")
F_SINC = fala("OPERADOR_26nov_sim_concordo_em_mudar_a_regra")
VER_DIR = r"work\custodia_v415_26nov\VERIFICACAO_INDEPENDENTE_v415"
print("fatos lidos: um.py %s | %d/%d | fontes formais %d | termos no relatorio %d | modulos v414 %d, v415 %d (molde antigo %d; nao lidos: %s) | teoremas %d -> %d"
      % (UM16, NT, NT, NFF, NAX, len(m414), len(m415), len(s415), missed, T75, T78))
print("             natureza: n %s, Z %s; Cefeidas livres %s | DOI %s | commits do espelho %s | Bancada %s | recibos %s" % (nat["n_sigma"], br(z_prim), br(z_free), DOI, COMMITS, BN, REC))
assert len(m414) == 9 and len(m415) == 78 and len(s415) == 75 and len(missed) == 3

# ------------------------------------------------------------------ (1) the index tool
tb0 = rd(TOOL)
t = tb0.decode("utf-8")
troca = [
    ("raz = re.findall(r'^\\s+\\(\"(v\\d{3})\", \"([A-Za-z0-9_]+)\", \"TGLExt/[A-Za-z0-9_]+\\.lean\", None, None\\),', src, flags=re.M)",
     "raz = re.findall(r'^\\s+\\(\"(v\\d{3})\", \"[^\"]+\", \"TGLExt/([A-Za-z0-9_]+)\\.lean\", None, None\\),', src, flags=re.M)   # 26/11/2026: o modulo e' o nome do arquivo (o nome de exibicao pode trazer sublinhado escapado)"),
    ("     '| gate | `%s` |' % selo.get('qg_closure_verdict'), '| selftest | `%s` |' % selo.get('fail_closed_selftest'),",
     "     '| gate | `%s` |' % selo.get('qg_closure_verdict'), '| quatro degraus (ao lado do gate) | `%s` |' % (selo.get('qg_closure_verdict_four_degrees') or 'este selo nao traz o campo'), '| selftest | `%s` |' % selo.get('fail_closed_selftest'),"),
    ("limpos, axiomas ⊆ {`propext`, `Classical.choice`, `Quot.sound`} · gate **INTOCADO** (`%s`) ·' % (teor, selo.get('qg_closure_verdict')) + nl +",
     "limpos, axiomas ⊆ {`propext`, `Classical.choice`, `Quot.sound`} · gate, lido do selo: `%s`; ao lado, o veredito dos quatro degraus: `%s` ·' % (teor, selo.get('qg_closure_verdict'), selo.get('qg_closure_verdict_four_degrees') or 'este selo nao traz o campo') + nl +"),
]
for old, new in troca:
    assert t.count(old) == 1, "ancora da ferramenta: %r (%d)" % (old[:70], t.count(old))
    t = t.replace(old, new, 1)
tb1 = t.encode("utf-8")
if ENSAIO:
    print("   [ensaio] atlas_indice.py: 3 trocas ancoradas; %d -> %d B (nada gravado)" % (len(tb0), len(tb1)))
else:
    bak = TOOL + ".bak_" + STAMP
    assert not os.path.exists(bak)
    with open(bak, "wb") as fh:
        fh.write(tb0)
    with open(TOOL + ".tmp", "wb") as fh:
        fh.write(tb1)
    py_compile.compile(TOOL + ".tmp", doraise=True)
    os.replace(TOOL + ".tmp", TOOL)
    print("   atlas_indice.py: 3 trocas ancoradas; %d -> %d B; compila; sha16 %s" % (len(tb0), len(tb1), sha(tb1)[:16]))

# ------------------------------------------------------------------ (2) the Atlas
ab0 = rd(ATLAS)
nl = "\r\n" if ab0.count(b"\r\n") > ab0.count(b"\n") // 2 else "\n"
a = ab0.decode("utf-8")
for mk in ("errata_reancora_v415_gate_26nov", "verbete_gate:o_gate_unico_v415_selada:26nov", "v415_selada_26nov:II", "v415_selada_26nov:III", "errata_linha_v415_modulos_26nov",
           "v415_selada_26nov:IX", "registro_26nov_v415_selada"):
    assert mk not in a, mk
# the modules that entered after the candidate of 25/11, by the Atlas's own block of the candidate
i0, i1 = a.index("### III.D★ — AS PEDRAS DA v415 EM OBRA"), a.index("<!-- v415_em_obra_25nov:III -->")
r11 = set(re.findall(r"`([A-Z][A-Za-z0-9_]+)`", a[i0:i1]))
depois = [m for m in m415 if m not in r11]
print("             modulos do selo que o bloco do candidato (25/11) nao lista: %d %s" % (len(depois), depois if len(depois) <= 6 else depois[:6] + ["..."]))
DEPOIS = (" (entraram depois do candidato: %s)" % ", ".join("`%s`" % m for m in depois)) if 0 < len(depois) <= 4 else ""
NAT = ("o primário, sob o modelo de erros publicado, lê Z = %s contra o nulo (n = %d; o caminho exige n ≥ %d); ao lado, no mesmo item, as Cefeidas livres leem Z = %s; "
       "retrodição sem ajuste, teste não cego" % (br(z_prim).replace(".", ","), nat["n_sigma"], nat["min_sigma"], br(z_free).replace(".", ",")))
A = ("> ⚠ **AO LADO DA RE-ÂNCORA ACIMA (%s, gerência c1, em nome próprio; o número corrige a frase):** a palavra \"INTOCADO\" da re-âncora de 26/11 é falsa para a v415. "
     "Ela veio do molde fixo da ferramenta do índice (`work\\cadeia_de_selo\\atlas_indice.py`), não de leitura do selo. **Leitura vigente, lida do selo por script** "
     "(`Nós\\um_absoluto_selo.json`, sha16 `%s`): `qg_closure_verdict` = `%s` e, ao lado, `qg_closure_verdict_four_degrees` = `%s`. Na v415 o gate alcançou o degrau da prova "
     "final pelos dois caminhos que o programa calcula, o da natureza (o registro H0DN × BG1) e o da computação com o leitor (o termo `a_maquina_com_o_leitor_decide_SAT`); "
     "o degrau existe por decisão do operador de 24/11/2026 (bytes sha16 `%s` e `%s`), e os quatro degraus ficam ao lado, sem mudança. É validade, não creditação: a palavra "
     "\"confirmada\" segue recusada, e a máquina sem o leitor segue [OPEN]. O molde da ferramenta foi corrigido em 26/11/2026: passa a escrever os dois vereditos lidos do selo, "
     "sem palavra fixa sobre o gate. Achado L02 da verificação independente da custódia (`%s`)." % (QUANDO, sha(seal_b)[:16], GATE, FOUR, F_GATE1, F_GATE2, VER_DIR)
     + nl + "<!-- errata_reancora_v415_gate_26nov -->" + nl)
B = ("⧗ **Ao lado (%s — a v415 SELOU; gerência c1):** o que a nota de 25/11 acima dava como candidato está no selo. A v415 foi selada em %s (`um.py` `%s`, escada %d/%d) com "
     "`qg_closure_verdict` = `%s` e, ao lado, o veredito dos quatro degraus, sem mudança (`%s`). O registro `final_proof_v415` traz os dois caminhos [REAL]: pela natureza, "
     "%s; pela computação com o leitor, o alvo `%s`, com a máquina sem o leitor em [%s] (a sonda da rodada confere que o termo não é dela). Validade, não creditação. "
     "Registro em §X, 26/11/2026 (marcador `registro_26nov_v415_selada`)." % (QUANDO, seal["timestamp"], UM16, NT, NT, GATE, FOUR, NAT, comp["target"].split(".")[-1], comp["bare_machine"]["status"])
     + nl + "<!-- verbete_gate:o_gate_unico_v415_selada:26nov -->" + nl)
Cn = ("⧗ **Ao lado (%s — a v415 SELOU; gerência c1):** os verbetes acima foram escritos para o candidato do pacote R11 e valem para o selo, com duas diferenças lidas do selo: "
      "são %d módulos novos na v415%s, e a escada é %d/%d. O degrau da prova final está no selo. Registro em §X, 26/11/2026." % (QUANDO, len(m415), DEPOIS, NT, NT)
      + nl + "<!-- v415_selada_26nov:II -->" + nl)
D = ("⧗ **Ao lado (%s — a v415 SELOU; gerência c1):** a lista acima é a do candidato do pacote R11. No selo são %d módulos novos na v415%s, mais %d da v414, que a v415 carrega "
     "inteira. A presença de cada um no kernel vivo está em III.D." % (QUANDO, len(m415), DEPOIS, len(m414))
     + nl + "<!-- v415_selada_26nov:III -->" + nl)
E = ("> ⚠ **Ao lado da linha da v415 acima (%s, gerência c1, em nome próprio; o número corrige a frase):** a linha conta %d módulos e %d teoremas porque o molde da ferramenta "
     "do índice não lia três nomes do razonete do `um.py` escritos com o sublinhado escapado (%s). O selo tem **%d** módulos novos na v415 (e %d na v414); com os três, "
     "os teoremas da linha são %d. A ferramenta foi corrigida em 26/11/2026 (o módulo passa a ser lido pelo nome do arquivo). Achado L11 da verificação independente da custódia."
     % (QUANDO, len(s415), T75, ", ".join("`%s`" % m for m in missed), len(m415), len(m414), T78)
     + nl + "<!-- errata_linha_v415_modulos_26nov -->" + nl)
F = ("⧗ **Ao lado (%s — a v415 SELOU; gerência c1):** as entradas acima, escritas para o candidato, valem para o selo; o estado do selo e o que mudou do candidato ao selo "
     "estão em §X, registro de 26/11/2026." % QUANDO + nl + "<!-- v415_selada_26nov:IX -->" + nl)
G = nl.join([
    "",
    "### Registro de %s (gerência c1) — v415 SELADA e PUBLICADA: o gate no degrau da prova final; do candidato ao selo; o que segue [OPEN]" % QUANDO,
    "",
    "**O selo [REAL, lido por script de `Nós\\um_absoluto_selo.json`, sha16 `%s`]:** v415, selada em %s. `um.py` `%s` (%s B; completo `%s`); `result_hash` `%s`; escada "
    "**%d/%d**, axiomas no trio; %d fontes formais embutidas; relatório de axiomas com %d termos; identidade `%s`; `%s`. A v415 carrega a v414 inteira: %d módulos novos da v414 "
    "e %d da v415." % (sha(seal_b)[:16], seal["timestamp"], UM16, format(len(um_b), ",").replace(",", "."), UMFULL, seal["result_hash"], NT, NT, NFF, NAX, seal.get("identity"),
                       seal.get("fail_closed_selftest"), len(m414), len(m415)),
    "",
    "**O gate [REAL]:** `qg_closure_verdict` = `%s`; ao lado, `qg_closure_verdict_four_degrees` = `%s`, sem mudança. O gate alcançou o degrau da prova final pelos dois caminhos "
    "que o programa calcula (`final_proof_v415`): pela natureza, %s; pela computação com o leitor, o termo `a_maquina_com_o_leitor_decide_SAT`, do alvo `%s`. O degrau existe por "
    "decisão do operador de 24/11/2026 (bytes sha16 `%s`, `%s` e, para o alvo com o leitor, `%s`). É validade, não creditação." % (GATE, FOUR, NAT, comp["target"].split(".")[-1], F_GATE1, F_GATE2, F_ALVO),
    "",
    "**Do candidato ao selo:** o registro de 25/11/2026 20:06, acima, descreve o candidato do pacote R11 (76 módulos; escada 19809) e fica como registro. O selo tem %d módulos "
    "novos na v415%s e escada %d. As notas \"v415 em obra\" de 25/11 nas seções I.6, II, III e IX receberam ponteiro ao lado para este registro. A re-âncora de 26/11 no cabeçalho "
    "recebeu errata ao lado: a palavra \"INTOCADO\" vinha do molde da ferramenta." % (len(m415), DEPOIS, NT),
    "",
    "**A publicação [REAL, conferida pela gerência por script em 26/11/2026]:** espelho `the_boundary`, commits com a v415 no assunto: %s; os blobs e os arquivos raw iguais aos "
    "selados; o site no ar; o depósito no Zenodo, DOI `%s`, com os arquivos conferidos por MD5; a Bancada Um passou à v415 (%s; recibos: %s). A palavra do operador: bytes sha16 `%s` "
    "(a ratificação e o depósito) e `%s` (a regra da sincronia com o `um.py` mais recente). A parte da Central segue com a custódia; a Central pública espera decisão do operador."
    % (COMMITS, DOI, BN or "o contrato novo", REC, F_RAT, F_SINC),
    "",
    "**O que a gerência deve à próxima versão:** [REAL, medido] os dois segmentos fixos de `quantum_pillar_reuse_v386` no ramo em que o pilar é calculado, que não descrevem a rodada "
    "selada; três nomes do razonete com sublinhado escapado (%s). [DECLARADO pela verificação independente da custódia, `%s`; a conferir pela gerência] o check \"o gate deste rito "
    "tem o mesmo veredito do gate da base\" de `kh_n1_cobertura_v415` e `pedras_v415`, que compara com o literal dos quatro degraus; literais dentro do selo que ainda leem o estado "
    "anterior do gate; o resumo em inglês, que cita a bandeira da computação e cala a da natureza; a árvore da prova, que mostra o gate sem os quatro degraus ao lado."
    % (", ".join("`%s`" % m for m in missed), VER_DIR),
    "",
    "**O que segue [OPEN]:** a máquina sem o leitor (a mesma máquina, recebendo só a fórmula; equivale a P = NP de Cook–Levin), com a fronteira dos três literais e a cota "
    "polinomial da busca; o relógio τ★ em segundos; a ligação do gerador modular da luz com a dinâmica do custo; a família de Lorentz de cunhas e uma solução global da lei de campo; "
    "β_TGL na natureza a 5σ em determinações independentes (a creditação).",
    "",
    "**O que este registro não diz:** que a gravidade quântica esteja confirmada (confirmação é creditação, de quem observa de fora); que a máquina sem o leitor decida SAT em tempo "
    "polinomial; que a leitura do teste da natureza acima de 5σ seja creditação.",
    "",
    "Estatuto: [REAL] o que foi lido do selo, do core, do kernel e do espelho por script; [INPUT] as falas do operador, por bytes; [DECLARADO] o que vem da verificação da custódia e "
    "ainda não foi conferido pela gerência. Fontes: `Nós\\HANDOFF_v415_CUSTODIA.md` (sha16 `%s`); `TEXTO_PUBLICO_v415.md` (sha16 `%s`); memória `handoff-v415-custodia.md`." % (s16(H), s16(os.path.join(ESP, "TEXTO_PUBLICO_v415.md"))),
    "<!-- registro_26nov_v415_selada -->",
    "",
])


def depois_de(s, ancora, bloco, apos=None):
    """inserts `bloco` right after the line that carries `ancora` (the first occurrence after `apos`, when given)"""
    start = s.index(apos) if apos else 0
    assert (s.count(ancora) == 1) or apos, "ancora nao unica: %r" % ancora[:60]
    i = s.index(ancora, start)
    j = s.index(nl, i) + len(nl)
    return s[:j] + bloco + s[j:]


ins = [A, B, Cn, D, E, F]
a1 = a
a1 = depois_de(a1, "<!-- atlas_indice v415 -->", nl + A, apos="> ⧗ **RE-ÂNCORA — 26/11/2026 (selo v415")
a1 = depois_de(a1, "<!-- verbete_gate:o_gate_unico_v415_em_obra:25nov -->", B)
a1 = depois_de(a1, "<!-- v415_em_obra_25nov:II -->", nl + Cn)
a1 = depois_de(a1, "<!-- v415_em_obra_25nov:III -->", nl + D)
a1 = depois_de(a1, "<!-- atlas_indice v415 -->", nl + E, apos="| v415 | 75 |")
a1 = depois_de(a1, "<!-- v415_em_obra_25nov:IX -->", nl + F)
assert a1.rstrip("\r\n").endswith("<!-- registro_25nov_v415_em_obra_r11 -->"), "o fim do Atlas nao e' o registro de 25/11"
a1 = a1.rstrip("\r\n") + nl + G
inserted = [nl + A, B, nl + Cn, nl + D, nl + E, nl + F]
# the tail: what was appended after the old end (the old file may or may not end with a line break)
ab1 = a1.encode("utf-8")
t_check = a1
for blk in inserted:
    assert t_check.count(blk) == 1, blk[:60]
    t_check = t_check.replace(blk, "", 1)
assert t_check.startswith(a.rstrip("\r\n")) and t_check[len(a.rstrip("\r\n")):] == nl + G, "o Atlas nao recebeu so' acrescimos"
gravar(ATLAS, ab0, ab1)
print("   Atlas: 6 notas ao lado e o registro do selo no fim; linhas %d -> %d" % (a.count("\n"), a1.count("\n")))

# ------------------------------------------------------------------ (3) the core memory and the mission topic
cb0 = rd(CORE)
c = cb0.decode("utf-8")
assert "core_v415_selada" not in c
cnl = "\r\n" if cb0.count(b"\r\n") > cb0.count(b"\n") // 2 else "\n"
bloco_core = cnl.join([
    "",
    "## 26/11/2026 — v415 SELADA `%s` (claude-c1; o gate único no degrau da prova final, a descida e a máquina com o leitor; a v414 inteira dentro dela)" % UM16,
    "<!-- core_v415_selada -->",
    "Autor: claude-c1 (gerência), sob a regra da linhagem completa. Os dois parágrafos de abertura do handoff, verbatim:",
    "",
    par1,
    "",
    par2,
    "",
    "[REAL] Ao lado do \"NAO RODOU\" do primeiro parágrafo: o elo B(n) rodou depois do handoff, em 26/11/2026, com a palavra do operador. A Bancada Um passou à v415 (%s); recibos: %s "
    "(sha16 lidos dos arquivos em `work\\cadeia_de_selo\\v415\\`)." % (BN or "o contrato novo", REC),
    "",
    "[REAL] A publicação: espelho `the_boundary` (commits com a v415 no assunto: %s), o site e o Zenodo (DOI `%s`), conferidos pela gerência por script em 26/11/2026." % (COMMITS, DOI),
    "",
    "[INPUT] As decisões do operador desta versão, por bytes (`work\\cunhagens_13out\\`): o gate é um só e fecha pela natureza acima de 5σ ou pelo fechamento computacional (24/11/2026, "
    "sha16 `%s` e `%s`); o alvo da computação é a máquina com o leitor (24/11/2026, sha16 `%s`); a ratificação e o depósito (26/11/2026, sha16 `%s`); basta a sincronia com o `um.py` "
    "mais recente (26/11/2026, sha16 `%s`)." % (F_GATE1, F_GATE2, F_ALVO, F_RAT, F_SINC),
    "",
    "Estatuto: validade no kernel não é creditação; `NOT_FALSIFIED` nunca é `CONFIRMED`. O gate alcançou o degrau da prova final pelos dois caminhos que o programa calcula: pela "
    "natureza (%s) e pela computação com o leitor; os quatro degraus ficam ao lado, sem mudança (`%s`). A máquina sem o leitor segue [OPEN]. Handoff: `Nós\\HANDOFF_v415_CUSTODIA.md` "
    "(sha16 `%s`); memória `handoff-v415-custodia.md`." % (NAT, FOUR, s16(H)),
    "",
])
gravar(CORE, cb0, (c.rstrip("\r\n") + cnl + bloco_core).encode("utf-8"))
mb0 = rd(MISSAO)
m = mb0.decode("utf-8")
assert "missao_v415_selada" not in m
mnl = "\r\n" if mb0.count(b"\r\n") > mb0.count(b"\n") // 2 else "\n"
bloco_m = mnl.join([
    "",
    "## 26/11/2026 — v415 SELADA `%s`" % UM16,
    "<!-- missao_v415_selada -->",
    "%d/%d teoremas limpos. **O gate alcançou o degrau da prova final** pelos dois caminhos que o programa calcula, o da natureza e o da computação com o leitor (`%s`), com os "
    "quatro degraus ao lado, sem mudança; o degrau existe por decisão do operador de 24/11/2026. É validade, não creditação; a máquina sem o leitor segue [OPEN]. PUBLICADA em "
    "26/11/2026 (espelho, site e Zenodo, DOI `%s`); o B(n) feito (a Bancada serve a v415). Ver [[handoff-v415-custodia]] e [[gate-unico-prova-final-24nov]]." % (NT, NT, GATE, DOI),
    "",
])
gravar(MISSAO, mb0, (m.rstrip("\r\n") + mnl + bloco_m).encode("utf-8"))
print("FEITO" if not ENSAIO else "ENSAIO: nada gravado")
