# -*- coding: utf-8 -*-
"""ensaio_a_seco_v414.py -- dry rehearsal of the v414 candidate in a test folder (never in Nós, never the long run).

1. openings: no One, argument, plan, re-reading, stage only in the integral run;
2. every register of v393..v414 as main() runs them, on the sealed core with the new kernel;
3. the article in both languages, through the program's own emission and compiler.
"""
import ast
import copy
import datetime
import glob
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import traceback

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
CAND = r"C:\t\k414c\candidato\um.py"
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
D = rf"C:\t\k414c\ensaio_{STAMP}"
os.makedirs(D)
UM = os.path.join(D, "um.py")
shutil.copyfile(CAND, UM)
for f in os.listdir(NOS):
    if re.fullmatch(r"fig_[a-z0-9_]+\.(pdf|png)", f):
        shutil.copyfile(os.path.join(NOS, f), os.path.join(D, f))
R = {"quando": STAMP, "candidato_sha256": hashlib.sha256(open(UM, "rb").read()).hexdigest(), "pasta": D, "aberturas": []}


def opening(name, stdin, args=(), env=None, want_rc=0, want=""):
    e = dict(os.environ, PYTHONIOENCODING="utf-8")
    for k in ("TGL_PLANO", "TGL_ETAPAS"):
        e.pop(k, None)
    e.update(env or {})
    try:
        p = subprocess.run([sys.executable, "-B", UM, *args], input=stdin, capture_output=True, cwd=D, env=e, timeout=420)
        out, rc = (p.stdout + p.stderr).decode("utf-8", "replace"), p.returncode
    except subprocess.TimeoutExpired:
        out, rc = "TIMEOUT", -1
    ok = rc == want_rc and want in out
    R["aberturas"].append({"caso": name, "ok": ok, "rc": rc, "fim": out[-900:]})
    print("OK  " if ok else "FALHA", "abertura", name, rc, "" if ok else out[-700:], flush=True)


opening("sem_o_um", b"0\n", want="EXECUTION_LOCKED_NOT_ONE")
opening("argumento_recusado", b"1\n", args=("--plano",), want="EXECUTION_LOCKED_ONLY_THE_ONE_ALLOWED")
opening("plano_sem_o_um", b"0\n", env={"TGL_PLANO": "1"}, want="EXECUTION_LOCKED_NOT_ONE")
opening("plano", b"1\n", env={"TGL_PLANO": "1"}, want="PLAN_READ_ONLY__NOTHING_COMPUTED__NO_SEAL_WRITTEN")
opening("etapa_desconhecida", b"1\n", env={"TGL_ETAPAS": "inexistente"}, want_rc=4, want="NO_SEAL__STAGE_UNKNOWN")
opening("ritos_sem_custodia_publicada", b"1\n", env={"TGL_ETAPAS": "cosmologia"}, want_rc=4, want="NO_SEAL__CUSTODIED_KEY_UNREADABLE")
opening("releitura_sem_custodia_publicada", b"1\n", env={"TGL_ETAPAS": "releitura"}, want_rc=4, want="NO_SEAL__CUSTODIED_KEY_UNREADABLE")
opening("releitura_sem_rede", b"1\n", env={"TGL_ETAPAS": "releitura", "TGL_NO_NETWORK": "1"}, want_rc=4, want="NO_SEAL__CUSTODIED_KEY_UNREADABLE")
R["nenhum_selo_gravado_nas_aberturas"] = not os.path.exists(os.path.join(D, "um_absoluto_selo.json")) and not os.path.exists(
    os.path.join(D, "releitura", "um_absoluto_selo.json"))

os.environ["TGL_NO_NETWORK"] = "1"
spec = importlib.util.spec_from_file_location("um_ensaio", UM)
M = importlib.util.module_from_spec(spec)
sys.modules["um_ensaio"] = M
spec.loader.exec_module(M)
print("modulo importado", M.UM_VERSION, flush=True)

for rel, txt in M._EMBEDDED_KERNEL_FILES.items():
    q = os.path.join(M.FORMAL_DIR, *rel.split("/"))
    os.makedirs(os.path.dirname(q), exist_ok=True)
    with open(q, "w", encoding="utf-8", newline="") as fh:
        fh.write(txt)
