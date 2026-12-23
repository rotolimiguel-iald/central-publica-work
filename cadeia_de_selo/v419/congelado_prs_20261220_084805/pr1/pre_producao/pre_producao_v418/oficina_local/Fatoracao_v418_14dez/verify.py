"""Independent truth-table controls, projected width and exact work budgets."""
from itertools import product
from random import Random
import json,sys
from pathlib import Path
from hashlib import sha256
from collections import Counter
import hybrid
import eliminate as el
from split.families import guards, cycle, adversary, controls
from split.split_sat import solve as split_solve

def trap(k):
    a,b=k+1,k+2
    return [row for i in range(1,k+1) for row in (
        (i,a,-b),(i,-a,b),(i,-a,-b),(-i,a,b),(-i,a,-b),(-i,-a,b))]+[(a,b),(-a,-b)]

def values(f,n):
    return [all(any((l>0)==w[abs(l)-1] for l in c) for c in f)
            for w in product([False,True],repeat=n)]

def probe(f):
    n=max((abs(l) for c in f for l in c),default=0)
    truth=values(f,n)
    result='SAT' if any(truth) else 'UNSAT'
    full=hybrid.run(f)
    fast=hybrid.run(f,fast=True)
    assert full['status']==fast['status']==result
    for r in (full,fast):
        if result=='SAT':
            assert el.ok(f,r['witness'])
    if n<=4 or all(len(c)<=2 for c in f):
        d=el.decide(f,limit=20000)
        assert d['status']==result
    # Compare each possible suffix to the two input rows of its fiber.
    if n:
        g,_,_=el.one(f,1)
        shifted=[tuple(x-(1 if x>0 else -1) for x in c) for c in g]
        got=values(shifted,n-1)
        assert got==[a or b for a,b in zip(truth[:len(got)],truth[len(got):])]
    return result,2**max(0,n-1) if n else 0

def branch_report(f,fast=False):
    r=hybrid.run(f,fast=fast)
    r.pop('witness')
    return r

def run():
    rng=Random(418)
    cases=[[],[()],[(),()],[(-2,2)],[(1,1,1),(-1,)],[(3,-3,2),(-4,),(-3,2)]]
    for j in range(650):
        n=rng.randint(1,8)
        k=rng.choice([2,3,3,5])
        cases.append([tuple(rng.choice([-1,1])*rng.randint(1,n)
                            for _ in range(rng.randint(0 if j%4==0 else 1,k)))
                      for _ in range(rng.randint(1,9))])
    tally=Counter()
    fibers=0
    for f in cases:
        res,count=probe(f)
        tally[res]+=1
        fibers+=count
    dual=[]
    for t in [1,2,3,4,5,6,7,8,9,10]:
        f=adversary(t)
        r=branch_report(f)
        g=branch_report(f,True)
        assert r['leaves']==2**t and r['status']==g['status']=='UNSAT'
        dual.append(dict(t=t,fixed=r,fast=g))
    barriers=[]
    for t in [1,2,3,4,5,6,7,8,9,10,11,12]:
        f=trap(t)
        r=branch_report(f)
        g=branch_report(f,True)
        s=split_solve(f)
        assert r['status']==g['status']==s['status']=='UNSAT'
        assert r['leaves']==2**t and r['depth']==t
        if t<=7: assert not any(values(f,t+2))
        barriers.append(dict(t=t,fixed=r,fast=g,split=s['counters']))
    order=[]
    for t in [2,4,6,8,10,12,14,16,32,64,128,256,512,1024]:
        f=guards(t)
        zlast=list(range(t+1,3*t+3))+list(range(1,t+1))
        d=el.decide(f,zlast)
        assert d['status']=='SAT' and d['cheap'] and el.ok(f,d['witness'])
        prefix=None
        if t<=16:
            p=tuple(f)
            raw=0
            for i in range(1,t+1):
                p,_,stats=el.one(p,i)
                raw+=stats['pairs']
                assert len(p)==4*t+2*(t-i)+2**i
            prefix=dict(projected_rows=len(p),guard_rows=4*t,pair_only=len(p)-4*t,
                        generated=raw)
            assert raw==2**(t+1)-2
        order.append(dict(t=t,N=d['N'],initial_rows=len(f),selectors_first=prefix,
                          selectors_last={k:d[k] for k in ['status','extra','work','peak','generated','cheap']}))
    two=[]
    for f in controls():
        r=branch_report(f)
        g=branch_report(f,True)
        n=sum(values(f,9))
        assert r['status']==g['status']==('SAT' if n else 'UNSAT')
        two.append(dict(models=n,fixed=r,fast=g))
    return dict(python=sys.version.split()[0],seed=418,checks=dict(cases=len(cases),answers=tally,suffixes=fibers),
                adversary=dual,trap=barriers,guarded=order,controls=two,
                sources={p:sha256((Path(__file__).parent/p).read_bytes()).hexdigest() for p in
                         ['verify.py','eliminate.py','hybrid.py','split/families.py','split/split_sat.py']})
if __name__=='__main__':
    print(json.dumps(run(),indent=2))
