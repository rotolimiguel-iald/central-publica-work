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
depths = Counter()
residue_stats = {}
deepest = {}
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
    if status=="OPEN":
        previous=result
        for depth in range(2,len(clauses)+1):
            more = solve(n,clauses,rounds=depth)
            assert more["weights"][:len(previous["weights"])]==previous["weights"]
            for i in range(len(previous["forests"]),len(more["forests"])):
                plan=more["forests"][i]
                prior=masks
                masks=[s-{j for j,p,_ in plan if p in s} for s in prior]
                assert all(bool(a)==bool(b) for a,b in zip(masks,prior))
                assert sum(map(len,masks))==more["weights"][i+1]
            previous=more
            level=residue_stats.setdefault(depth,dict(cases=0,open=0,max_terms=0))
            level['cases']+=1
            level['max_terms']=max(level['max_terms'],more["max_terms"])
            if more["status"]=="OPEN":
                level["open"]+=1
                continue
            assert more["status"]==truth
            if truth=="SAT":
                bits=sum(int(b)<<j for j,b in enumerate(more["witness"]))
                assert not masks[bits]
            depths[str(depth)+"_"+truth]+=1
            deepest.setdefault(depth, [n,clauses,more["weights"]])
            break
        else:
            depths["OPEN"]+=1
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

assert counts["OPEN"]==sum(depths.values())
print(json.dumps(dict(first=counts, resolved=depths, by_depth=residue_stats, examples=deepest),indent=2))
