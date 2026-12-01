"""Post-install SAT probe. Usage: python -B live_probe.py OUTPUT.json"""
import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import time

W = Path(__file__).resolve().parents[1]
APP = Path("C:/IALD/projetos_pyhton/IALD")
BENCH = Path("C:/IALD/Bancada_Um")
SMALL = "n01/small_130"
NEGATIVE = "n31_mixed_outside_envelope"


class ProbeFailure(Exception):
    pass


def require(condition, message):
    if not condition:
        raise ProbeFailure(message)


class ArtifactStore:
    def __init__(self, root):
        self.root = root

    def ingest(self, user, name, raw):
        key = hashlib.sha256(raw).hexdigest()
        (self.root / key).write_bytes(raw)
        return {"id": key, "filename": name, "sha256": key, "bytes": len(raw)}

    def expand(self, response):
        if response.get("coverage") == "PARTIAL_SUMMARY_FULL_ARTIFACT":
            return json.loads((self.root / response["artifact"]["id"]).read_bytes())
        return response


def test_batches(status, rows, report):
    identity = status["canonical_at_delivery"]
    manifest_raw = (BENCH / "canonical_contracts.json").read_bytes()
    require(identity["deployment_id"] == "B21-v413-GPU2" and identity["canonical_version"] == "v413"
            and hashlib.sha256(manifest_raw).hexdigest() == identity["canonical_manifest_sha256"], "live GPU2 identity")
    path = BENCH / "bancada/sat_exact.py"
    code, = [r for r in json.loads(manifest_raw)["code"] if BENCH / r["path"] == path]
    require(hashlib.sha256(path.read_bytes()).hexdigest() == code["sha256"], "installed reader pin")
    spec = importlib.util.spec_from_file_location("probe_installed_sat", path)
    reader = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = reader
    spec.loader.exec_module(reader)
    cfg = reader._configuration()
    require(cfg["policy_sha256"] == status["policy_sha256"] and cfg["evidence"] == status["evidence"]
            and cfg["dll_sha256"] == status["dll_sha256"] and len(cfg["rules"]) == status["limits"]["approved_cells"],
            "live policy and installed configuration differ")
    plan = json.loads((W / "release/PLAN.json").read_bytes())
    result_path = (W / plan.get("result_path", "RESULT.json")).resolve()
    require(result_path.is_relative_to(W), "experiment path")
    raw = result_path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == plan["result_sha256"]
            and all(r["evidence_sha256"] == plan["result_sha256"] for r in cfg["rules"]), "policy/result binding")
    freeze_raw = (result_path.parent / "FROZEN.json").read_bytes()
    require(hashlib.sha256(freeze_raw).hexdigest() == json.loads(raw)["plan_sha256"], "experiment freeze")
    frozen = json.loads(freeze_raw)
    catalog = frozen.get("formulas", [])
    for case in catalog:
        key = case["id"]
        formula = {"n":case["n"], "clauses":case["clauses"]}
        require(hashlib.sha256(json.dumps(formula, sort_keys=True, separators=(",",":")).encode()).hexdigest()
                == case["formula_sha256"] and case["j"] == 4*case["K"], "frozen reference")
        if key in rows:
            require(rows[key]["K"] == case["K"] and rows[key]["formula"] == formula, "CPU catalog drift")
        else:
            rows[key] = dict(case, formula=formula, timed=False)
    cells = {c["key"]: c for c in frozen["configs"]}
    yield "small", [SMALL], None
    for n, size, stratum in ((24,64,"corpus"), (25,128,"corpus"), (26,128,"corpus"),
                             (31,1024,"corpus"), (31,1024,"unique")):
        label = f"batch{size}_n{n}" + ("_unique" if stratum == "unique" else "")
        candidates = []
        if n <= status["limits"]["n_max"] and size <= status["limits"]["max_formulas"]:
            pool = [k for k,v in rows.items() if v["n"] == n and v["timed"]]
            if n == 24:
                candidates.append((pool * size)[:size])
            else:
                matches = sorted((c for c in cells.values() if c["n"] == n and c.get("stratum","corpus") == stratum
                                  and c["batch"] <= size
                                  and size % c["batch"] == 0), key=lambda c: -c["batch"])
                for cell in matches:
                    if not any(rule["n"] == n and rule["batch"] == cell["batch"] for rule in cfg["rules"]):
                        continue
                    pair = cell["pairs"][0]
                    ids = pair["ids"] if "ids" in pair else [catalog[i]["id"] for i in pair["case_indices"]]
                    candidates.append(ids * (size // cell["batch"]))
                if stratum == "corpus" and any(rule["n"] == n for rule in cfg["rules"]):
                    candidates.append((pool * size)[:size])
        for ids in candidates:
            selected = [rows[k]["formula"] for k in ids]
            parsed, _, _ = reader._normalize({"formulas": selected}, "auto")
            bound = reader._request_bound(size, sum(len(s.masks) for s in parsed), sum(s.literals for s in parsed))
            try:
                groups = reader._plan(parsed, "auto", cfg["rules"], bound)
            except ValueError as exc:
                if "calibra" not in str(exc).lower():
                    raise
                continue
            require(len(ids) == size and sorted(s.index for _, _, grp in groups for s in grp) == list(range(size)),
                    "dry-plan coverage")
            if n == 31:
                sizes = [len(grp) for _, _, grp in groups]
                require(all(mode == "C" for mode, _, _ in groups), "n31 exact C method")
                require(sizes == ([64]*16 if stratum == "unique" else [1024]), "n31 measured stratum dispatch")
            if size == 128:
                require([(mode,len(grp)) for mode,_,grp in groups] == [("C",64)]*2, "capacity64 dispatch")
            yield label, ids, [(mode, [s.index for s in grp]) for mode, _, grp in groups]
            break
        else:
            report["routes"].append(dict(label=label, status="BLOCKED_BY_POLICY_FOR_FIXTURE", posts=0))
    ids = ["n31/monotone", "n31/high_unit_1"]
    selected = [rows[k]["formula"] for k in ids]
    require(selected[1] == {"n":31, "clauses":[[31]]}, "negative fixture identity")
    parsed, _, _ = reader._normalize({"formulas":selected}, "auto")
    bound = reader._request_bound(2, sum(len(s.masks) for s in parsed), sum(s.literals for s in parsed))
    try:
        reader._plan(parsed, "auto", cfg["rules"], bound)
    except ValueError as exc:
        require("sem calibração aprovada" in str(exc).lower(), "unexpected dry refusal")
    else:
        raise ProbeFailure("out-of-envelope fixture unexpectedly admitted")
    yield NEGATIVE, ids, None


def probe(report, root):
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(APP))
    import iald_bench_catalog as catalog
    import iald_operator_bench as operator

    require(all(Path(m.__file__).resolve().parent == APP for m in (catalog, operator)), "production import")
    raw = (W / "corpus/CASES.json").read_bytes()
    report["cases_sha256"] = hashlib.sha256(raw).hexdigest()
    reference = json.loads((W / "corpus/CPU_VERIFICATION.json").read_bytes())
    require(reference["status"] == "PASS" and reference["cases_sha256"] == report["cases_sha256"], "CPU reference")
    rows = {r["id"]: dict(r,formula={"n":r["n"],"clauses":r["clauses"]}) for r in json.loads(raw)["cases"]}
    require(rows[SMALL]["n"] == rows[SMALL]["K"] == 1, "small reference")
    store = ArtifactStore(root)

    def bridge(privileged):
        role = {"admin": privileged, "classe_usuario": "operador" if privileged else "usuario"}
        user = "luiz" if privileged else "fixture-common"
        require(operator.is_operator(role, user) is privileged, "role fixture")
        return operator.OperatorBench(root, user, lambda _: role, store, catalog, bench=root / "empty-history")

    wire = report["http"] = []
    # Observe actual stdlib HTTP sends and permit only one count per planned route.
    posts_allowed = 0
    def audit(event, args):
        if event == "http.client.connect":
            require(args[1:] == ("127.0.0.1", 18777), "unexpected HTTP peer")
        if event == "http.client.send":
            line = args[1].split(b"\r\n", 1)[0]
            if line.endswith(b" HTTP/1.1"):
                method, path, _ = line.decode("ascii").split()
                require((method, path) in {("GET", "/api/sat/status"), ("POST", "/api/sat/count")}, "unexpected HTTP route")
                wire.append(method + " " + path)
                require(wire.count("POST /api/sat/count") <= posts_allowed, "unexpected or repeated POST")
    sys.addaudithook(audit)

    query = {"operation": "sat_status", "parameters": {}}
    report["common_role"] = bridge(False).execute("bench_query", query)
    require(report["common_role"]["status"] == "FORBIDDEN" and not wire, "common role guard")
    manager = bridge(True)
    common = bridge(False)
    for tool in ("bench_capabilities", "bench_plan", "bench_run", "bench_result"):
        require(common.execute(tool, {}).get("status") == "FORBIDDEN" and not wire, "common role " + tool)
    caps = store.expand(manager.execute("bench_capabilities", {}))["sat_exact"]
    routing = operator.routing_context({"admin":True,"classe_usuario":"operador"}, "luiz")
    require(operator.routing_context({}, "fixture-common") is None and routing["bench_families"]["sat"]
            and {"bench_query","bench_plan","bench_run","bench_result"} <= {x["function"]["name"] for x in operator.TOOLS}
            and caps["status"] == "sat_status" and caps["operation"] == "sat_count" and caps["selection"] == "auto",
            "operator catalog and JEV routing context")
    report["backend_jev_fixture"] = dict(sat=caps, routing_sat=routing["bench_families"]["sat"], common_forbidden=True)
    report["sat_status"] = store.expand(manager.execute("bench_query", query))
    require(report["sat_status"].get("mode") == "auto" and wire == ["GET /api/sat/status"], "live status")
    limits = report["sat_status"]["limits"]
    require(caps["n_max"] == limits["n_max"] == 31 and caps["max_formulas"] == limits["max_formulas"] == 1024,
            "app/status bounds")
    for label, ids, expected_groups in test_batches(report["sat_status"], rows, report):
        formulas = [rows[k]["formula"] for k in ids]
        plan = dict(operation="sat_count", parameters={"formulas": formulas},
                    objective="Sonda local " + label, hypothesis="K e j coincidem com a referência CPU.",
                    falsifier="Divergência em qualquer posição do lote.")
        entry = {"label": label, "source_ids": ids, "expected_K": [rows[k]["K"] for k in ids]}
        report["routes"].append(entry)
        if label == "small":
            prior = len(wire)
            denied = common.execute("bench_plan", plan)
            manual = manager.execute("bench_plan", {**plan, "parameters":{"formulas":formulas,"mode":"C"}})
            require(denied.get("status") == "FORBIDDEN" and manual.get("status") == "BENCH_REFUSED"
                    and len(wire) == prior, "role or manual-selector plan bypass")
            report["admission_guards"] = dict(common_valid_plan="FORBIDDEN", manual_selector="BENCH_REFUSED", requests=0)
        planned = manager.execute("bench_plan", plan)
        entry["plan_status"] = planned.get("status")
        require(entry["plan_status"] == "PLANNED", "bench_plan " + label)
        route = entry["route_id"] = planned["route_id"]
        prior = len(wire)
        for name in ("bench_run","bench_result"):
            require(common.execute(name, {"route_id":route}).get("status") == "FORBIDDEN", "common role on actual route")
        require(len(wire) == prior, "common role emitted request")
        posts_allowed += 1
        entry["run"] = manager.execute("bench_run", {"route_id": route})
        deadline = time.monotonic() + 6 * catalog.HTTP_TIMEOUT_SECONDS
        while True:
            reply = store.expand(manager.execute("bench_result", {"route_id": route, "wait_seconds": 20}))
            if reply.get("status") != "RUNNING" or time.monotonic() >= deadline:
                break
        entry["read_status"] = reply.get("status")
        entry["ledger"] = manager.ledger().get(route)
        if label == NEGATIVE:
            events = entry["ledger"]["events"]
            expected = dict(code="SAT_ADMISSION_REFUSED", http_status=422, retry=False)
            require(reply.get("status") == entry["ledger"]["state"] == "FAILED"
                    and events[-1]["body"] == expected and not any(e["state"]=="RESULT_RECEIVED" for e in events),
                    "specific 422 admission refusal with no partial result")
            require(wire.count("POST /api/sat/count") == posts_allowed, "missing admission request")
            fresh = bridge(True)
            reused = fresh.execute("bench_plan", plan)
            blocked = fresh.execute("bench_run", {"route_id":route})
            require(reused.get("status")=="REUSED" and reused.get("route_id")==route
                    and blocked.get("status")=="FAILED" and wire.count("POST /api/sat/count")==posts_allowed,
                    "refused route replay")
            entry["reload"] = dict(route_id=route,status="FAILED",extra_posts=0)
            continue
        require(entry["read_status"] == entry["ledger"]["state"] == "COMPLETED", "bench_result " + label)
        received, = [e["body"] for e in entry["ledger"]["events"] if e["state"] == "RESULT_RECEIVED"]
        result = received["result"]
        require(reply["result_sha256"] == received["sha256"] == operator.digest(result), "result digest")
        require(result["input_sha256"] == operator.digest(formulas), "input digest")
        require(result["canonical_at_delivery"]["deployment_id"] == "B21-v413-GPU2"
                and result["policy_sha256"] == report["sat_status"]["policy_sha256"], "result policy drift")
        require([(r["K"], r["j"]) for r in result["results"]] == [(k, 4*k) for k in entry["expected_K"]], "K/j " + label)
        require(all(type(r["K"]) is int and type(r["j"]) is int for r in result["results"]), "integer outputs")
        actual_groups = [(g["mode"], g["indices"]) for g in result["groups"]]
        require(expected_groups is None or actual_groups == expected_groups, "installed dispatch differs from live policy")
        entry["group_sizes"] = dict(Counter(f"{mode}/{len(indices)}" for mode, indices in actual_groups))
        require(wire.count("POST /api/sat/count") == posts_allowed, "missing or repeated count")
        fresh = bridge(True)
        reused = fresh.execute("bench_plan", plan)
        require(reused.get("status") == "REUSED" and reused.get("route_id") == route, "route reuse")
        duplicate = store.expand(fresh.execute("bench_run", {"route_id": route}))
        require(duplicate.get("route_id") == route and duplicate.get("status") == "COMPLETED"
                and duplicate.get("result_sha256") == received["sha256"], "duplicate run changed result")
        reread = store.expand(fresh.execute("bench_result", {"route_id": route}))
        require(reread.get("status") == "COMPLETED" and reread.get("result_sha256") == received["sha256"]
                and reread.get("text") == reply["text"] and wire.count("POST /api/sat/count") == posts_allowed, "reload")
        entry["reload"] = dict(route_id=route, status=reread["status"], result_sha256=reread["result_sha256"], extra_posts=0)
    require(all(any(e["label"] == label and e.get("read_status") == "COMPLETED" for e in report["routes"])
                for label in ("small","batch64_n24","batch128_n25","batch128_n26","batch1024_n31","batch1024_n31_unique")),
            "required measured-policy probe blocked or incomplete")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("outpath", type=Path)
    outpath = (W / parser.parse_args().outpath).resolve()
    if not outpath.is_relative_to(W) or outpath.suffix.lower() != ".json":
        parser.error("Use a new JSON output inside the mission workspace")
    report = dict(status="FAIL", scope="HTTP real; identidade autenticada simulada, SQLite e artefatos temporários.",
                  started_utc=datetime.now(timezone.utc).isoformat(), routes=[])
    with outpath.open("x", encoding="utf-8") as output:
        try:
            with TemporaryDirectory(prefix="iald-sat-probe-") as tmp:
                probe(report, Path(tmp))
            report["status"] = "PASS"
        except Exception as exc:
            report["error"] = str(exc) if isinstance(exc, ProbeFailure) else type(exc).__name__
        finally:
            report["finished_utc"] = datetime.now(timezone.utc).isoformat()
            json.dump(report, output, ensure_ascii=False, indent=2, allow_nan=False)
    print(report["status"], outpath)
    sys.exit(0 if report["status"] == "PASS" else 1)
