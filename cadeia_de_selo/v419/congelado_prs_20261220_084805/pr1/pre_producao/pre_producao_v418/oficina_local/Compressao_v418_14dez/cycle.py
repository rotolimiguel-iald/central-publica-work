"""A shifted connected cycle and a polynomial positive control.
The one-pivot control works on arbitrary CNFs whose clauses become disjoint
after fixing one variable. Otherwise it correctly returns OPEN.
"""
from collections import Counter
from fractions import Fraction as Q
from math import comb
from itertools import combinations, product
import json
from gram import certify, valid, normal_equations, score
from checks import exact

def cycle(t):
    z = 2*t+1
    return tuple(c for i in range(1,t+1)
                 for c in [(2*i-1,2*i,z), (1-2*i,-2*(i%t+1),-z)])

def split_count(formula):
    """Select a maximum-occurrence variable, then count disjoint components."""
    ids=Counter(abs(x) for c in formula for x in c)
    if not ids:
        return int(not formula),{} if not formula else None
    z=max(ids,key=ids.get)
    total=0
    witness=None
    for lit in (z,-z):
        used={z}
        a={z:lit>0}
        ways=1
        for clause in formula:
            c=set(clause)
            if lit in c or any(-x in c for x in c):
                continue
            c.discard(-lit)
            if not c:
                ways=0
                break
            support={abs(x) for x in c}
            if support & used:
                return None,None
            used.update(support)
            ways *= (1<<len(c))-1
            a.update({abs(x):x>0 for x in c})
        if ways:
            total += ways << (len(ids)-len(used))
            witness={x:a.get(x,False) for x in ids}
            assert valid(formula,witness)
    return total,witness

def symmetric(t,d):
    # Conditional on z, each subset of j violated pairs occurs 3^(t-j) times.
    # Symmetrization maximizes the lower score and minimizes the upper one.
    low=[[0]*(d+1) for _ in range(d+1)]
    high=[[0]*(d+1) for _ in range(d+1)]
    for j in range(t+1):
        weight=2 * comb(t,j) * 3**(t-j)
        v=[comb(j,i) for i in range(d+1)]
        for a,va in enumerate(v):
            for b,vb in enumerate(v):
                w=weight*va*vb
                high[a][b]+=w
                low[a][b]+=(1-j)*w
    a,_=normal_equations(high,1,dict(updates=0))
    b,_=normal_equations(low,-1,dict(updates=0))
    return score(low,b),score(high,a)

def run():
    rows=[]
    for d in range(13):
        for t in [4*(d+1)-1,4*(d+1),4*(d+1)+1]:
            l,u = symmetric(t,d)
            assert l<=2*3**t<=u and (l>0)==(t<4*(d+1)) and (l==0)==(t==4*(d+1))
            rows.append(dict(t=t,degree=d,L=str(l),U=str(u)))
    full=[]
    for d,t in [(0,3),(0,4),(0,5),(1,7),(1,8),(1,9),(1,16),(1,32),(2,5),(2,11),(2,12),(2,13)]:
        f=cycle(t)
        assert len({frozenset(map(abs,c)) for c in f})==2*t
        r=certify(f,d,extract=(d<2 or t<=5))
        assert r['q']==2*t+1
        assert (Q(r['lower']),Q(r['upper']))==symmetric(t,d)
        n,w=split_count(f)
        assert n==2*3**t and valid(f,w)
        if t<=7:
            assert n==exact(f)
        full.append(dict(t=t,solutions=n,**r))
    large=[]
    for t in (8,16,32,64,128,256,512,1024):
        f=cycle(t)
        n,w=split_count(f)
        length=2+sum(1+sum(map(abs,c)) for c in f)
        assert length==8*t*t+6*t+2 and n==2*3**t
        k=t//8
        large.append(dict(t=t,N=length,solutions=n,witness_valid=valid(f,w),
                          min_terms=2**k,all_subsets_floor=-(-comb(8*k,k)//comb(4*k,k))))
    return dict(shifted_cycles=full,symmetric_grid=rows,positive_control=large)

if __name__=='__main__':
    print(json.dumps(run(),indent=2))
