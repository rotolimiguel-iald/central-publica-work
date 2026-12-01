"""Post-install SAT probe. Usage: python -B live_probe.py OUTPUT.json"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import time

W = Path(__file__).resolve().parents[1]
APP = Path("C:/IALD/projetos_pyhton/IALD")
SMALL = "ACurvaEAEstado.prefixoPos"
N24 = ("disjoint_pairs_24", "equal_pairs_24")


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


def probe(report, root):
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(APP))
    import iald_bench_catalog as catalog
    import iald_operator_bench as operator

    require(all(Path(m.__file__).resolve().parent == APP for m in (catalog, operator)), "production import")
    raw = (W / "TEST_CASES.json").read_bytes()
    report["cases_sha256"] = hashlib.sha256(raw).hexdigest()
    rows = {r["source_id"]: r for r in json.loads(raw)["cases"]}
    require(rows[SMALL]["formula"] == {"n": 1, "clauses": [[1]]} and rows[SMALL]["K"] == 1, "small reference")
    require(all(rows[k]["formula"]["n"] == 24 for k in N24), "n24 reference")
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
    report["sat_status"] = store.expand(manager.execute("bench_query", query))
    require(report["sat_status"].get("mode") == "auto" and wire == ["GET /api/sat/status"], "live status")
    for label, ids in (("small", [SMALL]), ("batch64_n24", list(N24) * 32)):
        formulas = [rows[k]["formula"] for k in ids]
        plan = dict(operation="sat_count", parameters={"formulas": formulas},
                    objective="Sonda local " + label, hypothesis="K e j coincidem com a referência CPU.",
                    falsifier="Divergência em qualquer posição do lote.")
        entry = {"source_ids": ids, "expected_K": [rows[k]["K"] for k in ids]}
        report["routes"].append(entry)
        planned = manager.execute("bench_plan", plan)
        entry["plan_status"] = planned.get("status")
        require(entry["plan_status"] == "PLANNED", "bench_plan " + label)
        route = entry["route_id"] = planned["route_id"]
        posts_allowed += 1
        entry["run"] = manager.execute("bench_run", {"route_id": route})
        deadline = time.monotonic() + 6 * catalog.HTTP_TIMEOUT_SECONDS
        while True:
            reply = store.expand(manager.execute("bench_result", {"route_id": route, "wait_seconds": 20}))
            if reply.get("status") != "RUNNING" or time.monotonic() >= deadline:
                break
        entry["read_status"] = reply.get("status")
        entry["ledger"] = manager.ledger().get(route)
        require(entry["read_status"] == entry["ledger"]["state"] == "COMPLETED", "bench_result " + label)
        received, = [e["body"] for e in entry["ledger"]["events"] if e["state"] == "RESULT_RECEIVED"]
        result = received["result"]
        require(reply["result_sha256"] == received["sha256"] == operator.digest(result), "result digest")
        require(result["input_sha256"] == operator.digest(formulas), "input digest")
        require([(r["K"], r["j"]) for r in result["results"]] == [(k, 4*k) for k in entry["expected_K"]], "K/j " + label)
        require(wire.count("POST /api/sat/count") == posts_allowed, "missing or repeated count")
        fresh = bridge(True)
        reused = fresh.execute("bench_plan", plan)
        require(reused.get("status") == "REUSED" and reused.get("route_id") == route, "route reuse")
        reread = store.expand(fresh.execute("bench_result", {"route_id": route}))
        require(reread.get("status") == "COMPLETED" and reread.get("result_sha256") == received["sha256"]
                and reread.get("text") == reply["text"] and wire.count("POST /api/sat/count") == posts_allowed, "reload")
        entry["reload"] = dict(route_id=route, status=reread["status"], result_sha256=reread["result_sha256"], extra_posts=0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("outpath", type=Path)
    outpath = parser.parse_args().outpath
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
