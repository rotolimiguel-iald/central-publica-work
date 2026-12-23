"""New-process read-only production check and receipt creation."""
import os,sys,json,hashlib
from pathlib import Path
assert __debug__ and sys.flags.isolated and sys.dont_write_bytecode
sys.path.insert(0,str(Path(__file__).resolve().parent))
from session_ops import W,ACTOR,save
sys.dont_write_bytecode=True
def read(p):return json.loads(Path(p).read_bytes())
def pin(p):
    p=Path(p)
    with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    return {'path':str(p),'bytes':p.stat().st_size,'sha256':h}
def guard(event,args):
    if event in {'subprocess.Popen','os.system','os.startfile','socket.connect','socket.bind','socket.getaddrinfo'}:raise PermissionError(event)
    if event=='exec' and Path(args[0].co_filename).name.casefold()=='um.py':raise PermissionError('Scientific execution forbidden')
    if event=='sqlite3.connect' and '?mode=ro' not in str(args[0]):raise PermissionError('Read-only SQLite required')
    paths=[]
    if event=='open' and not isinstance(args[0],int) and args[2]&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):paths=[args[0]]
    elif event in {'os.mkdir','os.remove','os.rmdir','os.chmod','os.utime'}:paths=[args[0]]
    elif event in {'os.rename','os.link','os.symlink'}:paths=args[:2]
    for path in paths:
        if not Path(path).resolve().is_relative_to(W):raise PermissionError('Read-only production check')
sys.addaudithook(guard)
sys.path.insert(0,str(W.parent/'scientific_memory_sync_20261013'))
import scientific_memory_sync as helper
cm=helper.cm;sync=helper.ScientificMemorySync(work=W/'promotion',member=ACTOR['id'])
plan=read(W/'PROMOTION_PLAN.json');target=Path(plan['destination'])
assert read(W/'ACTIVATION.json')['pid']!=os.getpid()
check=sync.check();assert check['status']=='CURRENT' and check['active']['generation']==plan['generation']
assert check['active']==read(W/'ACTIVATION.json')['pointer'] and check['active_pin']==read(W/'ACTIVATION.json')['active']
assert pin(__file__)==read(W/'ACTIVATION_SOURCES.json')['verifier']
assert check['active']['release']=='v418' and check['sealed_epoch']==plan['epoch']
for f in plan['files']:assert pin(f['destination'])['sha256']==f['planned_sha256']
save('FINAL_CHECK.json',dict(check,pid=os.getpid(),process_scope='Fresh Python process after activation; production writes forbidden'))
verified=sync.verify(plan['epoch'])
retrieval={}
for mode in ('standard','maximum','deepseek_maximum'):
    packet=cm.prepare('pedras_v418 estatuto_da_prova_v391 estatuto_reafirmado_v392',mode=mode,max_chars=24000)
    receipt=packet['receipt'];assert receipt['generation']==plan['generation']
    assert receipt['packet_sha256']==hashlib.sha256(packet['prompt'].encode()).hexdigest()
    retrieval[mode]=receipt
save('RECEIVED_GENERATION.json',{'status':'PASS','generation':plan['generation'],'pid':os.getpid(),'new_process':True,'selection':'ACTIVE resolved by default prepare directory','retrieval':retrieval,'full_final_verification':verified,'scope':'Partial passage retrieval; not model inference or a new scientific test.'})
before=read(W/'ACTIVATION_BASELINE.json')
for group in ('release_files','request_files','queue_storage'):
    for item in before[group]:assert pin(item['path'])==item, item['path']
state=cm.ACTIVE.parent.parent
assert set(str(f) for f in (state/'session_requests').glob('*.json'))==set(i['path'] for i in before['request_files'])
assert set(str(p) for p in cm.RELEASES.iterdir() if p.is_dir() and p!=target)==set(before['previous_releases'])
assert {str(f) for d in before['previous_releases'] for f in Path(d).rglob('*') if f.is_file()}=={i['path'] for i in before['release_files']}
new_backups=[p for p in cm.ACTIVE.parent.glob(cm.ACTIVE.name+'.bak_*') if str(p) not in before['backups_before']]
assert any(pin(p)['sha256']==plan['active']['sha256'] for p in new_backups),'No byte-exact prior ACTIVE backup'
preservation={'status':'PASS','previous_releases_preserved':len(before['previous_releases']),'previous_release_files_unchanged':len(before['release_files']),'request_files_unchanged':len(before['request_files']),'queue_storage_files_unchanged':len(before['queue_storage']),'new_active_backups':[pin(f) for f in new_backups],'old_generation_references_preserved':True}
assert pin(cm.ACTIVE)==check['active_pin']
assert verified['documents']==13 and verified['chunks']==read(W/'REVIEW_R1.json')['chunks_verified']
assert all(pin(item['path'])['sha256']==item['sha256'] for item in read(W/'ORIGIN.json')['source']+read(W/'TOOLS.json')['pins'])
preservation['all_retained_manifest_and_file_hashes_equal']=True
save('PRESERVATION_FINAL.json',preservation)
names=['ACTIVATION.json','ACTIVATION_INTENT.json','FINAL_CHECK.json','VERIFY_FINAL_PATHS.json','RECEIVED_GENERATION.json','PRESERVATION_FINAL.json','PROMOTION_INDEPENDENT_ACCEPT.json','PROMOTION_PLAN.json','PROMOTION_ORDER.txt','ACTIVATION_SOURCES.json']
delivery={'release':'v418','status':'ACTIVATED_VERIFIED_CURRENT_RECEIVED_GENERATION_CONFIRMED_NEW_PROCESS','epoch':plan['epoch'],'generation':plan['generation'],'manifest':pin(target/'manifest.json'),'active_pointer':pin(cm.ACTIVE),'documents':verified['documents'],'chunks':verified['chunks'],'previous_releases_preserved':preservation['previous_releases_preserved'],'previous_manifests_unchanged':True,'provider_calls':0,'source_execution':False,'reference':str(W/'SESSION_REFERENCE.json'),'actor':ACTOR,'independent_activation_accept':'PENDING_QA','receipts':{n:pin(W/n) for n in names},'final_preparation':pin(sync.report_path(plan['epoch'])),'scope':'Only scientific queue activation; no app/restart/store distribution or science/gate change.'}
save('DELIVERY_TECHNICAL_R1.json',delivery)
print(json.dumps({'status':delivery['status'],'previous_releases':preservation['previous_releases_preserved'],'requests':preservation['request_files_unchanged'],'delivery':pin(W/'DELIVERY_TECHNICAL_R1.json')},ensure_ascii=False))
