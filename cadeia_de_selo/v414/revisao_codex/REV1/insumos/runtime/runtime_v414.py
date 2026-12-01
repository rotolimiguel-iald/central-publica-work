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
                     "here": "reread" if missing else "execute"})
    return {"schema": "um_absoluto_plano/v1 (v414)", "um_version": UM_VERSION, "machine": have, "stages": rows,
            "integral_run_possible": all(not r["missing_here"] for r in rows), "computes_nothing": True, "writes_no_seal": True}


def _v414_event(path, **kw):
    kw["t"] = time.strftime("%Y-%m-%dT%H:%M:%S")
    with open(path, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(kw, ensure_ascii=False) + "\n")


def _v414_execute(stage, seal):
    """Executes one stage and compares it with the custodied seal: (same identity?, detail)."""
    if stage == "nucleo":
        b, _ = _qp_beta()
        formal = _v414_embedded_formal_hash(_EMBEDDED_KERNEL_FILES)
        return formal == seal.get("formal_source_hash"), {"beta": b, "formal_hash_embedded": formal}
    if stage == "kernel":
        materialize_embedded_kernel()
        res = verify_tgl_kernel_formalization()
        same = bool(res.get("all_verified") is True and res.get("formal_source_hash") == seal.get("formal_source_hash"))
        return same, {"verdict": res.get("verdict"), "formal_source_hash": res.get("formal_source_hash")}
    if stage == "pilar":
        st = quantum_pillar_start_v384()
        rec = quantum_pillar_finish_v384(st, {"beta": st.get("beta")})
        sealed = (seal.get("quantum_pillar_v384") or {}).get("verdict")
        return bool(rec.get("verdict")) and rec.get("verdict") == sealed, {"verdict": rec.get("verdict"), "mode": rec.get("mode")}
    return False, {"error": "UNKNOWN_STAGE"}


def _v414_execute_rites(run, seal, core, work, one):
    """Rites, particles and consolidation through the program's own main path, writing in `work`. What is not asked
    (kernel, pillar) comes from the custodied record. Identity of an executed run: world hash, gate and formal hash."""
    import copy
    g = globals()
    again = lambda k: copy.deepcopy(core.get(k) or {})
    sub = {"OUT": work, "input": (lambda *a: one), "_v414_requested": (lambda: None)}
    if "kernel" not in run:
        sub["verify_tgl_kernel_formalization"] = lambda: again("kernel_formalization")
        sub["prove_bench_lean_controls"] = lambda *a, **k: again("bench_lean_controls")
        sub["selftest_fail_closed"] = lambda: seal.get("fail_closed_selftest")
    if "pilar" not in run:
        sub["quantum_pillar_start_v384"] = lambda: {"mode": "REREAD"}
        sub["quantum_pillar_previous_v385"] = lambda *a, **k: {}
        sub["quantum_pillar_finish_v384"] = lambda *a, **k: again("quantum_pillar_v384")
        sub["quantum_pillar_reuse_v386"] = lambda *a, **k: again("quantum_pillar_reuse_v386")
        sub["quantum_pillar_reproducibility_v385"] = lambda *a, **k: again("quantum_pillar_reproducibility_v385")
    absent = object()
    keep = {k: g.get(k, absent) for k in sub}
    made = os.path.join(work, "um_absoluto_selo.json")
    if os.path.exists(made):
        os.remove(made)      # only what this function wrote before, inside its own work folder
    g.update(sub)
    try:
        _unified_main()
    except SystemExit as e:
        if e.code not in (None, 0):
            return False, {"error": "RUN_STOPPED:%s" % (e.code,)}
    finally:
        for k, v in keep.items():
            if v is absent:
                g.pop(k, None)
            else:
                g[k] = v
    if not os.path.exists(made):
        return False, {"error": "NO_RESULT"}
    with open(made, "r", encoding="utf-8") as fh:
        now = json.load(fh)
    keys = ("result_hash", "qg_closure_verdict", "formal_source_hash")
    detail = {k: {"here": now.get(k), "custody": seal.get(k)} for k in keys}
    return all(now.get(k) and now.get(k) == seal.get(k) for k in keys), detail


