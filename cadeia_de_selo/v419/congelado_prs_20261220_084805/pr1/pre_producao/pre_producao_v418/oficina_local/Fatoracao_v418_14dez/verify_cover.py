"""Run truth-set checks plus positive and negative parameter controls."""
from hashlib import sha256
from pathlib import Path
from random import Random
from collections import Counter
import json
from verify import trap,values
from hybrid import run as hybrid
from cover import solve as cover
from quotient import ring,decide,reduce_pairs
from split.families import cycle,controls,adversary

def log(r):
    return {k:v for k,v in r.items() if k!='witness'}

def reordered(f,a):
    def swap(l):
        i=abs(l)
        v=a if i==1 else 1 if i==a else i
        return v if l>0 else -v
    return [tuple(map(swap,c)) for c in f]

def run():
    rng=Random(418)
    cases=[[],[()],[(),()],[(3,-3)],[(2,2),(1,1,1),(-1,2),(1,-2)]]
    for _ in range(400):
        n=rng.randint(1,8)
        f=[tuple(rng.choice([-1,1])*rng.randint(1,n) for _ in range(rng.randint(1,5)))
           for _ in range(rng.randint(1,14))]
        if n>1:
            for _ in range(rng.randint(0,3)):
                x,y=rng.sample(range(1,n+1),2)
                y*=rng.choice([-1,1])
                f.extend([(x,y),(-x,-y)])
        cases.append(f)
    cases+=list(controls())+[trap(3),ring(3),ring(4)]
    tally=Counter()
    for f in cases:
        n=max((abs(x) for c in f for x in c),default=0)
        sat='SAT' if any(values(f,n)) else 'UNSAT'
        a,b=cover(f),decide(f)
        assert sat==a['status']==b['status']
        tally[sat]+=1
        tally[a['method']]+=1
        tally['merged']+=int(bool(b['rounds']))
        if a['pack_size'] is not None:
            assert 3*a['pack_size']<=a['n'] and a['calls']<=7**a['pack_size']
    negative=[]
    for t in [3,4,5,7,9,11,16,63,64,127,256,511,512,1023,1024]:
        f=ring(t)
        ans='SAT' if t%2==0 else 'UNSAT'
        r=decide(f)
        assert r['status']==ans and r['calls']==1 and len(r['rounds'])==2
        old=None
        if t<=11:
            old=log(cover(f))
            assert old['status']==ans and old['cover_size']==t and old['pack_size']==t
            if t%2: assert old['calls']==2**t
        negative.append(dict(t=t,rows=len(f),before=old,after=log(r)))
    change=[]
    for k in [1,2,3,4,8,10,12,16,32,64,128,256,512,1024]:
        f=trap(k)
        g=reordered(f,k+1)
        r=hybrid(g)
        c=cover(f)
        assert c['first']==(1 if k==1 else k+1) and c['calls']==2
        assert r['leaves']==2 and r['status']==c['status']=='UNSAT'
        assert r['N']>0
        change.append(dict(k=k,raw_N=15*k*k+31*k+10,after_swap=log(r),by_cover=log(c)))
    return dict(seed=418,checks=len(cases),tally=tally,reordered=change,rings=negative,
                sources={p:sha256((Path(__file__).parent/p).read_bytes()).hexdigest()
                         for p in ['verify_cover.py','cover.py','quotient.py','hybrid.py','verify.py','eliminate.py','split/families.py']})
if __name__=='__main__':
    print(json.dumps(run(),indent=2))
