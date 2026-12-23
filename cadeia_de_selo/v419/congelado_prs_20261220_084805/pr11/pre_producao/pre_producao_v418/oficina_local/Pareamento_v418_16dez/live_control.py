"""Differential checks, including an enumerative reference for ratio calibration."""
import sys, json, math
from collections import Counter
from itertools import permutations
sys.dont_write_bytecode=True
from control import instances, reference, norm, child, example, DEAD, run

ALPHA_FINE_CODATA_2018=7.2973525693e-3
coupling=ALPHA_FINE_CODATA_2018*math.sqrt(math.e)

def prune(s):
    return ((),) if () in s else tuple(x for x in s if x!=DEAD)

def advance(s):
    if not s or s==((),): return s
    seq=[child(x,a) for x in s for a in (1,-1)]
    return prune(tuple(reversed(dict.fromkeys(reversed(seq)))))

def live(f):
    s=prune((norm(tuple(tuple(c) for c in f)),))
    seen=[]
    while True:
        seen.append(len(s))
        t=advance(s)
        if t==s:
            assert s in ((),((),))
            return bool(s),len(seen)-1,seen
        assert len(seen)<=max([0]+[abs(i) for c in f for i in c])
        s=t

def histogram(n,f):
    return Counter(sum(not any(((w>>(abs(i)-1))&1)==(i>0) for i in c) for c in f)
                   for w in range(1<<n))

def guard(n,f,perturb):
    # A synthetic reading. This explicit sum is exponential in n.
    weights=histogram(n,f)
    k=0
    b=coupling
    while True:
        def mass(k):
            return math.fsum(m*(1-b)**(k*c) for c,m in weights.items())
        ratio=mass(k+1)/mass(k)
        z=ratio+perturb*b
        assert abs(z-ratio)<b/4
        if z>1-3*b/4:
            verdict=True
            break
        if 2**n*(z+b/4)**(k+1)<1:
            verdict=False
            break
        k+=1
        assert k<=math.floor(2*n*math.log(2)/b)
    assert verdict==(weights[0]>0)
    return [k,verdict]

def main():
    counts=Counter()
    for n,f in instances():
        b,k,width=live(f)
        assert (b,k)==reference(f)
        counts['tested']+=1
        counts['growing']+=any(x<y for x,y in zip(width,width[1:]))
        counts['plateau_before_stop']+=any(x==y for x,y in zip(width,width[1:]))
    cuts=[]
    for perm in permutations(range(1,7)):
        f=[[(1 if v>0 else -1)*perm[abs(v)-1] for v in c] for c in example(2)]
        b,k,w=live(f)
        cut=max(perm[:2])-1
        assert b and cut<k and w[cut]>=2
        cuts.append(w[cut])
    phis=[(0,[]),(0,[[]]),(2,[[1,2],[-1,-2],[1,-2],[-1,2]]),
          (2,[[1,2],[-1,-2],[1,2],[-1,-2]]),(2,[[1],[-1],[2]]),
          (6,example(2)),(4,[[i] for i in range(1,5)])]
    offsets=[-0.249,0,0.249]
    tests=[dict(n=n,formula=f,stop=live(f),ratio_tests=[guard(n,f,u) for u in offsets],
                last_index=math.floor(2*n*math.log(2)/coupling)) for n,f in phis]
    print(json.dumps(dict(counts,orders=len(cuts),min_cut=min(cuts),max_cut=max(cuts),
                          offsets=offsets,checks=tests),indent=2))

if __name__=='__main__':
    main()