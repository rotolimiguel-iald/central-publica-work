"""CPU-only replay of a complete, pinned paired run."""
import json
import math
import random
import statistics

import paired as p
from board_meter import board_interval


def quantile(sorted_samples, fraction):
    i = (len(sorted_samples)-1)*fraction
    lower = int(i)
    return sorted_samples[lower] + (i-lower)*(sorted_samples[math.ceil(i)]-sorted_samples[lower])


def paired_ci(values, seed, count):
    rng = random.Random(seed)
    draws = sorted(statistics.median(rng.choices(values, k=len(values))) for _ in range(count))
    return [quantile(draws, .025), quantile(draws, .975)]


def validate(r, arm, pair, reps, measured, uuid):
    p.require(r["arm"] == arm and r["input"] == pair["input"] and r["oracle"] == pair["oracle"]
              and r["repeats"] == reps and r["formulas"] == reps*1024, "Input/oracle/work mismatch")
    times = r["request_ns"]
    p.require(len(times)==reps and all(type(x) is int and x>0 for x in times)
              and 0 < sum(times) <= r["wall_ns"] < 90e9 and r["cold_ns"]>0
              and 0 < r["peak_bytes"] <= 512<<20 and 0 <= r["max_kernel_ms"] <= 500,
              "Invalid timing or guards")
    a,b = r["marks"]
    p.require(a["uuid"]==b["uuid"]==uuid and
              a["before_ns"]<=a["after_ns"]<=b["before_ns"]<=b["after_ns"]
              and b["before_ns"]-a["after_ns"] >= r["wall_ns"]
              and a["energy_mj"]<=b["energy_mj"], "Invalid NVML marks")
    reason = p.window_reason(a,b,r["wall_ns"]) if measured else "PILOTO"
    p.require(r["energy_exclusion"]==reason, "Energy eligibility mismatch")
    enough = reason is None
    if enough:
        energy = board_interval(a,b,r["formulas"])
        energy["board_j_per_task"] = energy["board_j"]/reps
        p.require(r["energy"] == energy, "Energy replay differs")
    else:
        p.require(r["energy"] is None, "Invalid short/pilot energy")
    p.require(math.isclose(r["formulas_per_s"],r["formulas"]*1e9/r["wall_ns"]), "Throughput mismatch")
    p.require(len(r["health"])==2 and all(0 < s["temperature_c"] < 80 and s["free_bytes"] >= 2<<30
              for s in r["health"]), "Physical guard receipt")
    activity = r["process_activity"]
    start,end = activity["scope_us"]
    p.require(start<end and len(r["compute_processes"])==2, "Missing process observations")
    foreign = sorted({s["pid"] for s in activity["rows"] if s["pid"]!=activity["worker_pid"]
                      and start <= s["stamp_us"] <= end and any(0<s[k]<=100 for k in ("sm","mem","encode","decode"))})
    p.require(foreign==activity["foreign_active_pids"], "Process activity replay mismatch")
    return enough


