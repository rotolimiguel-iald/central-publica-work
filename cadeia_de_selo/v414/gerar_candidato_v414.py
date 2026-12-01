# -*- coding: utf-8 -*-
"""gerar_candidato_v414.py -- generates the v414 candidate um.py from the sealed v413 (read only; never writes in Nós).

usage: python -B -X utf8 gerar_candidato_v414.py [--seco]
Every textual anchor occurs exactly once (or the generation stops). Everything that is not in the declared list of
changes stays byte for byte, and that is asserted. Mold: v413\\gerar_candidato_v413.py.
"""
import ast
import bisect
import datetime
import glob
import hashlib
import json
import os
import pprint
import re
import sys

if sys.flags.optimize:
    raise SystemExit("REFUSED: run without -O (the guards are assert)")
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
SB = r"C:\t\k414c\final"
OUT = r"C:\t\k414c\candidato_r10"         # REV1 to REV9 stay where they were reproved
DRY = "--seco" in sys.argv
NINE = ["IdentidadeVerbal", "IdentidadeVerbalNoTetelestai", "IdentidadeVerbalPisoDeHilbert", "CunhasCovariantes",
        "EquacaoDeCampoDaQuedaNaOndaPlana", "ADirecaoEDado", "ANormalDaTelaDeLuz", "APonteDaImpedancia", "TorcaoNaOndaPlana"]
NEW = ["TGLExt/%s.lean" % n for n in NINE]
PONTE = "TGLExt/PonteCookLevin.lean"
sha = lambda b: hashlib.sha256(b).hexdigest()
rd = lambda p: open(p, "rb").read()
js = lambda p: json.loads(rd(p))
last = lambda pat: max(glob.glob(os.path.join(HERE, pat)))
FORBIDDEN = re.compile(r"(?<!NOT_)(?<!UN)CONF" + r"IRMED|(?<!AP)PRO" + r"VED_BY|TGL_PRO" + r"VED")
HISTORY = re.compile(r"operador (?:disse|pediu|mandou|corrigiu)|gerência|gerencia c1|candidata R\d|revisão de terceiro|\bD4\d\d\.\d", re.I)

RAW = rd(os.path.join(NOS, "um.py"))
SEAL0 = js(os.path.join(NOS, "um_absoluto_selo.json"))
assert SEAL0["um_version"] == "v413" and sha(RAW) == SEAL0["sha256"]["um.py"], "the base is not the sealed v413"
CORE0 = js(os.path.join(NOS, "um_absoluto.json"))["core"]
R0 = RAW.decode("utf-8")
assert "\r" not in R0.replace("\r\n", ""), "loose CR in the base"
CRLF_AT = []                            # LF-coordinates of every newline that is CRLF in the base
_k = 0
for _m in re.finditer("\r\n", R0):
    CRLF_AT.append(_m.start() - _k)
    _k += 1
LOOSE_LF = R0.count("\n") - len(CRLF_AT)
T0 = R0.replace("\r\n", "\n")          # anchored in LF; applied on the raw text, so every untouched byte stays
TREE0 = ast.parse(T0)
LS = [0] + [m.end() for m in re.finditer("\n", T0)]
EDITS = []


def pos(lineno, col):
    a = LS[lineno - 1]
    b = LS[lineno] if lineno < len(LS) else len(T0)
    return a + len(T0[a:b].encode("utf-8")[:col].decode("utf-8"))


def span(n):
    return pos(n.lineno, n.col_offset), pos(n.end_lineno, n.end_col_offset)


def name_of(n):
    if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
        return n.name
    if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
        return n.targets[0].id
    return None


def top(name):
    c = [n for n in TREE0.body if name_of(n) == name]
    assert len(c) == 1, (name, len(c))
    return c[0]


def edit(a, b, new, pid):
    EDITS.append((a, b, new, pid))


def anchor(rx, pid):
    m = list(re.finditer(rx, T0, re.M))
    assert len(m) == 1, ("anchor is not unique", pid, len(m))
    return m[0]


def inside(name, old, new, pid, count=1):
    """Replaces `old` inside one top-level definition of the base, exactly `count` times."""
    a, b = span(top(name))
    at, p = [], T0.find(old, a, b)
    while p >= 0:
        at.append(p)
        p = T0.find(old, p + len(old), b)
    assert len(at) == count, (pid, name, len(at))
    for p in at:
        edit(p, p + len(old), new, pid)


def literal_block(var):
    n = top(var)
    a, b = span(n.value)
    val = ast.literal_eval(n.value)
    assert pprint.pformat(val, width=160, sort_dicts=False) == T0[a:b], "pformat is not idempotent: " + var
    return a, b, val


def swap(s, old, new, what):
    assert s.count(old) == 1, (what, old[:80], s.count(old))
    return s.replace(old, new)


# ---------------- (1) the kernel
AUD = js(last("RECIBO_AUDIT_CANDIDATO_v414_*.json"))
BLD = js(last("RECIBO_KERNEL_CANDIDATO_v414_*.json"))
assert AUD["rc"] == 0 and not AUD["perdidas"] and not AUD["fora_do_trio"]
d = top("_EMBEDDED_KERNEL_FILES").value
EMB0 = ast.literal_eval(d)
KSPAN = {ast.literal_eval(k): span(v) for k, v in zip(d.keys, d.values)}
EMB = dict(EMB0)
for rel in ["TGLExt.lean", PONTE] + NEW:
    EMB[rel] = rd(os.path.join(SB, *rel.split("/"))).decode("utf-8")
for rel, txt in EMB0.items():
    if rel not in ("TGLExt.lean", PONTE):
        assert rd(os.path.join(SB, *rel.split("/"))).decode("utf-8") == txt, "sandbox differs from the embedded base: " + rel
for rel in ("TGLExt.lean", PONTE):
    edit(*KSPAN[rel], repr(EMB[rel]), "kernel:" + rel)
_, db = span(d)
assert T0[db - 2:db] == "\n}"
edit(db - 1, db - 1, "".join("    %r: %r,\n" % (r, EMB[r]) for r in NEW), "kernel:nine")
FORMAL_MAP = {r: sha(t.encode("utf-8")) for r, t in EMB.items()}
h = hashlib.sha256()
for r in sorted(FORMAL_MAP):
    h.update(r.encode("utf-8"))
    h.update(FORMAL_MAP[r].encode("utf-8"))