sealed = json.load(open(os.path.join(NOS, "um_absoluto.json"), encoding="utf-8"))
core = copy.deepcopy(sealed["core"])
was = {k: v.get("all_verified") for k, v in sealed["core"].items() if isinstance(v, dict) and "all_verified" in v}
kf = core["kernel_formalization"]
log = open(max(glob.glob(r"C:\t\k414c\audit_v414_*.log")), "rb").read().decode("utf-8", "replace")
ax = {}
for name, a in re.findall(r"'([^'\n]+(?:'[^ \n]*)?)' depends on axioms: \[([^\]]*)\]", log):
    ax[name] = [x.strip() for x in a.split(",") if x.strip()]
for name in re.findall(r"'([^'\n]+(?:'[^ \n]*)?)' does not depend on any axioms", log):
    ax[name] = []
kf["axiom_report"] = ax
for k, n in M._LEAN_THEOREM_FLAGS.items():
    if k.startswith("ext_") and "_414_" in k:
        kf[k] = n in ax
fm = {r: hashlib.sha256(t.encode("utf-8")).hexdigest() for r, t in M._EMBEDDED_KERNEL_FILES.items()}
kf["formal_files_sha256"] = fm
kf["formal_source_hash"] = M._v414_embedded_formal_hash(M._EMBEDDED_KERNEL_FILES)
cov = re.findall(r"TGL_AXIOM_COVERAGE_TOTAL decl=(\d+) thm=(\d+) fora_do_trio=(\d+)", log)[-1]
kf["axiom_coverage_v392"].update({"decl": int(cov[0]), "thm": int(cov[1]), "fora_do_trio": int(cov[2])})
try:
    core["external_ladder"] = M.prove_external_ladder(core.get("omega_I", 1.0), kf)
except Exception:
    R["erro_escada"] = traceback.format_exc()[-1500:]
lad = core["external_ladder"]
R["escada"] = [lad.get("n_theorems_clean"), lad.get("n_theorems_expected"), lad.get("all_verified")]
core.setdefault("quantum_pillar_v384", {})["mode"] = "COMPUTE"

src = open(UM, "rb").read().decode("utf-8").replace("\r\n", "\n")
lines = src.split("\n")
mains = [n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == "main"]
body = mains[-1].body
text = lambda n: "\n".join(lines[n.lineno - 1:n.end_lineno])
first = next(i for i, n in enumerate(body) if 'core["pedras_v392"] = pedras_v392(core)' in text(n))
last = next(i for i, n in enumerate(body) if "_v414_rodar_specs(core)" in text(n))
ns = vars(M)
ns["core"] = core
errors = []
for n in body[first:last + 1]:
    try:
        exec(compile(ast.Module(body=[n], type_ignores=[]), "main_window", "exec"), ns)
    except Exception as e:
        errors.append({"linha": n.lineno, "erro": repr(e)[:300]})
now = {k: v.get("all_verified") for k, v in core.items() if isinstance(v, dict) and "all_verified" in v}
R["instrucoes_do_main"] = last - first + 1
R["erros_do_main"] = errors
R["deixaram_de_selar"] = sorted(k for k, v in was.items() if v is True and now.get(k) is not True)
R["registros_v414"] = {k: {"all_verified": now.get(k), "falhas": (core.get(k) or {}).get("failures") or (core.get(k) or {}).get("falhas"),
                           "verdict": (core.get(k) or {}).get("verdict")} for k in M._V414_NOMES_REGISTROS}

_norm = lambda s: str(s).replace("18742", "18498")
R["vereditos_que_mudaram"] = sorted(k for k, v in sealed["core"].items() if isinstance(v, dict) and v.get("verdict") is not None
                                    and _norm((core.get(k) or {}).get("verdict")) != _norm(v.get("verdict")))
print("vereditos_que_mudaram", R["vereditos_que_mudaram"], flush=True)
R["artigo"] = {}
try:
    verdict = M.identity_verdict(core)
    verdict["result_hash"] = json.load(open(os.path.join(NOS, "um_absoluto_selo.json"), encoding="utf-8"))["result_hash"]   # placeholder of the rehearsal
    for lang in ("pt", "en"):
        try:
            tex = M.emit_article(core, verdict, str(core.get("cf4_path") or ""), lang)
            body_txt = open(tex, encoding="utf-8").read()
            ok = M.compile_pdf(os.path.splitext(os.path.basename(tex))[0])
            title = "O que fica claro na v414" if lang == "pt" else "What becomes clear in v414"
            R["artigo"][lang] = {"pdf": ok, "secao_v414": title in body_txt,
                                 "frases_retiradas_do_v413": len(re.findall(r"custo de produzir a leitura|cost of producing the reading", body_txt))}
        except Exception:
            R["artigo"][lang] = {"erro": traceback.format_exc()[-1500:]}
