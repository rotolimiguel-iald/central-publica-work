"""Pay for one more degree. Direct Macaulay rows, no iterative closure.
The proof can be checked using the original clauses alone.
"""
import json
from itertools import combinations, product
from math import comb
from random import Random
from checks import controls, exact
from cycle import cycle

def violation(c):
    """Polynomial over GF(2), with each monomial a frozenset of positive IDs."""
    if len(c)>3 or any(not x for x in c):
        raise ValueError('width must be <= 3 and literals nonzero')
    p={frozenset()}
    for x in c:
        mul={m|{abs(x)} for m in p if abs(x) not in m}
        mul ^= {m for m in p if abs(x) in m}
        p=mul^p if x>0 else mul
    return p

def confirm(f,result):
    """Independent certificate checker, never builds the elimination matrix."""
    if result['status']=='SAT':
        true=set(result['true'])
        return all(any((abs(x) in true)==(x>0) for x in c) for c in f)
    if result['status']!='UNSAT':
        return False
    seen=set()
    for ci,v in result['proof']:
        if not 0<=ci<len(f) or v<0:
            return False
        # Expand positive factors (1 + x) and negative factors x.
        factors=[(0,x) if x>0 else (-x,) for x in f[ci]]
        for word in product(*factors):
            m=tuple(sorted((set(word)|{v})-{0}))
            seen.symmetric_difference_update([m])
    return seen=={()}

def derive(f):
    names=sorted({abs(x) for c in f for x in c})
    polys=[violation(c) for c in f]
    w=sum(comb(len(names),j) for j in range(5))
    cols={frozenset(s):i for i,s in enumerate(
          z for j in range(5) for z in combinations(names,j))}
    assert len(cols)==w
    rows={}
    labels=[]
    xors=0
    answer=dict(columns=w,rows_max=(len(names)+1)*len(f),status='OPEN')
    for v in [0]+names:
        for i,p in enumerate(polys):
            value=0
            label=1<<len(labels)
            labels.append([i,v])
            for m in p:
                value ^= 1<<cols[m|{v} if v else m]
            while value:
                k=value.bit_length()-1
                if not k:
                    answer.update(status='UNSAT',proof=[x for j,x in enumerate(labels) if label>>j&1],
                                  used=len(labels),rank=len(rows)+1,row_xors=xors)
                    assert confirm(f,answer)
                    return answer
                if k not in rows:
                    rows[k]=(value,label)
                    break
                a,b=rows[k]
                value ^= a
                label ^= b
                xors+=1
    answer.update(used=len(labels),rank=len(rows),row_xors=xors)
    for witness in [[],names]:
        candidate=dict(answer,status='SAT',true=witness)
        if confirm(f,candidate):
            return candidate
    return answer

def run():
    tally=dict(OPEN=0,SAT=0,UNSAT=0)
    rng=Random(418)
    for _ in range(200):
        f=[tuple(rng.choice([-1,1])*rng.randint(1,7) for _ in range(rng.randint(1,3)))
           for _ in range(rng.randint(1,24))]
        r=derive(f)
        n=exact(f)
        if r['status']!='OPEN':
            assert confirm(f,r) and bool(n)==(r['status']=='SAT')
        tally[r['status']]+=1
    out=[]
    for f in [*controls(),cycle(8)]:
        r=derive(f)
        out.append(dict(formula=f,result=r))
    return dict(random=tally,controls=out)

if __name__=='__main__':
    print(json.dumps(run(),indent=2))
