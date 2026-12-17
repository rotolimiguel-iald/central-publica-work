"""Two uniform SAT readers. Zero-based Lean index i is represented by signed ±(i+1).
Use python -B SAT.py. All results are deterministic. No solver imports, no hash-table cost assumption.
"""
from collections import Counter
from itertools import combinations, product, groupby
import json
import math
import random
import AFFINE


def tape(f):
    # lit tag and i ticks, clause terminators, formula terminator, separator
    return 2 + sum(1 + sum(abs(x) for x in row) for row in f)


def normal(f):
    return ((),) if () in f else f


def child(f, b):
    a = 1 if b else -1
    return normal(tuple(tuple(x - (1 if x > 0 else -1) for x in c if abs(x) > 1)
                        for c in f if a not in c))


def meter(f):
    """Same comparison schedule as PaidCut418. Keep the last witness for each state."""
    N = tape(f)
    states = [(normal(f), 0)]
    peak = 1
    calls = 1
    widths = []
    for k in range(N):
        cand = [(child(g,b), w | (int(b)<<k)) for g,w in states for b in (True,False)]
        calls += len(cand)
        states = []
        for i, (g,w) in enumerate(cand):
            for j in range(i+1,len(cand)):
                calls += 1
                if g == cand[j][0]:
                    break
            else:
                states.append((g,w))
        peak = max(peak,len(states))
        seen = {abs(x) for c in f if any(abs(y)>k+1 for y in c)
                        for x in c if abs(x)<=k+1}
        widths.append(len(seen))
        assert len(states) <= 1 + (1<<len(seen))
        assert all(tape(g) <= N+1 for g,w in states)
    answer = None
    for g,w in states:
        calls += 1
        if not g:
            answer = w
            break
    assert calls <= 1 + N*(2*peak+2*peak*peak)+peak
    assert max(widths) <= math.isqrt(2*N)
    if answer is not None:
        assert valid(f,answer)
    return answer, dict(N=N, calls=calls, peak=peak, width=max(widths))


def valid(f,x):
    return all(any(bool(x & (1 << (abs(a)-1))) == (a>0) for a in c) for c in f)


def separate(f):
    """Extract units and all complete 2- or 3-variable parity blocks. Keep leftovers."""
    rows, ordinary, small = [], [], []
    for clause in f:
        c = sorted(set(clause),key=abs)
        if any(abs(a)==abs(b) for a,b in zip(c,c[1:])):
            continue   # tautology
        ids = tuple(abs(x)-1 for x in c)
        if len(c)==1:
            rows.append((1<<ids[0],int(c[0]>0)))
        elif len(c) in (2,3):
            word = sum((a<0)<<i for i,a in enumerate(c))
            small.append((ids,word.bit_count()%2,word))
        else:
            ordinary.append(tuple(c))
    for (ids,p),group in groupby(sorted(small),key=lambda t:t[:2]):
        forbidden = Counter(z for _,_,z in group)
        words = [z for z in range(1<<len(ids)) if z.bit_count()%2==p]
        if all(forbidden[z] for z in words):
            # all duplicates can be removed as well
            rows.append((sum(1<<v for v in ids),1-p))
        else:
            for z in words:
                if forbidden[z]:
                    ordinary.append(tuple((-1 if z>>i & 1 else 1)*(v+1)
                                          for i,v in enumerate(ids)))
    return rows, ordinary


def solve(f):
    """Decide arbitrary CNF and reconstruct a witness from the projected nullspace."""
    n = max((abs(a) for c in f for a in c),default=0)
    rows, rest = separate(f)
    stats = dict(n=n,N=tape(f),linear=len(rows),remaining=len(rest),rank=0,
                 q=None,row_xor=0,project_xor=0,back_steps=0,visits=0)
    base = [None]*n
    for u,b in rows:
        while u:
            i = u.bit_length()-1
            if base[i] is None:
                base[i] = u,b
                stats["rank"] += 1
                break
            v,c = base[i]
            u ^= v
            b ^= c
            stats["row_xor"] += 1
        if u==0 and b:
            return None,stats

    def lift(x,affine):
        for i,row in enumerate(base):
            if row is not None:
                u,b = row
                x |= (((x & u).bit_count() & 1) ^ (b if affine else 0)) << i
            stats["back_steps"] += 1
        return x

    first = lift(0,True)
    visible = 0
    for c in rest:
        for a in c:
            visible |= 1 << (abs(a)-1)
    pivots = [0]*n
    for j,row in enumerate(base):
        if row is not None:
            continue
        vector = lift(1<<j,False)
        while vector & visible:
            i = (vector & visible).bit_length()-1
            if not pivots[i]:
                pivots[i] = vector  # keep full lift, including invisible coordinates
                break
            vector ^= pivots[i]
            stats["project_xor"] += 1
    basis = [v for v in pivots if v]
    q = stats["q"] = len(basis)
    assert stats["row_xor"] <= len(rows)*n and stats["project_xor"]<= n*n
    assert stats["back_steps"] <= n*(n+1)
    # Deterministic traversal, no early success needed for the bound.
    for i in range(1<<q):
        x = first
        for j,v in enumerate(basis):
            if (i>>j)&1:
                x ^= v
        stats["visits"] += 1
        if valid(rest,x):
            assert valid(f,x)
            return x,stats
    return None,stats


