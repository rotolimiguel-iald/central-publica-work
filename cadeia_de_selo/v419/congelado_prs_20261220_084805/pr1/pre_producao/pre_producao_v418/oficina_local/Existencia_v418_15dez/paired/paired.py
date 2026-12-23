"""Compare the same signed clauses in the maximum-pivot rule and local tables."""
from collections import Counter,defaultdict
from hashlib import sha256
from itertools import combinations,product
from math import comb
from pathlib import Path
from random import Random
from unittest.mock import patch
import sys
import json
sys.dont_write_bytecode = True
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'sweep'))
import sweep


def fixed(clauses,descending):
    """Fixed numeric order for contiguous identifiers, charged for building fill edges."""
    adj = {}
    cost = Counter(input_pairs=0,initial_edges=0,fill_pair_tests=0,fill_edges=0,
                   neighbor_deletions=0,order_visits=0,candidate_degrees=0)
    for scope,_ in clauses:
        for a in scope:
            adj.setdefault(a,set())
        for a,b in combinations(scope,2):
            cost['input_pairs'] += 1
            if b not in adj[a]:
                adj[a].add(b)
                adj[b].add(a)
                cost['initial_edges'] += 1
    schedule = []
    n = len(adj)
    for x in (range(n,0,-1) if descending else range(1,n+1)):
        cost['order_visits'] += 1
        # Keep the same degree audit as the original sweep even for a fixed order.
        # This records real extra work, unnecessary for an optimized fixed order.
        bounds = [len(t) for t in adj.values()]
        cost['candidate_degrees'] += len(bounds)
        assert min(bounds)<=len(adj[x])<=max(bounds)
        neighbors = tuple(sorted(adj.pop(x)))
        for a in neighbors:
            adj[a].remove(x)
            cost['neighbor_deletions'] += 1
        for a,b in combinations(neighbors,2):
            cost['fill_pair_tests'] += 1
            if b not in adj[a]:
                adj[a].add(b)
                adj[b].add(a)
                cost['fill_edges'] += 1
        schedule.append((x,neighbors))
    return schedule,cost


def measure(f,method,sat):
    if method=='minimum':
        r = sweep.solve(f)
    else:
        assert method in ('ascending','descending')
        with patch.object(sweep,'plan',lambda clauses:fixed(clauses,method=='descending')):
            r = sweep.solve(f)
        assert r['order']==sorted(r['order'],reverse=method=='descending')
    assert r['status']==('SAT' if sat else 'UNSAT')
    assignment=r.pop('witness')
    if sat:
        assert all(any(assignment[abs(x)]==(x>0) for x in row) for row in f)
    else:
        assert assignment is None
    assert r['order_cost']['neighbor_deletions']==r['order_cost']['initial_edges']+r['order_cost']['fill_edges']
    r['order_sha256']=sha256(json.dumps(r.pop('order')).encode()).hexdigest()
    return r


def rename(n,j):
    assert 0<=j<=3*n
    return 3*n-j


def q(n,j):
    # Shift only when serializing to signed nonzero Python labels.
    return rename(n,j)+1


def chain(n):
    return [(q(n,0),),(-q(n,n),)]+[
        (-q(n,i), q(n,n+1+2*i+s), q(n,i+1)) for i in range(n) for s in (0,1)]


def resolvent(x,a,b):
    assert x in a and -x in b and x==max(map(abs,a))==max(map(abs,b))
    row=tuple(t for t in a if t!=x)+tuple(t for t in b if t!=-x)
    return tuple(reversed(dict.fromkeys(reversed(row))))


def direct_step(rows,v):
    out=rows.copy()
    for x in range(1,v+1):
        left=[a for a in rows if x in a and max(map(abs,a))==x]
        right=[b for b in rows if -x in b and max(map(abs,b))==x]
        for a in left:
            for b in right:
                new=resolvent(x,a,b)
                if len(new)<=2*v:
                    out.append(new)
    return out


def support_step(rows,v):
    left,right=defaultdict(list),defaultdict(list)
    for c in rows:
        if c:
            x=max(map(abs,c))
            if x in c:
                left[x].append(c)
            if -x in c:
                right[x].append(c)
    out=rows.copy()
    pairs=0
    for x in left.keys()&right.keys():
        for a in left[x]:
            for b in right[x]:
                pairs+=1
                c=resolvent(x,a,b)
                assert len(c)<=2*v
                out[c]+=rows[a]*rows[b]
    return out,pairs


