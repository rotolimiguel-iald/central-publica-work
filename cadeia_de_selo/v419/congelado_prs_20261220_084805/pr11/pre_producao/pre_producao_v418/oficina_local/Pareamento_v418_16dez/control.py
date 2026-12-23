"""Independent symbolic checker of the layer rule. No SAT answer is an input."""
from pathlib import Path
from collections import Counter
from itertools import product, permutations
import json, sys
sys.dont_write_bytecode = True
from moments_lib import instances

DEAD = ((),)
def norm(f):
    return DEAD if () in f else f

def child(f, s):
    return norm(tuple(tuple(x-1 if x>0 else x+1 for x in c if abs(x)>1)
                      for c in f if s not in c))

def observe(state):
    if () in state:
        return True
    if all(g == DEAD for g in state):
        return False
    return None

def advance(state):
    children = [child(g,s) for g in state for s in (1,-1)]
    # Same last-representative deduplication and sequential lookup as PaidCut418.
    out = []
    checks = 0
    for cur,g in enumerate(children):
        for i in range(cur+1,len(children)):
            checks += 1
            if children[i] == g:
                break
        else:
            out.append(g)
    return tuple(out),len(children)+checks

def run(cs):
    f = tuple(tuple(c) for c in cs)
    limit = max([0]+[abs(x) for c in f for x in c])
    l = (norm(f),)
    widths, cost = [],0
    while True:
        k = len(widths)
        assert k<=limit
        widths.append(len(l))
        cost += 2*len(l)
        result = observe(l)
        if result is not None:
            break
        new,work = advance(l)
        assert new!=l and 2*len(l)<=work<=2*len(l)+2*len(l)**2
        cost += work
        l = new
    m = max(widths)
    assert 2*m <= cost <= len(widths)*(4*m+2*m*m)
    return result,k,widths,cost

def reference(cs):
    # Raw Boolean words. No layer, normal form, variable elimination or merging.
    n=max([0]+[abs(x) for c in cs for x in c])
    masks=[]
    for c in cs:
        pos=neg=0
        for x in c:
            if x>0: pos |= 1<<(x-1)
            else: neg |= 1<<(-x-1)
        masks.append((pos,neg))
    for k in range(n+1):
        all_dead=True
        known=(1<<k)-1
        for w in range(1<<k):
            solved=True
            for p,q in masks:
                if (p&w) or (q&(known^w)): continue
                solved=False
                if (p|q)<=known: break
            else:
                if solved: return True,k
                all_dead=False
        if all_dead: return False,k
    raise AssertionError

def example(n):
    def z(i,j): return n+i*n+j+1
    return ([[z(i,j),s*(i+1),-s*(j+1)] for i in range(n) for j in range(n) for s in (1,-1)] +
            [[s*(i+1),-s*z(i,i)] for i in range(n) for s in (1,-1)])

def main():
    total=Counter()
    for n,f in instances():
        b,k,width,cost=run(f)
        assert (b,k)==reference(f)
        total["formulas"]+=1
        total["sat" if b else "unsat"]+=1
        total["initial"]+=int(k==0)
        total["early"]+=int(k<max([0]+[abs(x) for c in f for x in c]))
        total["max_hit"]=max(total["max_hit"],k)
        total["max_width"]=max(total["max_width"],max(width))
    f=example(2)
    widths=[]
    for perm in permutations(range(1,7)):
        cs=[[(1 if x>0 else -1)*perm[abs(x)-1] for x in c] for c in f]
        b,k,width,cost=run(cs)
        assert (b,k)==reference(cs)
        cut=max(perm[:2])-1
        assert b and cut<k and width[cut]>=2
        widths.append(width[cut])
    print(json.dumps(dict(total,permutations=len(widths),min_cut_width=min(widths),
                    max_cut_width=max(widths),controls=[dict(f=f,data=run(f)) for f in
                    [[],[[]],[[1],[1,2]],[[1],[-1],[2]],[[2],[-2]],example(2)]]),indent=2))

if __name__ == '__main__':
    main()