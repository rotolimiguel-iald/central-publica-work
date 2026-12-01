# -*- coding: utf-8 -*-
# v414 runtime that enters the program: the article section, the registers, the plan, the six stages and the external-input ledger.
# The re-reading lives in releitura_v414.py and is embedded with this block. The argument lock of main() is untouched.


def _v414_secao_tex(lang_):
    """v414 -- the article section, checked by the inherited phrase guard before it is emitted (violation = visible failure)."""
    t_ = _v412_travessia("artigo:" + lang_, list(_V414_SECAO[lang_]), "tex")
    if not t_["ok"]:
        raise ValueError("the inherited phrase guard refuses the v414 article section (%s): %r" % (lang_, t_["violacoes"][:3]))
    return list(_V414_SECAO[lang_])


def _v414_rodar_specs(core_):
    """v414 -- runs the registers by specification (engine of v392), each one first through the inherited phrase guard."""
    gv_ = {}
    for s_ in _V414_SPECS:
        try:
            t_ = _v412_travessia("registro:" + s_["nome"], {"corpo": {k_: s_.get(k_) for k_ in ("erratas", "limites", "diz", "nao_diz", "leituras_do_operador", "extras")},
                                                           "veredito": s_["veredito_prefixo"] + "__" + s_["veredito_sufixo"]})
            gv_[s_["nome"]] = {"n_unidades_examinadas": t_["n_unidades"], "n_violacoes": len(t_["violacoes"])}
        except Exception as e_:   # noqa: BLE001
            gv_[s_["nome"]] = {"n_unidades_examinadas": 0, "n_violacoes": -1, "erro": repr(e_)[:200]}
    core_["guarda_frases_v414"] = gv_
    for s_ in _V414_SPECS:
        try:
            core_[s_["nome"]] = _v392_registro(s_, core_)
        except Exception as e_:   # noqa: BLE001
            core_[s_["nome"]] = {"verdict": "%s__NOT_RECORDED_THIS_RUN__RUNTIME_ERROR__GATE_UNMOVED" % s_["veredito_prefixo"],
                                 "all_verified": False, "error": repr(e_)[:400], "does_not_gate_core": True}
    return [s_["nome"] for s_ in _V414_SPECS]


# The six coarse stages. Each one is executed or re-read. The rites, the particles and the consolidation walk the
# same path of the program, so they execute together; kernel and pillar may be re-read under them. The integral run
# (no environment variable) is the same path as always.
_V414_STAGES = (
    {"id": "nucleo", "name": "inscricao, preparacao e nucleo", "needs": [], "requires": ["cpu"]},
    {"id": "cosmologia", "name": "catalogos e ritos cosmologicos", "needs": ["nucleo", "particulas", "consolidacao"], "requires": ["cpu", "data"]},
    {"id": "particulas", "name": "particulas", "needs": ["nucleo", "cosmologia", "consolidacao"], "requires": ["cpu", "data"]},
    {"id": "kernel", "name": "kernel", "needs": ["nucleo"], "requires": ["lean"]},
    {"id": "pilar", "name": "pilar quantico", "needs": ["nucleo"], "requires": ["gpu"]},
    {"id": "consolidacao", "name": "consolidacao (nucleo do registro, selo e textos)", "needs": ["nucleo", "cosmologia", "particulas"],
     "requires": ["cpu", "data"]},
)
_V414_RITES = ("cosmologia", "particulas", "consolidacao")


def _v414_probe():
    """What this machine has (reads only; computes nothing of the theory)."""
    have = {"cpu": True}
    try:
        have["lean"] = _find_lake() is not None
    except Exception:
        have["lean"] = False
    try:
        # the worker runs in a subprocess: torch is probed the same way
        pr = subprocess.run([sys.executable, "-c", "import torch,sys;sys.exit(0 if torch.cuda.is_available() else 1)"],
                            capture_output=True, timeout=120)
        have["gpu"] = pr.returncode == 0
    except Exception:
        have["gpu"] = False
    have["data"] = os.path.isdir(os.path.join(CACHE, "lensing"))
    return have


