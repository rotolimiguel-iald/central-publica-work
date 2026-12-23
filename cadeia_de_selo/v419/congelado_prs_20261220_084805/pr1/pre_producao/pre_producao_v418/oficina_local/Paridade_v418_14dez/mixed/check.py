"""Reproducible exact tests. Run python -B check.py. No external SAT implementation."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from random import Random
from hashlib import sha256
import json
import sys

from mixed import solve,extract,gauss,expressions,simplify,directions,test


def parity(vs,p):
    """Block every word of the wrong parity on vs."""
    return [tuple(-v if b else v for v,b in zip(vs,w))
            for w in product((0,1),repeat=len(vs)) if sum(w)%2!=p]


def holds(f,m):
    return all(any(m[abs(x)] if x>0 else not m[-x] for x in row) for row in f)


def short(r):
    return {k:v for k,v in r.items() if k not in ('proof','witness')}


def check_small(f,tally):
    symbols = sorted({abs(x) for c in f for x in c})
    pos = dict(zip(symbols,range(len(symbols))))
    models = {w for w in product((False,True),repeat=len(symbols))
              if holds(f,dict(zip(symbols,w)))}
    r = solve(f)
    assert bool(models)==(r['status']=='SAT')
    if models:
        assert tuple(r['witness'][i] for i in symbols) in models
    tally[r['status']] += 1
    tally['cases'] += 1
    tally['raw_words'] += 1<<len(symbols)
    equations,rem = extract(f,pos,Counter())
    basis,conflict = gauss(equations,Counter())
    if conflict:
        assert not models and r['reason']=='affine_conflict'
        tally['affine_conflicts'] += 1
        return
    forms = expressions(len(symbols),basis,Counter())
    rows = simplify(rem,forms,Counter())
    selected = directions(rows,Counter())
    free = [i for i in range(len(symbols)) if i not in basis]
    assert set(selected)<=set(free)
    masks = sorted({m for row in rows for m,b in row})
    def observed(word):
        return tuple((m&word).bit_count()%2 for m in masks)
    def words(ids):
        for bits in product((0,1),repeat=len(ids)):
            yield sum(b<<i for i,b in zip(ids,bits))
    visible = {observed(w) for w in words(selected)}
    assert visible=={observed(w) for w in words(free)}
    assert len(visible)==1<<r['residual_rank']
    lifted = {tuple(((m&w).bit_count()+b)%2 for m,b in forms)
              for w in words(free) if test(rows,w,Counter())}
    assert lifted==models
    tally['full_image_checks'] += 1
    tally['lower_visible_rank'] += int(len(selected)<len(free))
    assert r['search']['trials']<=len(visible)


def complete(n):
    return list(combinations(range(n),2))


def grid(n):
    return [(i,i+d) for i in range(n*n) for d in [1,n] if i+d<n*n and
            (d!=1 or i%n!=n-1)]


def graph(edges,odd):
    n = max(max(e) for e in edges)+1
    incident = [[] for _ in range(n)]
    for i,(a,b) in enumerate(edges,1):
        incident[a].append(i)
        incident[b].append(i)
    f = [c for j,vs in enumerate(incident) for c in parity(vs,int(j==0 and odd))]
    r = solve(f)
    assert r['status']==('UNSAT' if odd else 'SAT')
    assert r['affine_rows']==n and r['affine_rank']==n-1
    assert not r['residual_before'] and r['search']['trials']==1-odd
    if odd:
        assert len(r['proof'])==n and sum(x['rhs'] for x in r['proof'])%2
        assert all(k==2 for k in Counter(v for x in r['proof'] for v in x['support']).values())
    else:
        assert holds(f,r['witness']) and r['residual_rank']==0
    record=dict(odd=odd,vertices=n,**short(r))
    if len(edges)<=15:
        how_many = sum(holds(f,dict(enumerate(w,1))) for w in product((0,1),repeat=len(edges)))
        assert how_many==(0 if odd else 1<<(len(edges)-n+1))
        record['independent_count'] = how_many
    return record


def layer(t,unsat):
    """Three visible variables, 3*t independent hidden bits and t residual triples."""
    f = []
    for i in range(t):
        triple = []
        pattern = i%(8 if unsat else 7)
        for j in range(3):
            a = 4+9*i+3*j
            b,c = a+1,a+2
            f.extend(parity((a,b,c),0))
            f.extend(parity((j+1,b,c),0))
            triple.append(-a if (pattern>>j)&1 else a)
        f.append(tuple(triple))
    r = solve(f)
    assert r['status']==('UNSAT' if unsat else 'SAT')
    assert r['kernel_dimension']==3*t+3 and r['affine_rank']==6*t
    assert r['residual_before']==t and r['residual_after']==7+int(unsat)
    assert r['residual_rank']==3 and r['search']['trials']==8
    if not unsat:
        assert holds(f,r['witness'])
    return dict(t=t,**short(r))


def stress(n):
    """A short impossible 2-CNF core tied to sparse independent coordinates."""
    f = [(1,2),(-1,2),(1,-3),(-1,-3),(3,-2)]
    f.extend((1,2,j) for j in range(4,n+1))
    r = solve(f)
    assert r['status']=='UNSAT' and r['affine_rank']==0
    assert r['residual_rank']==n and r['search']['trials']==1<<n
    return short(r)


def stress3(n):
    """Fixed impossible six-variable core, one signed row per triple.
    Chosen by a deterministic search (seed 418, fifth draw), then verified
    independently on all 64 inputs. New variables occur with both signs.
    """
    base = [(-1,-2,-3),(1,2,4),(-1,2,-5),(1,2,-6),(-1,-3,-4),
            (-1,3,5),(-1,3,-6),(1,-4,-5),(1,-4,6),(1,-5,-6),
            (2,-3,4),(2,-3,5),(-2,3,-6),(2,-4,5),(-2,-4,-6),
            (-2,-5,6),(-3,4,5),(-3,4,-6),(-3,-5,-6),(4,5,6)]
    assert not any(holds(base,dict(enumerate(w,1))) for w in product((0,1),repeat=6))
    f = base + [row for j in range(7,n+1) for row in [(1,2,j),(3,4,-j)]]
    assert len({frozenset(map(abs,row)) for row in f})==len(f)
    assert {l for row in f for l in row}=={i for i in range(-n,n+1) if i}
    r = solve(f)
    assert r['status']=='UNSAT' and r['affine_rows']==0 and r['residual_rank']==n
    assert r['search']['trials']==1<<n
    return short(r)


def main():
    assert __debug__
    tally = Counter()
    rng = Random(418)
    for f in [[],[()],[(),()],[(1,-1)],[(1,),(-1,)],[(1,2),(2,1),(1,2)],
              [(1,2),(-1,2),(2,1)],[(2,3),(-2,-3),(2,-3),(-2,3)],
              [(-10**25,7),(7,10**25+1)],[(1,2,3)]*4,[(1,1,1),(-1,-1)],
              [(1,2,3),(-1,2,-3),(1,-2,-3),(-1,-2,3),(-2,3,-1,3)]]:
        check_small(f,tally)
    for raw in [[(True,)],[(1.5,)],[(0,)],[(1,'x')]]:
        try:
            solve(raw)
        except ValueError:
            pass
        else:
            raise AssertionError('bad literal accepted')
    for j in range(800):
        n = rng.randint(1,8)
        names = rng.sample(range(1,1000),n)
        f = [tuple(rng.choice(names)*rng.choice([-1,1]) for _ in range(rng.randint(1,5)))
             for _ in range(rng.randint(0,14))]
        for _ in range(rng.randint(0,3)):
            vs = rng.sample(names,rng.randint(1,min(n,5)))
            f.extend(parity(vs,rng.randrange(2)))
        if f and j%3==0:
            f.extend([tuple(reversed(c)) for c in f[:3]])
        rng.shuffle(f)
        check_small(f,tally)
    # A missing class of enormous width. The first search word is already a witness.
    wide = solve([tuple([-1]+list(range(2,4097)))])
    assert wide['status']=='SAT' and wide['search']['trials']==1 and wide['affine_rows']==0
    assert wide['residual_rank']==4096
    return dict(python=sys.version.split()[0],seed=418,exact=tally,
                bad_literal_rejections=4,wide=short(wide),
                complete=[graph(complete(n),odd) for n in [4,5,6,9] for odd in [0,1]],
                grids=[graph(grid(n),odd) for n in [4,8,16,32] for odd in [0,1]],
                layered=[layer(t,b) for t in [8,32,128,512] for b in [False,True]],
                residual_search=[stress(n) for n in [4,8,12,16,18]],
                ternary_search=[stress3(n) for n in [6,8,12,16,18]],
                sources={f:sha256(Path(__file__).with_name(f).read_bytes()).hexdigest()
                         for f in ('mixed.py','check.py')})

if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
