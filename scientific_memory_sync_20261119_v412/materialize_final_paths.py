"""Materialize reviewed v412 release, verify final paths, NEVER activate."""
import copy,hashlib,json,os,sys
from pathlib import Path
from session_ops import W,ACTOR,call,save
sys.dont_write_bytecode=True
def read(p):return json.loads(Path(p).read_bytes())
def pin(p):
    p=Path(p)
    with p.open('rb') as f: h=hashlib.file_digest(f,'sha256').hexdigest()
    return {'path':str(p),'bytes':p.stat().st_size,'sha256':h}
def exact(p,expected):
    if pin(p)['sha256']!=expected:raise ValueError('Pin differs: '+str(p))
plan=read(W/'PROMOTION_PLAN.json');target=Path(plan['destination']).resolve();active=Path(plan['active']['path'])
approval=W.parent/'iald_v412_20261119'/'BENCH_AND_QUEUE_OPERATOR_APPROVAL.json'
a=read(approval)
assert a['source']=='current_user_reply' and a['queue']['answer']=='Autorizo a memória da fila v412'
assert r'ativá-la como memória comum da fila' in a['queue']['question']
review=W.parent/'iald_v412_20261119'/'review'/'QUEUE_RECONSTRUCTION.json';r=read(review)
assert r['status']=='PASS' and r['reviewer']!=ACTOR['id']
exact(W/'PROMOTION_PLAN.json',r['promotion_plan_sha256'])
exact(W/'MANIFEST_FINAL_CANDIDATE.json',r['final_manifest_candidate_sha256'])
p=call('project');staging=next(t for t in p['projection']['settled'] if t['id']=='staging')
assert staging['status']=='satisfied' and staging['reviewed_by']==r['reviewer']
assert any(e['path']==str(review) and e['sha256']==pin(review)['sha256'] for e in staging['review_evidence'])
task=next(t for t in p['projection']['active'] if t['id']=='promotion')
preflight=call('check',actor=ACTOR,expected_revision=p['receipt']['revision'],projection_sha256=p['projection_sha256'],task_id='promotion',lease_id=task['lease']['id'])
assert preflight['ready']
save('MATERIALIZE_PREFLIGHT.json',preflight)
P=W/'promotion';P.mkdir(exist_ok=True)
def guarded(event,args):
    if event in {'subprocess.Popen','os.system','os.startfile','socket.connect','socket.bind','socket.getaddrinfo'}:raise PermissionError(event)
    if event=='exec' and Path(args[0].co_filename).name.casefold()=='um.py':raise PermissionError('Scientific execution forbidden')
    if event=='sqlite3.connect':
        name=str(args[0]); db=Path.from_uri(name.split('?')[0]) if name.startswith('file:') else Path(name)
        if db.resolve()!=target/'index.sqlite3' or '?mode=ro' not in name:raise PermissionError('Only final read-only index allowed')
    paths=[]
    if event=='open' and not isinstance(args[0],int) and args[2] & (os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):paths=[args[0]]
    elif event in {'os.mkdir','os.remove','os.rmdir','os.chmod','os.utime'}:paths=[args[0]]
    elif event in {'os.rename','os.link','os.symlink'}:paths=args[:2]
    for path in paths:
        q=Path(path).resolve()
        if not(q.is_relative_to(W) or q.is_relative_to(target)):raise PermissionError('Write outside exact inactive release/work: '+str(q))
sys.addaudithook(guarded)
sys.path.insert(0,str(W.parent/'scientific_memory_sync_20261013'))
import scientific_memory_sync as helper
cm=helper.cm
assert target==cm.RELEASES/plan['epoch'] and active==cm.ACTIVE
helper.require_claim('F0.3.MEMORIA_CIENTIFICA_SYNC',ACTOR['id'])
assert not target.exists(), 'Existing final release requires reconciliation, never overwrite'
exact(active,plan['active']['sha256'])
for item in staging['evidence']:
    exact(item['path'],item['sha256'])
