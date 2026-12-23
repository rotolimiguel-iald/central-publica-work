"""Small exhaustive controls, exact integers only. This is not a SAT time bound."""
import json
from collections import Counter
from fractions import Fraction as Rat
from itertools import product
from moments_lib import instances

def response(hist,k):
    m = max(hist,default=0)
    return Rat(sum(v << (k*(m-c)) for c,v in hist.items()), 1 << (k*m))

def compare(n,clauses):
    hist=Counter()
    for word in product((False,True), repeat=n):
        cost=sum(not any(word[abs(i)-1]==(i>0) for i in c) for c in clauses)
        hist[cost]+=1
    before=response(hist,n+2)
    after=response(hist,n+3)
    r=after/before
    ok=bool(hist[0])
    if ok:
        assert r > Rat(9,10)
    else:
        assert r <= Rat(1,2)
    assert ok==(r>Rat(7,10))
    assert before-after<=Rat(1,4)
    assert (r-Rat(1,5) > Rat(7,10)) if ok else (r+Rat(1,5) <= Rat(7,10))
    # Nearest eighth of the ratio is safe inside the strict margin.
    grid=Rat(round(r*8),8)
    assert abs(grid-r)<=Rat(1,16) and ok==(grid>Rat(7,10))
    # Raw tape has L positions. Unused letters only replicate each assignment.
    L=sum(abs(v) for c in clauses for v in c)+len(clauses)+2
    if L>=n:
        full={c:v<<(L-n) for c,v in hist.items()}
    else:
        copies=1<<(n-L)
        assert all(v%copies==0 for v in hist.values())
        full={c:v//copies for c,v in hist.items()}
    m=len(clauses)
    def numerator(k):
        return sum(v<<(k*(m-c)) for c,v in full.items())
    left=7*(1<<m)*numerator(L+2)
    right=10*numerator(L+3)
    assert (left<right)==ok and max(left,right).bit_length() <= (L+2)**2
    return ok,r,before,after,hist

cnt=Counter()
edge={}
for n,clauses in instances():
    ok,r,x,y,h=compare(n,clauses)
    label="SAT" if ok else "UNSAT"
    cnt[label]+=1
    if label not in edge or (ok and r<edge[label][0]) or (not ok and r>edge[label][0]):
        edge[label]=(r,dict(n=n,clauses=clauses,hist=h,ratio=str(r)))
pairs=[]
for tag,sgn in [("equal",-1),("different",1)]:
    clauses=[c for a,b in [(1,2),(2,3),(3,1)] for c in [[a,b*sgn],[-a,-b*sgn]]]
    ok,r,x,y,h=compare(3,clauses)
    pairs.append(dict(tag=tag,models=h[0],before=str(x),after=str(y),ratio=str(r)))
small=[]
for n in [8,16,32,64,128,256,512]:
    x=(1+Rat(1,1<<(n+2)))**n
    y=(1+Rat(1,1<<(n+3)))**n
    assert 1<=x<=Rat(5,4) and 5*y>=4*x
    small.append(dict(n=n,normalized_signal_float=float(x/(1<<n)),ratio_float=float(y/x)))
near=[]
for n in [0,1,2,3,4,8,12,32,128,512,1024]:
    # Forbid each possible position of the first zero, leaving only all ones.
    N=1<<n
    r=Rat(9*N-1,10*N-2)
    assert r>Rat(9,10) and r-Rat(9,10)==Rat(4,50*N-10)
    if n<=12:
        prefix=[[-j for j in range(1,i)]+[i] for i in range(1,n+1)]
        found,measured,before,after,hist=compare(n,prefix)
        assert found and measured==r and hist[0]==1 and hist[1]==N-1
    near.append(dict(n=n,ratio=str(r),gap=str(r-Rat(9,10)),checked_by_enumeration=n<=12))
print(json.dumps(dict(prefix_family=near,counts=cnt,checked=sum(cnt.values()),edge={k:v[1] for k,v in edge.items()},
                      same_two_moments=pairs,positive_units_closed_form=small),indent=2))
