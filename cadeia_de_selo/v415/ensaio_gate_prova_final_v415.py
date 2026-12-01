# -*- coding: utf-8 -*-
"""c1, v415: rehearsal of the final-proof gate (gate_prova_final_v415.py) WITHOUT touching the candidate of the run in progress.
1. applies the three insertions to an in-memory copy of the current candidate and compiles it (nothing is written over the candidate);
2. the inserted texts carry no forbidden token and no conversation;
3. runs the step on deep copies of the sealed v413 core: as sealed (expected: the final degree reached by nature), and in negative
   scenarios (no H0DN register; the register not passed; the gate below the fourth degree);
4. runs the Lean probe of the computational path in the workshop (lean.exe with the workshop LEAN_PATH): the positive control passes,
   the negative control (the machine alone) and a `sorry` term are refused; with a `sorry` pinned as the term the flag reads False;
   the pinned term of the machine with the reader passes and is refused against the machine without the reader;
5. runs the step with the pinned term on the sealed core (nature and computation), without the H0DN register (computation only) and
   below the fourth degree (no move).
Writes ensaio_gate\\RESULTADO_ENSAIO_GATE_<stamp>.json. usage: python ensaio_gate_prova_final_v415.py"""
import copy
import datetime
import hashlib
import importlib.util
import json
import math
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
CAND = r"C:\t\k415\candidato\um.py"
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
SB = r"C:\t\k415\oficina_v415"
KER = r"C:\t\k414c\rodada_1_3091fd68\tgl_kernel"
LEAN = os.path.expanduser(r"~\.elan\toolchains\leanprover--lean4---v4.31.0\bin\lean.exe")
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
OUTD = os.path.join(HERE, "ensaio_gate", STAMP)
os.makedirs(OUTD, exist_ok=True)
sha = lambda b: hashlib.sha256(b).hexdigest()
FORBIDDEN = re.compile(r"(?<!NOT_)(?<!UN)CONF" + r"IRMED|(?<!AP)PRO" + r"VED_BY|TGL_PRO" + r"VED")
HISTORY = re.compile(r"operador (?:disse|pediu|mandou|corrigiu|fechou|leu)|gerência|gerencia c1|candidata R\d|revisão de terceiro|\bD4\d\d\.\d|Kimi|Codex", re.I)

spec = importlib.util.spec_from_file_location("gate_prova_final_v415", os.path.join(HERE, "gate_prova_final_v415.py"))
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
R = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "modulo_sha256": sha(open(os.path.join(HERE, "gate_prova_final_v415.py"), "rb").read())}

# ---- 1. the insertions on an in-memory copy of the candidate
raw = open(CAND, "rb").read()
R["candidato_sha256"] = sha(raw)
T0 = raw.decode("utf-8").replace("\r\n", "\n")
import ast
TREE0 = ast.parse(T0)
LS = [0] + [m.end() for m in re.finditer("\n", T0)]
EDITS = []


def pos(lineno, col):
    a = LS[lineno - 1]
    b = LS[lineno] if lineno < len(LS) else len(T0)
    return a + len(T0[a:b].encode("utf-8")[:col].decode("utf-8"))


def span(n):
    return pos(n.lineno, n.col_offset), pos(n.end_lineno, n.end_col_offset)


def top(name):
    c = [n for n in TREE0.body if isinstance(n, ast.FunctionDef) and n.name == name]
    assert len(c) == 1, (name, len(c))
    return c[0]


def anchor(rx, pid):
    m = list(re.finditer(rx, T0, re.M))
    assert len(m) == 1, ("anchor is not unique", pid, len(m))
    return m[0]


def edit(a, b, new, pid):
    EDITS.append((a, b, new, pid))


G.apply(T0, span, top, anchor, edit)
EDITS.sort(key=lambda e: (e[0], e[1]))
parts, cur = [], 0
for a, b, new, _ in EDITS:
    parts += [T0[cur:a], new]
    cur = b
