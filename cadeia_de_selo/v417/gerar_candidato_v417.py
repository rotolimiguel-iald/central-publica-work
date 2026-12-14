# -*- coding: utf-8 -*-
"""gerar_candidato_v417.py -- generates the v417 candidate um.py from the sealed v416 in Nós (read only; never writes in Nós).

usage: python -B -X utf8 gerar_candidato_v417.py [--seco]
The v417 is the v416 plus the files of PEDRAS_v417.json (the house modules and the closure of a public third-party library, in their
kernel form, built in the sandbox C:\\t\\k417\\final by caixa_v417.py), three registers and the seal of an intermediate version. Every
textual anchor occurs exactly once (or the generation stops). Everything that is not in the declared list of changes stays byte for byte,
and that is asserted; the functions reachable from the kernel verification stay byte for byte, and that is asserted by their sha256.
Mold: v416\\gerar_candidato_v416.py. What changes, and only this:
  (1) the kernel: the new files and the TGLExt.lean root (one import per house module; the third-party files come by import);
  (2) the flags of the house modules (FLAGS_v417.json; the third-party declarations get none), the ladder, the ledger, the version;
  (3) the data inherited registers read: the 'expected_ladder' literals, the H0DN baseline ladder, the pin of the root; and the pins of
      the two inputs the house emits again at every sealed run, which become the bytes the sealed v416 pins;
  (4) the exact pins of the inherited registers that grow with the kernel: arquivo_unico_v414 u1/u2 re-pinned to this kernel,
      kh_n1_cobertura_v416 k2/k3/k6 to >=; and the single-file register made true in both kinds of run: its check u3 accepts the pillar
      computed in the run or reused by its key, and its text says the selftest is of the run or inherited;
  (5) the inclusion of the sealed base by path: the data _V416_BASE gains the paths the v417 adds (the function that reads it is one of the
      functions kept byte for byte);
  (6) the article: the section of the v417 from the page O_QUE_FICA_CLARO_v417(.md|_en.md), before the section of the v416; the article's
      own section on P = nP from the page P_IGUAL_NP_v417(.md|_en.md); one sentence more in the paragraph on computation of the abstract;
  (7) the registers of v417 (pedras_v417, kh_n1_cobertura_v417, biblioteca_de_terceiros_v417), the index of the third-party files and
      their runtime block;
  (8) the hooks in main, in the seal and in the article;
  (9) the seal of an intermediate version: the fail-closed selftest can be inherited from the sealed complete run of the base, under the
      conditions of selo_por_heranca_v417.py (the base seal by sha256, the same audit source, the same materialised audit files).
The gate is not touched: the degree of the final proof reads the same register of nature and the same kernel term.
"""
import ast
import bisect
import datetime
import glob
import hashlib
import json
import math
import os
import pprint
import re
import sys

if sys.flags.optimize:
    raise SystemExit("REFUSED: run without -O (the guards are assert)")
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import selo_por_heranca_v417 as H  # noqa: E402  (the code and the exact replacements of the inherited selftest)

V416 = os.path.join(os.path.dirname(HERE), "v416")
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
SB = r"C:\t\k417\final"
OUT = r"C:\t\k417\candidato"
DRY = "--seco" in sys.argv
sha = lambda b: hashlib.sha256(b).hexdigest()
rd = lambda p: open(p, "rb").read()
js = lambda p: json.loads(rd(p))
last = lambda pat: max(glob.glob(os.path.join(HERE, pat)))
FORBIDDEN = re.compile(r"(?<!NOT_)(?<!UN)CONF" + r"IRMED|(?<!AP)PRO" + r"VED_BY|TGL_PRO" + r"VED")
HISTORY = re.compile(r"operador (?:disse|pediu|mandou|corrigiu|fechou|leu)|gerência|gerencia c1|candidata R\d|revisão de terceiro|\bD4\d\d\.\d|Kimi|Codex", re.I)

P17 = js(os.path.join(HERE, "PEDRAS_v417.json"))
NAMES17 = [s["modulo"] for s in P17["pedras"]]
NEW_HOUSE = [s["rel"] for s in P17["pedras"]]
NEW_3P = [t["rel"] for t in P17["terceiros"]]
NEW = NEW_3P + NEW_HOUSE
assert NEW_HOUSE == ["TGLExt/%s.lean" % n for n in NAMES17] and len(set(NEW)) == len(NEW)
LIB = P17["biblioteca"]
MAN16 = js(os.path.join(V416, "CANDIDATO_v416.json"))
RAW = rd(os.path.join(NOS, "um.py"))
SEAL_P = os.path.join(NOS, "um_absoluto_selo.json")
SEAL0 = js(SEAL_P)
assert SEAL0["um_version"] == "v416" and sha(RAW) == SEAL0["sha256"]["um.py"] == MAN16["sha256"], \
    "the base is not the sealed v416 of Nós (the candidate of the v416 manifest)"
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


def exact(old, new, pid):
    """An exact replacement anywhere in the program: the old text occurs exactly once."""
    assert T0.count(old) == 1, (pid, T0.count(old))
    p = T0.index(old)
    edit(p, p + len(old), new, pid)


def literal_block(var):
    n = top(var)
    a, b = span(n.value)
    val = ast.literal_eval(n.value)
    if isinstance(val, str) and T0[a - 1:a] == "(" and T0[b:b + 1] == ")":
        a, b = a - 1, b + 1          # a long string is written as a parenthesised concatenation: the node's span leaves the parentheses out
    assert pprint.pformat(val, width=160, sort_dicts=False) == T0[a:b], "pformat is not idempotent: " + var
    return a, b, val


PP = lambda v: pprint.pformat(v, width=160, sort_dicts=False)

# ---------------- (0) the audit closure of the base: kept byte for byte (asserted again on the final text)
_L0 = H.linhas_de(R0)
_I0 = H.indice_dos_defs(_L0)
_run = [r for r in (js(p) for p in glob.glob(os.path.join(V416, "RODADA_v416_*.json")) if re.fullmatch(r"RODADA_v416_[0-9a-f]{32}\.json", os.path.basename(p)))
        if r.get("candidato_sha256") == sha(RAW) and r.get("rc_final_do_lancador") == 0]
assert len(_run) == 1, ("the record of the sealed run of the base", len(_run))
HBASE, AUDIT_FUNCS = H.constantes(R0, SEAL_P, _run[0]["rodada_id"])
assert HBASE["um_py_sha256"] == sha(RAW) and HBASE["seal_sha256"] == sha(rd(SEAL_P))
assert (SEAL0.get("rite_checkpoints") or {}).get("switch_on") is False and (SEAL0.get("rite_checkpoints") or {}).get("reused") == 0, "the base seal is not of a complete run"

# ---------------- (1) the kernel
_BLD_P = last(os.path.join("kernel", "RECIBO_KERNEL_CANDIDATO_v417_*.json"))
_AUD_P = last(os.path.join("kernel", "RECIBO_AUDIT_CANDIDATO_v417_*.json"))
# the build and the audit must be of the same sandbox pass (the same stamp), never the newest of each taken apart
assert os.path.basename(_AUD_P) == os.path.basename(_BLD_P).replace("RECIBO_KERNEL_", "RECIBO_AUDIT_"), \
    ("the newest build and audit receipts are of different passes", _BLD_P, _AUD_P)
BLD, AUD = js(_BLD_P), js(_AUD_P)
assert BLD["rc"] == 0 and AUD["rc"] == 0 and not AUD["perdidas"] and not AUD["fora_do_trio"] and AUD["sorryAx_no_log"] == 0
assert AUD.get("nao_lidas") == [], ("the audit receipt does not classify every new declaration", (AUD.get("nao_lidas") or [])[:5])
assert [r["modulo"] for r in BLD["pedras"]] == NAMES17 and all(r["sha256"] == s["sha256_limpa"] for r, s in zip(BLD["pedras"], P17["pedras"])), \
    "the sandbox build is not of the house modules of PEDRAS_v417.json"
assert [r["rel"] for r in BLD["arquivos_novos"]] == NEW and BLD["n_terceiros"] == len(NEW_3P)
assert BLD["pedras_v417_sha256"] == sha(rd(os.path.join(HERE, "PEDRAS_v417.json"))), "PEDRAS_v417.json changed after the sandbox build"
d = top("_EMBEDDED_KERNEL_FILES").value
EMB0 = ast.literal_eval(d)
assert len(EMB0) == MAN16["entradas_do_hash"] == len(KF0["formal_files_sha256"])
assert {r: sha(t.encode("utf-8")) for r, t in EMB0.items()} == KF0["formal_files_sha256"], "the embedded kernel is not the one the sealed run hashed"
KSPAN = {ast.literal_eval(k): span(v) for k, v in zip(d.keys, d.values)}
EMB = dict(EMB0)
for rel in ["TGLExt.lean"] + NEW:
    EMB[rel] = rd(os.path.join(SB, *rel.split("/"))).decode("utf-8")
