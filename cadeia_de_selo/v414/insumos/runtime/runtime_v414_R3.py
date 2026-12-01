# -*- coding: utf-8 -*-
# v414 runtime R3 that enters the program: the article section, the registers, the external inputs checked before the
# computation, and the seal shown only at the end. The program does not read any published key: that is the interface's.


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


def _v414_sha256(b):
    return hashlib.sha256(b).hexdigest()


def _v414_sha_path(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def _v414_embedded_formal_hash(embedded):
    """The formal hash of exactly what this file embeds (same rule as sha256_directory)."""
    keep = {}
    for rel, text in embedded.items():
        if rel.endswith(".lean") or rel.rsplit("/", 1)[-1] in ("lakefile.toml", "lean-toolchain", "README.md", "lake-manifest.json"):
            keep[rel] = _v414_sha256(text.encode("utf-8"))
    h = hashlib.sha256()
    for rel in sorted(keep):
        h.update(rel.encode("utf-8"))
        h.update(keep[rel].encode("utf-8"))
    return h.hexdigest()


# -------- the external inputs: checked before the computation, listed after it
def _v414_input_path(rel):
    """`cache/...` under the cache; `casa:...` an absolute path of this house, read in place; otherwise beside the program."""
    if rel.startswith("cache/"):
        return os.path.join(CACHE, *rel[6:].split("/"))
    if rel.startswith("casa:"):
        return os.path.normpath(rel[5:])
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
    for key in sorted(_QP_PREREG):   # the pillar's pre-registration, read when the pillar closes
        f = _QP_PREREG[key]
        try:
            got = _v414_sha_path(f["path"])
            state = "same" if got == f["sha256"] else "different"
        except OSError:
            got, state = None, "absent"
        rows.append({"rel": "preregistro_pilar:%s" % key, "sha256": got, "expected": f["sha256"], "state": state, "role": "preregistro"})
    for table, role in ((_V392_FONTES, "fonte"), (_V392_VERBATINS2, "verbatim")):
        for key in sorted(table):
            f = table[key]
            if not (isinstance(f, dict) and f.get("arquivo") and f.get("sha256")):
                continue
            try:
                got = _v414_sha_path(f["arquivo"])
                state = "same" if got == f["sha256"] and (f.get("bytes") is None or os.path.getsize(f["arquivo"]) == f["bytes"]) else "different"
            except OSError:
                got, state = None, "absent"
            rows.append({"rel": "%s:%s" % (role, key), "sha256": got, "expected": f["sha256"], "state": state, "role": role})
    differs = [r["rel"] for r in rows if r["state"] != "same"]
    return {"rows": rows, "n": len(rows), "differs": differs, "all_same": bool(rows) and not differs,
            "scope": "the inputs found by tracing the main path; it does not prove consumption"}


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
                "consumption_not_traced": True, "verdict": "EXTERNAL_INPUTS_LISTED__CHECKED_BY_SHA256__SOME_BYTES_ALSO_EMBEDDED"}
    except Exception as e:   # noqa: BLE001
        return {"verdict": "EXTERNAL_INPUTS_NOT_LISTED__RUNTIME_ERROR", "error": repr(e)[:300]}


# -------- the kernel: what is embedded, by path and by bytes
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


def _v414_lean_library_ready():
    """The built Mathlib is in the packages: its root olean is non-trivial and the library has its oleans (offline guard)."""
    lib = os.path.join(FORMAL_DIR, ".lake", "packages", "mathlib", ".lake", "build", "lib", "lean")
    root = os.path.join(lib, "Mathlib.olean")
    try:
        if not (os.path.isfile(root) and os.path.getsize(root) > 64 * 1024):
            return False
        n = 0
        for _dp, _dn, fn in os.walk(os.path.join(lib, "Mathlib")):
            n += sum(1 for f in fn if f.endswith(".olean"))
            if n >= 1000:
                return True
        return False
    except OSError:
        return False


