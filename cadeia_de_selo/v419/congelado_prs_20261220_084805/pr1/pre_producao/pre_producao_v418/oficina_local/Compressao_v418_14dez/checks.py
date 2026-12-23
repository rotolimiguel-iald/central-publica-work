"""Deterministic comparison against exhaustive truth sets, outside the algorithm."""
from itertools import combinations, product
from fractions import Fraction as Q
from random import Random
from hashlib import sha256
from pathlib import Path
from math import comb
import sys, json
from gram import certify, compress, valid

def linked(t):
    z=2*t+1
    return [(s*(2*i-1),s*2*i,s*z) for i in range(1,t+1) for s in [1,-1]]

def hamming_bound(t,d):
    return sum(Q((k-1)*3**k * comb(d+2,k)**2,comb(t,k)) for k in range(2,d+3))

def controls():
    triples=list(combinations(range(1,10),3))
    rng=Random(418)
    return triples,[tuple(rng.choice([i,-i]) for i in triple) for triple in triples]

def exact(f):
    names = sorted({abs(x) for c in f for x in c})
    return sum(valid(f,dict(zip(names,x))) for x in product([False,True],repeat=len(names)))

def check(f,n,d,anf):
    r=certify(f,d,use_anf=anf)
    l,u=Q(r['lower']),Q(r['upper'])
    assert l<=n<=u and (r['status']=='OPEN' or (r['status']=='SAT')==bool(n)), (r,n,f)
    if r['status']=='SAT':
        assert valid(f,r['witness'])
    if d>=len(f):
        assert l==n==u
    return r

def run():
    rng=Random(418)
    cases=[[],[()],[(1,),(-1,)],[(2,-2,1),(3,-1)],[(1,-2,3,-4,5),(-1,2)],[(17,17)]]
    for i in range(210):
        n=rng.randint(1,7)
        cases.append([tuple(rng.choice([1,-1])*rng.randint(1,n)
                   for _ in range(rng.randint(1,6))) for _ in range(rng.randint(1,9))])
    out={}
    for anf in (False,True):
        rows={}
        for d in range(3):
            b=dict(SAT=0,UNSAT=0,OPEN=0)
            rows[str(d)]=b
            for f in cases:
                n=exact(f)
                r=check(f,n,d,anf)
                b[r['status']]+=1
        out[str(anf)]=rows
    small=[f for f in cases if len(f)<=4]
    for f in small:
        check(f,exact(f),len(f),False)
    cube=[]
    for f in controls():
        n=exact(f)
        r=check(f,n,1,True)
        cube.append(dict(solutions=n,**r))
    family=[]
    for t in (2,3,4,5,6,8,12,16,24,32):
        f=linked(t)
        pre=compress(f)
        assert pre['stats']['eliminated']==0
        for d in ([1,2] if t<=6 else [1]):
            n=2*3**t
            if t<=6:
                assert exact(f)==n
            r=check(f,n,d,True)
            family.append(dict(t=t,solutions=n,**r))
    barrier=[]
    for d in range(13):
        t=6*(d+2)**2+d+1
        s=hamming_bound(t,d)
        assert 0<s<1
        barrier.append(dict(t=t,d=d,S=str(s)))
    return dict(python=sys.version.split()[0],seed=418,generated_cases=len(cases),
                unique_syntax=len({tuple(map(tuple,f)) for f in cases}),
                grid=out,full_degree_reference_cases=len(small),controls=cube,
                linked=family,interpolation=barrier,
                source={p:sha256(Path(__file__).with_name(p).read_bytes()).hexdigest()
                          for p in ['checks.py','gram.py']})
if __name__=='__main__':
    print(json.dumps(run(),indent=2))
