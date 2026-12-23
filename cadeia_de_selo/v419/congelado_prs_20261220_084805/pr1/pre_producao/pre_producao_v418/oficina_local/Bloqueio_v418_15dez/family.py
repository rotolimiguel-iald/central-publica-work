"""Cross-check a family with pairwise-disjoint variable blocks and one negative clause."""
from reader import solve
from fractions import Fraction
import json

rows=[]
for m in range(4,12):
    n=2*m
    clauses=[[2*i+1,2*i+2] for i in range(m)] + [list(range(-1,-n-1,-1))]
    q=solve(n,clauses,rounds=m-3)
    assert q["status"]=="SAT" and len(q["forests"])==m-3
    for d,score in enumerate(q["weights"]):
        predicted=1+Fraction(m-d-4,4)*Fraction(3,4)**d+Fraction(1,4)**m
        assert score==(1<<n)*predicted
        assert (score < (1<<n)) == (d == m-3)
        if d<m-3:
            assert {p for _,p,_ in q["forests"][d]}=={d}
    assert q["max_terms"]==1<<(m-3)
    rows.append(dict(pairs=m,n=n,depth=m-3,max_terms=q["max_terms"],weights=q["weights"]))
print(json.dumps(rows, indent=2))