# -------- the seal: closed in provisional names, shown only after the selftest and both witnesses, by the run's own bytes
_V414_SEAL_OBJECTS = ("um_absoluto_selo.json", "um_absoluto.json", "um_absoluto_selo_acom.json")
_V414_SEAL_REQUIRED = ("um.py", "um_absoluto_manifest.md", "um_absoluto.json", "um_absoluto_forma_canonica.md", "um_absoluto_pt.tex",
                       "um_absoluto_en.tex", "um_absoluto_pt.pdf", "um_absoluto_en.pdf", "fig_escada_qg.pdf", "fig_banda_beta.pdf",
                       "fig_piso_vazios.pdf", "fig_cadeia_inscricao.pdf", "tgl_kernel_proof_manifest.json", "um_absoluto_pilar_quantico.json")
_V414_T0 = None   # set when the run starts; artifacts older than it are not of this run


def _v414_at(obj, *path):
    for k in path:
        obj = obj.get(k) if isinstance(obj, dict) else None
    return obj


def _v414_cross_check(seal, doc, formal, version):
    """Seal, core and program must say the same thing: the fields are required, and an absence is a refusal."""
    bad = []
    rh, gate = seal.get("result_hash"), seal.get("qg_closure_verdict")
    if not (isinstance(version, str) and version and seal.get("um_version") == version):
        bad.append("VERSION_IS_NOT_THE_PROGRAMS")
    if not (isinstance(rh, str) and len(rh) == 64 and set(rh) <= set("0123456789abcdef")):
        bad.append("RESULT_HASH_ABSENT")
    elif not (_v414_at(doc, "result_hash_before_external_comparison") == rh == _v414_at(doc, "verdict", "result_hash")):
        bad.append("RESULT_HASH_IS_NOT_THE_CORES")
    if not (isinstance(gate, str) and gate and _v414_at(doc, "core", "qg_closure", "gate", "verdict") == gate):
        bad.append("GATE_IS_NOT_THE_CORES")
    if _v414_at(doc, "core", "kernel_formalization", "formal_source_hash") != formal:
        bad.append("FORMAL_HASH_IS_NOT_THE_CORES")
    if seal.get("fail_closed_selftest") != "FAIL_CLOSED_SELFTEST_PASSED":
        bad.append("SELFTEST_NOT_PASSED")
    return bad


def _v414_verify_local(self_bytes, objs, folder, embedded, verify_witness, version, t0=None):
    """The run checks its own fresh objects, on this disk, before showing the seal. Nothing is fetched."""
    reasons = []
    try:
        seal = json.loads(objs["um_absoluto_selo.json"])
        witness = {o["nome"]: o for o in json.loads(objs["um_absoluto_selo_acom.json"])["objetos"]}
        pins = seal["sha256"]
        formal = seal["formal_source_hash"]
        if not isinstance(pins, dict):
            raise TypeError("sha256")
    except Exception as e:   # noqa: BLE001
        return ["SEAL_MALFORMED:%s" % type(e).__name__]
    if pins.get("um.py") != _v414_sha256(self_bytes):
        reasons.append("KEY_IS_NOT_THIS_PROGRAM")
    if formal != _v414_embedded_formal_hash(embedded):
        reasons.append("FORMAL_HASH_IS_NOT_THE_EMBEDDED_ONE")
    if set(pins) != set(_V414_SEAL_REQUIRED):
        reasons.append("ARTIFACT_SET_IS_NOT_THE_CONTRACTS")
    for name, pin in sorted(pins.items()):
        if name == "um.py":
            continue
        if pin in ("MISSING_THIS_RUN", "NOT_THIS_RUN"):
            reasons.append("ARTIFACT_NOT_THIS_RUN:" + name)
            continue
        try:
            same = _v414_sha_path(os.path.join(folder, name)) == pin
        except OSError:
            same = False
        if not same:
            reasons.append("ARTIFACT_IS_NOT_THE_PINNED_ONE:" + name)
        elif t0 is not None and os.path.getmtime(os.path.join(folder, name)) < t0:
            reasons.append("ARTIFACT_NOT_PRODUCED_THIS_RUN:" + name)
    if not reasons:
        try:
            doc = json.loads(objs["um_absoluto.json"])
            reasons += _v414_cross_check(seal, doc, formal, version)
            emitted = set(_v414_at(doc, "core", "figures", "emitted") or [])
            reasons += ["FIGURE_NOT_EMITTED_THIS_RUN:" + n for n in sorted(pins) if n.startswith("fig_") and n not in emitted]
        except Exception as e:   # noqa: BLE001
            reasons.append("CORE_MALFORMED:%s" % type(e).__name__)
    for name, data in (("um.py", self_bytes), ("um_absoluto.json", objs["um_absoluto.json"]),
                       ("um_absoluto_selo.json", objs["um_absoluto_selo.json"])):
        w = witness.get(name)
        if not w:
            reasons.append("SECOND_WITNESS_ABSENT:" + name)
        elif w.get("sha256") != _v414_sha256(data):
            reasons.append("FIRST_WITNESS_DIFFERS:" + name)
        else:
            try:
                ok = verify_witness(data, w).get("ok") is True
            except Exception:   # noqa: BLE001
                ok = False
            if not ok:
                reasons.append("SECOND_WITNESS_DIFFERS:" + name)
    return reasons


