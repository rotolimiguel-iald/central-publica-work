from pathlib import Path
import sys,time,json,hashlib
import release_v419 as m
def verify(ptr):
    sys.path.insert(0,str(m.A))
    from iald_science_snapshot import ScienceSnapshot as Snapshot
    candidate=Path(m.rd(m.W/'builder/INTEGRAL_DELIVERY.json')['directory'])
    plan=m.rd(m.W/'builder/INTEGRAL_DELIVERY.json')
    identity=plan['identity']
    marker=ptr.read_bytes()
    start=time.perf_counter()
    boot=Snapshot.capture(ptr,prime_public_index=True)
    ready=time.perf_counter()
    assert boot.check()==identity
    t0=time.perf_counter()
    snap=Snapshot.capture(ptr,expected_pointer=marker)
    t1=time.perf_counter()
    assert snap.catalog._index is boot.catalog._index and boot.catalog._index is not None
    result=snap.catalog.search('the_angle_is_the_projection')
    t2=time.perf_counter()
    assert snap.check()==identity and snap.routing_memory()[1]['science_identity']==identity
    assert 'the_angle_is_the_projection' in str(result)
    assert len(snap._documents)==len(m.rd(m.W/'builder/INTEGRAL_DELIVERY.json')['documents'])
    proof=m.rd(candidate/'package/evidence/proof_manifest.json')['formal_files_sha256']
    assert len(proof)==len(snap.catalog.records) and set(proof)==set(snap.catalog.records)
    seal=json.loads(snap._documents['um_selo_publicado_integral']['text'].lstrip('\ufeff'))
    assert seal['um_version']=='v419' and seal['sha256']['um.py']==identity['source_sha256']
    core=json.loads(snap._documents['resultado_publicado_integral']['text'].lstrip('\ufeff'))['core']
    keys=set(k for k in core if k.endswith('_v419'))|{'third_party_v417','h0dn_bg1_v411'}
    assert set(seal['registros_v419'])<=keys and len(keys)>=5
    linked={}
    for name in sorted(keys):
        hits=snap.execute_tool('search_tgl',{'query':name,'limit':8})['results']
        ids=[h['fetch_id'] for h in hits]
        unit,=[u for u in snap._units if u['id'] in ids and u.get('label')==name]
        assert json.loads(unit['text'])['core'][name]==core[name],name
        linked[name]={'id':unit['id'],'sha256':unit['sha256'],'position':1+ids.index(unit['id'])}
    recovered=[]
    for item in m.rd(m.W/'builder/INTEGRAL_DELIVERY.json')['documents']:
        name=item['id']
        doc=snap._documents[name]
        assert hashlib.sha256(doc['text'].encode()).hexdigest()==doc['sha256']==item['sha256'],name
        for offset in set([0,max(len(doc['text'])-50000,0)]):
            page=snap.fetch(name,offset,50000)
            assert page['identity']==identity and page['offset']==offset
            assert page['text']==doc['text'][offset:offset+50000]
        recovered.append({'id':name,'sha256':doc['sha256'],'characters':len(doc['text'])})
    assert ptr.read_bytes()==marker
    return dict(status='PASS',identity=identity,documents_recovered=recovered,links=linked,units=len(snap._units),formal=len(proof),blocks=len(snap.catalog._index.blocks),index_reused=True,boot_ms=round((ready-start)*1000,2),capture_ms=round((t1-t0)*1000,2),first_search_ms=round((t2-t1)*1000,2),scope='Fresh process, validated full document hashes and boundary pages, no model or network.')
if __name__=='__main__':
    folder=Path(m.rd(m.W/'builder/INTEGRAL_DELIVERY.json')['directory'])
    row=verify(folder/'package/release.json')
    m.save(m.W/'CANDIDATE_RAM.json',row)
    print({k:v for k,v in row.items() if k not in ['documents_recovered','identity']})
