"""CPU-only design, boundary and R4/R5 read-isolation checks."""
import ctypes
import sys
from collections import Counter
from pathlib import Path
from unittest.mock import patch

import triples as t


def check():
    p=t.base
    p.require(not t.FROZEN.exists() and not t.RAW.exists(),"Pre-freeze check only")
    with patch.object(ctypes,"CDLL",side_effect=AssertionError("GPU forbidden")):
        plan=t.plan()
        sizes={}
        for c in plan["cells"]:
            orders=[r["order"] for r in c["pairs"]]
            sizes[c["key"]]=dict(orders=dict(Counter("/".join(o) for o in orders)),
                                 positions=[dict(Counter(o[i] for o in orders)) for i in range(3)])
        crit=plan["criterion"]
        checks={}
        def fixture(*, ns=900000, cold=None, warm=None, joules=100.0, drift=1., invalidate=False):
            triples=[]
            for order in orders:
                row={}
                later=[k for k in order if k!="B"][-1]
                for k in order:
                    n=ns if k=="B" else round(1000000*(drift if k==later else 1))
                    times=warm if warm is not None and k=="B" else [n]*7
                    row[k]=dict(cold_ns=cold if cold is not None and k=="B" else n,
                                request_ns=[*times,99000000],  # Eighth warm call is outside H8.
                                energy=dict(board_j_per_task=joules if k=="B" else 100.0),
                                process_activity=dict(status="ok",rows=[],foreign_active_pids=[101]))
                triples.append(row)
            if invalidate:
                triples[0]["A0"]["energy"]=None
            return triples
        def case(name,expected,**kw):
            out=t.summarize(fixture(**kw),crit)
            assert out["eligible_for_runtime_review"] is expected, (name,out)
            checks[name]=dict(eligible=expected,h8_ci95=out["amortized_session_ms"]["ratio_ci95"],
                              aa_ci95=out["amortized_session_ms"]["aa_late_over_early_ci95"],
                              p95=out["warm_p95_ratio"],board=out["shared_desktop_energy"]["verdict"])
            return out
        case("at_0.90_and_energy_parity_with_gui",True)
        case("above_0.90",False,ns=900001)
        case("energy_above_parity",False,joules=100.0001)
        case("incomplete_energy_triple",False,invalidate=True)
        case("p95_at_1.05",True,ns=600000,warm=[1050000]+[600000]*6)
        case("p95_above_1.05",False,ns=600000,warm=[1050001]+[600000]*6)
        case("temporal_aa_detects_late_drift",False,ns=700000,drift=1.051)
        case("cold_cost_amortized",True,ns=700000,cold=2000000)
        assert t.repetitions(dict.fromkeys(t.LABELS,{"wall_ns":3_000_000_000}))==7
        assert [t.arm_name(k) for k in t.LABELS]==["A","A","B"]
        def fake_worker(task):
            assert p.PLAN==t.FROZEN and task["arm"]=="A"
            return {"arm":"A"}
        with patch.object(p,"PLAN",p.PLAN), patch.object(p,"sha",return_value="fixture"),patch.object(p,"do_worker",side_effect=fake_worker):
            assert t.worker(dict(freeze="fixture",label="A1"))==dict(replica="A1",arm="A")
        assert p.PLAN==t.R4/"FROZEN.json"
    return dict(status="PASS_CPU_R5_DRAFT",decision_sha256=p.sha(t.HERE/"DESIGN_DECISION.json"),
                design_sha256=p.digest(plan),pins=plan["pins"],schedule=sizes,boundaries=checks,
                candidate_horizon="1 cold+7 warm",gui="observational",gpu_executed=False,
                cpu_source_sha256=p.sha(Path(__file__).resolve()))


if __name__=="__main__":
    receipt=check()
    if len(sys.argv)==2:
        t.base.create(t.HERE/sys.argv[1],receipt)
    print(receipt["status"],receipt["design_sha256"],len(receipt["pins"]),len(receipt["boundaries"]))
