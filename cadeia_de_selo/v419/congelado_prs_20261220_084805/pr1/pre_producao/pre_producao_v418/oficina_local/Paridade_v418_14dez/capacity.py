"""Search for checkable pair-count certificates and fall back to mixed solving."""
from itertools import combinations
from collections import Counter,defaultdict
from combine import decide

def capacity(f):
    if any(type(x) is not int or x==0 for c in f for x in c):
        raise ValueError("bad literal")
    words=set(frozenset(row) for row in f)
    triples=sorted(tuple(sorted(c)) for c in words if len(c)==3 and min(c)>0
                   and frozenset(-x for x in c) in words)
    work=Counter(rows=len(f),paired_triples=len(triples))
    if not triples:
        return None,dict(work)
    near=defaultdict(set)
    for c in triples:
        for x in c:
            near[x].update(c)
    candidates={frozenset(group) for group in near.values()}
    candidates.add(frozenset(near))
    for vs in sorted(candidates,key=lambda v:(len(v),sorted(v))):
        work['groups']+=1
        selected=[]
        seen=set()
        for c in triples:
            work['triple_checks']+=1
            if all(x in vs for x in c):
                pairs=list(combinations(c,2))
                if not seen.intersection(pairs):
                    selected.append(c)
                    seen.update(pairs)
        n=len(vs)
        if 2*len(selected)>n*n//4:
            proof=dict(vertices=sorted(vs),triples=selected,demand=2*len(selected),bound=n*n//4)
            return proof,dict(work)
    return None,dict(work)

def solve(f,k=3):
    raw=list(map(tuple,f))
    certificate,work=capacity(raw)
    if certificate:
        return dict(status='UNSAT',route='capacity',certificate=certificate,
                    capacity_work=work,trials=0,witness=None)
    return dict(capacity_work=work,**decide(raw,k))

def four_sets(t):
    rows=[]
    for i in range(t):
        vs=[1]+list(range(2+6*i,8+6*i))
        for c in combinations(vs,4):
            rows.extend((c,tuple(-x for x in c)))
    return rows
