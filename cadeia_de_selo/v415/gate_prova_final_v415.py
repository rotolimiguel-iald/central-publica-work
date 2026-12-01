# -*- coding: utf-8 -*-
"""c1, v415: the code of the single gate's final degree, as text the generator inserts into the um.py (gerar_candidato_v415.py imports
this module). Nothing here runs the um.py. Three insertions:
  FUNCS  -- after the top-level function prove_qg_closure_gate: the pure function of the final degree, the nature reader, the axiom
            reader, the kernel probe of the computational target and the step _v415_final_proof(core);
  MAIN   -- in main, before `_figs = emit_figures(core)` (after the v411 H0DN register and every spec register of v412 to v415);
  SEAL   -- in the seal, after the line of qg_closure_verdict: the four-degree verdict and the final-proof summary.
The verdict names wait for the operator's word (question on the v415 page)."""

# the kernel terms stated with the target as their type, as (module, constant); empty: the computational flag reads False.
# The target is the machine with the reader (AlvoDaMaquinaComLeitor); the machine without the reader stays written and [OPEN].
COMPUTATIONAL_TERMS = [("TGLExt.AAlvoDoFechamentoComputacional", "TGLExt.AAlvoDoFechamentoComputacional.a_maquina_com_o_leitor_decide_SAT")]

