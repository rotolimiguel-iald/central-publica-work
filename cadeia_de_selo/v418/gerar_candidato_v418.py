# -*- coding: utf-8 -*-
"""gerar_candidato_v418.py -- generates the v418 candidate um.py from the sealed v417 in Nós (read only; never writes in Nós).

usage: python -B -X utf8 gerar_candidato_v418.py [--seco]
The v418 is the v417 plus the files of PEDRAS_PRS_v418.json (the house modules, in their kernel form, built in the sandbox C:\\t\\k418\\final
by caixa_v418.py) and two registers. No third-party file enters; the third-party library of the v417 is part of the base kernel. Every
textual anchor occurs exactly once (or the generation stops). Everything that is not in the declared list of changes stays byte for byte,
and that is asserted; the functions reachable from the kernel verification stay byte for byte, and that is asserted by their sha256.
Mold: v417\\gerar_candidato_v417.py. What changes, and only this:
  (1) the kernel: the new files and the TGLExt.lean root (one import per house module);
  (2) the flags of the house modules (FLAGS_v418.json), the ladder, the ledger, the version;
  (3) the data inherited registers read: the 'expected_ladder' literals, the H0DN baseline ladder, the pin of the root; and the pins of
      the two inputs the house emits again at every sealed run, which become the bytes the sealed v417 pins;
  (4) the exact pins of the inherited registers that grow with the kernel: arquivo_unico_v414 u1/u2 re-pinned to this kernel,
      kh_n1_cobertura_v417 k2/k3/k6 to >=;
  (5) the inclusion of the sealed base by path: the data _V416_BASE gains the paths the v418 adds (the function that reads it is one of the
      functions kept byte for byte);
  (6) the article: the section of the v418 from the page O_QUE_FICA_CLARO_v418(.md|_en.md), before the section of the v417; the article's
      own section on P = nP from the page P_IGUAL_NP_v418(.md|_en.md); and the sentences of the inherited article that the kernel of this
      version makes false, each one declared in TROCAS_DO_ARTIGO_v418.json with the kernel term that sustains the new sentence;
  (7) the registers of v418 (pedras_v418, kh_n1_cobertura_v418) and their runtime block;
  (8) the hooks in main, in the seal and in the article;
  (9) the inherited selftest: the mechanism is the v417's, untouched; its data is re-pinned to the sealed complete run of the v417
      (selo_por_heranca_v418.py).
Every deliberate change in an inherited register is listed in the manifest (mudancas_de_proposito_em_registros_herdados).
The gate is not touched: the degree of the final proof reads the same register of nature and the same kernel term.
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
sys.path.insert(0, HERE)
import selo_por_heranca_v418 as H  # noqa: E402  (the re-pin of the inherited selftest and the routines of the audit closure)

V417 = os.path.join(os.path.dirname(HERE), "v417")
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
SB = r"C:\t\k418\final"
OUT = r"C:\t\k418\candidato"
DRY = "--seco" in sys.argv
sha = lambda b: hashlib.sha256(b).hexdigest()
rd = lambda p: open(p, "rb").read()
js = lambda p: json.loads(rd(p))
last = lambda pat: max(glob.glob(os.path.join(HERE, pat)))
FORBIDDEN = re.compile(r"(?<!NOT_)(?<!UN)CONF" + r"IRMED|(?<!AP)PRO" + r"VED_BY|TGL_PRO" + r"VED")
HISTORY = re.compile(r"operador (?:disse|pediu|mandou|corrigiu|fechou|leu)|gerência|gerencia c1|candidata R\d|revisão de terceiro|\bD4\d\d\.\d|Kimi|Codex|\bPR \d|oficina", re.I)
PEDRAS_P = os.path.join(HERE, "PEDRAS_PRS_v418.json")

P18 = js(PEDRAS_P)
NAMES18 = [s["modulo"] for s in P18["pedras"]]
NEW = [s["rel"] for s in P18["pedras"]]
assert NEW == ["TGLExt/%s.lean" % n.replace(".", "/") for n in NAMES18] and len(set(NEW)) == len(NEW)
assert not P18.get("terceiros"), "the v418 brings no third-party file"
MAN17 = js(os.path.join(V417, "CANDIDATO_v417.json"))
RAW = rd(os.path.join(NOS, "um.py"))
SEAL_P = os.path.join(NOS, "um_absoluto_selo.json")
SEAL0 = js(SEAL_P)
assert SEAL0["um_version"] == "v417" and sha(RAW) == SEAL0["sha256"]["um.py"] == MAN17["sha256"], \
    "the base is not the sealed v417 of Nós (the candidate of the v417 manifest)"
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
DELIBERATE = []      # every deliberate change in an inherited register or in inherited data: what, from, to, why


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


PP = lambda v: pprint.pformat(v, width=160, sort_dicts=False)

# ---------------- (0) the audit closure of the base: kept byte for byte (asserted again on the final text)
_L0 = H.linhas_de(R0)
_I0 = H.indice_dos_defs(_L0)
_RUN = H.registro_da_rodada_da_base(sha(RAW))
HBASE, AUDIT_FUNCS = H.constantes(R0, SEAL_P, _RUN["rodada_id"])
assert HBASE["um_py_sha256"] == sha(RAW) and HBASE["seal_sha256"] == sha(rd(SEAL_P))
assert (SEAL0.get("rite_checkpoints") or {}).get("switch_on") is False and (SEAL0.get("rite_checkpoints") or {}).get("reused") == 0, "the base seal is not of a complete run"
HBASE_VELHO, _ = H.lidas_da_base(T0)

# ---------------- (1) the kernel
_BLD_P = last(os.path.join("kernel", "RECIBO_KERNEL_CANDIDATO_v418_*.json"))
_AUD_P = last(os.path.join("kernel", "RECIBO_AUDIT_CANDIDATO_v418_*.json"))
# the build and the audit must be of the same sandbox pass (the same stamp), never the newest of each taken apart
assert os.path.basename(_AUD_P) == os.path.basename(_BLD_P).replace("RECIBO_KERNEL_", "RECIBO_AUDIT_"), \
    ("the newest build and audit receipts are of different passes", _BLD_P, _AUD_P)
BLD, AUD = js(_BLD_P), js(_AUD_P)
assert BLD["rc"] == 0 and AUD["rc"] == 0 and not AUD["perdidas"] and not AUD["fora_do_trio"] and AUD["sorryAx_no_log"] == 0
assert AUD.get("nao_lidas") == [], ("the audit receipt does not classify every new declaration", (AUD.get("nao_lidas") or [])[:5])
assert [r["modulo"] for r in BLD["pedras"]] == NAMES18 and all(r["sha256"] == s["sha256_limpa"] for r, s in zip(BLD["pedras"], P18["pedras"])), \
    "the sandbox build is not of the house modules of PEDRAS_PRS_v418.json"
assert [r["rel"] for r in BLD["arquivos_novos"]] == NEW and BLD["n_terceiros"] == 0 and AUD["novas_de_terceiros"] == 0
assert BLD["pedras_v418_sha256"] == sha(rd(PEDRAS_P)), "PEDRAS_PRS_v418.json changed after the sandbox build"
d = top("_EMBEDDED_KERNEL_FILES").value
EMB0 = ast.literal_eval(d)
assert len(EMB0) == MAN17["entradas_do_hash"] == len(KF0["formal_files_sha256"])
assert {r: sha(t.encode("utf-8")) for r, t in EMB0.items()} == KF0["formal_files_sha256"], "the embedded kernel is not the one the sealed run hashed"
KSPAN = {ast.literal_eval(k): span(v) for k, v in zip(d.keys, d.values)}
EMB = dict(EMB0)
for rel in ["TGLExt.lean"] + NEW:
    EMB[rel] = rd(os.path.join(SB, *rel.split("/"))).decode("utf-8")
PIN_NEW = {s["rel"]: s["sha256_limpa"] for s in P18["pedras"]}
for rel in NEW:
    assert rel not in EMB0, "a file of the v418 is already in the sealed kernel: " + rel
    assert sha(EMB[rel].encode("utf-8")) == PIN_NEW[rel], "the sandbox file is not the pinned kernel form: " + rel
for rel, txt in EMB0.items():
    if rel != "TGLExt.lean":
        assert rd(os.path.join(SB, *rel.split("/"))).decode("utf-8") == txt, "sandbox differs from the embedded base: " + rel
assert EMB["TGLExt.lean"].startswith(EMB0["TGLExt.lean"].rstrip("\n")), "the new root does not extend the v417 root"
edit(*KSPAN["TGLExt.lean"], repr(EMB["TGLExt.lean"]), "kernel:TGLExt.lean")
_, db = span(d)
assert T0[db - 2:db] == "\n}"
edit(db - 1, db - 1, "".join("    %r: %r,\n" % (r, EMB[r]) for r in NEW), "kernel:v418")
FORMAL_MAP = {r: sha(t.encode("utf-8")) for r, t in EMB.items()}
h = hashlib.sha256()
for r in sorted(FORMAL_MAP):
    h.update(r.encode("utf-8"))
    h.update(FORMAL_MAP[r].encode("utf-8"))
FORMAL = h.hexdigest()
assert FORMAL == BLD["hash_formal_previsto"] and len(EMB) == BLD["entradas_do_hash"] == len(EMB0) + len(NEW)
FORMAL17 = KF0["formal_source_hash"]
assert FORMAL17 == MAN17["hash_formal_previsto"]
# the materialised files the inherited selftest depends on are the base's, in this kernel too
for rel, pin in HBASE["materialised_sha256"].items():
    assert FORMAL_MAP[rel] == pin, ("an audit file of the base changed in this kernel", rel)

# ---------------- (2) flags, ladder, ledger, version
F = js(os.path.join(HERE, "kernel", "FLAGS_v418.json"))
assert all(F["checagens"].values()), F["checagens"]
assert F["log_sha256"] == AUD["log_sha256"], "FLAGS_v418.json is not of the audit log of this sandbox pass"
E0, E1 = F["escada"]
assert E0 == MAN17["escada"][1] == CORE0["external_ladder"]["n_theorems_expected"]
FL = [(k, n) for k, n, _, _ in F["flags"]]
assert E1 == E0 + len(FL)
_T3ROOT = ast.literal_eval(top("_V417_THIRD_PARTY_ROOT").value)
assert all(m.startswith("TGLExt.") and not m.startswith(_T3ROOT) for _, _, m, _ in F["flags"]), "a flag points into the third-party library"
assert F["de_terceiros"] == AUD["novas_de_terceiros"] == 0
fv = top("_LEAN_THEOREM_FLAGS").value
FLAGS0 = ast.literal_eval(fv)
_, fb = span(fv)
assert T0[fb - 2:fb] == "\n}" and not ({k for k, _ in FL} & set(FLAGS0))
assert not ({n for _, n in FL} & set(FLAGS0.values())), "a v418 flag points to a declaration that already has a flag"
edit(fb - 1, fb - 1, "    # v418: os %d modulos novos da casa em TGLExt/ (%d bandeiras, so' declaracao nomeada)\n" % (len(NEW), len(FL))
     + "".join('    "%s": "%s",\n' % kn for kn in FL), "flags")
lad = [n for n in top("prove_external_ladder").body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "ext_flags"]
assert len(lad) == 1 and len(ast.literal_eval(lad[0].value)) == E0
p = LS[lad[0].value.end_lineno - 1]
assert T0[p:span(lad[0].value)[1]].strip() == "]"
edit(p, p, "        # v418: os %d modulos novos da casa\n" % len(NEW) + "".join('        "%s",\n' % k for k, _ in FL), "ladder")
sv = top("_ESQUELETO_STONES").value
p = LS[sv.end_lineno - 1]
assert T0[p:span(sv)[1]].strip() == "]"
edit(p, p, "    # v418: os %d modulos novos da casa\n" % len(NEW)
     + "".join('    ("v418", "%s", "%s", None, None),\n' % (n.replace("_", "\\\\_"), r) for n, r in zip(NAMES18, NEW)), "ledger")   # the shown name goes into a LaTeX table
m = anchor(r'^UM_VERSION = "v417"   # ([^\n]*)\n', "version")
edit(m.start(), m.end(), ('UM_VERSION = "v418"   # v418: %d modulos novos da casa em TGLExt/ (%d bandeiras, a escada %d -> %d) e os registros; %s\n'
                          % (len(NEW), len(FL), E0, E1, m.group(1))), "version")

# ---------------- (3) what inherited registers read as data
n_lad = 0
for mm in re.finditer(r"'expected_ladder': %d(?!\d)" % E0, T0):
    edit(mm.start(), mm.end(), "'expected_ladder': %d" % E1, "expected_ladder")
    n_lad += 1
assert n_lad == MAN17["expected_ladder_literais"], ("expected_ladder literals", n_lad, MAN17["expected_ladder_literais"])
a, b = span(top("_V411_H0DN_CONTRACT").value)
mm = list(re.finditer(r"'escada': %d(?!\d)" % E0, T0[a:b]))
assert len(mm) == 1
edit(a + mm[0].start(), a + mm[0].end(), "'escada': %d" % E1, "h0dn_ladder")
ROOT0 = sha(EMB0["TGLExt.lean"].encode("utf-8"))
assert T0.count(ROOT0) == 1
p = T0.index(ROOT0)
edit(p, p + 64, FORMAL_MAP["TGLExt.lean"], "root_pin")
DELIBERATE.append({"o_que": "os literais 'expected_ladder' dos registros herdados (%d), a escada do contrato H0DN e o pino da raiz TGLExt.lean" % n_lad,
                   "de": [E0, ROOT0[:16]], "para": [E1, FORMAL_MAP["TGLExt.lean"][:16]], "porque": "a escada e a raiz crescem com os módulos desta versão"})

# the two inputs the house emits again at every sealed run (the canonical form beside the program, read before it is emitted again,
# and the pillar result in Nós) are pinned to the bytes of the sealed base: the ones the v417 seal pins, read from the seal and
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
    DELIBERATE.append({"o_que": "_V414_INPUTS: as duas entradas que a casa reemite a cada rodada selada", "de": {k: v["de"][1][:16] for k, v in repinned.items()},
                       "para": {k: v["para"][1][:16] for k, v in repinned.items()}, "porque": "passam a ser os bytes que o selo da v417 pina"})

# ---------------- (4) the exact pins of the inherited registers that grow with the kernel
sa, sb, SP14 = literal_block("_V414_SPECS")
seen = set()
U3 = None
for s in SP14:
    if s["nome"] != "arquivo_unico_v414":
        continue
    SUF14 = s["veredito_sufixo"]
    for c in s["checks"]:
        if c["id"] == "u1":
            assert c["op"] == "tamanho_igual" and c["valor"] == len(EMB0)
            c["valor"] = len(EMB)          # «exatamente as embutidas»: still true, with this kernel
            seen.add("u1")
        elif c["id"] == "u2":
            assert c["op"] == "igual" and c["valor"] == FORMAL17
            c["valor"] = FORMAL            # «o previsto do embutido»: still true, with this kernel
            seen.add("u2")
        elif c["id"] == "u3":
            U3 = c["valor"]
assert seen == {"u1", "u2"} and U3 == ["COMPUTE", "REUSE"], (seen, U3)
edit(sa, sb, PP(SP14), "v414_pins")
DELIBERATE.append({"o_que": "arquivo_unico_v414: u1 (número de fontes embutidas) e u2 (hash formal previsto)", "de": [len(EMB0), FORMAL17[:16]],
                   "para": [len(EMB), FORMAL[:16]], "porque": "o registro diz «exatamente as embutidas»: repino ao kernel desta versão"})
sa, sb, SP17 = literal_block("_V417_SPECS")
seen = set()
for s in SP17:
    for c in s["checks"]:
        if s["nome"] == "kh_n1_cobertura_v417" and c["id"] in ("k2", "k3", "k6"):
            assert c["op"] == {"k2": "igual", "k3": "igual", "k6": "tamanho_igual"}[c["id"]]
            assert c["valor"] == {"k2": MAN17["cobertura"]["decl"], "k3": MAN17["cobertura"]["thm"], "k6": MAN17["cobertura"]["decl"]}[c["id"]]
            c["op"] = {"k2": "maior_igual", "k3": "maior_igual", "k6": "tamanho_maior_igual"}[c["id"]]
            c["descricao"] = {"k2": "constantes cobertas nao sao menos que as do sandbox da v417",
                              "k3": "teoremas cobertos nao sao menos que os do sandbox da v417",
                              "k6": "o relatorio de axiomas nao tem menos entradas que as constantes do sandbox da v417"}[c["id"]]
            seen.add(c["id"])
assert seen == {"k2", "k3", "k6"}, seen
edit(sa, sb, PP(SP17), "v417_pins")
DELIBERATE.append({"o_que": "kh_n1_cobertura_v417: k2, k3 e k6", "de": "igual / igual / tamanho_igual", "para": "maior_igual / maior_igual / tamanho_maior_igual",
                   "porque": "a cobertura cresce com os módulos desta versão; o registro da v417 passa a dizer «não menos que»"})

# ---------------- (5) the inclusion of the sealed base by path: the data gains the paths of the v418; the function is not touched
ba, bb, B16 = literal_block("_V416_BASE")
assert not (set(B16["added"]) & set(NEW)) and B16["n"] + len(B16["added"]) == len(EMB0)
BASE18 = {"n": B16["n"], "paths_sha256": B16["paths_sha256"], "added": list(B16["added"]) + NEW}
left = sorted(set(EMB) - set(BASE18["added"]))
assert len(left) == BASE18["n"] and sha("\n".join(left).encode("utf-8")) == BASE18["paths_sha256"], "the pinned base is not included"
edit(ba, bb, PP(BASE18), "base_included_data")

# ---------------- (6) the v418 article section and the P = nP section, from the pages; the sentences the kernel of this version makes false
PAGE = {"pt": os.path.join(HERE, "o_que_fica_claro_v418", "O_QUE_FICA_CLARO_v418.md"),
        "en": os.path.join(HERE, "o_que_fica_claro_v418", "O_QUE_FICA_CLARO_v418_en.md")}
from pagina_tex_v418 import to_tex, problemas as _page_problems  # noqa: E402  (the one converter: the same the checker of the page uses)

for _lg, _p in PAGE.items():
    _pp = _page_problems(rd(_p).decode("utf-8").replace("\r\n", "\n"), True, _lg)
    assert not _pp, ("the page does not pass the gate of form", _lg, _pp[:5])
SECAO, TITLE = {}, {}
for lg in ("pt", "en"):
    SECAO[lg], TITLE[lg] = to_tex(rd(PAGE[lg]).decode("utf-8").replace("\r\n", "\n"))
assert TITLE == {"pt": "O que fica claro na v418", "en": "What becomes clear in v418"}, TITLE
NON_LATIN = sorted({c for c in "".join(SECAO["pt"] + SECAO["en"]) if ord(c) > 0x17F and c not in "–—’“”"})
assert not NON_LATIN, ("symbol without LaTeX form", NON_LATIN)
assert not any(re.search(r"\{[A-Z][A-Z_0-9]*\}", rd(p_).decode("utf-8")) for p_ in PAGE.values()), "a placeholder of the page was left unfilled"
# the article's own section on P = nP, from its page: the data the v415 functions read, replaced in place
PNP_PAGE = {"pt": os.path.join(HERE, "o_que_fica_claro_v418", "P_IGUAL_NP_v418.md"),
            "en": os.path.join(HERE, "o_que_fica_claro_v418", "P_IGUAL_NP_v418_en.md")}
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
# the block that stood under the title lands right after the section on P = nP: its landmark is the first section after it
inside("_v415_topo_ao_corpo", '"\\\\section*{O que fica claro na v417}"', '"\\\\section*{O que fica claro na v418}"', "topo_pt")
inside("_v415_topo_ao_corpo", '"\\\\section*{What becomes clear in v417}"', '"\\\\section*{What becomes clear in v418}"', "topo_en")
# the sentences of the inherited article that the kernel of this version makes false: TROCAS_DO_ARTIGO_v418.json, one row per sentence
# (the top-level name that holds it, the old text, the new text, why, and the kernel declarations that sustain the new sentence). Each
# sustaining declaration must be of the sealed base's axiom report or carry a flag of this version, or no candidate is generated.
ART_P = os.path.join(HERE, "TROCAS_DO_ARTIGO_v418.json")
ART = js(ART_P)["trocas"] if os.path.isfile(ART_P) else []
_decl_ok = set(KF0["axiom_report"]) | {n for _, n in FL}
ART_NOMES = set()
for _i, _t in enumerate(ART):
    assert _t["velho"] != _t["novo"] and _t["porque"] and _t["sustenta"], ("an article change without reason or sustaining term", _i)
    assert all(n in _decl_ok for n in _t["sustenta"]), ("a sustaining declaration is not of this kernel", _i, [n for n in _t["sustenta"] if n not in _decl_ok])
    inside(_t["onde"], _t["velho"], _t["novo"], "artigo_%d" % _i, _t.get("vezes", 1))
    ART_NOMES.add(_t["onde"])
    DELIBERATE.append({"o_que": "frase do artigo herdado, em %s" % _t["onde"], "de": _t["velho"][:160], "para": _t["novo"][:160], "porque": _t["porque"],
                       "sustenta": _t["sustenta"]})

# ---------------- (7) the registers of v418
alog = rd(AUD["log"])
assert sha(alog) == AUD["log_sha256"]
KH = {"versao": "v418", "duracao_audit_s": AUD["segundos"], "sorryAx_no_log_do_audit": alog.count(b"sorryAx"),
      "novas_no_trio": not AUD["fora_do_trio"], "decl": AUD["cobertura"]["decl"], "thm": AUD["cobertura"]["thm"],
      "novas": AUD["novas"], "novas_da_casa": AUD["novas_da_casa"], "novas_de_terceiros": AUD["novas_de_terceiros"],
      "perdidas": AUD["perdidas"], "n_bandeiras": len(FL), "log_sha256": sha(alog)}
KH_B = (json.dumps(KH, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
KH_P = os.path.join(HERE, "kernel", "KH_N1_v418.json")
FONTES = {"kh_n1_v418": {"arquivo": KH_P, "bytes": len(KH_B), "sha256": sha(KH_B),
                         "papel": "a medida do Audit do sandbox desta versao (o recibo KH_N1), lida por sha256 [REAL: sha256]"}}
GATE4 = CORE0["qg_closure"]["gate"]["verdict_four_degrees"]
assert GATE4 == SEAL0["qg_closure_verdict_four_degrees"] == (CORE0.get("final_proof_v415") or {}).get("verdict_four_degrees")
# the registers run before the degree of the final proof, when the gate still reads the four degrees: the same value the v417 registers pin
assert all(c["valor"] == GATE4 for s in SP17 for c in s["checks"] if c["id"] == "h1")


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
        check("h7", "a guarda de frases herdada sobre o corpo deste registro: zero violacao", ["guarda_frases_v418", name, "n_violacoes"], "igual", 0),
        check("h8", "a guarda examinou mais de zero unidades", ["guarda_frases_v418", name, "n_unidades_examinadas"], "maior_igual", 1),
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
TX = js(os.path.join(HERE, "o_que_fica_claro_v418", "TEXTO_DO_REGISTRO_v418.json"))      # the register's own lines, written with the page (statements only)
DIZ = ["[REAL] " + x for n_ in TX["secoes_diz"] for x in bullets(n_)]
# every house module of the version is named in what the register says
_falta = [n for n in NAMES18 if not any(re.search(r"(?<![A-Za-z0-9_.])%s(?![A-Za-z0-9_])" % re.escape(n), x) for x in DIZ)]
assert not _falta, ("house modules the register does not name", _falta)
# fail-closed on the page's own claim: if the kernel form of a house module states the frontier or the classical equality without a
# hypothesis, the page (which says they have no term) must be rewritten before any candidate is generated
SEM_TERMO = re.compile(r"(?:theorem|lemma|def|instance|abbrev)\s+\S+\s*:\s*(?:(?:[A-Za-z0-9_]+\.)*AFronteira|(?:[A-Za-z0-9_]+\.)*PIgualNPClassico|"
                       r"Nonempty\s+\(?(?:[A-Za-z0-9_]+\.)*FixedUnitReader\)?|EmP\s+codificaFormula\s+SATcru)\s*:=")
com_termo = [s["modulo"] for s in P18["pedras"] if SEM_TERMO.search(re.sub(r"\s+", " ", EMB[s["rel"]]))]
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
assert not re.search(r"(?m)^Leitura \[(?!INPUT/ONTO\]: )", PT_MD), "a reading line of the page is not marked [INPUT/ONTO]"

COV = AUD["cobertura"]
assert COV["decl"] >= MAN17["cobertura"]["decl"] and COV["thm"] >= MAN17["cobertura"]["thm"] and AUD["relatorio_v417"] == MAN17["cobertura"]["decl"]
assert COV["decl"] == AUD["relatorio_v417"] + AUD["novas"] and AUD["nomes_com_espaco"] == 0, "the audit names do not add up"
SPECS = [
    spec("pedras_v418", "TGL_STONES_V418", TX["veredito_sufixo"], TX["estatuto"] % len(NEW), DIZ,
         TX["limites"], TX["nao_diz"], [], [k for k, _ in FL], [n for _, n in FL],
         extras={"n_modulos": len(NEW), "n_bandeiras": len(FL), "modulos": NAMES18}, leituras=LEITURAS),
    spec("kh_n1_cobertura_v418", "TGL_AXIOM_COVERAGE_V418",
         "EVERY_DECLARATION_IN_THE_TRIO__NOTHING_OF_THE_BASE_LOST__GATE_UNMOVED",
         "[REAL — o relatório de axiomas do kernel deste rito e a medida do Audit do sandbox]",
         ["[REAL] toda declaração do kernel desta versão está no relatório de axiomas, só com os três axiomas"],
         ["[REAL] validade no kernel não é creditação; esta cobertura não move o gate (quem o move é o degrau da prova final)",
          "[REAL] as contagens da cobertura incluem as declarações da biblioteca de terceiros que a base traz; a escada da casa não as conta"], [],
         [check("k1", "a cobertura do kernel do rito passou", ["axiom_coverage_v392", "ok"], "verdadeiro", None, "kf"),
          check("k2", "constantes cobertas == as do sandbox desta versao", ["axiom_coverage_v392", "decl"], "igual", COV["decl"], "kf"),
          check("k3", "teoremas cobertos == os do sandbox desta versao", ["axiom_coverage_v392", "thm"], "igual", COV["thm"], "kf"),
          check("k4", "nenhuma constante fora do trio", ["axiom_coverage_v392", "fora_do_trio"], "igual", 0, "kf"),
          check("k5", "nenhum nome que o leitor nao leia", ["axiom_coverage_v392", "nao_lidas_pelo_regex"], "igual", 0, "kf"),
          check("k6", "uma entrada por constante coberta", ["axiom_report"], "tamanho_igual", COV["decl"], "kf"),
          check("k7", "a contagem coberta nao e' menor que a da v417", ["axiom_coverage_v392", "decl"], "maior_igual", AUD["relatorio_v417"], "kf"),
          check("k9", "sorryAx ausente do log do Audit do sandbox", ["sorryAx_no_log_do_audit"], "igual", 0, "fonte:kh_n1_v418"),
          check("k10", "as entradas novas estao no trio", ["novas_no_trio"], "verdadeiro", None, "fonte:kh_n1_v418"),
          check("k11", "as fontes da base selada estao todas, por caminho", ["formal_base_paths_included"], "verdadeiro", None, "kf"),
          check("k12", "os fontes em disco eram os embutidos, byte a byte, antes do build", ["embedded_on_disk_before_build", "all_same"], "verdadeiro", None, "kf"),
          check("k13", "nenhuma declaracao da v417 perdida, por nome, na medida do Audit do sandbox", ["perdidas"], "igual", 0, "fonte:kh_n1_v418")],
         fontes=["kh_n1_v418"], extras={"novas": AUD["novas"], "novas_da_casa": AUD["novas_da_casa"], "n_bandeiras": len(FL)}),
]
NAMES = [s["nome"] for s in SPECS]
for s in SPECS:
    assert len({c["id"] for c in s["checks"]}) == len(s["checks"]), s["nome"]
    assert not FORBIDDEN.search(s["veredito_prefixo"] + s["veredito_sufixo"]), s["nome"]

CODE = '''def _v418_secao_tex(lang_):
    """v418 -- the article section, checked by the phrase guard before it is emitted (violation = visible failure)."""
    t_ = _v417_travessia("artigo:" + lang_, list(_V418_SECAO[lang_]), "tex")
    if not t_["ok"]:
        raise ValueError("the inherited phrase guard refuses the v418 article section (%s): %r" % (lang_, t_["violacoes"][:3]))
    return list(_V418_SECAO[lang_])


def _v418_rodar_specs(core_):
    """v418 -- runs the registers by specification (engine of v392), each one first through the inherited phrase guard."""
    gv_ = {}
    for s_ in _V418_SPECS:
        try:
            t_ = _v417_travessia("registro:" + s_["nome"], {"corpo": {k_: s_.get(k_) for k_ in ("erratas", "limites", "diz", "nao_diz", "leituras_do_operador", "extras")},
                                                           "veredito": s_["veredito_prefixo"] + "__" + s_["veredito_sufixo"]})
            gv_[s_["nome"]] = {"n_unidades_examinadas": t_["n_unidades"], "n_violacoes": len(t_["violacoes"])}
        except Exception as e_:   # noqa: BLE001
            gv_[s_["nome"]] = {"n_unidades_examinadas": 0, "n_violacoes": -1, "erro": repr(e_)[:200]}
    core_["guarda_frases_v418"] = gv_
    for s_ in _V418_SPECS:
        try:
            core_[s_["nome"]] = _v392_registro(s_, core_)
        except Exception as e_:   # noqa: BLE001
            core_[s_["nome"]] = {"verdict": "%s__NOT_RECORDED_THIS_RUN__RUNTIME_ERROR" % s_["veredito_prefixo"],
                                 "all_verified": False, "error": repr(e_)[:400], "does_not_gate_core": True}
    return [s_["nome"] for s_ in _V418_SPECS]
'''
BLOCK = ("# ====================== v418 -- %d modulos novos da casa em TGLExt/ e os registros; o arquivo unico, as entradas, a biblioteca de terceiros e o\n"
         "# gate sao os da v417. A guarda de frases e' a herdada. Validade no kernel nao e' creditacao; o gate se move so' pelo degrau da prova final.\n"
         "# O dado _V416_BASE traz tambem os caminhos que a v418 acrescenta: a funcao que o le fica byte a byte.\n"
         % len(NEW)
         + CODE + "\n\n"
         + "_V418_SECAO = " + PP(SECAO) + "\n_V418_SPECS = " + PP(SPECS) + "\n_V418_NOMES_REGISTROS = " + repr(NAMES)
         + "\n_V418_FONTES = " + PP(FONTES) + "\n"
         + "_V392_FONTES.update(_V418_FONTES)\n\n\n")
ast.parse(BLOCK)
_novo_texto = BLOCK + PP(PNP_TEX) + PP(PNP_MD) + "".join(t_["novo"] for t_ in ART)
assert not FORBIDDEN.search(_novo_texto) and not HISTORY.search(_novo_texto) and not re.search(r"0[.,]0120313", _novo_texto), \
    (FORBIDDEN.findall(_novo_texto)[:3], HISTORY.findall(_novo_texto)[:3])
m = anchor(r"^# ====================== v417 -- [^\n]*\n", "runtime")
edit(m.start(), m.start(), BLOCK, "runtime_v418")

# ---------------- (8) main, seal, article
m = anchor(r'^        print\("   \[v417\] AVISO: os registros por spec da v417 nao rodaram: %r" % \(_e417,\)\)\n', "registers")
edit(m.end(), m.end(),
     "    try:   # v418: os registros por especificacao\n"
     "        _n418 = _v418_rodar_specs(core)\n"
     '        print("   [v418] registros por spec: %s | selados %d de %d" % (" | ".join("%s=%s" % (k_, "SELOU" if (core.get(k_) or {}).get("all_verified") is True else "NAO") '
     'for k_ in _n418), sum(1 for k_ in _n418 if (core.get(k_) or {}).get("all_verified") is True), len(_n418)))\n'
     "    except Exception as _e418:\n"
     '        print("   [v418] AVISO: os registros por spec da v418 nao rodaram: %r" % (_e418,))\n', "main_registers")
m = anchor(r'^            "registros_v417": \{n_: [^\n]*\n', "seal")
edit(m.end(), m.end(),
     '            "registros_v418": {n_: {k_: (core.get(n_) or {}).get(k_) for k_ in ("verdict", "all_verified")} for n_ in _V418_NOMES_REGISTROS},\n', "seal")
for lg in ("pt", "en"):
    m = anchor(r'^    # v417 -- a secao do artigo, da pagina publica\.\n    for _l417s in _v417_secao_tex\("%s"\):\n' % lg, "article")
    edit(m.start(), m.start(), "    # v418 -- a secao do artigo, da pagina publica.\n"
         '    for _l418s in _v418_secao_tex("%s"):\n        s.append(_l418s)\n' % lg, "article_" + lg)

# ---------------- (9) the inherited selftest: the mechanism of the v417, its data re-pinned to the sealed complete run of the v417
assert "_V418_" not in T0 and "_v418_" not in T0
for _a, _b, _novo in H.trocas(T0, HBASE, AUDIT_FUNCS):
    edit(_a, _b, _novo, "heranca_repino")
DELIBERATE.append({"o_que": "_V417_BASE e _V417_INHERITED (os dados do autoteste herdado)", "de": [HBASE_VELHO["version"], HBASE_VELHO["seal_sha256"][:16], H.OLD_INHERITED],
                   "para": [HBASE["version"], HBASE["seal_sha256"][:16], H.INHERITED],
                   "porque": "a base desta versão é a v417 selada por rodada completa; o mecanismo é o mesmo, a fonte da auditoria é a mesma"})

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
ALLOWED = {"_EMBEDDED_KERNEL_FILES", "_LEAN_THEOREM_FLAGS", "prove_external_ladder", "_ESQUELETO_STONES", "UM_VERSION", "_V414_SPECS", "_V417_SPECS",
           "_V416_BASE", "main", "build_pt", "build_en", "_V415_PNP", "_V415_PNP_MD", "_v415_topo_ao_corpo", "_V414_INPUTS", "_unified_main",
           "_V417_BASE", "_V417_INHERITED", "_V411_SPECS"} | ART_NOMES
changed = sorted(k for k in S0 if [norm(x) for x in S1.get(k, [])] != [norm(x) for x in S0[k]])
assert set(changed) <= ALLOWED, ("changed outside the declared list", sorted(set(changed) - ALLOWED))
# _V411_SPECS holds the pin of the root TGLExt.lean (the edit "root_pin" above, declared in DELIBERATE): the root grows with the modules
# of this version, so the pin moves; nothing else in it may move (the v417 generator allowed the name whole; here only the pin)
assert [norm(x).replace(ROOT0, FORMAL_MAP["TGLExt.lean"]) for x in S0["_V411_SPECS"]] == [norm(x) for x in S1["_V411_SPECS"]], \
    "_V411_SPECS changed beyond the pin of the root"
assert not (set(changed) & set(AUDIT_FUNCS)), ("a function of the audit closure changed", sorted(set(changed) & set(AUDIT_FUNCS)))
added = sorted(set(S1) - set(S0))
assert all(re.match(r"_v418_|_V418_", k) for k in added), ("new name outside v418", added)
assert not (set(S0) - set(S1)), ("a name of the base disappeared", sorted(set(S0) - set(S1)))
get = lambda k: ast.literal_eval(next(n for n in TREE.body if name_of(n) == k).value)
assert get("_EMBEDDED_KERNEL_FILES") == EMB
F1 = get("_LEAN_THEOREM_FLAGS")
assert all(F1[k] == v for k, v in FLAGS0.items()) and len(F1) == len(FLAGS0) + len(FL)
assert len(re.findall(r'(?m)^UM_VERSION[ \t]*=', T)) == 1 and len(re.findall(r"(?m)^SEALED_CODATA_ALPHA[ \t]*=", T)) == 1
assert get("_V415_PNP") == PNP_TEX and get("_V415_PNP_MD") == PNP_MD and get("_V416_BASE") == BASE18
assert get("_V417_BASE") == HBASE and get("_V417_INHERITED") == H.INHERITED and list(get("_V417_AUDIT_FUNCS")) == list(AUDIT_FUNCS)
assert get("_V418_SPECS") == SPECS and get("_V418_SECAO") == SECAO
# the audit closure of the candidate is the base's, by the same routine the program runs
_L1 = H.linhas_de(T)
_I1 = H.indice_dos_defs(_L1)
assert H.fecho(_L1, _I1) == AUDIT_FUNCS, "the closure of the kernel verification changed its members"
assert H.sha_do_fecho(_L1, _I1, AUDIT_FUNCS) == HBASE["audit_source_sha256"], "the audit closure is not the base's"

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
# the third-party index of the base still describes this kernel: the same files, none added
_T3 = get("_V417_THIRD_PARTY")
assert sorted(r for r in EMB if r.startswith(_lterc)) == sorted(r_[0] for r_ in _T3["files"]) and all(FORMAL_MAP[r_[0]] == r_[4] for r_ in _T3["files"])
pins.append(["biblioteca_de_terceiros_v417", "indice", "os arquivos de terceiros deste kernel sao os do indice da base", True])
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
REG17 = list(MAN17["registros"])
MAN = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "gerador_sha256": sha(rd(os.path.abspath(__file__))),
       "base_sha256": sha(RAW), "base_versao": SEAL0["um_version"], "sha256": sha(B), "bytes": len(B), "candidato": os.path.join(OUT, "um.py"),
       "hash_formal_previsto": FORMAL, "lake_manifest_sha256": sha(EMB["lake-manifest.json"].encode("utf-8")), "entradas_do_hash": len(EMB),
       "escada": [E0, E1], "n_bandeiras": len(FL), "cobertura": COV, "expected_ladder_literais": n_lad, "registros": REG17 + NAMES,
       "registros_v418": NAMES, "pedras": NAMES18, "n_terceiros": 0, "novas_de_terceiros": AUD["novas_de_terceiros"], "novas_da_casa": AUD["novas_da_casa"],
       "mudou_so": changed, "nomes_novos": added, "pinos_avaliados": len(pins),
       "literal_da_escada_velha_que_ficou": leftover, "paginas": {k: sha(rd(v)) for k, v in PAGE.items()},
       "n_remendos": len(EDITS), "remendos": sorted({e[3] for e in EDITS}),
       "gate_quatro_degraus": GATE4, "gate_esperado": GATE_ESPERADO, "gate_caminho_esperado": ((CORE0.get("final_proof_v415") or {}).get("evaluation") or {}).get("path"),
       "termos_computacionais_pinados": [list(t_) for t_ in TERMS],
       "paginas_p_igual_np": {k: sha(rd(v)) for k, v in PNP_PAGE.items()}, "p_igual_np_diferenca": PNP_DIF,
       "pedras_v418_sha256": sha(rd(PEDRAS_P)), "entradas_repinadas_na_base_selada": repinned,
       "recibos_do_sandbox": {"build": os.path.basename(_BLD_P), "audit": os.path.basename(_AUD_P)},
       "heranca_do_autoteste": {"estado_no_selo": H.INHERITED, "base": HBASE, "funcoes_da_auditoria": list(AUDIT_FUNCS),
                                "ambiente_da_rodada_curta": {"TGL_SELFTEST_INHERIT": "1", "TGL_BASE_SEAL": "<copia do selo da v417>"}},
       "arquivo_unico_v414": {"veredito_sufixo": SUF14, "u3": U3},
       "modulos_que_enunciam_a_fronteira_sem_hipotese": com_termo,
       "trocas_do_artigo": len(ART), "trocas_do_artigo_sha256": sha(rd(ART_P)) if os.path.isfile(ART_P) else None,
       "mudancas_de_proposito_em_registros_herdados": DELIBERATE,
       "fora_do_candidato": P18.get("fora_do_candidato") or {}, "imports_trocados": P18.get("imports_trocados") or {},
       "estatuto": "candidato v418; pagina proposta, sem a palavra do autor; nao instalado; nao rodado"}
if DRY:
    print(json.dumps(MAN, ensure_ascii=False, indent=1)[:6000])
    raise SystemExit(0)
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
os.makedirs(OUT, exist_ok=True)
for p, b in ((KH_P, KH_B), (os.path.join(OUT, "um.py"), B),
             (os.path.join(HERE, "CANDIDATO_v418.json"), (json.dumps(MAN, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))):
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
                                      "registros_v418", "mudou_so", "n_remendos", "trocas_do_artigo")}, ensure_ascii=False, indent=1))
