"""Read-only installed-byte, retrieval and live-process verification."""
from pathlib import Path
import hashlib, json, http.client, re, sys
import release_v417 as m
R=Path(r'C:\IALD\projetos_pyhton\IALD')
C=Path(m.rd(m.W/'CANDIDATE_REFERENCE.json')['directory'])
def read(p):return json.loads(Path(p).read_bytes())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
    m.preflight('app')
    plan=read(C/'install_plan.json')
    for row in plan['files']:
        assert sha(row['destination'])==row['sha256'],row['destination']
    baseline=read(m.W/'PRESERVATION_BASELINE.json')
    assert all(sha(row['path'])==row['sha256'] for row in baseline)
    catalog=read(R/'iald_nucleo_fixo.json')
    sys.path.insert(0,str(R))
    from iald_science_snapshot import ScienceSnapshot
    snap=ScienceSnapshot.capture(R/'iald_nucleo_fixo.json')
    for model in ('haiku55','sonnet'):
        assert snap.package_path(model).is_dir()
    identity=snap.check()
    assert identity==plan['identity']
    assert catalog['operational_core']['current_release']==catalog['jev_control']['release']==identity['release']=='v417'
    assert Path(catalog['jev_control']['path']).name=='jev_control_v417.json'
    assert sha(catalog['jev_control']['path'])==identity['jev_sha256']
    recovered=[]
    for name,doc in snap._documents.items():
        streamed=hashlib.sha256()
        offset=0
        while True:
            page=snap.fetch(name,offset,50000)
            assert page['offset']==offset and page['identity']==identity
            streamed.update(page['text'].encode())
            following=page['next_offset']
            if following is None:
                assert offset+len(page['text'])==page['total_chars']
                break
            assert following==offset+len(page['text']) and following>offset
            offset=following
        assert streamed.hexdigest()==doc['sha256'],name
        recovered.append({'id':name,'sha256':doc['sha256'],'characters':len(doc['text'])})
    source=m.rd(m.W/'builder/APP_QUALIFICADORES.json')
    assert source['identity']['source_sha256']==identity['source_sha256']
    seal=json.loads(snap._documents['um_selo_publicado_integral']['text'].lstrip('\ufeff'))
    gate=source['records']['gate']
    assert all(seal[field]==expected for field,expected in gate.items())
    for identifier in source['records'].keys()-{'gate'}:
        hits=snap.execute_tool('search_tgl',{'query':identifier,'limit':8})['results']
        matches=[h for h in hits if h['fetch_id'] in {u['id'] for u in snap._units if u.get('label')==identifier}]
        assert matches,identifier
    formal=m.rd(C/'package/evidence/proof_manifest.json')['formal_files_sha256']
    assert set(formal)==set(snap.catalog.records)
    _,routing=snap.routing_memory()
    assert routing['release']=='v417'
    installed={'status':'PASS','identity':identity,'files':len(plan['files']),'preserved_runtime_and_client_files':len(baseline),'documents_recovered':recovered,'units':len(snap._units),'routing':routing,'scope':'Installed bytes, full document pagination and fresh-process loaders; no generation, no scientific re-execution.'}
    m.save(m.W/'INSTALLED_VERIFICATION.json',installed)
    r2_restart = m.W/'r2/RESTART.json'
    restart = read(r2_restart if r2_restart.is_file() else C/'restart.json')
    import psutil
    listeners=[c for c in psutil.net_connections(kind='tcp') if c.status==psutil.CONN_LISTEN and c.laddr.port==8082]
    assert len(listeners)==1 and listeners[0].pid==restart['new_web_pid']
    proc=psutil.Process(listeners[0].pid)
    assert proc.ppid()==restart['supervisor_pid']
    assert any(str(Path(a).resolve()).casefold()==str((R/'iald_web_server.py').resolve()).casefold() for a in proc.cmdline()[1:] if a and not a.startswith('-'))
    needle=re.compile(rb'release=(v\d+) source_sha256=([a-f0-9]{16,64}) lean_files=(\d+)')
    boot=[]
    for f in sorted((R/'logs').glob('web-server_*.log'),key=lambda p:p.stat().st_mtime,reverse=True)[:3]:
        if f.stat().st_mtime<proc.create_time()-2:continue
        with f.open('rb') as h:
            for line in h:
                for hit in needle.finditer(line):
                    rel,pin,n=(v.decode('ascii') for v in hit.groups())
                    if rel==identity['release'] and identity['source_sha256'].startswith(pin):
                        boot.append({'log':f.name,'release':rel,'source_pin':pin,'kernel_files':int(n)})
    assert boot,'New process startup release not observed'
    probes=[]
    for host,port,tls in [('127.0.0.1',8082,False),('demo.iald.ia.br',443,True)]:
        conn=(http.client.HTTPSConnection if tls else http.client.HTTPConnection)(host,port,timeout=15)
        try:
            conn.request('GET','/login');res=conn.getresponse();body=res.read(10000)
            assert res.status==200 and b'<html' in body.lower(),(host,res.status)
            probes.append({'host':host,'status':res.status,'scope':'anonymous login page only'})
        finally:conn.close()
    live={'status':'PASS','pid':proc.pid,'supervisor':proc.ppid(),'startup':boot,'http':probes,'generation_calls':0,'scope':'Live release boot log, exact child process and entrypoints; not a generated model response or physical device test.'}
    receipt = 'LIVE_BACKEND_R2.json' if r2_restart.is_file() else 'LIVE_BACKEND.json'
    m.save(m.W/receipt,live)
    print(json.dumps({'installed':installed['status'],'release':identity['release'],'files':installed['files'],'documents':len(recovered),'units':len(snap._units),'live':live},ensure_ascii=False))
if __name__=='__main__':main()
