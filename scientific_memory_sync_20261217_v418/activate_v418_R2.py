"""One reviewed activation via existing API. No rebuild, provider or restart."""
import json,hashlib,sys,os
from pathlib import Path
assert __debug__ and sys.flags.isolated and sys.dont_write_bytecode
sys.path.insert(0,str(Path(__file__).resolve().parent))
from session_ops import W,ACTOR,call,save
sys.dont_write_bytecode=True
def read(p):return json.loads(Path(p).read_bytes())
def pin(p):
    p=Path(p)
    with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    return {'path':str(p),'bytes':p.stat().st_size,'sha256':h}
def exact(p,h):assert pin(p)['sha256']==h,str(p)
plan=read(W/'PROMOTION_PLAN.json');target=Path(plan['destination']);active=Path(plan['active']['path'])
assert not (W/'ACTIVATION_INTENT.json').exists() and not (W/'ACTIVATION.json').exists()
qa='01a27361-9e0c-7d30-8c40-071689910182'
p=call('project')
staging=next(t for t in p['projection']['settled'] if t['id']=='staging')
promotion=next(t for t in p['projection']['settled'] if t['id']=='promotion')
assert staging==read(W/'STAGING_INDEPENDENT_ACCEPT.json')['task'] and staging['status']=='satisfied'
assert staging['reviewed_by']=='01a275f8-3ad0-7bd2-9814-0469fc75d0ad' and promotion['reviewed_by']==qa and promotion['status']=='satisfied'
assert promotion['evidence']==read(W/'PROMOTION_SUBMISSION.json')['task']['evidence']
assert promotion['submitted_by']==ACTOR['id'] and not any(t['status']!='open' for t in p['projection']['active'])
for task in [staging,promotion]:
    for item in task['evidence']+task['review_evidence']:exact(item['path'],item['sha256'])
for item in read(W/'ORIGIN.json')['source']+read(W/'TOOLS.json')['pins']:exact(item['path'],item['sha256'])
v=read(W/'VERIFY_FINAL_PATHS.json')
assert v['status']=='PASS' and v['preservation']['all_existing_hashes_equal'] and not v['activation_executed']
assert v['destination']==str(target) and v['generation']==plan['generation'] and plan['epoch']=='v418_'+plan['generation'][:16]
assert len(plan['files'])==len(v['files'])==16 and all(Path(f['destination']).resolve()==target/f['relative_path'] and Path(f['destination']).resolve().is_relative_to(target) for f in plan['files'])
assert pin(v['final_preparation']['path'])==v['final_preparation']
import subprocess
repo=Path('C:/IALD/Artigo/the_boundary')
for name in ['HEAD','refs/remotes/origin/main']:
    commit=subprocess.check_output(['git','--no-optional-locks','-C',str(repo),'rev-parse',name]).decode().strip()
    assert commit==plan['publication_baseline']
for f in plan['public_sources']:
    raw=subprocess.check_output(['git','--no-optional-locks','-C',str(repo),'show',commit+':'+f['path']])
    assert hashlib.sha256(raw).hexdigest()==f['sha256']
del raw
accept={'task':promotion,'receipt':p['receipt']}