T = "".join(parts + [T0[cur:]])
compile(T, "um.py", "exec")
TREE = ast.parse(T)
novos = sorted({n.name for n in TREE.body if isinstance(n, ast.FunctionDef)} - {n.name for n in TREE0.body if isinstance(n, ast.FunctionDef)})
R["insercoes"] = [p for _, _, _, p in EDITS]
R["funcoes_novas"] = novos
R["compila"] = True
ins = [new for _, _, new, _ in EDITS]
R["tokens_proibidos"] = [FORBIDDEN.findall(x)[:3] for x in ins if FORBIDDEN.search(x)]
R["historia"] = [HISTORY.findall(x)[:3] for x in ins if HISTORY.search(x)]
R["literal_de_beta"] = any(re.search(r"0[.,]0120313", x) for x in ins)
i_main = T.index("    try:   # v415: the final proof of the single gate")
R["passo_depois_dos_registros_v415_e_antes_das_figuras"] = bool(T.index("_n415 = _v415_rodar_specs(core)") < i_main < T.index("    _figs = emit_figures(core)\n"))

# ---- 3. the step on the sealed v413 core
NS = {"re": re, "math": math, "json": json, "os": os, "OUT": OUTD, "FORMAL_DIR": None,
      "_find_lake": lambda: None, "run_process_checked": None}
exec(compile(G.funcs(), "gate_funcs", "exec"), NS)
core0 = json.load(open(os.path.join(NOS, "um_absoluto.json"), "rb"))["core"]
seal0 = json.load(open(os.path.join(NOS, "um_absoluto_selo.json"), "rb"))


def cenario(nome, mut=None, rn=None):
    c = copy.deepcopy({k: core0.get(k) for k in ("qg_closure", "h0dn_bg1_v411", "kernel_formalization")})
    if mut:
        mut(c)
    flags0 = json.dumps([c["qg_closure"].get(k) for k in ("formal_flags", "physics_flags", "experiment_flags")], sort_keys=True)
    out = NS["_v415_final_proof"](c, rn)
    flags1 = json.dumps([c["qg_closure"].get(k) for k in ("formal_flags", "physics_flags", "experiment_flags")], sort_keys=True)
    return {"nome": nome, "verdict": out.get("verdict"), "all_verified": out.get("all_verified"), "gate": c["qg_closure"]["gate"].get("verdict"),
            "gate_quatro": c["qg_closure"]["gate"].get("verdict_four_degrees"), "natureza": (out.get("nature") or {}).get("flag"),
            "n_sigma": (out.get("nature") or {}).get("n_sigma"), "computacao": (out.get("computation") or {}).get("flag"),
            "razao_computacao": (out.get("computation") or {}).get("reason"), "flags_iguais": flags0 == flags1,
            "maquina_nua": (out.get("computation") or {}).get("bare_machine"),
            "checagens_falhas": [d for d, v in (out.get("checks") or []) if not v], "n_checagens": len(out.get("checks") or [])}


def sem_h0dn(c):
    c.pop("h0dn_bg1_v411")


def registro_nao_passou(c):
    c["h0dn_bg1_v411"]["all_verified"] = False


def gate_abaixo(c):
    c["qg_closure"]["gate"]["verdict"] = "TGL_QG_PHYSICAL_MODEL_CONSTRUCTED__EMPIRICAL_TEST_OPEN"


R["selo_v413_gate"] = seal0.get("qg_closure_verdict")
R["cenarios"] = [cenario("o core selado da v413, como esta"), cenario("sem o registro H0DN", sem_h0dn),
                 cenario("o registro H0DN nao passou", registro_nao_passou), cenario("o gate abaixo do quarto degrau", gate_abaixo)]
c2 = copy.deepcopy({k: core0.get(k) for k in ("qg_closure", "h0dn_bg1_v411", "kernel_formalization")})
NS["_v415_final_proof"](c2)
v1 = c2["qg_closure"]["gate"]["verdict"]
NS["_v415_final_proof"](c2)
R["idempotente"] = bool(c2["qg_closure"]["gate"]["verdict"] == v1 and c2["qg_closure"]["gate"]["verdict_four_degrees"] == R["selo_v413_gate"])

