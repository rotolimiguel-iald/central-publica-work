"""Exact projection by projection controls and reproducible benchmark receipts."""
from collections import Counter
from hashlib import sha256
from itertools import product,combinations
from pathlib import Path
from random import Random
import json
import sys
from symbolic import solve

here=Path(__file__).resolve().parent


def truth(f,word):
    return all(any(word[abs(lit)]==(lit>0) for lit in row) for row in f)


def validate(f,r):
    if r['status']=='SAT':
        assert truth(f,r['witness'])
    else:
        assert r['status']=='UNSAT' and r['witness'] is None
    assert r['cost']['partition_visits']==r['plan']['rows_scanned']
    assert r['cost']['pairs']<=r['plan']['sum_estimated_pairs']
    assert r['peaks']['after_rows']<=r['peaks']['unique_rows']<=r['peaks']['raw_rows']
    assert r['peaks']['after_slots']<=r['peaks']['unique_slots']<=r['peaks']['raw_slots']


def check_small(f,tally):
    names=sorted({abs(lit) for c in f for lit in c})
    words=list(product((False,True),repeat=len(names)))
    models={w for w in words if truth(f,dict(zip(names,w)))}
    def audit(ids,i,old,new):
        def sat(rows,w):
            # Do not reuse the solver's mask evaluator or its lifting code.
            return all(any((w[j] and (a>>j)&1) or (not w[j] and (b>>j)&1)
                           for j in range(len(w))) for a,b in rows)
        assert list(ids)==names
        if old is None:
            assert {w for w in words if sat(new,w)}==models
            return
        for w in words:
            if w[i]:
                continue
            paired=w[:i]+(True,)+w[i+1:]
            assert sat(new,w)==sat(new,paired)==(sat(old,w) or sat(old,paired))
            tally['fibers']+=1
        tally['steps']+=1
    for policy in ('economy','descending'):
        r=solve(f,policy,audit)
        validate(f,r)
        assert bool(models)==(r['status']=='SAT')
    tally[r['status']]+=1
    tally['cases']+=1
    tally['input_words']+=len(words)


def controls():
    rng=Random(418)
    groups={}
    for category in ('binary','random','edge'):
        cases=[]
        if category=='binary':
            rows=[tuple(s*(i+1) for i,s in enumerate(seq) if s)
                  for seq in product((-1,0,1),repeat=2)]
            cases=[[r for j,r in enumerate(rows) if (mask>>j)&1] for mask in range(512)]
        elif category=='random':
            for _ in range(480):
                names=rng.sample(range(1,500),rng.randint(1,7))
                cases.append([tuple(rng.choice(names)*rng.choice((-1,1))
                                    for _ in range(rng.randint(1,6)))
                              for _ in range(rng.randint(0,17))])
        else:
            cases=[[],[()],[(),(),(1,)],[(1,-1)],[(1,1,1),(1,-2,2)],
                   [(-10**22,3),(-3,10**22)],[(1,-2),(-1,2),(-1,-2),(1,2)],
                   [(1,2),(2,1),(1,2,3),(-1,2)],[(1,),(-1,)],
                   [(1,2,3),(-1,2,4),(2,3),(-2,)]]
        tally=Counter()
        for f in cases:
            check_small(f,tally)
        groups[category]=tally
    for f in [[(True,)],[(0,)],[(1,-1,'x')],[(1,2.0)]]:
        try:
            solve(f)
        except ValueError:
            continue
        raise AssertionError('invalid literal')
    return groups


def profile(f,expected,policy='economy'):
    r=solve(f,policy)
    validate(f,r)
    assert r['status']==expected
    r['steps']=len(r['pivots'])
    r['first']=r['pivots'][:4]
    for name in ('witness','pivots'):
        r[name+'_sha256']=sha256(json.dumps(r.pop(name),sort_keys=True).encode()).hexdigest()
    return r


