"""One-pass pair scheduling, redundant resolvents and affine elimination.
The width bound limits which resolvents are inserted, never correctness.
"""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).parent/'mixed'))
from mixed import solve as mixed, extract, gauss, expressions, simplify, directions

def affine(f):
    names=sorted({abs(l) for c in f for l in c})
    counter=Counter()
    eq,rest=extract(f,dict(zip(names,range(len(names)))),counter)
    basis,conflict=gauss(eq,counter)
    stats=dict(equations=len(eq),affine_rank=len(basis),conflict=bool(conflict))
    if not conflict:
        rows=simplify(rest,expressions(len(names),basis,counter),counter)
        stats.update(rank=len(directions(rows,counter)),rows=len(rows),empty=() in rows)
    return dict(**stats,work=dict(counter))

def contained(c,known,counts):
    if len(c)<=6:
        for j in range(len(c)+1):
            for sub in combinations(sorted(c),j):
                counts['subset_checks']+=1
                if frozenset(sub) in known:
                    return True
        return False
    for line in known:
        counts['subset_checks']+=1
        if line<=c:
            return True
    return False

def close(f,k):
    rows=[]
    known=set()
    counts=Counter(pairs=0,taut=0,covered=0,skipped=0,new=0)
    for c in f:
        if any(type(x) is not int or x==0 for x in c):
            raise ValueError('nonzero signed integer literals required')
        s=frozenset(c)
        if not any(-l in s for l in s) and s not in known:
            known.add(s)
            rows.append(s)
    incident=defaultdict(list)
    if frozenset() in known:
        return rows,'empty',counts
    i=0
    while i<len(rows):
        c=rows[i]
        i+=1
        for p in sorted(c,key=abs):
            for d in incident[-p]:
                counts['pairs']+=1
                r=(c-{p})|(d-{-p})
                if any(-l in r for l in r):
                    counts['taut']+=1
                elif contained(r,known,counts):
                    counts['covered']+=1
                elif len(r)>k:
                    # Conservative. A later insertion might cover this pair.
                    counts['skipped']+=1
                else:
                    rows.append(r)
                    known.add(r)
                    counts['new']+=1
                    if not r:
                        return rows,'empty',counts
            incident[p].append(c)
    assert counts['pairs']==sum(counts[z] for z in ['new','covered','taut','skipped'])
    return rows,'partial' if counts['skipped'] else 'covered',counts

def ok(f,a):
    return all(any(a[abs(l)]==(l>0) for l in c) for c in f)

def build_model(rows):
    # Extend a satisfying prefix as in the saturated-set theorem of the PR.
    groups=defaultdict(list)
    for c in rows:
        groups[max(map(abs,c))].append(c)
    word={}
    for x in sorted({abs(l) for c in rows for l in c}):
        word[x]=False
        if not ok(groups[x],word):
            word[x]=True
            assert ok(groups[x],word)
    assert ok(rows,word)
    return word

def decide(raw,k=3):
    f=[tuple(c) for c in raw]
    if any(type(x) is not int or x==0 for c in f for x in c):
        raise ValueError('nonzero signed integer literals required')
    first=affine(f)
    report=dict(initial=first,k=k,inputs=len(f),trials=0)
    def done(status,route,witness=None):
        if status=='SAT':
            for c in f:
                for l in c:
                    witness.setdefault(abs(l),False)
            assert ok(f,witness)
        return dict(**report,status=status,route=route,witness=witness)
    if first['conflict'] or first['empty']:
        return done('UNSAT','affine')
    if first['rank']==0:
        r=mixed(f)
        report['trials']=r['search']['trials']
        return done(r['status'],'rank_zero',r['witness'])
    rows,state,counts=close(f,k)
    report.update(agenda=dict(counts),final_rows=len(rows))
    if state=='empty':
        return done('UNSAT',state)
    if state=='covered':
        return done('SAT',state,build_model(rows))
    # Every added row is a consequence. Use the smaller visible rank.
    data=[tuple(sorted(c,key=abs)) for c in rows]
    last=affine(data)
    report['after']=last
    if last['conflict'] or last['empty']:
        return done('UNSAT','second_affine')
    use_new=last['rank']<first['rank']
    r=mixed(data if use_new else f)
    report['trials']=r['search']['trials']
    report['search']=r['search']
    return done(r['status'],'visible_after' if use_new else 'visible_before',r['witness'])

def planes(t):
    triples=[(1,2,3),(1,4,5),(1,6,7),(2,4,6),(2,5,7),(3,4,7),(3,5,6)]
    return [tuple(s*(v if v==1 else 6*j+v) for v in tri)
            for j in range(t) for tri in triples for s in [1,-1]]
