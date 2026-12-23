"""Read-only installed-byte, retrieval and live-process verification."""
from pathlib import Path
import hashlib, json, http.client, re, sys
import release_v418 as m
R=Path(r'C:\IALD\projetos_pyhton\IALD')
C=Path(m.rd(m.W/'CANDIDATE_REFERENCE.json')['directory'])
def read(p):return json.loads(Path(p).read_bytes())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
    m.preflight('update')
    plan=read(C/'install_plan.json')
    for row in plan['files']:
        assert sha(row['destination'])==row['sha256'],row['destination']
    baseline=read(m.W/'PRESERVATION_BASELINE.json')
    assert all(sha(row['path'])==row['sha256'] for row in baseline)
    from verify_science_local import verify
    target=R/'iald_nucleo_fixo.json'
    assert target.read_bytes()==(C/'next_catalog.json').read_bytes()
    catalog=read(target)
    identity=plan['identity']
    assert read(m.W/'deployment.json')['identity']==identity==catalog['selected_science_identity']
    assert catalog['operational_core']['current_release']==catalog['jev_control']['release']==identity['release']=='v418'
    assert catalog['operational_core']['release_source_sha256']==identity['source_sha256']
    assert sha(catalog['jev_control']['path'])==identity['jev_sha256']
    assert sha(catalog['operational_core']['path'])==identity['operational_core_sha256']
    stage=m.W/'pilot'
    restart=read(stage/'INSTALLED.json')['receipt']
    patch=read(stage/'PLAN.json')
    assert patch['identity']==identity and restart['old_web_pid']==read(C/'restart.json')['new_web_pid']
    for row in patch['rows']:
        assert sha(R/row['key'])==row['after']
    assert all(sha(R/name)==h for name,h in patch['preserved'].items())
    assert read(R/'iald_r2_pins.json')['science_identity']==identity
    assert all(sha(R/Path(row['path']).name)==row['after'] for row in read(m.W/'r2/PLAN.json')['files'])
    for model in ('haiku55','sonnet'):
        group=catalog['science_snapshot']['packages'][model]
        manifest=Path(group['path'])/'manifest.json'
        assert sha(manifest)==group['manifest_sha256'] and read(manifest)['budget']['ready']
    installed=read(m.W/'INSTALLED_VERIFICATION.json')
    assert installed['status']=='PASS' and installed['identity']==identity and installed['files']==len(plan['files'])
    assert installed['preserved_runtime_and_client_files']==len(baseline)
    sys.path.insert(0,str(R))
    from iald_pilot import _snapshot
    assert _snapshot().identity['release']=='v418' and _snapshot().manifest_sha256==identity['manifest_sha256']
    candidate=read(m.W/'CANDIDATE_RAM.json')
    for k in ('identity','documents_recovered','links','blocks','formal','units','index_reused'):
        assert installed[k]==candidate[k], k
    installed.update(files=len(plan['files']),preserved_runtime_and_client_files=len(baseline))
    m.save(m.W/'INSTALLED_VERIFICATION.json',installed)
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
    names=read(C/'package/evidence/proof_manifest.json')['formal_files_sha256']
    assert len(names)==installed['formal']
    lean=sum(name.endswith('.lean') for name in names)
    m.save(m.W/'VERIFIER_ERRATA.json',dict(formal=len(names),lean=lean,auxiliary=[name for name in names if not name.endswith('.lean')],scope='R1 comparava o contador lean_files do servidor com o total de entradas do manifesto. R2 separa os quatro auxiliares e mantém a validação integral dos 3138 destinos anteriores.',previous=m.ev(m.W/'verify_installed_v418.py'),retained=m.ev(m.W/'INSTALLED_VERIFICATION.json')))
    assert boot and all(r['kernel_files']==lean for r in boot),'New process startup release not observed'
    probes=[]
    for host,port,tls in [('127.0.0.1',8082,False),('demo.iald.ia.br',443,True)]:
        conn=(http.client.HTTPSConnection if tls else http.client.HTTPConnection)(host,port,timeout=15)
        try:
            conn.request('GET','/login');res=conn.getresponse();body=res.read(10000)
            assert res.status==200 and b'<html' in body.lower(),(host,res.status)
            probes.append({'host':host,'status':res.status,'scope':'anonymous login page only'})
        finally:conn.close()
    live={'status':'PASS','pid':proc.pid,'supervisor':proc.ppid(),'startup':boot,'http':probes,'generation_calls':0,'scope':'Live release boot log, exact child process and entrypoints; not a generated model response or physical device test.'}
    folder=R/'.iald_runtime/pilot'
    path,=[f for f in folder.glob('lean_'+str(proc.pid)+'_*_boot.json') if f.stat().st_mtime>=proc.create_time()-1]
    ram=read(path)
    assert ram['ready'] and ram['pid']==proc.pid and ram['release']==identity['release']
    assert ram['blocks']==installed['blocks'] and ram['manifest']==identity['manifest_sha256']
    live.update(ram=ram,ram_evidence=m.ev(path),pilot_restart=m.ev(stage/'INSTALLED.json'))
    m.save(m.W/'LIVE_BACKEND_R2.json',live)
    print('PASS',proc.pid,ram['blocks'],ram['elapsed_ms'],installed['first_search_ms'])
if __name__=='__main__': main()