def brute(f):
    n = max((abs(a) for c in f for a in c),default=0)
    return next((x for x in range(1<<n) if valid(f,x)),None)


def stress(q):
    # Distinct clauses; satisfiable only with the all-ones word.
    return tuple([(i,j) for i in range(1,q+1) for j in range(i+1,q+1)] +
                 [(-i,1+i%q) for i in range(1,q+1)])


def cut_test(m, order):
    f,edges = AFFINE.complete_graph(m)
    idx = {a:i+1 for i,a in enumerate(order)}
    cnf = tuple(tuple(idx[abs(x)]*(1 if x>0 else -1) for x in c) for c in f)
    cut = sorted(idx[v] for v in range(1,2*m+1))[m-1]
    mask = (1<<cut)-1
    vertices = [v for v in order if v<=2*m]
    words,states = [],set()
    for b in range(1<<m):
        vals = {v:(b>>(i%m))&1 for i,v in enumerate(vertices)}
        for (u,v),y in edges.items():
            vals[y] = vals[u]^vals[v]
        w = sum(vals[v]<<(idx[v]-1) for v in order)
        assert valid(cnf,w)
        words.append(w)
        g = cnf
        for i in range(cut):
            g = child(g,(w>>i)&1)
        states.add(g)
    assert len(states)==len(words)
    for i,x in enumerate(words):
        for j,y in enumerate(words):
            assert valid(cnf, (x&mask)|(y&~mask))==(i==j)
    return len(states)


def run():
    rng = random.Random(418)
    out = Counter()
    domain = [(), ((),), ((1,),(-1,)), ((1,1),(-1,2)), ((-3,3),)]
    for n in range(1,9):
        for i in range(80):
            f = [tuple(rng.choice([-1,1])*rng.randint(1,n)
                       for _ in range(rng.choice([1,2,2,3,3,4,5])))
                 for _ in range(rng.randint(0,12))]
            if i%7==0 and n>=3:
                f.extend(AFFINE.block(*rng.sample(range(1,n+1),3),i%2))
            domain.append(tuple(f))
    for f in domain:
        b = brute(f)
        x,s = solve(f)
        y,t = meter(f)
        assert (b is None)==(x is None)==(y is None)
        out["SAT" if b is not None else "UNSAT"]+=1
        out["meter_peak"] = max(out["meter_peak"],t["peak"])
        out["meter_calls_max"] = max(out["meter_calls_max"],t["calls"])
    lower = []
    for m in [1,2,3,4,5]:
        order = list(range(1,m*(2*m+1)+1))
        for i in range(8):
            rng.shuffle(order)
            r = cut_test(m,order)
        lower.append(dict(m=m,orders=8,distinguished=r))
    analytic = []
    for m in [2,4,8,16,32]:
        f,_ = AFFINE.complete_graph(m)
        for extra in [[],[(1,2,3,4)],[(1,2,3,4),(-1,),(-2,),(-3,),(-4,)]]:
            x,s = solve(f+extra)
            s.update(m=m,extra=len(extra),SAT=x is not None)
            analytic.append(s)
    witnesses = []
    for q in [4,6,8,10,12,14,16]:
        x,s = solve(stress(q))
        assert s["q"]==q and s["visits"]==1<<q and x==(1<<q)-1
        witnesses.append(s)
    return dict(seed=418,comparison=dict(out),all_order_samples=lower,
                parity=analytic,exhaustive_rank=witnesses)


if __name__=="__main__":
    print(json.dumps(run(),indent=2))
