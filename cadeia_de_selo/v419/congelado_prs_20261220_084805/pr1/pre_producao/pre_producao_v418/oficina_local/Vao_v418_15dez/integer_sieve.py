"""Exact integer post-processing of approximate absolute traces. Readings in this
control are produced by enumeration or from an explicit test family."""
from decimal import Decimal as D, getcontext
from itertools import product
from collections import Counter
from math import isqrt
from pathlib import Path
import json
from moments_lib import instances
if not __debug__: raise RuntimeError("Run without -O")
here=Path(__file__).resolve().parent
ALPHA_FINE_CODATA_2018 = D(json.loads((here/'INPUT_ALPHA.json').read_text(encoding='utf8'))['value'])
def degree(n):
    d=isqrt(2*(n+3))+2
    while (d-1)*(d-2)//2>=n+3: d-=1
    assert (d-1)*(d-2)//2<n+3<=d*(d-1)//2
    return d
def evaluate(n,p,rows):
    # The only arguments for the reconstruction are the dimension,
    # the calibrated attenuation and the integer readings.
    d=degree(n)
    assert len(rows)==d+1
    B=1<<(n+7)
    assert 0<=2*p<=B
    den=128
    bits=0
    ops=0
    for j in range(1,d+1):
        b,powp=B**j,p**j
        z=[b*rhs-powp*lhs for lhs,rhs in zip(rows,rows[1:])]
        ops+=len(z)
        den*=b-powp
        bits=max(bits,den.bit_length(),max(abs(v).bit_length() for v in z))
        rows=z
    assert bits<=n+9+d+(n+7)*(d*(d+1)//2)
    assert ops==d*(d+1)//2
    return (2*rows[0]+den)//(2*den),bits,ops
def setup(n):
    global a, p, d, powers
    getcontext().prec=max(75,n//3+60)
    beta=ALPHA_FINE_CODATA_2018*(D(1)/2).exp()
    a=(1-beta)**58
    p=int(a*D(1<<(n+7)))
    assert abs(a-D(p)/D(1<<(n+7)))<=D(1)/D(1<<(n+7))
    d=degree(n)
    powers=[a**i for i in range(d+1)]
def trial(n,h):
    assert sum(h.values())==2**n
    # Opposite worst-case directions for each linear coefficient.
    scaled=[128*sum(v*z**c for c,v in h.items()) for z in powers]
    maxbits=0
    for sign in (0,1,-1):
        rows=[]
        for i,value in enumerate(scaled):
            offset=sign*(-1)**(d-i)
            if offset==0: row=round(value)
            elif offset==1: row=int(value)+1
            else: row=int(value)-int(value==int(value))
            assert abs(D(row)-value)<=1
            rows.append(row)
        got,bits,ops=evaluate(n,p,rows)
        assert got==h.get(0,0)
        maxbits=max(maxbits,bits)
    return dict(n=n,d=d,readings=d+1,old_steps=58*(n+3),new_steps=58*d,
                updates=ops,max_bits=maxbits,models=h.get(0,0))
seen=Counter()
largest=0
prior=None
for n,cs in instances():
    if n!=prior: setup(n)
    prior=n
    h=Counter(sum(not any(w[abs(i)-1]==(i>0) for i in c) for c in cs)
              for w in product([False,True],repeat=n))
    test=trial(n,h)
    seen[n]+=1
    largest=max(largest,test['max_bits'])
examples=[]
for n in (6,64,560,1000):
    setup(n)
    examples.append(trial(n,{0:1,1:2**n-1}))
    if n<=1000:
        trial(n,{0:2**n})
        trial(n,{1:2**n})
        trial(n,{0:1,d+1:2**n-1})
print(json.dumps(dict(exhaustive_words_per_instance=True,instances=sum(seen.values()),
    grid_runs=3*sum(seen.values()),max_bits_small=largest,test_counts=dict(seen),
    analytic_examples=examples),indent=2))