review_evidence=accept['task']['review_evidence']
assert len(review_evidence)==1
review_path=Path(review_evidence[0]['path'])
exact(review_path,review_evidence[0]['sha256'])
review=read(review_path)
approval_path=W/'PROMOTION_ORDER.txt'
assert approval_path.read_bytes()
assert not review.get('blocking') and review['reviewer']==qa and review['status']=='PASS'
assert review['generation']==plan['generation'] and review['expected_active_sha256']==plan['active']['sha256']
assert review['manifest_sha256']==pin(target/'manifest.json')['sha256']==pin(W/'MANIFEST_FINAL_CANDIDATE.json')['sha256']
assert review['verification']['sha256']==pin(W/'VERIFY_FINAL_PATHS.json')['sha256']
exact(active,plan['active']['sha256'])
assert read(active)==read(W/'REVIEW_R1.json')['active']
accepted=read(W/'PROMOTION_INDEPENDENT_ACCEPT.json')
assert accepted['receipt']==read(W/'PROMOTION_REVISION.json') and 'ready' not in accepted['task']
assert accepted['receipt']['context_id']==p['receipt']['context_id'] and accepted['receipt']['revision']<p['receipt']['revision']
consent=next(t for t in p['projection']['settled'] if t['id']=='activation_authorization')
assert consent['status']=='satisfied' and consent['reviewed_by']==qa and consent['submitted_by']==ACTOR['id']
assert consent['evidence']==read(W/'AUTHORIZATION_SUBMISSION.json')['task']['evidence']
for item in consent['evidence']+consent['review_evidence']:exact(item['path'],item['sha256'])
assert any(e['path']==str(Path(__file__).resolve()) for e in consent['evidence'])
assert len(consent['review_evidence'])==1
permit=read(consent['review_evidence'][0]['path'])
assert permit['reviewer']==qa and permit['status']=='PASS' and not permit.get('blocking')
assert permit['authorize_activation'] is True and permit['epoch']==plan['epoch'] and permit['generation']==plan['generation']
assert permit['expected_active_sha256']==plan['active']['sha256'] and permit['manifest_sha256']==review['manifest_sha256']
assert permit['activator_sha256']==pin(__file__)['sha256'] and permit['plan_sha256']==pin(W/'PROMOTION_PLAN.json')['sha256']
assert permit['verifier_sha256']==pin(W/'check_activated_v418.py')['sha256']
assert all(e['sha256']==pin(e['path'])['sha256'] for e in read(W/'PROCEDURE_PINS_R2.json')['current'])
assert all(t['id']=='activation' for t in p['projection']['active']) and len(p['projection']['active'])==1
save('ACTIVATION_AUTHORIZATION_ACCEPT.json',{'receipt':p['receipt'],'task':consent})
assert dict(accepted['task'],ready=False)==promotion
sources={'order':pin(approval_path),'review':pin(review_path),'accept':pin(W/'PROMOTION_INDEPENDENT_ACCEPT.json'),'plan':pin(W/'PROMOTION_PLAN.json'),'verification':pin(W/'VERIFY_FINAL_PATHS.json')}
sources.update(qa_preapproval=pin(W/'ACTIVATION_AUTHORIZATION_ACCEPT.json'),activator=pin(__file__),verifier=pin(W/'check_activated_v418.py'))
if not (W/'ACTIVATION_SOURCES.json').exists():save('ACTIVATION_SOURCES.json',sources)
assert read(W/'ACTIVATION_SOURCES.json')==sources
assert accept['task']['status']=='satisfied' and accept['task']['reviewed_by']==review['reviewer']
assert review['epoch']==plan['epoch'] and plan['release']=='v418'
assert review['status']=='PASS' and review['reviewer']!=ACTOR['id']
exact(W/'VERIFY_FINAL_PATHS.json',review['verification']['sha256'])
assert review['generation']==plan['generation'] and review['expected_active_sha256']==plan['active']['sha256']
exact(target/'manifest.json',review['manifest_sha256'])
exact(active,plan['active']['sha256'])
assert review['expected_active_sha256']==plan['active']['sha256']==read(W/'VERIFY_FINAL_PATHS.json')['preservation']['active']['sha256']
assert not (W/'ACTIVATION_INTENT.json').exists(),'Existing intent requires reconciliation, not another activation'
p=call('project');promotion=next(t for t in p['projection']['settled'] if t['id']=='promotion')
assert promotion['status']=='satisfied' and promotion['reviewed_by']==review['reviewer']
assert any(e['path']==str(review_path) and e['sha256']==pin(review_path)['sha256'] for e in promotion['review_evidence'])
r=call('claim',actor=ACTOR,expected_revision=p['receipt']['revision'],projection_sha256=p['projection_sha256'],event_id='v418-activation-claim',task_id='activation',lease_seconds=14400);save('ACTIVATION_CLAIM.json',r)
p=call('project');t=next(t for t in p['projection']['active'] if t['id']=='activation')
save('ACTIVATION_PREFLIGHT.json',call('check',actor=ACTOR,expected_revision=p['receipt']['revision'],projection_sha256=p['projection_sha256'],task_id='activation',lease_id=t['lease']['id']))
def guard(event,args):
    if event in {'subprocess.Popen','os.system','os.startfile','socket.connect','socket.bind','socket.getaddrinfo'}:raise PermissionError(event)
    if event=='exec' and Path(args[0].co_filename).name.casefold()=='um.py':raise PermissionError('Scientific execution forbidden')
    if event=='sqlite3.connect' and '?mode=ro' not in str(args[0]):raise PermissionError('Read-only SQLite required')
    paths=[]
    if event=='open' and not isinstance(args[0],int) and args[2]&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):paths=[args[0]]
    elif event in {'os.mkdir','os.remove','os.rmdir','os.chmod','os.utime'}:paths=[args[0]]
    elif event in {'os.rename','os.link','os.symlink'}:paths=args[:2]
    for path in paths:
        q=Path(path).resolve()
        pointer_file=q.parent==active.parent and (q.name==active.name or q.name==active.name+'.worker.lock' or q.name.startswith(active.name+'.bak_') or q.name.startswith(active.name+'.tmp_'))
        if not(q.is_relative_to(W) or pointer_file or event=='os.mkdir' and q==active.parent):raise PermissionError('Write outside activation scope: '+str(q))
