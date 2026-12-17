"""Small finite examples on local production simulator. Never import the PR."""
from pathlib import Path
import itertools,sys,json,hashlib,collections
from decimal import Decimal,localcontext
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'stage'))
import iald_pilot_cnf as sim
# For each variable, absent / negative / positive. Empty clause included.
pool=[[i*sign for i,sign in enumerate(choice,1) if sign] for choice in itertools.product((0,-1,1),repeat=2)]
floor={};sat=0;edges=collections.Counter();witness_count=0
for mask in range(1<<len(pool)):
    f=[row for j,row in enumerate(pool) if (mask>>j)&1]
    exact=collections.Counter()
    for x in itertools.product((False,True),repeat=2):
        false_count=sum(not any(x[abs(lit)-1] == (lit>0) for lit in clause) for clause in f)
        exact[false_count]+=1
    result=sim.run(2,f)
    assert result['cost_histogram']==dict(exact)
    lo=min(exact)
    assert (lo==0)==result['sat'] and result['models']==exact[0]
    if result['witness'] is not None:
        assert lo==0 and all(any(bool(result['witness'][abs(p)-1])==(p>0) for p in c) for c in f)
        witness_count+=1
    sat+=int(lo==0);floor[mask]=lo
    for i in range(len(pool)):
        if mask&(1<<i):
            diff=lo-floor[mask^(1<<i)]
            assert diff in (0,1)
            edges[diff]+=1
assert len(floor)==512 and sum(edges.values())==2304 and witness_count==sat
tails=[]
with localcontext() as ctx:
    ctx.prec=55
    for n in [*range(13),18]:
        # The unsatisfiable empty clause gives constant energy 1.
        result=sim.run(n,[[]])
        assert result['cost_histogram']=={1:2**n} and result['models']==0
        loss=(Decimal(2).ln()-Decimal('0.5'))*n
        tail=Decimal(2**n)*(-Decimal('0.5')*n).exp()
        assert (n==0 and tail==1) or (n>0 and loss>0 and tail>1)
        num,den=result['tail_upper_s_n_plus_1_ln2']
        assert 2*num==den==2**(n+1)
        tails.append(dict(n=n,mass=2**n,half_nat_tail=str(tail),upper_at_conservative_scale=[num,den]))
print(json.dumps(dict(status='PASS',simulator=hashlib.sha256(Path(sim.__file__).read_bytes()).hexdigest(),
    formulas=len(floor),pool=pool,floor_histogram=dict(collections.Counter(floor.values())),sat=sat,unsat=512-sat,
    clauses_added=dict(edges),satisfying_witnesses=witness_count,tail_examples=tails,pr_executed=False,lean_checked=False)))
