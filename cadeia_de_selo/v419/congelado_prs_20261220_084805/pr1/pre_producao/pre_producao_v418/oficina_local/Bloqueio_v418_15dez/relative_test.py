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
stats = Counter()
combined = Counter()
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
    relative=solve(n,clauses,relative=True)
    active=exhaustive(n,clauses)
    domain=[s for s in active if not s.intersection(relative["background"])]
    assert relative["capacity"]==len(domain)
    assert relative["weights"][0]==sum(map(len,domain))
    if relative["weights"][0]<=len(domain):
        assert relative["status"]==truth
    assert relative["status"] in (truth,"OPEN")
    if relative["status"]=="SAT":
        assert not active[sum(int(b)<<j for j,b in enumerate(relative["witness"]))]
    stats[relative["status"]]+=1
    combined["OPEN" if relative["status"]==status=="OPEN" else truth]+=1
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

big=[]
for m in [11,32,128,512,1024]:
    n=2*m
    clauses=[[2*i+1,2*i+2] for i in range(m)]+[list(range(-1,-n-1,-1))]
    out=solve(n,clauses,relative=True,rounds=0)
    assert out["status"]=="SAT" and out["capacity"]==3**m and out["weights"]==[1]
    big.append(dict(pairs=m,n=n,status=out["status"],depth=len(out["forests"]),
                    prefix_steps=len(out["witness"]),max_terms=out["max_terms"],weight=1,
                    capacity=out["capacity"]))
print(json.dumps(dict(total=counts["total"],relative=stats,combined=combined,big=big),indent=2))