def pr_chain(n,raw):
    v=3*n+1
    f=chain(n)
    assert len(f)==2*n+2
    rows=Counter(f)
    history=[]
    for t in range(1,n+2):
        rows,pairs=support_step(rows,v)
        if raw:
            f=direct_step(f,v)
            assert Counter(f)==rows
        assert () not in rows
        count=sum(rows.values())
        expected=2*n+2+sum(2**j*comb(t,j) for j in range(1,n+1))+2**n*comb(t,n+1)
        assert count==expected
        history.append(dict(round=t,support=len(rows),list_rows=count,distinct_pairs=pairs))
    terminal={c for c in rows if all(abs(j)<=2*n for j in c)}
    expected={tuple(q(n,n+1+2*i+s) for i,s in enumerate(bits))
              for bits in product((0,1),repeat=n)}
    assert terminal==expected and len(terminal)==2**n
    assert len(rows)==2*n+3*2**n
    after,_=support_step(rows,v)
    assert set(after)==set(rows)
    return dict(n=n,raw_crosscheck=raw,rounds=history,terminal=len(terminal),
                final_support=len(rows),final_list=sum(rows.values()))


def truth(f,v):
    return sum(all(any(w[abs(x)-1]==(x>0) for x in row) for row in f)
               for w in product((False,True),repeat=v))


def chain_trial(n):
    f=chain(n)
    v=3*n+1
    assert [rename(n,j) for j in range(v)]==list(range(v-1,-1,-1))
    assert {abs(x) for c in f for x in c}==set(range(1,v+1))
    out=dict(n=n,v=v,m=len(f))
    if v<=13:
        out['truth_models']=truth(f,v)
        assert bool(out['truth_models'])==bool(n)
    for method in ['minimum','ascending','descending']:
        if method=='descending' and n>8:
            continue
        r=measure(f,method,n>0)
        if method=='descending' and n:
            assert r['width']==2*n+1 and r['sweep']['keys']==(14*4**n-11)//3
        else:
            assert r['width']==(2 if n else 0) and r['sweep']['keys']==10*n+1
        out[method]=r
    return out


def window(v,w,unsat):
    """Use every consecutive window with complementary mixed signs.
    The negative control blocks all words on the first window only.
    """
    f=[]
    assert 2<=w<=v
    rng=Random(418+v)
    for start in range(1,v-w+2):
        rows=tuple(range(start,start+w))
        if start==1 and unsat:
            for signs in product((-1,1),repeat=w):
                f.append(tuple(s*j for s,j in zip(signs,rows)))
        else:
            signs=[1,-1]+[rng.choice((-1,1)) for _ in range(w-2)]
            rng.shuffle(signs)
            row=tuple(s*j for s,j in zip(signs,rows))
            f.extend([row,tuple(-x for x in row)])
    return f


def window_trial(v,unsat):
    w=v.bit_length()-1
    f=window(v,w,unsat)
    assert all(len(c)==w and max(map(abs,c))-min(map(abs,c))==w-1 for c in f)
    out=dict(v=v,w=w,m=len(f),unsat=unsat)
    if v<=12:
        out['truth_models']=truth(f,v)
        assert bool(out['truth_models'])!=unsat
    for method in ['minimum','descending']:
        r=measure(f,method,not unsat)
        assert r['width']==w-1 and r['order_cost']['fill_edges']==0
        assert r['sweep']['keys']==(v-w+2)*2**(w-1)-1<=v*2**(w-1)
        out[method]=r
    assert out['minimum']['order_sha256']==out['descending']['order_sha256']
    return out


def main():
    assert __debug__
    return dict(python=sys.version.split()[0],
                sources={name:sha256((here/name).read_bytes()).hexdigest()
                         for name in ['paired.py','../sweep/sweep.py']},
                chain=[chain_trial(n) for n in [0,1,2,3,4,5,6,7,8,12,14,32,128,512,1024]],
                resolution=[pr_chain(n,n<=5) for n in [1,2,3,4,5,6,8,10,12,14]],
                windows=[window_trial(v,b) for v in [4,7,8,12,16,32,64,128,256,512,1024]
                         for b in (False,True)])

if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