sys.addaudithook(guard)
sys.path.insert(0,str(W.parent/'scientific_memory_sync_20261013'))
import scientific_memory_sync as helper
cm=helper.cm
assert target.resolve()==cm.RELEASES/plan['epoch'] and active==cm.ACTIVE
sync=helper.ScientificMemorySync(work=W/'promotion',member=ACTOR['id'])
prep=read(sync.report_path(plan['epoch']))
exact(cm.__file__,prep['module_pin']['sha256'])
assert read(W/'ACTIVATION_PREFLIGHT.json')['ready']
helper.require_claim('F0.3.MEMORIA_CIENTIFICA_SYNC',ACTOR['id'])
sync.source_stable(prep)
assert sync.check()['sealed_generation']==plan['generation']
for f in plan['files']:exact(f['destination'],f['planned_sha256'])
state=active.parent.parent
releases=[d for d in cm.RELEASES.iterdir() if d.is_dir() and d!=target]
assert len(releases)==read(W/'PRESERVATION.json')['previous_releases']
old_files=[f for d in releases for f in d.rglob('*') if f.is_file()]
requests=list((state/'session_requests').glob('*.json'))
storage=[state/(name+s) for name in ('tasks.sqlite3','iald_orchestrator.sqlite3') for s in ('','-wal','-journal') if (state/(name+s)).is_file()]
save('ACTIVATION_BASELINE.json',{'previous_releases':[str(d) for d in releases],'release_files':[pin(f) for f in old_files],'request_files':[pin(f) for f in requests],'queue_storage':[pin(f) for f in storage],'active':pin(active),'backups_before':[str(f) for f in active.parent.glob(active.name+'.bak_*')]})
original=read(W/'FINAL_PATHS_BASELINE.json')['inventory']
for file in [*requests,*storage,*old_files,active]:exact(file,original[str(file)])
assert len(original)==sum(1 for f in cm.ACTIVE.parent.rglob('*') if f.is_file() and not f.is_relative_to(target))+len(requests)+len(storage)
assert {str(f) for f in requests+storage}=={path for path in original if not Path(path).is_relative_to(active.parent)}
assert {str(f) for f in target.rglob('*') if f.is_file()}=={f['destination'] for f in plan['files']}
for f in v['files']:assert pin(f['path'])==f
assert sync.check()['active_pin']==plan['active']
save('ACTIVATION_INTENT.json',{'at':helper.utc_now(),'plan':pin(W/'PROMOTION_PLAN.json'),'approval':pin(approval_path),'go':pin(approval_path),'review':pin(review_path),'expected_active_sha256':plan['active']['sha256'],'generation':plan['generation'],'sources':pin(W/'ACTIVATION_SOURCES.json'),'api':'canonical_memory.activate_release','no_automatic_retry':True})
helper.require_claim('F0.3.MEMORIA_CIENTIFICA_SYNC',ACTOR['id'])
assert sync.check()['sealed_epoch']==plan['epoch']
exact(active,plan['active']['sha256'])
exact(review_path,review_evidence[0]['sha256'])
assert pin(W/'PROMOTION_PLAN.json')==sources['plan'] and pin(W/'PROMOTION_ORDER.txt')==sources['order']
for item in consent['evidence']+consent['review_evidence']:exact(item['path'],item['sha256'])
pointer=cm.activate_release(target,unit='F0.3.MEMORIA_CIENTIFICA_SYNC',member=ACTOR['id'],expected_active_sha256=plan['active']['sha256'])
assert pointer['generation']==plan['generation'] and pointer['manifest_sha256']==review['manifest_sha256']
assert pointer==read(active) and pointer['release']=='v418'
save('ACTIVATION.json',{'status':'ACTIVATED_BY_EXISTING_API','at':helper.utc_now(),'pid':os.getpid(),'pointer':pointer,'active':pin(active),'baseline':plan['active'],'intent':pin(W/'ACTIVATION_INTENT.json'),'provider_calls':0,'source_execution':False})
print(json.dumps({'status':'ACTIVATED_BY_EXISTING_API','generation':pointer['generation'],'active':pin(active)},ensure_ascii=False))
