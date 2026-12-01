"""Separate proposed R5 trial. Parent approval precedes freeze and GPU collection."""
import argparse
from collections import Counter
import itertools
import json
import math
import os
from pathlib import Path
import random
import statistics
import sys
import time

HERE = Path(__file__).resolve().parent
W = HERE.parent
R4 = W / "energy"
sys.path.insert(0,str(R4))
import paired as base
import analysis as replay

FROZEN = HERE / "FROZEN.json"
RAW = HERE / "TIMINGS.jsonl"
RESULT = HERE / "RESULT.json"
R4_PLAN = R4 / "FROZEN_R4.json"
LABELS = ("A0","A1","B")
SEED = 413509025
HORIZON = 8


def plan():
    prior = base.read(R4_PLAN)
    identity = base.sha(R4_PLAN)
    approval = base.read(W/"review/ENERGY_HARNESS_REVIEW_R4.json")
    proposal = base.read(R4/"COLD_MARGIN_CPU_R4.json")
    base.require(approval["status"] == "PASS_CPU_R4_PARA_FREEZE_E_RUN"
                 and base.sha(R4/"COLD_MARGIN_CPU_R4.json") == approval["recibo_autor_sha256"]
                 and identity == proposal["target_freeze_sha256"]
                 and prior["pins"] == approval["pins"] == base.final_pins(), "R4 assets changed")
    rng = random.Random(SEED)
    keys = ["n25_unique","n31_unique"]
    decision = base.read(HERE/"DESIGN_DECISION.json")
    limits = decision["criteria"]
    base.require(decision["status"]=="DESIGN_BEFORE_R5_DATA" and decision["horizon"]==HORIZON
                 and decision["trios_per_cell"]==20 and sorted(decision["cells"])==sorted(keys)
                 and limits==dict(h8_ratio_ci95_upper_max=.90,warm_p95_ratio_max=1.05,
                                  aa_late_early_ci95_range=[1/1.05,1.05],warm_board_energy_ratio_ci95_upper_max=1.0),
                 "Operator design decision changed")
    pools = {k:prior["pools"][k] for k in keys}
    old_hashes = {row["input"] for cell in prior["cells"] for row in [cell["pilot"],*cell["pairs"]]}
    orders6 = list(itertools.permutations(LABELS))
    extra = [("A0","B","A1"),("B","A1","A0")]
    cells = []
    for n,key in enumerate(keys):
        orders = orders6*3 + [tuple(reversed(o)) if n else o for o in extra]
        rng.shuffle(orders)
        counts = Counter(orders)
        base.require(sorted(counts.values())==[3,3,3,3,4,4] and all(
            sorted(Counter(o[pos] for o in orders).values())==[6,7,7] for pos in range(3)), "Unbalanced order")
        base.require(sum(o.index("A0") < o.index("A1") for o in orders)==10,"A/A time-order balance")
        scheduled = []
        for order in [orders6[rng.randrange(6)],*orders]:
            seed = rng.getrandbits(60)
            _,expected,proof = base.packet(pools[key],seed)
            base.require(proof["input"] not in old_hashes and len(expected)==1024,"Old/repeated permutation")
            old_hashes.add(proof["input"])
            scheduled.append(dict(seed=seed,order=list(order),**proof))
        cells.append(dict(key=key,pilot=scheduled[0],pairs=scheduled[1:]))
    rng.shuffle(cells)
    sources = [Path(__file__).resolve(), HERE/"METODO_PROPOSTO.md", HERE/"DESIGN_DECISION.json", R4_PLAN,
               W/"review/ENERGY_HARNESS_REVIEW_R4.json",R4/"COLD_MARGIN_CPU_R4.json"]
    pins = {**prior["pins"], **{str(f):base.sha(f) for f in sources}}
    return dict(schema=5,r4_freeze_sha256=identity,pins=pins,cells=cells,pools=pools,
                guards=prior["guards"],horizon=HORIZON,seed=SEED,
                warm_energy_window_min_s=base.MIN_SECONDS,pilot_target_s=base.TARGET_SECONDS,
                criterion=dict(ci_samples=50000,ci_seed=SEED,upper_amortized=limits["h8_ratio_ci95_upper_max"],
                               upper_warm_p95=limits["warm_p95_ratio_max"], aa_equivalence_ratio=limits["aa_late_early_ci95_range"][1],
                               upper_board_energy_ratio=limits["warm_board_energy_ratio_ci95_upper_max"]),
                timing_unit="One cold count plus the first seven warm counts, fixed before collection; HTTP and native initialization excluded.",
                energy_unit="Gross board J/task and J/formula for the warm measurement window; no cold or process-exclusive energy measurement.")


def arm_name(label):
    base.require(label in LABELS,"Invalid replica")
    return "B" if label=="B" else "A"


def worker(task):
    # In this isolated process only, the R4 worker reads the R5 packet/agenda through its PLAN parameter.
    base.require(task["freeze"]==base.sha(FROZEN),"R5 freeze changed")
    base.PLAN = FROZEN
    label = task["label"]
    result = base.do_worker(dict(task,arm=arm_name(label)))
    return dict(replica=label,**result)


