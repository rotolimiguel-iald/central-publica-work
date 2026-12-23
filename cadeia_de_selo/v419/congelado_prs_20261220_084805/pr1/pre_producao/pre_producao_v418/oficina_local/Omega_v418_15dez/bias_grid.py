"""Small exhaustive checks of the finite tilted profiles. All comparisons are integers."""
from collections import Counter
from moments_lib import instances

def compile_terms(n,clauses):
    terms=[]
    for clause in clauses:
        c=set(clause)
        if any(-j in c for j in c):
            continue
        mask=sum(1 << (abs(j)-1) for j in c)
        pattern=sum(1 << (-j-1) for j in c if j<0)
        terms.append((mask,pattern))
    return terms

def evaluate(n,terms,center):
    # Unreduced common denominator d**n, including free coordinates.
    d=2*(n+len(terms)+1)
    acc=0
    for mask,value in terms:
        width=mask.bit_count()
        mismatch=((center^value)&mask).bit_count()
        acc += (d-1)**(width-mismatch)*d**(n-width)
    return acc,d**n

def name(clauses,center):
    return all(any(((center >> (abs(lit)-1)) & 1)==int(lit>0)
                   for lit in clause) for clause in clauses)

out=Counter()
for n,clauses in instances():
    terms=compile_terms(n,clauses)
    out["formulas"]+=1
    sat=False
    for x in range(1<<n):
        a,b=evaluate(n,terms,x)
        hit=name(clauses,x)
        assert 2*a!=b and (2*a<b)==hit
        out["profiles"]+=1
        out["below_half"]+=int(hit)
        sat |= hit
    out["SAT" if sat else "UNSAT"]+=1
import json
print(json.dumps(dict(out),indent=2))
