"""Direct checks of the local projector, including an independent block table."""
from collections import Counter
from itertools import product
from random import Random
import json
from pathlib import Path
from hashlib import sha256
from local_project import woven,solve
from verify import values
from cover import solve as plain,schedules
from verify_cover import log

def run():
    rng=Random(418)
    tally=Counter()
    for trial in range(400):
        n=rng.randint(1,9)
        g=[tuple(rng.choice([1,-1])*rng.randint(1,n)
                 for _ in range(rng.randint(0 if trial%7==0 else 1,5)))
           for _ in range(rng.randint(1,15))]
        want='SAT' if any(values(g,n)) else 'UNSAT'
        r=solve(g,cap=3+trial%5,passes=n)
        assert r['status']==want
        tally[want]+=1
        for key in ['tables','accepted','rejected']:
            tally[key]+=r['local'][key]
    def nae(*xs):
        return len(set(xs))==2
    words=Counter()
    for word in product([0,1],repeat=7):
        a,b,c,d,e,f,g=word
        if all([nae(b,d,f),nae(b,e,g),nae(a,d,e),nae(a,f,g),nae(c,d,g),nae(c,e,f)]):
            words[''.join(map(str,word[:3]))]+=1
    assert set(words)=={'000','111'}
    table=[]
    for t in [3,4,5,8,15,16,63,64,127,128,255,256,511,512,1023,1024]:
        f=woven(t)
        before=None
        if t<=5:
            before=log(plain(f))
            assert before['method']=='packing'
            if t%2: assert before['calls']==7**t
        r=log(solve(f))
        assert r['status']==('UNSAT' if t%2 else 'SAT')
        assert before is None or r['status']==before['status']
        assert r['local']['accepted']==t and r['local']['input_words']==128*t
        assert r['tail']['calls']==1
        table.append(dict(t=t,before=before,after=r))
    return dict(seed=418,small_cases=400,tally=tally,block_assignments=words,tests=table,
        sources={p:sha256((Path(__file__).parent/p).read_bytes()).hexdigest() for p in
                 ['verify_local.py','local_project.py','quotient.py','cover.py','verify_cover.py','verify.py']})
if __name__=='__main__':
    print(json.dumps(run(),indent=2))
