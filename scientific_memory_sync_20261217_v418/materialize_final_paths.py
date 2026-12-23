"""Materialize reviewed v418 release, verify final paths, NEVER activate."""
import copy,hashlib,json,os,sys,re,shutil,sqlite3
from contextlib import closing
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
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
import subprocess
if not __debug__:
    raise RuntimeError("Execute sem -O")
repo=Path("C:/IALD/Artigo/the_boundary")
def git(*args):
    return subprocess.check_output(["git","--no-optional-locks","-C",str(repo),*args])
commit=git("rev-parse","refs/remotes/origin/main").decode().strip()
for row in plan["public_sources"]:
    if hashlib.sha256(git("show",commit+":"+row["path"])).hexdigest()!=row["sha256"]:
        raise ValueError("Publicação divergente: "+row["name"])
approval=W/"PROMOTION_ORDER.txt"
if not approval.is_file() or not approval.stat().st_size:
    raise ValueError("Falta a ordem de promoção da equipe")
provenance={"public_commit_local_ref":commit,"promotion_order":pin(approval)}
accept=read(W/'STAGING_INDEPENDENT_ACCEPT.json')
review=Path(accept['task']['review_evidence'][0]['path'])
exact(review,accept['task']['review_evidence'][0]['sha256'])
r=read(review)
assert r['generation']==plan['generation'] and r['epoch']==plan['epoch']
assert r['complete_documents']==13 and plan['release']=='v418'
assert r['status']=='PASS' and r['reviewer']!=ACTOR['id']
exact(W/'PROMOTION_PLAN.json','3d2819a3ae66af62cf42e9ab317ccf200e4f01677da294b1fb06a2e5b45bbf2c')
assert commit==plan['publication_baseline']==git('rev-parse','HEAD').decode().strip()
for e in read(W/'TOOLS.json')['pins']+read(W/'ORIGIN.json')['source']:exact(e['path'],e['sha256'])
exact(W/'MANIFEST_FINAL_CANDIDATE.json','93fe4900a163569ac10e1dc75d6f530b79e3fe011279fd626236d688f026baf6')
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
def check_release_order():
    for folder in cm.RELEASES.iterdir():
        match=re.fullmatch(r'v(\d+)_[0-9a-f]+', folder.name)
        if match and int(match[1])>=418:
            raise ValueError('Release igual ou posterior encontrada; reconciliar: '+folder.name)
check_release_order()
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
original=read(W/'BASELINE_PRODUCTION.json')['inventory']
for rel,h in original['canonical_files'].items(): assert before[str(active.parent/rel)]==h
assert len(before)==len(original['canonical_files'])+len(original['queue_storage_bytes'])
for rel,h in original['queue_storage_bytes'].items():assert before[str(active.parent.parent/rel)]==h
save('FINAL_PATHS_BASELINE.json',{'at':helper.utc_now(),'approval':pin(approval),'review':pin(review),'plan':pin(W/'PROMOTION_PLAN.json'),'active':pin(active),'inventory':before})
save('MATERIALIZATION_INTENT.json',{'at':helper.utc_now(),'destination':str(target),'generation':plan['generation'],'files':plan['files'],'active_writes_permitted':False,'activation_go':'PENDING_PARENT_FINAL_PATH_REVIEW'})
final_manifest=read(W/'MANIFEST_FINAL_CANDIDATE.json')
incoming=P/'materializing'
incoming.mkdir(exist_ok=False)
mtimes={d['name']:d['mtime_ns'] for d in final_manifest['documents']}
for entry in plan['files']:
    src=W/'MANIFEST_FINAL_CANDIDATE.json' if entry['relative_path']=='manifest.json' else Path(entry['path'])
    dst=incoming/entry['relative_path']
    assert dst.resolve().is_relative_to(incoming.resolve())
    dst.parent.mkdir(parents=True,exist_ok=True)
    with src.open('rb') as stream, dst.open('xb') as out:
        shutil.copyfileobj(stream,out)
        out.flush()
        os.fsync(out.fileno())
    if dst.name in mtimes: os.utime(dst, ns=(mtimes[dst.name],mtimes[dst.name]))
    exact(dst,entry['planned_sha256'])
helper.require_claim('F0.3.MEMORIA_CIENTIFICA_SYNC',ACTOR['id'])
sync.source_stable(prep)
check_release_order()
exact(active,plan['active']['sha256'])
os.rename(incoming,target)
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
index_uri=(target/'index.sqlite3').as_uri()+'?mode=ro'
with closing(sqlite3.connect(index_uri,uri=True)) as db:
    counts={}
    expected=r['published_identifiers_passages']
    assert set(expected)=={'pedras_v418','estatuto_da_prova_v391','estatuto_reafirmado_v392','estatuto_da_prova_ressalva_v392'}
    for name in sorted(expected):
        counts[name]=dict(db.execute('SELECT document, COUNT(*) FROM passages WHERE passages MATCH ? GROUP BY document', ('"'+name+'"',)))
    assert counts==expected
assert set(verified['retrieval'])=={'standard','maximum','deepseek_maximum'}
receipt.update(published_identifiers_passages=counts,authorization_sources=provenance,
               staging_accept=pin(W/'STAGING_INDEPENDENT_ACCEPT.json'))
save('VERIFY_FINAL_PATHS.json',receipt)
print(json.dumps({'status':receipt['state'],'files':len(receipt['files']),'documents':verified['documents'],'chunks':verified['chunks'],'active_release':read(active)['release'],'receipt':pin(W/'VERIFY_FINAL_PATHS.json')},ensure_ascii=False))
