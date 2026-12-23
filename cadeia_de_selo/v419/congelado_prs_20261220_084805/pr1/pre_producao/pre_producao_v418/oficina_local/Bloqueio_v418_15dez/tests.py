"""Independent small-instance enumeration and nonenumerative scaling controls."""
from collections import Counter
from itertools import combinations, product
from random import Random
import json
from reader import solve

counts = Counter()
classes = Counter()
by_stage = Counter()
open_examples = {}
wins = {}
rng = Random(418)


def exhaustive(n, clauses):
    masks = []
    for bits in range(1 << n):
        active = {i for i, clause in enumerate(clauses) if
                  all(((bits >> (abs(k)-1)) & 1) == int(k < 0) for k in clause)}
        masks.append(active)
    return masks


def check(n, clauses):
    masks = exhaustive(n, clauses)
    truth = "SAT" if any(not occ for occ in masks) else "UNSAT"
    cap = 1 << n
    original = sum(map(len, masks))
    counts["total"] += 1
    key = "<" if original < cap else "=" if original == cap else ">"
    classes[key+truth] += 1
    result = solve(n, clauses)
    assert result["weights"][0] == original
    for i, plan in enumerate(result["forests"]):
        old = masks
        masks = [s - {j for j, parent, _ in plan if parent in s} for s in old]
        assert all(bool(s) == bool(t) for s,t in zip(masks,old))
        assert sum(map(len,masks)) == result["weights"][i+1]
    status = result["status"]
    if original <= cap:
        assert status == truth
    assert status == "OPEN" or status == truth
    if status == "SAT":
        bits = sum(int(b) << j for j,b in enumerate(result["witness"]))
        assert not masks[bits] and len(result["witness"])==n
    assert status != "UNSAT" or all(len(s)==1 for s in masks)
    counts[status] += 1
    by_stage[key+truth+"_"+status] += 1
    if n >= 4:
        label = (key,truth,status,len(result["forests"]))
        if status=="OPEN":
            open_examples.setdefault(truth, [n,clauses,result["weights"]])
        if original>cap and status=="SAT" and all(len(c)==3 for c in clauses):
            wins.setdefault(str(label), [n,clauses,result["weights"]])


def simple_clauses(n):
    return [[j*s for j,s in enumerate(signs,1) if s]
            for signs in product((-1,0,1),repeat=n)]


for size in range(5):
    for clauses in product(simple_clauses(2),repeat=size):
        check(2,clauses)
    for clauses in combinations(simple_clauses(3),size):
        check(3,clauses)
for n,clauses in [(0,[]),(0,[[]]),(1,[[1,1]]),(1,[[1,-1]]),(1,[[1],[-1],[1,-1]]),
                  (2,[[1],[-1],[2],[-2]]),(2,[[1],[1],[1]])]:
    check(n,clauses)
for _ in range(1500):
    n = rng.randint(4,7)
    m = rng.randint(8,18)
    clauses = [[v*rng.choice([-1,1]) for v in rng.sample(range(1,n+1),3)] for i in range(m)]
    check(n,clauses)
# Distinct 3-literal clauses with both signs, same mass, different answers.
partition = [[(i+1)*s for i,s in enumerate(row)] for row in product((1,-1),repeat=3)]
pair = {}
for tag,clauses in [("partition",partition), ("overlap",partition[:-1]+[[1,2,4]])]:
    check(4,clauses)
    pair[tag]=dict(clauses=clauses, verdict=solve(4,clauses))
    assert pair[tag]["verdict"]["status"] == ("UNSAT" if tag=="partition" else "SAT")
# 1024 variables, all variables occur. Each path leaf blocks one prefix cube.
# SAT example changes the last forbidden word into a proper subset of the first cube.
large = {}
n=1024
base=[list(range(1,j))+[-j] for j in range(1,n+1)]
for tag,tail in [("partition",list(range(1,n+1))),("overlap",[-1]+list(range(2,n+1)))]:
    out=solve(n,base+[tail])
    assert out["weights"][0]==1<<n
    assert out["status"]==("SAT" if tag=="overlap" else "UNSAT")
    if tag=="overlap":
        assert not any(out["witness"])
    large[tag]=dict(n=n, m=n+1, literals=n*(n+1)//2+n,
                    status=out["status"], tests=out["tests"], steps=len(out.get("comparisons",[])),
                    deficit=out["capacity"]-out["weights"][-1])
print(json.dumps(dict(counts=counts,classes=classes,by_stage=by_stage,controls=pair,large=large,
                      above=wins,open_examples=open_examples),ensure_ascii=False,indent=2))
