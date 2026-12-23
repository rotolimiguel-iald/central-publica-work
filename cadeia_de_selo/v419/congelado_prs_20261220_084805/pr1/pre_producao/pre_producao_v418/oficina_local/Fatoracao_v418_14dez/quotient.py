"""Signed equivalence quotient before branching. No external SAT code."""
from collections import defaultdict
from cover import normalize, solve
from eliminate import ok

def reduce_pairs(raw):
    f=normalize(raw)
    names=sorted({abs(l) for c in raw for l in c})
    # Old variable v equals the signed variable rep[v].
    rep={x:x for x in names}
    phases=[]
    while True:
        arcs=defaultdict(list)
        binary={tuple(c) for c in f if len(c)==2}
        for x,y in sorted(binary):
            if x>0 and (-x,-y) in binary:
                # (x or y) and (!x or !y) imply x is the opposite of y.
                sign=-1 if y>0 else 1
                arcs[x].append((abs(y),sign))
                arcs[abs(y)].append((x,sign))
        if not arcs:
            return f,rep,phases
        link={}
        before=len({abs(x) for c in f for x in c})
        log=dict(before=before,equations=sum(map(len,arcs.values()))//2)
        phases.append(log)
        for root in sorted(arcs):
            if root in link:
                continue
            link[root]=root
            stack=[root]
            while stack:
                u=stack.pop()
                for v,s in arcs[u]:
                    label=s*link[u]
                    if v in link:
                        if link[v]!=label:
                            log['contradiction']=True
                            return [()],rep,phases
                    else:
                        link[v]=label
                        stack.append(v)
        def image(x):
            return (1 if x>0 else -1)*link.get(abs(x),abs(x))
        rep={x:image(y) for x,y in rep.items()}
        f=normalize([tuple(image(x) for x in c) for c in f])
        log['after']=len({abs(x) for c in f for x in c})
        assert log['after']<before

def decide(raw):
    f,rep,trace=reduce_pairs(raw)
    r=solve(f)
    model=r.pop('witness')
    lifted=None
    if model is not None:
        # Representatives of free classes can all be false.
        lifted={x:(model.get(abs(y),False)==(y>0)) for x,y in rep.items()}
        assert ok(raw,lifted)
    return dict(witness=lifted,rounds=trace,**r)

def ring(t):
    """Two triples per block. Binary pairs attach them in an odd or even cycle."""
    assert t>=3
    f=[]
    for i in range(t):
        a,b,c=3*i+1,3*i+2,3*i+3
        v=3*((i+1)%t)+1
        f.extend([(a,b,c),(-a,-b,-c),(-b,c),(b,-c),(-b,v),(b,-v)])
    return f
