"""Exact exhaustive controls for explicit table elimination. Standard library only."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from itertools import product,combinations
from random import Random
import json
import sys
from sweep import solve

here = Path(__file__).resolve().parent


def ok(rows,assignment):
    return all(any(assignment[abs(x)] if x>0 else not assignment[-x] for x in row)
               for row in rows)


def core():
    """Reproduce core() in Paridade_v418_14dez/check_holes.py from the saved recipe."""
    uncovered=set(product((False,True),repeat=9))
    choices=list(combinations(range(1,10),5))
    rows=[]
    for i,s in enumerate(choices):
        hits=Counter(tuple(w[j-1] for j in s) for w in uncovered)
        options=[pat for pat in hits if 0<sum(pat)<5]
        if i<2:
            pat=tuple([i]*5)
        elif not options:
            continue
        else:
            pat=min(options,key=lambda p:(-hits[p],p))
        rows.append(tuple(-j if bit else j for j,bit in zip(s,pat)))
        uncovered={w for w in uncovered if tuple(w[j-1] for j in s)!=pat}
        if not uncovered:
            break
    assert not uncovered
    assert all(not ok(rows,dict(enumerate(w,1))) for w in product((False,True),repeat=9))
    return rows


def validate(f,r):
    if r['status']=='SAT':
        assert ok(f,r['witness'])
    else:
        assert r['status']=='UNSAT' and r['witness'] is None
    assert r['setup']['raw_literals']==sum(map(len,f))
    assert r['setup']['dispatch_slots']==r['setup']['compiled_slots']
    assert r['sweep']['pivot_trials']==2*r['sweep']['keys']
    assert r['order_cost']['initial_edges']+r['order_cost']['fill_edges']==r['order_cost']['neighbor_deletions']
    assert r['sweep']['peak_keys']==(2**r['width'] if r['n'] else 0)


def check_small(f,tally):
    names = sorted({abs(x) for c in f for x in c})
    count = sum(ok(f,dict(zip(names,w))) for w in product((0,1),repeat=len(names)))
    r = solve(f)
    validate(f,r)
    assert r['status']==('SAT' if count else 'UNSAT')
    tally[r['status']] += 1
    tally['cases'] += 1
    tally['truth_words'] += 1<<len(names)
    tally['cases_with_fill'] += int(r['order_cost']['fill_edges']>0)


def small():
    # All subsets of the nine canonical, nontautological clauses on two names.
    rows = [tuple((j+1)*s for j,s in enumerate(signs) if s)
            for signs in product((-1,0,1),repeat=2)]
    exhaustive,random,edge = Counter(),Counter(),Counter()
    for mask in range(1<<len(rows)):
        check_small([row for i,row in enumerate(rows) if (mask>>i)&1],exhaustive)
    rng = Random(418)
    for _ in range(800):
        letters = rng.sample(range(1,500),rng.randint(1,8))
        f = [tuple(rng.choice(letters)*rng.choice([-1,1]) for _ in range(rng.randint(1,6)))
             for _ in range(rng.randint(0,20))]
        check_small(f,random)
    for f in [[],[()],[(),(1,)],[(1,),(2,-2)],[(1,-1),(3,-3)],[(2,),(2,),(-2,)],
              [(1,1,-2,1),(2,2),(-1,2)],[(10**32,-8),(-10**32,9)],
              [(1,2),(-1,2),(1,-2),(-1,-2),(4,5)],[(1,2),(2,3),(3,4),(4,1)]]:
        check_small(f,edge)
    for f in [[(True,)],[(0,)],[(1,-1,'x')],[(1,2.0)]]:
        try:
            solve(f)
        except ValueError:
            continue
        raise AssertionError('malformed literal accepted')
    return dict(all_two_names=exhaustive,random=random,edge=edge,bad_inputs_rejected=4)


def sample(f,expected):
    r = solve(f)
    validate(f,r)
    assert r['status']==expected
    for k in ('witness','order'):
        r[k+'_sha256']=sha256(json.dumps(r.pop(k),sort_keys=True).encode()).hexdigest()
    return r


def extensions(base,n,size,neighbors,positive):
    if size==6:
        f=base+[row for j in range(7,n+1) for row in [(1,2,j),(3,4,-j)]]
    else:
        f=base+[c for j in range(10,n+1) for c in [(1,2,3,4,-j),(-5,-6,-7,-8,j)]]
    assert len({frozenset(map(abs,row)) for row in f})==len(f)
    if size==6:
        assert {l for row in f for l in row}=={i for i in range(-n,n+1) if i}
    if positive:
        # Same supports, all-zero solution. No graph simplifications or early exits.
        f=[(-c[0],)+c[1:] if min(c)>0 else c for c in f]
    r=sample(f,'SAT' if positive else 'UNSAT')
    assert r['n']==n and r['width']==size-1 and r['order_cost']['fill_edges']==0
    assert r['sweep']['keys']==(n-size)*2**neighbors+2**size-1
    assert r['order_cost']['candidate_degrees']==n*(n+1)//2
    return r


def wide(base,n,positive):
    """Every pair of letters is covered, all rows are triples on distinct supports."""
    f=[] if positive else base.copy()
    for i,j in combinations(range(2,n+1),2):
        if not positive and j<=6:
            continue
        s=1 if (i+j)%2==0 else -1
        f.append((s,-s*i,s*j))
    assert len({frozenset(map(abs,row)) for row in f})==len(f)
    assert {x for row in f for x in row}=={i for i in range(-n,n+1) if i}
    r=sample(f,'SAT' if positive else 'UNSAT')
    assert r['order_cost']['initial_edges']==n*(n-1)//2
    assert r['width']==n-1 and r['sweep']['keys']==2**n-1
    return r


def main():
    assert __debug__
    prior=json.loads((here/'inputs.json').read_bytes())
    b3=list(map(tuple,prior['base3']))
    b5=core()
    assert b5==list(map(tuple,prior['base5']))
    assert len(b5)==51 and len(b3)==20
    assert all(not ok(b3,dict(enumerate(w,1))) for w in product((0,1),repeat=6))
    assert prior['n18_five_trials']==prior['n18_ternary_trials']==262144
    for rows,size in [(b3,6),(b5,9)]:
        assert {pair for row in rows for pair in combinations(sorted(map(abs,row)),2)}==set(combinations(range(1,size+1),2))
    return dict(python=sys.version.split()[0],seed=418,controls=small(),
                earlier_n18_trials=prior['n18_five_trials'],
                ternary=[extensions(b3,n,6,4,s) for n in (6,18,64,256,1024) for s in (False,True)],
                five=[extensions(b5,n,9,8,s) for n in (9,18,64,256,1024) for s in (False,True)],
                growing_width=[wide(b3,n,s) for n in (6,8,10,12,14,16,18) for s in (False,True)],
                sources={name:sha256((here/name).read_bytes()).hexdigest()
                         for name in ['sweep.py','inputs.json','check.py']})

if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
