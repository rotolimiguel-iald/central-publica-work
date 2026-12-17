# -*- coding: utf-8 -*-
"""ver_esquemas_v418.py -- (gerencia c1) read-only: the keys of the v417 chain files the v418 tools will mirror (PEDRAS, CANDIDATO, FLAGS,
the run record, the text of the register) beside the keys of PEDRAS_PRS_v418.json, and the anchors of the sealed v417 program the v418
generator needs (each one counted). Prints only names, counts and sha16; writes nothing.
usage: python -B -X utf8 ver_esquemas_v418.py"""
import ast
import glob
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
V417 = os.path.join(os.path.dirname(HERE), "v417")
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
rd = lambda p: open(p, "rb").read()
js = lambda p: json.loads(rd(p))
sha = lambda b: hashlib.sha256(b).hexdigest()


def chaves(nome, d, fundo=1):
    print("%s: %s" % (nome, ", ".join("%s%s" % (k, ("[%d]" % len(v)) if isinstance(v, (list, dict)) else "") for k, v in d.items())))
    if fundo:
        for k, v in d.items():
            if isinstance(v, list) and v and isinstance(v[0], dict):
                print("   %s[0]: %s" % (k, ", ".join(v[0].keys())))
            elif isinstance(v, dict) and v and all(isinstance(x, (str, int, float, bool, type(None))) for x in v.values()) and len(v) <= 12:
                print("   %s: %s" % (k, ", ".join(v.keys())))


chaves("PEDRAS_v417", js(os.path.join(V417, "PEDRAS_v417.json")))
chaves("PEDRAS_PRS_v418", js(os.path.join(HERE, "PEDRAS_PRS_v418.json")))
M17 = js(os.path.join(V417, "CANDIDATO_v417.json"))
chaves("CANDIDATO_v417", M17)
print("   escada %s | cobertura %s | expected_ladder_literais %s | registros %d | registros_v417 %s" % (
    M17["escada"], M17["cobertura"], M17["expected_ladder_literais"], len(M17["registros"]), M17["registros_v417"]))
chaves("FLAGS_v417", js(os.path.join(V417, "kernel", "FLAGS_v417.json")), 0)
chaves("TEXTO_DO_REGISTRO_v417", js(os.path.join(V417, "o_que_fica_claro_v417", "TEXTO_DO_REGISTRO_v417.json")), 0)
for p in glob.glob(os.path.join(V417, "RODADA_v417_*.json")):
    if re.fullmatch(r"RODADA_v417_[0-9a-f]{32}\.json", os.path.basename(p)):
        r = js(p)
        chaves(os.path.basename(p), r, 0)
        print("   candidato_sha16 %s | rc_final_do_lancador %s | rodada_id %s" % (str(r.get("candidato_sha256"))[:16], r.get("rc_final_do_lancador"), r.get("rodada_id")))

RAW = rd(os.path.join(NOS, "um.py"))
SEAL = js(os.path.join(NOS, "um_absoluto_selo.json"))
print("Nos: um.py sha16 %s | selo diz %s %s | candidato da v417 %s | selftest %s | rite_checkpoints %s" % (
    sha(RAW)[:16], SEAL["um_version"], SEAL["sha256"]["um.py"][:16], M17["sha256"][:16], SEAL.get("fail_closed_selftest"),
    {k: (SEAL.get("rite_checkpoints") or {}).get(k) for k in ("switch_on", "reused")}))
T = RAW.decode("utf-8").replace("\r\n", "\n")
TREE = ast.parse(T)
tops = {}
for n in TREE.body:
    nm = n.name if isinstance(n, (ast.FunctionDef, ast.ClassDef)) else (n.targets[0].id if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name) else None)
    if nm:
        tops.setdefault(nm, []).append(n)
