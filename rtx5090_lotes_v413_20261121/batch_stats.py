"""Paired statistics; the schedule, not speed, determines which runs are included."""
import json
from pathlib import Path
import random
import statistics as s
import math

def percentile(v,q):
    v=sorted(v); p=q*(len(v)-1);i=math.floor(p);j=math.ceil(p)
    return v[i]+(v[j]-v[i])*(p-i)

def summarize(pairs,metric="wall_ms"):
    def med(arm,key):
        values=[p[arm][key] for p in pairs]
        return None if any(v is None for v in values) else s.median(values)
    gains=[1-p["B"][metric]/p["A"][metric] for p in pairs]
    rng=random.Random(4135091)
    samples=[s.median(rng.choices(gains,k=len(gains))) for _ in range(20000)]
    ci=[percentile(samples,q) for q in (.025,.975)]
    lat={a:percentile([p[a][metric] for p in pairs],.95) for a in "AB"}
    return dict(gain=s.median(gains),ci95=ci,p95_ms=lat,
                gain_target_pass=ci[0]>=.10 and lat["B"]<=1.05*lat["A"],
                wall_ms={a:s.median(p[a]["wall_ms"] for p in pairs) for a in "AB"},
                h2d_ms={a:med(a,"h2d_ms") for a in "AB"},
                compute_ms={a:s.median(p[a]["compute_ms"] for p in pairs) for a in "AB"},
                d2h_ms={a:med(a,"d2h_ms") for a in "AB"},
                prep_ms={a:med(a,"prep_ms") for a in "AB"},
                sync_ms={a:med(a,"sync_ms") for a in "AB"},
                host_other_ms={a:med(a,"host_other_ms") for a in "AB"})
def analyze(run):
    raw=[json.loads(v) for v in (run/"TIMINGS.jsonl").read_text().splitlines()]
    if raw[-1]["kind"]!="finished":raise RuntimeError("incomplete run")
    groups={}
    for row in raw:
        if row["kind"]=="paired":
            groups.setdefault(row["config"],[]).append(row["arms"])
    if any(len(v)!=20 for v in groups.values()):raise ValueError("Missing pairs")
    plan=json.loads((run/"FROZEN.json").read_bytes())
    if set(groups)!={c["key"] for c in plan["configs"]}:raise ValueError("Missing configs")
    for config in plan["configs"]:
        recorded=[r for r in raw if r["kind"]=="paired" and r["config"]==config["key"]]
        if sorted(r["pair"] for r in recorded)!=list(range(20)):raise ValueError("Pair indices")
        for r in recorded:
            expected=config["pairs"][r["pair"]]
            if r["order"]!=expected["arms"] or r["ids"]!=expected["ids"]:raise ValueError("Schedule mismatch")
    out={k:dict(summarize(v,"request_ms"),prepared=summarize(v),metric="request_ms") for k,v in groups.items()}
    dest=run/"RESULT.json"
    with dest.open("x") as f:json.dump(out,f,indent=2,allow_nan=False)
    print(json.dumps({k:{"gain":v["gain"],"ci":v["ci95"]} for k,v in out.items()},indent=2))
if __name__=="__main__":
    import sys
    analyze(Path(sys.argv[1]))

