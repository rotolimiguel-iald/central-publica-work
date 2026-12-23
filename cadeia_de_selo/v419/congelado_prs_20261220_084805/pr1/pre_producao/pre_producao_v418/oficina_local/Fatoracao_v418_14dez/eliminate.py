"""Projection in CNF, matching Factored418.run up to label shifts.
The full-scan reader uses an arbitrary fixed order or a deterministic greedy choice.
No solver, witness or truth table is supplied. Distinct costs are reported separately.
"""
from collections import Counter
from itertools import chain

def tape(f):
    return 2 + sum(1 + sum(map(abs,c)) for c in f)

def unique_last(seq):
    # Keep the last representative, as in List.dedup. Sorting is a deterministic
    # implementation of dedup; the Lean square charge is reported separately.
    indices=sorted(range(len(seq)), key=seq.__getitem__)
    keep=[False]*len(seq)
    for j,i in enumerate(indices):
        if j+1==len(seq) or seq[i]!=seq[indices[j+1]]:
            keep[i]=True
    return tuple(x for i,x in enumerate(seq) if keep[i])

def ok(f, model):
    return all(any(model[abs(x)] == (x>0) for x in c) for c in f)

def split(f,x):
    rest,plus,minus=[],[],[]
    for c in f:
        p,n=x in c,-x in c
        if not p and not n:
            rest.append(c)
        elif p!=n:
            (plus if p else minus).append(tuple(i for i in c if abs(i)!=x))
        # If both signs occur, this clause disappears on either branch.
    return rest,plus,minus

def one(f,x):
    rest,plus,minus=split(f,x)
    rows=rest[:]
    for a in minus:
        for b in plus:
            rows.append(unique_last(a+b))
    g=unique_last(rows)
    p,n,h=len(plus),len(minus),len(rest)
    raw=len(rows)
    assert p+n+h<=len(f) and raw==h+p*n
    assert all(abs(a)!=x for c in g for a in c)
    info=dict(pivot=x,positive=p,negative=n,kept=h,raw=raw,out=len(g),
              added=max(0,raw-len(f)),pairs=p*n,work=len(f)+raw+raw**2,
              cheap=p*n<=p+n)
    return g,plus,info

def choose(f,ids):
    # Count each sign-only occurrence in a clause once. Both signs are ignored.
    pos=Counter()
    for c in f:
        for a in unique_last(c):
            if -a not in c:
                pos[a]+=1
    return min(ids,key=lambda x:(pos[x]*pos[-x]-pos[x]-pos[-x],pos[x]*pos[-x],x))

def decide(formula,order=None,greedy=False,limit=None):
    f=original=tuple(tuple(row) for row in formula)
    if any(type(i) is not int or i==0 for c in f for i in c):
        raise ValueError('nonzero literal IDs only')
    ids=sorted({abs(i) for c in f for i in c})
    if order is not None and (sorted(order)!=ids or greedy):
        raise ValueError('the fixed order must be a permutation of the support')
    if order is not None:
        ids=list(order)
    elif not greedy:
        ids=list(range(1,max(ids,default=0)+1))
    # Preserve the original unary tape length. For a nonstandard order this
    # is a padded run over the same set of indices, not the cost of the permutation.
    N=tape(f)
    history,trace=[],[]
    peak=len(f)
    total=1
    excess=generated=choice_scans=0
    for _ in range(len(ids)):
        if greedy:
            choice_scans+=sum(len(c)**2+len(c) for c in f)+len(ids)
        x=choose(f,ids) if greedy else ids[0]
        ids.remove(x)
        if limit is not None:
            r,a,b=split(f,x)
            raw=len(r)+len(a)*len(b)
            if raw>limit:
                return dict(status='BUDGET',total_before=total,raw_required=raw,trace=trace)
        f,plus,s=one(f,x)
        history.append((x,plus))
        peak=max(peak,s['raw'])
        excess+=s['added']
        generated+=s['pairs']
        total+=s['work']
        trace.append(s)
    assert all(c==() for c in f)
    # Numeric order includes gaps. Renumbered orders put unused positions last.
    padded=N-len(trace)
    assert padded>=1
    total+=2*len(f)+len(f)**2 + (padded-1)*3*bool(f)
    M=len(original)+excess
    assert total<=1+N*(2*M+M*M) and peak<=M
    model=None
    if not f:
        model={}
        for x,plus in reversed(history):
            model[x]=not ok(plus,model)
        assert ok(original,model)
    return dict(status='SAT' if model is not None else 'UNSAT',witness=model,
                N=N,rows=len(original),peak=peak,work=total,generated=generated,
                extra=excess,budget=1+N*(2*M+M*M),cheap=all(s['cheap'] for s in trace),
                choice_scan_budget=choice_scans,trace=trace)

def guards(k,with_guards=True):
    """IDs 1..k are selectors, k+1..3k are paired letters."""
    f=[tuple(range(1,k+1))]
    for i in range(1,k+1):
        f.extend([(-i,k+2*i-1),(-i,k+2*i)])
    if with_guards:
        p,q=3*k+1,3*k+2
        for v in range(k+1,3*k+1):
            f.extend([(-v,p,q),(v,-p,-q)])
    return tuple(f)