except Exception:
    R["artigo"]["erro"] = traceback.format_exc()[-1500:]

# the stage path, with a custody served from memory and the main path replaced by a stub (plumbing, never science)
_seal = {"result_hash": "a" * 64, "qg_closure_verdict": "G", "formal_source_hash": "f" * 64, "fail_closed_selftest": "X"}
_keep = {k: getattr(M, k) for k in ("_v414_reread", "_unified_main", "OUT", "verify_tgl_kernel_formalization")}
_cases = []
for label, made, want in (("ritos_mesma_identidade", "a" * 64, 0), ("ritos_identidade_quebrada", "b" * 64, 4)):
    _dir = os.path.join(D, "etapas_" + label)
    os.makedirs(_dir)
    saw = {}

    def fake_reread(me, emb, ver, fetch, made=made):
        for n in M._V414_CUSTODY_FILES:
            fetch("k", n)
        return {"accepted": True, "key": "k", "reasons": [], "seal_sha256": "s", "result_hash": "a" * 64, "verdict": "OK"}

    def fake_main(made=made):
        saw["kernel_relido"] = M.verify_tgl_kernel_formalization() == {"x": 1}
        saw["um_repassado"] = M.input("") == "1"
        with open(os.path.join(M.OUT, "um_absoluto_selo.json"), "w", encoding="utf-8") as fh:
            json.dump(dict(_seal, result_hash=made), fh)

    _fetch = M._v414_fetch
    M._v414_fetch = lambda k, n, timeout=0: json.dumps({"core": {"kernel_formalization": {"x": 1}}} if n == "um_absoluto.json" else _seal).encode("utf-8")
    M._v414_reread, M._unified_main, M.OUT = fake_reread, fake_main, _dir
    os.environ["TGL_ETAPAS"] = "particulas"
    req = M._v414_requested()
    rc = M._v414_stage_run(req, "1")
    os.environ.pop("TGL_ETAPAS")
    restored = M.OUT == _dir and M.verify_tgl_kernel_formalization is _keep["verify_tgl_kernel_formalization"] and not hasattr(M, "input")
    sealed_out = os.path.exists(os.path.join(_dir, "releitura", "um_absoluto_selo.json"))
    ok = rc == want and sealed_out is (want == 0) and all(saw.values()) and restored and req["run"] == ["nucleo", "cosmologia", "particulas", "consolidacao"]
    _cases.append({"caso": label, "ok": ok, "rc": rc, "executadas": req["run"], "viu": saw, "restaurado": restored, "selo_emitido": sealed_out})
    M._v414_fetch = _fetch
    for k, v in _keep.items():
        setattr(M, k, v)
R["etapas"] = _cases
print("etapas", _cases, flush=True)
R["passou"] = (all(c["ok"] for c in _cases) and all(a["ok"] for a in R["aberturas"]) and R["nenhum_selo_gravado_nas_aberturas"] and not errors and not R["deixaram_de_selar"]
               and all(v["all_verified"] is True for v in R["registros_v414"].values()) and R["escada"][2] is True
               and all(isinstance(v, dict) and v.get("pdf") is True and v.get("secao_v414") and not v.get("frases_retiradas_do_v413")
                       for v in R["artigo"].values()))
p = os.path.join(HERE, f"ENSAIO_A_SECO_v414_{STAMP}.json")
with open(p + ".tmp", "w", encoding="utf-8", newline="\n") as f:
    json.dump(R, f, ensure_ascii=False, indent=1, default=str)
os.replace(p + ".tmp", p)
print(json.dumps({k: R.get(k) for k in ("escada", "erro_escada", "instrucoes_do_main", "erros_do_main", "deixaram_de_selar",
                                        "registros_v414", "artigo", "passou")}, ensure_ascii=False, indent=1, default=str)[:7000])
print(p)