def triples(n):
    # Exist418.mark n on every ordered pair i,j with i != j (indices shifted by 1).
    f=[(n+1 if i==0 else -n-1,-i-1,j+1) for i in range(n) for j in range(n) if i!=j]
    assert len(f)==n*(n-1) and all(len(set(map(abs,c)))==3 for c in f)
    assert {a for c in f for a in c}=={i for i in range(-n-1,n+2) if i}
    r=profile(f,'SAT')
    assert r['first'][0]==1 and r['cost']['pairs']==r['cost']['tautologies']==(n-1)**2
    assert r['steps']==(1 if n==2 else 2)
    assert r['peaks']['raw_rows']==(n-1)*(2*n-3)
    assert r['peaks']['after_rows']==(n-1)*(n-2)
    return dict(old_letters=n,**r)


def chain(n):
    # Invert the original zero-based names j -> 3n-j before signed serialization.
    q=lambda j:3*n-j+1
    return [(q(0),),(-q(n),)]+[(-q(i),q(n+1+2*i+s),q(i+1))
                               for i in range(n) for s in (0,1)]


def chain_case(n,prior):
    f=chain(n)
    r=profile(f,'SAT')
    assert r['cost']['pairs']==0
    out=dict(n=n,economy=r,previous_table_keys=prior.get(str(n)))
    if n<=14:
        bad=profile(f,'SAT','descending')
        assert bad['cost']['pairs']==3*2**n-2
        assert bad['peaks']['after_rows']==max(2**n+1,2*n+1)
        out['descending']=bad
    return out


def grid(n,odd):
    # The same signed graph parity family tested before affine elimination.
    edges=[(i,i+d) for i in range(n*n) for d in (1,n)
           if i+d<n*n and (d!=1 or i%n!=n-1)]
    f=[]
    for i in range(n*n):
        support=[j for j,e in enumerate(edges,1) if i in e]
        f.extend(tuple(-j if b else j for j,b in zip(support,bits))
                 for bits in product((0,1),repeat=len(support))
                 if sum(bits)%2!=int(odd and i==0))
    return dict(side=n,odd=odd,**profile(f,'UNSAT' if odd else 'SAT'))


def legacy(prior):
    result={}
    b3=list(map(tuple,prior['three']))
    b5=list(map(tuple,prior['five']))
    for name,samples in prior['previous_sweep'].items():
        cases=[]
        for sample in samples:
            n=sample['n']
            if n>256:
                continue
            sat=sample['status']=='SAT'
            if name=='ternary':
                f=b3+[row for j in range(7,n+1) for row in [(1,2,j),(3,4,-j)]]
            elif name=='five':
                f=b5+[row for j in range(10,n+1) for row in [(1,2,3,4,-j),(-5,-6,-7,-8,j)]]
            else:
                assert name=='growing_width'
                f=[] if sat else b3.copy()
                for i,j in combinations(range(2,n+1),2):
                    if not sat and j<=6:
                        continue
                    s=1 if (i+j)%2==0 else -1
                    f.append((s,-s*i,s*j))
            if sat and name!='growing_width':
                f=[(-c[0],)+c[1:] if min(c)>0 else c for c in f]
            assert len(f)==sample['m']==len({frozenset(map(abs,c)) for c in f})
            if name=='growing_width' or (not sat and name=='ternary'):
                assert {x for c in f for x in c}=={x for x in range(-n,n+1) if x}
            if n<=10:
                assert sat==any(truth(f,dict(enumerate(w,1))) for w in product((0,1),repeat=n))
            r=profile(f,sample['status'])
            cases.append(dict(previous_table_keys=sample['keys'],**r))
        result[name]=cases
    return result


def main():
    assert __debug__
    prior=json.loads((here/'inputs.json').read_bytes())
    return dict(seed=418,python=sys.version.split()[0],controls=controls(),
                triples=[triples(n) for n in (2,3,4,8,16,32,64,128)],
                chain=[chain_case(n,prior['previous_chain']) for n in (1,2,3,4,6,8,10,12,14,32,128,256)],
                grids=[grid(n,odd) for n in (2,3,4,5) for odd in (False,True)],
                legacy=legacy(prior),
                sources={n:sha256((here/n).read_bytes()).hexdigest()
                         for n in ('symbolic.py','check.py','inputs.json')})

if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
