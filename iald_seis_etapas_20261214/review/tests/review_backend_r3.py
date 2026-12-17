"""RC3 review. Only staging code, previous review and in-memory fixtures."""
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
import ast,sys,json,time,hashlib
g,s,r=map(Path,sys.argv[1:])
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_bytes())
def require(ok,msg):
    if not ok:raise RuntimeError(msg)
prev=read(r/'REVIEW.json')
planfile=s.parent/'PLAN.json'
plan=read(planfile)
ins=g/'integration/pilot_install_r3.py'
ver=g/'integration/liveproof.py'
combined=g/'backend3/COMBINED.json'
proof=g/'backend3/PROOF.json'
tests=g/'backend3/tests'
assert sha(ins)==plan['installer'] and sha(ver)==plan['verifier']
assert sha(tests/'activation.py')==read(proof)['test']['sha256']
assert prev['plan_sha256']==sha(g/'rc2/PLAN.json')
older={row['key']:row for row in prev['files']}
names={f.relative_to(s).as_posix() for f in s.rglob('*') if f.is_file()}
assert names==set(older)=={row['key'] for row in plan['rows']} and len(names)==len(plan['rows'])
delta=[]; backend=[]
for row in plan['rows']:
    key=row['key']
    src=s/key
    assert src.resolve()==src and src.stat().st_size==row['size'] and sha(src)==row['after']
    assert row['before']==older[key]['before']
    if row['after']!=older[key]['after']:delta.append(key)
    if sha(g/'backend3/stage'/key)!=row['after']:backend.append(key)
assert plan['science_pin']==prev['science_pin']
assert plan['identity']==read(g/'rc2/PLAN.json')['identity']
assert plan['owner_only'] is True and plan['bench']=='WAIT_UNCHANGED'
assert backend==['app/iald.js']
control=g/'memory/baseline/iald_jev_control.py'
sources=[control,g/'wire/baseline/app/chat_wire_codec.mjs',g/'wire/baseline/app/iald_transport.mjs']
for item in sources:
    assert sha(item) in prev['reference_sha256'].values()
results=dict(delta_hashes=[dict(key=k,rc2=older[k]['after'],rc3=sha(s/k)) for k in delta],delta=delta,backend_diff=backend,files=len(names),plan_sha256=sha(planfile),
    hashes={str(p.relative_to(g)):sha(p) for p in [ins,ver,combined,proof,tests/'combined.py',tests/'activation.py',r/'REVIEW.json',*sources]})
for name in delta:
    if name.endswith('.py'):compile((s/name).read_bytes(),name,'exec')
sys.path[:0]=[str(s),str(control.parent),str(ver.parent)]
from flask import Response
import iald_pilot as pilot, iald_jev_control as ctl, liveproof
note={'scope':'fixture','sources':[{'item':'A'*2000}]}
results['admission']=[]
for amount,previous,expect in [(500,False,'short'),(29500,False,'long'),(35000,True,'long'),(249000,True,'refused')]:
    body={'model':ctl.MODEL,'state':{'fixed':'x'*amount},'questions':ctl.questions(False)}
    try:
        mode=pilot.attach(body,note,ctl,long_context=previous)
        check=ctl.check_payload(body,long_context=mode=='long')
        assert body['state']['typed_pins']==note and bool(check['transport_headers'])==(mode=='long')
    except ctl.ControlError:mode='refused'
    assert expect==mode
    results['admission'].append(mode)
results['topic_hits']=sum(pilot.is_pinned(t) for t,_ in pilot.catalog.TOPICS)
assert results['topic_hits']==len(pilot.catalog.TOPICS)==14 and not pilot.is_pinned('ordinary message')
assert 'operator_bench' not in ctl.questions(False)['work_path']['criteria']
for path,available,tool,ok in [('answer',False,'fetch_tgl',True),('operator_bench',False,'fetch_tgl',False),
        ('answer',True,'fetch_tgl',False),('answer',False,'bench_run',False),('answer',False,'bench_plan',False)]:
    try:pilot.simulation_guard({'pilot_pins':note,'control':dict(work_path=path,operator_available=available)},
        NS(tools=[{'function':{'name':tool}}]))
    except PermissionError:assert not ok
    else:assert ok
