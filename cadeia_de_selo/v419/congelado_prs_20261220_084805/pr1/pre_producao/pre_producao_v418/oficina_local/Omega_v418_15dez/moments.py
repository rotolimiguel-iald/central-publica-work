"""Exact replay of the previous finite controls with an independent moments test."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from moments_lib import instances
import json

def volume(n,clause):
    c=set(clause)
    return 0 if any(-k in c for k in c) else 1 << (n-len(c))

def first_two(n,cs):
    return sum(volume(n,c) for c in cs),2*sum(volume(n,a+b) for a,b in combinations(cs,2))

def biased(cs,p):
    return sum((prod(p[abs(k)-1] if k>0 else 1-p[abs(k)-1] for k in set(c))
                for c in cs if not any(-k in c for k in c)),Q(0))

def separating_profile(n,cs):
    # On a compatible pair of blockers, concentrate mass on its common subcube.
    for a,b in combinations(cs,2):
        if volume(n,a+b):
            both=set(a+b)
            eps = Q(1,4*max(1,len(both)))
            return [1-eps if i in both else eps if -i in both else Q(1,2)
                    for i in range(1,n+1)]
    return None

counts = Counter()
rows=[]
for n,clauses in instances():
    N=1<<n
    w,d=first_two(n,clauses)
    counts["tested"]+=1
    D=d-w+N
    assert D>=0
    if w!=N:
        continue
    counts["unit"]+=1
    # Exhaustion for the small control only. No truth table in first_two or separating_profile.
    costs={b:sum(all(b[abs(k)-1]==(k<0) for k in c) for c in clauses)
           for b in product((0,1),repeat=n)}
    assert sum(costs.values())==w
    assert d==sum((k-1)**2 for k in costs.values())
    assert (0 in costs.values())==(d>0)
    assert d==sum(k*(k-1) for k in costs.values())
    assert costs.values() and sum(max(0,k-1) for k in costs.values())==sum(k==0 for k in costs.values())
    tilt=separating_profile(n,clauses)
    if d:
        assert tilt is not None and biased(clauses,tilt)>1
        counts["SAT_with_bias_certificate"]+=1
    else:
        assert tilt is None and set(costs.values())=={1}
        counts["UNSAT_identity"]+=1
    if n==4 and len(clauses)==8:
        rows.append(dict(clauses=clauses,uniform=str(Q(w,N)),curvature=str(Q(d,N)),
                         histogram=dict(Counter(costs.values())),
                         zero=[''.join(map(str,b)) for b,k in costs.items() if not k],
                         double=[''.join(map(str,b)) for b,k in costs.items() if k==2],
                         zero_bias_2_3=str(biased(clauses,[Q(2,3)]*n)),
                         zero_bias_1_3=str(biased(clauses,[Q(1,3)]*n))))
beyond={}
for tag,sgn in [("equal",-1),("different",1)]:
    cs=[c for a,b in [(1,2),(2,3),(3,1)] for c in [[a,b*sgn],[-a,-b*sgn]]]
    w,d=first_two(3,cs)
    costs={b:sum(all(b[abs(k)-1]==(k<0) for k in c) for c in cs)
           for b in product((0,1),repeat=3)}
    assert d==sum(k*(k-1) for k in costs.values())
    assert d-w+8==sum((k-1)**2 for k in costs.values())
    beyond[tag]=dict(clauses=cs,uniform=str(Q(w,8)),curvature=str(Q(d,8)),
                     defect=str(Q(d-w+8,8)),histogram=dict(Counter(costs.values())),
                     zero=[''.join(map(str,b)) for b,k in costs.items() if not k],
                     third=str(Q(-sum(k*(k-1)*(k-2) for k in costs.values()),8)))
print(json.dumps(dict(counts=counts,examples=rows[-2:],beyond=beyond),indent=2))
