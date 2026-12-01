# -*- coding: utf-8 -*-
"""gerar_candidato_v416.py -- generates the v416 candidate um.py from the sealed v415 in Nós (read only; never writes in Nós).

usage: python -B -X utf8 gerar_candidato_v416.py [--seco]
The v416 is the v415 plus the stones listed in PEDRAS_v416.json (their kernel form, built in the sandbox C:\\t\\k416\\final by
caixa_v416.py) and one register of stones. Every textual anchor occurs exactly once (or the generation stops). Everything
that is not in the declared list of changes stays byte for byte, and that is asserted. Mold: v415\\gerar_candidato_v415.py.
What changes, and only this:
  (1) the kernel: the new stones and the TGLExt.lean root (one import per stone);
  (2) the flags of the new stones (FLAGS_v416.json), the ladder, the ledger, the version;
  (3) the data inherited registers read: the 'expected_ladder' literals, the H0DN baseline ladder, the pin of the root; and the
      pins of the two inputs the house emits again at every sealed run (the canonical form beside the program and the pillar
      result in Nós), which become the bytes the sealed v415 pins;
  (4) the exact pins of the inherited registers that grow with the kernel: arquivo_unico_v414 u1/u2 re-pinned to this kernel (their
      statements stay true), kh_n1_cobertura_v415 k2/k3/k6 to >= (the precedent v415 applied to v414);
  (5) the inclusion of the sealed base by path: the pinned base plus what v414, v415 and v416 add (_v416_base_included);
  (6) the article: the section of the v416 from the page O_QUE_FICA_CLARO_v416(.md|_en.md), before the section of the v415; the
      article's own section on P = nP from the page P_IGUAL_NP_v416(.md|_en.md) (the data the v415 functions read, replaced in
      place); one sentence more in the paragraph on computation of the abstract; the block that stood under the title goes on
      landing right after the section on P = nP (its landmark is now the section of the v416);
  (7) the registers of v416 (pedras_v416, kh_n1_cobertura_v416) and their runtime block;
  (8) the hooks in main, in the seal and in the article.
The gate is not touched: the degree of the final proof of the v415 reads the same register of nature and the same kernel term.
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
V415 = os.path.join(os.path.dirname(HERE), "v415")
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
SB = r"C:\t\k416\final"
OUT = r"C:\t\k416\candidato"
DRY = "--seco" in sys.argv
sha = lambda b: hashlib.sha256(b).hexdigest()
rd = lambda p: open(p, "rb").read()
js = lambda p: json.loads(rd(p))
last = lambda pat: max(glob.glob(os.path.join(HERE, pat)))
FORBIDDEN = re.compile(r"(?<!NOT_)(?<!UN)CONF" + r"IRMED|(?<!AP)PRO" + r"VED_BY|TGL_PRO" + r"VED")
HISTORY = re.compile(r"operador (?:disse|pediu|mandou|corrigiu|fechou|leu)|gerência|gerencia c1|candidata R\d|revisão de terceiro|\bD4\d\d\.\d|Kimi|Codex", re.I)

P16 = js(os.path.join(HERE, "PEDRAS_v416.json"))
NAMES16 = [s["modulo"] for s in P16["pedras"]]
NEW = ["TGLExt/%s.lean" % n for n in NAMES16]
MAN15 = js(os.path.join(V415, "CANDIDATO_v415.json"))
RAW = rd(os.path.join(NOS, "um.py"))
SEAL0 = js(os.path.join(NOS, "um_absoluto_selo.json"))
assert SEAL0["um_version"] == "v415" and sha(RAW) == SEAL0["sha256"]["um.py"] == MAN15["sha256"], \
    "the base is not the sealed v415 of Nós (the candidate of the v415 manifest)"
CORE0 = js(os.path.join(NOS, "um_absoluto.json"))["core"]
KF0 = CORE0["kernel_formalization"]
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
    if isinstance(val, str) and T0[a - 1:a] == "(" and T0[b:b + 1] == ")":
        a, b = a - 1, b + 1          # a long string is written as a parenthesised concatenation: the node's span leaves the parentheses out
    assert pprint.pformat(val, width=160, sort_dicts=False) == T0[a:b], "pformat is not idempotent: " + var
    return a, b, val


# ---------------- (1) the kernel
_BLD_P = last(os.path.join("kernel", "RECIBO_KERNEL_CANDIDATO_v416_*.json"))
_AUD_P = last(os.path.join("kernel", "RECIBO_AUDIT_CANDIDATO_v416_*.json"))
# the build and the audit must be of the same sandbox pass (the same stamp), never the newest of each taken apart
assert os.path.basename(_AUD_P) == os.path.basename(_BLD_P).replace("RECIBO_KERNEL_", "RECIBO_AUDIT_"), \
    ("the newest build and audit receipts are of different passes", _BLD_P, _AUD_P)
BLD, AUD = js(_BLD_P), js(_AUD_P)
assert BLD["rc"] == 0 and AUD["rc"] == 0 and not AUD["perdidas"] and not AUD["fora_do_trio"] and AUD["sorryAx_no_log"] == 0
assert AUD.get("nao_lidas") == [], ("the audit receipt does not classify every new declaration", (AUD.get("nao_lidas") or [])[:5])
assert [r["modulo"] for r in BLD["pedras"]] == NAMES16 and all(r["sha256"] == s["sha256_limpa"] for r, s in zip(BLD["pedras"], P16["pedras"])), \
    "the sandbox build is not of the stones of PEDRAS_v416.json"
assert BLD["pedras_v416_sha256"] == sha(rd(os.path.join(HERE, "PEDRAS_v416.json"))), "PEDRAS_v416.json changed after the sandbox build"
d = top("_EMBEDDED_KERNEL_FILES").value
EMB0 = ast.literal_eval(d)
assert len(EMB0) == MAN15["entradas_do_hash"] == len(KF0["formal_files_sha256"])
assert {r: sha(t.encode("utf-8")) for r, t in EMB0.items()} == KF0["formal_files_sha256"], "the embedded kernel is not the one the sealed run hashed"
KSPAN = {ast.literal_eval(k): span(v) for k, v in zip(d.keys, d.values)}
EMB = dict(EMB0)
for rel in ["TGLExt.lean"] + NEW:
    EMB[rel] = rd(os.path.join(SB, *rel.split("/"))).decode("utf-8")
for rel in NEW:
    assert rel not in EMB0, "a stone of the v416 is already in the sealed kernel: " + rel
for rel, txt in EMB0.items():
    if rel != "TGLExt.lean":
        assert rd(os.path.join(SB, *rel.split("/"))).decode("utf-8") == txt, "sandbox differs from the embedded base: " + rel
assert EMB["TGLExt.lean"].startswith(EMB0["TGLExt.lean"].rstrip("\n")), "the new root does not extend the v415 root"
edit(*KSPAN["TGLExt.lean"], repr(EMB["TGLExt.lean"]), "kernel:TGLExt.lean")
_, db = span(d)
assert T0[db - 2:db] == "\n}"
edit(db - 1, db - 1, "".join("    %r: %r,\n" % (r, EMB[r]) for r in NEW), "kernel:v416")
FORMAL_MAP = {r: sha(t.encode("utf-8")) for r, t in EMB.items()}
h = hashlib.sha256()
for r in sorted(FORMAL_MAP):
    h.update(r.encode("utf-8"))
    h.update(FORMAL_MAP[r].encode("utf-8"))
FORMAL = h.hexdigest()
assert FORMAL == BLD["hash_formal_previsto"] and len(EMB) == BLD["entradas_do_hash"] == len(EMB0) + len(NEW)
FORMAL15 = KF0["formal_source_hash"]
assert FORMAL15 == MAN15["hash_formal_previsto"]

# ---------------- (2) flags, ladder, ledger, version
F = js(os.path.join(HERE, "kernel", "FLAGS_v416.json"))
assert all(F["checagens"].values()), F["checagens"]
assert F["log_sha256"] == AUD["log_sha256"], "FLAGS_v416.json is not of the audit log of this sandbox pass"
E0, E1 = F["escada"]
assert E0 == MAN15["escada"][1] == CORE0["external_ladder"]["n_theorems_expected"]
FL = [(k, n) for k, n, _, _ in F["flags"]]
assert E1 == E0 + len(FL)
fv = top("_LEAN_THEOREM_FLAGS").value
FLAGS0 = ast.literal_eval(fv)
_, fb = span(fv)
assert T0[fb - 2:fb] == "\n}" and not ({k for k, _ in FL} & set(FLAGS0))
assert not ({n for _, n in FL} & set(FLAGS0.values())), "a v416 flag points to a declaration that already has a flag"
edit(fb - 1, fb - 1, "    # v416: os %d modulos novos de TGLExt/ (%d bandeiras, so' declaracao nomeada)\n" % (len(NEW), len(FL))
     + "".join('    "%s": "%s",\n' % kn for kn in FL), "flags")
lad = [n for n in top("prove_external_ladder").body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "ext_flags"]
assert len(lad) == 1 and len(ast.literal_eval(lad[0].value)) == E0
p = LS[lad[0].value.end_lineno - 1]
assert T0[p:span(lad[0].value)[1]].strip() == "]"
edit(p, p, "        # v416: os %d modulos novos\n" % len(NEW) + "".join('        "%s",\n' % k for k, _ in FL), "ladder")
sv = top("_ESQUELETO_STONES").value
p = LS[sv.end_lineno - 1]
assert T0[p:span(sv)[1]].strip() == "]"
edit(p, p, "    # v416: os %d modulos novos\n" % len(NEW) + "".join('    ("v416", "%s", "%s", None, None),\n' % (n.replace("_", "\\\\_"), r) for n, r in zip(NAMES16, NEW)), "ledger")   # the shown name goes into a LaTeX table: "_" is written "\\_"
m = anchor(r'^UM_VERSION = "v415"   # ([^\n]*)\n', "version")
edit(m.start(), m.end(), ('UM_VERSION = "v416"   # v416: %d modulos novos de TGLExt/ (%d bandeiras, a escada %d -> %d) e o registro das pedras; %s\n'
                          % (len(NEW), len(FL), E0, E1, m.group(1))), "version")

# ---------------- (3) what inherited registers read as data
n_lad = 0
for mm in re.finditer(r"'expected_ladder': %d(?!\d)" % E0, T0):
    edit(mm.start(), mm.end(), "'expected_ladder': %d" % E1, "expected_ladder")
    n_lad += 1
assert n_lad == MAN15["expected_ladder_literais"], ("expected_ladder literals", n_lad)
a, b = span(top("_V411_H0DN_CONTRACT").value)
mm = list(re.finditer(r"'escada': %d(?!\d)" % E0, T0[a:b]))
assert len(mm) == 1
edit(a + mm[0].start(), a + mm[0].end(), "'escada': %d" % E1, "h0dn_ladder")
ROOT0 = sha(EMB0["TGLExt.lean"].encode("utf-8"))
assert T0.count(ROOT0) == 1
p = T0.index(ROOT0)
edit(p, p + 64, FORMAL_MAP["TGLExt.lean"], "root_pin")

# the two inputs the house emits again at every sealed run (the canonical form beside the program, read before it is emitted again,
# and the pillar result in Nós) are pinned to the bytes of the sealed base: the ones the v415 seal pins, read from the seal and
# checked on disk (they were the bytes of the base of the v415)
ia, ib, INP = literal_block("_V414_INPUTS")
_PILAR = "casa:" + os.path.join(NOS, "um_absoluto_pilar_quantico.json")
REPIN = {"um_absoluto_forma_canonica.md": os.path.join(NOS, "um_absoluto_forma_canonica.md"), _PILAR: os.path.join(NOS, "um_absoluto_pilar_quantico.json")}
INP1, repinned = [], {}
for rel, size, pin, role in INP:
    if rel in REPIN:
        b_ = rd(REPIN[rel])
        assert sha(b_) == SEAL0["sha256"][os.path.basename(REPIN[rel])], ("the house file is not the one the sealed base pins", rel)
        assert role in ("input_then_output", "reread") and (len(b_), sha(b_)) != (size, pin), ("already pinned to the sealed base", rel)
        repinned[rel] = {"de": [size, pin], "para": [len(b_), sha(b_)]}
        size, pin = len(b_), sha(b_)
    INP1.append((rel, size, pin, role))
assert sorted(repinned) == sorted(REPIN), ("an input to re-pin was not found", sorted(set(REPIN) - set(repinned)))
edit(ia, ib, pprint.pformat(INP1, width=160, sort_dicts=False), "inputs_da_base")

# ---------------- (4) the exact pins of the inherited registers that grow with the kernel
seen = set()
sa, sb, SP14 = literal_block("_V414_SPECS")
for s in SP14:
    for c in s["checks"]:
        key = (s["nome"], c["id"])
        if key == ("arquivo_unico_v414", "u1"):
            assert c["op"] == "tamanho_igual" and c["valor"] == len(EMB0)
            c["valor"] = len(EMB)          # «exatamente as embutidas»: still true, with this kernel
            seen.add(key)
        elif key == ("arquivo_unico_v414", "u2"):
            assert c["op"] == "igual" and c["valor"] == FORMAL15
            c["valor"] = FORMAL            # «o previsto do embutido»: still true, with this kernel
            seen.add(key)
edit(sa, sb, pprint.pformat(SP14, width=160, sort_dicts=False), "v414_pins")
sa, sb, SP15 = literal_block("_V415_SPECS")
for s in SP15:
    for c in s["checks"]:
        key = (s["nome"], c["id"])
        if s["nome"] == "kh_n1_cobertura_v415" and c["id"] in ("k2", "k3", "k6"):
            assert c["op"] == {"k2": "igual", "k3": "igual", "k6": "tamanho_igual"}[c["id"]]
            assert c["valor"] == {"k2": MAN15["cobertura"]["decl"], "k3": MAN15["cobertura"]["thm"], "k6": MAN15["cobertura"]["decl"]}[c["id"]]
            c["op"] = {"k2": "maior_igual", "k3": "maior_igual", "k6": "tamanho_maior_igual"}[c["id"]]
            c["descricao"] = {"k2": "constantes cobertas nao sao menos que as do sandbox da v415",
                              "k3": "teoremas cobertos nao sao menos que os do sandbox da v415",
                              "k6": "o relatorio de axiomas nao tem menos entradas que as constantes do sandbox da v415"}[c["id"]]
            seen.add(key)
assert len(seen) == 5, seen
edit(sa, sb, pprint.pformat(SP15, width=160, sort_dicts=False), "v415_pins")

# ---------------- (5) the inclusion of the sealed base by path
B15 = ast.literal_eval(top("_V415_BASE").value)
assert not (set(B15["added"]) & set(NEW)) and B15["n"] + len(B15["added"]) == len(EMB0)
BASE16 = {"n": B15["n"], "paths_sha256": B15["paths_sha256"], "added": list(B15["added"]) + NEW}
left = sorted(set(EMB) - set(BASE16["added"]))
assert len(left) == BASE16["n"] and sha("\n".join(left).encode("utf-8")) == BASE16["paths_sha256"], "the pinned base is not included"
inside("verify_tgl_kernel_formalization",
       'res["formal_base_paths_included"] = _v415_base_included(hd["files"])   # v415: a base selada, mais o que a v414 e a v415 acrescentam',
       'res["formal_base_paths_included"] = _v416_base_included(hd["files"])   # v416: a base pinada, mais o que a v414, a v415 e a v416 acrescentam',
       "base_included")

# ---------------- (6) the v416 article section and the P = nP section, from the pages
PAGE = {"pt": os.path.join(HERE, "o_que_fica_claro_v416", "O_QUE_FICA_CLARO_v416.md"),
        "en": os.path.join(HERE, "o_que_fica_claro_v416", "O_QUE_FICA_CLARO_v416_en.md")}
MATH = [("θ\\_M", "$\\theta_M$"), ("≥", "$\\geq$"), ("‖", "$\\|$"), ("III₁", "III$_1$"), ("τ★", "$\\tau$$\\star$"), ("|φ|", "$|\\varphi|$"), ("φ", "$\\varphi$"),
        ("β", "$\\beta$"), ("α", "$\\alpha$"), ("Λ", "$\\Lambda$"), ("→", "$\\rightarrow$"), ("−", "$-$"), ("·", "$\\cdot$"), ("²", "$^2$"), ("³", "$^3$"),
        ("η", "$\\eta$"),
        ("λ", "$\\lambda$"), ("′", "$^{\\prime}$"), ("₀", "$_0$"), ("ℓ", "$\\ell$"), ("≠", "$\\neq$"), ("≤", "$\\leq$"),
        ("2ⁿ", "$2^n$"), ("2ᵏ", "$2^k$"), ("ⁿ", "$^n$"), ("ᵏ", "$^k$"), ("⊕", "$\\oplus$"), ("↔", "$\\leftrightarrow$"), ("₁", "$_1$"), ("₂", "$_2$"),
        ("∅", "$\\emptyset$"), ("×", "$\\times$"),
        ("√n", "$\\sqrt{n}$"), ("ρ", "$\\rho$"), ("Ω", "$\\Omega$"), ("ω", "$\\omega$")]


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
assert TITLE == {"pt": "O que fica claro na v416", "en": "What becomes clear in v416"}, TITLE
NON_LATIN = sorted({c for c in "".join(SECAO["pt"] + SECAO["en"]) if ord(c) > 0x17F and c not in "–—’“”"})
assert not NON_LATIN, ("symbol without LaTeX form", NON_LATIN)
# the article's own section on P = nP, from its page: the data the v415 functions read, replaced in place
PNP_PAGE = {"pt": os.path.join(HERE, "o_que_fica_claro_v416", "P_IGUAL_NP_v416.md"),
            "en": os.path.join(HERE, "o_que_fica_claro_v416", "P_IGUAL_NP_v416_en.md")}
PNP_TEX = {lg: to_tex(rd(PNP_PAGE[lg]).decode("utf-8").replace("\r\n", "\n"))[0] for lg in ("pt", "en")}
PNP_MD = rd(PNP_PAGE["pt"]).decode("utf-8").replace("\r\n", "\n").strip("\n")
NON_LATIN = sorted({c for c in "".join(PNP_TEX["pt"] + PNP_TEX["en"]) if ord(c) > 0x17F and c not in "–—’“”"})
assert not NON_LATIN, ("symbol without LaTeX form in the P = nP section", NON_LATIN)
PP = lambda v: pprint.pformat(v, width=160, sort_dicts=False)
pa, pb, PNP0 = literal_block("_V415_PNP")
ma, mb, PNPMD0 = literal_block("_V415_PNP_MD")
# the v416 page keeps every line of the v415 section but the two open items the new stones touch, and adds one item to the arc
for lg in ("pt", "en"):
    fora = [x for x in PNP0[lg] if x not in PNP_TEX[lg]]
    # 9 = the two open items the stones touch + the seven lines whose language of the reader changed (the title counts twice: section and contents)
    assert len(fora) == 9 and len(PNP_TEX[lg]) == len(PNP0[lg]) + 1, (lg, "the P = nP section moved beyond the declared", len(fora), len(PNP_TEX[lg]), len(PNP0[lg]))
    assert not any("sem o leitor" in x or "without the reader" in x for x in PNP_TEX[lg]), (lg, "the old language of the reader is left in the P = nP section")
edit(pa, pb, PP(PNP_TEX), "pnp_dados")
edit(ma, mb, PP(PNP_MD), "pnp_md_dados")
# the abstract: one sentence more in the paragraph on computation, in both languages
inside("_v415_resumo_tex", 'não está demonstrado \\textsf{[OPEN]}. Na língua de Cook--Levin "',
       'não está demonstrado \\textsf{[OPEN]}. Na máquina padrão, duas máquinas concretas têm custo polinomial provado no kernel: a verificadora, que confere '
       'uma leitura, e a escalonadora, que é a eliminação sobre GF(2) \\textsf{[REAL]}. Na língua de Cook--Levin "', "resumo_pt")
inside("_v415_resumo_tex", 'has not been shown \\textsf{[OPEN]}. In "',
       'has not been shown \\textsf{[OPEN]}. On the standard machine, two concrete machines have a polynomial cost proved in the kernel: the verifier, which '
       'checks a reading, and the echelon machine, which is elimination over GF(2) \\textsf{[REAL]}. In "', "resumo_en")
# the abstract: the language of the reader (there is no machine without a reader; what remains open is the cost of the reader on the tape)
inside("_v415_resumo_tex", 'de fita sem o leitor, decidir SAT em tempo polinomial',
       'de fita que recebe só a fórmula, com o leitor dentro da transição, decidir SAT em tempo polinomial', "resumo_leitor_pt_1")
inside("_v415_resumo_tex", 'e a máquina sem o leitor equivale a P = NP "',
       'e a máquina que recebe só a fórmula, com o leitor dentro da transição, equivale a P = NP "', "resumo_leitor_pt_2")
inside("_v415_resumo_tex", 'por determinações independentes; a máquina sem o leitor; o "',
       'por determinações independentes; o custo do leitor na máquina de fita que recebe só a fórmula; o "', "resumo_leitor_pt_3")
inside("_v415_resumo_tex", 'decides this; on the tape machine without the reader, deciding SAT',
       'decides this; on the tape machine that receives only the formula, with the reader inside the transition, deciding SAT', "resumo_leitor_en_1")
inside("_v415_resumo_tex", 'r"without the reader is equivalent to P = NP ',
       'r"that receives only the formula, with the reader inside the transition, is equivalent to P = NP ', "resumo_leitor_en_2")
inside("_v415_resumo_tex", 'by independent determinations; the machine without the "',
       'by independent determinations; the cost of the reader on the tape machine that receives only the "', "resumo_leitor_en_3")
inside("_v415_resumo_tex", r'r"reader; the clock $\tau_\star$ in seconds', r'r"formula; the clock $\tau_\star$ in seconds', "resumo_leitor_en_4")
# the block that stood under the title lands right after the section on P = nP: its landmark is the first section after it
inside("_v415_topo_ao_corpo", '"\\\\section*{O que fica claro na v415}"', '"\\\\section*{O que fica claro na v416}"', "topo_pt")
inside("_v415_topo_ao_corpo", '"\\\\section*{What becomes clear in v415}"', '"\\\\section*{What becomes clear in v416}"', "topo_en")

# ---------------- (7) the registers of v416
alog = rd(AUD["log"])
assert sha(alog) == AUD["log_sha256"]
KH = {"versao": "v416", "duracao_audit_s": AUD["segundos"], "sorryAx_no_log_do_audit": alog.count(b"sorryAx"),
      "novas_no_trio": not AUD["fora_do_trio"], "decl": AUD["cobertura"]["decl"], "thm": AUD["cobertura"]["thm"],
      "novas": AUD["novas"], "perdidas": AUD["perdidas"], "n_bandeiras": len(FL), "log_sha256": sha(alog)}
KH_B = (json.dumps(KH, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
KH_P = os.path.join(HERE, "kernel", "KH_N1_v416.json")
FONTES = {"kh_n1_v416": {"arquivo": KH_P, "bytes": len(KH_B), "sha256": sha(KH_B),
                         "papel": "a medida do Audit do sandbox desta versao (o recibo KH_N1), lida por sha256 [REAL: sha256]"}}
GATE4 = CORE0["qg_closure"]["gate"]["verdict_four_degrees"]
assert GATE4 == SEAL0["qg_closure_verdict_four_degrees"] == (CORE0.get("final_proof_v415") or {}).get("verdict_four_degrees")
# the registers run before the degree of the final proof, when the gate still reads the four degrees: the same value the v415 registers pin
assert all(c["valor"] == GATE4 for s in SP15 for c in s["checks"] if c["id"] == "h1")


def check(i, desc, path, op, val=None, onde="core"):
    c = {"id": i, "descricao": desc, "onde": onde, "caminho": path, "op": op, "estatuto": "[REAL]"}
    if val is not None:
        c["valor"] = val
    return c


def inherited(name):
    return [
        check("h1", "os quatro degraus do gate deste rito tem o mesmo veredito dos da base", ["qg_closure", "gate", "verdict"], "igual", GATE4),
        check("h2", "o canal vivo do neutrino segue com o mesmo veredito", ["neutrino_mass", "verdict"], "igual", CORE0["neutrino_mass"]["verdict"]),
        check("h3", "o canal vivo do teste da razao de Hubble segue com o mesmo veredito", ["h0dn_bg1_v411", "verdict"], "igual", CORE0["h0dn_bg1_v411"]["verdict"]),
        check("h4", "a escada fecha", ["external_ladder", "all_verified"], "verdadeiro"),
        check("h5", "a escada so' cresce", ["external_ladder", "n_theorems_expected"], "maior_igual", E0),
        check("h6", "a proveniencia emitida pelo compilador cobre o axiom_report", ["declaration_sources_status_v394", "ok"], "verdadeiro", None, "kf"),
        check("h7", "a guarda de frases herdada sobre o corpo deste registro: zero violacao", ["guarda_frases_v416", name, "n_violacoes"], "igual", 0),
        check("h8", "a guarda examinou mais de zero unidades", ["guarda_frases_v416", name, "n_unidades_examinadas"], "maior_igual", 1),
    ]


def plain(s):
    return re.sub(r"\*\*|`", "", s)


PT_MD = rd(PAGE["pt"]).decode("utf-8").replace("\r\n", "\n")


def bullets(n):
    """The list items of section n of the PT page (the stones), without the Markdown marks."""
    body = re.split(r"(?m)^## ", PT_MD)[n]
    return [plain(x[2:]) for x in body.split("\n")[1:] if x.startswith("- ")]


ND = ["que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)",
      "número novo da natureza: nenhum entra nesta versão"]
TX = P16["texto_do_registro"]      # the register's own lines, written with the page (statements only)
DIZ = ["[REAL] " + x for n_ in TX["secoes_diz"] for x in bullets(n_)]
# every stone of the version is named in what the register says
assert all(any(n in x for x in DIZ) for n in NAMES16), [n for n in NAMES16 if not any(n in x for x in DIZ)]


def spec(name, prefix, suffix, status, diz, lim, nd, checks, flags=(), decls=(), fontes=(), extras=None, leituras=()):
    return {"nome": name, "veredito_prefixo": prefix, "veredito_sufixo": suffix, "estatuto": status, "fontes": list(fontes),
            "verbatins": [], "kernel_flags": list(flags), "kernel_decls": list(decls), "checks": inherited(name) + checks,
            "erratas": [], "limites": lim, "diz": diz, "nao_diz": nd + ND, "leituras_do_operador": list(leituras), "extras": extras or {}}


# the readings that enter as definition: the items of their own section of the page and the reading lines of the other sections
_LP = "Leitura [INPUT/ONTO]: "
LEITURAS = ["[INPUT/ONTO] " + x for x in bullets(TX["secao_das_leituras"])] + ["[INPUT/ONTO] " + plain(x[len(_LP):]) for x in PT_MD.split("\n") if x.startswith(_LP)]
assert len(LEITURAS) >= 2 and all("`" not in x for x in LEITURAS), len(LEITURAS)


COV = AUD["cobertura"]
assert COV["decl"] >= MAN15["cobertura"]["decl"] and COV["thm"] >= MAN15["cobertura"]["thm"] and AUD["relatorio_v415"] == MAN15["cobertura"]["decl"]
SPECS = [
    spec("pedras_v416", "TGL_STONES_V416", TX["veredito_sufixo"], TX["estatuto"], DIZ,
         TX["limites"], TX["nao_diz"], [], [k for k, _ in FL], [n for _, n in FL],
         extras={"n_modulos": len(NEW), "n_bandeiras": len(FL), "modulos": NAMES16}, leituras=LEITURAS),
    spec("kh_n1_cobertura_v416", "TGL_AXIOM_COVERAGE_V416",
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
          check("k7", "a contagem coberta nao e' menor que a da v415", ["axiom_coverage_v392", "decl"], "maior_igual", AUD["relatorio_v415"], "kf"),
          check("k9", "sorryAx ausente do log do Audit do sandbox", ["sorryAx_no_log_do_audit"], "igual", 0, "fonte:kh_n1_v416"),
          check("k10", "as entradas novas estao no trio", ["novas_no_trio"], "verdadeiro", None, "fonte:kh_n1_v416"),
          check("k11", "as fontes da base selada estao todas, por caminho", ["formal_base_paths_included"], "verdadeiro", None, "kf"),
          check("k12", "os fontes em disco eram os embutidos, byte a byte, antes do build", ["embedded_on_disk_before_build", "all_same"], "verdadeiro", None, "kf"),
          check("k13", "nenhuma declaracao da v415 perdida, por nome, na medida do Audit do sandbox", ["perdidas"], "igual", 0, "fonte:kh_n1_v416")],
         fontes=["kh_n1_v416"], extras={"novas": AUD["novas"], "n_bandeiras": len(FL)}),
]
NAMES = [s["nome"] for s in SPECS]
for s in SPECS:
    assert len({c["id"] for c in s["checks"]}) == len(s["checks"]), s["nome"]
    assert not FORBIDDEN.search(s["veredito_prefixo"] + s["veredito_sufixo"]), s["nome"]

CODE = '''def _v416_secao_tex(lang_):
    """v416 -- the article section, checked by the inherited phrase guard before it is emitted (violation = visible failure)."""
    t_ = _v412_travessia("artigo:" + lang_, list(_V416_SECAO[lang_]), "tex")
    if not t_["ok"]:
        raise ValueError("the inherited phrase guard refuses the v416 article section (%s): %r" % (lang_, t_["violacoes"][:3]))
    return list(_V416_SECAO[lang_])


def _v416_rodar_specs(core_):
    """v416 -- runs the registers by specification (engine of v392), each one first through the inherited phrase guard."""
    gv_ = {}
    for s_ in _V416_SPECS:
        try:
            t_ = _v412_travessia("registro:" + s_["nome"], {"corpo": {k_: s_.get(k_) for k_ in ("erratas", "limites", "diz", "nao_diz", "leituras_do_operador", "extras")},
                                                           "veredito": s_["veredito_prefixo"] + "__" + s_["veredito_sufixo"]})
            gv_[s_["nome"]] = {"n_unidades_examinadas": t_["n_unidades"], "n_violacoes": len(t_["violacoes"])}
        except Exception as e_:   # noqa: BLE001
            gv_[s_["nome"]] = {"n_unidades_examinadas": 0, "n_violacoes": -1, "erro": repr(e_)[:200]}
    core_["guarda_frases_v416"] = gv_
    for s_ in _V416_SPECS:
        try:
            core_[s_["nome"]] = _v392_registro(s_, core_)
        except Exception as e_:   # noqa: BLE001
            core_[s_["nome"]] = {"verdict": "%s__NOT_RECORDED_THIS_RUN__RUNTIME_ERROR" % s_["veredito_prefixo"],
                                 "all_verified": False, "error": repr(e_)[:400], "does_not_gate_core": True}
    return [s_["nome"] for s_ in _V416_SPECS]


def _v416_base_included(files):
    """Inclusion by path: take away the paths v414, v415 and v416 add and what is left must be exactly the pinned set of the base."""
    left = sorted(set(files) - set(_V416_BASE["added"]))
    return len(left) == _V416_BASE["n"] and hashlib.sha256("\\n".join(left).encode("utf-8")).hexdigest() == _V416_BASE["paths_sha256"]
'''
BLOCK = ("# ====================== v416 -- %d modulos novos de TGLExt/ e o registro das pedras; o arquivo unico, as entradas e o gate sao os da v415.\n" % len(NEW)
         + "# A guarda de frases e' a herdada. Validade no kernel nao e' creditacao; o gate se move so' pelo degrau da prova final.\n"
         + CODE + "\n\n"
         + "_V416_SECAO = " + PP(SECAO) + "\n_V416_SPECS = " + PP(SPECS) + "\n_V416_NOMES_REGISTROS = " + repr(NAMES)
         + "\n_V416_FONTES = " + PP(FONTES) + "\n_V416_VERBATINS2 = {}   # vazio: a v416 nao embute fala\n"
         + "_V416_BASE = " + PP(BASE16) + "\n"
         + "_V392_FONTES.update(_V416_FONTES)\n_V392_VERBATINS2.update(_V416_VERBATINS2)\n\n\n")
ast.parse(BLOCK)
_novo_texto = BLOCK + PP(PNP_TEX) + PP(PNP_MD)
assert not FORBIDDEN.search(_novo_texto) and not HISTORY.search(_novo_texto) and not re.search(r"0[.,]0120313", _novo_texto), \
    (FORBIDDEN.findall(_novo_texto)[:3], HISTORY.findall(_novo_texto)[:3])
m = anchor(r"^# ====================== v415 -- [^\n]*\n", "runtime")
edit(m.start(), m.start(), BLOCK, "runtime_v416")

# ---------------- (8) main, seal, article
m = anchor(r'^        print\("   \[v415\] AVISO: os registros por spec da v415 nao rodaram: %r" % \(_e415,\)\)\n', "registers")
edit(m.end(), m.end(),
     "    try:   # v416: os registros por especificacao\n"
     "        _n416 = _v416_rodar_specs(core)\n"
     '        print("   [v416] registros por spec: %s | selados %d de %d" % (" | ".join("%s=%s" % (k_, "SELOU" if (core.get(k_) or {}).get("all_verified") is True else "NAO") '
     'for k_ in _n416), sum(1 for k_ in _n416 if (core.get(k_) or {}).get("all_verified") is True), len(_n416)))\n'
     "    except Exception as _e416:\n"
     '        print("   [v416] AVISO: os registros por spec da v416 nao rodaram: %r" % (_e416,))\n', "main_registers")
m = anchor(r'^            "registros_v415": \{n_: [^\n]*\n', "seal")
edit(m.end(), m.end(),
     '            "registros_v416": {n_: {k_: (core.get(n_) or {}).get(k_) for k_ in ("verdict", "all_verified")} for n_ in _V416_NOMES_REGISTROS},\n', "seal")
for lg in ("pt", "en"):
    m = anchor(r'^    # v415 -- a secao do artigo, da pagina publica\.\n    for _l415s in _v415_secao_tex\("%s"\):\n' % lg, "article")
    edit(m.start(), m.start(), "    # v416 -- a secao do artigo, da pagina publica.\n"
         '    for _l416s in _v416_secao_tex("%s"):\n        s.append(_l416s)\n' % lg, "article_" + lg)

# the gate this candidate is expected to reach: the one the sealed run reached (the same register of nature, the same kernel term)
GATE_ESPERADO = (CORE0.get("final_proof_v415") or {}).get("gate_verdict")
assert GATE_ESPERADO == SEAL0["qg_closure_verdict"] == CORE0["qg_closure"]["gate"]["verdict"]
TERMS = ast.literal_eval(top("_V415_COMPUTATIONAL_TERMS").value)
assert all(("TGLExt/%s.lean" % mod.split(".")[-1]) in EMB0 for mod, _ in TERMS), "a pinned computational term is not of the sealed kernel"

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
ALLOWED = {"_EMBEDDED_KERNEL_FILES", "_LEAN_THEOREM_FLAGS", "prove_external_ladder", "_ESQUELETO_STONES", "UM_VERSION", "_V414_SPECS", "_V415_SPECS",
           "verify_tgl_kernel_formalization", "main", "build_pt", "build_en", "_V411_SPECS", "_V415_PNP", "_V415_PNP_MD", "_v415_resumo_tex",
           "_v415_topo_ao_corpo", "_V414_INPUTS"}
changed = sorted(k for k in S0 if [norm(x) for x in S1.get(k, [])] != [norm(x) for x in S0[k]])
assert set(changed) <= ALLOWED, ("changed outside the declared list", sorted(set(changed) - ALLOWED))
added = sorted(set(S1) - set(S0))
assert all(re.match(r"_v416_|_V416_", k) for k in added), ("new name outside v416", added)
assert not (set(S0) - set(S1)), ("a name of the base disappeared", sorted(set(S0) - set(S1)))
get = lambda k: ast.literal_eval(next(n for n in TREE.body if name_of(n) == k).value)
assert get("_EMBEDDED_KERNEL_FILES") == EMB
F1 = get("_LEAN_THEOREM_FLAGS")
assert all(F1[k] == v for k, v in FLAGS0.items()) and len(F1) == len(FLAGS0) + len(FL)
assert len(re.findall(r'(?m)^UM_VERSION[ \t]*=', T)) == 1 and len(re.findall(r"(?m)^SEALED_CODATA_ALPHA[ \t]*=", T)) == 1
assert get("_V415_PNP") == PNP_TEX and get("_V415_PNP_MD") == PNP_MD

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
REG15 = list(MAN15["registros"])
MAN = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "gerador_sha256": sha(rd(os.path.abspath(__file__))),
       "base_sha256": sha(RAW), "base_versao": SEAL0["um_version"], "sha256": sha(B), "bytes": len(B), "candidato": os.path.join(OUT, "um.py"),
       "hash_formal_previsto": FORMAL, "lake_manifest_sha256": sha(EMB["lake-manifest.json"].encode("utf-8")), "entradas_do_hash": len(EMB),
       "escada": [E0, E1], "n_bandeiras": len(FL), "cobertura": COV, "expected_ladder_literais": n_lad, "registros": REG15 + NAMES,
       "registros_v416": NAMES, "pedras": NAMES16, "mudou_so": changed, "nomes_novos": added, "pinos_avaliados": len(pins),
       "literal_da_escada_velha_que_ficou": leftover, "paginas": {k: sha(rd(v)) for k, v in PAGE.items()},
       "n_remendos": len(EDITS), "remendos": sorted({e[3] for e in EDITS}),
       "gate_quatro_degraus": GATE4, "gate_esperado": GATE_ESPERADO, "gate_caminho_esperado": ((CORE0.get("final_proof_v415") or {}).get("evaluation") or {}).get("path"),
       "termos_computacionais_pinados": [list(t_) for t_ in TERMS],
       "paginas_p_igual_np": {k: sha(rd(v)) for k, v in PNP_PAGE.items()},
       "pedras_v416_sha256": sha(rd(os.path.join(HERE, "PEDRAS_v416.json"))), "entradas_repinadas_na_base_selada": repinned,
       "recibos_do_sandbox": {"build": os.path.basename(_BLD_P), "audit": os.path.basename(_AUD_P)},
       "estatuto": "candidato v416; pagina proposta, sem a palavra do autor; nao instalado; nao rodado"}
if DRY:
    print(json.dumps(MAN, ensure_ascii=False, indent=1))
    raise SystemExit(0)
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
os.makedirs(OUT, exist_ok=True)
for p, b in ((KH_P, KH_B), (os.path.join(OUT, "um.py"), B),
             (os.path.join(HERE, "CANDIDATO_v416.json"), (json.dumps(MAN, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))):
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
print(json.dumps({k: MAN[k] for k in ("sha256", "bytes", "hash_formal_previsto", "escada", "n_bandeiras", "cobertura", "registros_v416", "mudou_so", "n_remendos")},
                 ensure_ascii=False, indent=1))
