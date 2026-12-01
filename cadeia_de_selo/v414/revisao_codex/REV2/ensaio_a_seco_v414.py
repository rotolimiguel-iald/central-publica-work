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
CAND = r"C:\t\k414c\candidato_r2\um.py"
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
kf["formal_base_paths_included"] = M._v414_base_included(fm)
kf["embedded_on_disk_before_build"] = M._v414_embedded_on_disk()
# the 236 pinned inputs, really read, where the run will read them
_roots = (M.BASE, M.CACHE)
M.BASE, M.CACHE = r"C:\t\k414c\rodada", r"C:\t\k414c\rodada\cache"
core["external_inputs_before_v414"] = M._v414_inputs_before()
M.BASE, M.CACHE = _roots
R["entradas_antes"] = {k: core["external_inputs_before_v414"][k] for k in ("n", "all_same", "differs")}
print("entradas", R["entradas_antes"], flush=True)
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

# the seal path and the stage path, with the program's own functions; doubled: the long main, Lean and the GPU worker
_cases = []


def case(name, ok, **extra):
    _cases.append(dict({"caso": name, "ok": bool(ok)}, **extra))


_put = lambda p, o: open(p, "w", encoding="utf-8").write(json.dumps(o))
_keep = {k: getattr(M, k) for k in ("main", "selftest_fail_closed", "OUT", "_v414_fetch", "_v414_attempt")}
_rh, _gate, _formal = "a" * 64, "G", M._v414_embedded_formal_hash(M._EMBEDDED_KERNEL_FILES)
_core = {"qg_closure": {"gate": {"verdict": _gate}}, "kernel_formalization": {"formal_source_hash": _formal, "all_verified": True, "lake_build_ok": True},
         "witness_rigidity": {"x": 1}, "negative_probes": {"all_negative_probes_executed": True}, "beta": M._qp_beta()[0],
         "h0dn_bg1_v411": {"verdict": "H"}, "neutrino_mass": {"verdict": "N"}, "external_ladder": {"n_theorems_clean": 1},
         "quantum_pillar_v384": {"verdict": "V", "mode": "COMPUTE", "all_verified": True}}


def fake_main_in(mod, result=_rh, change=None, spy=None):
    def main():
        c = copy.deepcopy(_core)
        if change:
            change(c)
        if spy is not None:
            spy["sondas_relidas"] = mod.verify_negative_probes() == _core["negative_probes"] and mod.verify_witness_rigidity() == _core["witness_rigidity"]
            spy["pasta_propria"] = all(os.path.abspath(x).startswith(os.path.dirname(os.path.abspath(mod.__file__)))
                                       for x in (mod.OUT, mod.FORMAL_DIR, mod.CACHE, mod.COMA_DIR, mod._qp_dir()))
        doc = os.path.join(mod.OUT, "um_absoluto.json")
        _put(doc, {"core": c, "result_hash_before_external_comparison": result, "verdict": {"result_hash": result}})
        sh = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
        _put(mod._v414_seal_tmp(), {"um_version": mod.UM_VERSION, "result_hash": result, "qg_closure_verdict": _gate, "formal_source_hash": _formal,
                                    "sha256": {"um.py": sh(mod.__file__), "um_absoluto.json": sh(doc)}})
    return main


_sealed = None
for label, st, want in (("autoteste_reprovado", "FAIL_CLOSED_SELFTEST_FAILED", False), ("autoteste_pulado", None, False),
                        ("selo_exposto_no_fim", "FAIL_CLOSED_SELFTEST_PASSED", True)):
    d_ = os.path.join(D, "selo_" + label)
    os.makedirs(d_)
    M.OUT, M.main, M.selftest_fail_closed = d_, fake_main_in(M), (lambda st=st: st)
    try:
        M._unified_main()
        rc = 0
    except SystemExit as e:
        rc = e.code
    shown = os.path.exists(os.path.join(d_, "um_absoluto_selo.json")) and os.path.exists(os.path.join(d_, "um_absoluto_selo_acom.json"))
    case(label, shown is want and (rc == 0) is want, rc=rc)
    if shown:
        _sealed = {n: open(os.path.join(d_, n), "rb").read() for n in M._V414_CUSTODY_FILES}
