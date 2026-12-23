"""Choose a cover of the nonlinear clauses, or pack disjoint triples.
No auxiliary solver is needed for binary leaves. Algebraic accounting is separate
from the fixed-order hybrid. IDs are dense positive integers after renaming.
"""
from collections import Counter
from itertools import product
from eliminate import ok, tape
from hybrid import run

def normalize(f):
    out=[]
    for c in f:
        if any(type(a) is not int or a==0 for a in c):
            raise ValueError("bad literal")
        support=set(c)
        if not any(-a in support for a in c):
            out.append(tuple(sorted(support,key=abs)))
    return list(dict.fromkeys(out))

def schedules(f):
    # Any clause with at least three remaining variables must be shortened.
    long=[tuple(abs(a) for a in c) for c in f if len(c)>2]
    cover=[]
    visits=0
    while long:
        visits+=sum(map(len,long))
        counts=Counter(a for row in long for a in row)
        x=min(counts,key=lambda a:(-counts[a],a))
        cover.append(x)
        long=[tuple(a for a in row if a!=x) for row in long
              if len(row)>3 or x not in row]
    packs=None
    if all(len(c)<=3 for c in f):
        used=set()
        packs=[]
        for c in f:
            if len(c)==3 and used.isdisjoint(map(abs,c)):
                packs.append(c)
                used.update(map(abs,c))
    return cover,packs,visits

def candidates(cover,packs,how):
    if how=='cover':
        for bits in product((False,True),repeat=len(cover)):
            yield dict(zip(cover,bits))
    else:
        # Exactly seven satisfying words on each disjoint triple.
        for choices in product(range(1,8),repeat=len(packs)):
            yield {abs(lit):bool(mask & (1<<j))==(lit>0)
                   for c,mask in zip(packs,choices) for j,lit in enumerate(c)}

def binary_remainder(f,partial):
    out=[]
    for row in f:
        if any(abs(x) in partial and partial[abs(x)]==(x>0) for x in row):
            continue
        c=tuple(x for x in row if abs(x) not in partial)
        assert len(c)<=2
        out.append(c)
    labels=sorted({abs(x) for c in out for x in c})
    code={v:i+1 for i,v in enumerate(labels)}
    tiny=[tuple(code[abs(x)] if x>0 else -code[abs(x)] for x in row) for row in out]
    return tiny,labels

def solve(raw):
    f=normalize(raw)
    ids=sorted({abs(x) for c in raw for x in c})
    cover,packs,visits=schedules(f)
    cap=1<<len(cover)
    how='cover'
    if packs is not None and 7**len(packs)<cap:
        how='packing'
        cap=7**len(packs)
    s=dict(status='UNSAT',N=tape(raw),n=len(ids),cover_size=len(cover),
           pack_size=None if packs is None else len(packs),method=how,
           limit=cap,first=cover[0] if cover else None,selection_volume=visits,
           calls=0,leaf_work=0,witness=None)
    for partial in candidates(cover,packs,how):
        g,labels=binary_remainder(f,partial)
        r=run(g)
        assert r['leaves']==1 and r['depth']==0
        s['calls']+=1
        s['leaf_work']+=r['work']
        if r['status']=='SAT':
            model={x:False for x in ids}
            model.update(partial)
            model.update({x:r['witness'][i+1] for i,x in enumerate(labels)})
            assert ok(raw,model)
            s.update(status='SAT',witness=model)
            break
    assert s['calls']<=cap
    if s['status']=='UNSAT':
        assert s['calls']==cap
    return s