print("nomes de topo com 417: %s" % ", ".join(sorted(k for k in tops if "417" in k)))
print("_V*_SPECS: %s" % ", ".join(sorted(k for k in tops if re.fullmatch(r"_V\d+_SPECS", k))))
ANC = {"bloco v417": r"^# ====================== v417 -- [^\n]*\n",
       "aviso registros v417": r'^        print\("   \[v417\] AVISO: os registros por spec da v417 nao rodaram: %r" % \(_e417,\)\)\n',
       "selo registros_v417": r'^            "registros_v417": \{n_: [^\n]*\n',
       "artigo pt": r'^    # v417 -- a secao do artigo, da pagina publica\.\n    for _l417s in _v417_secao_tex\("pt"\):\n',
       "artigo en": r'^    # v417 -- a secao do artigo, da pagina publica\.\n    for _l417s in _v417_secao_tex\("en"\):\n',
       "versao": r'^UM_VERSION = "v417"   # ([^\n]*)\n',
       "heranca base": r"^_V417_BASE = \{\n", "heranca herdado": r'^_V417_INHERITED = "FAIL_CLOSED_SELFTEST_INHERITED_FROM_SEALED_V416"\n',
       "topo pt": r'"\\\\section\*\{O que fica claro na v417\}"', "topo en": r'"\\\\section\*\{What becomes clear in v417\}"'}
for k, rx in ANC.items():
    print("ancora %-22s %d" % (k, len(re.findall(rx, T, re.M))))
E0 = M17["escada"][1]
print("literais 'expected_ladder': %d -> %d (o manifesto da v417 diz %s) | 'escada': %d -> %d" % (
    E0, len(re.findall(r"'expected_ladder': %d(?!\d)" % E0, T)), M17["expected_ladder_literais"], E0, len(re.findall(r"'escada': %d(?!\d)" % E0, T))))
for nm in ("_V417_SPECS", "_V416_SPECS", "_V414_SPECS"):
    try:
        sp = ast.literal_eval(tops[nm][0].value)
    except Exception as e:   # noqa: BLE001
        print(nm, "nao e' literal:", repr(e)[:80])
        continue
    for s in sp:
        ex = [(c["id"], c["op"], c.get("valor") if not isinstance(c.get("valor"), str) or len(c.get("valor")) < 20 else c.get("valor")[:16] + "…")
              for c in s["checks"] if c.get("onde") == "kf" and c["op"] in ("igual", "tamanho_igual")]
        print("   %s.%s: checks kf exatos %s" % (nm, s["nome"], ex))
for nm in ("_V416_BASE", "_V417_BASE", "_V414_INPUTS", "_V417_FONTES", "_V417_NOMES_REGISTROS", "_V417_AUDIT_FUNCS", "_V389_LEDGER_NO_GERADOR"):
    try:
        v = ast.literal_eval(tops[nm][0].value)
    except Exception as e:   # noqa: BLE001
        print(nm, "nao e' literal:", repr(e)[:80])
        continue
    if nm == "_V416_BASE":
        print("_V416_BASE: n %s | added %d" % (v["n"], len(v["added"])))
    elif nm == "_V417_BASE":
        print("_V417_BASE: %s" % {k: (x if not isinstance(x, (dict, str)) or len(str(x)) < 24 else str(x)[:16] + "…") for k, x in v.items()})
    elif nm == "_V414_INPUTS":
        print("_V414_INPUTS: %d entradas | papeis %s" % (len(v), sorted({r[3] for r in v})))
        for r in v:
            if r[3] in ("input_then_output", "reread"):
                print("      %s | %s | %s | %s" % (r[0][-60:], r[1], r[2][:16], r[3]))
    elif nm == "_V417_FONTES":
        for k, x in v.items():
            print("_V417_FONTES.%s: %s | %s B | %s" % (k, x["arquivo"], x["bytes"], x["sha256"][:16]))
    else:
        print("%s: %s" % (nm, (v if len(str(v)) < 300 else "%d itens" % len(v))))
