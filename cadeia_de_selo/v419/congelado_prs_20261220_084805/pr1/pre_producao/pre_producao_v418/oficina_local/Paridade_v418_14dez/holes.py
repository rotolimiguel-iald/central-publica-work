"""Two-sided uniform clause certificates. Binomial counts, no powersets."""
from collections import Counter,defaultdict
from math import comb
from capacity import solve as backup

def shortage(f):
    if any(type(x) is not int or x==0 for c in f for x in c):
        raise ValueError('invalid literal')
    pos,neg=set(),set()
    near=defaultdict(set)
    for c in f:
        if not c:
            continue
        if min(c)>0 or max(c)<0:
            vs=frozenset(map(abs,c))
            (pos if min(c)>0 else neg).add(vs)
            for i in vs:
                near[i].update(vs)
    counts=Counter(rows=len(f),distinct_mono=len(pos)+len(neg))
    if pos and neg:
        scopes={frozenset(t) for t in near.values()}|{frozenset(near)}
        for v in sorted(scopes,key=lambda s:(len(s),sorted(s))):
            counts['scopes']+=1
            counts['inclusions']+=len(pos)+len(neg)
            p=Counter(len(t) for t in pos if t<=v)
            q=Counter(len(t) for t in neg if t<=v)
            n=len(v)
            for a in sorted(p):
                for b in sorted(q):
                    counts['width_pairs']+=1
                    if a+b>n+1:
                        continue
                    left=comb(n,a)-p[a]
                    right=comb(n,b)-q[b]
                    for z in range(n+1):
                        counts['splits']+=1
                        if comb(z,a)<=left and comb(n-z,b)<=right:
                            break
                    else:
                        return dict(vertices=sorted(v),a=a,b=b,p=p[a],q=q[b],
                                    left=left,right=right),dict(counts)
    return None,dict(counts)

def combined(f):
    raw=list(map(tuple,f))
    cert,stats=shortage(raw)
    if cert:
        return dict(status='UNSAT',route='missing',trials=0,certificate=cert,
                    missing_work=stats,witness=None)
    return dict(missing_work=stats,**backup(raw))