FORMAL = h.hexdigest()
assert FORMAL == BLD["hash_formal_previsto"] and len(EMB) == BLD["entradas_do_hash"] == len(EMB0) + 9

# ---------------- (2) flags, ladder, ledger, version
F = js(os.path.join(HERE, "kernel", "FLAGS_v414.json"))
assert all(F["checagens"].values())
E0, E1 = F["escada"]
FL = [(k, n) for k, n, _, _ in F["flags"]]
fv = top("_LEAN_THEOREM_FLAGS").value
FLAGS0 = ast.literal_eval(fv)
_, fb = span(fv)
assert T0[fb - 2:fb] == "\n}" and not ({k for k, _ in FL} & set(FLAGS0))
edit(fb - 1, fb - 1, "    # v414: os 9 modulos novos de TGLExt/ (%d bandeiras, so' declaracao nomeada)\n" % len(FL)
     + "".join('    "%s": "%s",\n' % kn for kn in FL), "flags")
lad = [n for n in top("prove_external_ladder").body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "ext_flags"]
assert len(lad) == 1 and len(ast.literal_eval(lad[0].value)) == E0
p = LS[lad[0].value.end_lineno - 1]
assert T0[p:span(lad[0].value)[1]].strip() == "]"
edit(p, p, "        # v414: os 9 modulos novos\n" + "".join('        "%s",\n' % k for k, _ in FL), "ladder")
sv = top("_ESQUELETO_STONES").value
p = LS[sv.end_lineno - 1]
assert T0[p:span(sv)[1]].strip() == "]"
edit(p, p, "    # v414: os 9 modulos novos\n" + "".join('    ("v414", "%s", "%s", None, None),\n' % (n, r) for n, r in zip(NINE, NEW)), "ledger")
m = anchor(r'^UM_VERSION = "v413"   # ([^\n]*)\n', "version")
edit(m.start(), m.end(), ('UM_VERSION = "v414"   # v414: a CONSTANTE UNICA de versao -- 9 modulos novos de TGLExt/ (%d bandeiras, a escada %d -> %d), '
                          "o hash formal conta so' o embutido, o pilar calculado, as entradas conferidas antes do calculo e o selo exposto no fim; o gate nao se move; %s\n"
                          % (len(FL), E0, E1, m.group(1))), "version")

# ---------------- (3) what inherited registers read as data
n_lad = 0
for mm in re.finditer(r"'expected_ladder': %d(?!\d)" % E0, T0):
    edit(mm.start(), mm.end(), "'expected_ladder': %d" % E1, "expected_ladder")
    n_lad += 1
a, b = span(top("_V411_H0DN_CONTRACT").value)
mm = list(re.finditer(r"'escada': %d(?!\d)" % E0, T0[a:b]))
assert len(mm) == 1
edit(a + mm[0].start(), a + mm[0].end(), "'escada': %d" % E1, "h0dn_ladder")
ROOT0 = sha(EMB0["TGLExt.lean"].encode("utf-8"))
assert T0.count(ROOT0) == 1
p = T0.index(ROOT0)
edit(p, p + 64, FORMAL_MAP["TGLExt.lean"], "root_pin")

# ---------------- (4) the single file
for r in js(last("REMENDOS_ARQUIVO_UNICO_v414_*.json"))["remendos"]:
    if r["id"].startswith("k8_"):
        continue                        # the inherited coverage register migrates as a whole, below
    assert T0.count(r["de"]) == 1, r["id"]
    p = T0.index(r["de"])
    edit(p, p + len(r["de"]), r["para"], "single_file:" + r["id"])

# ---------------- (5) v413 texts: the cost, as the author decided; the inherited coverage register (>=, as v411 did to v410)
sa, sb, SEC = literal_block("_V413_SECAO")
COST = {
    "pt": [("contado em passos da máquina de fita, não está demonstrado}",
            "na máquina de fita sem leitor, SAT em tempo polinomial não está demonstrado}"),
           ("O custo da leitura é o tempo pago, linear nos Nomes, na régua da teoria; contado em passos da máquina de fita, o custo de produzir a leitura não "
            "está demonstrado, e este texto não diz que esteja: na língua clássica",
            "O custo do leitor está pago e tipado na régua da teoria, no tempo pago, linear nos Nomes; não é leitura gratuita. Na máquina de fita sem leitor, "
            "decidir SAT em tempo polinomial não está demonstrado, e este texto não diz que esteja. Na língua clássica"),
           ("Com o leitor que só conta, vale NP contido em P com o leitor, não a igualdade das duas classes com leitor. ", ""),
           ("não diz que o custo de produzir a leitura esteja contado em passos de fita; ", ""),
           (" (na mecânica quântica padrão, o traço normalizado sai com precisão aditiva: Knill e Laflamme, 1998 [KNOWN])", "")],
    "en": [("counted in steps of the tape machine, it has not been shown}",
            "on the tape machine without the reader, SAT in polynomial time has not been shown}"),
           ("The cost of the reading is the paid time, linear in the Names, on the theory's ruler; counted in steps of the tape machine, the cost of producing "
            "the reading has not been shown, and this text does not say that it has: in the classical language",
            "The cost of the reader is paid and typed on the theory's ruler, in the paid time, linear in the Names; it is not a free reading. On the tape "
            "machine without the reader, deciding SAT in polynomial time has not been shown, and this text does not say that it has. In the classical language"),
           ("With the reader that only counts, NP contained in P with the reader holds, not the equality of the two classes with the reader. ", ""),
           ("it does not say that the cost of producing the reading is counted in tape steps; ", ""),
           (" (in standard quantum mechanics, the normalized trace comes out with additive precision: Knill and Laflamme, 1998 [KNOWN])", "")],
}
DROP = {"pt": "\\item \\textbf{O custo de produzir a leitura em passos de máquina de fita} [OPEN].",
        "en": "\\item \\textbf{The cost of producing the reading in steps of the tape machine} [OPEN]."}
for lg in ("pt", "en"):
    L = list(SEC[lg])
    assert L.count(DROP[lg]) == 1
    L.remove(DROP[lg])
    for old, new in COST[lg]:
        i = [i for i, s in enumerate(L) if old in s]
        assert len(i) == 1, (lg, old[:70], len(i))
        L[i[0]] = swap(L[i[0]], old, new, lg)
    SEC[lg] = L
edit(sa, sb, pprint.pformat(SEC, width=160, sort_dicts=False), "v413_section_cost")

