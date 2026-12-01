"""Independent final-path comparison against the fully replayed staging snapshot."""
import json, hashlib, sys
from pathlib import Path
import release_v416 as m
REVIEWER="codex-app-bancada-v416-01a094df"
Q=m.W.parent/'scientific_memory_sync_20261201_v416'
def read(p): return json.loads(Path(p).read_bytes())
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
plan=read(Q/'PROMOTION_PLAN.json')
prior=read(m.W/'review/QUEUE_RECONSTRUCTION.json')
assert sha(Q/'PROMOTION_PLAN.json')==prior['promotion_plan_sha256']
target=Path(plan['destination']).resolve(strict=True)
allowed=Path(r'C:\IALD\Central de Patentes\Chatgpt\IALD_ORQUESTRACAO_20260923\state\canonical_memory\releases').resolve()
assert target.parent==allowed and target.name==prior['epoch']
assert len(plan['files'])==16
for row in plan['files']:
    path=Path(row['destination']).resolve(strict=True)
    assert path.is_relative_to(target)
    assert sha(path)==row['planned_sha256'],str(path)
manifest=read(target/'manifest.json')
assert manifest==read(Q/'MANIFEST_FINAL_CANDIDATE.json')
assert sha(target/'manifest.json')==prior['final_manifest_candidate_sha256']
assert sha(target/'index.sqlite3')==prior['index_sha256']
for doc in manifest['documents']:
    assert sha(doc['path'])==doc['sha256'],doc['name']
v=read(Q/'VERIFY_FINAL_PATHS.json')
assert v['status']=='PASS' and v['generation']==prior['generation']
assert v['chunks']==prior['chunks_verified']
assert sha(plan['active']['path'])==plan['active']['sha256']
assert read(plan['active']['path'])['release']=='v415'
receipt={'status':'PASS','reviewer':REVIEWER,'generation':prior['generation'],'epoch':prior['epoch'],'manifest_sha256':sha(target/'manifest.json'),'files':16,'documents':13,'chunks':prior['chunks_verified'],'index_identical_to_independent_full_reconstruction':True,'expected_active_sha256':sha(plan['active']['path']),'verification':m.ev(Q/'VERIFY_FINAL_PATHS.json')}
m.save(m.W/'review/QUEUE_FINAL_PATHS.json',receipt)
sys.path.insert(0,str(Q));import session_ops as s
p=s.call('project')
r=s.call('accept',actor={'id':REVIEWER,'kind':'agent'},expected_revision=p['receipt']['revision'],projection_sha256=p['projection_sha256'],event_id='v416-promotion-independent-accept',task_id='promotion',review_evidence=[m.ev(m.W/'review/QUEUE_FINAL_PATHS.json')],note='Destinos definitivos conferidos byte a byte contra staging reconstruído integralmente; ACTIVE anterior intacto. Autoriza próxima etapa apenas com aceite humano registrado e CAS.')
m.save(Q/'PROMOTION_INDEPENDENT_ACCEPT.json',r)
print(json.dumps(receipt))
