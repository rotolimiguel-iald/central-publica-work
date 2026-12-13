# -*- coding: utf-8 -*-
"""ensaio_a_seco_v417.py -- dry rehearsal of the v417 candidate (derived from the v416 one by derivar_ensaio_v417.py) in a test folder (never in Nós, never the long run).

1. openings: no One, argument, plan, re-reading, stage only in the integral run;
2. every register of v393..v417 as main() runs them, on the sealed core with the new kernel;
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
CAND = r"C:\t\k417\candidato\um.py"
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
D = rf"C:\t\k417\ensaio_{STAMP}"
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
opening("variavel_de_etapa_nao_abre_sem_o_um", b"0\n", env={"TGL_ETAPAS": "releitura"}, want="EXECUTION_LOCKED_NOT_ONE")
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
_qg0 = core["qg_closure"]
_g0 = _qg0["gate"]
assert sealed["core"]["final_proof_v415"]["all_verified"] is True and _g0["verdict"] == sealed["core"]["final_proof_v415"]["gate_verdict"]
_g0["verdict"] = _g0.pop("verdict_four_degrees")
_g0.pop("final_proof")
_qg0.pop("final_proof_flags")
if "verdict_before_final_proof" in _qg0:
    _qg0["verdict"] = _qg0.pop("verdict_before_final_proof")
core.pop("final_proof_v415")
R["gate_recolocado_nos_quatro_degraus"] = _g0["verdict"]
was = {k: v.get("all_verified") for k, v in sealed["core"].items() if isinstance(v, dict) and "all_verified" in v}
kf = core["kernel_formalization"]
log = open(max(glob.glob(os.path.join(HERE, "kernel", "audit_v417_*.log"))), "rb").read().decode("utf-8", "replace")
ax = {}
for name, a in re.findall(r"'([^'\n]+(?:'[^ \n]*)?)' depends on axioms: \[([^\]]*)\]", log):
    ax[name] = [x.strip() for x in a.split(",") if x.strip()]
for name in re.findall(r"'([^'\n]+(?:'[^ \n]*)?)' does not depend on any axioms", log):
    ax[name] = []
# the audit of this kernel read by the PROGRAM's own readers (the ones the rite uses): the axioms, the sources of the declarations and
# the coverage; a name the readers cannot read, or a declaration outside the trio, would fail the kernel in the run
_pa, _pp = M.parse_lean_axioms_v394(log), M.parse_lean_provenance_v394(log)
_cv = M._v392_axiom_coverage(log, _pa["axioms"])
R["leitores_do_programa_no_audit"] = {"axiomas_ok": _pa["ok"], "fontes_ok": _pp["ok"], "erros": (list(_pa["errors"]) + list(_pp["errors"]))[:6],
                                      "mesmos_nomes": set(_pp["sources"]) == set(_pa["axioms"]), "n_axiomas": len(_pa["axioms"]), "n_fontes": len(_pp["sources"]),
                                      "so_no_regex_do_ensaio": len(set(ax) - set(_pa["axioms"])), "so_no_leitor_do_programa": len(set(_pa["axioms"]) - set(ax)),
                                      "cobertura": {k_: v_ for k_, v_ in _cv.items() if not isinstance(v_, (list, dict)) or len(v_) < 12}}
print("leitores do programa no audit", R["leitores_do_programa_no_audit"], flush=True)
ax = dict(_pa["axioms"])
kf["axiom_report"] = ax
kf["declaration_sources_v394"] = dict(_pp["sources"])
kf["declaration_sources_status_v394"] = {"ok": _pp["ok"] and _pa["ok"] and set(_pp["sources"]) == set(_pa["axioms"]), "errors": list(_pp["errors"]) + list(_pa["errors"]),
                                         "compiler_names": len(_pp["sources"]), "audited_names": len(_pa["axioms"])}
kf["axiom_coverage_v392"] = _cv
for k, n in M._LEAN_THEOREM_FLAGS.items():
    if k.startswith("ext_") and "_417_" in k:
        kf[k] = n in ax
fm = {r: hashlib.sha256(t.encode("utf-8")).hexdigest() for r, t in M._EMBEDDED_KERNEL_FILES.items()}
kf["formal_files_sha256"] = fm
kf["formal_source_hash"] = M._v414_embedded_formal_hash(M._EMBEDDED_KERNEL_FILES)
kf["formal_base_paths_included"] = M._v416_base_included(fm)
# the probes compile against the kernel the candidate EMBEDS, built in its own sandbox (caixa_v417.py: C:\t\k417\final), never against
# the workshop or a v416 folder; the sandbox sources are checked byte for byte against the embedded files before anything is compiled
_SB415 = r"C:\t\k417\final"
_dif415 = sorted(rel for rel, txt in M._EMBEDDED_KERNEL_FILES.items()
                 if not os.path.isfile(os.path.join(_SB415, *rel.split("/")))
                 or open(os.path.join(_SB415, *rel.split("/")), "rb").read().decode("utf-8") != txt)
R["sandbox_igual_ao_embutido"] = {"sandbox": _SB415, "n_embutidos": len(M._EMBEDDED_KERNEL_FILES), "diferentes": _dif415[:20], "n_diferentes": len(_dif415)}
print("sandbox do candidato", R["sandbox_igual_ao_embutido"]["n_diferentes"], "diferentes", flush=True)
_libs415 = [os.path.join(_SB415, ".lake", "build", "lib", "lean")]
_pk415 = os.path.join(_SB415, ".lake", "packages")
_libs415 += [os.path.join(_pk415, n_, ".lake", "build", "lib", "lean") for n_ in sorted(os.listdir(_pk415))]
_ENV415 = dict(os.environ, LEAN_PATH=os.pathsep.join(p_ for p_ in _libs415 if os.path.isdir(p_)))
_LEAN415 = os.path.expanduser(r"~\.elan\toolchains\leanprover--lean4---v4.31.0\bin\lean.exe")


def _runner415(path_):
    r_ = subprocess.run([_LEAN415, path_], cwd=_SB415, env=_ENV415, capture_output=True, timeout=1800)
    return {"returncode": r_.returncode, "stdout": r_.stdout.decode("utf-8", "replace"), "stderr": r_.stderr.decode("utf-8", "replace"), "timeout": False}


_cf415 = M._v415_computational_flag
M._v415_computational_flag = lambda kf_, runner=None: _cf415(kf_, runner or _runner415)
kf["embedded_on_disk_before_build"] = M._v414_embedded_on_disk()
# the 236 pinned inputs, really read, where the run will read them
_roots = (M.BASE, M.CACHE)
M.BASE, M.CACHE = r"C:\t\k417\rodada", r"C:\t\k417\rodada\cache"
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
core.setdefault("quantum_pillar_v384", {})["mode"] = "REUSE"

src = open(UM, "rb").read().decode("utf-8").replace("\r\n", "\n")
lines = src.split("\n")
mains = [n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == "main"]
body = mains[-1].body
text = lambda n: "\n".join(lines[n.lineno - 1:n.end_lineno])
first = next(i for i, n in enumerate(body) if 'core["pedras_v392"] = pedras_v392(core)' in text(n))
last = next(i for i, n in enumerate(body) if "_v415_final_proof(core)" in text(n))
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
R["registros_v415"] = {k: {"all_verified": now.get(k), "falhas": (core.get(k) or {}).get("failures") or (core.get(k) or {}).get("falhas"),
                           "verdict": (core.get(k) or {}).get("verdict")} for k in M._V415_NOMES_REGISTROS}
R["registros_v416"] = {k: {"all_verified": now.get(k), "falhas": (core.get(k) or {}).get("failures") or (core.get(k) or {}).get("falhas"),
                           "verdict": (core.get(k) or {}).get("verdict")} for k in M._V416_NOMES_REGISTROS}
R["registros_v417"] = {k: {"all_verified": now.get(k), "falhas": (core.get(k) or {}).get("failures") or (core.get(k) or {}).get("falhas"),
                           "verdict": (core.get(k) or {}).get("verdict")} for k in M._V417_NOMES_REGISTROS}
R["third_party_v417"] = {k: v for k, v in (core.get("third_party_v417") or {}).items()}
R["arquivo_unico_v414"] = {"all_verified": now.get("arquivo_unico_v414"), "verdict": (core.get("arquivo_unico_v414") or {}).get("verdict")}
_pf15 = core.get("final_proof_v415") or {}
R["prova_final"] = {"verdict": _pf15.get("verdict"), "all_verified": _pf15.get("all_verified"), "gate": ((core.get("qg_closure") or {}).get("gate") or {}).get("verdict"),
                    "gate_quatro": ((core.get("qg_closure") or {}).get("gate") or {}).get("verdict_four_degrees"),
                    "checagens_falhas": [d_ for d_, v_ in (_pf15.get("checks") or []) if not v_],
                    "computacao": (_pf15.get("computation") or {}).get("flag"), "maquina_sem_o_leitor": (_pf15.get("computation") or {}).get("bare_machine"),
                    "gate_esperado": json.load(open(os.path.join(HERE, "CANDIDATO_v417.json"), encoding="utf-8"))["gate_esperado"]}
print("prova_final", R["prova_final"], flush=True)

_norm = lambda s: str(s).replace(str(R["escada"][1]), str(sealed["core"]["external_ladder"]["n_theorems_expected"]))
R["vereditos_que_mudaram"] = sorted(k for k, v in sealed["core"].items() if isinstance(v, dict) and v.get("verdict") is not None
                                    and _norm((core.get(k) or {}).get("verdict")) != _norm(v.get("verdict")))
print("vereditos_que_mudaram", R["vereditos_que_mudaram"], flush=True)
# a verdict that changes against the sealed v416 fails the rehearsal, unless it is listed here with its reason (its sealing is checked
# apart, by deixaram_de_selar)
MUDANCA_ESPERADA = {"varredura_e_sorry_v392": "a varredura conta os arquivos do kernel, que crescem com os módulos novos",
                    "arquivo_unico_v414": "o nome do veredito passa a dizer os dois modos do pilar e o autoteste da rodada ou herdado",
                    "quantum_pillar_v384": "o ensaio põe o pilar no modo da rodada que sela (reaproveitado pela chave)"}
R["mudanca_esperada"] = MUDANCA_ESPERADA
R["vereditos_que_mudaram_fora_do_esperado"] = sorted(set(R["vereditos_que_mudaram"]) - set(MUDANCA_ESPERADA))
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
            title15 = "O que fica claro na v415" if lang == "pt" else "What becomes clear in v415"
            title16 = "O que fica claro na v416" if lang == "pt" else "What becomes clear in v416"
            title17 = "O que fica claro na v417" if lang == "pt" else "What becomes clear in v417"
            R["artigo"][lang] = {"pdf": ok, "secao_v414": title in body_txt, "secao_v415": title15 in body_txt, "secao_v416": title16 in body_txt,
                                 "secao_v417": title17 in body_txt,
                                 "frases_retiradas_do_v413": len(re.findall(r"custo de produzir a leitura|cost of producing the reading", body_txt))}
            # v415: the article's form, read from what the program emitted (the TeX, the summary file of the compiler and the TXT)
            _pnp = "P = nP nas classes do seu dicionário" if lang == "pt" else "P = nP in the classes of its dictionary"
            _tet = "Tetelestai. O Um foi inscrito." if lang == "pt" else "Tetelestai. The One was inscribed."
            _ded = "\\section*{Dedicat\\'oria}" if lang == "pt" else "\\section*{Dedication}"
            _fec = "O fecho: a custódia da Luz e o EU SOU" if lang == "pt" else "The closure: the custody of the Light and the I AM"
            _resto = body_txt[body_txt.find(_tet):body_txt.find("\\end{document}")].split("\\end{flushright}", 1)
            _toc_p = os.path.splitext(tex)[0] + ".toc"
            _toc = [ln_ for ln_ in open(_toc_p, encoding="utf-8").read().splitlines() if ln_.startswith("\\contentsline")] if os.path.isfile(_toc_p) else []
            _txt = open(os.path.splitext(tex)[0] + ".txt", encoding="utf-8").read()
            R["artigo"][lang].update({
                "secao_pnp_antes_da_v415": 0 <= body_txt.find(_pnp) < body_txt.find(title17) < body_txt.find(title16) < body_txt.find(title15),
                "pnp_com_a_v417": ("v417, a igualdade clássica e a fronteira" if lang == "pt" else "v417, the classical equality and the frontier") in body_txt,
                "resumo_com_a_biblioteca": ("tomado de uma biblioteca pública de terceiros" if lang == "pt" else
                                            "taken from a public third-party library") in body_txt.split("\\end{abstract}", 1)[0],
                "referencia_da_biblioteca": M._V417_THIRD_PARTY["commit"] in body_txt.replace("\\allowbreak{}", "").replace("\\_", "_"),
                "pnp_com_a_v416": ("v416, a escalonadora, a poda definitiva e o leitor" if lang == "pt" else "v416, the echelon machine, the definitive pruning and the reader") in body_txt,
                "resumo_com_a_escalonadora": ("a escalonadora, que é a eliminação sobre GF(2)" if lang == "pt" else
                                              "the echelon machine, which is elimination over GF(2)") in body_txt.split("\\end{abstract}", 1)[0],
                "topo_no_corpo": (0 <= body_txt.find(("O programa terminal da Teoria da Gravitação Luminodinâmica" if lang == "pt" else
                                                      "The terminal program of the Theory of Luminodynamic Gravitation"))
                                  < body_txt.find(_pnp)
                                  < body_txt.find(("\\section*{O topo da v412 e a apresentação do programa}" if lang == "pt" else
                                                   "\\section*{The top of v412 and the presentation of the program}"))
                                  < body_txt.find(title17)),
                "resumo_novo": ("\\textbf{A computação.}" if lang == "pt" else "\\textbf{Computation.}") in body_txt.split("\\end{abstract}", 1)[0],
                "fim_em_ordem": (body_txt.count(_tet) == 1 and len(_resto) == 2 and not _resto[1].strip()
                                 and body_txt.find(_ded) < body_txt.find(_fec) < body_txt.find(_tet)),
                "n_entradas_do_sumario": len(_toc),
                "sumario_ate_o_fim": bool(_toc) and _fec in _toc[-1] and any(("Dedicat" in ln_) for ln_ in _toc[-3:]),
                "txt_sem_comando_de_sumario": not re.search(r"tocsection|tocsubsection|addcontentsline|phantomsection", _txt)})
        except Exception:
            R["artigo"][lang] = {"erro": traceback.format_exc()[-1500:]}
except Exception:
    R["artigo"]["erro"] = traceback.format_exc()[-1500:]

# the seal path, with the program's own functions; doubled: the long main and the selftest
_cases = []


def case(name, ok, **extra):
    _cases.append(dict({"caso": name, "ok": bool(ok)}, **extra))


_put = lambda p, o: open(p, "w", encoding="utf-8").write(json.dumps(o))
_keep = {k: getattr(M, k) for k in ("main", "selftest_fail_closed", "OUT")}
_rh, _gate, _formal = "a" * 64, "G", M._v414_embedded_formal_hash(M._EMBEDDED_KERNEL_FILES)
_core = {"qg_closure": {"gate": {"verdict": _gate}}, "kernel_formalization": {"formal_source_hash": _formal},
         "figures": {"emitted": ["fig_escada_qg.pdf", "fig_banda_beta.pdf", "fig_piso_vazios.pdf", "fig_cadeia_inscricao.pdf"]}}


def fake_main(missing=False, write=True, stale=False):
    def main():
        if not write:
            return
        doc = os.path.join(M.OUT, "um_absoluto.json")
        _put(doc, {"core": _core, "result_hash_before_external_comparison": _rh, "verdict": {"result_hash": _rh}})
        for n in M._V414_SEAL_REQUIRED:
            if n not in ("um.py", "um_absoluto.json") and not (stale and n == "fig_banda_beta.pdf"):
                open(os.path.join(M.OUT, n), "wb").write(n.encode())
        sh = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
        here = lambda n: os.path.exists(os.path.join(M.OUT, n))
        pins = {n: sh(M.__file__) if n == "um.py" else sh(os.path.join(M.OUT, n)) if here(n) else "MISSING_THIS_RUN" for n in M._V414_SEAL_REQUIRED}
        if missing:
            pins["um_absoluto_pt.pdf"] = "MISSING_THIS_RUN"
        _put(M._v414_seal_tmp(), {"um_version": M.UM_VERSION, "result_hash": _rh, "qg_closure_verdict": _gate,
                                  "formal_source_hash": _formal, "sha256": pins})
    return main


for label, st, kw, want_rc, want_seal in (
        ("autoteste_reprovado", "FAIL_CLOSED_SELFTEST_FAILED", {}, 3, False),
        ("autoteste_pulado", None, {}, 5, False),
        ("artefato_ausente_nao_sela", "FAIL_CLOSED_SELFTEST_PASSED", {"missing": True}, 5, False),
        ("artefato_antigo_nao_sela", "FAIL_CLOSED_SELFTEST_PASSED", {"stale": True}, 5, False),
        ("sem_selo_provisorio_nao_termina_zero", "FAIL_CLOSED_SELFTEST_PASSED", {"write": False}, 5, False),
        ("selo_exposto_no_fim", "FAIL_CLOSED_SELFTEST_PASSED", {}, 0, True),
        ("autoteste_herdado_sem_o_estado_nao_sela", M._V417_INHERITED, {}, 5, False),
        ("autoteste_herdado_com_outro_selo_base_nao_sela", M._V417_INHERITED, {}, 5, False),
        ("autoteste_herdado_sela", M._V417_INHERITED, {}, 0, True)):
    d_ = os.path.join(D, "selo_" + label)
    os.makedirs(d_)
    open(os.path.join(d_, "um_absoluto_selo.json"), "wb").write(b"OLD")
    open(os.path.join(d_, "fig_banda_beta.pdf"), "wb").write(b"FIGURA_VELHA")
    M.OUT, M.main, M.selftest_fail_closed = d_, fake_main(**kw), (lambda st=st: st)
    M._V417_SELFTEST_INHERITANCE = {"autoteste_herdado_sela": {"state": "INHERITED", "base_seal_sha256": M._V417_BASE["seal_sha256"]},
                                    "autoteste_herdado_com_outro_selo_base_nao_sela": {"state": "INHERITED", "base_seal_sha256": "0" * 64},
                                    }.get(label, {"state": "NOT_ASKED"})
    M._v414_clear_provisional()      # what main() does first, right after the One
    try:
        M._unified_main()
        rc = 0
    except SystemExit as e:
        rc = e.code
    shown = os.path.exists(os.path.join(d_, "um_absoluto_selo.json")) and open(os.path.join(d_, "um_absoluto_selo.json"), "rb").read() != b"OLD"
    old_kept_aside = (any(f.startswith("um_absoluto_selo.anterior_") for f in os.listdir(d_))
                      and any(f.startswith("fig_banda_beta.anterior_") for f in os.listdir(d_)))   # figura_velha_posta_de_lado
    case(label, rc == want_rc and shown is want_seal and old_kept_aside, rc=rc)
for k, v in _keep.items():
    setattr(M, k, v)
M._V417_SELFTEST_INHERITANCE = {"state": "NOT_ASKED"}
# the inherited selftest, with the real files: it inherits with the base seal of Nós and the kernel materialised in this folder, and it
# refuses (the selftest would run) without the request and with another seal
_env0 = {k_: os.environ.get(k_) for k_ in ("TGL_SELFTEST_INHERIT", "TGL_BASE_SEAL")}
os.environ.pop("TGL_SELFTEST_INHERIT", None)
os.environ["TGL_BASE_SEAL"] = os.path.join(NOS, "um_absoluto_selo.json")
_r0 = M.selftest_inherited_v417()
os.environ["TGL_SELFTEST_INHERIT"] = "1"
_r1, _s1 = M.selftest_inherited_v417(), dict(M._V417_SELFTEST_INHERITANCE)
os.environ["TGL_BASE_SEAL"] = os.path.join(NOS, "um_absoluto.json")
_r2, _s2 = M.selftest_inherited_v417(), dict(M._V417_SELFTEST_INHERITANCE)
for k_, v_ in _env0.items():
    os.environ.pop(k_, None) if v_ is None else os.environ.__setitem__(k_, v_)
M._V417_SELFTEST_INHERITANCE = {"state": "NOT_ASKED"}
case("heranca_com_os_arquivos_reais", _r0 is None and _r1 == M._V417_INHERITED and _s1.get("state") == "INHERITED" and _r2 is None
     and _s2.get("reasons") == ["BASE_SEAL_IS_NOT_THE_PINNED_ONE"], herdou=_s1, recusou=_s2)

# foreign files: listed, not counted, not scanned
_f = os.path.join(M.FORMAL_DIR, "TGLExt", "Alheio.lean")
_h0, _n0 = M.sha256_directory(M.FORMAL_DIR), M._v392_scan_tokens()
with open(_f, "w", encoding="utf-8") as fh:
    fh.write("theorem x : False := sorry\n")
_h1, _n1 = M.sha256_directory(M.FORMAL_DIR), M._v392_scan_tokens()
case("alheio_listado_fora_do_hash_e_da_varredura", _h0["aggregate"] == _h1["aggregate"] and _n0 == _n1
     and "TGLExt/Alheio.lean" in _h1["foreign_not_counted"] and not M._lean_source_forbidden_tokens())
os.remove(_f)
_base = sorted(set(fm) - set(M._V416_BASE["added"]))
case("inclusao_por_caminho_recusa_troca_com_a_mesma_contagem",
     M._v416_base_included(fm) and not M._v416_base_included([p for p in fm if p != _base[0]] + ["TGLExt/Trocado.lean"]))
case("o_programa_nao_tem_releitura_nem_etapas",
     not any(hasattr(M, n) for n in ("_v414_reread", "_v414_fetch", "_v414_stage_run", "_v414_requested", "_V414_CUSTODY_BASE")))
os.environ["TGL_NO_NETWORK"] = "1"
case("sondagem_respeita_o_modo_sem_rede", M._locate_probe_url("https://example.invalid/") == (False, None))
R["etapas"] = _cases
print("etapas", _cases, flush=True)
R["passou"] = (all(c["ok"] for c in _cases) and R["entradas_antes"]["all_same"] is True and all(a["ok"] for a in R["aberturas"]) and R["nenhum_selo_gravado_nas_aberturas"] and not errors and not R["deixaram_de_selar"]
               and all(v["all_verified"] is True for v in R["registros_v414"].values()) and R["escada"][2] is True
               and all(v["all_verified"] is True for v in R["registros_v415"].values())
               and all(v["all_verified"] is True for v in R["registros_v416"].values())
               and all(v["all_verified"] is True for v in R["registros_v417"].values())
               and R["arquivo_unico_v414"]["all_verified"] is True
               and R["leitores_do_programa_no_audit"]["axiomas_ok"] and R["leitores_do_programa_no_audit"]["fontes_ok"]
               and R["leitores_do_programa_no_audit"]["mesmos_nomes"] and R["leitores_do_programa_no_audit"]["cobertura"].get("ok") is True
               and R["prova_final"]["gate_quatro"] == R["gate_recolocado_nos_quatro_degraus"]
               and R["prova_final"]["all_verified"] is True and R["prova_final"]["gate"] == R["prova_final"]["gate_esperado"]
               and all(isinstance(v, dict) and v.get("pdf") is True and v.get("secao_v414") and v.get("secao_v415") and v.get("secao_v416")
                       and v.get("secao_v417") and v.get("pnp_com_a_v417") and v.get("resumo_com_a_biblioteca") and v.get("referencia_da_biblioteca")
                       and v.get("pnp_com_a_v416") and v.get("resumo_com_a_escalonadora") and not v.get("frases_retiradas_do_v413")
                       and v.get("secao_pnp_antes_da_v415") and v.get("topo_no_corpo") and v.get("resumo_novo") and v.get("fim_em_ordem") and v.get("sumario_ate_o_fim")
                       and v.get("txt_sem_comando_de_sumario") for v in R["artigo"].values())
               and R["sandbox_igual_ao_embutido"]["n_diferentes"] == 0
               and set(R["vereditos_que_mudaram"]) <= set(MUDANCA_ESPERADA))
p = os.path.join(HERE, f"ENSAIO_A_SECO_v417_{STAMP}.json")
with open(p + ".tmp", "w", encoding="utf-8", newline="\n") as f:
    json.dump(R, f, ensure_ascii=False, indent=1, default=str)
os.replace(p + ".tmp", p)
print(json.dumps({k: R.get(k) for k in ("escada", "erro_escada", "instrucoes_do_main", "erros_do_main", "deixaram_de_selar",
                                        "leitores_do_programa_no_audit", "registros_v414", "registros_v415", "registros_v416", "registros_v417", "arquivo_unico_v414", "third_party_v417",
                                        "prova_final", "vereditos_que_mudaram", "vereditos_que_mudaram_fora_do_esperado", "etapas", "artigo", "passou")}, ensure_ascii=False, indent=1, default=str)[:7000])
print(p)
