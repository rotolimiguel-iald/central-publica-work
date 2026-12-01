"""Build DELIVERY.json from verified receipts. No deployment, HTTP, GPU or mission writes."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import re
import sys
from tempfile import NamedTemporaryFile
from urllib.parse import quote

W = Path(__file__).resolve().parent
EXP = W.parent / "rtx5090_lotes_v413_20261121"
UNIT = "F9.BANCADA_GPU_SELECTOR_V413"
PLAN = W / "release/R2/PLAN.json"
HELPERS = W / "deployment_helpers"


def require(ok, label):
    if not ok:
        raise ValueError(label)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def digest(obj):
    return sha(json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode())


class Evidence:
    def __init__(self):
        self.refs = {}

    def read(self, path, expected=None, *, binary=False):
        path = (W / path).resolve()
        require(path.is_relative_to(W) or path.is_relative_to(EXP), "evidence outside mission/experiment")
        raw = path.read_bytes()
        pin = sha(raw)
        key = Path(os.path.relpath(path, W)).as_posix()
        ref = {"path": key, "href": quote(key, safe="/"), "sha256": pin, "bytes": len(raw)}
        require(expected is None or pin == expected, f"pin differs: {key}")
        require(self.refs.setdefault(key, ref) == ref, f"evidence changed: {key}")
        return pin if binary else json.loads(raw)

    def pin(self, path):
        return self.read(path, binary=True)

    def recheck(self):
        for key, ref in self.refs.items():
            self.read(key, ref["sha256"], binary=True)


def latest(paths):
    def revision(p):
        match = re.search(r"(?:^|_)R(\d+)(?:_|$)", p.stem, re.I)
        return int(match[1]) if match else 0
    require(paths, "missing final review")
    highest = max(map(revision, paths))
    candidates = [p for p in paths if revision(p) == highest]
    require(len(candidates) == 1, "ambiguous latest review: " + ", ".join(p.name for p in candidates))
    return candidates[0]


def positive(review, name):
    value = review.get("veredito") or review.get("verdict") or review.get("status", "")
    require(re.match(r"^(PASS|APROVAD[OA]|APT[OA]|LIBERAD[OA])(?:_|$)", value)
            and not any(k in value for k in ("REQUER_CORRECAO", "PENDENTE", "PARCIAL", "BLOQUEADO")), name)
    return value


def review_chain(e):
    delta = e.read("REVIEW_PLAN_R2.json")
    positive(delta, "release R2 review")
    for item in delta["planos_aprovados"] + [delta["plano_app"]]:
        e.read(item["path"], item["sha256"])
    core = e.read("REVIEW.json", delta["revisao_base"]["sha256"])
    positive(core, "selector and integration review")
    for name in ("selector/SELECTOR_V1.json", "selector/sat_exact.py", "GPU_STAGING_R1.json",
                 "integration/DELIVERY.json", "BASELINE.json", "TEST_CASES.json"):
        e.read(name, core["fontes"][name]["sha256"], binary=True)
    helpers = e.read("GIBBS_DEPLOY_REVIEW.json", delta["parecer_dos_helpers"]["sha256"])
    positive(helpers, "installation helper review")
    for name in ("deploy_bancada.py", "iniciar_persistente.py"):
        e.read(HELPERS/name, helpers["helper_sha256"][name], binary=True)
    app_path = latest(list(HELPERS.glob("APP_RELEASE_REVIEW*.json")))
    app = e.read(app_path)
    app_result = positive(app, "latest app review")
    e.read("deploy_app.py", app["sha256"]["deploy_app.py"], binary=True)
    e.read("release/APP_PLAN.json", app["sha256"]["APP_PLAN.json"])

    fix_path = latest(list(W.glob("GIBBS_LOGON_FIX_R*.json")))
    fix = e.read(fix_path)
    positive(fix, "scheduler builder staging review")
    registrar = e.pin(HELPERS/"registrar_logon.ps1")
    require(fix["sha256"] == registrar, "scheduler builder reviewed different bytes")
    sched_path = latest(list(HELPERS.glob("SCHEDULER_NORMALIZATION_REVIEW*.json")))
    sched = e.read(sched_path)
    sched_result = positive(sched, "latest scheduler review")
    require(sched["registrador_sha256"] == registrar, "independent scheduler script pin")
    attempt = fix["tentativa"]
    require(re.fullmatch("[0-9a-f]{32}", attempt), "scheduler attempt")
    enabled = e.read(HELPERS/"scheduler_receipts"/(attempt + "_ENABLED_VERIFIED.json"))
    require(enabled["attempt"] == attempt and enabled["state"] == "ENABLED_VERIFIED" and
            enabled["launcher_sha256"] == fix["launcher_sha256"] == delta["atual"]["sha256"], "scheduler activation")
    return core["resultados"], {"app": app_result, "app_review": app_path.name,
                               "scheduler": sched_result, "scheduler_review": sched_path.name}


def measurements(result, ids, cases):
    rows = [cases[k] for k in ids]
    require(result["ok"] is True and result["origin"] == "v413", "selector receipt")
    require(result["input_sha256"] == digest([r["formula"] for r in rows]), "formula order/pin")
    require(len(rows) == len(result["results"]) and rows, "result cardinality")
    for actual, ref in zip(result["results"], rows):
        require(type(actual["K"]) is int and type(actual["j"]) is int and
                (actual["K"], actual["j"]) == (ref["K"], 4 * ref["K"]), "CPU K/j mismatch")
    ms = result["timing_ms"]["request"]
    require(type(ms) in (int, float) and math.isfinite(ms) and ms >= 0, "internal request time")
    return {"evaluations": len(ids), "distinct_source_ids": len(set(ids)),
            "n": sorted({r["formula"]["n"] for r in rows}),
            "modes": dict(Counter(row["mode"] for row in result["results"])), "count_request_ms": ms}


def assemble(e):
    reviewed, approvals = review_chain(e)
    plan = e.read(PLAN)
    files = {Path(r["destination"]): r for r in plan["files"]}
    require(len(files) == len(plan["files"]) == 10, "ten distinct R2 destinations")
    installed = e.read("INSTALLED_VERIFICATION_R2.json")
    checks = installed["checks"]
    require(installed["status"] == "PASS" and installed["plan_sha256"] == e.pin(PLAN)
            and installed["baseline_sha256"] == e.pin("BASELINE.json") and all(c["ok"] is True for c in checks.values()),
            "installed verification PASS with R2 pins")
    for path, spec in files.items():
        item = checks["installed/" + str(path)]
        require(item["actual"] == spec["after"] and item["bytes"] == spec["bytes"], "installed " + path.name)
    baseline = e.read("BASELINE.json")
    preserved = [r for r in baseline["files"] if Path(r["path"]) not in files]
    for r in preserved:
        require(checks["preserved/" + r["path"]]["actual"] == r["sha256"], "preserved baseline")
    sections = checks["preserved_manifest_sections"]
    require(set(sections["observed"]) == {"canonical", "contracts", "sources", "sincronizacao"} and
            sections["observed"] == sections["expected"], "preserved science sections")
    endpoints = ("18777/api/contratos", "18777/api/sat/status", "18777/api/atividades",
                 "8082/login", "8081/health", "18081/health")
    require(all(checks[k]["http"] == 200 for k in endpoints) and checks["same_listener_process"]["ok"] is True
            and checks["scheduler"]["ok"] is True, "health/listener/scheduled task")
    task = e.read("LOGON_TASK_TEST.json")
    last_run = task["task_after"]
    require(task["status"] == "PASS" and last_run["enabled"] is True and type(last_run["last_result"]) is int
            and last_run["last_result"] == 0 and last_run["last_run"] != task["task_before"]["last_run"]
            and task["after"]["state"] == "listening" and task["after"] == task["before"], "actual scheduled task run")
    identity = checks["18777/api/contratos"]["identity"]
    bench = e.read("release/BANCADA_DEPLOYED.json")
    require(bench["outcome"] == "verified" and bench["plan_sha256"] == e.pin("release/R2/BANCADA_PLAN.json")
            and bench["new_contract"] == identity, "Bancada deployment binding")
    restart = e.read("release/APP_RESTART.json")
    require(restart["status"] == "PASS" and restart["http_status"] == 200 and restart["new_web_pid"] != restart["old_web_pid"],
            "app restart")
    require(e.read("release/APP_INSTALLED.json")["plan_sha256"] == e.pin("release/APP_PLAN.json"), "app installation binding")

    cases = {r["source_id"]: r for r in e.read("TEST_CASES.json")["cases"]}
    staging = e.read("GPU_STAGING_R1.json")
    require(staging["status"] == "PASS" and staging["source"]["sha256"] == e.pin("selector/sat_exact.py")
            and staging["cases_sha256"] == e.pin("TEST_CASES.json"), "staging GPU inputs")
    staging_batches = [measurements(r["result"], r["ids"], cases) for r in staging["records"]]
    staging_count = sum(x["evaluations"] for x in staging_batches)
    require(staging_count == staging["count_checks"] == reviewed["codigos_K_e_j_conferidos"], "reviewed staging count")

    live_paths = [p for p in W.glob("LIVE_PROBE_R*.json") if re.fullmatch(r"LIVE_PROBE_R\d+", p.stem, re.I)]
    live_path = latest(live_paths)
    previous = {p.name: e.read(p)["status"] for p in live_paths if p != live_path}
    live = e.read(live_path)
    require(live["status"] == "PASS" and live["common_role"]["status"] == "FORBIDDEN"
            and live["cases_sha256"] == staging["cases_sha256"], "latest live probe")
    status = live["sat_status"]
    require(status["ok"] is True and status["mode"] == "auto"
            and all(status["canonical_at_delivery"].get(k) == v for k,v in identity.items())
            and status["policy_sha256"] == checks["18777/api/sat/status"]["policy_sha256"], "live selector identity")
    limits = status["limits"]
    require((limits["n_min"], limits["n_max"], limits["max_formulas"]) == (0, 24, 64), "supported counts")
    batches = []
    live_ids = set()
    for route in live["routes"]:
        rid, ledger = route["route_id"], route["ledger"]
        require(route["plan_status"] == "PLANNED" and route["read_status"] == ledger["state"] == "COMPLETED"
                and route["reload"]["route_id"] == ledger["record"]["id"] == rid and route["reload"]["extra_posts"] == 0,
                "live route and reload")
        received, = [event["body"] for event in ledger["events"] if event["state"] == "RESULT_RECEIVED"]
        result = received["result"]
        require(received["sha256"] == digest(result) == route["reload"]["result_sha256"]
                and result["policy_sha256"] == status["policy_sha256"], "live result pin")
        batches.append({"route_id": rid, **measurements(result, route["source_ids"], cases)})
        live_ids.update(route["source_ids"])
    require([b["evaluations"] for b in batches] == [1,64] and batches[1]["n"] == [24]
            and live["http"].count("POST /api/sat/count") == len(batches), "live batches and POST count")

    experiment = e.read(EXP/"DELIVERY.json")
    require(experiment["status"] == "MEASURED_EXACT_COUNTS_AND_REVIEWED", "kernel experiment")
    for name in ("KERNEL_REVIEW.json", "FRONTIER_REVIEW.json", "FAST_REVIEW.json", "FAST_METHOD_REVIEW.json"):
        fact = e.read(EXP/name)
        require(fact.get("veredito", "").startswith(("LIBERADO_", "APROVADO_", "APTO_")), name)
    for name in ("FAST_RESULT_REVIEW.json", "FAST_RESULT_METHOD.json"):
        ref = experiment["reviews"][name]
        fact = e.read(EXP/name, ref["sha256"])
        require(positive(fact, name) == ref["verdict"], name)
    require(e.pin(EXP/"FAST_RESULT_REVIEW.json") == status["evidence"]["sha256"], "deployed experiment evidence")
    for name, pin in status["dll_sha256"].items():
        e.read(EXP/name, pin, binary=True)
    e.pin("integration/live_probe.py")
    e.pin("integration/verify_installed.py")
    e.pin("SESSION_REFERENCE.json")
    live_count = sum(x["evaluations"] for x in batches)
    return {
        "status":"DEPLOYED_AND_VERIFIED", "unit":UNIT, "requirement":"integrar", "reference":"SESSION_REFERENCE.json",
        "utc":datetime.now(timezone.utc).isoformat(), "installed_destinations":len(files),
        "science":{"preserved_baseline_files":len(preserved), "preserved_manifest_sections":sections["observed"],
                   "canonical":identity, "gate_effect":"NONE"},
        "reviews":approvals, "services_http":{k:checks[k]["http"] for k in endpoints},
        "app_restart":{"status":restart["status"], "old_pid":restart["old_web_pid"], "new_pid":restart["new_web_pid"]},
        "bancada_deployment_outcome":bench["outcome"],
        "scheduler":{**checks["scheduler"],"activation_receipt":"ENABLED_VERIFIED",
                     "on_demand_test":task["status"],"last_result":last_run["last_result"],
                     "preserved_pid":task["after"]["pid"],"last_run":last_run["last_run"]},
        "selector":{"public_mode":"auto","app_access":"operator_only","n_min":limits["n_min"],"n_max":limits["n_max"],
                    "max_formulas":limits["max_formulas"],"dll_sha256":status["dll_sha256"]},
        "measurements":{"staging_gpu_evaluations":staging_count,"staging_batches":staging_batches,
                        "staging_distinct_source_ids":len({k for r in staging["records"] for k in r["ids"]}),
                        "live_http_evaluations":live_count,"live_batches":batches,"live_distinct_source_ids":len(live_ids),
                        "live_post_count":len(batches),"live_probe":live_path.name,"prior_live_receipts":previous,
                        "time_scope":"count_request_ms mede o interior de sat_exact.count; latência HTTP ponta a ponta fora da medição.",
                        "cpu_selector_tests":reviewed["testes_cpu_seletor"],
                        "mock_integration_tests":reviewed["testes_integracao_simulada"]},
        "availability":{"web_ios_android":"Backend comum. Nenhum recurso de cliente mudou; nova build dispensada.",
                        "mcp":"Ferramentas disponíveis em processo MCP novo. Sessões residentes anteriores sem recarga.",
                        "startup":"Tarefa de logon limitado de rotol configurada e executada sob demanda. Login físico e reinício do Windows fora do ensaio.",
                        "app_probe":"Identidade de operador em fixture, HTTP real e mapa temporário. Login real no chat fora do ensaio."},
        "limits":["Sem mudança de firmware ou clocks.", "Ganho depende da fórmula e do lote. Sem alegação de aceleração universal."],
        "drafts":{"memory_deposit":{"state":"DRAFT","unit":UNIT,"statute":"REAL","source":"DELIVERY.json",
                                   "summary":f"{len(files)} destinos verificados. {staging_count} avaliações em staging e {live_count} via HTTP."},
                  "route":{"state":"DRAFT","unit":UNIT,"requirement":"integrar","source":"DELIVERY.json",
                           "steps":["sat_status","bench_plan","bench_run","bench_result","reload"]}},
        "evidence":dict(sorted(e.refs.items()))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    target = W/"DELIVERY.json"
    require(not target.exists(), "DELIVERY.json already exists; original preserved")
    evidence = Evidence()
    delivery = assemble(evidence)
    payload = (json.dumps(delivery, indent=2, ensure_ascii=False, allow_nan=False) + "\n").encode()
    with NamedTemporaryFile(dir=W, prefix=".delivery-", delete=False) as temp:
        temp_path = Path(temp.name)
    try:
        with temp_path.open("wb") as out:
            out.write(payload)
            out.flush()
            os.fsync(out.fileno())
        require(temp_path.read_bytes() == payload, "temporary delivery mismatch")
        evidence.recheck()
        os.link(temp_path, target)  # Atomic create; concurrent/existing delivery wins without overwrite.
    finally:
        temp_path.unlink(missing_ok=True)
    print(target, sha(payload))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        sys.exit(f"Entrega não publicada: {exc}")
