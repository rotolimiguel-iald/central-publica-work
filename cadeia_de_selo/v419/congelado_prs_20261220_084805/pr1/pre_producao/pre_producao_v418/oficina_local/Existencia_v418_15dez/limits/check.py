"""Exact list multiplicities by Counter, with ordered clauses and a truth-table cross-check."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

def side(n,i,b):
    return n+2+2*i+b

def chain(n):
    # DIMACS-style positive IDs are one larger than Lean indices.
    return [(1,),(-n-1,)]+[(-i-1,side(n,i,b),i+2) for i in range(n) for b in (0,1)]

def step(n,pool):
    # Each row is a tuple. Dedup retains its last occurrence, matching List.dedup.
    out=pool.copy()
    by_literal=defaultdict(list)
    for c in pool:
        for lit in set(c):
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
    f=chain(n)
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
    words={tuple(side(n,i,b) for i,b in enumerate(choice)) for choice in product((0,1),repeat=n)}
    assert len(words)==2**n and words<=pool.keys()
    projections={c for c in pool if all(abs(l)>n+1 for l in c)}
    assert projections==words
    saved=sum(pool.values())
    witnesses=[]
    for k in range(n):
        w=set(range(1,k+2))|{side(n,k,0),side(n,k,1)}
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
            if sat(f,model):
                assert sat(words,model)
                all_models+=1
        assert all_models>0
    else:
        all_models=None
    return dict(n=n,variables=3*n+1,input_rows=len(f),input_literals=sum(map(len,f)),
                tape=2+sum(1+sum(map(abs,r)) for r in f),
                distinct_rows=lengths,max_width=widths,multiplicity=saved,
                support_pairs_checked=pairs,prime_outputs=len(words),
                cut_models=n,deletion_checks=n*len(words),truth_models=all_models,
                verified_support_fixed=True)

if __name__=='__main__':
    data=[check(n) for n in [1,2,3,4,5,6,8,10,12]]
    print(json.dumps(dict(source=sha256(Path(__file__).read_bytes()).hexdigest(),
                          family='positive choice chain',records=data),indent=2))
