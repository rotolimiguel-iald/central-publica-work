"""Exact Fresnel image by variable cuts. Only integer arithmetic.
Input literals ±(i+1) encode variable i with positive/negative sign.
"""
from itertools import combinations
from random import Random
import json
from SAT import tape, solve, meter, stress


def lens(f,n):
    assert n>=0 and all(1<=abs(a)<=n for c in f for a in c)
    m = len(f)
    Bbits = n+1
    # At the start P=1 for the empty prefix. Empty clauses never contribute.
    layer = [(0,1)]
    steps = comparisons = width = cut = 0
    peak = 1
    bound = (n+1)*(m+1)
    for k in range(1,n+1):
        end = 0
        masks = [0,0]
        left = set()
        cross = 0
        for j,c in enumerate(f):
            if not c:
                continue
            last = max(abs(a) for a in c)
            if last==k:
                end |= 1 << j
            if last>k and any(abs(a)<=k for a in c):
                cross += 1
                left.update(abs(a) for a in c if abs(a)<=k)
            for b in (0,1):
                if (k if b else -k) in c:
                    masks[b] |= 1 << j
        width = max(width,len(left))
        cut = max(cut,cross)
        dest = []
        for active,image in layer:
            for b in (0,1):
                steps += 1
                hit = active | masks[b]
                key = hit & ~end
                part = image << (Bbits*(hit & end).bit_count())
                for pos,(other,v) in enumerate(dest):
                    comparisons += 1
                    if other==key:
                        dest[pos] = (key,part+v)
                        break
                else:
                    dest.append((key,part))
        layer=dest
        assert len(layer)<=1<<min(len(left),cross)
        assert all(0<z.bit_length()<=bound for _,z in layer)
        peak=max(peak,len(layer))
    assert len(layer)==1 and layer[0][0]==0
    assert steps<=2*n*peak and comparisons<=steps*peak
    packed = layer[0][1]
    # Digit j counts assignments violating j clauses, including empty ones.
    histogram = [(packed>>((m-j)*Bbits)) & ((1<<Bbits)-1) for j in range(m+1)]
    assert sum(histogram)==1<<n
    return histogram,dict(N=tape(f),n=n,m=m,peak=peak,width=width,
           crossing=cut,generated=steps,compared=comparisons,
           image_bits=packed.bit_length(),bit_bound=bound)


def reference(f,n):
    hist=[0]*(len(f)+1)
    for x in range(1<<n):
        missed=sum(not any(((x>>(abs(a)-1))&1)==(a>0) for a in c) for c in f)
        hist[missed]+=1
    return hist


def test():
    rng=Random(418)
    cases=positive=0
    for n in range(9):
        for trial in range(65):
            f=tuple(tuple(rng.choice([-1,1])*rng.randint(1,n)
                          for _ in range(rng.randint(0,4) if n else 0))
                    for _ in range(rng.randint(0,12)))
            hist,stats=lens(f,n)
            assert hist==reference(f,n)
            a,_ = solve(f)
            b,_ = meter(f)
            assert bool(hist[0])==(a is not None)==(b is not None)
            cases+=1
            positive+=int(bool(hist[0]))
    pairs=[]
    for r in [2,4,6,8,10,12]:
        for adjacent in [False,True]:
            eqs=[(2*i+1,2*i+2) if adjacent else (i+1,r+i+1) for i in range(r)]
            f=tuple(c for i,j in eqs for c in [(i,-j),(-i,j)])
            hist,s=lens(f,2*r)
            assert hist[0]==1<<r
            assert s['peak']==(2 if adjacent else 1<<r)
            pairs.append(dict(adjacent=adjacent,names=hist[0],**s))
    # One giant clause makes the variable-side bound exponential, but has two states.
    long=[]
    for n in [16,64,256,1024]:
        hist,s=lens((tuple(range(1,n+1)),),n)
        assert hist==[(1<<n)-1,1]
        long.append(s)
    return dict(seed=418,full_histogram_checks=cases,SAT=positive,UNSAT=cases-positive,
                paired=pairs,long_clause=long)


if __name__=='__main__':
    print(json.dumps(test(),indent=2))