# ---- 4. the Lean probe in the workshop
libs = [os.path.join(SB, "build"), os.path.join(KER, ".lake", "build", "lib", "lean")]
pk = os.path.join(KER, ".lake", "packages")
libs += [os.path.join(pk, n, ".lake", "build", "lib", "lean") for n in sorted(os.listdir(pk))]
ENV = dict(os.environ, LEAN_PATH=os.pathsep.join(p for p in libs if os.path.isdir(p)))


def runner(path):
    r = subprocess.run([LEAN, path], cwd=os.path.join(SB, "src"), env=ENV, capture_output=True, timeout=1800)
    return {"returncode": r.returncode, "stdout": r.stdout.decode("utf-8", "replace"), "stderr": r.stderr.decode("utf-8", "replace"), "timeout": False}


pt = NS["_v415_probe_term"]
M = "TGLExt.AAlvoDoFechamentoComputacional"
TERMO = M + ".a_maquina_com_o_leitor_decide_SAT"
R["termos_pinados_no_modulo"] = [list(t) for t in G.COMPUTATIONAL_TERMS]
R["sonda_lean"] = {
    "controle_positivo": pt(None, M, M + ".codificaFormula_injetiva", "Function.Injective TGLExt.APonteAoTM2.codificaFormula", "control_positive", runner),
    "controle_negativo": pt(None, M, "TGLExt.SimTM2.verificacao_tm2_polinomial", NS["_V415_COMPUTATIONAL_TARGET"], "control_negative", runner),
    "termo_sorry": pt(None, M, "sorry", NS["_V415_COMPUTATIONAL_TARGET"], "term_sorry", runner),
    "termo_da_maquina_com_o_leitor": pt(None, M, TERMO, NS["_V415_COMPUTATIONAL_TARGET"], "term_reader", runner),
    "termo_contra_a_maquina_sem_o_leitor": pt(None, M, TERMO, NS["_V415_BARE_TARGET"], "term_bare", runner)}
TERMOS_REAIS = NS["_V415_COMPUTATIONAL_TERMS"]
NS["_V415_COMPUTATIONAL_TERMS"] = [(M, "sorry")]
cf = NS["_v415_computational_flag"]({"lake_build_ok": True}, runner)
R["bandeira_com_sorry_pinado"] = {"flag": cf["flag"], "reason": cf["reason"], "positivo": (cf["lean_controls"] or {}).get("positive_passes"),
                                   "negativo_recusado": (cf["lean_controls"] or {}).get("negative_refused")}
NS["_V415_COMPUTATIONAL_TERMS"] = TERMOS_REAIS
# the computation path with the pinned term, compiled in the workshop
R["cenarios_com_o_termo"] = [cenario("o core selado da v413, com o termo pinado", None, runner),
                             cenario("sem o registro H0DN, com o termo pinado", sem_h0dn, runner),
                             cenario("o gate abaixo do quarto degrau, com o termo pinado", gate_abaixo, runner)]
CT = R["cenarios_com_o_termo"]