pa, pb, SP13 = literal_block("_V413_SPECS")
OPEN_SAT = "[OPEN] na máquina de fita sem leitor, decidir SAT em tempo polinomial não está demonstrado, e este texto não diz que esteja"
for s in SP13:
    if s["nome"] == "ponte_cook_levin_v413":
        s["estatuto"] = swap(s["estatuto"], "o custo de produzir a leitura em passos de máquina de fita não está contado",
                             "na máquina de fita sem leitor, SAT em tempo polinomial segue aberto", "estatuto")
        out = []
        for x in s["limites"]:
            if x.startswith("[OPEN] contado em passos da máquina de fita"):
                out.append(OPEN_SAT)
            elif not x.startswith(("[OPEN] Com o leitor que só conta", "[OPEN] O custo de produzir a leitura")):
                out.append(x)
        assert len(out) == len(s["limites"]) - 2
        s["limites"] = out
        s["diz"][0] = swap(s["diz"][0], "contado em passos da máquina de fita, o custo de produzir a leitura não está demonstrado",
                           "na máquina de fita sem leitor, decidir SAT em tempo polinomial não está demonstrado", "diz")
        s["nao_diz"] = [re.sub(r" \(na mecânica quântica padrão,.*\)$", "", x) for x in s["nao_diz"]
                        if x != "que o custo de produzir a leitura esteja contado em passos de fita"]
    if s["nome"] == "kh_n1_cobertura_v413":
        mig = {"k2": "maior_igual", "k3": "maior_igual", "k6": "tamanho_maior_igual", "k8": "tamanho_maior_igual"}
        for c in s["checks"]:
            if c["id"] in mig:
                c["op"] = mig.pop(c["id"])
                if c["id"] == "k8":
                    c["valor"] = len(EMB0)
                    c["descricao"] = "as fontes formais embutidas neste arquivo nao sao menos que as da base selada (a inclusao por nome esta' no registro de cobertura desta versao)"
        assert not mig
        for c in s["checks"]:
            if c["id"] == "k7":
                c["descricao"] = "a contagem coberta nao e' menor que a da base selada"
            if c["id"] == "k7b":
                c["descricao"] = "os teoremas cobertos nao sao menos que os da base selada"
edit(pa, pb, pprint.pformat(SP13, width=160, sort_dicts=False), "v413_specs_cost_and_coverage")
GONE = re.compile(r"custo de produzir a leitura|cost of producing the reading|igualdade das duas classes com leitor|equality of the two classes with the reader|Knill")
left = GONE.findall(json.dumps([SEC, SP13], ensure_ascii=False))
assert not left, ("removed phrase still in the v413 texts", left)

# ---------------- (6) the v414 article section, from the public page R10 (proposed until the author reads it)
PAGE = {"pt": os.path.join(HERE, "o_que_fica_claro_v414", "O_QUE_FICA_CLARO_v414_R10.md"),
        "en": os.path.join(HERE, "o_que_fica_claro_v414", "O_QUE_FICA_CLARO_v414_R10_en.md")}
MATH = [("θ\\_M", "$\\theta_M$"), ("≥", "$\\geq$"), ("‖", "$\\|$"), ("III₁", "III$_1$"), ("τ★", "$\\tau$$\\star$"), ("|φ|", "$|\\varphi|$"), ("φ", "$\\varphi$"), ("β", "$\\beta$"), ("Λ", "$\\Lambda$"),
        ("→", "$\\rightarrow$"), ("−", "$-$"), ("·", "$\\cdot$"), ("²", "$^2$"), ("η", "$\\eta$"), ("λ", "$\\lambda$"), ("′", "$^{\\prime}$"), ("₀", "$_0$"), ("ℓ", "$\\ell$"), ("≠", "$\\neq$"), ("≤", "$\\leq$")]


def esc(s):
    for x in "&%#_":
        s = s.replace(x, "\\" + x)
    for x, y in MATH:
        s = s.replace(x, y)
    return s


def inline(s):
    out = []
    for part in re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", s):
        if part.startswith("**"):
            out.append("\\textbf{%s}" % esc(part[2:-2]))
        elif part.startswith("`"):
            out.append("\\texttt{%s}" % part[1:-1].replace("_", "\\_\\allowbreak{}"))
        else:
            out.append(esc(part))
    return "".join(out)


def to_tex(md):
    out, inlist, title = [], False, None
    for ln in md.split("\n"):
        if not ln.strip():
            continue
        if inlist and not ln.startswith("- "):
            out.append("\\end{itemize}")
            inlist = False
        if ln.startswith("## "):
            out.append("\\subsection*{%s}" % inline(ln[3:]))
        elif ln.startswith("# "):
            title = ln[2:].strip()
            out += ["\\section*{%s}" % inline(title), "\\addcontentsline{toc}{section}{%s}" % inline(title)]
        elif ln.startswith("- "):
            if not inlist:
                out.append("\\begin{itemize}")
                inlist = True
            out.append("\\item " + inline(ln[2:]))
        else:
            out.append(inline(ln))
    if inlist:
        out.append("\\end{itemize}")
    return out, title


SECAO, TITLE = {}, {}
for lg in ("pt", "en"):
    SECAO[lg], TITLE[lg] = to_tex(rd(PAGE[lg]).decode("utf-8").replace("\r\n", "\n"))
NON_LATIN = sorted({c for c in "".join(SECAO["pt"] + SECAO["en"]) if ord(c) > 0x17F and c not in "–—’“”"})
assert not NON_LATIN, ("symbol without LaTeX form", NON_LATIN)

# ---------------- (7) the registers of v414
alog = rd(AUD["log"])
KH = {"versao": "v414", "duracao_audit_s": AUD["segundos"], "sorryAx_no_log_do_audit": alog.count(b"sorryAx"),
      "novas_no_trio": not AUD["fora_do_trio"], "decl": AUD["cobertura"]["decl"], "thm": AUD["cobertura"]["thm"],
      "novas": AUD["novas"], "perdidas": AUD["perdidas"], "n_bandeiras": len(FL), "log_sha256": sha(alog)}