PIN_NEW = {t["rel"]: t["sha256_limpa"] for t in P17["terceiros"]}
PIN_NEW.update({s["rel"]: s["sha256_limpa"] for s in P17["pedras"]})
for rel in NEW:
    assert rel not in EMB0, "a file of the v417 is already in the sealed kernel: " + rel
    assert sha(EMB[rel].encode("utf-8")) == PIN_NEW[rel], "the sandbox file is not the pinned kernel form: " + rel
for rel, txt in EMB0.items():
    if rel != "TGLExt.lean":
        assert rd(os.path.join(SB, *rel.split("/"))).decode("utf-8") == txt, "sandbox differs from the embedded base: " + rel
assert EMB["TGLExt.lean"].startswith(EMB0["TGLExt.lean"].rstrip("\n")), "the new root does not extend the v416 root"
edit(*KSPAN["TGLExt.lean"], repr(EMB["TGLExt.lean"]), "kernel:TGLExt.lean")
_, db = span(d)
assert T0[db - 2:db] == "\n}"
edit(db - 1, db - 1, "".join("    %r: %r,\n" % (r, EMB[r]) for r in NEW), "kernel:v417")
FORMAL_MAP = {r: sha(t.encode("utf-8")) for r, t in EMB.items()}
h = hashlib.sha256()
for r in sorted(FORMAL_MAP):
    h.update(r.encode("utf-8"))
    h.update(FORMAL_MAP[r].encode("utf-8"))
FORMAL = h.hexdigest()
assert FORMAL == BLD["hash_formal_previsto"] and len(EMB) == BLD["entradas_do_hash"] == len(EMB0) + len(NEW)
FORMAL16 = KF0["formal_source_hash"]
assert FORMAL16 == MAN16["hash_formal_previsto"]
# the materialised files the inherited selftest depends on are the base's, in this kernel too
for rel, pin in HBASE["materialised_sha256"].items():
    assert FORMAL_MAP[rel] == pin, ("an audit file of the base changed in this kernel", rel)

# ---------------- (2) flags, ladder, ledger, version
F = js(os.path.join(HERE, "kernel", "FLAGS_v417.json"))
assert all(F["checagens"].values()), F["checagens"]
assert F["log_sha256"] == AUD["log_sha256"], "FLAGS_v417.json is not of the audit log of this sandbox pass"
E0, E1 = F["escada"]
assert E0 == MAN16["escada"][1] == CORE0["external_ladder"]["n_theorems_expected"]
FL = [(k, n) for k, n, _, _ in F["flags"]]
assert E1 == E0 + len(FL)
assert all(m.startswith("TGLExt.") and not m.startswith("TGLExt.CLRSLean") for _, _, m, _ in F["flags"]), "a flag points into the third-party library"
assert F["de_terceiros"] == AUD["novas_de_terceiros"]
fv = top("_LEAN_THEOREM_FLAGS").value
FLAGS0 = ast.literal_eval(fv)
_, fb = span(fv)
assert T0[fb - 2:fb] == "\n}" and not ({k for k, _ in FL} & set(FLAGS0))
assert not ({n for _, n in FL} & set(FLAGS0.values())), "a v417 flag points to a declaration that already has a flag"
edit(fb - 1, fb - 1, "    # v417: os %d modulos novos da casa em TGLExt/ (%d bandeiras, so' declaracao nomeada; a biblioteca de terceiros nao tem bandeira)\n" % (len(NEW_HOUSE), len(FL))
     + "".join('    "%s": "%s",\n' % kn for kn in FL), "flags")
lad = [n for n in top("prove_external_ladder").body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "ext_flags"]
assert len(lad) == 1 and len(ast.literal_eval(lad[0].value)) == E0
p = LS[lad[0].value.end_lineno - 1]
assert T0[p:span(lad[0].value)[1]].strip() == "]"
edit(p, p, "        # v417: os %d modulos novos da casa\n" % len(NEW_HOUSE) + "".join('        "%s",\n' % k for k, _ in FL), "ladder")
sv = top("_ESQUELETO_STONES").value
p = LS[sv.end_lineno - 1]
assert T0[p:span(sv)[1]].strip() == "]"
edit(p, p, "    # v417: os %d modulos novos da casa\n" % len(NEW_HOUSE)
     + "".join('    ("v417", "%s", "%s", None, None),\n' % (n.replace("_", "\\\\_"), r) for n, r in zip(NAMES17, NEW_HOUSE)), "ledger")   # the shown name goes into a LaTeX table
m = anchor(r'^UM_VERSION = "v416"   # ([^\n]*)\n', "version")
edit(m.start(), m.end(), ('UM_VERSION = "v417"   # v417: %d modulos novos da casa em TGLExt/ (%d bandeiras, a escada %d -> %d), %d arquivos de uma biblioteca publica de '
                          'terceiros em TGLExt/CLRSLean/ (sem bandeira), os registros e o selo de versao intermediaria; %s\n'
                          % (len(NEW_HOUSE), len(FL), E0, E1, len(NEW_3P), m.group(1))), "version")

# ---------------- (3) what inherited registers read as data
n_lad = 0
for mm in re.finditer(r"'expected_ladder': %d(?!\d)" % E0, T0):
    edit(mm.start(), mm.end(), "'expected_ladder': %d" % E1, "expected_ladder")
    n_lad += 1
assert n_lad == MAN16["expected_ladder_literais"], ("expected_ladder literals", n_lad, MAN16["expected_ladder_literais"])
a, b = span(top("_V411_H0DN_CONTRACT").value)
mm = list(re.finditer(r"'escada': %d(?!\d)" % E0, T0[a:b]))
assert len(mm) == 1
edit(a + mm[0].start(), a + mm[0].end(), "'escada': %d" % E1, "h0dn_ladder")
ROOT0 = sha(EMB0["TGLExt.lean"].encode("utf-8"))
assert T0.count(ROOT0) == 1
p = T0.index(ROOT0)
edit(p, p + 64, FORMAL_MAP["TGLExt.lean"], "root_pin")

# the two inputs the house emits again at every sealed run (the canonical form beside the program, read before it is emitted again,
# and the pillar result in Nós) are pinned to the bytes of the sealed base: the ones the v416 seal pins, read from the seal and
# checked on disk
ia, ib, INP = literal_block("_V414_INPUTS")
_PILAR = "casa:" + os.path.join(NOS, "um_absoluto_pilar_quantico.json")
REPIN = {"um_absoluto_forma_canonica.md": os.path.join(NOS, "um_absoluto_forma_canonica.md"), _PILAR: os.path.join(NOS, "um_absoluto_pilar_quantico.json")}
INP1, repinned = [], {}
for rel, size, pin, role in INP:
    if rel in REPIN:
        b_ = rd(REPIN[rel])
        assert sha(b_) == SEAL0["sha256"][os.path.basename(REPIN[rel])], ("the house file is not the one the sealed base pins", rel)
        assert role in ("input_then_output", "reread"), (rel, role)
        repinned[rel] = {"de": [size, pin], "para": [len(b_), sha(b_)], "mudou": (len(b_), sha(b_)) != (size, pin)}
        size, pin = len(b_), sha(b_)
    INP1.append((rel, size, pin, role))
assert sorted(repinned) == sorted(REPIN), ("an input to re-pin was not found", sorted(set(REPIN) - set(repinned)))
if INP1 != INP:
    edit(ia, ib, PP(INP1), "inputs_da_base")

# ---------------- (4) the exact pins of the inherited registers that grow with the kernel; the single-file register in both kinds of run
seen = set()
sa, sb, SP14 = literal_block("_V414_SPECS")
SUF_VELHO = "FORMAL_HASH_COUNTS_ONLY_THE_EMBEDDED__PILLAR_COMPUTED_THIS_RUN__EXTERNAL_INPUTS_CHECKED_BEFORE__THE_SEAL_SHOWN_ONLY_AFTER_THE_SELFTEST_AND_BOTH_WITNESSES__GATE_UNMOVED"
SUF_NOVO = ("FORMAL_HASH_COUNTS_ONLY_THE_EMBEDDED__PILLAR_COMPUTED_THIS_RUN_OR_REUSED_BY_ITS_KEY__EXTERNAL_INPUTS_CHECKED_BEFORE"
            "__THE_SEAL_SHOWN_ONLY_AFTER_THE_SELFTEST_OF_THE_RUN_OR_INHERITED_AND_BOTH_WITNESSES__GATE_UNMOVED")
DIZ_VELHO = "e o selo só aparece com o autoteste aprovado, o programa pinado, as 13 saídas do contrato produzidas nesta rodada"
DIZ_NOVO = ("e o selo só aparece com o autoteste aprovado nesta rodada, ou herdado da rodada completa selada da versão-base quando a fonte da auditoria "
            "e os arquivos de que ela depende são os mesmos (o selo diz qual dos dois), o programa pinado, as 13 saídas do contrato produzidas nesta rodada")