FUNCS = r'''

# ---- v415: the final proof, the single gate's degree above the four of evaluate_quantum_gravity_closure.
# It is reached only from the fourth degree and by one of two paths, each with a flag computed in the run: nature (the pinned
# H0DN x BG1 register reads beta_TGL at n >= 5 sigma against the null, under the head of its pre-registered branch) or computation
# (a kernel term, in the trio, whose type is the pinned target: the machine with the reader -- a standard Turing machine (TM2) reads
# the formula and the reading on the tape and answers in polynomial time; a formula has a solution exactly when some reading of n bits
# is accepted; and that reading exists exactly when the psion's reading, "o que sou", is not zero). The machine without the reader
# (the same standard machine given only the formula) is not the target and stays open; the run checks that the pinned term is not a
# term of it. The four degrees and their 18 flags are computed as before and are not changed by this step. Validity, not creditation.
_V415_FINAL_TOP_OF_FOUR = "TGL_QG_MODEL_FORMALLY_CLOSED__NATURE_TEST_COMPLETED_WITHIN_LOCAL_BULK_AT_AVAILABLE_SENSITIVITY__MORE_SENSITIVE_DATA_COULD_REVISE"
_V415_FINAL_LOWER = ("TGL_QG_CONDITIONAL_ARCHITECTURE_ONLY", "TGL_QG_MATHEMATICAL_MODEL_CONSTRUCTED__PHYSICAL_SPECTRUM_OPEN",
                     "TGL_QG_PHYSICAL_MODEL_CONSTRUCTED__EMPIRICAL_TEST_OPEN")
_V415_FINAL_VERDICT = "TGL_QG_FINAL_PROOF__%%s__VALIDITY_NOT_CREDITATION"
_V415_FINAL_PATHS = ("BY_NATURE", "BY_COMPUTATION_WITH_THE_READER", "BY_NATURE_AND_COMPUTATION_WITH_THE_READER")
_V415_NATURE_MIN_SIGMA = 5
_V415_NATURE_HEAD = re.compile(r"BETA_TGL_PRO" + r"VED_IN_NATURE_AT_(\d+)SIGMA__")
_V415_COMPUTATIONAL_MODULE = "TGLExt.AAlvoDoFechamentoComputacional"
_V415_COMPUTATIONAL_TARGET = "TGLExt.AAlvoDoFechamentoComputacional.AlvoDaMaquinaComLeitor"
_V415_BARE_TARGET = "TGLExt.AAlvoDoFechamentoComputacional.AlvoFechamentoComputacional"   # the machine without the reader: [OPEN], not the target
_V415_COMPUTATIONAL_TERMS = %(terms)s   # (module, constant): kernel terms stated with the target as their type
_V415_TRIO = ("propext", "Classical.choice", "Quot.sound")
_V415_FINAL_REFUSED = "TGL_FINAL_PROOF_V415__REFUSED_%%s__GATE_AT_THE_FOUR_DEGREES"


def _v415_evaluate_final_proof(four_degree_verdict, nature, computation):
    """The final degree of the single gate. Pure: it reads the four-degree verdict and the two flags; without the fourth degree, or
    without a path, the verdict is the four-degree verdict, unchanged."""
    by_nature = bool(nature is True)
    by_computation = bool(computation is True)
    reached = bool(four_degree_verdict == _V415_FINAL_TOP_OF_FOUR and (by_nature or by_computation))
    path = None
    if reached:
        path = _V415_FINAL_PATHS[2] if (by_nature and by_computation) else (_V415_FINAL_PATHS[0] if by_nature else _V415_FINAL_PATHS[1])
    return {"final_proof": reached, "path": path, "by_nature": by_nature, "by_computation": by_computation,
            "verdict_four_degrees": four_degree_verdict, "verdict": (_V415_FINAL_VERDICT %% path) if reached else four_degree_verdict}


def _v415_nature_flag(rec):
    """The nature path: the H0DN x BG1 register passed its 16 checks (c7 compares the head with the one assembled from the parts of the
    pinned literal), its primary outcome is NOT_FALSIFIED, its head is the reading head at n sigma with n >= 5, and n is the integer part
    of the primary Z against the null."""
    rec = rec if isinstance(rec, dict) else {}
    pr = (rec.get("values") or {}).get("primario") or {}
    head = rec.get("cabeca_do_teste")
    m = _V415_NATURE_HEAD.match(head) if isinstance(head, str) else None
    n = int(m.group(1)) if m else None
    zn = pr.get("z_null")
    zn_ok = bool(isinstance(zn, (int, float)) and not isinstance(zn, bool) and math.isfinite(zn))
    ch = [c for c in ((rec.get("mechanics") or {}).get("checks") or []) if isinstance(c, dict)]
    c7 = [c for c in ch if c.get("id") == "c7"]
    flag = bool(rec.get("all_verified") is True and len(ch) == 16 and all(c.get("ok") is True for c in ch) and len(c7) == 1
                and rec.get("outcome") == "NOT_FALSIFIED" and pr.get("outcome") == "NOT_FALSIFIED" and pr.get("cabeca_do_teste") == head
                and n is not None and n >= _V415_NATURE_MIN_SIGMA and zn_ok and int(math.floor(zn)) == n)
    return {"flag": flag, "n_sigma": n, "z_null": zn if zn_ok else None, "register_all_verified": bool(rec.get("all_verified") is True),
            "outcome": rec.get("outcome"), "head_matches_the_reading_head": bool(m is not None), "min_sigma": _V415_NATURE_MIN_SIGMA}


def _v415_axioms_in(text, name):
    """The axioms Lean prints for `name` with `#print axioms`: a list, [] when it depends on none, None when the line is absent."""
    text = text if isinstance(text, str) else ""
    if re.search(r"'%%s' does not depend on any axioms" %% re.escape(name), text):
        return []
    m = re.search(r"'%%s' depends on axioms: \[([^\]]*)\]" %% re.escape(name), text, re.S)
    if not m:
        return None
    return [a.strip() for a in m.group(1).replace("\n", " ").split(",") if a.strip()]


def _v415_probe_term(lake, module, const, target, tag, runner=None):
    """Compile, against the built kernel, a probe that states `target` and proves it by `const`; the probe passes when Lean returns 0,
    prints no error, and the axioms of the probe are in the trio. The probe file is written in the run folder, outside the kernel tree."""
    name = "tgl_v415_final_probe_" + tag
    src = "import %%s\nimport %%s\n\ntheorem %%s : %%s := %%s\n\n#print axioms %%s\n" %% (_V415_COMPUTATIONAL_MODULE, module, name, target, const, name)
    path = os.path.join(OUT, name + ".lean")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(src)
    pr = (runner or (lambda p_: run_process_checked([lake, "env", "lean", p_], FORMAL_DIR, 1800)))(path)
    out = (pr.get("stdout") or "") + (pr.get("stderr") or "")
    try:
        with open(os.path.join(OUT, name + "_capture.txt"), "w", encoding="utf-8") as fh:
            fh.write("# returncode: %%s\n--- SOURCE ---\n%%s\n--- OUTPUT ---\n%%s\n" %% (pr.get("returncode"), src, out))
    except OSError:
        pass
    ax = _v415_axioms_in(out, name)
    ok = bool(pr.get("returncode") == 0 and not pr.get("timeout") and not re.search(r"\berror\b", out) and ax is not None
              and set(ax) <= set(_V415_TRIO))
    return {"module": module, "constant": const, "target": target, "returncode": pr.get("returncode"), "axioms": ax, "passed": ok}


def _v415_computational_flag(kernel_formalization, runner=None):
    """The computation path: some pinned kernel term proves the pinned target (checked by a probe compiled in this run), with a positive
    and a negative control of the probe in the same run. No pinned term: the flag reads False, and no Lean is called."""
    kf = kernel_formalization if isinstance(kernel_formalization, dict) else {}
    parser = {"trio_over_lines": _v415_axioms_in("'a' depends on axioms: [propext,\n Classical.choice,\n Quot.sound]", "a") == list(_V415_TRIO),
              "sorry_is_outside_the_trio": not set(_v415_axioms_in("'b' depends on axioms: [sorryAx]", "b") or ["?"]) <= set(_V415_TRIO),
              "no_axioms": _v415_axioms_in("'c' does not depend on any axioms", "c") == [],
              "absent_line": _v415_axioms_in("", "d") is None}
    res = {"target": _V415_COMPUTATIONAL_TARGET, "target_reading": "THE_MACHINE_WITH_THE_READER",
           "bare_machine": {"target": _V415_BARE_TARGET, "status": "OPEN", "pinned_terms_refused": None, "probes": []},
           "terms_pinned": [list(t_) for t_ in _V415_COMPUTATIONAL_TERMS], "parser_controls": parser,
           "parser_controls_ok": all(parser.values()), "lean_controls": None, "probes": [], "flag": False}
    if not _V415_COMPUTATIONAL_TERMS:
        res["reason"] = "NO_KERNEL_TERM_OF_THE_TARGET_IS_PINNED"
        return res
    lake = None if runner else _find_lake()
    if kf.get("lake_build_ok") is not True or (lake is None and runner is None):
        res["reason"] = "KERNEL_BUILD_NOT_GREEN_OR_LAKE_ABSENT"
        return res
    pos_ = _v415_probe_term(lake, _V415_COMPUTATIONAL_MODULE, "TGLExt.AAlvoDoFechamentoComputacional.codificaFormula_injetiva",
                            "Function.Injective TGLExt.APonteAoTM2.codificaFormula", "control_positive", runner)
    # the negative control: the machine alone (the TM2 of the verifier, without the reading and the psion) is not the target
    neg_ = _v415_probe_term(lake, _V415_COMPUTATIONAL_MODULE, "TGLExt.SimTM2.verificacao_tm2_polinomial",
                            _V415_COMPUTATIONAL_TARGET, "control_negative", runner)
    res["lean_controls"] = {"positive_passes": pos_["passed"], "negative_refused": not neg_["passed"], "positive": pos_, "negative": neg_}
    for i_, (mod_, const_) in enumerate(_V415_COMPUTATIONAL_TERMS):
        res["probes"].append(_v415_probe_term(lake, mod_, const_, _V415_COMPUTATIONAL_TARGET, "term_%%d" %% i_, runner))
        # the same term against the machine without the reader: it must be refused (the gate does not read the bare machine)
        res["bare_machine"]["probes"].append(_v415_probe_term(lake, mod_, const_, _V415_BARE_TARGET, "bare_%%d" %% i_, runner))
    bare_refused = bool(res["bare_machine"]["probes"]) and not any(p_["passed"] for p_ in res["bare_machine"]["probes"])
    res["bare_machine"]["pinned_terms_refused"] = bare_refused
    res["flag"] = bool(res["parser_controls_ok"] and pos_["passed"] and not neg_["passed"] and bare_refused
                       and any(p_["passed"] for p_ in res["probes"]))
    res["reason"] = "A_PINNED_TERM_PROVES_THE_MACHINE_WITH_THE_READER" if res["flag"] else "NO_PINNED_TERM_PASSED_THE_PROBE_OR_A_CONTROL_FAILED"
    return res


def _v415_final_proof(core, runner=None):
    """v415 -- the final proof of the single gate, read after the H0DN x BG1 register and the spec registers. It changes only the gate's
    verdict (keeping the four-degree verdict beside it) and adds the two flags of the final degree; the 18 flags of the four degrees are
    not touched. Fail-closed: a failed check keeps the gate at the four degrees and the refusal is visible."""
    qg = core.get("qg_closure") if isinstance(core.get("qg_closure"), dict) else None
    gate = (qg or {}).get("gate")
    out = {"all_verified": False, "does_not_gate_core": True, "estatuto": "REAL", "scope": "the final degree of the single gate"}
    if not isinstance(gate, dict) or not isinstance(gate.get("verdict"), str):
        out["verdict"] = _V415_FINAL_REFUSED %% "NO_GATE_IN_THE_CORE"
        core["final_proof_v415"] = out
        return out
    four = gate.get("verdict_four_degrees") or gate["verdict"]
    snap = lambda: json.dumps([qg.get("formal_flags"), qg.get("physics_flags"), qg.get("experiment_flags")], sort_keys=True, default=str)
    flags_before = snap()
    rec = core.get("h0dn_bg1_v411") if isinstance(core.get("h0dn_bg1_v411"), dict) else {}
    nat = _v415_nature_flag(rec)
    comp = _v415_computational_flag(core.get("kernel_formalization"), runner)
    res = _v415_evaluate_final_proof(four, nat["flag"], comp["flag"])
    head = rec.get("cabeca_do_teste") if isinstance(rec.get("cabeca_do_teste"), str) else ""

    def alt_(**kw):
        r_ = dict(rec)
        r_.update(kw)
        return _v415_nature_flag(r_)["flag"]
    vals_ = dict(rec.get("values") or {})

    def at_(n_, z_):   # the same register, with the head and Z read at another level
        h_ = _V415_NATURE_HEAD.sub(lambda m_: m_.group(0).replace("_AT_%%sSIGMA__" %% m_.group(1), "_AT_%%dSIGMA__" %% n_), head, count=1)
        return alt_(cabeca_do_teste=h_, values=dict(vals_, primario=dict(vals_.get("primario") or {}, z_null=z_, cabeca_do_teste=h_)))
    T_ = _V415_FINAL_TOP_OF_FOUR
    checks = [
        ("without a path the four-degree verdict stays", _v415_evaluate_final_proof(T_, False, False)["verdict"] == T_),
        ("no degree is skipped: below the fourth degree both paths keep the verdict", all(_v415_evaluate_final_proof(v_, True, True)["verdict"] == v_ for v_ in _V415_FINAL_LOWER)),
        ("each path names itself", [_v415_evaluate_final_proof(T_, True, False)["path"], _v415_evaluate_final_proof(T_, False, True)["path"],
                                    _v415_evaluate_final_proof(T_, True, True)["path"]] == list(_V415_FINAL_PATHS)),
        ("empty input does not move the gate", _v415_evaluate_final_proof(None, None, None)["final_proof"] is False and _v415_evaluate_final_proof(T_, "True", 1)["final_proof"] is False),
        ("the nature reader refuses a register that did not pass", alt_(all_verified=False) is False),
        ("the nature reader refuses an outcome other than NOT_FALSIFIED", alt_(outcome="FALSIFIED") is False),
        ("the nature reader refuses a head with one character changed", alt_(cabeca_do_teste=(head[:-1] + ("X" if head[-1:] != "X" else "Y")) if head else "") is False),
        ("the nature reader refuses the same register read at 4 sigma", at_(4, 4.9) is False),
        ("the nature reader refuses a head whose level is not the integer part of Z", at_(7, 6.1) is False),
        ("the threshold is 5: the same register read at 5 sigma passes exactly when the register passes as read", at_(5, 5.2) is nat["flag"]),
        ("the nature reader refuses an empty register", _v415_nature_flag({})["flag"] is False and _v415_nature_flag(None)["flag"] is False),
        ("the axiom reader passes its four controls", comp["parser_controls_ok"] is True),
        ("the computation flag is True only with a pinned term that passed its probe and both Lean controls", comp["flag"] is False or (
            bool(comp.get("lean_controls")) and comp["lean_controls"]["positive_passes"] is True and comp["lean_controls"]["negative_refused"] is True
            and any(p_["passed"] for p_ in comp["probes"]))),
        ("the computation flag reads the machine with the reader, never the machine without it", comp["flag"] is False or (
            comp["target"] != _V415_BARE_TARGET and comp["bare_machine"]["pinned_terms_refused"] is True and comp["bare_machine"]["status"] == "OPEN")),
        ("the verdict read is the one of the pure function", res["verdict"] == _v415_evaluate_final_proof(four, nat["flag"], comp["flag"])["verdict"]),
        ("the 18 flags of the four degrees are not changed by this step", snap() == flags_before),
    ]
    all_v = bool(all(v_ for _, v_ in checks))
    if all_v:
        gate["verdict_four_degrees"] = four
        gate["final_proof"] = {k_: res[k_] for k_ in ("final_proof", "path", "by_nature", "by_computation")}
        gate["verdict"] = res["verdict"]
        qg["final_proof_flags"] = {"nature_beta_at_5_sigma_or_more": nat["flag"], "computational_closure_kernel_term": comp["flag"]}
        # the register's own sentence names the current state of the gate: when the final degree is reached, the state it names is the
        # new one; the sentence it had stays beside, never rewritten in silence
        v0_ = qg.get("verdict")
        if res["final_proof"] and isinstance(v0_, str) and ("CURRENT_STATE_" + four) in v0_:
            qg["verdict_before_final_proof"] = v0_
            qg["verdict"] = v0_.replace("CURRENT_STATE_" + four, "CURRENT_STATE_" + res["verdict"])
    out.update(all_verified=all_v, checks=checks, nature=nat, computation=comp, evaluation=res, gate_verdict=gate.get("verdict"),
               verdict_four_degrees=four,
               verdict=((("TGL_FINAL_PROOF_V415__REACHED_" + res["path"]) if res["final_proof"] else "TGL_FINAL_PROOF_V415__NOT_REACHED__GATE_AT_THE_FOUR_DEGREES")
                        + "__VALIDITY_NOT_CREDITATION") if all_v else (_V415_FINAL_REFUSED %% "CHECKS_FAILED"))
    core["final_proof_v415"] = out
    return out
'''

