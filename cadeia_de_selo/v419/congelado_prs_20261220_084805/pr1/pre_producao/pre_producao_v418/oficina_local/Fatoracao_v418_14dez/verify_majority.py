"""Independent majority and two-bit interface controls."""
from itertools import combinations, product
from collections import Counter
from random import Random
from pathlib import Path
from hashlib import sha256
import json
from triples import table,words
from eliminate import ok,tape
from verify import values

def check():
    relations=Counter()
    for mask in range(256):
        good={w for i,w in enumerate(words) if (mask>>i)&1}
        closed=all(tuple(sum(v)>=2 for v in zip(*abc)) in good for abc in combinations(good,3))
        assert (table(set(words)-good) is not None)==closed
        relations['closed' if closed else 'open']+=1
    rng=Random(418)
    controls=[[],[()],[(),()],[(1,),(-1,)],[(1,2,3)]]
    for _ in range(300):
        n=rng.randint(1,8)
        controls.append([tuple(rng.randint(1,n)*rng.choice([-1,1]) for _ in range(rng.randint(0,6)))
                         for _ in range(rng.randint(0,16))])
    tally=Counter()
    for raw in controls:
        n=max((abs(l) for c in raw for l in c),default=0)
        guarded=[(-1,-2)+tuple(l+2 if l>0 else l-2 for l in c) for c in raw]
        assert tape(guarded)==tape(raw)+3*len(raw)+2*sum(map(len,raw))<=4*tape(raw)
        answer=any(values(raw,n))
        bits=values(guarded,n+2)
        entries=tuple(any(bits[i:i+(1<<n)]) for i in range(0,4<<n,1<<n))
        assert entries==(True,True,True,answer)
        tally['SAT' if answer else 'UNSAT']+=1
    return dict(seed=418,classification=relations,pair_reduction=tally,
                sources={p:sha256((Path(__file__).parent/p).read_bytes()).hexdigest() for p in
                ['verify_majority.py','triples.py','verify.py','eliminate.py']})
if __name__=='__main__':
    print(json.dumps(check(),indent=2))
