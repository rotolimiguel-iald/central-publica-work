"""Bind the plan and deliver the checked candidate for independent review."""
from pathlib import Path
from build import WORK, package, out, cfg, evidence, immutable, read, dump, digest
from continuous_update_plan import build_plan
from iald_science_snapshot import ScienceSnapshot
from claude_memory_package import load_package
from claude_profiles import HAIKU, SONNET

baseline=read(WORK/'SOURCE_VERIFICATION.json')['baseline']
assert baseline==evidence(Path(cfg['installed_catalog']))
snap=ScienceSnapshot.capture(package/'release.json')
assert snap.check()==read(WORK/'RECOVERY.json')['identity']==read(WORK/'NATIVE_ADMISSION.json')['identity']==read(WORK/'SHARED_ADMISSION.json')['identity']
native=package/'native'
requests=read(native/'PREFLIGHT.json')['requests']
counts=[]
for name,profile in [('haiku55',HAIKU),('sonnet',SONNET)]:
    folder=native/name
    load_package(folder,science_snapshot=snap,expected_model=profile.model)
    budget=read(folder/'manifest.json')['budget']
    for phase,field in [('permanent','permanent_tokens'),('whole_request','request_input_tokens')]:
        intent=folder/(phase+'_intent.json')
        row=read(intent)
        assert row in requests and row['model']==profile.model and row['prefix_sha256']==digest(snap.prefix.encode())
        result=folder/(phase+'_result.json')
        value=read(result)
        assert value['input_tokens']==budget[field] and value['intent_sha256']==evidence(intent)['sha256']
        counts.append({'model':profile.model,'phase':phase,'tokens':value['input_tokens'],'request_sha256':row['request_sha256'],'receipt':evidence(result)})
assert len({r['request_sha256'] for r in counts})==4
plan=build_plan(out,cfg)
target=Path(cfg['runtime'])/'canonical_releases'/plan['target_name']
assert not target.exists()
assert not plan['runtime_updates']
destinations=set()
for row in plan['files']:
    dest=Path(row['destination']).resolve()
    assert dest not in destinations
    destinations.add(dest)
    assert dest.is_relative_to(target) or dest==Path(cfg['installed_catalog'])
    source=Path(row['source']).resolve()
    assert source.is_relative_to(out) and source.stat().st_size==row['bytes'] and evidence(source)['sha256']==row['sha256']
    assert row['baseline']==(evidence(dest)['sha256'] if dest.exists() else None)
assert read(out/'next_catalog.json')['jev_control']['path']==str(target/'jev_control_v412.json')
ref=WORK.parent/'SESSION_REFERENCE.json'
immutable(out/ref.name,ref.read_bytes())
selected=read(Path(cfg['installed_catalog']))['selected_science_identity']
immutable(out/'expected_active.json',dump({key:selected[key] for key in ('release','source_sha256')}))
files=[out/ref.name,out/'candidate.json',out/'source/source_manifest.json',package/'release.json',package/'jev_control_v412.json',out/'install_plan.json',out/'next_catalog.json',out/'expected_active.json',native/'PREFLIGHT.json',*[native/n/'manifest.json' for n in ('haiku55','sonnet')]]
review={'status':'REVIEW_PENDING','requirement':'package','reference':str(out/ref.name),'canonical_reference':evidence(ref),'candidate':str(out),'identity':snap.check(),'final_pins':[evidence(p) for p in files],'required':'Revisão independente das fontes, ressalvas, admissões, destinos e baseline. Aceite a cargo da coordenação.'}
immutable(out/'REVIEW_REQUEST.json',dump(review))
recovery=read(WORK/'RECOVERY.json')
report={'status':'READY_FOR_INDEPENDENT_REVIEW','candidate':str(out),'identity':snap.check(),'manifest':evidence(package/'release.json'),'jev_alias':evidence(package/'jev_control_v412.json'),'install_plan':evidence(out/'install_plan.json'),'files':len(destinations),'documents':len(recovery['documents']),'units':recovery['units'],'formal_files':recovery['formal_files'],'versions':{'installed_when_prepared':selected['release'],'candidate':snap.identity['release']},'counts':counts,'local_native':read(WORK/'NATIVE_ADMISSION.json'),'shared':read(WORK/'SHARED_ADMISSION.json')['providers'],'review_request':evidence(out/'REVIEW_REQUEST.json'),'receipts':[evidence(WORK/n) for n in ('PUBLIC_REMOTE.txt','SOURCE_VERIFICATION.json','QUALIFIERS.json','RECOVERY.json','NATIVE_ADMISSION.json','SHARED_ADMISSION.json')],'limits':['Pré-admissão por pergunta sintética e perfil de ferramentas.','Primeira consulta ao tokenizador local bloqueada pelo sandbox com WinError 10013 antes da conexão. Medição obtida em chamada autorizada ao mesmo serviço.','Recibos COUNT preservados na origem. O measurement_receipt relativo do utilitário resolve a partir de C:/IALD; os quatro caminhos absolutos estão em counts.'],'generation_calls':0,'activated':False,'services_restarted':False,'queue_writes':0}
assert baseline==evidence(Path(cfg['installed_catalog']))
immutable(WORK/'BUILDER_DELIVERY_R4.json',dump(report))
print(report['status'],report['files'],report['documents'],report['units'],report['formal_files'],snap.manifest_sha256)