def summarize(pairs, criterion):
    median = statistics.median
    stats = {}
    for arm in "AB":
        data = [row[arm] for row in pairs]
        all_times = sorted(ns/1e6 for r in data for ns in r["request_ns"])
        cold = sorted(r["cold_ns"]/1e6 for r in data)
        stats[arm] = dict(median_request_ms=median(all_times), p95_request_ms=quantile(all_times,.95),
                          cold_control=dict(median_ms=median(cold), p95_ms=quantile(cold,.95), samples=len(cold)),
                          median_formulas_per_s=median(r["formulas_per_s"] for r in data))
    cold_ratios = [row["B"]["cold_ns"]/row["A"]["cold_ns"] for row in pairs]
    cold_report = dict(paired_median_ratio=median(cold_ratios),
                       ratio_ci95=paired_ci(cold_ratios,criterion["seed"],criterion["resamples"]),
                       faster_pairs=sum(x<1 for x in cold_ratios),
                       scope="Fresh host preparation after native initialization. No cold energy verdict.")
    activity = [r["process_activity"] for pair in pairs for r in pair.values()]
    visibility = dict(statuses=sorted({a["status"] for a in activity}),
                      windows_with_samples=sum(bool(a["rows"]) for a in activity),
                      windows_with_foreign_activity=sum(bool(a["foreign_active_pids"]) for a in activity))
    visibility["windows_with_worker_sample"] = sum(any(s["pid"]==a["worker_pid"] for s in a["rows"])
                                                   for a in activity if a["status"]=="ok")
    latency = [sum(row["B"]["request_ns"])/sum(row["A"]["request_ns"]) for row in pairs]
    wall = [row["B"]["wall_ns"]/row["A"]["wall_ns"] for row in pairs]
    l_ci, w_ci = [paired_ci(vector,criterion["seed"],criterion["resamples"]) for vector in (latency,wall)]
    tail = stats["B"]["p95_request_ms"]/stats["A"]["p95_request_ms"]
    speedup = l_ci[1] <= criterion["speedup_max_latency_ci95_ratio"] and tail <= criterion["max_latency_p95_ratio"]
    cold_pass = cold_report["ratio_ci95"][1] <= criterion["cold_max_latency_ci95_ratio"]
    runtime = speedup and cold_pass and visibility["windows_with_foreign_activity"] == 0
    timing = dict(eligible_for_runtime_review=runtime, robust_latency_gain_at_least_5pct=speedup,
                  cold_nonregression=cold_pass, latency_ratio_ci95=l_ci, p95_request_ratio=tail,
                  full_window_ratio_ci95=w_ci)
    if any(r["energy"] is None for pair in pairs for r in pair.values()):
        reasons = sorted({r["energy_exclusion"] for pair in pairs for r in pair.values() if r["energy"] is None})
        return dict(verdict="INDEFINIDO_"+"_".join(reasons), metrics=stats, cold_control=cold_report,
                    process_visibility=visibility, eligible_for_joint_review=False, eligible_for_energy_policy_review=False, **timing)
    for arm in "AB":
        data = [r[arm]["energy"] for r in pairs]
        for metric in ("board_j","board_j_per_task","board_j_per_formula"):
            stats[arm]["median_"+metric] = median(r[metric] for r in data)
    gain = [1-row["B"]["energy"]["board_j"]/row["A"]["energy"]["board_j"] for row in pairs]
    e_ci = paired_ci(gain,criterion["seed"],criterion["resamples"])
    positive = sum(g>0 for g in gain)
    passed = (positive >= criterion["positives"] and e_ci[0] >= criterion["min_energy_ci95_lower_fraction"]
              and l_ci[1] <= criterion["max_latency_ci95_upper_ratio"]
              and tail <= criterion["max_latency_p95_ratio"])
    gross = "ECONOMIA_BRUTA_COM_LATENCIA_PRESERVADA" if passed else "CRITERIO_NAO_ATINGIDO"
    verdict = gross
    if visibility["windows_with_foreign_activity"]:
        verdict = "INDEFINIDO_ATIVIDADE_CONCORRENTE"
    elif visibility["windows_with_worker_sample"] != len(activity):
        verdict = "INDEFINIDO_ATRIBUICAO_CONCORRENCIA"
    return dict(verdict=verdict, gross_board=gross, **timing,
                eligible_for_energy_policy_review=(passed and verdict==gross),
                eligible_for_joint_review=(passed and verdict==gross and runtime),
                metrics=stats, cold_control=cold_report, process_visibility=visibility,
                paired_median_energy_saving=median(gain), energy_ci95=e_ci, positive=positive)


def analyze():
    plan = p.read(p.PLAN)
    identity = p.sha(p.PLAN)
    p.require(plan["pins"]==p.final_pins(), "Pinned evidence changed")
    events = iter(json.loads(line) for line in p.RAW.read_bytes().splitlines())
    def event(kind):
        row = next(events)
        p.require(row["kind"]==kind, "Missing/reordered event: "+kind)
        return row
    p.require(event("start")["freeze"]==identity, "Initial freeze mismatch")
    results = {}
    uuid = p.read(p.HERE / "NVML_CAPABILITIES.json")["device"]["uuid"]
    for c,cell in enumerate(plan["cells"]):
        p.require(sorted(row["order"] for row in cell["pairs"]) == ["AB"]*10+["BA"]*10, "Unbalanced design")
        pairs = []
        reps = 3
        for i, pair in enumerate([cell["pilot"], *cell["pairs"]], -1):
            arms = {}
            for arm in pair["order"]:
                row = event("arm")
                p.require((row["cell"],row["pair"],row["arm"])==(c,i,arm), "Wrong paired order")
                r = row["result"]
                validate(r,arm,pair,reps,i>=0,uuid)
                arms[arm]=r
            p.require(arms["A"]["layout"]==arms["B"]["layout"], "Layout mismatch")
            if i==-1:
                reps = math.ceil(p.TARGET_SECONDS/min(r["wall_ns"]/3e9 for r in arms.values()))
                recurrence = event("repetitions")
                p.require(recurrence["cell"]==c and recurrence["repeats"]==reps, "Work sizing changed")
            else:
                pairs.append(arms)
        results[cell["key"]]=summarize(pairs,plan["criterion"])
    p.require(event("finish")["freeze"]==identity and next(events,None) is None, "Incomplete/extra events")
    return dict(schema=1, freeze=identity, raw=p.sha(p.RAW), cells=results,
                scope="Gross board energy over validated warm repeated requests at the captured limit. Cold latency separate. No system energy or exclusive client attribution.")
