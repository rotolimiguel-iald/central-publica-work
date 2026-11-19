"""Assemble the technical receipt from verified artifacts, before final review."""
from pathlib import Path
from datetime import datetime,timezone
import json
import mission as m
W=m.W;Q=W.parent/'scientific_memory_sync_20261113_v411'
read=lambda p:json.loads(Path(p).read_bytes())
v=read(W/'INSTALLED_VERIFICATION.json');live=read(W/'LIVE_BACKEND.json');queue=read(Q/'DELIVERY_TECHNICAL_R1.json')
assert v['status']==live['status']=='PASS'
assert v['identity']['release']==queue['release']=='v411'
assert read(W/'review/QUEUE_ACTIVE.json')['status']=='PASS'
assert read(W/'TORRE_HANDOFF.json')['status']=='PASS'
availability={'web':{'science':'v411','local_and_public_entrypoint':'HTTP200','new_generation_test':False},'ios_internal':{'science_backend':'v411','new_binary_required':False,'store_reinspection':False},'ios_external':{'science_backend':'v411','new_binary_required':False,'store_reinspection':False},'android':{'science_backend':'v411','new_binary_required':False,'new_store_publication':False},'physical_devices_tested':False,'guidance':'Reopen app and start a new conversation for a clean v411 context; admitted turns keep their captured release and earlier conversation text remains historical.'}
m.write_new(W/'AVAILABILITY.json',availability)
m.write_new(W/'RELEASE.json',{'release':'v411','identity':v['identity'],'source':'published and custodied bytes checked','compiled_science_here':False})
files=['OPERATOR_ACTIVATION_APPROVAL.json','PUBLICATION_VERIFIED.json','PACKAGE_READY_R2.json','deployment.json','INSTALLED_VERIFICATION.json','LIVE_BACKEND.json','SHARED_ADMISSION_R2.json','NATIVE_RUNTIME_ADMISSION_R3.json','TORRE_RESULT.json','TORRE_HANDOFF.json','LICOES_v411.md','AVAILABILITY.json','RELEASE.json','review/PARECER_INDEPENDENTE_R2_FINAL.json','review/QUEUE_RECONSTRUCTION.json','review/QUEUE_FINAL_PATHS.json','review/QUEUE_ACTIVE.json']
receipt={'status':'TECHNICALLY_DELIVERED_FINAL_REVIEW_PENDING','timestamp':datetime.now(timezone.utc).isoformat(),'identity':v['identity'],'app':{'installed_files':v['files'],'preserved_runtime_client_files':v['preserved_runtime_and_client_files'],'documents':len(v['documents_recovered']),'indexed_units':v['units'],'snapshot':'Bounded fixed core and immutable complete public corpus; retrieval remains partial by request','new_generation_calls':0},'queue':{'documents':queue['documents'],'chunks':queue['chunks'],'generation':queue['generation'],'previous_releases_preserved':queue['previous_releases_preserved'],'independent_accept':m.evidence(Q/'ACTIVATION_INDEPENDENT_ACCEPT.json')},'preserved':['operational code and client resources','users, wallet and provider permissions (not edited)','earlier scientific releases and pinned requests','scientific originals, kernel and gate'],'limits':['No new generated answer or physical-device test in this data-only delivery.','Native admission R3 is a synthetic kernel-tools fixture, not every conversation/tool profile; R2 used the wrong retrieval budget and is preserved with an erratum.','L1: future builder must preserve mandatory H0DN qualifications and links under independent review.','Tower reports an already separate scheduled-clock item DEFASADO; no scheduled task recreated under Order 013.'],'availability':availability,'receipts':[m.evidence(W/f) for f in files]+[m.evidence(Q/'DELIVERY_TECHNICAL_R1.json')],'reference':str(m.REF)}
m.write_new(W/'DELIVERY.json',receipt)
p=m.project();task=next(x for x in p['projection']['active'] if x['id']=='verify')
submitted=m.act('submit',task_id='verify',lease_id=task['lease']['id'],event_id='v411-final-verification-submitted',evidence=[m.evidence(W/'DELIVERY.json'),m.evidence(W/'INSTALLED_VERIFICATION.json'),m.evidence(W/'LIVE_BACKEND.json'),m.evidence(W/'LICOES_v411.md'),m.evidence(W/'TORRE_RESULT.json'),m.evidence(W/'TORRE_HANDOFF.json')])
m.write_new(W/'VERIFY_SUBMISSION.json',submitted)
print(json.dumps({'status':receipt['status'],'revision':submitted['receipt']['revision']}))