def _v414_stage_run(req, one="1"):
    """The non-integral opening. Output: always the seal (executed or re-read), or no seal with the point of divergence. Returns the exit code."""
    if req.get("plan"):
        print(json.dumps(_v414_plan(), ensure_ascii=False, indent=2))
        print("VERDICT: PLAN_READ_ONLY__NOTHING_COMPUTED__NO_SEAL_WRITTEN")
        return 0
    if req.get("refused"):
        print("VERDICT: NO_SEAL__STAGE_UNKNOWN_OR_ONLY_IN_THE_INTEGRAL_RUN: %s" % ",".join(req["refused"]))
        return 4
    out_dir = os.path.join(OUT, "releitura")
    os.makedirs(out_dir, exist_ok=True)
    events = os.path.join(out_dir, "um_absoluto_etapas.jsonl")
    got = {}

    def fetch(key, name):
        got[name] = _v414_fetch(key, name)
        return got[name]
    rec = _v414_reread(open(os.path.abspath(__file__), "rb").read(), _EMBEDDED_KERNEL_FILES, verificar, fetch)
    stages = []
    if rec["accepted"]:
        seal = json.loads(got["um_absoluto_selo.json"])
        rites = None
        if any(s_ in req["run"] for s_ in _V414_RITES):
            work = os.path.join(out_dir, "execucao")
            os.makedirs(work, exist_ok=True)
            for s_ in req["run"]:
                _v414_event(events, stage=s_, event="begin", read_as="executed")
            try:
                core = json.loads(got["um_absoluto.json"]).get("core") or {}
                rites = _v414_execute_rites(req["run"], seal, core, work, one)
            except Exception as e:   # noqa: BLE001
                rites = (False, {"error": repr(e)[:300]})
        for s in _V414_STAGES:
            if s["id"] in req["run"] and rites is not None:
                # executed inside the main path: the identity is the one of that run
                row = {"id": s["id"], "read_as": "executed", "same_identity": rites[0], "detail": rites[1]}
            elif s["id"] in req["run"]:
                _v414_event(events, stage=s["id"], event="begin", read_as="executed")
                try:
                    same, detail = _v414_execute(s["id"], seal)
                except Exception as e:   # noqa: BLE001
                    same, detail = False, {"error": repr(e)[:300]}
                row = {"id": s["id"], "read_as": "executed", "same_identity": same, "detail": detail}
            else:
                row = {"id": s["id"], "read_as": "reread", "same_identity": True}
            stages.append(row)
            _v414_event(events, stage=s["id"], event="end", read_as=row["read_as"], same_identity=row["same_identity"])
    differs = [s["id"] for s in stages if not s["same_identity"]]
    ok = bool(rec["accepted"] and not differs)
    record = {"schema": "um_absoluto_selo_relido/v1 (v414)", "um_version": UM_VERSION, "key": rec["key"],
              "seal_sha256": rec.get("seal_sha256") if ok else None, "result_hash": rec.get("result_hash") if ok else None,
              "stages": stages, "reading": rec, "differs_at": differs,
              "verdict": ("SEAL_SAME_KEY_SAME_IDENTITY__EXECUTED_OR_REREAD_PER_STAGE" if ok else
                          "NO_SEAL__IDENTITY_BROKEN_AT_%s" % "_".join(differs).upper() if differs else rec["verdict"])}
    if ok:
        for name in _V414_CUSTODY_FILES:
            p = os.path.join(out_dir, name)
            with open(p + ".tmp", "wb") as fh:
                fh.write(got[name])
            os.replace(p + ".tmp", p)
    with open(os.path.join(out_dir, "um_absoluto_leitura.json"), "w", encoding="utf-8") as fh:
        json.dump(record, fh, ensure_ascii=False, indent=2)
    print("VERDICT: %s" % record["verdict"])
    for r in rec["reasons"]:
        print("  reason: %s" % r)
    return 0 if ok else 4


def _v414_external_inputs():
    """The external inputs that stood beside this run, by sha256: what the single file does not carry. Failure is written, never silenced."""
    try:
        rows = []
        for dp, dn, fn in os.walk(CACHE):
            dn.sort()
            for nm in sorted(fn):
                p = os.path.join(dp, nm)
                rel = os.path.relpath(p, CACHE).replace("\\", "/")
                top = rel.split("/")[0]
                if top in ("tlm_memo", "checkpoints") or rel == "CHAIN_OF_CUSTODY.json":
                    kind = "generated"
                elif nm.lower().endswith(".json"):
                    kind = "reread"
                else:
                    kind = "data"
                try:
                    h = hashlib.sha256()
                    with open(p, "rb") as fh:
                        for chunk in iter(lambda: fh.read(1 << 22), b""):
                            h.update(chunk)
                    rows.append({"cache": rel, "bytes": os.path.getsize(p), "sha256": h.hexdigest(), "read_as": kind})
                except OSError as e:
                    rows.append({"cache": rel, "error": type(e).__name__})
        pins = []
        for k in sorted(_V392_FONTES):
            ok, why, _ = _v392_fonte_bytes(k)
            pins.append({"source": k, "sha256": _V392_FONTES[k].get("sha256"), "read_as": "reread" if ok else "unreadable", "detail": why})
        agg = hashlib.sha256(json.dumps([[r.get("cache"), r.get("sha256")] for r in rows], sort_keys=True).encode("utf-8")).hexdigest()
        return {"cache": rows, "sources": pins, "cache_aggregate_sha256": agg, "n_cache": len(rows), "n_sources": len(pins),
                "verdict": "EXTERNAL_INPUTS_LISTED__DATA_IS_NOT_INSIDE_THE_SINGLE_FILE"}
    except Exception as e:   # noqa: BLE001
        return {"verdict": "EXTERNAL_INPUTS_NOT_LISTED__RUNTIME_ERROR", "error": repr(e)[:300]}
