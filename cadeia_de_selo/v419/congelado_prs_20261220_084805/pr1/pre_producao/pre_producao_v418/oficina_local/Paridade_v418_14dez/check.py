"""Reproduce the combined controls. Standard library only, assertions required."""
from collections import Counter
from itertools import combinations,product
import ast,json,random
from pathlib import Path
from hashlib import sha256
from capacity import solve,four_sets
from combine import planes,decide,ok,close
here=Path(__file__).parent

def stress3(n):
    tree=ast.parse((here/'mixed/check.py').read_text(encoding='utf8'))
    func=next(t for t in tree.body if getattr(t,'name','')=='stress3')
    base=ast.literal_eval(func.body[1].value)
    return base+[row for j in range(7,n+1) for row in [(1,2,j),(3,4,-j)]]

def check_proof(f,c):
    # Independent of the grouping and search procedure.
    rows=set(map(frozenset,f))
    vs=c['vertices']
    assert len(set(vs))==len(vs)
    edges=set()
    for triple in c['triples']:
        assert set(triple)<=set(vs) and len(set(triple))==3
        for sign in (1,-1):
            assert frozenset(sign*x for x in triple) in rows
        for e in combinations(triple,2):
            assert frozenset(e) not in edges
            edges.add(frozenset(e))
    assert c['demand']==2*len(c['triples'])
    assert c['bound']==max(z*(len(vs)-z) for z in range(len(vs)+1))
    assert c['demand']>c['bound']

def run_case(f,solver=solve,k=3):
    r=solver(f,k)
    if r.get('certificate'):
        check_proof(f,r['certificate'])
    if r['status']=='SAT':
        assert ok(f,r['witness'])
    return {key:val for key,val in r.items() if key!='witness'}

def run():
    assert __debug__
    rng=random.Random(418)
    controls=[[],[()],[(1,-1)],[(1,),(1,),(-1,)],planes(1),four_sets(1),stress3(6)]
    for _ in range(450):
        n=rng.randint(1,7)
        f=[tuple(rng.choice([1,-1])*rng.randint(1,n) for _ in range(rng.randint(1,5)))
           for _ in range(rng.randint(0,14))]
        controls.append(f)
    for _ in range(35):
        f=planes(1)
        rng.shuffle(f)
        f=f[:rng.randint(7,14)]
        controls.append(f)
    results=Counter()
    routes=Counter()
    truth_rows=0
    for f in controls:
        names=sorted({abs(l) for c in f for l in c})
        truth=[ok(f,dict(zip(names,w))) for w in product([False,True],repeat=len(names))]
        truth_rows+=len(truth)
        r=run_case(f)
        assert (r['status']=='SAT')==any(truth)
        results[r['status']]+=1
        routes[r['route']]+=1
        if r.get('agenda') and len(names)<=6:
            derived,_,_=close(f,3)
            assert [ok(derived,dict(zip(names,w))) for w in product([False,True],repeat=len(names))]==truth
    u=run_case([(j,) for j in range(1,1025)])
    rows,state,cnt=close([(j,) for j in range(1,1025)],3)
    assert state=='covered' and cnt['pairs']==0 and len(rows)==1024
    stress=run_case(stress3(18))
    assert stress['status']=='UNSAT' and stress['route']=='empty'
    plain=run_case(planes(1),decide)
    expanded=run_case(planes(1),decide,4)
    assert plain['trials']==128 and expanded['route']=='empty'
    new=[]
    for t in (1,3,64,512):
        f=planes(t)
        r=run_case(f)
        assert r['route']=='capacity' and r['status']=='UNSAT'
        new.append(dict(n=6*t+1,m=len(f),**r))
    hard=[]
    for t in (1,2,3):
        f=four_sets(t)
        r=run_case(f)
        assert r['status']=='UNSAT' and r['trials']==2**(6*t+1)
        assert r['initial']['rank']==6*t+1 and r['agenda']['new']==0
        hard.append(dict(n=6*t+1,m=len(f),**r))
    return dict(seed=418,checked=len(controls),truth_rows=truth_rows,results=results,routes=routes,
        units=u,unit_coverage=dict(cnt),stress3=stress,plane_width3=plain,plane_width4=expanded,
        plane_capacity=new,residual=hard,sources={p:sha256((here/p).read_bytes()).hexdigest()
                    for p in ['check.py','capacity.py','combine.py','mixed/check.py','mixed/mixed.py']})

if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
