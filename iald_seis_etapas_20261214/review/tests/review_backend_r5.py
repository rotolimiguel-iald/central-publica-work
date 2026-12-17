"""Offline RC5 review. Fixture paths and simulated process objects only."""
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
from collections import Counter
import ast, sys, json, gzip, re, hashlib, base64

g,s,r=map(Path,sys.argv[1:])
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_bytes())
def require(ok,msg):
    if not ok:raise RuntimeError(msg)
assert __debug__ and s==g/'rc5/stage' and r==g/'review'
p3,p4,p5=[g/f'rc{i}/PLAN.json' for i in (3,4,5)]
old,mid,plan=map(read,(p3,p4,p5))
ins=g/'integration/pilot_install_r4.py'
ver=g/'integration/liveproof_r4.py'
previous=read(r/'REVIEW_R3.json')
assert sha(p3)==previous['plan_sha256']
assert sha(ins)==plan['installer'] and sha(ver)==plan['verifier']
assert {k:v for k,v in mid.items() if k!='rows'}=={k:v for k,v in plan.items() if k!='rows'}
assert {k for k in old if old[k]!=mid[k]}=={'rows','installer','verifier'}
assert plan['owner_only'] is True and plan['bench']=='WAIT_UNCHANGED'
def checked(p):
    root=p.parent/'stage'
    rows=read(p)['rows']
    keys={item['key'] for item in rows}
    assert len(keys)==len(rows)==18
    assert keys=={f.relative_to(root).as_posix() for f in root.rglob('*') if f.is_file()}
    for item in rows:
        f=root/item['key']
        assert f.resolve(strict=True)==f and sha(f)==item['after'] and f.stat().st_size==item['size']
    return {item['key']:item for item in rows}
v3,v4,v5=map(checked,(p3,p4,p5))
js='app/iald.js'
assert [k for k in v5 if v5[k]!=v4[k]]==[js] and set(v5)==set(v4)
assert all(v5[k]['before']==v3[k]['before'] for k in v5.keys() & v3.keys())
def catalog(root):
    folder=root/'.iald_runtime/pilot'
    config=read(folder/'owner.json')
    meta=config.pop('catalog')
    file=folder/meta['file']
    assert sha(file)==meta['sha256'] and file.stat().st_size==meta['bytes']
    data=json.loads(gzip.decompress(file.read_bytes()))
    assert meta['counts']==data['counts'] and meta['pr']==data['pr']
    assert data['manifest']==meta['manifest']==plan['identity']['manifest_sha256']
    assert data['identity']=={k:v for k,v in plan['identity'].items() if k!='manifest_sha256'}
    assert data['pins']['documents/program.py']['sha256']==meta['program']==plan['identity']['source_sha256']
    return config,meta,data,file.relative_to(root).as_posix()
prevconf,prevmeta,prevdata,prevkey=catalog(p3.parent/'stage')
conf,meta,data,key=catalog(s)
assert conf==prevconf
assert set(v3)-set(v5)=={prevkey} and set(v5)-set(v3)=={key}
assert {k for k in v5.keys() & v3.keys() if v5[k]!=v3[k]}=={js,'.iald_runtime/pilot/owner.json'}
assert v5[key]['before']==v3[prevkey]['before']==None
assert set(data)==set(prevdata) and {k for k in data if data[k]!=prevdata[k]}=={'pins','counts','pr'}
head=data['pr']['head']
assert meta['file']==f'pins_{head[:16]}.json.gz'
cfg=g/'integration'/f'catalog_{head[:16]}.json'
assert read(cfg)==meta
pins=data['pins']
assert all(pins[k]==v for k,v in prevdata['pins'].items())
added=pins.keys()-prevdata['pins'].keys()
assert len(added)==2 and all(pins[k]['layer']=='PR_CANDIDATE' for k in added)
counts=Counter(v['layer'] for v in pins.values())
assert counts==data['counts'] and len(pins)==3151 and counts['PR_CANDIDATE']==171
for v in pins.values():
    assert re.fullmatch('[0-9a-f]{64}',v['sha256'])
    if v['layer']=='PR_CANDIDATE':
        raw=base64.b64decode(v['base64'],validate=True)
        assert len(raw)==v['bytes'] and hashlib.sha256(raw).hexdigest()==v['sha256']
sys.path.insert(0,str(s))
import iald_pilot_catalog as cat
snapshot=NS(manifest_sha256=data['manifest'],identity=data['identity'])
assert cat.load(s,meta,snapshot)==data
for bad,snap in [(prevmeta|{'file':meta['file']},snapshot),(meta,NS(manifest_sha256='stale',identity=snapshot.identity))]:
    try:cat.load(s,bad,snap)
    except ValueError:pass
    else:raise AssertionError('stale binding')
