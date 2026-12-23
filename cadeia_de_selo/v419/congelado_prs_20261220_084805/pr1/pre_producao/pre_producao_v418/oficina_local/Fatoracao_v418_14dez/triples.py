"""Exact groupwise reduction of ternary clauses using all three binary projections."""
from itertools import combinations, product
from collections import defaultdict
from cover import normalize
from quotient import decide
from eliminate import ok

words=tuple(product((False,True),repeat=3))
pairs=tuple(combinations(range(3),2))

def table(forbidden):
    allowed=set(words)-forbidden
    if not allowed:
        return ((),)
    missing=[]
    closed=set(words)
    for i,j in pairs:
        seen={(w[i],w[j]) for w in allowed}
        closed={w for w in closed if (w[i],w[j]) in seen}
        for a,b in product((False,True),repeat=2):
            if (a,b) not in seen:
                missing.append((-(i+1) if a else i+1,-(j+1) if b else j+1))
    return tuple(missing) if allowed==closed else None

def compress(f):
    groups=defaultdict(set)
    result=[]
    for c in normalize(f):
        if len(c)==3:
            groups[tuple(map(abs,c))].add(tuple(l<0 for l in c))
        else:
            result.append(c)
    passed=0
    for tri,forbidden in groups.items():
        rep=table(forbidden)
        if rep is None:
            result.extend(tuple(-i if val else i for i,val in zip(tri,w)) for w in sorted(forbidden))
        else:
            passed+=1
            result.extend(tuple((1 if l>0 else -1)*tri[abs(l)-1] for l in c) for c in rep)
    result=normalize(result)
    return result,dict(groups=len(groups),accepted=passed,table_rows=8*len(groups),
                       emitted=len(result),nonlinear=sum(len(c)>2 for c in result))

def run(f):
    g,stats=compress(f)
    r=decide(g)
    a=r.pop("witness")
    if a is not None:
        for c in f:
            for l in c:
                a.setdefault(abs(l),False)
        assert ok(f,a)
    return dict(**stats,status=r["status"],calls=r["calls"],rounds=r["rounds"])

def dense(n):
    rows=[]
    for i,j,k in combinations(range(1,n+1),3):
        for a,b,c in [(i,j,k),(j,i,k),(k,i,j)]:
            rows.extend([(a,-b,-c),(-a,b,c)])
    return rows