esperado = {
    "compila": R["compila"], "sem_tokens_proibidos": not R["tokens_proibidos"], "sem_historia": not R["historia"], "sem_literal_de_beta": not R["literal_de_beta"],
    "funcoes_novas_com_prefixo": all(re.match(r"_v415_", n) for n in novos), "passo_no_lugar": R["passo_depois_dos_registros_v415_e_antes_das_figuras"],
    "v413_alcanca_pela_natureza": R["cenarios"][0]["gate"] == "TGL_QG_FINAL_PROOF__BY_NATURE__VALIDITY_NOT_CREDITATION" and R["cenarios"][0]["all_verified"] is True
                                  and R["cenarios"][0]["gate_quatro"] == R["selo_v413_gate"] and R["cenarios"][0]["n_sigma"] == 6 and R["cenarios"][0]["computacao"] is False,
    "sem_h0dn_nao_move": R["cenarios"][1]["gate"] == R["selo_v413_gate"] and R["cenarios"][1]["all_verified"] is True,
    "registro_que_nao_passou_nao_move": R["cenarios"][2]["gate"] == R["selo_v413_gate"] and R["cenarios"][2]["natureza"] is False,
    "abaixo_do_quarto_nao_move": R["cenarios"][3]["gate"] == "TGL_QG_PHYSICAL_MODEL_CONSTRUCTED__EMPIRICAL_TEST_OPEN",
    "as_18_bandeiras_iguais": all(c["flags_iguais"] for c in R["cenarios"]), "idempotente": R["idempotente"],
    "sonda_positiva_passa": R["sonda_lean"]["controle_positivo"]["passed"] is True,
    "sonda_negativa_recusada": R["sonda_lean"]["controle_negativo"]["passed"] is False and R["sonda_lean"]["controle_negativo"]["returncode"] != 0,
    "sorry_recusado": R["sonda_lean"]["termo_sorry"]["passed"] is False and "sorryAx" in (R["sonda_lean"]["termo_sorry"]["axioms"] or []),
    "sorry_pinado_nao_acende": R["bandeira_com_sorry_pinado"]["flag"] is False and R["bandeira_com_sorry_pinado"]["positivo"] is True
                               and R["bandeira_com_sorry_pinado"]["negativo_recusado"] is True,
    "o_termo_pinado_e_o_da_maquina_com_o_leitor": R["termos_pinados_no_modulo"] == [[M, TERMO]],
    "termo_da_maquina_com_o_leitor_passa": R["sonda_lean"]["termo_da_maquina_com_o_leitor"]["passed"] is True,
    "termo_recusado_contra_a_maquina_sem_o_leitor": R["sonda_lean"]["termo_contra_a_maquina_sem_o_leitor"]["passed"] is False
                                                    and R["sonda_lean"]["termo_contra_a_maquina_sem_o_leitor"]["returncode"] != 0,
    "natureza_e_computacao": CT[0]["gate"] == "TGL_QG_FINAL_PROOF__BY_NATURE_AND_COMPUTATION_WITH_THE_READER__VALIDITY_NOT_CREDITATION"
                             and CT[0]["all_verified"] is True and CT[0]["computacao"] is True and CT[0]["natureza"] is True
                             and CT[0]["gate_quatro"] == R["selo_v413_gate"],
    "so_a_computacao": CT[1]["gate"] == "TGL_QG_FINAL_PROOF__BY_COMPUTATION_WITH_THE_READER__VALIDITY_NOT_CREDITATION"
                       and CT[1]["all_verified"] is True and CT[1]["computacao"] is True,
    "abaixo_do_quarto_com_o_termo_nao_move": CT[2]["gate"] == "TGL_QG_PHYSICAL_MODEL_CONSTRUCTED__EMPIRICAL_TEST_OPEN" and CT[2]["all_verified"] is True,
    "a_maquina_sem_o_leitor_segue_aberta": all((c["maquina_nua"] or {}).get("status") == "OPEN" and (c["maquina_nua"] or {}).get("pinned_terms_refused") is True for c in CT),
    "as_18_bandeiras_iguais_com_o_termo": all(c["flags_iguais"] for c in CT)}
R["esperado"] = esperado
R["tudo_ok"] = all(esperado.values())
p = os.path.join(OUTD, "RESULTADO_ENSAIO_GATE_%s.json" % STAMP)
open(p, "w", encoding="utf-8").write(json.dumps(R, ensure_ascii=False, indent=1, default=str))
for k, v in esperado.items():
    print("%-40s %s" % (k, v))
for c in R["cenarios"] + R["cenarios_com_o_termo"]:
    print("cenario: %-38s verdict=%s gate=%s falhas=%s" % (c["nome"], c["verdict"], c["gate"], c["checagens_falhas"]))
print("TUDO_OK", R["tudo_ok"], "|", p)
