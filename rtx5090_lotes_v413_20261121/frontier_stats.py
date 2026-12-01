import json,random,statistics as s
from pathlib import Path
from batch_stats import percentile
def analyze(run):
    raw=[json.loads(v) for v in (run/"TIMINGS.jsonl").read_text().splitlines()]
    plan=json.loads((run/"FROZEN.json").read_bytes())
    if raw[-1]["kind"]!="finished":raise ValueError("incomplete run")
    scheduled={c["key"] for c in plan["configs"]}
    paired=[r for r in raw if r["kind"]=="paired"]
    if len(paired)!=20*len(scheduled) or {r["config"] for r in paired}!=scheduled:raise ValueError("extra/missing groups")
    expected={(key,mode):v for key,modes in plan["diagnostics"].items() for mode,v in modes.items()}
    seen=set()
    for r in raw:
        if r["kind"] not in ["validation","refusal"]:continue
        key=(r["id"],r["mode"])
        if key in seen or key not in expected:raise ValueError("duplicate/extra diagnostic")
        seen.add(key);exp=expected[key]
        if r["permutation"]!=exp["permutation"]:raise ValueError("diagnostic order")
        if r["kind"]=="validation":
            if exp["expected"]!="count" or len(r["j"])!=1 or r["stats"]!=[exp["shape"]]:raise ValueError("diagnostic geometry")
        elif exp["expected"]!="refusal_width" or "FRONTIER_WIDTH_EXCEEDED" not in r["error"]:raise ValueError("unexpected refusal")
    if seen!=set(expected):raise ValueError("missing diagnostics")
    groups={}
    for cfg in plan["configs"]:
        rec=[r for r in raw if r["kind"]=="paired" and r["config"]==cfg["key"]]
        if sorted(r["pair"] for r in rec)!=list(range(20)):raise ValueError("pairs")
        for r in rec:
            p=cfg["pairs"][r["pair"]]
            if r["ids"]!=p["ids"] or r["order"]!=p["order"]:raise ValueError("schedule")
            if set(r["arms"])!={"B","C"} or any(len(r["arms"][a]["j"])!=len(r["ids"]) for a in "BC"):raise ValueError("outputs")
            C=r["arms"]["C"]
            if len(C["stats"])!=len(r["ids"]) or len(C["permutations"])!=len(r["ids"]):raise ValueError("C metadata")
            for k,shape,perm in zip(r["ids"],C["stats"],C["permutations"]):
                ex=expected[k,"components"]
                if shape!=ex["shape"] or perm!=ex["permutation"]:raise ValueError("paired geometry")
        out={}
        for metric in ["request_ms","wall_ms","compute_ms"]:
            gains=[1-r["arms"]["C"][metric]/r["arms"]["B"][metric] for r in rec]
            rng=random.Random(4135092)
            draws=[s.median(rng.choices(gains,k=20)) for _ in range(20000)]
            ci=[percentile(draws,q) for q in [.025,.975]]
            p95={a:percentile([r["arms"][a][metric] for r in rec],.95) for a in "BC"}
            out[metric]=dict(median_ms={a:s.median(r["arms"][a][metric] for r in rec) for a in "BC"},gain=s.median(gains),ci95=ci,p95=p95,pass_target=ci[0]>=.1 and p95["C"]<=1.05*p95["B"])
        groups[cfg["key"]]=out
    result=dict(configurations=groups,refusals=[r for r in raw if r["kind"]=="refusal"],
        validations=len([r for r in raw if r["kind"]=="validation"]),paired=sum(1 for r in raw if r["kind"]=="paired"))
    with (run/"RESULT.json").open("x",encoding="utf8") as out:json.dump(result,out,indent=2)
    print(json.dumps({k:v["request_ms"] for k,v in groups.items()},indent=2))
if __name__=="__main__":
    import sys
    analyze(Path(sys.argv[1]))

