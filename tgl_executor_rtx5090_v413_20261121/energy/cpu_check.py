"""CPU-only preflight. No freeze, driver load or benchmark collection."""
import ctypes
import json
from pathlib import Path
import sys
import time
from unittest.mock import patch

import analysis
import paired
import watchdog


def child():
    task = json.load(sys.stdin)
    time.sleep(task["wait"])
    print(json.dumps({"ok":True}))


def check():
    with patch.object(ctypes, "CDLL", side_effect=AssertionError("Driver load in CPU check")):
        candidate = paired.make_plan()
        assert all([row["order"] for row in c["pairs"]].count("BA") == 10 for c in candidate["cells"])
        result = watchdog.supervise(Path(__file__), {"wait":0.02}, time.monotonic()+5, lambda:None)
        assert result == {"ok":True}
        try:
            watchdog.supervise(Path(__file__), {"wait":3}, time.monotonic()+0.4, lambda:None)
        except TimeoutError:
            pass
        else:
            raise AssertionError("External timeout failed")
        criterion = dict(candidate["criterion"],resamples=250)
        def sample(ns,j):
            return dict(request_ns=[ns],wall_ns=ns,cold_ns=ns*2,formulas_per_s=1024,
                        energy_exclusion=None, process_activity={"status":"ok","worker_pid":1,"rows":[{"pid":1}],"foreign_active_pids":[]},
                        energy={"board_j":j,"board_j_per_task":j,"board_j_per_formula":j/1024})
        pairs = [dict(A=sample(100,100), B=sample(70,70)) for _ in range(20)]
        assert analysis.summarize(pairs,criterion)["verdict"]=="ECONOMIA_BRUTA_COM_LATENCIA_PRESERVADA"
        pairs[0]["A"]["process_activity"]["status"]="missing_symbol"
        unknown = analysis.summarize(pairs,criterion)
        assert unknown["verdict"]=="INDEFINIDO_ATRIBUICAO_CONCORRENCIA" and unknown["eligible_for_runtime_review"]
        assert not unknown["eligible_for_joint_review"]
        pairs[0]["A"]["process_activity"]["status"]="ok"
        pairs[0]["A"]["process_activity"]["foreign_active_pids"]=[999]
        busy = analysis.summarize(pairs,criterion)
        assert busy["verdict"]=="INDEFINIDO_ATIVIDADE_CONCORRENTE" and not busy["eligible_for_runtime_review"]
        pairs[0]["A"]["process_activity"]["foreign_active_pids"]=[]
        pairs[0]["A"]["energy"]=None
        pairs[0]["A"]["energy_exclusion"]="JANELA_CURTA"
        short = analysis.summarize(pairs,criterion)
        assert short["verdict"]=="INDEFINIDO_JANELA_CURTA" and short["eligible_for_runtime_review"]
        for pair in pairs:
            pair["B"]["cold_ns"] = 400
        assert not analysis.summarize(pairs,criterion)["eligible_for_runtime_review"]
        assert paired.window_reason({"before_ns":0,"after_ns":1},{"before_ns":30_000_000_000,"after_ns":30_000_000_001},3_000_000_000)=="MARGEM_DOS_MARCADORES"
        first = {"before_ns":0,"after_ns":4_000_000}
        assert paired.window_reason(first,{"before_ns":3_004_000_000,"after_ns":3_008_000_000},3_000_000_000)=="MARGEM_DOS_MARCADORES"
        first["after_ns"] = 6_000_000
        assert paired.window_reason(first,{"before_ns":4_006_000_000,"after_ns":4_006_000_100},4_000_000_000)=="MARGEM_DOS_MARCADORES"
        ties = [dict(A=sample(100,100), B=sample(100,70)) for _ in range(20)]
        for pair in ties:
            for arm in pair.values():
                arm["process_activity"].update(status="missing_symbol",rows=[])
        verdict = analysis.summarize(ties,criterion)
        assert verdict["gross_board"]=="ECONOMIA_BRUTA_COM_LATENCIA_PRESERVADA"
        assert not verdict["eligible_for_joint_review"] and not verdict["eligible_for_runtime_review"]
        return dict(status="PASS_CPU_ONLY", pins=candidate["pins"], cells=len(candidate["cells"]),
                    pairs=sum(len(c["pairs"]) for c in candidate["cells"]),
                    windows=160, watchdog=["normal_exit","hard_timeout"],
                    statistical_checks=["synthetic_gain","foreign_activity","missing_visibility","short_window","mark_overhang"],
                    cold="separate", gpu=False, frozen=False)


if __name__ == "__main__":
    if sys.argv[1:]==["_worker"]:
        child()
    else:
        outcome=check()
        if sys.argv[1:]==["--receipt"]:
            paired.create(paired.HERE/"HARNESS_CPU_R3.json",outcome)
        print(json.dumps({k:v for k,v in outcome.items() if k!="pins"}))
