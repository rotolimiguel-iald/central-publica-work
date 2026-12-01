"""Independent pointer and immutable-generation acceptance, after final-path review."""
import json,sys,hashlib
from pathlib import Path
import mission as m
Q=m.W.parent/'scientific_memory_sync_20261126_v415'
def read(p):return json.loads(Path(p).read_bytes())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
prior=read(m.W/'review/QUEUE_FINAL_PATHS.json')
a=read(Q/'ACTIVATION.json');d=read(Q/'DELIVERY_TECHNICAL_R1.json');f=read(Q/'FINAL_CHECK.json')
assert a['status']=='ACTIVATED_BY_EXISTING_API'
assert f['status']=='CURRENT' and f['active']==a['pointer']
assert f['sealed_generation']==prior['generation']==a['pointer']['generation']
assert a['pointer']['manifest_sha256']==prior['manifest_sha256']
assert sha(a['active']['path'])==a['active']['sha256']
assert read(a['active']['path'])==a['pointer']
assert a['baseline']['sha256']==prior['expected_active_sha256']
target=Path(read(Q/'PROMOTION_PLAN.json')['destination'])
assert sha(target/'manifest.json')==prior['manifest_sha256']
assert sha(target/'index.sqlite3')==read(m.W/'review/QUEUE_RECONSTRUCTION.json')['index_sha256']
out={'status':'PASS','reviewer':m.ACTOR,'generation':prior['generation'],'active':m.evidence(Path(a['active']['path'])),'activation':m.evidence(Q/'ACTIVATION.json'),'final_check':m.evidence(Q/'FINAL_CHECK.json'),'delivery':m.evidence(Q/'DELIVERY_TECHNICAL_R1.json'),'scope':'Independent final ACTIVE and immutable pins, with prior complete chunk replay and final-path review; no provider or science execution.'}
m.write_new(m.W/'review/QUEUE_ACTIVE.json',out)
sys.path.insert(0,str(Q));import session_ops as s
p=s.call('project')
r=s.call('accept',actor={'id':m.ACTOR,'kind':'agent'},task_id='activation',expected_revision=p['receipt']['revision'],projection_sha256=p['projection_sha256'],event_id='v415-queue-activation-independent-accept',review_evidence=[m.evidence(m.W/'review/QUEUE_ACTIVE.json')],note='CURRENT e ACTIVE conferidos; snapshot final igual ao revisado, recepção em processo novo documentada.')
m.write_new(Q/'ACTIVATION_INDEPENDENT_ACCEPT.json',r)
print(json.dumps({'status':'PASS','revision':r['receipt']['revision'],'generation':prior['generation']}))
