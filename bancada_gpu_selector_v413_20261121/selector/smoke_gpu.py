"""Manual PCI 81:00.0 validation. Run explicitly with a canonical v413 receipt."""
import argparse
import json
import math
from pathlib import Path
import sat_exact


def verify(beta):
    def run(forms, expected, modes, mode="auto"):
        reply = sat_exact.count({"formulas":forms,"mode":mode},beta=beta)
        rows = reply["results"]
        if not reply["ok"] or [(r["K"],r["j"],r["mode"]) for r in rows] != [
                (k,4*k,m) for k,m in zip(expected,modes)]:
            raise RuntimeError("Divergência de contagem ou seleção")
        return reply["groups"]
    # Each pair has exactly two satisfying assignments; every variable is active.
    n=22
    a=[[-i,i+1] for i in range(1,n,2)]
    pairs={"n":n,"clauses":a+[[-v for v in c] for c in a]}
    unit={"n":3,"clauses":[[1],[-2,2]]}
    conflict={"n":3,"clauses":[[1],[-1]]}
    groups=run([unit,conflict,pairs,{"n":0,"clauses":[]}]+[pairs]*7,
               [4,0,2048,1]+[2048]*7,["B","B","C","trivial"]+["C"]*7)
    for mode in ("B","C"):
        groups+=run([unit,conflict],[4,0],[mode,mode],mode)
    return groups


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--run-gpu",action="store_true")
    p.add_argument("--canonical-receipt",type=Path,required=True)
    args=p.parse_args()
    if not args.run_gpu:
        p.error("Execução exige --run-gpu")
    r=json.loads(args.canonical_receipt.read_text(encoding="utf-8-sig"))
    if r["canonical_version"]!="v413" or not 0<r["alpha"]<1:
        p.error("Recibo de ciência incompatível")
    try:
        print(json.dumps(verify(r["alpha"]*math.sqrt(math.e)),ensure_ascii=False))
    finally:
        sat_exact.close()