for k in ("main", "selftest_fail_closed", "OUT"):
    setattr(M, k, _keep[k])


def stage_case(label, asked, want, change=None, mode="COMPUTE", served=True, spy=None):
    d_ = os.path.join(D, "etapas_" + label)
    os.makedirs(os.path.join(d_, "releitura"))
    near = os.path.join(d_, "um_absoluto_pilar_quantico.json")
    open(near, "wb").write(b"SEALED")
    stale = os.path.join(d_, "releitura", "um_absoluto_selo.json")
    open(stale, "wb").write(b"OLD")

    def fetch(key, name, timeout=0):
        if not served:
            raise OSError("absent")
        return _sealed[name]

    def attempt(root):
        work, mod = _keep["_v414_attempt"](root)
        mod.main = fake_main_in(mod, change=change, spy=spy)
        mod.quantum_pillar_start_v384 = lambda: {"mode": mode, "beta": 0}

        def finish(*a, **k):
            open(os.path.join(mod.OUT, "um_absoluto_pilar_quantico.json"), "wb").write(b"NEW")
            return {"verdict": "V", "mode": mode, "all_verified": mode == "COMPUTE"}
        mod.quantum_pillar_finish_v384 = finish
        return work, mod

    M.OUT, M._v414_fetch, M._v414_attempt = d_, fetch, attempt
    os.environ["TGL_ETAPAS"] = asked
    req = M._v414_requested()
    os.environ.pop("TGL_ETAPAS")
    rc = M._v414_stage_run(req, "1")
    emitted = os.path.exists(stale) and open(stale, "rb").read() == _sealed["um_absoluto_selo.json"]
    no_stale = not os.path.exists(stale) or emitted
    ok = rc == want and emitted is (want == 0) and no_stale and open(near, "rb").read() == b"SEALED" and (spy is None or (spy and all(spy.values())))
    case(label, ok, rc=rc, executadas=req["run"], viu=spy, selo_emitido=emitted)


if _sealed:
    stage_case("releitura_mesma_chave", "releitura", 0)
    stage_case("releitura_recusada_sem_saida_antiga", "releitura", 4, served=False)
    stage_case("ritos_mesma_identidade_sondas_relidas", "particulas", 0, spy={})
    stage_case("etapa_posterior_divergente", "particulas", 4, change=lambda c: c.update(external_ladder={"n_theorems_clean": 1, "verdict": "OTHER"}))
    stage_case("pilar_so_calculado", "pilar", 0)
    stage_case("pilar_reuso_recusado", "pilar", 4, mode="REUSE")
else:
    case("sem_selo_de_ensaio", False)
for k, v in _keep.items():
    setattr(M, k, v)

# foreign files: listed, not counted, not scanned
_f = os.path.join(M.FORMAL_DIR, "TGLExt", "Alheio.lean")
_h0, _n0 = M.sha256_directory(M.FORMAL_DIR), M._v392_scan_tokens()
with open(_f, "w", encoding="utf-8") as fh:
    fh.write("theorem x : False := sorry\n")
_h1, _n1 = M.sha256_directory(M.FORMAL_DIR), M._v392_scan_tokens()
case("alheio_listado_fora_do_hash_e_da_varredura", _h0["aggregate"] == _h1["aggregate"] and _n0 == _n1
     and "TGLExt/Alheio.lean" in _h1["foreign_not_counted"] and not M._lean_source_forbidden_tokens())
_base = sorted(set(fm) - set(M._V414_BASE["added"]))
case("inclusao_por_caminho_recusa_troca_com_a_mesma_contagem",
     M._v414_base_included(fm) and not M._v414_base_included([p for p in fm if p != _base[0]] + ["TGLExt/Trocado.lean"]))
R["etapas"] = _cases
print("etapas", _cases, flush=True)
R["passou"] = (all(c["ok"] for c in _cases) and R["entradas_antes"]["all_same"] is True and all(a["ok"] for a in R["aberturas"]) and R["nenhum_selo_gravado_nas_aberturas"] and not errors and not R["deixaram_de_selar"]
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