def _v414_seal_tmp():
    return os.path.join(OUT, "um_absoluto_selo.provisorio.json")


def _v414_sidecar_tmp():
    return os.path.join(OUT, "um_absoluto_selo_acom.provisorio.json")


def _v414_clear_provisional():
    """Before anything changes: a provisional object of an earlier run is dropped, and the seal shown by an earlier run is
    moved aside (never deleted), so it cannot stand beside outputs that this run is about to rewrite."""
    globals()["_V414_T0"] = time.time()
    # the seal and every output of the contract are moved aside (never deleted): what stands in the folder when the seal is
    # closed was produced in this run. The program itself stays; so does the canonical form, which is also read as an input.
    aside = ["um_absoluto_selo.json", "um_absoluto_selo_acom.json"] + [n for n in _V414_SEAL_REQUIRED
                                                                        if n not in ("um.py", "um_absoluto_forma_canonica.md")]
    dest = lambda name, st: os.path.join(OUT, "%s.anterior_%s%s" % (os.path.splitext(name)[0], st, os.path.splitext(name)[1]))
    stamp = "%s_%d" % (time.strftime("%Y%m%d_%H%M%S"), os.getpid())
    n_ = 0
    while any(os.path.exists(dest(x, stamp)) for x in aside):
        n_ += 1
        stamp = "%s_%d_%d" % (time.strftime("%Y%m%d_%H%M%S"), os.getpid(), n_)   # a name no earlier run used, for every item
    moved = []
    for name in aside:
        p = os.path.join(OUT, name)
        if os.path.exists(p):
            os.rename(p, dest(name, stamp))   # rename refuses to overwrite an existing destination
            moved.append(name)
    if moved:
        print("[v414] da rodada anterior, postos de lado: %s" % ", ".join(moved))
    for p in (_v414_seal_tmp(), _v414_sidecar_tmp(), os.path.join(OUT, "um_absoluto_selo_acom.json.tmp")):   # only after the earlier seal is aside
        if os.path.exists(p):
            os.remove(p)


def _v414_expose_seal(selftest):
    """Shows the seal only if the selftest passed and the run's own objects pass every check above."""
    prov = {"um_absoluto_selo.json": _v414_seal_tmp(), "um_absoluto.json": os.path.join(OUT, "um_absoluto.json"),
            "um_absoluto_selo_acom.json": _v414_sidecar_tmp()}
    reasons = [] if selftest == "FAIL_CLOSED_SELFTEST_PASSED" else ["SELFTEST_NOT_PASSED"]
    if not reasons:
        try:
            objs = {}
            for name, p in prov.items():
                with open(p, "rb") as fh:
                    objs[name] = fh.read()
            with open(os.path.abspath(__file__), "rb") as fh:
                me = fh.read()
            reasons = _v414_verify_local(me, objs, OUT, _EMBEDDED_KERNEL_FILES, verificar, UM_VERSION, _V414_T0)
        except Exception as e:   # noqa: BLE001
            reasons = ["OBJECTS:%s" % type(e).__name__]
    if reasons:
        print("\n>>> SEAL_WITHHELD: %s -- nenhum selo exposto nesta rodada <<<" % " . ".join(reasons[:12]))
        return False
    os.replace(_v414_sidecar_tmp(), os.path.join(OUT, "um_absoluto_selo_acom.json"))
    os.replace(_v414_seal_tmp(), os.path.join(OUT, "um_absoluto_selo.json"))
    print("[selo] exposto depois do autoteste e das duas testemunhas")
    return True