for s in SP14:
    if s["nome"] == "arquivo_unico_v414":
        assert s["veredito_sufixo"] == SUF_VELHO
        s["veredito_sufixo"] = SUF_NOVO
        k_ = [i for i, x in enumerate(s["diz"]) if DIZ_VELHO in x]
        assert len(k_) == 1 and s["diz"][k_[0]].count(DIZ_VELHO) == 1
        s["diz"][k_[0]] = s["diz"][k_[0]].replace(DIZ_VELHO, DIZ_NOVO)
        s["limites"] = list(s["limites"]) + ["[REAL] numa rodada que reaproveita ritos pela chave, o selo lista cada rito reaproveitado e o modo do pilar; "
                                             "num computador sem o selo da versão-base o autoteste roda"]
        seen.add((s["nome"], "texto"))
    for c in s["checks"]:
        key = (s["nome"], c["id"])
        if key == ("arquivo_unico_v414", "u1"):
            assert c["op"] == "tamanho_igual" and c["valor"] == len(EMB0)
            c["valor"] = len(EMB)          # «exatamente as embutidas»: still true, with this kernel
            seen.add(key)
        elif key == ("arquivo_unico_v414", "u2"):
            assert c["op"] == "igual" and c["valor"] == FORMAL16
            c["valor"] = FORMAL            # «o previsto do embutido»: still true, with this kernel
            seen.add(key)
        elif key == ("arquivo_unico_v414", "u3"):
            assert c["op"] == "igual" and c["valor"] == "COMPUTE" and c["caminho"] == ["quantum_pillar_v384", "mode"]
            c["op"], c["valor"] = "em", ["COMPUTE", "REUSE"]
            c["descricao"] = "o pilar foi calculado nesta rodada ou reaproveitado pela chave (o modo fica dito no registro do pilar)"
            seen.add(key)
        elif key == ("arquivo_unico_v414", "u4"):
            assert c["descricao"] == "o pilar calculado nesta rodada fechou verificado"
            c["descricao"] = "o pilar, calculado ou reaproveitado, fechou verificado"
            seen.add(key)
assert len(seen) == 5, seen
edit(sa, sb, PP(SP14), "v414_pins")
sa, sb, SP16 = literal_block("_V416_SPECS")
seen = set()
for s in SP16:
    for c in s["checks"]:
        key = (s["nome"], c["id"])
        if s["nome"] == "kh_n1_cobertura_v416" and c["id"] in ("k2", "k3", "k6"):
            assert c["op"] == {"k2": "igual", "k3": "igual", "k6": "tamanho_igual"}[c["id"]]
            assert c["valor"] == {"k2": MAN16["cobertura"]["decl"], "k3": MAN16["cobertura"]["thm"], "k6": MAN16["cobertura"]["decl"]}[c["id"]]
            c["op"] = {"k2": "maior_igual", "k3": "maior_igual", "k6": "tamanho_maior_igual"}[c["id"]]
            c["descricao"] = {"k2": "constantes cobertas nao sao menos que as do sandbox da v416",
                              "k3": "teoremas cobertos nao sao menos que os do sandbox da v416",
                              "k6": "o relatorio de axiomas nao tem menos entradas que as constantes do sandbox da v416"}[c["id"]]
            seen.add(key)
assert len(seen) == 3, seen
edit(sa, sb, PP(SP16), "v416_pins")

# ---------------- (5) the inclusion of the sealed base by path: the data gains the paths of the v417; the function is not touched
ba, bb, B16 = literal_block("_V416_BASE")
assert not (set(B16["added"]) & set(NEW)) and B16["n"] + len(B16["added"]) == len(EMB0)
BASE17 = {"n": B16["n"], "paths_sha256": B16["paths_sha256"], "added": list(B16["added"]) + NEW}
left = sorted(set(EMB) - set(BASE17["added"]))
assert len(left) == BASE17["n"] and sha("\n".join(left).encode("utf-8")) == BASE17["paths_sha256"], "the pinned base is not included"
edit(ba, bb, PP(BASE17), "base_included_data")

# ---------------- (6) the v417 article section and the P = nP section, from the pages
PAGE = {"pt": os.path.join(HERE, "o_que_fica_claro_v417", "O_QUE_FICA_CLARO_v417.md"),
        "en": os.path.join(HERE, "o_que_fica_claro_v417", "O_QUE_FICA_CLARO_v417_en.md")}
MATH = [("θ\\_M", "$\\theta_M$"), ("≥", "$\\geq$"), ("‖", "$\\|$"), ("III₁", "III$_1$"), ("τ★", "$\\tau$$\\star$"), ("|φ|", "$|\\varphi|$"), ("φ", "$\\varphi$"),
        ("β", "$\\beta$"), ("α", "$\\alpha$"), ("Λ", "$\\Lambda$"), ("→", "$\\rightarrow$"), ("−", "$-$"), ("·", "$\\cdot$"), ("²", "$^2$"), ("³", "$^3$"),
        ("η", "$\\eta$"),
        ("λ", "$\\lambda$"), ("′", "$^{\\prime}$"), ("₀", "$_0$"), ("ℓ", "$\\ell$"), ("≠", "$\\neq$"), ("≤", "$\\leq$"),
        ("2ⁿ", "$2^n$"), ("2ᵏ", "$2^k$"), ("ⁿ", "$^n$"), ("ᵏ", "$^k$"), ("⊕", "$\\oplus$"), ("↔", "$\\leftrightarrow$"), ("₁", "$_1$"), ("₂", "$_2$"),
        ("∅", "$\\emptyset$"), ("×", "$\\times$"), ("¬", "$\\neg$"), ("∧", "$\\wedge$"), ("½", "$\\tfrac12$"), ("⅙", "$\\tfrac16$"),
        ("√n", "$\\sqrt{n}$"), ("√", "$\\surd$"), ("ρ", "$\\rho$"), ("Ω", "$\\Omega$"), ("ω", "$\\omega$")]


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
assert TITLE == {"pt": "O que fica claro na v417", "en": "What becomes clear in v417"}, TITLE
NON_LATIN = sorted({c for c in "".join(SECAO["pt"] + SECAO["en"]) if ord(c) > 0x17F and c not in "–—’“”"})
assert not NON_LATIN, ("symbol without LaTeX form", NON_LATIN)
assert not any(re.search(r"\{[A-Z][A-Z_0-9]*\}", rd(p_).decode("utf-8")) for p_ in PAGE.values()), "a placeholder of the page was left unfilled"
# the article's own section on P = nP, from its page: the data the v415 functions read, replaced in place
PNP_PAGE = {"pt": os.path.join(HERE, "o_que_fica_claro_v417", "P_IGUAL_NP_v417.md"),
            "en": os.path.join(HERE, "o_que_fica_claro_v417", "P_IGUAL_NP_v417_en.md")}
PNP_TEX = {lg: to_tex(rd(PNP_PAGE[lg]).decode("utf-8").replace("\r\n", "\n"))[0] for lg in ("pt", "en")}
PNP_MD = rd(PNP_PAGE["pt"]).decode("utf-8").replace("\r\n", "\n").strip("\n")
NON_LATIN = sorted({c for c in "".join(PNP_TEX["pt"] + PNP_TEX["en"]) if ord(c) > 0x17F and c not in "–—’“”"})
assert not NON_LATIN, ("symbol without LaTeX form in the P = nP section", NON_LATIN)
pa, pb, PNP0 = literal_block("_V415_PNP")
ma, mb, PNPMD0 = literal_block("_V415_PNP_MD")
PNP_DIF = {}
for lg in ("pt", "en"):
    PNP_DIF[lg] = {"linhas_antes": len(PNP0[lg]), "linhas_agora": len(PNP_TEX[lg]), "saem": len([x for x in PNP0[lg] if x not in PNP_TEX[lg]]),
                   "entram": len([x for x in PNP_TEX[lg] if x not in PNP0[lg]])}
    assert PNP_TEX[lg][:2] == PNP0[lg][:2], (lg, "the title of the P = nP section changed")
    assert not any("sem o leitor" in x or "without the reader" in x for x in PNP_TEX[lg]), (lg, "the old language of the reader is in the P = nP section")
if PNP_TEX != PNP0:
    edit(pa, pb, PP(PNP_TEX), "pnp_dados")
if PNP_MD != PNPMD0:
    edit(ma, mb, PP(PNP_MD), "pnp_md_dados")
# the abstract: one sentence more in the paragraph on computation, in both languages
inside("_v415_resumo_tex", 'e a escalonadora, que é a eliminação sobre GF(2) \\textsf{[REAL]}. Na língua de Cook--Levin "',
       'e a escalonadora, que é a eliminação sobre GF(2) \\textsf{[REAL]}. A igualdade clássica das duas classes, escrita com as definições do livro-texto, '
       'equivale no kernel a essa fronteira, com o teorema de Cook--Levin tomado de uma biblioteca pública de terceiros, citada e auditada '
       '\\textsf{[REAL]}; a fronteira segue sem termo \\textsf{[OPEN]}. Na língua de Cook--Levin "', "resumo_pt")
