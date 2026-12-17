"""Read-only evidence for management. Never emits an official BN pre-seal."""
from rehearse import *
import http.client

def verify_real():
    live=Path('C:/IALD/Bancada_Um')
    man=live/'canonical_contracts.json'
    identity=pin(man)
    real=read(man)
    base=read(PREV/'B22/canonical_contracts.json')
    result={}
    def require(ok,message):
        if not ok: raise ValueError(message)
    def strip(obj):
        return {k:v for k,v in obj.items() if k!='path'}
    require(real['deployment_id']==base['deployment_id'], 'Bancada changed')
    require({k:v for k,v in real.items() if k not in ['sources','canonical']}==
            {k:v for k,v in base.items() if k not in ['sources','canonical']},'Metadata differs')
    for key in ['sources','code']:
        require(len(real[key])==len(base[key]),key)
        for n,(entry,mirror) in enumerate(zip(real[key],base[key])):
            require(strip(entry)==strip(mirror),'Entry differs '+key+str(n))
            local=pin(live/entry['path'])
            require(local['sha256']==entry['sha256'] and local['bytes']==entry['bytes'],'Real file differs '+key+str(n))
        result[key]=len(real[key])
    anchor=real['canonical']
    require(anchor['version']==base['canonical']['version']=='v415','base')
    for k in ['script','seal']:
        require(strip(anchor[k])==strip(base['canonical'][k]),'canonical '+k)
    home=Path(anchor['script']['path']).parent
    originals={}
    for file in ['um.py','um_absoluto_selo.json','tgl_kernel_proof_manifest.json']:
        h=pin(home/file)
        require(strip(h)==strip(pin(SOURCES[-1]/file)),'v417 changed: '+file)
        originals[file]=strip(h)
    require(links()==read(HERE/'CADEIA_V415_V417.json'),'chain changed')
    ch=http.client.HTTPConnection('127.0.0.1',18777,timeout=10)
    try:
        ch.request('GET','/api/contratos')
        reply=ch.getresponse()
        body=json.loads(reply.read())
        state=dict(http=reply.status,**{k:body.get(k) for k in ['code','science_ready','ok','gate_effect']})
        require(reply.status==200,'No response')
    finally:ch.close()
    require(identity==pin(man) and all(strip(pin(home/f))==h for f,h in originals.items()),'Concurrent change')
    return dict(observed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),pre_selo_oficial=False,
           contrato=state,manifesto=identity,id=real['deployment_id'],arquivos_conferidos=result,
           nos_igual_a_copia_v417=originals,sem_extensions='extensions' not in real,etapa='Somente leitura. Revalidar antes da substituição de um.py.')
if __name__=='__main__':
    report=verify_real()
    print(report['id'],report['arquivos_conferidos'],report['contrato'])
    save(HERE/('JANELA_'+datetime.datetime.now().strftime('%Y%m%d_%H%M%S')+'.json'),report)