prep=read(next(W.glob('PREPARATION_*.json')))
sync=helper.ScientificMemorySync(work=P,member=ACTOR['id'])
exact(cm.__file__,prep['module_pin']['sha256'])
sync.source_stable(prep)
sealed=sync.check();assert sealed['sealed_generation']==plan['generation'] and sealed['active_pin']==plan['active']
assert len(plan['files'])==16 and len({f['destination'] for f in plan['files']})==16
for f in plan['files']:
    assert Path(f['destination']).resolve()==target/f['relative_path']
    assert Path(f['destination']).resolve().is_relative_to(target)
    exact(f['path'],f['sha256'])
def inventory():
    state=active.parent.parent
    paths=[f for f in active.parent.rglob('*') if f.is_file() and not f.resolve().is_relative_to(target)]
    paths+=list((state/'session_requests').glob('*.json'))
    for name in ('tasks.sqlite3','iald_orchestrator.sqlite3'):
        paths += [state/(name+s) for s in ('','-wal','-journal') if (state/(name+s)).is_file()]
    return {str(f):pin(f)['sha256'] for f in sorted(paths)}
before=inventory()
save('FINAL_PATHS_BASELINE.json',{'at':helper.utc_now(),'approval':pin(approval),'review':pin(review),'plan':pin(W/'PROMOTION_PLAN.json'),'active':pin(active),'inventory':before})
save('MATERIALIZATION_INTENT.json',{'at':helper.utc_now(),'destination':str(target),'generation':plan['generation'],'files':plan['files'],'active_writes_permitted':False,'activation_go':'PENDING_PARENT_FINAL_PATH_REVIEW'})
target.mkdir()
final_manifest=read(W/'MANIFEST_FINAL_CANDIDATE.json')
mtimes={d['name']:d['mtime_ns'] for d in final_manifest['documents']}
for f in plan['files']:
    src=W/'MANIFEST_FINAL_CANDIDATE.json' if f['relative_path']=='manifest.json' else Path(f['path'])
    raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()==f['planned_sha256']
    dst=Path(f['destination']);dst.parent.mkdir(parents=True,exist_ok=True)
    tmp=dst.with_name(dst.name+'.materialize_tmp')
    with tmp.open('xb') as stream:stream.write(raw);stream.flush();os.fsync(stream.fileno())
    exact(tmp,f['planned_sha256']);os.rename(tmp,dst)
    if dst.name in mtimes:os.utime(dst,ns=(mtimes[dst.name],mtimes[dst.name]))
    exact(dst,f['planned_sha256'])
report=copy.deepcopy(prep)
report.update(status='MATERIALIZED_INACTIVE_PENDING_FINAL_REVIEW',at=helper.utc_now(),target=str(target),manifest=pin(target/'manifest.json'),baseline_active_pin=plan['active'],staging_preparation=pin(next(W.glob('PREPARATION_*.json'))),promotion_plan=pin(W/'PROMOTION_PLAN.json'),approval=pin(approval))
helper.save_json(sync.report_path(plan['epoch']),report,expected_old=None)
verified=sync.verify(plan['epoch'])
assert verified['documents']==13 and verified['chunks']==r['chunks_verified']
assert len(list(target.rglob('*.*')))==16
after=inventory()
assert before==after, 'Existing production/queue storage changed; reconcile before handoff'
exact(active,plan['active']['sha256'])
for f in plan['files']:exact(f['destination'],f['planned_sha256'])
receipt=dict(verified,status='PASS',state='FINAL_PATHS_VERIFIED_INACTIVE',builder=ACTOR,reference=str(W/'SESSION_REFERENCE.json'),destination=str(target),files=[pin(f['destination']) for f in plan['files']],final_preparation=pin(sync.report_path(plan['epoch'])),approval=pin(approval),staging_review=pin(review),preservation={'existing_files':len(before),'all_existing_hashes_equal':True,'active':pin(active),'active_release':read(active)['release']},activation_executed=False,activation_go='PENDING_PARENT_FINAL_PATH_REVIEW',independent_final_review='PENDING',scope='Documental; sem um.py/Lean/provedor/reinício; ACTIVE write blocked by audit guard.')
save('VERIFY_FINAL_PATHS.json',receipt)
print(json.dumps({'status':receipt['state'],'files':len(receipt['files']),'documents':verified['documents'],'chunks':verified['chunks'],'active_release':read(active)['release'],'receipt':pin(W/'VERIFY_FINAL_PATHS.json')},ensure_ascii=False))
