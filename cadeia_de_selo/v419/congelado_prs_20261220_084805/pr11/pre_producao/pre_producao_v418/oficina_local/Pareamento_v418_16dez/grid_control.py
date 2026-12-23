"""Finite tests on measured control formulas. Reference generation enumerates."""
import sys, json
from decimal import Decimal as Q, getcontext, ROUND_CEILING
from pathlib import Path
sys.dont_write_bytecode = True
from live_control import histogram, ALPHA_FINE_CODATA_2018

getcontext().prec=74
beta=Q(str(ALPHA_FINE_CODATA_2018))*Q(1).exp().sqrt()
D=1
while Q(1)/D>beta/4:
    D*=2
B=int(D*beta/2)
assert 0<B<D and Q(B)/D<=beta/2

def sample(n,k,weights,offset):
    def mass(i):
        return sum(Q(m)*(1-beta)**(i*c) for c,m in weights.items())
    r=mass(k+1)/mass(k)
    z=r+beta*offset
    a=int((D*(z+beta/8)).to_integral_value(rounding=ROUND_CEILING))
    assert r<=Q(a)/D<=r+beta/2
    if D<a+B:
        return True,a
    if 2**n*a**(k+1)<D**(k+1):
        return False,a
    return None,a

def main():
    data=json.loads(Path(__file__).with_name('LIVE.json').read_text(encoding='utf8'))
    results=[]
    for i,t in enumerate(data['checks']):
        n=t['n']
        h=histogram(n,t['formula'])
        verdict=bool(h[0])
        assert verdict==t['stop'][0]
        for offset in map(Q,['-0.124','0','0.124']):
            k=0
            while True:
                ans,a=sample(n,k,h,offset)
                if ans is not None:
                    break
                k+=1
                assert k<=n*D
            direct,late=sample(n,n*D,h,offset)
            assert ans==verdict==direct==(D<late+B)
            results.append(dict(case=i,offset=str(offset),first=k,upper=a,bit=ans,
                                index=n*D,upper_direct=late))
    print(json.dumps(dict(D=D,B=B,precision=getcontext().prec,verified=len(results),
                          tests=results),indent=2))
if __name__=='__main__':
    main()