inside("_v415_resumo_tex", 'and the echelon machine, which is elimination over GF(2) \\textsf{[REAL]}. In "',
       'and the echelon machine, which is elimination over GF(2) \\textsf{[REAL]}. The classical equality of the two classes, written with the textbook '
       'definitions, is equivalent in the kernel to that frontier, with the Cook--Levin theorem taken from a public third-party library, cited and '
       'audited \\textsf{[REAL]}; the frontier remains without a term \\textsf{[OPEN]}. In "', "resumo_en")
# the word the public text keeps for the sentence of the statute («provada» / «proved») leaves the technical sentence of the abstract
inside("_v415_resumo_tex", 'duas máquinas concretas têm custo polinomial provado no kernel: a verificadora',
       'duas máquinas concretas têm custo polinomial demonstrado no kernel: a verificadora', "resumo_palavra_pt")
inside("_v415_resumo_tex", 'two concrete machines have a polynomial cost proved in the kernel: the verifier',
       'two concrete machines have a polynomial cost shown in the kernel: the verifier', "resumo_palavra_en")
# the chapter of the old stones: its English text receives the names of the kernel terms that its Portuguese twin already carries
# (ESQUELETO_TROCAS_v417.json, by extrair_trocas_do_esqueleto_v417.py: every added name checked against the sealed kernel and the seal)
ESQ = js(os.path.join(HERE, "ESQUELETO_TROCAS_v417.json"))
assert ESQ["funcao"] == "_esqueleto_chapter" and ESQ["trocas"]
for _i, _t in enumerate(ESQ["trocas"]):
    inside("_esqueleto_chapter", _t["velho"], _t["novo"], "esqueleto_en_%d" % _i)
# the block that stood under the title lands right after the section on P = nP: its landmark is the first section after it
inside("_v415_topo_ao_corpo", '"\\\\section*{O que fica claro na v416}"', '"\\\\section*{O que fica claro na v417}"', "topo_pt")
inside("_v415_topo_ao_corpo", '"\\\\section*{What becomes clear in v416}"', '"\\\\section*{What becomes clear in v417}"', "topo_en")
# the count of Part C (the citable ledger and the embedded files outside it): the third-party library is neither a stone of the house nor a
# file of ORDER 016; it is counted in its own register, and the sentence of Part C says so with the number read from the index
inside("_ledger_counts_v389",
       '    ext_ = {k_ for k_ in _EMBEDDED_KERNEL_FILES if k_.startswith("TGLExt/") and k_.endswith(".lean")} - post_',
       '    terc_ = _V417_THIRD_PARTY_ROOT.replace(".", "/") + "/"      # v417: os arquivos da biblioteca de terceiros contam-se no registro proprio (biblioteca_de_terceiros_v417)\n'
       '    ext_ = {k_ for k_ in _EMBEDDED_KERNEL_FILES if k_.startswith("TGLExt/") and k_.endswith(".lean") and not k_.startswith(terc_)} - post_',
       "ledger_terceiros")
inside("_reorder_ABC", 'r"a Lean kernel, emitted by the artifact itself in sealed rounds; the final "',
       'r"a Lean kernel (the " + str(len(_V417_THIRD_PARTY["files"])) + r" files of the third-party library, under " + _V417_THIRD_PARTY_ROOT.replace(".", "/") '
       '+ r", are counted apart, in their own register), emitted by the artifact itself in sealed rounds; the final "', "parte_c_terceiros_en")
inside("_reorder_ABC", 'r"artefato em rodadas seladas; as estações finais da subida são a pedra "',
       'r"artefato em rodadas seladas (os " + str(len(_V417_THIRD_PARTY["files"])) + r" arquivos da biblioteca de terceiros, em " + _V417_THIRD_PARTY_ROOT.replace(".", "/") '
       '+ r", contam-se à parte, no registro próprio); as estações finais da subida são a pedra "', "parte_c_terceiros_pt")

# ---------------- (7) the registers of v417
alog = rd(AUD["log"])
assert sha(alog) == AUD["log_sha256"]
KH = {"versao": "v417", "duracao_audit_s": AUD["segundos"], "sorryAx_no_log_do_audit": alog.count(b"sorryAx"),
      "novas_no_trio": not AUD["fora_do_trio"], "decl": AUD["cobertura"]["decl"], "thm": AUD["cobertura"]["thm"],
      "novas": AUD["novas"], "novas_da_casa": AUD["novas_da_casa"], "novas_de_terceiros": AUD["novas_de_terceiros"],
      "perdidas": AUD["perdidas"], "n_bandeiras": len(FL), "log_sha256": sha(alog)}
