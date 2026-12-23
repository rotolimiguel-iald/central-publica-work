"""Bind the owner's R2 textual trial to the actual v418 release and its three complete units."""
import hashlib
import json
import sys
from pathlib import Path

D=Path(__file__).resolve().parent
W=D.parent
A=Path(r'C:\IALD\projetos_pyhton\IALD')
T=A/'canonical_releases/v410_608b7108977e/continuous_update'
sys.path.insert(0,str(T))
from continuous_source_prepare import immutable, dump, digest

def read(path):
    return json.loads(path.read_bytes())

def evidence(p):
    return {'path':str(p),'sha256':digest(p.read_bytes())}

def prepare(candidate):
    root=Path(candidate).resolve(strict=True)
    assert root.parent==A/'.iald_runtime/science_update/candidates'
    manifest=root/'package/release.json'
    release=read(manifest)
    identity=dict(release['identity'],manifest_sha256=digest(manifest.read_bytes()))
    assert identity['release']=='v418'
    assert (root/'SESSION_REFERENCE.json').read_bytes()==(W/'SESSION_REFERENCE.json').read_bytes()
    public=read(W/'PUBLICACAO_CONFERIDA.json')
    program,=[r for r in public['sources'] if r['role']=='program']
    assert identity['source_sha256']==program['sha256']
    catalog=read(A/'iald_nucleo_fixo.json')
    pins=A/'iald_r2_pins.json'
    old=read(pins)
    assert old['science_identity']==catalog['selected_science_identity']
    assert old['science_identity']['release']=='v417'
    backend=A/'iald_motores.py'
    before=backend.read_bytes()
    line=b"R2_RELEASE = 'v417'"
    assert before.count(line)==1
    after=before.replace(line,b"R2_RELEASE = 'v418'")
    compile(after,str(backend),'exec')
    units_path=root/'package'/release['units_file']
    units_record,=[r for r in release['artifacts'] if r['path']==release['units_file']]
    assert digest(units_path.read_bytes())==units_record['sha256']
    units=read(units_path)
    anchor,=[u for u in units if u['document_id']=='um_forma_canonica_integral' and u['text'].startswith('## A cadeia canônica (do Um à massa)')]
    panel,=[u for u in units if u['id']=='readme_publico_integral_section_0']
    limits_id,={x['unit_id'] for x in panel['related_sources'] if x.get('required_for')=='ANY_H0DN_USE'}
    limits,=[u for u in units if u['id']==limits_id and u['document_id']=='estado_atual_publico_integral']
    assert any(x['unit_id']==limits_id and x['sha256']==limits['sha256'] for x in panel['related_sources'])
    result_entry,=[r for r in release['documents'] if r['id']=='resultado_publicado_integral']
    core=read(root/'package'/result_entry['path'])['core']
    gate=core['final_proof_v415']['gate_verdict']
    assert gate in panel['text']
    assert all(s in limits['text'] for key in ('ressalvas_secao8','o_que_o_teste_nao_decide') for s in core['h0dn_bg1_v411'][key])
    roles={}
    for key,unit in [('anchor',anchor),('panel',panel),('qualifiers',limits)]:
        assert digest(unit['text'].encode())==unit['sha256']
        roles[key]={k:unit[k] for k in ('id','sha256')}
    new={**old,'science_identity':identity,'science_units':roles}
    rows=[]
    for target,raw in [(pins,dump(new)),(backend,after)]:
        staged=D/'files'/target.name
        immutable(staged,raw)
        rows.append({'source':str(staged),'path':str(target),'before':digest(target.read_bytes()),'after':digest(raw)})
    plan={'files':rows,'identity':identity,'roles':roles,'manifest':str(manifest),'candidate':str(root)}
    immutable(D/'PLAN.json',dump(plan))
    artifacts=[evidence(p) for p in (Path(__file__),D/'install.py',W/'SESSION_REFERENCE.json',manifest,A/'iald_r2_chat.py',W/'PUBLICACAO_CONFERIDA.json')]
    immutable(D/'DELIVERY.json',dump({'plan_sha256':digest((D/'PLAN.json').read_bytes()),'artifacts':artifacts,'maintenance':[evidence(T/n) for n in ('maintenance.py','continuous_update_adapter.py','config.json')]}))
    print('R2 prepared',len(rows),identity['manifest_sha256'])

if __name__=='__main__':prepare(sys.argv[1])
