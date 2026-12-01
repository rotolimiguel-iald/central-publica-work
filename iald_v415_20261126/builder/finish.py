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
assert read(out/'next_catalog.json')['jev_control']['path']==str(target/'jev_control_v415.json')
ref=WORK.parent/'SESSION_REFERENCE.json'
alias=out/ref.name
assert ref.read_bytes()==alias.read_bytes()
parent_binding=read(WORK.parent/'CANDIDATE_REFERENCE.json')
assert parent_binding['manifest']==evidence(package/'release.json')
assert parent_binding['candidate_session_reference']==evidence(alias)
selected=read(Path(cfg['installed_catalog']))['selected_science_identity']
immutable(out/'expected_active.json',dump({k:selected[k] for k in ('release','source_sha256')}))
pins=[alias,out/'candidate.json',out/'source/source_manifest.json',package/'release.json',package/'jev_control_v415.json',out/'install_plan.json',out/'next_catalog.json',out/'expected_active.json',out/'historical_catalog.json',native/'PREFLIGHT.json']
pins.extend(p for p in native.rglob('*') if p.is_file() and p not in pins)
receipts=[WORK/n for n in ('PUBLIC_REMOTE.txt','SOURCE_VERIFICATION.json','QUALIFIERS.json','NOVIDADES.json','RECOVERY.json','ALCANCE_VERIFICADO.json','COUNT_NECESSITY.json','COUNT_APPROVAL_PENDING.json','COUNT_OPERATOR_APPROVAL.json','OPENAI_ADMISSION.json','NATIVE_ADMISSION.json','SHARED_ADMISSION.json')]
index=out/'REVIEW_INPUTS_R4.json'
immutable(index,dump({'identity':snap.check(),'candidate_files':[evidence(p) for p in pins],'builder_inputs':[evidence(p) for p in receipts+sorted(WORK.glob('*.py'))],'coordination':evidence(WORK.parent/'CANDIDATE_REFERENCE.json')}))
pins.append(index)
immutable(out/'REVIEW_REQUEST.json',dump({'status':'REVIEW_PENDING','candidate':str(out),'requirement':'package','reference':str(alias),'canonical_reference':evidence(ref),'identity':snap.check(),'final_pins':[evidence(p) for p in pins],'required':'Revisão independente das fontes, ressalvas, admissões e destinos, pela coordenação.'}))
r=read(WORK/'RECOVERY.json')
report={'status':'READY_FOR_INDEPENDENT_REVIEW','candidate':str(out),'identity':snap.check(),'manifest':evidence(package/'release.json'),'jev_alias':evidence(package/'jev_control_v415.json'),'install_plan':evidence(out/'install_plan.json'),'files':len(destinations),'documents':len(r['documents']),'units':r['units'],'formal_files':r['formal_files'],'versions':{'installed_when_prepared':selected['release'],'candidate':snap.identity['release']},'counts':counts,'local_native':read(WORK/'NATIVE_ADMISSION.json'),'shared':read(WORK/'SHARED_ADMISSION.json')['providers'],'review_request':evidence(out/'REVIEW_REQUEST.json'),'receipts':[evidence(p) for p in receipts],'limits':['Turno sintético; rota OpenAI gratuita recusada como na v413.','Compilação formal e medições científicas originais consultadas pelos arquivos selados. Pré-admissão local e COUNT por modelo não são conversa real.'],'generation_calls':0,'activated':False,'services_restarted':False}
assert baseline==evidence(Path(cfg['installed_catalog']))
immutable(WORK/'BUILDER_DELIVERY_R4.json',dump(report))
print(report['status'],report['files'],snap.manifest_sha256)
