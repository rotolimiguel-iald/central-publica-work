"""Independent small controls, including a reproducible hard core."""
from hashlib import sha256
from pathlib import Path
from itertools import product,combinations
from random import Random
from collections import Counter
import json
from holes import combined
from capacity import four_sets
from combine import ok

def core():
    # On a fresh support, block the most uncovered words. Ties are lexical.
    # The first two masks remove the all-zero and all-one assignments.
    uncovered=set(product((False,True),repeat=9))
    choices=list(combinations(range(1,10),5))
    rows=[]
    for i,s in enumerate(choices):
        hits=Counter(tuple(w[j-1] for j in s) for w in uncovered)
        options=[pat for pat in hits if 0<sum(pat)<5]
        if i<2:
            pat=tuple([i]*5)
        elif not options:
            continue
        else:
            pat=min(options,key=lambda p:(-hits[p],p))
        rows.append(tuple(-j if bit else j for j,bit in zip(s,pat)))
        uncovered={w for w in uncovered if tuple(w[j-1] for j in s)!=pat}
        if not uncovered:
            break
    assert not uncovered
    assert all(not ok(rows,dict(enumerate(w,1))) for w in product((False,True),repeat=9))
    return rows

def short(r):
    return {k:v for k,v in r.items() if k!='witness'}

def check():
    assert __debug__
    cases=[]
    rng=Random(418)
    for _ in range(300):
        n=rng.randint(1,7)
        f=[tuple(rng.choice((-1,1))*rng.randint(1,n) for _ in range(rng.randint(1,5)))
           for _ in range(rng.randint(0,16))]
        cases.append((n,f))
    for n in range(3,9):
        for a in range(1,n+1):
            for b in range(1,n+1):
                plus=list(combinations(range(1,n+1),a))
                minus=list(combinations(range(-n,0),b))
                cases.append((n,plus+minus))
    tally=Counter()
    for n,f in cases:
        truth=any(ok(f,dict(enumerate(w,1))) for w in product((False,True),repeat=n))
        r=combined(f)
        assert truth==(r['status']=='SAT')
        if truth:
            assert ok(f,r['witness'])
        tally[r['status']]+=1
        tally[r['route']]+=1
    cubes=[]
    for t in (1,2,3,32,512):
        f=four_sets(t)
        r=combined(f)
        assert r['route']=='missing' and r['status']=='UNSAT' and r['trials']==0
        cubes.append(dict(n=6*t+1,m=len(f),**short(r)))
    wide=list(combinations(range(1,10),4))[2:]
    wide+=list(combinations(range(-9,0),4))[2:]
    extra=combined(wide)
    assert extra['route']=='missing' and not any(ok(wide,dict(enumerate(w,1))) for w in product((False,True),repeat=9))
    hard=[]
    base=core()
    for n in (9,12,15,18):
        f=base+[c for j in range(10,n+1) for c in [(1,2,3,4,-j),(-5,-6,-7,-8,j)]]
        assert len(set(frozenset(map(abs,c)) for c in f))==len(f)
        a=combined(f)
        assert a['status']=='UNSAT' and a['trials']==1<<n
        assert a['initial']['rank']==n and a['agenda']['new']==0
        hard.append(dict(n=n,**short(a)))
    return dict(controls=len(cases),tally=tally,cubes=cubes,holes=short(extra),
                seed=418,hard_core=base,hard=hard,
                sources={p:sha256(Path(__file__).with_name(p).read_bytes()).hexdigest()
                         for p in ['check_holes.py','holes.py','capacity.py','combine.py']})

if __name__=='__main__':
    print(json.dumps(check(),indent=2,sort_keys=True))
