"""Read-only candidate checks. No provider generation and no source execution."""
import hashlib, json, sys, time
from pathlib import Path
import mission as m

R = Path(r'C:\IALD\projetos_pyhton\IALD')
C = Path(json.loads((m.W/'CANDIDATE_REFERENCE.json').read_bytes())['directory'])
sys.path.insert(0,str(R))
from iald_science_snapshot import ScienceSnapshot
from claude_memory_package import load_package
from claude_profiles import HAIKU, SONNET

def main():
    m.check('package')
    start=time.monotonic()
    snap=ScienceSnapshot.capture(C/'package/release.json')
    assert snap.identity['release']=='v413'
    assert snap.catalog.source_sha==snap.identity['source_sha256']
    route, route_receipt=snap.routing_memory()
    assert route_receipt['release']=='v413'
    certificates={}
    for name,profile in [('haiku55',HAIKU),('sonnet',SONNET)]:
        load_package(C/'package/native'/name,science_snapshot=snap,expected_model=profile.model)
        certificates[name]=json.loads((C/'package/native'/name/'manifest.json').read_bytes())['budget']
    recovered=[]
    for ident,doc in snap._documents.items():
        hasher=hashlib.sha256(); offset=0
        while True:
            page=snap.fetch(ident,offset,50000)
            hasher.update(page['text'].encode())
            if page['next_offset'] is None:break
            offset=page['next_offset']
        assert hasher.hexdigest()==doc['sha256']
        recovered.append({'id':ident,'bytes':doc['bytes'],'sha256':doc['sha256']})
    queries=[]
    for query in ['Na v413, qual é o alcance do resultado P = nP na máquina de fita para a fórmula plana arbitrária?', 'Cook Levin Trinity fronteira três literais', 'O que mudou na v413 do um.py?', 'Haja Luz']:
        got=snap.pre_retrieve([{'role':'user','content':query}])
        assert len(got['prompt'].encode())<=120000
        queries.append({'query':query,'bytes':len(got['prompt'].encode()),'source_ids':got['receipt']['source_ids'],'excluded':got['receipt']['budget_excluded_unit_ids']})
    relevant=next(u for u in snap._units if u.get('label')=='ponte_cook_levin_v413')
    record=json.loads(relevant['text'])
    assert record['core']['ponte_cook_levin_v413']==json.loads(snap._documents['resultado_publicado_integral']['text'])['core']['ponte_cook_levin_v413']
    checks={'whole_corpus_paginated_exactly':True,'core_and_jev_current':True,'cook_levin_complete_record_preserved':True,'context_bounded':True,'kernel_source_verified':True}
    out={'status':'PASS_ENGINEERING_ONLY','identity':snap.check(),'checks':checks,'documents':recovered,'units':len(snap._units),'kernel_files':len(snap.catalog.records),'prefix_bytes':len(snap.prefix.encode()),'native_prefix_bytes':len(snap.native_prefix.encode()),'certificates':certificates,'queries':queries,'elapsed_seconds':time.monotonic()-start,'new_remote_calls':0,'scope':'Local integrity, loaders and retrieval; not a model answer or scientific proof.'}
    m.write_new(m.W/'CANDIDATE_VALIDATION.json',out)
    print(json.dumps({k:out[k] for k in ['status','checks','units','kernel_files','prefix_bytes','elapsed_seconds','new_remote_calls']},ensure_ascii=False))

if __name__=='__main__':main()