KH_B = (json.dumps(KH, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
KH_P = os.path.join(HERE, "kernel", "KH_N1_v414.json")
FONTES = {"kh_n1_v414": {"arquivo": KH_P, "bytes": len(KH_B), "sha256": sha(KH_B),
                         "papel": "a medida do Audit do sandbox desta versao (o recibo KH_N1), lida por sha256 [REAL: sha256]"}}


def check(i, desc, path, op, val=None, onde="core"):
    c = {"id": i, "descricao": desc, "onde": onde, "caminho": path, "op": op, "estatuto": "[REAL]"}
    if val is not None:
        c["valor"] = val
    return c


def inherited(name):
    return [
        check("h1", "o gate deste rito tem o mesmo veredito do gate da base", ["qg_closure", "gate", "verdict"], "igual", CORE0["qg_closure"]["gate"]["verdict"]),
        check("h2", "o canal vivo do neutrino segue com o mesmo veredito", ["neutrino_mass", "verdict"], "igual", CORE0["neutrino_mass"]["verdict"]),
        check("h3", "o canal vivo do teste da razao de Hubble segue com o mesmo veredito", ["h0dn_bg1_v411", "verdict"], "igual", CORE0["h0dn_bg1_v411"]["verdict"]),
        check("h4", "a escada fecha", ["external_ladder", "all_verified"], "verdadeiro"),
        check("h5", "a escada so' cresce", ["external_ladder", "n_theorems_expected"], "maior_igual", E0),
        check("h6", "a proveniencia emitida pelo compilador cobre o axiom_report", ["declaration_sources_status_v394", "ok"], "verdadeiro", None, "kf"),
        check("h7", "a guarda de frases herdada sobre o corpo deste registro: zero violacao", ["guarda_frases_v414", name, "n_violacoes"], "igual", 0),
        check("h8", "a guarda examinou mais de zero unidades", ["guarda_frases_v414", name, "n_unidades_examinadas"], "maior_igual", 1),
    ]


def plain(s):
    return re.sub(r"\*\*|`", "", s)


PT_MD = rd(PAGE["pt"]).decode("utf-8").replace("\r\n", "\n")


def section(n):
    body = re.split(r"(?m)^## ", PT_MD)[n]
    return [plain(re.sub(r"^- ", "", x)) for x in body.split("\n")[1:] if x.strip()]


INV0 = {v: k for k, v in FLAGS0.items()}
COST_DECLS = ["TGLExt.PonteCookLevin.o_tempo_pago_e_linear", "TGLExt.OCustoEAIsometria.o_custo_total_e_a_carga_por_ato",
              "TGLExt.OPolinomioFixoEBeta.o_polinomio_fixo_e_beta", "TGLExt.SimTM2.passos_em_letras_e_bits"]
COST_FLAGS = [INV0[x] for x in COST_DECLS if x in INV0]
ND = ["que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)",
      "número novo da natureza: nenhum entra nesta versão"]


def spec(name, prefix, suffix, status, diz, lim, nd, checks, flags=(), decls=(), fontes=(), extras=None):
    return {"nome": name, "veredito_prefixo": prefix, "veredito_sufixo": suffix, "estatuto": status, "fontes": list(fontes),
            "verbatins": [], "kernel_flags": list(flags), "kernel_decls": list(decls), "checks": inherited(name) + checks,
            "erratas": [], "limites": lim, "diz": diz, "nao_diz": nd + ND, "leituras_do_operador": [], "extras": extras or {}}


COV = AUD["cobertura"]
s2, s3 = section(2), section(3)
SPECS = [
    spec("pedras_v414", "TGL_STONES_V414",
         "NINE_MODULES__VERBAL_IDENTITY__COVARIANT_WEDGES_FORMAL__THE_FALL_ON_THE_PLANE_WAVE_AS_EXAMPLE__DIRECTION_IS_DATUM__SIN2_PHASE_WEIGHT_BY_DEFINITION"
         "__IMPEDANCE_FORM__TORSION_ALONG_THE_WAVE_AS_DATUM__H3_NOT_DERIVED__GATE_UNMOVED",
         "[REAL — o kernel (9 módulos novos de TGLExt), lido a cada rito; INPUT as identificações e as direções]",
         ["[REAL] " + x for x in s2[:9]],
         ["[OPEN] a forma de área em toda tela e direção nula: nenhuma das nove deriva a hipótese H3",
          "[REAL] o enunciado do fecho da v392 não muda; o gate não se move"],
         ["que a queda gere a geometria", "que o peso da fase derive β"],
         [], [k for k, _ in FL], [n for _, n in FL], extras={"n_modulos": 9, "n_bandeiras": len(FL), "modulos": NINE}),
    spec("custo_leitura_v414", "TGL_READING_COST_V414",
         "THE_READER_COST_IS_PAID_AND_TYPED_ON_THE_THEORY_RULER__FIXED_POLYNOMIAL__ACTS_BY_THE_COST_LAW__CLOCK_LINEAR_IN_THE_NAMES"
         "__VERIFIER_BOUND_ON_THE_STANDARD_MACHINE__SAT_ON_THE_TAPE_MACHINE_WITHOUT_READER_OPEN__GATE_UNMOVED",
         "[REAL — os quatro termos do kernel; INPUT a lei do custo e a leitura da distinção de modelo]",
         ["[REAL] " + x for x in s3[:6]],
         [OPEN_SAT, "[INPUT] a distinção restante é apenas de modelo: a verificação clássica recebe uma atribuição, e a decisão global usa uma leitura do leitor TGL, com o certificado de Fock dado e m > ln 2/β"],
         ["que um dispositivo físico realize a leitura num único ato"],
         [check("c%d" % i, "a declaracao esta no relatorio de axiomas: " + x, ["axiom_report", x], "existe", None, "kf") for i, x in enumerate(COST_DECLS, 1)],
         COST_FLAGS, COST_DECLS),
    spec("arquivo_unico_v414", "TGL_SINGLE_FILE_V414",
         "FORMAL_HASH_COUNTS_ONLY_THE_EMBEDDED__PILLAR_COMPUTED_THIS_RUN__EXTERNAL_INPUTS_CHECKED_BEFORE__THE_SEAL_SHOWN_ONLY_AFTER_THE_SELFTEST_AND_BOTH_WITNESSES__GATE_UNMOVED",
         "[REAL — lido do rito; as cópias externas dos insumos são conferidas por sha256]",
         ["[REAL] " + x for x in section(1)],
         ["[REAL] o programa não lê chave publicada; quem a lê, para quem não roda o programa, é a interface",
          "[REAL] a segunda testemunha não acrescenta sigilo nem resistência independente do SHA-256",
          "[REAL] a conferência antes do cálculo e a lista depois dele não provam que cada entrada foi consumida"],
         ["que um terceiro consiga adquirir todo o dado externo"],
         [check("u1", "as fontes que o hash formal conta sao exatamente as embutidas", ["formal_files_sha256"], "tamanho_igual", len(EMB), "kf"),
          check("u2", "o hash formal e' o previsto do embutido", ["formal_source_hash"], "igual", FORMAL, "kf"),
          check("u3", "o pilar foi calculado nesta rodada", ["quantum_pillar_v384", "mode"], "igual", "COMPUTE"),
          check("u4", "o pilar calculado nesta rodada fechou verificado", ["quantum_pillar_v384", "all_verified"], "verdadeiro"),
          check("u5", "as entradas externas, conferidas antes do calculo, eram as mesmas", ["external_inputs_before_v414", "all_same"], "verdadeiro")],
         extras={"entradas_do_hash_formal": len(EMB)}),
    spec("kh_n1_cobertura_v414", "TGL_AXIOM_COVERAGE_V414",
         "EVERY_DECLARATION_IN_THE_TRIO__NOTHING_OF_THE_BASE_LOST__GATE_UNMOVED",
         "[REAL — o relatório de axiomas do kernel deste rito e a medida do Audit do sandbox]",
         ["[REAL] toda declaração do kernel desta versão está no relatório de axiomas, só com os três axiomas"],
         ["[REAL] validade no kernel não é creditação; o gate não se move"], [],
         [check("k1", "a cobertura do kernel do rito passou", ["axiom_coverage_v392", "ok"], "verdadeiro", None, "kf"),
          check("k2", "constantes cobertas == as do sandbox desta versao", ["axiom_coverage_v392", "decl"], "igual", COV["decl"], "kf"),
          check("k3", "teoremas cobertos == os do sandbox desta versao", ["axiom_coverage_v392", "thm"], "igual", COV["thm"], "kf"),
          check("k4", "nenhuma constante fora do trio", ["axiom_coverage_v392", "fora_do_trio"], "igual", 0, "kf"),
          check("k5", "nenhum nome que o leitor nao leia", ["axiom_coverage_v392", "nao_lidas_pelo_regex"], "igual", 0, "kf"),
          check("k6", "uma entrada por constante coberta", ["axiom_report"], "tamanho_igual", COV["decl"], "kf"),
          check("k7", "a contagem coberta nao e' menor que a da base selada", ["axiom_coverage_v392", "decl"], "maior_igual", AUD["relatorio_v413"], "kf"),
          check("k9", "sorryAx ausente do log do Audit do sandbox", ["sorryAx_no_log_do_audit"], "igual", 0, "fonte:kh_n1_v414"),
          check("k10", "as entradas novas estao no trio", ["novas_no_trio"], "verdadeiro", None, "fonte:kh_n1_v414"),
          check("k11", "as fontes da base selada estao todas, por caminho", ["formal_base_paths_included"], "verdadeiro", None, "kf"),
          check("k12", "os fontes em disco eram os embutidos, byte a byte, antes do build", ["embedded_on_disk_before_build", "all_same"], "verdadeiro", None, "kf"),
          check("k13", "nenhuma declaracao da base perdida, por nome, na medida do Audit do sandbox", ["perdidas"], "igual", 0, "fonte:kh_n1_v414")],
         fontes=["kh_n1_v414"], extras={"novas": AUD["novas"], "n_bandeiras": len(FL)}),
]
NAMES = [s["nome"] for s in SPECS]
for s in SPECS:
    assert len({c["id"] for c in s["checks"]}) == len(s["checks"]), s["nome"]
    assert not FORBIDDEN.search(s["veredito_prefixo"] + s["veredito_sufixo"]), s["nome"]

CODE = rd(os.path.join(HERE, "insumos", "runtime", "runtime_v414_R3.py")).decode("utf-8").replace("\r\n", "\n")
CODE = CODE[CODE.index("def _v414_secao_tex"):]
DM = js(os.path.join(HERE, "MANIFESTO_DADO_DA_RODADA_v414.json"))
assert len(DM["ao_lado"]) == 5, "the inputs beside the program are not provisioned"
COMA = "coma_blind/coma_dephasing_prediction.json"
INPUTS = ([("cache/" + r["rel"], r["bytes"], r["sha256"],
            "input_then_output" if r["rel"] == COMA else "reread" if r["rel"].lower().endswith(".json") else "data") for r in DM["arquivos"]]
          + [(r["rel"], r["bytes"], r["sha256"], r["papel"]) for r in DM["ao_lado"]]
          + [("casa:" + r["caminho"], r["bytes"], r["sha256"], r["papel"]) for r in DM.get("casa", [])])
assert sum(r[3] == "input_then_output" for r in INPUTS) == 2
PP = lambda v: pprint.pformat(v, width=160, sort_dicts=False)
BLOCK = ("# ====================== v414 -- o arquivo unico reprodutivel, as entradas conferidas antes do calculo, o selo exposto no fim, nove modulos novos de TGLExt/,\n"
         "# o custo da leitura e quatro registros por especificacao. A guarda de frases e' a herdada. Validade no kernel nao e' creditacao; o gate nao se move.\n"
         + CODE.rstrip("\n") + "\n\n\n"
         + "_V414_SECAO = " + PP(SECAO) + "\n_V414_SPECS = " + PP(SPECS) + "\n_V414_NOMES_REGISTROS = " + repr(NAMES)
         + "\n_V414_FONTES = " + PP(FONTES) + "\n_V414_VERBATINS2 = {}   # vazio: a v414 nao embute fala\n"
         + "_V414_INPUTS = " + PP(INPUTS) + "\n_V414_BASE = " + PP({"n": len(EMB0), "paths_sha256": sha("\n".join(sorted(EMB0)).encode("utf-8")), "added": NEW}) + "\n"
         + "_V392_FONTES.update(_V414_FONTES)\n_V392_VERBATINS2.update(_V414_VERBATINS2)\n\n\n")
ast.parse(BLOCK)
assert not FORBIDDEN.search(BLOCK) and not HISTORY.search(BLOCK) and not re.search(r"0[.,]0120313", BLOCK)
m = anchor(r"^# ====================== v413 -- [^\n]*\n", "runtime")
edit(m.start(), m.start(), BLOCK, "runtime_v414")

# ---------------- (8) main, seal, article
m = anchor(r'^    print\("\\nO UM foi inscrito\. I = 1\. omega\(I\) = 1\."\)\n', "stages")
edit(m.end(), m.end(),
     "    _v414_clear_provisional()   # v414: o selo so' aparece no fim, depois do autoteste e das duas testemunhas\n"
     "    _ext414 = _v414_inputs_before()   # v414: cada entrada externa pinada, por sha256, antes do calculo\n"
     '    print("[v414] entradas externas antes do calculo: %d conferidas ; diferentes ou ausentes: %s" % (_ext414["n"], _ext414["differs"] or "nenhuma"))\n', "main_stages")
m = anchor(r'^        print\("   \[v413\] AVISO: os registros por spec da v413 nao rodaram[^\n]*\n', "registers")
edit(m.end(), m.end(),
     "    try:   # v414: os quatro registros por especificacao\n"
     "        _n414 = _v414_rodar_specs(core)\n"
     '        print("   [v414] registros por spec: %s | selados %d de %d" % (" | ".join("%s=%s" % (k_, "SELOU" if (core.get(k_) or {}).get("all_verified") is True else "NAO") '
     'for k_ in _n414), sum(1 for k_ in _n414 if (core.get(k_) or {}).get("all_verified") is True), len(_n414)))\n'
     "    except Exception as _e414:\n"
     '        print("   [v414] AVISO: os registros por spec da v414 nao rodaram: %r" % (_e414,))\n', "main_registers")
m = anchor(r'^            "registros_v413": \{n_: [^\n]*\n', "seal")
edit(m.end(), m.end(),
     '            "registros_v414": {n_: {k_: (core.get(n_) or {}).get(k_) for k_ in ("verdict", "all_verified")} for n_ in _V414_NOMES_REGISTROS},\n'
     '            "external_inputs_v414": _v414_external_inputs(core),\n', "seal")
for lg in ("pt", "en"):
    m = anchor(r'^    # v413 -- [^\n]*\n    for _l413s in _v413_secao_tex\("%s"\):\n' % lg, "article")
    edit(m.start(), m.start(), "    # v414 -- a secao do artigo, da pagina publica; nada aqui move o gate.\n"
         '    for _l414s in _v414_secao_tex("%s"):\n        s.append(_l414s)\n' % lg, "article_" + lg)

# ---------------- (9) the source check of the review
inside("main", "    core = run_um(int(u))\n",
       '    core = run_um(int(u))\n    core["external_inputs_before_v414"] = _ext414   # v414\n', "inputs_in_core")
SP = 'os.path.join(OUT, "um_absoluto_selo.json")'
inside("main", "json.dump(seal, open(" + SP, "json.dump(seal, open(_v414_seal_tmp()", "seal_provisional")
inside("_unified_main", SP, "_v414_seal_tmp()", "seal_provisional_updates", 3)
inside("_unified_main", '    if _st == "FAIL_CLOSED_SELFTEST_FAILED":\n        raise SystemExit(3)',
       "    if not (os.path.exists(_v414_seal_tmp()) and _v414_expose_seal(_st)):   # v414: sem selo exposto, a rodada nao termina com zero\n"
       '        print("[v414] nenhum selo exposto nesta rodada")\n'
       '        raise SystemExit(3 if _st == "FAIL_CLOSED_SELFTEST_FAILED" else 5)', "seal_exposed_last")
inside("selo_acom_sidecar_v399", 'p_ = os.path.abspath(__file__) if f_ == "um.py" else os.path.join(OUT, f_)',
       'p_ = os.path.abspath(__file__) if f_ == "um.py" else _v414_seal_tmp() if f_ == "um_absoluto_selo.json" else os.path.join(OUT, f_)', "sidecar_reads_provisional")
inside("selo_acom_sidecar_v399", 'os.replace(tmp_, os.path.join(OUT, "um_absoluto_selo_acom.json"))',
       "os.replace(tmp_, _v414_sidecar_tmp())", "sidecar_provisional")
inside("sha256_directory", "            if nm in _NOT_CANONICAL_IN_TREE:\n                continue\n",
       "            if nm in _NOT_CANONICAL_IN_TREE:\n"
       '                foreign.append(os.path.relpath(os.path.join(dirpath, nm), root).replace("\\\\", "/"))\n'
       "                continue\n", "foreign_nominal")
inside("verify_tgl_kernel_formalization", '    res["formal_files_sha256"] = hd["files"]\n',
       '    res["formal_files_sha256"] = hd["files"]\n'
       '    res["foreign_not_counted"] = hd.get("foreign_not_counted", [])   # v414\n'
       '    res["formal_base_paths_included"] = _v414_base_included(hd["files"])   # v414: inclusao por caminho\n', "kernel_inventory")
inside("verify_tgl_kernel_formalization", "    # (4) lake build",
       '    res["embedded_on_disk_before_build"] = _v414_embedded_on_disk()   # v414\n    # (4) lake build', "kernel_before_build")
inside("verify_tgl_kernel_formalization", "    # (3) versoes\n",
       "    if os.environ.get(\"TGL_NO_NETWORK\") == \"1\" and not _v414_lean_library_ready():   # v414: antes de qualquer chamada ao Lake\n"
       "        raise RuntimeError(\"v414: sem rede e sem a Mathlib compilada nos pacotes, o Lake buscaria na rede; recusa visivel\")\n"
       "    # (3) versoes\n", "offline_before_lake_v414")
inside("_lean_source_forbidden_tokens",
       '                targets.append(("%s/%s" % (label, os.path.relpath(os.path.join(r_, nm), d).replace(os.sep, "/")), os.path.join(r_, nm)))\n',
       '                rel_ = "%s/%s" % (label, os.path.relpath(os.path.join(r_, nm), d).replace(os.sep, "/"))\n'
       "                if rel_ not in _EMBEDDED_KERNEL_FILES:\n"
       "                    continue   # v414: so' o que este arquivo embute\n"
       "                targets.append((rel_, os.path.join(r_, nm)))\n", "scan_embedded")
inside("_v392_scan_tokens", "                try:\n                    src_ = open(",
       "                if rel_ not in _EMBEDDED_KERNEL_FILES:\n"
       "                    continue   # v414: so' o que este arquivo embute\n"
       "                try:\n                    src_ = open(", "scan_embedded_v392")
inside("main", 'print(" anterior permanece intocado. Ver um_absoluto_%s.log."',
       'print(" anterior foi posto de lado no inicio. Ver um_absoluto_%s.log."', "pdf_message_v414")
inside("_unified_main", "depois da ULTIMA escrita do selo; recusa so' registra (o SHA-256 segue soberano)",
       "depois da ULTIMA escrita do selo; desde a v414 o selo so' e' exposto se as duas testemunhas conferem", "sidecar_comment_v414")
inside("emit_figures", """        p = os.path.join(BASE, name)
        try:
            fig.savefig(p, bbox_inches="tight")
            out["emitted"].append(name)
        except Exception as e:
            out["skipped"].append("%s: %r" % (name, e))""", """        p = os.path.join(BASE, name)
        tmp = os.path.splitext(p)[0] + ".tmp" + os.path.splitext(p)[1]   # v414: written aside, promoted only on success
        try:
            fig.savefig(tmp, bbox_inches="tight")
            os.replace(tmp, p)
            out["emitted"].append(name)
        except Exception as e:
            if os.path.exists(tmp):
                os.remove(tmp)
            out["skipped"].append("%s: %r" % (name, e))""", "figure_atomic_v414")
T0_SIDE_COMMENT = "# (3) o sidecar, depois da ULTIMA escrita do selo (o fim de _unified_main, depois do bloco v333 e antes de `if _st == \"FAIL_CLOSED_SELFTEST_FAILED\"`)"
if T0.count(T0_SIDE_COMMENT) == 1:
    _p = T0.index(T0_SIDE_COMMENT)
    edit(_p, _p + len(T0_SIDE_COMMENT), "# (3) o sidecar, depois da ULTIMA escrita do selo (o fim de _unified_main, depois do bloco v333 e antes da exposicao do selo, v414)", "sidecar_comment_top_v414")
inside("main", 'print("        um_absoluto_en.(tex/pdf/txt), um_absoluto_selo.json")',
       'print("        um_absoluto_en.(tex/pdf/txt); o selo so\' e\' exposto no fim, depois do autoteste e das duas testemunhas")', "summary_v414")
inside("main", '        try:\n            os.remove(os.path.join(OUT, "um_absoluto_selo.json"))  # selo antigo nao pode fingir ser desta rodada\n        except OSError:\n            pass\n',
       "        # v414: o selo anterior ja' foi posto de lado no inicio; nada se apaga aqui\n", "late_removal_v414")
inside("compile_pdf", "            if identity.returncode != 0:\n",
       "            if identity.returncode != 0 or not any(x_ in (identity.stdout + identity.stderr).lower() for x_ in (\"miktex\", \"tex live\", \"pdftex\")):   # v414: o mesmo criterio do lancador\n",
       "pdf_identity_v414")
inside("verificar", '    chk["lut_sha256"] = a["kappa"]["campos"]["lut_sha256"] == s["kappa"]["campos"]["lut_sha256"]\n',
       '    chk["lut_sha256"] = a["kappa"]["campos"]["lut_sha256"] == s["kappa"]["campos"]["lut_sha256"]\n'
       '    chk["kappa_campos"] = a["kappa"]["campos"] == s["kappa"]["campos"] and _hx(_canon(s["kappa"]["campos"])) == s["kappa"]["sha256"]   # v414\n',
       "kappa_fields_v414")
inside("verificar", '    chk["reconstrucao_exata"] = a["prova_de_reconstrucao"]["igual_ao_objeto_byte_a_byte"] is True\n',
       '    chk["reconstrucao_exata"] = a["prova_de_reconstrucao"]["igual_ao_objeto_byte_a_byte"] is True\n'
       '    chk["reconstrucao_publicada"] = s["prova_de_reconstrucao"]["igual_ao_objeto_byte_a_byte"] is True   # v414\n',
       "reconstruction_published_v414")
inside("_locate_probe_url", '    try:\n        import urllib.request\n        req = urllib.request.Request(url, method="HEAD")\n',
       '    if os.environ.get("TGL_NO_NETWORK") == "1" or os.environ.get("TGL_VOID_NO_NETWORK") == "1":\n'
       "        return False, None   # v414: o modo sem rede vale tambem para a sondagem\n"
       '    try:\n        import urllib.request\n        req = urllib.request.Request(url, method="HEAD")\n', "probe_offline")
inside("prove_coma_distance_dephasing", "    except OSError:\n        pass\n",
       "    except OSError as _e414:\n"
       '        print("[Coma] AVISO: a previsao nao foi gravada: %r" % (_e414,))   # v414: falha visivel\n', "coma_visible")
inside("prove_coma_cluster_distance_blind", "        except OSError:\n            pass\n",
       "        except OSError as _e414:\n"
       '            print("[Coma] AVISO: a previsao cega nao foi gravada: %r" % (_e414,))   # v414: falha visivel\n', "coma_blind_visible")
inside("prove_bench_lean_controls", "            results.append(run_one((900 + k, c)))\n",
       "            results.append(run_one((900 + k, c)))\n"
       '            print("   [bancada Lean] controle sequencial %d de %d" % (k + 1, len(deps)), flush=True)   # v414\n', "bench_progress_seq")
inside("selo_acom_sidecar_v399", "Recusa e' escrita no sidecar e impressa; nao derruba o rito (o gate nao se move).",
       "Recusa e' escrita no sidecar e impressa; desde a v414 o selo so' e' exposto se as duas testemunhas conferem (o gate nao se move).",
       "sidecar_docstring")
inside("prove_bench_lean_controls", "            results += list(ex.map(run_one, list(enumerate(rest))))\n",
       "            for _i414, _r414 in enumerate(ex.map(run_one, list(enumerate(rest))), 1):   # v414: progresso visivel por controle\n"
       "                results.append(_r414)\n"
       '                print("   [bancada Lean] controle %d de %d" % (_i414, len(rest)), flush=True)\n', "bench_progress")
F410 = top("_V410_FONTES").value
KS = [k.value for k in F410.keys]
i = KS.index("h0dn_leitura_dossie")
assert i + 1 < len(KS) and T0.count("h0dn_leitura_dossie") == 1, "the old pin has another reader"
edit(span(F410.keys[i])[0], span(F410.keys[i + 1])[0], "", "v410_pin_without_reader")

# ---------------- apply, and prove that nothing else moved
EDITS.sort(key=lambda e: (e[0], e[1]))
for x, y in zip(EDITS, EDITS[1:]):
    assert x[1] <= y[0], ("overlapping edits", x[3], y[3])
parts, cur = [], 0
for a, b, new, _ in EDITS:
    parts += [T0[cur:a], new]
    cur = b
T = "".join(parts + [T0[cur:]])
TREE = ast.parse(T)
compile(T, "um.py", "exec")
lines0, lines1 = T0.split("\n"), T.split("\n")
segs = lambda tree, lines: [(name_of(n), "\n".join(lines[n.lineno - 1:n.end_lineno])) for n in tree.body if name_of(n)]
norm = lambda s: s.replace("'expected_ladder': %d" % E1, "'expected_ladder': %d" % E0).replace("'escada': %d" % E1, "'escada': %d" % E0)
S0, S1 = {}, {}
for dst, src in ((S0, segs(TREE0, lines0)), (S1, segs(TREE, lines1))):
    for k, v in src:
        dst.setdefault(k, []).append(v)
ALLOWED = {"_EMBEDDED_KERNEL_FILES", "_LEAN_THEOREM_FLAGS", "prove_external_ladder", "_ESQUELETO_STONES", "UM_VERSION", "sha256_directory",
           "verify_tgl_kernel_formalization", "_QP_REUSE_V386", "_V411_SPECS", "_V413_SPECS", "_V413_SECAO", "main", "build_pt", "build_en",
           "_unified_main", "selo_acom_sidecar_v399", "_lean_source_forbidden_tokens", "_v392_scan_tokens", "_V410_FONTES",
           "_locate_probe_url", "prove_coma_distance_dephasing", "prove_coma_cluster_distance_blind", "prove_bench_lean_controls", "emit_figures",
           "compile_pdf", "verificar"}
changed = sorted(k for k in S0 if [norm(x) for x in S1.get(k, [])] != [norm(x) for x in S0[k]])
assert set(changed) <= ALLOWED, ("changed outside the declared list", sorted(set(changed) - ALLOWED))
added = sorted(set(S1) - set(S0))
assert all(re.match(r"_v414_|_V414_", k) for k in added), ("new name outside v414", added)
get = lambda k: ast.literal_eval(next(n for n in TREE.body if name_of(n) == k).value)
assert get("_EMBEDDED_KERNEL_FILES") == EMB
F1 = get("_LEAN_THEOREM_FLAGS")
assert all(F1[k] == v for k, v in FLAGS0.items()) and len(F1) == len(FLAGS0) + len(FL)
assert len(re.findall(r'(?m)^UM_VERSION[ \t]*=', T)) == 1 and len(re.findall(r"(?m)^SEALED_CODATA_ALPHA[ \t]*=", T)) == 1

# every inherited check that reads the formal file map, evaluated on the new map
pins = []
for n in TREE.body:
    nm = name_of(n)
    if not (nm and re.fullmatch(r"_V\d+_SPECS", nm)):
        continue
    try:
        specs = ast.literal_eval(n.value)
    except ValueError:
        continue
    for s in specs:
        for c in s.get("checks", []):
            cp = c.get("caminho") or []
            if cp[:1] != ["formal_files_sha256"]:
                continue
            got = FORMAL_MAP if len(cp) == 1 else FORMAL_MAP.get(cp[1])
            ok = {"igual": lambda: got == c.get("valor"), "existe": lambda: got is not None,
                  "tamanho_igual": lambda: len(got) == c["valor"], "tamanho_maior_igual": lambda: len(got) >= c["valor"]}[c["op"]]()
            pins.append([s["nome"], c["id"], bool(ok)])
assert all(ok for *_, ok in pins), [p for p in pins if not p[2]]
leftover = [(i + 1, ln.strip()[:110]) for i, ln in enumerate(lines1) if len(ln) < 2000 and re.search(r"(?<![\d.])%d(?!\d)" % E0, ln)]

raw_at = lambda p: p + bisect.bisect_left(CRLF_AT, p)
rparts, cur = [], 0
for a, b, new, _ in EDITS:
    rparts += [R0[cur:raw_at(a)], new.replace("\n", "\r\n")]
    cur = raw_at(b)
R1 = "".join(rparts + [R0[cur:]])
assert R1.replace("\r\n", "\n") == T, "the raw application differs from the checked text"
assert R1.count("\n") - R1.count("\r\n") <= LOOSE_LF, "a loose LF was created"
assert "\r" not in R1.replace("\r\n", ""), "a loose CR was created"
B = R1.encode("utf-8")
MAN = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "gerador_sha256": sha(rd(os.path.abspath(__file__))),
       "base_sha256": sha(RAW), "sha256": sha(B), "bytes": len(B), "candidato": os.path.join(OUT, "um.py"),
       "hash_formal_previsto": FORMAL, "lake_manifest_sha256": sha(EMB["lake-manifest.json"].encode("utf-8")), "entradas_do_hash": len(EMB), "escada": [E0, E1], "n_bandeiras": len(FL),
       "expected_ladder_literais": n_lad, "registros": NAMES, "mudou_so": changed, "nomes_novos": added,
       "pinos_formais_avaliados": len(pins), "bandeiras_do_custo": [len(COST_FLAGS), len(COST_DECLS)],
       "literal_da_escada_velha_que_ficou": leftover, "paginas": {k: sha(rd(v)) for k, v in PAGE.items()},
       "n_remendos": len(EDITS), "remendos": sorted({e[3] for e in EDITS}),
       "n_entradas_pinadas": len(INPUTS), "estatuto": "candidato R10; pagina R10 proposta, sem a palavra do autor; nao revisado; nao instalado; nao rodado"}
if DRY:
    print(json.dumps(MAN, ensure_ascii=False, indent=1))
    raise SystemExit(0)
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
os.makedirs(OUT, exist_ok=True)
for p, b in ((KH_P, KH_B), (os.path.join(OUT, "um.py"), B),
             (os.path.join(HERE, "CANDIDATO_v414.json"), (json.dumps(MAN, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))):
    if os.path.exists(p):
        old = rd(p)
        if old == b:
            continue
        with open(f"{p}.bak_{STAMP}", "wb") as f:
            f.write(old)
    with open(p + ".tmp", "wb") as f:
        f.write(b)
    assert os.path.getsize(p + ".tmp") == len(b)
    os.replace(p + ".tmp", p)
print(json.dumps({k: MAN[k] for k in ("sha256", "bytes", "hash_formal_previsto", "escada", "registros", "mudou_so", "n_remendos")},
                 ensure_ascii=False, indent=1))