def _v414_requested():
    """None = the integral run. The request comes by environment variable, read after the One; arguments stay locked."""
    if os.environ.get("TGL_PLANO") == "1":
        return {"plan": True}
    raw = os.environ.get("TGL_ETAPAS", "").strip()
    if not raw:
        return None
    if raw == "releitura":
        return {"plan": False, "run": []}
    asked = [x.strip() for x in raw.split(",") if x.strip()]
    known = {s["id"]: s for s in _V414_STAGES}
    bad = sorted(x for x in asked if x not in known)
    if bad or not asked:
        return {"plan": False, "refused": bad or ["EMPTY"]}
    run, grown = set(asked), True
    while grown:
        more = {d for x in run for d in known[x]["needs"]} - run
        run |= more
        grown = bool(more)
    return {"plan": False, "run": [s["id"] for s in _V414_STAGES if s["id"] in run]}


def _v414_plan():
    have = _v414_probe()
    rows = []
    for s in _V414_STAGES:
        missing = [r for r in s["requires"] if not have.get(r)]
        rows.append({"id": s["id"], "name": s["name"], "needs": s["needs"], "requires": s["requires"], "missing_here": missing,
                     "executes_only_with_the_rites": s["id"] == "nucleo", "here": "reread" if missing else "execute"})
    return {"schema": "um_absoluto_plano/v1 (v414)", "um_version": UM_VERSION, "machine": have, "stages": rows,
            "integral_run_possible": all(not r["missing_here"] for r in rows), "computes_nothing": True, "writes_no_seal": True}


def _v414_event(path, **kw):
    kw["t"] = time.strftime("%Y-%m-%dT%H:%M:%S")
    with open(path, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(kw, ensure_ascii=False) + "\n")