results['guard']={'admissible':1,'denied':4}
msg={'choices':[{'delta':{'content':'synthetic'}}]}
pull={'iald_aviso':{'retirar_resposta':True}}
statuses=[]
for events in ([msg],[pull,msg],[msg,pull],[msg,{'iald_aviso':{}}],[{'error':True}],[{'choices':[{'finish_reason':'length'}]}],[]):
    raw=(''.join('data: '+json.dumps(ev)+'\n\n' for ev in events)+'data: [DONE]\n\n').encode()
    response=Response(iter([raw[:5],raw[5:]]),mimetype='text/event-stream')
    receipt={'pilot_decision':dict(mode='shadow',category='text',model='demo',suggested='demo',used='demo',different=False)}
    with patch.object(pilot,'allowed',return_value=True),patch.object(pilot,'_metrics',side_effect=lambda item:statuses.append(item[7])):
        assert b''.join(pilot.observe(response,'luiz',receipt,time.monotonic()).response)==raw
assert statuses==['text_and_done','withdrawn','withdrawn','notice','refused','refused','incomplete']
results['telemetry']=statuses
# Extract only the callback predicate and the recovery function. Never import or execute deploy.
tree=ast.parse(ins.read_bytes())
func={fn.name:fn for fn in tree.body if isinstance(fn,ast.FunctionDef)}
gates=[x for x in ast.walk(func['deploy']) if isinstance(x,ast.Call) and isinstance(x.func,ast.Name) and x.func.id=='require'
    and any(isinstance(k,ast.Name) and k.id=='verify_live' for k in ast.walk(x))]
assert any('verify_live(receipt' in ast.unparse(x) for x in gates)
assert len(gates)==2
fake_receipt={'new_web_pid':23}
def noop(*args):return None
for condition in gates:
    exec(compile(ast.Module(body=[ast.Expr(value=condition,lineno=condition.lineno,col_offset=0,end_lineno=condition.end_lineno,end_col_offset=condition.end_col_offset)],type_ignores=[]),'predicate','exec'),
         dict(require=require,verify_live=noop,receipt=fake_receipt,plan={'verifier':'mock'}))
results['installer_gate']={'empty_callback_accepted':True,'registration_present':'registration' in fake_receipt,
                           'verifier_field_references':sum(isinstance(k,ast.Constant) and k.value=='verifier' for k in ast.walk(tree))}
# Check the supplied verifier separately with a fake file system and synthetic PID.
needed=['iald_web_server.py','iald_pilot.py','.iald_runtime/pilot/owner.json','iald_auto_router.py',
        'iald_pilot_wire.py','iald_task_verification.py','iald_science_snapshot.py']
class MockRoot:
    def __truediv__(self,name):return self
    def glob(self,pattern):return [self]
    def stat(self):return NS(st_mtime=1000)
    def read_bytes(self):return json.dumps(state).encode()
    def __str__(self):return 'synthetic'
state={'schema':'iald-pilot-live-1','pid':23,'pins':{n:'test' for n in needed},
       'routes':{'/api/iald/pilot':'GET','/api/iald/pilot/pins':'POST'}}
fixture={'rows':[dict(key=n,after='test') for n in needed]}
with patch.dict(sys.modules,{'psutil':NS(Process=lambda pid:NS(create_time=lambda:999))}):
    receipt={'new_web_pid':23}
    liveproof.check_root(MockRoot(),receipt,fixture)
    assert receipt['registration']['pid']==23
    state['routes'].pop('/api/iald/pilot')
    try:liveproof.check_root(MockRoot(),{'new_web_pid':23},fixture)
    except RuntimeError:pass
    else:raise AssertionError('missing route')
results['provided_verifier']={'good_registration':True,'missing_route_denied':True}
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