def repetitions(pilot):
    fastest = min(r["wall_ns"]/3e9 for r in pilot.values())
    reps = max(HORIZON-1,math.ceil(base.TARGET_SECONDS/fastest))
    base.require(1<=reps<=1024,"Pilot outside work limits")
    return reps


def contract():
    data = base.local_get("contratos")
    original = base.read(W/"BASELINE.json")
    manifest = next(r["sha256"] for r in original["files"] if Path(r["path"]).name=="canonical_contracts.json")
    canon = original["canonical"]
    base.require(data.get("ok") and data.get("deployment_id")=="B21-v413-GPU2"
                 and data.get("canonical_version")==canon["version"]
                 and data.get("um_py_sha256")==canon["script"]["sha256"]
                 and data.get("seal_sha256")==canon["seal"]["sha256"]
                 and data.get("canonical_manifest_sha256")==manifest,"Live GPU2 binding changed")
    beta = data["alpha"]*math.sqrt(math.e)
    base.require(math.isfinite(beta) and 0<beta<1,"Canonical beta")
    return manifest,beta


def run():
    frozen = base.read(FROZEN)
    base.require(frozen==plan(),"Frozen R5 proposal changed")
    identity = base.sha(FROZEN)
    base.require(not RAW.exists() and not RESULT.exists(),"Preserve previous R5 run")
    # The previous trial has a separate worker. Never overlap this run with it.
    r4_finish = json.loads((R4/"TIMINGS.jsonl").read_bytes().splitlines()[-1])
    base.require(r4_finish.get("kind")=="finish" and r4_finish.get("freeze")==frozen["r4_freeze_sha256"],
                 "R4 trial has not finished")
    manifest,beta = contract()
    base.idle()
    deadline = time.monotonic()+1800
    with RAW.open("xb") as sink:
        def emit(kind,**fields):
            sink.write(base.encoded(dict(kind=kind,**fields))+b"\n")
            sink.flush()
            os.fsync(sink.fileno())
        emit("start",freeze=identity)
        try:
            for c,cell in enumerate(frozen["cells"]):
                reps = 3
                for i,row in enumerate([cell["pilot"],*cell["pairs"]],-1):
                    arms = {}
                    for label in row["order"]:
                        base.require(time.monotonic()<deadline,"Global deadline")
                        task = dict(cell=c,pair=i,label=label,repeats=reps,beta=beta,manifest=manifest,freeze=identity)
                        r = base.supervise(Path(__file__),task,deadline,base.idle)
                        base.require(r["replica"]==label and r["arm"]==arm_name(label),"Comparator changed")
                        arms[label]=r
                        emit("arm",cell=c,triple=i,label=label,result=r)
                    base.require(len({r["layout"] for r in arms.values()})==1,"Unmatched native routes")
                    if i<0:
                        reps = repetitions(arms)
                        emit("repetitions",cell=c,repeats=reps)
                    else:
                        print(f"{cell['key']} trio {i+1:02d}/20",flush=True)
            base.require(base.sha(FROZEN)==identity and frozen["pins"]==plan()["pins"],"Final pin check")
            emit("finish",freeze=identity)
        except BaseException as exc:
            emit("failed",error=str(exc),error_type=type(exc).__name__)
            raise


def compare(series,orders,criterion):
    """Twenty chronological triples; ratios use both baseline replicas symmetrically."""
    def ci(x):
        return replay.paired_ci(x,criterion["ci_seed"],criterion["ci_samples"])
    candidate = [row["B"]/math.sqrt(row["A0"]*row["A1"]) for row in series]
    aa = []
    for row,order in zip(series,orders,strict=True):
        early,late = [label for label in order if label != "B"]
        aa.append(row[late]/row[early])
    def tail(label):
        return replay.quantile(sorted(row[label] for row in series),.95)
    aa_ci = ci(aa)
    margin = criterion["aa_equivalence_ratio"]
    return dict(ratio_median=statistics.median(candidate),ratio_ci95=ci(candidate),
                p95_ratio=tail("B")/math.sqrt(tail("A0")*tail("A1")),
                aa_late_over_early_median=statistics.median(aa),aa_late_over_early_ci95=aa_ci,
                aa_equivalent=1/margin<=aa_ci[0] and aa_ci[1]<=margin,
                aa_median_abs_log_ratio=statistics.median(abs(math.log(x)) for x in aa),
                aa_p95_abs_log_ratio=replay.quantile(sorted(abs(math.log(x)) for x in aa),.95),
                favorable_triples=sum(r<1 for r in candidate),
                p95_by_replica={k:tail(k) for k in LABELS},
                medians_by_replica={k:statistics.median(row[k] for row in series) for k in LABELS})


