# -*- coding: utf-8 -*-
"""gerar_candidato_v415.py -- generates the v415 candidate um.py from the v414 candidate (read only; never writes in Nós).

usage: python -B -X utf8 gerar_candidato_v415.py [--seco]
The v415 is the v414 plus the stones listed in PEDRAS_v415.json (their kernel form, built in the sandbox C:\\t\\k415\\final by
caixa_v415.py) and one register of stones. Every textual anchor occurs exactly once (or the generation stops). Everything
that is not in the declared list of changes stays byte for byte, and that is asserted. Mold: v414\\gerar_candidato_v414.py.
What changes, and only this:
  (1) the kernel: the new stones and the TGLExt.lean root (one import per stone);
  (2) the flags of the new stones (FLAGS_v415.json), the ladder, the ledger, the version;
  (3) the data inherited registers read: the 'expected_ladder' literals, the H0DN baseline ladder, the pin of the root;
  (4) the exact pins of the v414 registers that grow with the kernel: arquivo_unico_v414 u1/u2 re-pinned to this kernel (their
      statements stay true), kh_n1_cobertura_v414 k2/k3/k6 to >= (the precedent v414 applied to v413);
  (5) the inclusion of the sealed base by path: the v413 base plus what v414 and v415 add (_v415_base_included);
  (6) the article section from the page O_QUE_FICA_CLARO_v415(.md|_en.md);
  (7) the registers of v415 (pedras_v415, kh_n1_cobertura_v415) and their runtime block;
  (8) the hooks in main, in the seal and in the article;
  (9) the degree of the final proof of the single gate (gate_prova_final_v415.py: read after every register, before the article
      and the seal) and the second pass of the kernel build (segunda_passada_build_v415.py: only when the first pass logged
      failed targets).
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
V414 = os.path.join(os.path.dirname(HERE), "v414")
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
SB = r"C:\t\k415\final"
OUT = r"C:\t\k415\candidato"
DRY = "--seco" in sys.argv
sha = lambda b: hashlib.sha256(b).hexdigest()
rd = lambda p: open(p, "rb").read()
js = lambda p: json.loads(rd(p))
last = lambda pat: max(glob.glob(os.path.join(HERE, pat)))
FORBIDDEN = re.compile(r"(?<!NOT_)(?<!UN)CONF" + r"IRMED|(?<!AP)PRO" + r"VED_BY|TGL_PRO" + r"VED")
HISTORY = re.compile(r"operador (?:disse|pediu|mandou|corrigiu|fechou|leu)|gerência|gerencia c1|candidata R\d|revisão de terceiro|\bD4\d\d\.\d|Kimi|Codex", re.I)

P15 = js(os.path.join(HERE, "PEDRAS_v415.json"))
NAMES15 = [s["modulo"] for s in P15["pedras"]]
NEW = ["TGLExt/%s.lean" % n for n in NAMES15]
MAN14 = js(os.path.join(V414, "CANDIDATO_v414.json"))
RAW = rd(MAN14["candidato"])
assert sha(RAW) == MAN14["sha256"], "the base is not the v414 candidate of the manifest"
SEAL0 = js(os.path.join(NOS, "um_absoluto_selo.json"))
assert SEAL0["um_version"] == "v413" and sha(rd(os.path.join(NOS, "um.py"))) == SEAL0["sha256"]["um.py"] == MAN14["base_sha256"], \
    "the sealed base in Nós is not the v413 the v414 candidate was built on"
CORE0 = js(os.path.join(NOS, "um_absoluto.json"))["core"]
R0 = RAW.decode("utf-8")
assert "\r" not in R0.replace("\r\n", ""), "loose CR in the base"
CRLF_AT = []
_k = 0
for _m in re.finditer("\r\n", R0):
    CRLF_AT.append(_m.start() - _k)
    _k += 1
LOOSE_LF = R0.count("\n") - len(CRLF_AT)
T0 = R0.replace("\r\n", "\n")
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


# ---------------- (1) the kernel
_BLD_P = last(os.path.join("kernel", "RECIBO_KERNEL_CANDIDATO_v415_*.json"))
_AUD_P = last(os.path.join("kernel", "RECIBO_AUDIT_CANDIDATO_v415_*.json"))
# the build and the audit must be of the same sandbox pass (the same stamp), never the newest of each taken apart
assert os.path.basename(_AUD_P) == os.path.basename(_BLD_P).replace("RECIBO_KERNEL_", "RECIBO_AUDIT_"), \
    ("the newest build and audit receipts are of different passes", _BLD_P, _AUD_P)
BLD, AUD = js(_BLD_P), js(_AUD_P)
assert BLD["rc"] == 0 and AUD["rc"] == 0 and not AUD["perdidas"] and not AUD["fora_do_trio"] and AUD["sorryAx_no_log"] == 0
assert AUD.get("nao_lidas") == [], ("the audit receipt does not classify every new declaration (or predates the fix)", (AUD.get("nao_lidas") or [])[:5])
assert [r["modulo"] for r in BLD["pedras"]] == NAMES15 and all(r["sha256"] == s["sha256_limpa"] for r, s in zip(BLD["pedras"], P15["pedras"])), \
    "the sandbox build is not of the stones of PEDRAS_v415.json"
assert BLD["pedras_v415_sha256"] == sha(rd(os.path.join(HERE, "PEDRAS_v415.json"))), "PEDRAS_v415.json changed after the sandbox build"
d = top("_EMBEDDED_KERNEL_FILES").value
EMB0 = ast.literal_eval(d)
assert len(EMB0) == MAN14["entradas_do_hash"] == 1949
KSPAN = {ast.literal_eval(k): span(v) for k, v in zip(d.keys, d.values)}
EMB = dict(EMB0)
for rel in ["TGLExt.lean"] + NEW:
    EMB[rel] = rd(os.path.join(SB, *rel.split("/"))).decode("utf-8")
for rel, txt in EMB0.items():
    if rel != "TGLExt.lean":
        assert rd(os.path.join(SB, *rel.split("/"))).decode("utf-8") == txt, "sandbox differs from the embedded base: " + rel
assert EMB["TGLExt.lean"].startswith(EMB0["TGLExt.lean"].rstrip("\n")), "the new root does not extend the v414 root"
edit(*KSPAN["TGLExt.lean"], repr(EMB["TGLExt.lean"]), "kernel:TGLExt.lean")
_, db = span(d)
assert T0[db - 2:db] == "\n}"
edit(db - 1, db - 1, "".join("    %r: %r,\n" % (r, EMB[r]) for r in NEW), "kernel:v415")
FORMAL_MAP = {r: sha(t.encode("utf-8")) for r, t in EMB.items()}
h = hashlib.sha256()
for r in sorted(FORMAL_MAP):
    h.update(r.encode("utf-8"))
    h.update(FORMAL_MAP[r].encode("utf-8"))
FORMAL = h.hexdigest()
assert FORMAL == BLD["hash_formal_previsto"] and len(EMB) == BLD["entradas_do_hash"] == len(EMB0) + len(NEW)

# ---------------- (2) flags, ladder, ledger, version
F = js(os.path.join(HERE, "kernel", "FLAGS_v415.json"))
assert all(F["checagens"].values()), F["checagens"]
E0, E1 = F["escada"]
assert E0 == MAN14["escada"][1] == 18742
FL = [(k, n) for k, n, _, _ in F["flags"]]
assert E1 == E0 + len(FL)
fv = top("_LEAN_THEOREM_FLAGS").value
FLAGS0 = ast.literal_eval(fv)
_, fb = span(fv)
assert T0[fb - 2:fb] == "\n}" and not ({k for k, _ in FL} & set(FLAGS0))
assert not ({n for _, n in FL} & set(FLAGS0.values())), "a v415 flag points to a declaration that already has a flag"
edit(fb - 1, fb - 1, "    # v415: os %d modulos novos de TGLExt/ (%d bandeiras, so' declaracao nomeada)\n" % (len(NEW), len(FL))
     + "".join('    "%s": "%s",\n' % kn for kn in FL), "flags")
lad = [n for n in top("prove_external_ladder").body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "ext_flags"]
assert len(lad) == 1 and len(ast.literal_eval(lad[0].value)) == E0
p = LS[lad[0].value.end_lineno - 1]
assert T0[p:span(lad[0].value)[1]].strip() == "]"
edit(p, p, "        # v415: os %d modulos novos\n" % len(NEW) + "".join('        "%s",\n' % k for k, _ in FL), "ladder")
sv = top("_ESQUELETO_STONES").value
p = LS[sv.end_lineno - 1]
assert T0[p:span(sv)[1]].strip() == "]"
edit(p, p, "    # v415: os %d modulos novos\n" % len(NEW) + "".join('    ("v415", "%s", "%s", None, None),\n' % (n.replace("_", "\\\\_"), r) for n, r in zip(NAMES15, NEW)), "ledger")   # the shown name goes into a LaTeX table: "_" is written "\\_", as the v412 rows already do
m = anchor(r'^UM_VERSION = "v414"   # ([^\n]*)\n', "version")
edit(m.start(), m.end(), ('UM_VERSION = "v415"   # v415: %d modulos novos de TGLExt/ (%d bandeiras, a escada %d -> %d), o registro das pedras e o degrau da prova final do gate unico; %s\n'
                          % (len(NEW), len(FL), E0, E1, m.group(1))), "version")

# ---------------- (3) what inherited registers read as data
n_lad = 0
for mm in re.finditer(r"'expected_ladder': %d(?!\d)" % E0, T0):
    edit(mm.start(), mm.end(), "'expected_ladder': %d" % E1, "expected_ladder")
    n_lad += 1
assert n_lad == MAN14["expected_ladder_literais"], ("expected_ladder literals", n_lad)
a, b = span(top("_V411_H0DN_CONTRACT").value)
mm = list(re.finditer(r"'escada': %d(?!\d)" % E0, T0[a:b]))
assert len(mm) == 1
edit(a + mm[0].start(), a + mm[0].end(), "'escada': %d" % E1, "h0dn_ladder")
ROOT0 = sha(EMB0["TGLExt.lean"].encode("utf-8"))
assert T0.count(ROOT0) == 1
p = T0.index(ROOT0)
edit(p, p + 64, FORMAL_MAP["TGLExt.lean"], "root_pin")

# ---------------- (4) the exact pins of the v414 registers that grow with the kernel
sa, sb, SP14 = literal_block("_V414_SPECS")
FORMAL14 = MAN14["hash_formal_previsto"]
seen = set()
for s in SP14:
    for c in s["checks"]:
        key = (s["nome"], c["id"])
        if key == ("arquivo_unico_v414", "u1"):
            assert c["op"] == "tamanho_igual" and c["valor"] == len(EMB0)
            c["valor"] = len(EMB)          # «exatamente as embutidas»: still true, with this kernel
            seen.add(key)
        elif key == ("arquivo_unico_v414", "u2"):
            assert c["op"] == "igual" and c["valor"] == FORMAL14
            c["valor"] = FORMAL            # «o previsto do embutido»: still true, with this kernel
            seen.add(key)
        elif s["nome"] == "kh_n1_cobertura_v414" and c["id"] in ("k2", "k3", "k6"):
            c["op"] = {"k2": "maior_igual", "k3": "maior_igual", "k6": "tamanho_maior_igual"}[c["id"]]
            c["descricao"] = {"k2": "constantes cobertas nao sao menos que as do sandbox da v414",
                              "k3": "teoremas cobertos nao sao menos que os do sandbox da v414",
                              "k6": "o relatorio de axiomas nao tem menos entradas que as constantes do sandbox da v414"}[c["id"]]
            seen.add(key)
assert len(seen) == 5, seen
edit(sa, sb, pprint.pformat(SP14, width=160, sort_dicts=False), "v414_pins")

# ---------------- (5) the inclusion of the sealed base by path
B14 = ast.literal_eval(top("_V414_BASE").value)
assert B14["n"] == 1940 and len(B14["added"]) == 9
BASE15 = {"n": B14["n"], "paths_sha256": B14["paths_sha256"], "added": list(B14["added"]) + NEW}
left = sorted(set(EMB) - set(BASE15["added"]))
assert len(left) == BASE15["n"] and sha("\n".join(left).encode("utf-8")) == BASE15["paths_sha256"], "the sealed v413 base is not included"
inside("verify_tgl_kernel_formalization", 'res["formal_base_paths_included"] = _v414_base_included(hd["files"])   # v414: inclusao por caminho',
       'res["formal_base_paths_included"] = _v415_base_included(hd["files"])   # v415: a base selada, mais o que a v414 e a v415 acrescentam', "base_included")

# ---------------- (6) the v415 article section, from the page
PAGE = {"pt": os.path.join(HERE, "o_que_fica_claro_v415", "O_QUE_FICA_CLARO_v415.md"),
        "en": os.path.join(HERE, "o_que_fica_claro_v415", "O_QUE_FICA_CLARO_v415_en.md")}
MATH = [("θ\\_M", "$\\theta_M$"), ("≥", "$\\geq$"), ("‖", "$\\|$"), ("III₁", "III$_1$"), ("τ★", "$\\tau$$\\star$"), ("|φ|", "$|\\varphi|$"), ("φ", "$\\varphi$"),
        ("β", "$\\beta$"), ("Λ", "$\\Lambda$"), ("→", "$\\rightarrow$"), ("−", "$-$"), ("·", "$\\cdot$"), ("²", "$^2$"), ("η", "$\\eta$"), ("λ", "$\\lambda$"),
        ("′", "$^{\\prime}$"), ("₀", "$_0$"), ("ℓ", "$\\ell$"), ("≠", "$\\neq$"), ("≤", "$\\leq$"),
        ("2ⁿ", "$2^n$"), ("2ᵏ", "$2^k$"), ("ⁿ", "$^n$"), ("ᵏ", "$^k$"), ("⊕", "$\\oplus$"), ("↔", "$\\leftrightarrow$"), ("₁", "$_1$"), ("₂", "$_2$"),
        ("∅", "$\\emptyset$"), ("×", "$\\times$"),
        ("√n", "$\\sqrt{n}$"), ("ρ", "$\\rho$"), ("Ω", "$\\Omega$"), ("ω", "$\\omega$")]   # 25/11: the absolute state in the P = nP section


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
# the article's own section on P = nP, from its page (the abstract and the article's end are in artigo_v415.py)
PNP_PAGE = {"pt": os.path.join(HERE, "o_que_fica_claro_v415", "P_IGUAL_NP_v415.md"),
            "en": os.path.join(HERE, "o_que_fica_claro_v415", "P_IGUAL_NP_v415_en.md")}
PNP_TEX = {lg: to_tex(rd(PNP_PAGE[lg]).decode("utf-8").replace("\r\n", "\n"))[0] for lg in ("pt", "en")}
PNP_MD = rd(PNP_PAGE["pt"]).decode("utf-8").replace("\r\n", "\n").strip("\n")
NON_LATIN = sorted({c for c in "".join(PNP_TEX["pt"] + PNP_TEX["en"]) if ord(c) > 0x17F and c not in "–—’“”"})
assert not NON_LATIN, ("symbol without LaTeX form in the P = nP section", NON_LATIN)

# ---------------- (7) the registers of v415
alog = rd(AUD["log"])
assert sha(alog) == AUD["log_sha256"]
KH = {"versao": "v415", "duracao_audit_s": AUD["segundos"], "sorryAx_no_log_do_audit": alog.count(b"sorryAx"),
      "novas_no_trio": not AUD["fora_do_trio"], "decl": AUD["cobertura"]["decl"], "thm": AUD["cobertura"]["thm"],
      "novas": AUD["novas"], "perdidas": AUD["perdidas"], "n_bandeiras": len(FL), "log_sha256": sha(alog)}
KH_B = (json.dumps(KH, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
KH_P = os.path.join(HERE, "kernel", "KH_N1_v415.json")
FONTES = {"kh_n1_v415": {"arquivo": KH_P, "bytes": len(KH_B), "sha256": sha(KH_B),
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
        check("h7", "a guarda de frases herdada sobre o corpo deste registro: zero violacao", ["guarda_frases_v415", name, "n_violacoes"], "igual", 0),
        check("h8", "a guarda examinou mais de zero unidades", ["guarda_frases_v415", name, "n_unidades_examinadas"], "maior_igual", 1),
    ]


def plain(s):
    return re.sub(r"\*\*|`", "", s)


PT_MD = rd(PAGE["pt"]).decode("utf-8").replace("\r\n", "\n")


def section(n):
    body = re.split(r"(?m)^## ", PT_MD)[n]
    return [plain(re.sub(r"^- ", "", x)) for x in body.split("\n")[1:] if x.strip()]


def bullets(n):
    """The list items of section n of the PT page (the stones and the contracts), without the Markdown marks."""
    body = re.split(r"(?m)^## ", PT_MD)[n]
    return [plain(x[2:]) for x in body.split("\n")[1:] if x.startswith("- ")]


ND = ["que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)",
      "número novo da natureza: nenhum entra nesta versão"]
TX = P15["texto_do_registro"]      # the register's own lines, written with the page (statements only)


def spec(name, prefix, suffix, status, diz, lim, nd, checks, flags=(), decls=(), fontes=(), extras=None):
    return {"nome": name, "veredito_prefixo": prefix, "veredito_sufixo": suffix, "estatuto": status, "fontes": list(fontes),
            "verbatins": [], "kernel_flags": list(flags), "kernel_decls": list(decls), "checks": inherited(name) + checks,
            "erratas": [], "limites": lim, "diz": diz, "nao_diz": nd + ND, "leituras_do_operador": [], "extras": extras or {}}


COV = AUD["cobertura"]
SPECS = [
    spec("pedras_v415", "TGL_STONES_V415", TX["veredito_sufixo"], TX["estatuto"], ["[REAL] " + x for n_ in TX["secoes_diz"] for x in bullets(n_)],
         TX["limites"], TX["nao_diz"], [], [k for k, _ in FL], [n for _, n in FL],
         extras={"n_modulos": len(NEW), "n_bandeiras": len(FL), "modulos": NAMES15}),
    spec("kh_n1_cobertura_v415", "TGL_AXIOM_COVERAGE_V415",
         "EVERY_DECLARATION_IN_THE_TRIO__NOTHING_OF_THE_BASE_LOST",
         "[REAL — o relatório de axiomas do kernel deste rito e a medida do Audit do sandbox]",
         ["[REAL] toda declaração do kernel desta versão está no relatório de axiomas, só com os três axiomas"],
         ["[REAL] validade no kernel não é creditação; esta cobertura não move o gate (quem o move é o degrau da prova final)"], [],
         [check("k1", "a cobertura do kernel do rito passou", ["axiom_coverage_v392", "ok"], "verdadeiro", None, "kf"),
          check("k2", "constantes cobertas == as do sandbox desta versao", ["axiom_coverage_v392", "decl"], "igual", COV["decl"], "kf"),
          check("k3", "teoremas cobertos == os do sandbox desta versao", ["axiom_coverage_v392", "thm"], "igual", COV["thm"], "kf"),
          check("k4", "nenhuma constante fora do trio", ["axiom_coverage_v392", "fora_do_trio"], "igual", 0, "kf"),
          check("k5", "nenhum nome que o leitor nao leia", ["axiom_coverage_v392", "nao_lidas_pelo_regex"], "igual", 0, "kf"),
          check("k6", "uma entrada por constante coberta", ["axiom_report"], "tamanho_igual", COV["decl"], "kf"),
          check("k7", "a contagem coberta nao e' menor que a da v414", ["axiom_coverage_v392", "decl"], "maior_igual", AUD["relatorio_v414"], "kf"),
          check("k9", "sorryAx ausente do log do Audit do sandbox", ["sorryAx_no_log_do_audit"], "igual", 0, "fonte:kh_n1_v415"),
          check("k10", "as entradas novas estao no trio", ["novas_no_trio"], "verdadeiro", None, "fonte:kh_n1_v415"),
          check("k11", "as fontes da base selada estao todas, por caminho", ["formal_base_paths_included"], "verdadeiro", None, "kf"),
          check("k12", "os fontes em disco eram os embutidos, byte a byte, antes do build", ["embedded_on_disk_before_build", "all_same"], "verdadeiro", None, "kf"),
          check("k13", "nenhuma declaracao da v414 perdida, por nome, na medida do Audit do sandbox", ["perdidas"], "igual", 0, "fonte:kh_n1_v415")],
         fontes=["kh_n1_v415"], extras={"novas": AUD["novas"], "n_bandeiras": len(FL)}),
]
NAMES = [s["nome"] for s in SPECS]
for s in SPECS:
    assert len({c["id"] for c in s["checks"]}) == len(s["checks"]), s["nome"]
    assert not FORBIDDEN.search(s["veredito_prefixo"] + s["veredito_sufixo"]), s["nome"]

CODE = '''def _v415_secao_tex(lang_):
    """v415 -- the article section, checked by the inherited phrase guard before it is emitted (violation = visible failure)."""
    t_ = _v412_travessia("artigo:" + lang_, list(_V415_SECAO[lang_]), "tex")
    if not t_["ok"]:
        raise ValueError("the inherited phrase guard refuses the v415 article section (%s): %r" % (lang_, t_["violacoes"][:3]))
    return list(_V415_SECAO[lang_])


def _v415_rodar_specs(core_):
    """v415 -- runs the registers by specification (engine of v392), each one first through the inherited phrase guard."""
    gv_ = {}
    for s_ in _V415_SPECS:
        try:
            t_ = _v412_travessia("registro:" + s_["nome"], {"corpo": {k_: s_.get(k_) for k_ in ("erratas", "limites", "diz", "nao_diz", "leituras_do_operador", "extras")},
                                                           "veredito": s_["veredito_prefixo"] + "__" + s_["veredito_sufixo"]})
            gv_[s_["nome"]] = {"n_unidades_examinadas": t_["n_unidades"], "n_violacoes": len(t_["violacoes"])}
        except Exception as e_:   # noqa: BLE001
            gv_[s_["nome"]] = {"n_unidades_examinadas": 0, "n_violacoes": -1, "erro": repr(e_)[:200]}
    core_["guarda_frases_v415"] = gv_
    for s_ in _V415_SPECS:
        try:
            core_[s_["nome"]] = _v392_registro(s_, core_)
        except Exception as e_:   # noqa: BLE001
            core_[s_["nome"]] = {"verdict": "%s__NOT_RECORDED_THIS_RUN__RUNTIME_ERROR" % s_["veredito_prefixo"],
                                 "all_verified": False, "error": repr(e_)[:400], "does_not_gate_core": True}
    return [s_["nome"] for s_ in _V415_SPECS]


def _v415_base_included(files):
    """Inclusion by path: take away the paths v414 and v415 add and what is left must be exactly the pinned set of the sealed base."""
    left = sorted(set(files) - set(_V415_BASE["added"]))
    return len(left) == _V415_BASE["n"] and hashlib.sha256("\\n".join(left).encode("utf-8")).hexdigest() == _V415_BASE["paths_sha256"]
'''
PP = lambda v: pprint.pformat(v, width=160, sort_dicts=False)
BLOCK = ("# ====================== v415 -- %d modulos novos de TGLExt/ e o registro das pedras; o arquivo unico e as entradas sao os da v414.\n" % len(NEW)
         + "# A guarda de frases e' a herdada. Validade no kernel nao e' creditacao; o gate se move so' pelo degrau da prova final.\n"
         + CODE + "\n\n"
         + "_V415_SECAO = " + PP(SECAO) + "\n_V415_SPECS = " + PP(SPECS) + "\n_V415_NOMES_REGISTROS = " + repr(NAMES)
         + "\n_V415_FONTES = " + PP(FONTES) + "\n_V415_VERBATINS2 = {}   # vazio: a v415 nao embute fala\n"
         + "_V415_BASE = " + PP(BASE15) + "\n"
         + "_V392_FONTES.update(_V415_FONTES)\n_V392_VERBATINS2.update(_V415_VERBATINS2)\n\n\n")
ast.parse(BLOCK)
assert not FORBIDDEN.search(BLOCK) and not HISTORY.search(BLOCK) and not re.search(r"0[.,]0120313", BLOCK), \
    (FORBIDDEN.findall(BLOCK)[:3], HISTORY.findall(BLOCK)[:3])
m = anchor(r"^# ====================== v414 -- [^\n]*\n", "runtime")
edit(m.start(), m.start(), BLOCK, "runtime_v415")

# ---------------- (8) main, seal, article
m = anchor(r'^        print\("   \[v414\] AVISO: os registros por spec da v414 nao rodaram: %r" % \(_e414,\)\)\n', "registers")
edit(m.end(), m.end(),
     "    try:   # v415: os registros por especificacao\n"
     "        _n415 = _v415_rodar_specs(core)\n"
     '        print("   [v415] registros por spec: %s | selados %d de %d" % (" | ".join("%s=%s" % (k_, "SELOU" if (core.get(k_) or {}).get("all_verified") is True else "NAO") '
     'for k_ in _n415), sum(1 for k_ in _n415 if (core.get(k_) or {}).get("all_verified") is True), len(_n415)))\n'
     "    except Exception as _e415:\n"
     '        print("   [v415] AVISO: os registros por spec da v415 nao rodaram: %r" % (_e415,))\n', "main_registers")
m = anchor(r'^            "external_inputs_v414": _v414_external_inputs\(core\),\n', "seal")
edit(m.end(), m.end(),
     '            "registros_v415": {n_: {k_: (core.get(n_) or {}).get(k_) for k_ in ("verdict", "all_verified")} for n_ in _V415_NOMES_REGISTROS},\n', "seal")
# the article's form (artigo_v415.py): registered BEFORE the v415 section, so that the P = nP section comes first at the same anchor
import importlib.util as _ilu0
_sa0 = _ilu0.spec_from_file_location("artigo_v415", os.path.join(HERE, "artigo_v415.py"))
ARTMOD = _ilu0.module_from_spec(_sa0)
_sa0.loader.exec_module(ARTMOD)
_art_txt = ARTMOD.FUNCS + ARTMOD.data_block(PNP_TEX, PNP_MD)
assert not FORBIDDEN.search(_art_txt) and not HISTORY.search(_art_txt) and not re.search(r"0[.,]0120313", _art_txt), \
    (FORBIDDEN.findall(_art_txt)[:3], HISTORY.findall(_art_txt)[:3])
ast.parse(_art_txt)
ART_CHANGED = ARTMOD.apply(T0, span, top, anchor, edit, inside, PNP_TEX, PNP_MD)
for lg in ("pt", "en"):
    m = anchor(r'^    # v414 -- a secao do artigo, da pagina publica; nada aqui move o gate\.\n    for _l414s in _v414_secao_tex\("%s"\):\n' % lg, "article")
    edit(m.start(), m.start(), "    # v415 -- a secao do artigo, da pagina publica.\n"
         '    for _l415s in _v415_secao_tex("%s"):\n        s.append(_l415s)\n' % lg, "article_" + lg)

# ---------------- (9) the single gate (the degree of the final proof) and the second pass of the kernel build
import importlib.util as _ilu


def _load_mod(nm):
    s_ = _ilu.spec_from_file_location(nm, os.path.join(HERE, nm + ".py"))
    m_ = _ilu.module_from_spec(s_)
    s_.loader.exec_module(m_)
    return m_


GATEMOD, PASSMOD = _load_mod("gate_prova_final_v415"), _load_mod("segunda_passada_build_v415")
for _txt in (GATEMOD.funcs(), GATEMOD.main_block(), GATEMOD.SEAL, PASSMOD.FUNCS, PASSMOD.CALL):
    assert not FORBIDDEN.search(_txt) and not HISTORY.search(_txt) and not re.search(r"0[.,]0120313", _txt), \
        (FORBIDDEN.findall(_txt)[:3], HISTORY.findall(_txt)[:3])
GATEMOD.apply(T0, span, top, anchor, edit)
PASSMOD.apply(T0, span, top, anchor, edit)
# the gate this candidate is expected to reach, computed by the same code from the sealed v413 (its four-degree verdict and its
# H0DN x BG1 register, which the run recomputes from the same pinned bytes); a pinned computational term counts as passing
_NSG = {"re": re, "math": __import__("math"), "json": json, "os": os, "OUT": None, "FORMAL_DIR": None, "_find_lake": lambda: None,
        "run_process_checked": None}
exec(compile(GATEMOD.funcs(), "gate_funcs", "exec"), _NSG)
GATE4 = SEAL0["qg_closure_verdict"]
assert GATE4 == ((CORE0.get("qg_closure") or {}).get("gate") or {}).get("verdict")
NAT0 = _NSG["_v415_nature_flag"](CORE0.get("h0dn_bg1_v411"))
GATE_ESPERADO = _NSG["_v415_evaluate_final_proof"](GATE4, NAT0["flag"], bool(GATEMOD.COMPUTATIONAL_TERMS))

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
ALLOWED = {"_EMBEDDED_KERNEL_FILES", "_LEAN_THEOREM_FLAGS", "prove_external_ladder", "_ESQUELETO_STONES", "UM_VERSION", "_V414_SPECS",
           "verify_tgl_kernel_formalization", "main", "build_pt", "build_en", "_V411_SPECS"} | set(ART_CHANGED)
changed = sorted(k for k in S0 if [norm(x) for x in S1.get(k, [])] != [norm(x) for x in S0[k]])
assert set(changed) <= ALLOWED, ("changed outside the declared list", sorted(set(changed) - ALLOWED))
added = sorted(set(S1) - set(S0))
assert all(re.match(r"_v415_|_V415_", k) for k in added), ("new name outside v415", added)
get = lambda k: ast.literal_eval(next(n for n in TREE.body if name_of(n) == k).value)
assert get("_EMBEDDED_KERNEL_FILES") == EMB
F1 = get("_LEAN_THEOREM_FLAGS")
assert all(F1[k] == v for k, v in FLAGS0.items()) and len(F1) == len(FLAGS0) + len(FL)
assert len(re.findall(r'(?m)^UM_VERSION[ \t]*=', T)) == 1 and len(re.findall(r"(?m)^SEALED_CODATA_ALPHA[ \t]*=", T)) == 1

# every inherited check that reads the formal file map, the formal hash or the axiom coverage, evaluated on this kernel
pins = []
NUM = {"formal_source_hash": FORMAL, "axiom_coverage_v392.decl": COV["decl"], "axiom_coverage_v392.thm": COV["thm"],
       "axiom_coverage_v392.fora_do_trio": 0, "axiom_report": COV["decl"]}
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
            if c.get("onde") != "kf":
                continue
            cp = c.get("caminho") or []
            key = ".".join(cp)
            if cp[:1] == ["formal_files_sha256"]:
                got = FORMAL_MAP if len(cp) == 1 else FORMAL_MAP.get(cp[1])
            elif key in NUM:
                got = NUM[key]
            else:
                continue
            op, val = c["op"], c.get("valor")
            ok = {"igual": lambda: got == val, "existe": lambda: got is not None, "maior_igual": lambda: got >= val,
                  "tamanho_igual": lambda: (len(got) if isinstance(got, dict) else got) == val,
                  "tamanho_maior_igual": lambda: (len(got) if isinstance(got, dict) else got) >= val}[op]()
            pins.append([s["nome"], c["id"], key, bool(ok)])
assert all(p[3] for p in pins), [p for p in pins if not p[3]]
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
REG14 = list(ast.literal_eval(top("_V414_NOMES_REGISTROS").value))
MAN = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "gerador_sha256": sha(rd(os.path.abspath(__file__))),
       "base_sha256": MAN14["base_sha256"], "base_gerador_sha256": sha(RAW), "sha256": sha(B), "bytes": len(B), "candidato": os.path.join(OUT, "um.py"),
       "hash_formal_previsto": FORMAL, "lake_manifest_sha256": sha(EMB["lake-manifest.json"].encode("utf-8")), "entradas_do_hash": len(EMB),
       "escada": [E0, E1], "n_bandeiras": len(FL), "cobertura": COV, "expected_ladder_literais": n_lad, "registros": REG14 + NAMES,
       "registros_v415": NAMES, "pedras": NAMES15, "mudou_so": changed, "nomes_novos": added, "pinos_avaliados": len(pins),
       "literal_da_escada_velha_que_ficou": leftover, "paginas": {k: sha(rd(v)) for k, v in PAGE.items()},
       "n_remendos": len(EDITS), "remendos": sorted({e[3] for e in EDITS}),
       "gate_quatro_degraus": GATE4, "gate_esperado": GATE_ESPERADO["verdict"], "gate_caminho_esperado": GATE_ESPERADO["path"],
       "natureza_lida_do_selo_v413": {k_: NAT0[k_] for k_ in ("flag", "n_sigma", "z_null")},
       "termos_computacionais_pinados": [list(t_) for t_ in GATEMOD.COMPUTATIONAL_TERMS],
       "gate_modulo_sha256": sha(rd(os.path.join(HERE, "gate_prova_final_v415.py"))),
       "segunda_passada_sha256": sha(rd(os.path.join(HERE, "segunda_passada_build_v415.py"))),
       "artigo_modulo_sha256": sha(rd(os.path.join(HERE, "artigo_v415.py"))),
       "paginas_p_igual_np": {k: sha(rd(v)) for k, v in PNP_PAGE.items()},
       "estatuto": "candidato v415; pagina proposta, sem a palavra do autor; nao instalado; nao rodado"}
if DRY:
    print(json.dumps(MAN, ensure_ascii=False, indent=1))
    raise SystemExit(0)
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
os.makedirs(OUT, exist_ok=True)
for p, b in ((KH_P, KH_B), (os.path.join(OUT, "um.py"), B),
             (os.path.join(HERE, "CANDIDATO_v415.json"), (json.dumps(MAN, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))):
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
print(json.dumps({k: MAN[k] for k in ("sha256", "bytes", "hash_formal_previsto", "escada", "n_bandeiras", "cobertura", "registros_v415", "mudou_so", "n_remendos")},
                 ensure_ascii=False, indent=1))