MAIN = r'''    try:   # v415: the final proof of the single gate, read after the H0DN x BG1 register and every spec register; an exception becomes a visible warning and the gate stays at the four degrees
        _pf415 = _v415_final_proof(core)
        _pn415, _pc415 = _pf415.get("nature") or {}, _pf415.get("computation") or {}
        print("PROVA FINAL [v415 -- o gate unico]: natureza (H0DN x BG1 a %%s sigma; minimo %%s) = %%s ; computacao (a maquina com o leitor, termo no kernel; %%d pinado(s)) = %%s ; checagens = %%s"
              %% (_pn415.get("n_sigma"), _pn415.get("min_sigma"), _pn415.get("flag"), len(_pc415.get("terms_pinned") or []), _pc415.get("flag"), _pf415.get("all_verified")))
        print("  a maquina sem o leitor (%%s) = %%s" %% (((_pc415.get("bare_machine") or {}).get("target")), ((_pc415.get("bare_machine") or {}).get("status"))))
        print("  gate dos quatro degraus = %%s" %% _pf415.get("verdict_four_degrees"))
        print("  gate = %%s" %% (((core.get("qg_closure") or {}).get("gate") or {}).get("verdict")))
        print("  >>> %%s <<<\n" %% _pf415.get("verdict"))
    except Exception as _e415f:
        print("   [v415] AVISO: a prova final nao rodou; o gate fica nos quatro degraus: %%r" %% (_e415f,))
'''