def summarize(triples,criterion):
    base.require(len(triples)==20,"Incomplete triple series")
    orders = [tuple(row) for row in triples]
    base.require(all(set(o)==set(LABELS) for o in orders) and
                 sum(o.index("A0")<o.index("A1") for o in orders)==10,"Triple identities/order imbalance")
    base.require(all(len(r["request_ns"])>=HORIZON-1 for row in triples for r in row.values()),
                 "Missing warm requests for the horizon")
    def measure(fn):
        return compare([{k:fn(row[k]) for k in LABELS} for row in triples],orders,criterion)
    cold = measure(lambda r:r["cold_ns"]/1e6)
    warm = measure(lambda r:statistics.mean(r["request_ns"][:HORIZON-1])/1e6)
    warm_tails = {label:replay.quantile(sorted(t/1e6 for row in triples
                  for t in row[label]["request_ns"][:HORIZON-1]),.95) for label in LABELS}
    warm_tail_ratio = warm_tails["B"]/math.sqrt(warm_tails["A0"]*warm_tails["A1"])
    session = measure(lambda r:(r["cold_ns"]+sum(r["request_ns"][:HORIZON-1]))/1e6)
    time_pass = (session["ratio_ci95"][1]<=criterion["upper_amortized"]
                 and warm_tail_ratio<=criterion["upper_warm_p95"] and session["aa_equivalent"])
    visibility = {}
    for label in LABELS:
        data = [row[label]["process_activity"] for row in triples]
        visibility[label] = dict(statuses=dict(Counter(x["status"] for x in data)),
                                 windows_with_foreign_activity=sum(bool(x["foreign_active_pids"]) for x in data),
                                 observed_pids=sorted({pid for x in data for pid in x["foreign_active_pids"]}))
    energy = dict(verdict="INDEFINIDO_JANELA",nonincrease=False,eligible_triples=sum(
        all(r["energy"] is not None for r in row.values()) for row in triples))
    if energy["eligible_triples"]==20:
        task = measure(lambda r:r["energy"]["board_j_per_task"])
        ok = task["ratio_ci95"][1]<=criterion["upper_board_energy_ratio"]
        energy.update(board_j_per_task=task,median_board_j_per_formula={k:v/1024 for k,v in task["medians_by_replica"].items()},
                      verdict="NAO_AUMENTO_OBSERVADO" if ok else "NAO_AUMENTO_NAO_DEMONSTRADO",nonincrease=ok)
    qualifies = time_pass and energy["nonincrease"]
    return dict(eligible_for_runtime_review=qualifies,
                verdict="ELEGIVEL_PARA_REVISAO" if qualifies else "CRITERIOS_NAO_SATISFEITOS",
                exact_completed_triples=len(triples),cold_ms=cold,warm_ms=warm,amortized_session_ms=session,
                warm_p95_ms=warm_tails,warm_p95_ratio=warm_tail_ratio,time_criteria_pass=time_pass,
                shared_desktop_energy=energy,concurrency=visibility,horizon=HORIZON)


def analyze():
    frozen=base.read(FROZEN)
    identity=base.sha(FROZEN)
    base.require(frozen==plan(),"Frozen bytes or design changed")
    events=iter(json.loads(line) for line in RAW.read_bytes().splitlines())
    def event(kind):
        row=next(events)
        base.require(row["kind"]==kind,"Missing or reordered "+kind)
        return row
    base.require(event("start")["freeze"]==identity,"Start identity")
    uuid=base.read(R4/"NVML_CAPABILITIES.json")["device"]["uuid"]
    cells={}
    for c,cell in enumerate(frozen["cells"]):
        triples=[]
        reps=3
        for i,row in enumerate([cell["pilot"],*cell["pairs"]],-1):
            arms={}
            for label in row["order"]:
                e=event("arm")
                r=e["result"]
                base.require((e["cell"],e["triple"],e["label"],r["replica"])==(c,i,label,label),"Wrong triple/replica")
                replay.validate(r,arm_name(label),row,reps,i>=0,uuid)
                arms[label]=r
            base.require(len({r["layout"] for r in arms.values()})==1,"Different routes")
            if i<0:
                reps=repetitions(arms)
                row_reps=event("repetitions")
                base.require(row_reps["cell"]==c and row_reps["repeats"]==reps,"Pilot mismatch")
            else:
                triples.append(arms)
        cells[cell["key"]]=summarize(triples,frozen["criterion"])
    base.require(event("finish")["freeze"]==identity and next(events,None) is None,"Incomplete or extra events")
    return dict(schema=5,freeze=identity,raw=base.sha(RAW),cells=cells)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation",choices=["draft","freeze","run","_worker","analyze"])
    op=parser.parse_args().operation
    if op=="draft":
        proposal=plan()
        print(json.dumps({c["key"]:dict(Counter("/".join(r["order"]) for r in c["pairs"])) for c in proposal["cells"]}))
    elif op=="freeze":
        base.create(FROZEN,plan())
    elif op=="run":
        run()
    elif op=="_worker":
        print(json.dumps(worker(json.load(sys.stdin)),allow_nan=False))
    else:
        base.create(RESULT,analyze())