# -------- the external inputs: checked before the computation, listed after it
def _v414_sha_path(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def _v414_input_path(rel):
    if rel.startswith("cache/"):
        return os.path.join(CACHE, *rel[6:].split("/"))
    here = os.path.join(BASE, *rel.split("/"))
    if rel == "results.json" and not os.path.exists(here):
        return os.path.join(os.path.dirname(BASE), rel)      # where the rites themselves look next
    return here


def _v414_inputs_before():
    """Every pinned input, by sha256, before anything is computed. A difference is written and does not stop the run."""
    rows = []
    for rel, size, pin, role in _V414_INPUTS:
        p = _v414_input_path(rel)
        try:
            got = _v414_sha_path(p)
            state = "same" if got == pin and os.path.getsize(p) == size else "different"
        except OSError:
            got, state = None, "absent"
        rows.append({"rel": rel, "sha256": got, "expected": pin, "state": state, "role": role})
    differs = [r["rel"] for r in rows if r["state"] != "same"]
    return {"rows": rows, "n": len(rows), "differs": differs, "all_same": bool(rows) and not differs}


def _v414_external_inputs(core):
    """What stood beside the run: the check before the computation and the listing after it. The listing does not prove consumption."""
    try:
        before = core.get("external_inputs_before_v414") or {}
        pinned = {r["rel"]: r for r in before.get("rows") or []}
        rows = []
        for dp, dn, fn in os.walk(CACHE):
            dn.sort()
            for nm in sorted(fn):
                p = os.path.join(dp, nm)
                rel = os.path.relpath(p, CACHE).replace("\\", "/")
                was = pinned.get("cache/" + rel)
                try:
                    h = _v414_sha_path(p)
                except OSError as e:
                    rows.append({"cache": rel, "error": type(e).__name__})
                    continue
                if was is None:
                    kind = "output"
                elif was["role"] == "input_then_output":
                    kind = "output" if h != was["sha256"] else "reread"
                else:
                    kind = was["role"] if h == was["sha256"] else "changed_during_the_run"
                rows.append({"cache": rel, "bytes": os.path.getsize(p), "sha256": h, "read_as": kind})
        pins = []
        for k in sorted(_V392_FONTES):
            ok, why, _ = _v392_fonte_bytes(k)
            pins.append({"source": k, "sha256": _V392_FONTES[k].get("sha256"), "read_as": "reread" if ok else "unreadable", "detail": why})
        agg = hashlib.sha256(json.dumps([[r.get("cache"), r.get("sha256")] for r in rows], sort_keys=True).encode("utf-8")).hexdigest()
        return {"before": before, "cache": rows, "sources": pins, "cache_aggregate_sha256": agg, "n_cache": len(rows), "n_sources": len(pins),
                "consumption_not_traced": True, "verdict": "EXTERNAL_INPUTS_LISTED__DATA_IS_NOT_INSIDE_THE_SINGLE_FILE"}
    except Exception as e:   # noqa: BLE001
        return {"verdict": "EXTERNAL_INPUTS_NOT_LISTED__RUNTIME_ERROR", "error": repr(e)[:300]}


# -------- the kernel: what is embedded, by name and by bytes
def _v414_embedded_on_disk():
    bad = []
    for rel, text in _EMBEDDED_KERNEL_FILES.items():
        try:
            with open(os.path.join(FORMAL_DIR, *rel.split("/")), "rb") as fh:
                if fh.read() != text.encode("utf-8"):
                    bad.append(rel)
        except OSError:
            bad.append(rel)
    return {"all_same": not bad, "differs": sorted(bad)}


def _v414_base_included(files):
    """Inclusion by path: take away the paths this version adds and what is left must be exactly the pinned set of the base."""
    left = sorted(set(files) - set(_V414_BASE["added"]))
    return len(left) == _V414_BASE["n"] and hashlib.sha256("\n".join(left).encode("utf-8")).hexdigest() == _V414_BASE["paths_sha256"]


# -------- evidence of each stage
def _v414_stage_evidence(core):
    """Executed is read from the record of each stage, never written as a literal."""
    kf, qp = core.get("kernel_formalization") or {}, core.get("quantum_pillar_v384") or {}
    has = lambda k, f="verdict": (core.get(k) or {}).get(f) is not None
    done = {"nucleo": isinstance(core.get("beta"), float),
            "cosmologia": has("h0dn_bg1_v411"),
            "particulas": has("neutrino_mass"),
            "kernel": kf.get("lake_build_ok") is True and kf.get("all_verified") is True,
            "pilar": qp.get("mode") == "COMPUTE" and qp.get("all_verified") is True,
            "consolidacao": has("external_ladder", "n_theorems_clean")}
    return {k: "executed" if v else "not_executed_this_run" for k, v in done.items()}


_V414_CACHE_DEPENDENT = ("quantum_pillar_reuse_v386", "quantum_pillar_reproducibility_v385")


def _v414_core_differs(here, sealed):
    """Every verdict and every all_verified of the custodied core, presence and value, against the one computed here."""
    here = json.loads(json.dumps(here, default=str))
    out = []
    for k in sorted(set(sealed) | set(here)):
        if k in _V414_CACHE_DEPENDENT:
            continue
        a, b = sealed.get(k), here.get(k)
        if not isinstance(a, dict) and not isinstance(b, dict):
            continue
        a, b = a if isinstance(a, dict) else {}, b if isinstance(b, dict) else {}
        for f in ("verdict", "all_verified"):
            if (f in a, a.get(f)) != (f in b, b.get(f)):
                out.append("%s.%s" % (k, f))
    return out


# -------- one fresh folder per attempt: the mutable is its own, the inputs are never rewritten
_V414_LINK_FROM = 50 * 1024 * 1024


def _v414_attempt(root):
    """A copy of this program in a new folder, with its own outputs, kernel, pillar folder and cache. Large inputs are linked."""
    import tempfile
    import importlib.util
    work = tempfile.mkdtemp(prefix="tentativa_", dir=root)
    me = os.path.join(work, "um.py")
    shutil.copyfile(os.path.abspath(__file__), me)
    os.makedirs(os.path.join(work, "cache"))
    for rel, _size, _pin, _role in _V414_INPUTS:
        src = _v414_input_path(rel)
        if not os.path.isfile(src):
            continue                     # the check before the computation writes the absence
        dst = os.path.join(work, *rel.split("/"))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if os.path.getsize(src) >= _V414_LINK_FROM:
            try:
                os.link(src, dst)        # the attempt runs without network, so no acquisition rewrites a linked input
                continue
            except OSError:
                pass
        shutil.copyfile(src, dst)
    cache_env = os.environ.pop("TGL_CACHE_DIR", None)
    try:
        name = "um_v414_" + os.path.basename(work)
        spec = importlib.util.spec_from_file_location(name, me)
        mod = importlib.util.module_from_spec(spec)
        sys.modules[name] = mod
        spec.loader.exec_module(mod)
    finally:
        if cache_env is not None:
            os.environ["TGL_CACHE_DIR"] = cache_env
    mod._RITE_CKPT_ON = False
    return work, mod


def _v414_attempt_env():
    return {"TGL_NO_NETWORK": "1", "TGL_VOID_NO_NETWORK": "1",
            "TGL_KERNEL_PREBUILT": os.environ.get("TGL_KERNEL_PREBUILT") or FORMAL_DIR}


def _v414_attempt_close(work):
    """Drops only the attempt's own cache (copies and links); the originals are not touched."""
    shutil.rmtree(os.path.join(work, "cache"), ignore_errors=True)


def _v414_execute(stage, seal, core, mod=None):
    """One isolated stage, against the custodied record: (same identity?, read_as, detail)."""
    if stage == "nucleo":
        b, _ = _qp_beta()
        formal = _v414_embedded_formal_hash(_EMBEDDED_KERNEL_FILES)
        sealed_b = core.get("beta")
        same = bool(formal == seal.get("formal_source_hash") and isinstance(sealed_b, float) and abs(b - sealed_b) <= 1e-15)
        return same, "reread", {"beta": b, "formal_hash_embedded": formal, "executes_only_with_the_rites": True}
    if stage == "kernel":
        mod.materialize_embedded_kernel()
        res = json.loads(json.dumps(mod.verify_tgl_kernel_formalization(), default=str))
        was = core.get("kernel_formalization") or {}
        keys = ("formal_source_hash", "formal_files_sha256", "axiom_coverage_v392", "axiom_report")
        differs = [k for k in keys if not res.get(k) or res.get(k) != was.get(k)]
        done = res.get("all_verified") is True and res.get("lake_build_ok") is True
        return bool(done and not differs), "executed" if done else "not_executed_this_run", {"verdict": res.get("verdict"), "differs": differs}
    if stage == "pilar":
        st = mod.quantum_pillar_start_v384()
        rec = mod.quantum_pillar_finish_v384(st, {"beta": st.get("beta")})
        was = core.get("quantum_pillar_v384") or {}
        done = rec.get("mode") == "COMPUTE" and rec.get("all_verified") is True
        same = bool(done and was.get("all_verified") is True and rec.get("verdict") and rec.get("verdict") == was.get("verdict"))
        return same, "executed" if done else "not_executed_this_run", {"verdict": rec.get("verdict"), "mode": rec.get("mode")}
    return False, "not_executed_this_run", {"error": "UNKNOWN_STAGE"}


def _v414_execute_rites(run, seal, core, work, mod, one):
    """Rites, particles and consolidation through the main path of the attempt's copy. What is not asked (kernel with its
    probes, pillar) comes from the custodied record. Identity: the three hashes and every verdict of the core."""
    import copy
    again = lambda k: copy.deepcopy(core.get(k) or {})
    sub = {"input": (lambda *a: one), "_v414_requested": (lambda: None)}
    if "kernel" not in run:
        sub["verify_tgl_kernel_formalization"] = lambda: again("kernel_formalization")
        sub["verify_witness_rigidity"] = lambda *a, **k: again("witness_rigidity")
        sub["verify_negative_probes"] = lambda *a, **k: again("negative_probes")
        sub["prove_bench_lean_controls"] = lambda *a, **k: again("bench_lean_controls")
        sub["selftest_fail_closed"] = lambda: seal.get("fail_closed_selftest")
    if "pilar" not in run:
        sub["quantum_pillar_start_v384"] = lambda: {"mode": "REREAD"}
        sub["quantum_pillar_previous_v385"] = lambda *a, **k: {}
        sub["quantum_pillar_finish_v384"] = lambda *a, **k: again("quantum_pillar_v384")
        sub["quantum_pillar_reuse_v386"] = lambda *a, **k: again("quantum_pillar_reuse_v386")
        sub["quantum_pillar_reproducibility_v385"] = lambda *a, **k: again("quantum_pillar_reproducibility_v385")
    for k, v in sub.items():
        setattr(mod, k, v)
    try:
        mod._unified_main()
    except SystemExit as e:
        if e.code not in (None, 0):
            return False, {"error": "RUN_STOPPED:%s" % (e.code,)}, {}
    paths = [os.path.join(work, n) for n in ("um_absoluto_selo.json", "um_absoluto.json")]
    if not all(os.path.exists(p) for p in paths):
        return False, {"error": "NO_RESULT"}, {}
    with open(paths[0], "r", encoding="utf-8") as fh:
        now = json.load(fh)
    with open(paths[1], "r", encoding="utf-8") as fh:
        now_core = json.load(fh).get("core") or {}
    keys = ("result_hash", "qg_closure_verdict", "formal_source_hash")
    detail = {k: {"here": now.get(k), "custody": seal.get(k)} for k in keys}
    detail["core_differs"] = _v414_core_differs(now_core, core)
    evidence = _v414_stage_evidence(now_core)
    same = all(now.get(k) and now.get(k) == seal.get(k) for k in keys) and not detail["core_differs"]
    return bool(same), detail, evidence


def _v414_stage_run(req, one="1"):
    """The non-integral opening. Output: always the seal (executed or re-read), or no seal with the point of divergence. Returns the exit code."""
    if req.get("plan"):
        print(json.dumps(_v414_plan(), ensure_ascii=False, indent=2))
        print("VERDICT: PLAN_READ_ONLY__NOTHING_COMPUTED__NO_SEAL_WRITTEN")
        return 0
    if req.get("refused"):
        print("VERDICT: NO_SEAL__STAGE_UNKNOWN_OR_ONLY_IN_THE_INTEGRAL_RUN: %s" % ",".join(req["refused"]))
        return 4
    import tempfile
    out_dir = os.path.join(OUT, "releitura")
    os.makedirs(out_dir, exist_ok=True)
    room = tempfile.mkdtemp(prefix="leitura_", dir=out_dir)
    # what an earlier reading left cannot pass for this one: it is moved aside, not deleted
    for name in _V414_CUSTODY_FILES + ("um_absoluto_leitura.json",):
        p = os.path.join(out_dir, name)
        if os.path.exists(p):
            os.replace(p, os.path.join(room, "anterior_" + name))
    events = os.path.join(room, "um_absoluto_etapas.jsonl")
    got = {}

    def fetch(key, name):
        got[name] = _v414_fetch(key, name)
        return got[name]
    with open(os.path.abspath(__file__), "rb") as fh:
        me = fh.read()
    rec = _v414_reread(me, _EMBEDDED_KERNEL_FILES, verificar, fetch)
    stages = []
    if rec["accepted"]:
        seal = json.loads(got["um_absoluto_selo.json"])
        core = json.loads(got["um_absoluto.json"]).get("core") or {}
        rites, work, mod = None, None, None
        env = _v414_attempt_env()
        old_env = {k: os.environ.get(k) for k in env}
        os.environ.update(env)
        try:
            if set(req["run"]) - {"nucleo"}:
                try:
                    work, mod = _v414_attempt(room)
                    if _v414_sha_path(os.path.join(work, "um.py")) != rec["key"]:
                        raise RuntimeError("the copy is not this program")
                except Exception as e:   # noqa: BLE001
                    rites = (False, {"error": "ATTEMPT:" + repr(e)[:280]}, {})
            if rites is None and any(s_ in req["run"] for s_ in _V414_RITES):
                for s_ in req["run"]:
                    _v414_event(events, stage=s_, event="begin")
                try:
                    rites = _v414_execute_rites(req["run"], seal, core, work, mod, one)
                except Exception as e:   # noqa: BLE001
                    rites = (False, {"error": repr(e)[:300]}, {})
            for s in _V414_STAGES:
                sid = s["id"]
                if sid not in req["run"]:
                    row = {"id": sid, "read_as": "reread", "same_identity": True}
                elif rites is not None:
                    read_as = rites[2].get(sid, "not_executed_this_run")
                    row = {"id": sid, "read_as": read_as, "same_identity": bool(rites[0] and read_as == "executed"), "detail": rites[1]}
                else:
                    _v414_event(events, stage=sid, event="begin")
                    try:
                        same, read_as, detail = _v414_execute(sid, seal, core, mod)
                    except Exception as e:   # noqa: BLE001
                        same, read_as, detail = False, "not_executed_this_run", {"error": repr(e)[:300]}
                    row = {"id": sid, "read_as": read_as, "same_identity": same, "detail": detail}
                stages.append(row)
                _v414_event(events, stage=sid, event="end", read_as=row["read_as"], same_identity=row["same_identity"])
        finally:
            for k, v in old_env.items():
                if v is None:
                    os.environ.pop(k, None)
                else:
                    os.environ[k] = v
            if work:
                _v414_attempt_close(work)
    differs = [s["id"] for s in stages if not s["same_identity"]]
    ok = bool(rec["accepted"] and not differs)
    record = {"schema": "um_absoluto_selo_relido/v1 (v414)", "um_version": UM_VERSION, "key": rec["key"],
              "seal_sha256": rec.get("seal_sha256") if ok else None, "result_hash": rec.get("result_hash") if ok else None,
              "stages": stages, "reading": rec, "differs_at": differs, "folder": os.path.basename(room),
              "verdict": ("SEAL_SAME_KEY_SAME_IDENTITY__EXECUTED_OR_REREAD_PER_STAGE" if ok else
                          "NO_SEAL__IDENTITY_BROKEN_AT_%s" % "_".join(differs).upper() if differs else rec["verdict"])}
    with open(os.path.join(room, "um_absoluto_leitura.json"), "w", encoding="utf-8") as fh:
        json.dump(record, fh, ensure_ascii=False, indent=2)
    if ok:
        for name in _V414_CUSTODY_FILES:
            with open(os.path.join(room, name), "wb") as fh:
                fh.write(got[name])
        # promoted as a set, the seal last
        for name in ("um_absoluto.json", "um_absoluto_selo_acom.json", "um_absoluto_selo.json"):
            os.replace(os.path.join(room, name), os.path.join(out_dir, name))
    shutil.copyfile(os.path.join(room, "um_absoluto_leitura.json"), os.path.join(out_dir, "um_absoluto_leitura.json"))
    print("VERDICT: %s" % record["verdict"])
    for r in rec["reasons"]:
        print("  reason: %s" % r)
    return 0 if ok else 4


# -------- the integral run: the seal is shown only after the selftest and both witnesses
def _v414_seal_tmp():
    return os.path.join(OUT, "um_absoluto_selo.provisorio.json")


def _v414_sidecar_tmp():
    return os.path.join(OUT, "um_absoluto_selo_acom.provisorio.json")


def _v414_clear_provisional():
    """A provisional object of an earlier run cannot pass for this one."""
    for p in (_v414_seal_tmp(), _v414_sidecar_tmp()):
        if os.path.exists(p):
            os.remove(p)


def _v414_expose_seal(selftest):
    """Closes the three objects in provisional names and shows the seal only if the re-reading of these very bytes accepts."""
    prov = {"um_absoluto_selo.json": _v414_seal_tmp(), "um_absoluto.json": os.path.join(OUT, "um_absoluto.json"),
            "um_absoluto_selo_acom.json": _v414_sidecar_tmp()}
    final = [os.path.join(OUT, n) for n in ("um_absoluto_selo_acom.json", "um_absoluto_selo.json")]
    reasons = [] if selftest == "FAIL_CLOSED_SELFTEST_PASSED" else ["SELFTEST_NOT_PASSED"]
    if not reasons:
        try:
            def local(key, name):
                with open(prov[name], "rb") as fh:
                    return fh.read()
            with open(os.path.abspath(__file__), "rb") as fh:
                me = fh.read()
            # first emission: the key comes from the bytes of this very program
            reasons = _v414_reread(me, _EMBEDDED_KERNEL_FILES, verificar, local)["reasons"]
        except Exception as e:   # noqa: BLE001
            reasons = ["WITNESSES:%s" % type(e).__name__]
    if reasons:
        for p in final:
            if os.path.exists(p):
                os.remove(p)             # an older seal cannot pass for this run
        print("\n>>> SEAL_WITHHELD: %s -- nenhum selo exposto nesta rodada <<<" % " . ".join(reasons))
        return False
    os.replace(_v414_sidecar_tmp(), final[0])
    os.replace(_v414_seal_tmp(), final[1])
    print("[selo] exposto depois do autoteste e das duas testemunhas")
    return True
