"""Synthetic H4 checks with the local coupling, no fitted parameters."""
import json, math
from decimal import Decimal as Q, getcontext
import numpy as np
ALPHA_FINE_CODATA_2018 = 7.2973525693e-3
getcontext().prec=64
q=1-Q(str(ALPHA_FINE_CODATA_2018))*Q(1).exp().sqrt()
k=0
while q**k >= Q('0.01'):
    k+=1
assert q**k<Q('0.01')<=q**(k-1)
v=np.array([1,0,0,1],complex)/math.sqrt(2)
u=np.array([0,1,1,0],complex)/math.sqrt(2)
G=np.outer(v,v.conj())
G2=np.outer(u,u.conj())
I=np.eye(4)
def read(X):
    return G@X@G+(I-G)@X@(I-G)
def probe(p,r):
    w=np.kron([p,1-p],[r,1-r])
    def state(X):
        return np.dot(w,np.diag(X))
    def flow(t,X):
        phase=np.exp(1j*t*np.log(w))
        return phase[:,None]*X*phase.conj()[None,:]
    X=np.diag([0,0,0,1])
    rng=np.random.default_rng(418)
    samples=[X,G,G2]+[rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)) for _ in range(30)]
    gap=math.log(w[0])-math.log(w[3])
    t=1 if abs(gap)<1e-12 else math.pi/(2*gap)
    for M in samples:
        formula=(p+r-1)*(M[3,3]-M[0,0])/2
        assert abs(state(read(M))-state(M)-formula)<1e-12
        for n in (0,1,7,k):
            a=float(q**n)
            result=read(M)+a*(M-read(M))
            assert abs(state(result)-state(M)-(1-a)*formula)<1e-12
    err=np.linalg.norm(flow(t,read(G))-read(flow(t,G)))
    moved=np.linalg.norm(flow(t,G2)-G2)
    if abs(p+r-1)<1e-12:
        assert err<1e-12 and moved>0.1
    else:
        assert err>0.1
    return dict(p0=p,p1=r,defect=float((state(read(X))-state(X)).real),
                time=t,commutator=float(err),other_pair_displacement=float(moved),
                records=len(samples))
print(json.dumps(dict(alpha=ALPHA_FINE_CODATA_2018,precision=getcontext().prec,
                      threshold='0.01',first_strictly_below=k,previous=str(q**(k-1)),
                      current=str(q**k),profiles=[probe(1/3,2/3),probe(1/3,1/3),probe(2/3,2/3)]),
                 indent=2))