"""One reviewed activation via existing API. No rebuild, provider or restart."""
import json,hashlib,sys,os
from pathlib import Path
from session_ops import W,ACTOR,call,save
sys.dont_write_bytecode=True
def read(p):return json.loads(Path(p).read_bytes())
def pin(p):
    p=Path(p)
    with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    return {'path':str(p),'bytes':p.stat().st_size,'sha256':h}
def exact(p,h):assert pin(p)['sha256']==h,str(p)
plan=read(W/'PROMOTION_PLAN.json');target=Path(plan['destination']);active=Path(plan['active']['path'])
review_path=W.parent/'iald_v416_20261201'/'review'/'QUEUE_FINAL_PATHS.json'
review=read(review_path)
approval_path=W/'ACTIVATION_GO.txt'
approval=approval_path.read_text(encoding='utf-8')
sources=read(W/'ACTIVATION_SOURCES.json')
for source in sources.values(): exact(source['path'],source['sha256'])
assert approval == 'Segundo aceite de promotion gravado em PROMOTION_INDEPENDENT_ACCEPT.json, destinos e pinos conferidos. Prossiga com a ativação via CAS do ponteiro da fila e a verificação em processo novo, mantendo as salvaguardas indicadas, e submeta o requisito final. Não ativar o app.'
accept=read(W/'PROMOTION_INDEPENDENT_ACCEPT.json')
assert accept['task']['status']=='satisfied' and accept['task']['reviewed_by']==review['reviewer']
assert review['epoch']==plan['epoch'] and plan['release']=='v416'
assert review['status']=='PASS' and review['reviewer']!=ACTOR['id']
exact(W/'VERIFY_FINAL_PATHS.json',review['verification']['sha256'])
assert review['generation']==plan['generation'] and review['expected_active_sha256']==plan['active']['sha256']
exact(target/'manifest.json',review['manifest_sha256'])
exact(active,plan['active']['sha256'])
assert plan['activation_api']['expected_active_sha256']==plan['active']['sha256']
assert not (W/'ACTIVATION_INTENT.json').exists(),'Existing intent requires reconciliation, not another activation'
p=call('project');promotion=next(t for t in p['projection']['settled'] if t['id']=='promotion')
assert promotion['status']=='satisfied' and promotion['reviewed_by']==review['reviewer']
assert any(e['path']==str(review_path) and e['sha256']==pin(review_path)['sha256'] for e in promotion['review_evidence'])
r=call('claim',actor=ACTOR,expected_revision=p['receipt']['revision'],projection_sha256=p['projection_sha256'],event_id='v416-activation-claim',task_id='activation',lease_seconds=14400);save('ACTIVATION_CLAIM.json',r)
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
save('ACTIVATION_INTENT.json',{'at':helper.utc_now(),'plan':pin(W/'PROMOTION_PLAN.json'),'approval':pin(approval_path),'go':pin(W/'ACTIVATION_GO.txt'),'review':pin(review_path),'expected_active_sha256':plan['active']['sha256'],'generation':plan['generation'],'sources':pin(W/'ACTIVATION_SOURCES.json'),'api':'canonical_memory.activate_release','no_automatic_retry':True})
helper.require_claim('F0.3.MEMORIA_CIENTIFICA_SYNC',ACTOR['id'])
assert sync.check()['sealed_epoch']==plan['epoch']
pointer=cm.activate_release(target,unit='F0.3.MEMORIA_CIENTIFICA_SYNC',member=ACTOR['id'],expected_active_sha256=plan['active']['sha256'])
assert pointer['generation']==plan['generation'] and pointer['manifest_sha256']==review['manifest_sha256']
assert pointer==read(active) and pointer['release']=='v416'
save('ACTIVATION.json',{'status':'ACTIVATED_BY_EXISTING_API','at':helper.utc_now(),'pid':os.getpid(),'pointer':pointer,'active':pin(active),'baseline':plan['active'],'intent':pin(W/'ACTIVATION_INTENT.json'),'provider_calls':0,'source_execution':False})
print(json.dumps({'status':'ACTIVATED_BY_EXISTING_API','generation':pointer['generation'],'active':pin(active)},ensure_ascii=False))
