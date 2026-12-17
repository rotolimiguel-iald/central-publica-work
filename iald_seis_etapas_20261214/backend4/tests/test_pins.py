import hashlib, json, random, sys, time
from pathlib import Path
from types import SimpleNamespace
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'stage'))
import iald_pilot_cnf as sim,iald_pilot_catalog as cat
import itertools
def check(n,cs):
    actual=sim.run(n,cs)
    counts={}
    for vals in itertools.product((0,1),repeat=n):
        v=sum(not any(vals[abs(l)-1]==int(l>0) for l in clause) for clause in cs)
        counts[v]=counts.get(v,0)+1
    assert counts==actual['cost_histogram'],(n,cs,counts,actual)
    assert actual['models']==counts.get(0,0)
    assert actual['anf_involution'] and actual['sat']==(actual['models']>0)
    w=actual['witness']
    if w is not None:assert all(any(w[abs(l)-1]==int(l>0) for l in clause) for clause in cs)
rng=random.Random(417)
for n in range(11):
    for _ in range(37):
        check(n,[[rng.choice([-1,1])*rng.randint(1,n) for k in range(rng.randint(0,5))] if n else [] for j in range(rng.randrange(16))])
for s in ('CNF 2: [[true]]','CNF 2: [[0]]','CNF 2: [[-3]]','cnf 21: []','CNF 2: [1]','CNF 0: [[]]\nCNF 3: []'):
    try:sim.from_prompt(s)
    except sim.InvalidCNF:pass
    else:raise AssertionError(s)
big=sim.run(20,[[1,-1],[-3],[20]])
assert big['models']==2**18
for size in range(1,9):
    names=list('abcdefgh')[:size]
    for chosen in names:
        assert sim.assignment(names,chosen)['witness'][names.index(chosen)]==1
root=Path('C:/IALD/projetos_pyhton/IALD')
cfg=json.loads((base/sys.argv[1]).read_bytes())
snap=SimpleNamespace(manifest_sha256=cfg['manifest'],identity=json.loads((root/'canonical_releases'/('v417_'+cfg['manifest'][:16])/'release.json').read_bytes())['identity'])
c=cat.load(base/'stage',cfg,snap)
assert cat.page(root,c,'@canonical',0)['size']>1000
count=0
for k in c['pins']:
    assert cat.source(root,c,k) is not None
    count+=1
msg=cat.prepare(base/'stage',cfg,snap,'P=NP\nCNF 3: [[1,-2],[3]]')
assert msg['sim']['models']==3
assert len(list(cat.matches(c,'PIgualNP')))>0
try:cat.load(base/'stage',cfg,SimpleNamespace(manifest_sha256='x',identity=snap.identity))
except ValueError:pass
else:raise AssertionError('cross-release')
print(json.dumps({'oracle':407,'negative':6,'onehot':36,'mass':big['models'],'example_ms':big['elapsed_ms'],'files':count,'stale_rejected':True,'catalog':cfg['sha256']}))
