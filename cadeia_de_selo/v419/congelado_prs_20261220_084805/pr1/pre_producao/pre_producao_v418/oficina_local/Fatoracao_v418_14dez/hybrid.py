"""Fixed-order simulation of Factored418.hybrid, and a separate fast control.
All missing indices in the original order are accounted for. Length-N tails
after the last actual index are charged in closed form.
"""
from eliminate import tape, ok, split, one, choose

def path_cost(n):
    m=n+1+2*n*(2*n+1)
    return 1+n*(1+8*m + m + (m+m*m) + (m+m*m)**2)

def restrict(f,x):
    return tuple(tuple(a for a in c if a!=-x) for c in f if x not in c)

def run(formula, *, fast=False):
    if any(type(x) is not int or not x for c in formula for x in c):
        raise ValueError('invalid literal')
    root=tuple(map(tuple,formula))
    n=max((abs(x) for c in root for x in c),default=0)
    N=tape(root)
    peak=len(root)
    counts=dict(cheap=0,binary=0,branches=0,quick=0,pairs=0,choice_comparisons=0)
    def walk(f,ids):
        nonlocal peak
        history=[]
        local=0
        while True:
            if fast and (() in f or not f):
                counts['quick']+=1
                model=None if () in f else {x:False for x in ids}
                local+=1+len(f)
                leaves,depth=1,0
                break
            local+=1+8*len(f)
            if all(len(c)<=2 for c in f):
                counts['binary']+=1
                for x in ids:
                    f,plus,s=one(f,x)
                    history.append((x,plus))
                    local+=s['work']
                    counts['pairs']+=s['pairs']
                    peak=max(peak,s['raw'])
                # n may be zero. If the initial formula consists only of
                # empty clauses the first absent step also deduplicates it.
                u=N-n
                assert u>=1 and all(c==() for c in f)
                local+=2*len(f)+len(f)**2+(u-1)*3*bool(f)+1
                model=None if f else {}
                leaves,depth=1,0
                break
            if fast:
                counts['choice_comparisons']+=sum(len(c)**2+len(c) for c in f)+len(ids)
                x=choose(f,ids)
            else:
                x=ids[0]
            ids=[i for i in ids if i!=x]
            _,a,b=split(f,x)
            if len(a)*len(b)<=len(a)+len(b):
                counts['cheap']+=1
                f,plus,s=one(f,x)
                assert s['cheap']
                history.append((x,plus))
                peak=max(peak,s['raw'])
                local+=s['work']
                counts['pairs']+=s['pairs']
            else:
                counts['branches']+=1
                a0,c0,l0,d0=walk(restrict(f,x),ids)
                a1,c1,l1,d1=walk(restrict(f,-x),ids)
                local+=c0+c1
                leaves,depth=l0+l1,1+max(d0,d1)
                model=a0 if a0 is not None else a1
                if model is not None:
                    model[x]=a0 is not None
                break
        if model is not None:
            for x,plus in reversed(history):
                model[x]=not ok(plus,model)
        return model,local,leaves,depth
    model,work,leaves,depth=walk(root,list(range(1,n+1)))
    assert leaves<=2**depth and leaves==1+counts['branches']
    if not fast:
        assert work<=path_cost(N)*leaves
    if model is not None:
        assert ok(root,model)
    return dict(status='UNSAT' if model is None else 'SAT',N=N,policy='fast' if fast else 'fixed',
                leaves=leaves,depth=depth,work=work,peak=peak,counts=counts,witness=model)