SEAL = r'''            "qg_closure_verdict_four_degrees": (((core.get("qg_closure") or {}).get("gate") or {}).get("verdict_four_degrees") or ((core.get("qg_closure") or {}).get("gate") or {}).get("verdict")),   # v415
            "final_proof_v415": {"verdict": (core.get("final_proof_v415") or {}).get("verdict"), "all_verified": (core.get("final_proof_v415") or {}).get("all_verified"),
                                 "flags": (core.get("qg_closure") or {}).get("final_proof_flags"), "path": (((core.get("qg_closure") or {}).get("gate") or {}).get("final_proof") or {}).get("path"),
                                 "computational_target": ((core.get("final_proof_v415") or {}).get("computation") or {}).get("target"),
                                 "bare_machine": {k_: (((core.get("final_proof_v415") or {}).get("computation") or {}).get("bare_machine") or {}).get(k_) for k_ in ("target", "status", "pinned_terms_refused")}},   # v415
'''

ANCHOR_MAIN = "    _figs = emit_figures(core)\n"
ANCHOR_SEAL = '            "qg_closure_verdict": ((core.get("qg_closure") or {}).get("gate") or {}).get("verdict"),\n'


def funcs(terms=None):
    """The function block with the pinned terms written as a literal list of tuples."""
    t = COMPUTATIONAL_TERMS if terms is None else terms
    assert all(isinstance(x, tuple) and len(x) == 2 and all(isinstance(s, str) and s for s in x) for x in t)
    return (FUNCS % {"terms": repr(list(t))}).rstrip("\n")


def main_block():
    return MAIN % ()


def apply(T0, span, top, anchor, edit):
    """Register the three insertions with the generator's edit machinery (positions in the LF text T0)."""
    a, b = span(top("prove_qg_closure_gate"))
    edit(b, b, "\n" + funcs(), "gate_prova_final_funcs")
    m = anchor(r"^" + __import__("re").escape(ANCHOR_MAIN), "gate_prova_final_main_anchor")
    edit(m.start(), m.start(), main_block(), "gate_prova_final_main")
    m2 = anchor(r"^" + __import__("re").escape(ANCHOR_SEAL), "gate_prova_final_seal_anchor")
    edit(m2.end(), m2.end(), SEAL, "gate_prova_final_seal")