KH_B = (json.dumps(KH, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
KH_P = os.path.join(HERE, "kernel", "KH_N1_v417.json")
FONTES = {"kh_n1_v417": {"arquivo": KH_P, "bytes": len(KH_B), "sha256": sha(KH_B),
                         "papel": "a medida do Audit do sandbox desta versao (o recibo KH_N1), lida por sha256 [REAL: sha256]"}}
GATE4 = CORE0["qg_closure"]["gate"]["verdict_four_degrees"]
assert GATE4 == SEAL0["qg_closure_verdict_four_degrees"] == (CORE0.get("final_proof_v415") or {}).get("verdict_four_degrees")
# the registers run before the degree of the final proof, when the gate still reads the four degrees: the same value the v416 registers pin
assert all(c["valor"] == GATE4 for s in SP16 for c in s["checks"] if c["id"] == "h1")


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
        check("h7", "a guarda de frases herdada sobre o corpo deste registro: zero violacao", ["guarda_frases_v417", name, "n_violacoes"], "igual", 0),
        check("h8", "a guarda examinou mais de zero unidades", ["guarda_frases_v417", name, "n_unidades_examinadas"], "maior_igual", 1),
    ]


def plain(s):
    return re.sub(r"\*\*|`", "", s)


PT_MD = rd(PAGE["pt"]).decode("utf-8").replace("\r\n", "\n")


def bullets(n):
    """The list items of section n of the PT page, without the Markdown marks."""
    body = re.split(r"(?m)^## ", PT_MD)[n]
    return [plain(x[2:]) for x in body.split("\n")[1:] if x.startswith("- ")]


ND = ["que a gravidade quântica esteja creditada (a validade é do kernel; a creditação é de quem observa de fora)",
      "número novo da natureza: nenhum entra nesta versão"]
TX = js(os.path.join(HERE, "o_que_fica_claro_v417", "TEXTO_DO_REGISTRO_v417.json"))      # the register's own lines, written with the page (statements only)
DIZ = ["[REAL] " + x for n_ in TX["secoes_diz"] for x in bullets(n_)]
# every house module of the version is named in what the register says
assert all(any(re.search(r"(?<![A-Za-z0-9_])%s(?![A-Za-z0-9_])" % re.escape(n), x) for x in DIZ) for n in NAMES17), \
    [n for n in NAMES17 if not any(re.search(r"(?<![A-Za-z0-9_])%s(?![A-Za-z0-9_])" % re.escape(n), x) for x in DIZ)]
# fail-closed on the page's own claim: if the kernel form of a house module states the frontier or the classical equality without a
# hypothesis, the page (which says they have no term) must be rewritten before any candidate is generated
SEM_TERMO = re.compile(r"(?:theorem|lemma|def|instance|abbrev)\s+\S+\s*:\s*(?:(?:[A-Za-z0-9_]+\.)*AFronteira|(?:[A-Za-z0-9_]+\.)*PIgualNPClassico|"
                       r"Nonempty\s+\(?(?:[A-Za-z0-9_]+\.)*FixedUnitReader\)?|EmP\s+codificaFormula\s+SATcru)\s*:=")
com_termo = [s["modulo"] for s in P17["pedras"] if SEM_TERMO.search(re.sub(r"\s+", " ", EMB[s["rel"]]))]
assert not com_termo or TX.get("a_fronteira_tem_termo") is True, ("a house module states the frontier without hypothesis: rewrite the page", com_termo)
assert not (TX.get("a_fronteira_tem_termo") is True and not com_termo), "the page says the frontier has a term and no module states it"


def spec(name, prefix, suffix, status, diz, lim, nd, checks, flags=(), decls=(), fontes=(), extras=None, leituras=()):
    assert suffix.endswith("__GATE_UNMOVED"), name     # the gate of this version is the base's: the verdict name says so
    return {"nome": name, "veredito_prefixo": prefix, "veredito_sufixo": suffix, "estatuto": status, "fontes": list(fontes),
            "verbatins": [], "kernel_flags": list(flags), "kernel_decls": list(decls), "checks": inherited(name) + checks,
            "erratas": [], "limites": lim, "diz": diz, "nao_diz": nd + ND, "leituras_do_operador": list(leituras), "extras": extras or {}}


# the readings that enter as definition: the items of their own section of the page and the reading lines of the other sections
_LP = "Leitura [INPUT/ONTO]: "
LEITURAS = ["[INPUT/ONTO] " + x for x in bullets(TX["secao_das_leituras"])] + ["[INPUT/ONTO] " + plain(x[len(_LP):]) for x in PT_MD.split("\n") if x.startswith(_LP)]
assert len(LEITURAS) >= 2 and all("`" not in x for x in LEITURAS), len(LEITURAS)

COV = AUD["cobertura"]
assert COV["decl"] >= MAN16["cobertura"]["decl"] and COV["thm"] >= MAN16["cobertura"]["thm"] and AUD["relatorio_v416"] == MAN16["cobertura"]["decl"]
assert COV["decl"] == AUD["relatorio_v416"] + AUD["novas"] and AUD["nomes_com_espaco"] == 0, "the audit names do not add up"
# the index of the third-party files: one row per file, with the original and the kernel form
T3 = {"library": LIB["nome"], "repository": LIB["repositorio"], "commit": LIB["commit"], "commit_date": LIB["data_do_commit"],
      "origin_toolchain": LIB["toolchain_da_origem"], "root_in_the_repository": LIB["raiz_no_repositorio"],
      "files_in_the_commit": LIB["arquivos_no_commit"], "license_file_in_the_tree": list(LIB["arquivo_de_licenca_na_arvore"]),
      "modules_imported_directly": [("TGLExt." + m) for m in LIB["importados_direto"]],
      "what_changed": "only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*) and one header comment per file",
      "columns": ["path in the kernel", "path in the repository", "sha256 of the original file", "git blob of the original file",
                  "sha256 of the kernel form", "import lines changed"],
      "files": [[t["rel"], t["original"], t["sha256_original"], t["git_blob"], t["sha256_limpa"], t["imports_trocados"]] for t in P17["terceiros"]]}
assert len(T3["files"]) == len(NEW_3P) and all(FORMAL_MAP[r[0]] == r[4] for r in T3["files"])
T3_DIZ = ["[REAL] " + x for x in bullets(TX["secao_da_biblioteca"])]
assert T3_DIZ and LIB["commit"] in " ".join(T3_DIZ) and LIB["repositorio"] in " ".join(T3_DIZ), "the page section on the library does not carry the reference"
SPECS = [
    spec("pedras_v417", "TGL_STONES_V417", TX["veredito_sufixo"], TX["estatuto"] % len(NEW_HOUSE), DIZ,
         TX["limites"], TX["nao_diz"], [], [k for k, _ in FL], [n for _, n in FL],
         extras={"n_modulos": len(NEW_HOUSE), "n_bandeiras": len(FL), "modulos": NAMES17}, leituras=LEITURAS),
    spec("kh_n1_cobertura_v417", "TGL_AXIOM_COVERAGE_V417",
         "EVERY_DECLARATION_IN_THE_TRIO__THE_THIRD_PARTY_LIBRARY_INCLUDED__NOTHING_OF_THE_BASE_LOST__GATE_UNMOVED",
         "[REAL — o relatório de axiomas do kernel deste rito e a medida do Audit do sandbox]",
         ["[REAL] toda declaração do kernel desta versão está no relatório de axiomas, só com os três axiomas, incluídas as %d declarações dos "
          "arquivos da biblioteca de terceiros" % AUD["novas_de_terceiros"]],
         ["[REAL] validade no kernel não é creditação; esta cobertura não move o gate (quem o move é o degrau da prova final)",
          "[REAL] as contagens da cobertura incluem as declarações da biblioteca de terceiros; a escada da casa não as conta"], [],
         [check("k1", "a cobertura do kernel do rito passou", ["axiom_coverage_v392", "ok"], "verdadeiro", None, "kf"),
          check("k2", "constantes cobertas == as do sandbox desta versao", ["axiom_coverage_v392", "decl"], "igual", COV["decl"], "kf"),
          check("k3", "teoremas cobertos == os do sandbox desta versao", ["axiom_coverage_v392", "thm"], "igual", COV["thm"], "kf"),
          check("k4", "nenhuma constante fora do trio", ["axiom_coverage_v392", "fora_do_trio"], "igual", 0, "kf"),
          check("k5", "nenhum nome que o leitor nao leia", ["axiom_coverage_v392", "nao_lidas_pelo_regex"], "igual", 0, "kf"),
          check("k6", "uma entrada por constante coberta", ["axiom_report"], "tamanho_igual", COV["decl"], "kf"),
          check("k7", "a contagem coberta nao e' menor que a da v416", ["axiom_coverage_v392", "decl"], "maior_igual", AUD["relatorio_v416"], "kf"),
          check("k9", "sorryAx ausente do log do Audit do sandbox", ["sorryAx_no_log_do_audit"], "igual", 0, "fonte:kh_n1_v417"),
          check("k10", "as entradas novas estao no trio", ["novas_no_trio"], "verdadeiro", None, "fonte:kh_n1_v417"),
          check("k11", "as fontes da base selada estao todas, por caminho", ["formal_base_paths_included"], "verdadeiro", None, "kf"),
          check("k12", "os fontes em disco eram os embutidos, byte a byte, antes do build", ["embedded_on_disk_before_build", "all_same"], "verdadeiro", None, "kf"),
          check("k13", "nenhuma declaracao da v416 perdida, por nome, na medida do Audit do sandbox", ["perdidas"], "igual", 0, "fonte:kh_n1_v417")],
         fontes=["kh_n1_v417"], extras={"novas": AUD["novas"], "novas_da_casa": AUD["novas_da_casa"], "novas_de_terceiros": AUD["novas_de_terceiros"],
                                        "n_bandeiras": len(FL)}),
    spec("biblioteca_de_terceiros_v417", "TGL_THIRD_PARTY_LIBRARY_V417",
         "A_PUBLIC_LIBRARY_AT_A_PINNED_COMMIT__EVERY_FILE_INDEXED_WITH_THE_SHA256_OF_ITS_ORIGINAL__ONLY_THE_IMPORT_PATHS_AND_A_HEADER_CHANGED"
         "__ITS_DECLARATIONS_AUDITED_IN_THE_TRIO_AND_WITHOUT_A_FLAG__NO_LICENSE_FILE_IN_ITS_TREE__GATE_UNMOVED",
         "[REAL — o índice embutido, conferido a cada rito contra os arquivos que o hash formal conta e contra o relatório de axiomas]",
         T3_DIZ,
         ["[REAL] a árvore do commit citado não traz arquivo de licença; os arquivos entram com a referência à origem, e a autoria deles é dos autores da biblioteca",
          "[REAL] o que o kernel confere é cada declaração dentro dos três axiomas; a correspondência entre as definições da biblioteca e as do livro-texto é dos "
          "autores dela e da leitura de quem a usa",
          "[REAL] as declarações da biblioteca não têm bandeira e não contam na escada da casa"],
         ["que os teoremas da biblioteca sejam da casa", "que a biblioteca tenha sido alterada além do caminho dos imports e do cabeçalho de cada arquivo"],
         [check("t1", "cada arquivo do indice esta' entre os que o hash formal conta, com o sha256 pinado", ["third_party_v417", "all_files_pinned"], "verdadeiro"),
          check("t2", "o numero de arquivos de terceiros no kernel e' o do indice", ["third_party_v417", "n_files_in_the_kernel"], "igual", len(NEW_3P)),
          check("t3", "o numero de arquivos do indice", ["third_party_v417", "n_files_in_the_index"], "igual", len(NEW_3P)),
          check("t4", "as declaracoes de terceiros no relatorio de axiomas sao as do sandbox", ["third_party_v417", "n_declarations"], "igual", AUD["novas_de_terceiros"]),
          check("t5", "nenhuma declaracao de terceiros fora dos tres axiomas", ["third_party_v417", "n_outside_the_trio"], "igual", 0),
          check("t6", "nenhuma bandeira da casa aponta para declaracao de terceiros", ["third_party_v417", "n_flags_on_third_party"], "igual", 0),
          check("t7", "cada arquivo de terceiros traz o cabecalho com o commit", ["third_party_v417", "all_headers_name_the_commit"], "verdadeiro")],
         extras={"biblioteca": T3["library"], "repositorio": T3["repository"], "commit": T3["commit"], "n_arquivos": len(NEW_3P),
                 "n_declaracoes": AUD["novas_de_terceiros"]}),
]
# the integral clause: the anchors (role -> declaration) read in the axiom report of the rite, and the direct production of Z recomputed
# in the rite. The anchors come from ANCORAS_DA_CLAUSULA_INTEGRAL_v417.json (extrair_ancoras_v417.py); each one must be a declaration of
# the sealed base's report or a flag of this version, or no candidate is generated.
AN = js(os.path.join(HERE, "ANCORAS_DA_CLAUSULA_INTEGRAL_v417.json"))
_decl_ok = set(CORE0["kernel_formalization"]["axiom_report"]) | {n for _, n in FL}
assert AN["ancoras"] and all(n in _decl_ok for n in AN["ancoras"].values()), sorted(n for n in AN["ancoras"].values() if n not in _decl_ok)
_cl = lambda n_: 1 + sum(math.comb(n_, k_) * 2 ** k_ for k_ in range(1, min(3, n_) + 1))      # the clauses of up to three literals over n names, and the empty one
N_Z = sum(sum(math.comb(_cl(n_), t_) for t_ in range(3)) for n_ in (2, 3))                    # the formulas of up to two clauses, n = 2 and n = 3
SPECS.append(spec("clausula_integral_v417", "TGL_INTEGRAL_CLAUSE_V417", AN["veredito_sufixo"], AN["estatuto"], AN["diz"], AN["limites"], AN["nao_diz"],
                  [check("z1", "a producao direta de Z, recalculada neste rito, confere", ["producao_de_z_v417", "all_verified"], "verdadeiro"),
                   check("z2", "o numero de formulas pequenas conferidas", ["producao_de_z_v417", "exhaustive_small", "checked"], "igual", N_Z),
                   check("z3", "nenhuma falha entre a soma lida e o conjunto", ["producao_de_z_v417", "exhaustive_small", "failures"], "igual", 0)],
                  decls=sorted(set(AN["ancoras"].values())), extras={"ancoras": AN["ancoras"], "n_ancoras": len(AN["ancoras"])}))
# the benches: the digest of the measured numbers the page cites (bancadas\BANCADAS_v417.json, by bancadas\montar_bancadas_v417.py: each
# number read from a result file of the commit, the file checked by its git blob). The register reads the digest by sha256 at every
# rite and checks every cited number against it; the benches themselves do not run in the rite.
BAN_P = os.path.join(HERE, "bancadas", "BANCADAS_v417.json")
BAN_B = rd(BAN_P)
BAN = json.loads(BAN_B.decode("utf-8"))
FONTES["bancadas_v417"] = {"arquivo": BAN_P, "bytes": len(BAN_B), "sha256": sha(BAN_B),
                           "papel": "o resumo das medidas de bancada que a página cita, cada número lido de um arquivo de resultado do commit [COMPUTED: sha256]"}
_ids = sorted(set(re.findall(r"\{B:([A-Za-z0-9_.]+)(?::\d)?\}", rd(os.path.join(HERE, "o_que_fica_claro_v417", "SECOES_NOVAS_v417_pt.md")).decode("utf-8"))))
assert _ids and all(i_ in BAN["numeros"] for i_ in _ids), [i_ for i_ in _ids if i_ not in BAN["numeros"]]
BAN_DIZ = ["[COMPUTED] " + x for x in bullets(TX["secao_das_bancadas"])]
assert len(BAN_DIZ) >= 3
SPECS.append(spec("bancadas_v417", "TGL_BENCHES_V417",
                  "MEASUREMENTS_READ_FROM_THE_COMMITTED_RESULT_FILES_BY_SHA256__NOT_THEOREMS__NOT_RECOMPUTED_IN_THE_RITE__NO_POLYNOMIAL_BOUND_STATED__GATE_UNMOVED",
                  "[COMPUTED — medidas de bancada, lidas do resumo pelo sha256; não recalculadas no rito]", BAN_DIZ,
                  ["[COMPUTED] são medidas de uma implementação e de um orçamento: não são cota inferior nem superior para outra máquina",
                   "[REAL] o que o rito confere é o resumo, pelo sha256, e cada número citado contra ele; as bancadas não rodam no rito"],
                  ["que alguma medida seja teorema", "que a máquina polinomial que recebe só a fórmula exista, ou que não exista"],
                  [check("b%02d" % (i_ + 1), "o numero %s do resumo e' o citado" % k_, ["numeros", k_, "valor"], "igual", BAN["numeros"][k_]["valor"], "fonte:bancadas_v417")
                   for i_, k_ in enumerate(_ids)],
                  fontes=["bancadas_v417"],
                  extras={"repositorio": BAN["repositorio"], "commit": BAN["commit"], "n_numeros_citados": len(_ids), "n_arquivos": len(BAN["arquivos"])}))
NAMES = [s["nome"] for s in SPECS]
for s in SPECS:
    assert len({c["id"] for c in s["checks"]}) == len(s["checks"]), s["nome"]
    assert not FORBIDDEN.search(s["veredito_prefixo"] + s["veredito_sufixo"]), s["nome"]

CODE = '''def _v417_oraculo_negado(s_):
    """v417 -- True when every mention of an oracle (or of a Turing reader, or of a reader that returns Z) in the unit is a denial
    (nao ha oraculo, sem oraculo, there is no oracle, without an oracle) or sits inside the name of a kernel term."""
    import re as _re
    rx_ = _re.compile(r"or[aá]culo|oracle|leitor\\s+que\\s+(?:devolve|retorna)\\s+Z|reader\\s+that\\s+returns\\s+Z|leitor\\s+de\\s+Turing|Turing\\s+reader", _re.I)
    neg_ = _re.compile(r"(?:n[aã]o\\s+h[aá]|\\bsem|\\bnenhum|n[aã]o\\s+admite|there\\s+is\\s+no|\\bno|\\bwithout(?:\\s+an?)?|does\\s+not\\s+admit(?:\\s+an?)?)\\s+(?:[A-Za-zÀ-ÿ]+\\s+)?$", _re.I)
    s_ = str(s_)
    ms_ = list(rx_.finditer(s_))
    return bool(ms_) and all(bool(neg_.search(s_[max(0, m_.start() - 40):m_.start()])) or s_[:m_.start()].endswith(("_", "\\\\_\\\\allowbreak{}")) for m_ in ms_)


def _v417_travessia(superficie_, objeto_, forma_="dados"):
    """v417 -- the crossing of the inherited phrase guard, with its rule on the oracle narrowed to what it protects: a unit that only
    DENIES the oracle, or only names a kernel term, does not owe the two qualifiers of that rule; a unit that affirms an oracle, a
    Turing reader or a reader that returns Z still owes them. Every other rule is the inherited one, untouched."""
    import re as _re
    r_ = _v412_travessia(superficie_, objeto_, forma_)
    regra_ = "F43_leitor_de_turing_sem_a_E28"
    rx_ = _re.compile(r"or[aá]culo|oracle|leitor\\s+que\\s+(?:devolve|retorna)\\s+Z|reader\\s+that\\s+returns\\s+Z|leitor\\s+de\\s+Turing|Turing\\s+reader", _re.I)
    livres_ = set()
    for u_ in r_["unidades"]:
        if regra_ in u_["regras"] and _v417_oraculo_negado(u_["texto"]):
            m_ = rx_.search(u_["texto"])
            livres_.add((u_["campo"], u_["tipo"], u_["texto"][max(0, m_.start() - 30):m_.end() + 60].replace("\\n", " ")))
            u_["regras"] = [x_ for x_ in u_["regras"] if x_ != regra_]
    r_["violacoes"] = [v_ for v_ in r_["violacoes"] if not (v_[2] == regra_ and (v_[0], v_[1], v_[3]) in livres_)]
    r_["oraculo_negado_n"] = len(livres_)
    r_["ok"] = bool(r_["unidades"]) and not r_["violacoes"]
    return r_


def _v417_secao_tex(lang_):
    """v417 -- the article section, checked by the phrase guard before it is emitted (violation = visible failure)."""
    t_ = _v417_travessia("artigo:" + lang_, list(_V417_SECAO[lang_]), "tex")
    if not t_["ok"]:
        raise ValueError("the inherited phrase guard refuses the v417 article section (%s): %r" % (lang_, t_["violacoes"][:3]))
    return list(_V417_SECAO[lang_])


def _v417_third_party(core_):
    """v417 -- the third-party files against this rite: each file of the index is among the files the formal hash counts, with the pinned
    sha256 and the header that names the commit; the declarations whose source module is under the library's root are all in the axiom
    report within the three axioms; no flag of the house points to one of them. Fail-closed: a reading error is a False, never a pass."""
    kf_ = core_.get("kernel_formalization") or {}
    files_ = kf_.get("formal_files_sha256") or {}
    src_ = kf_.get("declaration_sources_v394") or {}
    rep_ = kf_.get("axiom_report") or {}
    pref_ = _V417_THIRD_PARTY_ROOT.replace(".", "/") + "/"      # the sources of the declarations are kept as paths of kernel files
    trio_ = {"propext", "Classical.choice", "Quot.sound"}
    decl_ = [n_ for n_, m_ in src_.items() if str(m_).startswith(pref_)]
    emb_ = [r_ for r_ in _EMBEDDED_KERNEL_FILES if r_.startswith(pref_)]
    flagged_ = set(_LEAN_THEOREM_FLAGS.values())
    head_ = "commit %s." % _V417_THIRD_PARTY["commit"]
    return {"n_files_in_the_index": len(_V417_THIRD_PARTY["files"]), "n_files_in_the_kernel": len(emb_),
            "all_files_pinned": bool(_V417_THIRD_PARTY["files"]) and all(files_.get(r_[0]) == r_[4] for r_ in _V417_THIRD_PARTY["files"])
            and sorted(emb_) == sorted(r_[0] for r_ in _V417_THIRD_PARTY["files"]),
            "all_headers_name_the_commit": bool(emb_) and all(head_ in _EMBEDDED_KERNEL_FILES[r_][:700] for r_ in emb_),
            "n_declarations": len(decl_), "n_outside_the_trio": sum(1 for n_ in decl_ if n_ not in rep_ or not set(rep_[n_]) <= trio_),
            "n_flags_on_third_party": sum(1 for n_ in decl_ if n_ in flagged_),
            "library": _V417_THIRD_PARTY["library"], "repository": _V417_THIRD_PARTY["repository"], "commit": _V417_THIRD_PARTY["commit"],
            "does_not_gate_core": True}


def _v417_producao_de_z():
    """v417 -- the direct production of Z, recomputed at every rite. The object is the set of the assignments of zero cost; the sum
    Z(s) = sum over x of exp(-s * cost(x)) is its reading at the stopping time. Direct production runs through the 2^n assignments: its
    cost is 2^n times the literals. No polynomial bound is stated. Does not move the gate."""
    import itertools
    beta_ = _beta_runtime()

    def custo_(phi_, x_):
        return sum(1 for c_ in phi_ if not any(x_[v_] == pos_ for v_, pos_ in c_))

    def produz_(phi_, n_, s_):
        z_, av_, nome_ = 0.0, 0, 0
        for x_ in itertools.product((False, True), repeat=n_):
            k_ = custo_(phi_, x_)
            av_ += sum(len(c_) for c_ in phi_)
            nome_ += 1 if k_ == 0 else 0
            z_ += math.exp(-s_ * k_)
        return z_, av_, nome_

    def parada_(n_, delta_=1.0):
        return n_ * math.log(2) + math.log((1 - beta_) / beta_) + delta_

    conferidas_, falhas_, av_total_ = 0, 0, 0
    for n_ in (2, 3):
        cls_ = [()]
        for k_ in range(1, 4):
            for vs_ in itertools.combinations(range(n_), k_):
                for sg_ in itertools.product((False, True), repeat=k_):
                    cls_.append(tuple(zip(vs_, sg_)))
        cls_ = sorted(set(cls_))
        for tam_ in range(3):
            for phi_ in itertools.combinations(cls_, tam_):
                z_, av_, nome_ = produz_(phi_, n_, parada_(n_))
                conferidas_ += 1
                av_total_ += av_
                if (z_ >= 1.0) != (nome_ > 0):      # the sum reads the set: Z >= 1 exactly when the set is inhabited
                    falhas_ += 1
    largas_ = []
    for n_ in (4, 6, 8, 10, 12):
        phi_ = (tuple((v_, True) for v_ in range(n_)),)
        z_, av_, nome_ = produz_(phi_, n_, parada_(n_))
        largas_.append({"n": n_, "literal_evaluations": av_, "model_2n_times_literals": (2 ** n_) * n_, "set_cardinality": nome_,
                        "z_read": z_, "set_inhabited": nome_ > 0, "stop_decision_SAT": z_ >= 1.0})
    ok_ = (conferidas_ > 0 and falhas_ == 0 and all(r_["literal_evaluations"] == r_["model_2n_times_literals"] for r_ in largas_)
           and all(r_["set_inhabited"] == r_["stop_decision_SAT"] for r_ in largas_))
    return {"object": "SET__the_assignments_of_zero_cost", "reading": "SUM__Z(s)=sum_x_exp(-s*cost(x))__AT_THE_STOPPING_TIME", "all_verified": ok_,
            "exhaustive_small": {"checked": conferidas_, "failures": falhas_, "total_literal_evaluations": av_total_},
            "wide_clause_controls": largas_, "cost_model": "literal evaluations = 2^n * total literals; direct production is exponential in n",
            "polynomial_bound": "NOT_ESTABLISHED_FOR_ARBITRARY_CNF", "does_not_gate_core": True}


def _v417_rodar_specs(core_):
    """v417 -- runs the registers by specification (engine of v392), each one first through the inherited phrase guard."""
    try:
        core_["third_party_v417"] = _v417_third_party(core_)
    except Exception as e_:   # noqa: BLE001
        core_["third_party_v417"] = {"all_files_pinned": False, "error": repr(e_)[:300], "does_not_gate_core": True}
    try:
        core_["producao_de_z_v417"] = _v417_producao_de_z()
    except Exception as e_:   # noqa: BLE001
        core_["producao_de_z_v417"] = {"all_verified": False, "error": repr(e_)[:300], "does_not_gate_core": True}
    gv_ = {}
    for s_ in _V417_SPECS:
        try:
            t_ = _v417_travessia("registro:" + s_["nome"], {"corpo": {k_: s_.get(k_) for k_ in ("erratas", "limites", "diz", "nao_diz", "leituras_do_operador", "extras")},
                                                           "veredito": s_["veredito_prefixo"] + "__" + s_["veredito_sufixo"]})
            gv_[s_["nome"]] = {"n_unidades_examinadas": t_["n_unidades"], "n_violacoes": len(t_["violacoes"])}
        except Exception as e_:   # noqa: BLE001
            gv_[s_["nome"]] = {"n_unidades_examinadas": 0, "n_violacoes": -1, "erro": repr(e_)[:200]}
    core_["guarda_frases_v417"] = gv_
    for s_ in _V417_SPECS:
        try:
            core_[s_["nome"]] = _v392_registro(s_, core_)
        except Exception as e_:   # noqa: BLE001
            core_[s_["nome"]] = {"verdict": "%s__NOT_RECORDED_THIS_RUN__RUNTIME_ERROR" % s_["veredito_prefixo"],
                                 "all_verified": False, "error": repr(e_)[:400], "does_not_gate_core": True}
    return [s_["nome"] for s_ in _V417_SPECS]
'''
BLOCK = ("# ====================== v417 -- %d modulos novos da casa em TGLExt/, %d arquivos de uma biblioteca publica de terceiros em TGLExt/CLRSLean/ e os\n"
         "# registros; o arquivo unico, as entradas e o gate sao os da v416. A guarda de frases e' a herdada. Validade no kernel nao e' creditacao; o gate se\n"
         "# move so' pelo degrau da prova final. O dado _V416_BASE traz tambem os caminhos que a v417 acrescenta: a funcao que o le fica byte a byte.\n"
         % (len(NEW_HOUSE), len(NEW_3P))
         + CODE + "\n\n"
         + "_V417_SECAO = " + PP(SECAO) + "\n_V417_SPECS = " + PP(SPECS) + "\n_V417_NOMES_REGISTROS = " + repr(NAMES)
         + "\n_V417_FONTES = " + PP(FONTES) + "\n_V417_VERBATINS2 = {}   # vazio: a v417 nao embute fala\n"
         + "_V417_THIRD_PARTY_ROOT = 'TGLExt.CLRSLean'\n_V417_THIRD_PARTY = " + PP(T3) + "\n"
         + "_V392_FONTES.update(_V417_FONTES)\n_V392_VERBATINS2.update(_V417_VERBATINS2)\n\n\n")
ast.parse(BLOCK)
_novo_texto = BLOCK + PP(PNP_TEX) + PP(PNP_MD)
assert not FORBIDDEN.search(_novo_texto) and not HISTORY.search(_novo_texto) and not re.search(r"0[.,]0120313", _novo_texto), \
    (FORBIDDEN.findall(_novo_texto)[:3], HISTORY.findall(_novo_texto)[:3])
m = anchor(r"^# ====================== v416 -- [^\n]*\n", "runtime")
edit(m.start(), m.start(), BLOCK, "runtime_v417")

# ---------------- (8) main, seal, article
m = anchor(r'^        print\("   \[v416\] AVISO: os registros por spec da v416 nao rodaram: %r" % \(_e416,\)\)\n', "registers")
edit(m.end(), m.end(),
     "    try:   # v417: os registros por especificacao\n"
     "        _n417 = _v417_rodar_specs(core)\n"
     '        print("   [v417] registros por spec: %s | selados %d de %d" % (" | ".join("%s=%s" % (k_, "SELOU" if (core.get(k_) or {}).get("all_verified") is True else "NAO") '
     'for k_ in _n417), sum(1 for k_ in _n417 if (core.get(k_) or {}).get("all_verified") is True), len(_n417)))\n'
     "    except Exception as _e417:\n"
     '        print("   [v417] AVISO: os registros por spec da v417 nao rodaram: %r" % (_e417,))\n', "main_registers")
m = anchor(r'^            "registros_v416": \{n_: [^\n]*\n', "seal")
edit(m.end(), m.end(),
     '            "registros_v417": {n_: {k_: (core.get(n_) or {}).get(k_) for k_ in ("verdict", "all_verified")} for n_ in _V417_NOMES_REGISTROS},\n'
     '            "third_party_v417": {k_: (core.get("third_party_v417") or {}).get(k_) for k_ in ("library", "repository", "commit", "n_files_in_the_kernel", '
     '"n_declarations", "n_outside_the_trio", "all_files_pinned")},\n', "seal")
for lg in ("pt", "en"):
    m = anchor(r'^    # v416 -- a secao do artigo, da pagina publica\.\n    for _l416s in _v416_secao_tex\("%s"\):\n' % lg, "article")
    edit(m.start(), m.start(), "    # v417 -- a secao do artigo, da pagina publica.\n"
         '    for _l417s in _v417_secao_tex("%s"):\n        s.append(_l417s)\n' % lg, "article_" + lg)

# ---------------- (9) the seal of an intermediate version: the inherited selftest (the code and the exact replacements of the tool)
assert "_V417_" not in T0
_cod = (H.CODIGO.replace("@@BASE@@", json.dumps(HBASE, indent=4, sort_keys=True)).replace("@@FUNCS@@", repr(tuple(AUDIT_FUNCS))).replace("@@INHERITED@@", H.INHERITED))
m = anchor(r"^def selftest_fail_closed\(\):\n", "selftest")
edit(m.start(), m.start(), _cod, "heranca_bloco")
for _i, (velho, novo, n) in enumerate(H.TROCAS[1:]):
    assert n == 1
    exact(velho, novo, "heranca_%d" % _i)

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
ALLOWED = {"_EMBEDDED_KERNEL_FILES", "_LEAN_THEOREM_FLAGS", "prove_external_ladder", "_ESQUELETO_STONES", "UM_VERSION", "_V414_SPECS", "_V416_SPECS",
           "_V416_BASE", "main", "build_pt", "build_en", "_V411_SPECS", "_V415_PNP", "_V415_PNP_MD", "_v415_resumo_tex",
           "_v415_topo_ao_corpo", "_V414_INPUTS", "selftest_fail_closed", "_v414_cross_check", "_v414_expose_seal", "_unified_main",
           "_esqueleto_chapter", "_ledger_counts_v389", "_reorder_ABC"}
changed = sorted(k for k in S0 if [norm(x) for x in S1.get(k, [])] != [norm(x) for x in S0[k]])
assert set(changed) <= ALLOWED, ("changed outside the declared list", sorted(set(changed) - ALLOWED))
assert not (set(changed) & set(AUDIT_FUNCS)), ("a function of the audit closure changed", sorted(set(changed) & set(AUDIT_FUNCS)))
added = sorted(set(S1) - set(S0))
assert all(re.match(r"_v417_|_V417_|selftest_inherited_v417$", k) for k in added), ("new name outside v417", added)
assert not (set(S0) - set(S1)), ("a name of the base disappeared", sorted(set(S0) - set(S1)))
get = lambda k: ast.literal_eval(next(n for n in TREE.body if name_of(n) == k).value)
assert get("_EMBEDDED_KERNEL_FILES") == EMB
F1 = get("_LEAN_THEOREM_FLAGS")
assert all(F1[k] == v for k, v in FLAGS0.items()) and len(F1) == len(FLAGS0) + len(FL)
assert len(re.findall(r'(?m)^UM_VERSION[ \t]*=', T)) == 1 and len(re.findall(r"(?m)^SEALED_CODATA_ALPHA[ \t]*=", T)) == 1
assert get("_V415_PNP") == PNP_TEX and get("_V415_PNP_MD") == PNP_MD and get("_V416_BASE") == BASE17 and get("_V417_THIRD_PARTY") == T3
# the audit closure of the candidate is the base's, by the same routine the program runs
_L1 = H.linhas_de(T)
_I1 = H.indice_dos_defs(_L1)
assert H.fecho(_L1, _I1) == AUDIT_FUNCS, "the closure of the kernel verification changed its members"
assert H.sha_do_fecho(_L1, _I1, AUDIT_FUNCS) == HBASE["audit_source_sha256"] == get("_V417_BASE")["audit_source_sha256"], "the audit closure is not the base's"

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
# the ledger count that the v389 register recounts (the state of v389), by the same cut the program applies, on this kernel
_lst = [s for s in get("_ESQUELETO_STONES") if isinstance(s, tuple) and len(s) > 2]
_lver = lambda s: int(str(s[0])[1:]) if str(s[0])[:1] == "v" and str(s[0])[1:].isdigit() else 0
_lled = {s[2] for s in _lst if _lver(s) <= 389}
_lterc = get("_V417_THIRD_PARTY_ROOT").replace(".", "/") + "/"
_lfora = ({k for k in EMB if k.startswith("TGLExt/") and k.endswith(".lean") and not k.startswith(_lterc)}
          - {s[2] for s in _lst if _lver(s) > 389}) - _lled
LEDGER389 = [len(_lled), len(_lfora), sum(1 for f in _lfora if f.startswith("TGLExt/O16/"))]
assert LEDGER389 == get("_V389_LEDGER_NO_GERADOR"), ("the ledger count of the v389 register does not close on this kernel", LEDGER389)
pins.append(["text_label_errata_v389", "ledger", "ledger_counts_v389(ate=389)", True])
leftover =[(i + 1, ln.strip()[:110]) for i, ln in enumerate(lines1) if len(ln) < 2000 and re.search(r"(?<![\d.])%d(?!\d)" % E0, ln)]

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
REG16 = list(MAN16["registros"])
MAN = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "gerador_sha256": sha(rd(os.path.abspath(__file__))),
       "base_sha256": sha(RAW), "base_versao": SEAL0["um_version"], "sha256": sha(B), "bytes": len(B), "candidato": os.path.join(OUT, "um.py"),
       "hash_formal_previsto": FORMAL, "lake_manifest_sha256": sha(EMB["lake-manifest.json"].encode("utf-8")), "entradas_do_hash": len(EMB),
       "escada": [E0, E1], "n_bandeiras": len(FL), "cobertura": COV, "expected_ladder_literais": n_lad, "registros": REG16 + NAMES,
       "registros_v417": NAMES, "pedras": NAMES17, "n_terceiros": len(NEW_3P), "novas_de_terceiros": AUD["novas_de_terceiros"], "novas_da_casa": AUD["novas_da_casa"],
       "biblioteca": {k: T3[k] for k in ("library", "repository", "commit", "commit_date", "origin_toolchain", "license_file_in_the_tree")},
       "mudou_so": changed, "nomes_novos": added, "pinos_avaliados": len(pins),
       "literal_da_escada_velha_que_ficou": leftover, "paginas": {k: sha(rd(v)) for k, v in PAGE.items()},
       "n_remendos": len(EDITS), "remendos": sorted({e[3] for e in EDITS}),
       "gate_quatro_degraus": GATE4, "gate_esperado": GATE_ESPERADO, "gate_caminho_esperado": ((CORE0.get("final_proof_v415") or {}).get("evaluation") or {}).get("path"),
       "termos_computacionais_pinados": [list(t_) for t_ in TERMS],
       "paginas_p_igual_np": {k: sha(rd(v)) for k, v in PNP_PAGE.items()}, "p_igual_np_diferenca": PNP_DIF,
       "pedras_v417_sha256": sha(rd(os.path.join(HERE, "PEDRAS_v417.json"))), "entradas_repinadas_na_base_selada": repinned,
       "recibos_do_sandbox": {"build": os.path.basename(_BLD_P), "audit": os.path.basename(_AUD_P)},
       "heranca_do_autoteste": {"estado_no_selo": H.INHERITED, "base": HBASE, "funcoes_da_auditoria": list(AUDIT_FUNCS),
                                "ambiente_da_rodada_curta": {"TGL_SELFTEST_INHERIT": "1", "TGL_BASE_SEAL": "<copia do selo da v416>"}},
       "arquivo_unico_v414": {"veredito_sufixo": SUF_NOVO, "u3": ["COMPUTE", "REUSE"]},
       "modulos_que_enunciam_a_fronteira_sem_hipotese": com_termo,
       "estatuto": "candidato v417; pagina proposta, sem a palavra do autor; nao instalado; nao rodado"}
if DRY:
    print(json.dumps(MAN, ensure_ascii=False, indent=1)[:6000])
    raise SystemExit(0)
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
os.makedirs(OUT, exist_ok=True)
for p, b in ((KH_P, KH_B), (os.path.join(OUT, "um.py"), B),
             (os.path.join(HERE, "CANDIDATO_v417.json"), (json.dumps(MAN, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))):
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
print(json.dumps({k: MAN[k] for k in ("sha256", "bytes", "hash_formal_previsto", "escada", "n_bandeiras", "cobertura", "n_terceiros", "novas_de_terceiros",
                                      "registros_v417", "mudou_so", "n_remendos")}, ensure_ascii=False, indent=1))