backend=g/'backend4'
assert [k for k in v5 if sha(backend/'stage'/k)!=v5[k]['after']]==[js]
combined=read(backend/'COMBINED.json')
tp=read(backend/'TEST_PINS.json')
assert combined['status']=='PASS' and all(combined[k] for k in ['identity_guard','long_preserved','bench_denied','overflow_refused'])
assert meta['sha256']==tp['catalog'] and tp['files']==len(pins) and tp['stale_rejected']
ui=g/'client/r4'
qa=read(ui/'results-02.json')
assert sha(ui/'iald.js')==sha(s/js)==read(ui/'READY.json')['sha256']==qa['hashes']['js']
assert qa['result']=='PASS' and read(ui/'results-01.json')['hashes']['js']==v4[js]['after']
suite=g/'wire/installer-tests-r4'
proof=read(suite/'RESULTS.json')
assert proof['status']=='PASS_SYNTHETIC_ONLY' and proof['passed']==len(proof['tests'])==proof['r07']+proof['r01']
assert proof['suite_sha256']==sha(suite/'test_r4.py')
assert proof['installer_sha256']==sha(ins) and proof['verifier_sha256']==sha(ver)
assert proof['files']['REVIEW_R3.json']==sha(r/'REVIEW_R3.json')
assert proof['files']['test_recovery.py']==sha(g/'wire/installer-tests/test_recovery.py')
refs=[p3,p4,p5,r/'REVIEW_R3.json',ins,ver,cfg,backend/'COMBINED.json',backend/'TEST_PINS.json',
      backend/'tests/test_pins.py',backend/'tests/combined.py',ui/'READY.json',ui/'results-01.json',ui/'results-02.json',
      ui/'reference-02.json',ui/'qa.cjs',suite/'RESULTS.json',suite/'test_r4.py',g/'wire/installer-tests/test_recovery.py']
for name in ['chat_wire_codec.mjs','iald_transport.mjs']:
    path=g/'wire/baseline/app'/name
    assert sha(path)==previous['integrity']['references_sha256'][str(path.relative_to(g))]
    refs.append(path)
results=dict(plan_sha256=sha(p5),installer_sha256=sha(ins),verifier_sha256=sha(ver),
    references_sha256={f.relative_to(g).as_posix():sha(f) for f in refs},files=len(v5),
    client_sha256={k:rows[js]['after'] for k,rows in [('rc3',v3),('rc4',v4),('rc5',v5)]},
    catalog=dict(head=head,sha256=meta['sha256'],counts=dict(counts),total=len(pins),retained=len(prevdata['pins']),added=len(added)),
    team_checks=dict(client=len(qa['checks']),recovery=proof['r01'],registration=proof['r07']))

# Extract the exact predicates, without executing deploy, imports or a real maintenance operation.
tree=ast.parse(ins.read_bytes())
func={fn.name:fn for fn in tree.body if isinstance(fn,ast.FunctionDef)}
dep=func['deploy']
assert [x.arg for x in dep.args.args]==['folder','approval','approved_sha']
assert not dep.args.kwarg and not dep.args.vararg and not dep.args.kwonlyargs
assert any(isinstance(x,ast.Try) and '_registration(receipt, plan, verify_live)' in ast.unparse(x.body[-1])
    and '_recover_startup' in ast.unparse(x.handlers[0]) for x in dep.body)
assert ast.unparse(dep).index('_load_live_verifier(plan)')<ast.unparse(dep).index('stopped_web(frozen)')
class SyntheticPath(type(Path())):
    def resolve(self,strict=False):return self
    def is_symlink(self):return False
    def stat(self):return NS(st_mtime=age)
    def glob(self,pattern):
        assert pattern=='startup_23_*.json'
        return [entry]*quantity
    def read_bytes(self):
        assert self==entry
        return json.dumps(state).encode()
root=SyntheticPath('review-fixture')
entry=root/'.iald_runtime/pilot/startup_23_999.json'
namespace=dict(require=require,A=root,Path=SyntheticPath,ROOT=ins.parent,hashlib=hashlib,pin=sha)
exec(compile(ast.Module(body=[func['_load_live_verifier'],func['_registration']],type_ignores=[]),'registration','exec'),namespace)
load=namespace['_load_live_verifier']
register=namespace['_registration']
verify=load(plan)
verify.__globals__['Path']=lambda value:root
pid=23
needed=['iald_web_server.py','iald_pilot.py','.iald_runtime/pilot/owner.json','iald_auto_router.py',
        'iald_pilot_wire.py','iald_task_verification.py','iald_science_snapshot.py']
