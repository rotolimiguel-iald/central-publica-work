"""Independent exact calibration and finite controls. Uses no oracle in the reading."""
from collections import Counter
from fractions import Fraction as Q
from decimal import Decimal as D, getcontext
from itertools import product
from math import factorial
from pathlib import Path
import json
from moments_lib import instances
getcontext().prec = 65
if not __debug__:
    raise RuntimeError("Run without -O")
here=Path(__file__).resolve().parent
alpha=json.loads((here/'INPUT_ALPHA.json').read_text(encoding="utf8"))
ALPHA_FINE_CODATA_2018 = D(alpha['value'])
beta = ALPHA_FINE_CODATA_2018 * (D(1)/2).exp()
q = 1-beta
# exp(1/2): ratio of successive terms after the first omitted term <=1/(2*(k+2)).
k=22
lo=sum(Q(1,2**i*factorial(i)) for i in range(k+1))
hi=lo+Q(1,2**(k+1)*factorial(k+1))/(1-Q(1,2*(k+2)))
def cover(x,y,places=20):
    s=10**places
    return Q(int(x*s),s),Q(int(y*s)+1,s)
ql,qh=cover(1-Q(ALPHA_FINE_CODATA_2018)*hi,1-Q(ALPHA_FINE_CODATA_2018)*lo)
assert 0<ql<Q(q)<qh<1
def rat_str(x): return str(D(x.numerator)/D(x.denominator))
def first(target):
    m=1
    while qh**m>target: m+=1
    assert ql**(m-1)>target>qh**m
    return m
m=first(Q(1,2))
s=first(Q(4,5))
a=q**m
assert m==58 and s==19
def histo(n,cs):
    hist=Counter()
    for word in product((False, True),repeat=n):
        cost=sum(not any(word[abs(i)-1]==(i>0) for i in c) for c in cs)
        hist[cost]+=1
    return hist
# Prefix family C_i = (!x_1 or ... or !x_{i-1} or x_i).
for n in range(1,13):
    cs=[[-j for j in range(1,i)]+[i] for i in range(1,n+1)]
    assert histo(n,cs)==Counter({0:1,1:2**n-1})
# For a>1/2, x=(2^n-1)*a^(n+2) increases with n, R decreases.
al,ah=cover(ql**(m-1),qh**(m-1),16)
assert Q(1,2)<al<ah<1
def edge(n,cut):
    xlo=(2**n-1)*al**(n+2)
    xhi=(2**n-1)*ah**(n+2)
    # R = a+(1-a)/(1+x) increases in a and decreases in x.
    lower=al+(1-al)/(1+xhi)
    upper=ah+(1-ah)/(1+xlo)
    assert (lower>cut) or (upper<cut)
    return dict(n=n,lo=rat_str(lower)[:21],hi=rat_str(upper)[:21],above=lower>cut)
def crossing(cut):
    def approx(n):
        v=q**(m-1)
        return v+(1-v)/(1+(2**n-1)*v**(n+2))
    n=1
    while approx(n)>D(cut.numerator)/D(cut.denominator): n+=1
    pair=[edge(n-1,cut),edge(n,cut)]
    assert pair[0]['above'] and not pair[1]['above']
    return pair
hits=Counter()
for n,cs in instances():
    hist=histo(n,cs)
    ok=bool(hist[0])
    hits['SAT' if ok else 'UNSAT']+=1
    t=a**(n+2)
    before=sum(count*t**cost for cost,count in hist.items())
    for delay in (1,s,m):
        v=q**delay
        after=sum(count*(t*v)**cost for cost,count in hist.items())
        R=after/before
        d=(1-R)/(1-v)
        eps=D(1).scaleb(-55)
        if ok:
            assert d<D(1)/5
        else:
            assert d+eps>=1
        if delay==m:
            if ok: assert R-D(1)/5>D(7)/10
            else: assert R+D(1)/5<=D(7)/10
            assert (round(R*8)>=6)==ok
def block(i):
    v=q**i
    return dict(m=i,a=v,loss=1-v,gain=(1-v)/beta,center=1-3*(1-v)/5,
                radius=2*(1-v)/5)
result=dict(alpha=alpha['value'],beta=beta,half=D(2).ln()/(-q.ln()),
            sufficient=D(2).ln()/beta,first_half=m,first_fifth_loss=s,
            complement_interval=[rat_str(ql),rat_str(qh)],taylor_degree=k,
            blocks=[block(i) for i in (1,s-1,s,m-1,m)],
            sharp_sat_floor=(1+a**3)/(1+a*a),fixed_radius=min(D(7)/10-a,(1+a**3)/(1+a*a)-D(7)/10),
            first_below_09=crossing(Q(9,10)),first_below_07=crossing(Q(7,10)),
            histogram_range=[1,12],counts=dict(hits),checked=sum(hits.values()))
print(json.dumps(result,default=str,indent=2))