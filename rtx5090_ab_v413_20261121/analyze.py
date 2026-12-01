"""Report the prespecified paired statistic from the immutable run files."""
from collections import defaultdict
import json
import math
from pathlib import Path
import random
import statistics as st
import sys

def quantile(values,q):
    s=sorted(values)
    x=q*(len(s)-1)
    i=math.floor(x)
    return s[i]+(s[math.ceil(x)]-s[i])*(x-i)

def calc(run):
    frozen=json.loads((run/"FROZEN.json").read_bytes())
    records=[json.loads(line) for line in (run/"TIMINGS.jsonl").read_text().splitlines()]
    assert records[-1]["kind"]=="finished" and not any(r["kind"]=="failure" for r in records)
    points=json.loads((run/"TELEMETRY.json").read_bytes())
    cases={r["id"]:r for r in json.loads((Path(__file__).parent/"corpus.json").read_bytes())}
    validations=[r for r in records if r["kind"]=="validation"]
    assert [r["arm"] for r in validations]==["A","B"]
    for r in validations:
        assert r["all_corruptions_rejected"] and set(v[0] for v in r["rows"])==cases.keys()
    expected={(r["arm"],v[0]):v[1] for r in validations for v in r["rows"]}
    measures=[r for r in records if r["kind"]=="measurement"]
    assert len(measures)==40
    paired=defaultdict(dict)
    for i,m in enumerate(measures):
        pair=i//2
        p=frozen["pairs"][pair]
        assert m["pair"]==pair and m["arm"]==p["arms"][i%2] and [row[0] for row in m["rows"]]==p["ids"]
        assert all(expected[m["arm"],name]==j and ms>0 and km>0 for name,j,ms,km in m["rows"])
        paired[pair][m["arm"]]=m["rows"]
    def stats(ids):
        times={a:[] for a in "AB"}
        slopes=[]
        totals={a:[] for a in "AB"}
        kernels={a:[] for a in "AB"}
        for pair in paired.values():
            for arm in "AB":
                rows=[row for row in pair[arm] if row[0] in ids]
                lat=[row[2] for row in rows]
                times[arm].extend(lat)
                totals[arm].append(sum(lat))
                kernels[arm].append(sum(row[3] for row in rows))
            slopes.append(1-totals["B"][-1]/totals["A"][-1])
        gain=st.median(slopes)
        return dict(count=len(ids),median_ms_corpus={a:st.median(v) for a,v in totals.items()},
                    median_kernel_ms_corpus={a:st.median(v) for a,v in kernels.items()},
                    p95_ms={a:quantile(v,0.95) for a,v in times.items()},
                    formulas_per_s={a:len(ids)*1000/st.median(v) for a,v in totals.items()},
                    gain=gain,speedup=1/(1-gain),gain_per_pair=slopes)
    ids={k for k,v in cases.items() if v["timed"]}
    overall=stats(ids)
    rng=random.Random(4135090)
    boot=[st.median(rng.choices(overall["gain_per_pair"],k=20)) for _ in range(50000)]
    ci=[quantile(boot,0.025),quantile(boot,0.975)]
    p95=overall["p95_ms"]
    ok=ci[0]>=0.1 and p95["B"]<=1.05*p95["A"]
    reason="meets threshold" if ok else ("p95 regression" if p95["B"]>1.05*p95["A"] else "below threshold" if ci[1]<0.10 else "inconclusive")
    grouped={}
    for term in ("family","n"):
        grouped[term]={str(val):stats({k for k in ids if cases[k][term]==val}) for val in sorted({cases[k][term] for k in ids})}
    energy={}
    for r in [v for v in records if v["kind"]=="energy"]:
        arr=[r["start_sample"],*[p for p in points if r["start_sample"]["t"]<p["t"]<r["end_sample"]["t"]],r["end_sample"]]
        arr.sort(key=lambda v:v["t"])
        joules=sum((b["t"]-a["t"])*(a["watts"]+b["watts"])/2 for a,b in zip(arr,arr[1:]))
        energy[r["arm"]]=dict(seconds=r["end"]-r["start"],readings=len(arr),formulas=r["formulas"],board_j_per_formula=joules/r["formulas"])
    all_points=points+[p for m in measures for p in (m["before"],m["after"])]+[records[-1]["end_sample"]]
    return dict(verdict=reason,cpu_cases=len(cases),timed_pairs=len(paired),measured_formula_calls=sum(len(m["rows"]) for m in measures),
        matched_counts=all((expected["A",k]+1)//4==(expected["B",k]+1)//4 for k in cases),
        ci95=ci,overall=overall,groups=grouped,energy=energy,energy_status="board-wide, shared WDDM; attribution inconclusive",
        device_buffer_bytes=records[-1]["bytes_device_buffers"],beta=records[-1]["beta"],
        telemetry_extrema={field:[min(p[field] for p in all_points),max(p[field] for p in all_points)] for field in ("temp_c","sm_mhz","watts","gpu_pct","free_mib")})

if __name__=="__main__":
    run=Path(sys.argv[1])
    result=calc(run)
    with (run/"RESULT.json").open("x",encoding="utf8") as stream:
        json.dump(result,stream,indent=2,ensure_ascii=False)
    print(json.dumps({k:result[k] for k in ("verdict","cpu_cases","matched_counts","ci95","telemetry_extrema")},indent=2))

