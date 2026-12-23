"""Exact list multiplicities by Counter, with ordered clauses and a truth-table cross-check."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

def side(n,i,b):
    return n+2+2*i+b

def reverse_id(n,j):
    return 3*n+2-j

def invert(n,c):
    return tuple((1 if y>0 else -1)*reverse_id(n,abs(y)) for y in c)

def tape(f):
    return 2+sum(1+sum(map(abs,r)) for r in f)

def chain(n):
    # DIMACS-style positive IDs are one larger than Lean indices.
    return [(1,),(-n-1,)]+[(-i-1,side(n,i,b),i+2) for i in range(n) for b in (0,1)]

def step(n,pool):
    # Each row is a tuple. Dedup retains its last occurrence, matching List.dedup.
    out=pool.copy()
    by_literal=defaultdict(list)
    for c in pool:
        for lit in set(c):
            if abs(lit)==max(map(abs,c)):
                by_literal[lit].append(c)
    total=0
    for i in range(1,3*n+2):
        for a in by_literal[i]:
            left=tuple(x for x in a if x!=i)
            for b in by_literal[-i]:
                row=left+tuple(x for x in b if x!=-i)
                child=tuple(reversed(dict.fromkeys(reversed(row))))
                assert len(child)<=2*(3*n+1)
                out[child]+=pool[a]*pool[b]
                total+=1
    return out,total

def sat(f,model):
    return all(any((abs(l) in model)==(l>0) for l in c) for c in f)

def check(n):
    initial=chain(n)
    assert tape(initial)==6*n*n+10*n+6
    assert step(n,Counter(initial))==(Counter(initial),0)
    f=[invert(n,c) for c in initial]
    assert [invert(n,c) for c in f]==initial
    assert tape(f)==12*n*n+12*n+6
    lengths=[len(f)]
    widths=[max(map(len,f))]
    pool=Counter(f)
    pairs=0
    for _ in range(n+1):
        pool,effort=step(n,pool)
        pairs+=effort
        lengths.append(len(pool))
        widths.append(max(map(len,pool)))
    assert () not in pool
    assert step(n,pool)[0].keys()==pool.keys()
    words={invert(n,tuple(side(n,i,b) for i,b in enumerate(choice))) for choice in product((0,1),repeat=n)}
    assert len(words)==2**n and words<=pool.keys()
    projections={c for c in pool if all(abs(l)<=2*n for l in c)}
    assert projections==words
    saved=sum(pool.values())
    assert saved==3**(n+1)-2**n+2*n+1
    assert lengths[-1]==3*2**n+2*n
    witnesses=[]
    for k in range(n):
        w=set(range(1,k+2))|{side(n,k,0),side(n,k,1)}
        assert sat(initial,w)
        w={reverse_id(n,j) for j in w}
        assert sat(f,w)
        witnesses.append(w)
    for c in words:
        for i,w in enumerate(witnesses):
            # Exactly the deleted literal was true.
            assert w.intersection(c)=={c[i]}
    if n<=5:
        all_models=0
        for word in product((0,1),repeat=3*n+1):
            model={j+1 for j,b in enumerate(word) if b}
            assert sat(f,model)==sat(initial,{reverse_id(n,i) for i in model})
            if sat(f,model):
                assert sat(words,model)
                all_models+=1
        assert all_models>0
    else:
        all_models=None
    return dict(n=n,variables=3*n+1,input_rows=len(f),input_literals=sum(map(len,f)),
                tape=tape(f),original_tape=tape(initial),original_fixed=True,
                distinct_rows=lengths,max_width=widths,multiplicity=saved,
                support_pairs_checked=pairs,prime_outputs=len(words),
                cut_models=n,deletion_checks=n*len(words),truth_models=all_models,
                verified_support_fixed=True)

if __name__=='__main__':
    data=[check(n) for n in [1,2,3,4,5,6,8,10,12,14]]
    print(json.dumps(dict(source=sha256(Path(__file__).read_bytes()).hexdigest(),
                          family='positive chain, reverse order, opposite maximal pivots',records=data),indent=2))
