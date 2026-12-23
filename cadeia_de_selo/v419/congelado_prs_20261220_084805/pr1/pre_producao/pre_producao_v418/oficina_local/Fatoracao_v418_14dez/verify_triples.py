"""Truth tables for all ternary relations plus exact checks of mixed CNF."""
from collections import Counter
import json
from pathlib import Path
from hashlib import sha256
from random import Random
from math import comb
import hybrid
from verify import values,trap
from triples import compress,dense,run,words,table

def check():
    rng=Random(418)
    tally=Counter()
    for mask in range(256):
        forbidden={w for i,w in enumerate(words) if (mask>>i)&1}
        f=[tuple(-(i+1) if v else i+1 for i,v in enumerate(w)) for w in sorted(forbidden)]
        g,s=compress(f)
        good=table(forbidden) is not None
        tally['exact' if good else 'kept']+=1
        assert values(f,3)==values(g,3)==[w not in forbidden for w in words]
        assert s['nonlinear']==(0 if good else len(f))
    cases=Counter()
    for _ in range(300):
        n=rng.randint(3,8)
        f=[tuple(rng.randint(1,n)*rng.choice([-1,1]) for _ in range(rng.randint(1,5)))
           for _ in range(rng.randint(0,14))]
        for _ in range(rng.randint(1,4)):
            tri=rng.sample(range(1,n+1),3)
            f.extend(tuple(-x if v else x for x,v in zip(tri,w)) for w in words if rng.getrandbits(1))
        g,s=compress(f)
        tv=values(f,n)
        assert tv==values(g,n)
        r=run(f)
        assert r['status']==('SAT' if any(tv) else 'UNSAT')
        cases[r['status']]+=1
    tested=[]
    for n in [4,5,6,7,8,9,10,12,16,32,64]:
        f=dense(n)
        assert len(f)==6*comb(n,3)
        if n<=10:
            assert sum(values(f,n))==2
        before=[]
        for i in range(2 if n<=10 else 0):
            perm=list(range(1,n+1))
            if i: rng.shuffle(perm)
            initial=hybrid.run([tuple((1 if x>0 else -1)*perm[abs(x)-1] for x in c) for c in f])
            assert initial['status']=='SAT' and initial['leaves']>=2**(n-3)
            before.append([initial['leaves'],initial['work']])
        r=run(f)
        assert r['groups']==r['accepted']==comb(n,3) and r['calls']==1
        assert r['nonlinear']==0 and r['status']=='SAT' and r['emitted']==n*(n-1)
        tested.append(dict(n=n,rows=len(f),raw_leaves_work=before,compressed=r))
    trials=[]
    for k in [1,2,12,64,1024]:
        r=run(trap(k))
        assert r['status']=='UNSAT' and r['nonlinear']==0 and r['calls']==1
        trials.append(dict(k=k,compressed=r))
    return dict(seed=418,relations=tally,controls=cases,dense=tested,trap=trials,
                sources={p:sha256((Path(__file__).parent/p).read_bytes()).hexdigest() for p in
                ['verify_triples.py','triples.py','quotient.py','cover.py','hybrid.py','verify.py','eliminate.py']})

if __name__=='__main__':
    print(json.dumps(check(),indent=2))