assert proof['verified_keys']==needed
def initialized():
    return {'schema':'iald-pilot-live-1','pid':pid,'pins':{k:v5[k]['after'] for k in needed},
            'routes':{'/api/iald/pilot':'GET','/api/iald/pilot/pins':'POST'}}
results['verifier']={'accepted':[],'rejected':[]}
def rejected(name,call):
    try:call()
    except (KeyError,RuntimeError) as error:results['verifier']['rejected'].append(name)
    else:raise AssertionError(name)
def attempt(callback=verify):
    receipt={'new_web_pid':pid}
    register(receipt,plan,callback)
    return receipt
with patch.dict(sys.modules,{'psutil':NS(Process=lambda pid:NS(create_time=lambda:999))}):
    state=initialized()
    age=1000
    quantity=1
    valid=attempt()
    assert valid['registration']==dict(pid=pid,path=str(entry),sha256=sha(entry)) and valid['verified_by']==sha(ver)
    results['verifier']['accepted'].append('fresh_two_routes_seven_pins')
    rejected('empty_callback',lambda:attempt(lambda *args:None))
    rejected('true_without_registration',lambda:attempt(lambda *args:True))
    rejected('numeric_success',lambda:attempt(lambda *args:1))
    rejected('prior_registration',lambda:register(valid,plan,verify))
    rejected('changed_verifier',lambda:load(plan|{'verifier':'changed'}))
    rejected('changed_after_load',lambda:register({'new_web_pid':pid},plan|{'verifier':'changed'},verify))
    quantity=0
    rejected('absent',attempt)
    quantity=2
    rejected('duplicate',attempt)
    quantity=1
    age=900
    rejected('stale',attempt)
    age=1000
    state['routes'].pop('/api/iald/pilot')
    rejected('missing_route',attempt)
    state=initialized()
    state['pid']=24
    rejected('wrong_pid',attempt)
    for i,k in enumerate(needed):
        state=initialized()
        state['pins'][k]='changed'
        rejected('wrong_pin_'+str(i),attempt)
    state=initialized()
    def altered(receipt,plan):
        verify(receipt,plan)
        state['pid']=25
        return True
    rejected('altered_receipt',lambda:attempt(altered))
namespace={'require':require}
exec(compile(ast.Module(body=[func['_recover_startup']],type_ignores=[]),'recovery','exec'),namespace)
class Gone(Exception):pass
class Proc:
    def __init__(self,pid):self.pid=pid;self.paused=False;self.alive=True
    def ppid(self):return 1
    def status(self):return 'S' if self.paused else 'R'
    def create_time(self):return 100+self.pid
    def cmdline(self):return []
    def children(self):return [child] if child and child.alive else []
    def suspend(self):self.paused=True
    def resume(self):self.paused=False
    def terminate(self):assert self is child and self.paused;self.alive=False
    def wait(self,timeout):assert not self.alive
results['recovery']={}
for case in ['absent','starting','foreign_port','wrong_parent_time','preflight_refusal','restore_failure']:
    parent=Proc(1)
    child=Proc(3) if case=='starting' else None
    ps=NS(Process=lambda pid:parent,STATUS_STOPPED='S',NoSuchProcess=Gone)
    m=NS(ROOT=Path('fixture'),_has_script=lambda p,f:True,_active=None,_web_processes=parent.children,
        _listeners=lambda:[NS(pid=71)] if case=='foreign_port' else [])
    owner=dict(supervisor_pid=1,supervisor_created=91 if case=='wrong_parent_time' else 101,old_web_pid=2)
    state={'supervisor_held':False}
    calls=[]
    def preflight():
        assert parent.paused
        if case=='preflight_refusal':raise RuntimeError('fixture changed')
    def rollback(guard):
        guard()
        assert parent.paused and not parent.children()
        calls.append('restore')
        if case=='restore_failure':raise RuntimeError('fixture rollback')
        guard()
    with patch.dict(sys.modules,{'psutil':ps,'maintenance':m}):
        try:out=namespace['_recover_startup'](owner,preflight,rollback,state)
        except RuntimeError:assert case not in ('absent','starting')
        else:assert case in ('absent','starting') and out['resume_allowed']
    assert parent.paused==(case=='restore_failure')
    assert bool(calls)==(case in ('absent','starting','restore_failure'))
    results['recovery'][case]=dict(restore_calls=len(calls),supervisor_held=parent.paused)
print(json.dumps(results))
