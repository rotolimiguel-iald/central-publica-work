import sys
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
from independent import B,C,H,W,R,P,D,Q,sha,read,pin,require,match,events,put,digest,pre,pre0,pp,raw,kp,cp,inst,tool
import json
bat=B/'BATERIA_VINCULO_v418.json'
pb=B/'PINOS_BN_v418.json'
pv=B/'PINO_UM_PY_v418.json'
manifest=Path(pre0['manifesto_anterior']['path'])
dec=D/'custodia_G1/decisoes/BN_DISPENSADO_v418.json'
def canonical(t):return digest(json.dumps(t,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
import datetime,re,gzip,hashlib
from compare_battery import battery
post=C/'bateria_pos_selo/ensaio_1'
m23=post/'MANIFESTO_CANDIDATO_B23.json'
def keyset(label):
    src=B/('chaves_'+label+'.json')
    meta=read(src)
    result={}
    for part in ('bancada','nos'):
        info=meta[part]
        p=Path(info['arquivo_da_lista'])
        require(p.parent==B and not info['erros_de_leitura'],label)
        data=json.loads(gzip.decompress(p.read_bytes())) if p.suffix=='.gz' else read(p)
        h=hashlib.sha256()
        for row in data:h.update(("%s\t%s\t%d\t%d\n"%tuple(row)).encode())
        require(len(data)==info['n_entradas'] and h.hexdigest()==info['sha256_da_lista'],p)
        result[part]=[len(data),h.hexdigest()]
    require(len(meta['chaves'])==5,label)
    for item in meta['chaves']:match(item)
    result['chaves']=meta['chaves']
    return result
def staged():
    before,after=read(manifest),read(m23)
    sy=after['sincronizacao']
    cand=post/'raiz/candidate'
    require(sha(cand/'canonical_contracts.json')==sha(m23),'staging copy')
    require(before.keys()==after.keys() and all(before[k]==after[k] for k in ('schema','contracts','sources')),'schema')
    extra=[f for f in after['code'] if f not in before['code']]
    require(len(extra)==1 and all(f in after['code'] for f in before['code']) and len(after['code'])==len(before['code'])+1,'extra')
    require(extra[0]['path']=='CONTRATO_CANONICO_B23.md' and sha(post/extra[0]['path'])==extra[0]['sha256'],'contract')
    for item in after['code']:
        p=cand/item['path']
        require(p.resolve().is_relative_to(cand) and sha(p)==item['sha256'],p)
    require(sy['anterior']['manifest_sha256']==sha(manifest)==pre0['manifesto_anterior']['sha256']
            and sy['anterior']['version']=='v415' and sy['salto']==pre0['salto'] and sy['recibo_pre_selo_sha256']==sha(raw)
            and sy['kernel_recibo_sha256']==sha(kp) and sy['kernel_manifesto_sha256']==sha(Q/'tgl_kernel_proof_manifest.json')
            and sy['gerado_por']==dict(script_sha256=sha(tool),bateria_sha256=sha(bat)),'chain')
    require(sy['modo']=='ensaio' and not sy['forcada'] and not sy['reparo_de_pino'] and sy['evento_c1'] is None
            and sy['evento_c1_hash'] is None and sy['passo']=='B23' and sy['versao']=='v418'
            and after['canonical']['version']=='v418' and sy['um_py_sha256']==after['canonical']['script']['sha256']==sha(Q/'um.py')
            and sy['selo_sha256']==after['canonical']['seal']['sha256']==sha(Q/'um_absoluto_selo.json')
            and sy['core_sha256']==sha(Q/'um_absoluto.json'),'B23 targets')
    return dict(id=after['deployment_id'],code=len(after['code']),sources=len(after['sources']),extras=extra,
        topo_preservado=True,extensions='extensions' in before,modo=sy['modo'],pino_candidato=pin(m23))
def checks(receipt):
    obj=read(receipt)
    require(obj['modo']=='ensaio' and obj['fase']=='pos_selo' and obj['producao'] is True and obj['sandbox'] is False
        and obj['versao_alvo']=='v418' and obj['script_sha256']==sha(tool) and obj['evento_c1'] is None and obj['aplicacao'] is None,'mode')
    require(obj['veredito']=='REPINADA_B23__SALTO_v415_v418__ENSAIO__NADA_GRAVADO_NA_BANCADA' and obj['recusa'] is None,'verdict')
    require(obj['recibo_pre_selo']['sha256']==sha(raw) and obj['salto']==pre0['salto']
        and obj['cadeia_de_selos']['sha256']==pre0['cadeia_de_selos']['sha256'] and obj['bateria']['sha256']==sha(bat)
        and obj['manifesto_novo']['sha256']==sha(m23) and obj['manifesto_anterior']['sha256']==sha(manifest),'links')
    require(obj['repinagem']['ok'] is True and obj['repinagem']['canonical_version']=='v418'
        and obj['repinagem']['canonical_manifest_sha256']==sha(m23),'staged identity')
    groups=obj['bateria_resultado']
    defs={t['id']:t for t in read(bat)['testes']}
    require(groups['veredito']=='BATERIA_PASSA' and groups['passa']==13 and groups['falha']==0 and groups['nao_executado']==1
        and sorted(t['id'] for t in groups['testes'])==sorted(defs),'battery results')
    facts=[]
    for r in groups['testes']:
        tid=r['id']
        test=defs[tid]
        require(canonical(test)==r['sha256_do_teste'],tid)
        if tid=='T12_T13_T14_ATRATOR':
            require(r['resultado']=='NAO_EXECUTADO' and sha(raw) in r['detalhe'],'pre-only')
        else:
            require(r['resultado']=='PASSA' and all(f['estado']=='OK' for f in r['fontes']),tid)
            v=test['verificacao']
            if tid=='T17_LEAN_KERNEL':
                k=r['kernel_recibo']
                require(k['sha256']==sha(kp) and k['criterios']['sha256']==sha(cp) and k['n_pedras']==115
                    and k['n_declaracoes_das_pedras']==2108 and k['pedras_cobrem_o_diff_formal'] is True
                    and k['manifesto_do_kernel']['sha256']==sha(Q/'tgl_kernel_proof_manifest.json'),'t17')
                facts.append(dict(id=tid,estado=r['resultado'],evidencia=pin(kp),antes=k['antes']))
                continue
            require(r['exit']==0 and not r['log']['suprimido'],tid)
            logfile=match(r['log'])
            require(logfile.parent==post/'recibos',tid)
            if v['tipo']=='json_igual':
                doc=post/'recibos'/Path(v['arquivo']).name
                a=read(doc)
                require(all(canonical(a[key])==canonical(val) for key,val in v['campos'].items()),tid)
            else:
                require(v['tipo']=='stdout_regex' and re.search(v['regex'],logfile.read_text(encoding='utf-8-sig')),tid)
                doc=logfile
            facts.append(dict(id=tid,estado=r['resultado'],evidencia=pin(doc),log=pin(logfile)))
            continue
        facts.append(dict(id=tid,estado=r['resultado'],evidencia=pin(raw)))
    return obj['fim_utc'],facts
def final():
    require(battery()==read(R/'BATERIA_CONFERIDA.json'),'battery changed')
    start=read(B/'START.json')
    inputs=read(match(start['inputs']))
    for t in ('source','battery','pins','precheck'):match(inputs[t])
    end=read(B/'END.json')
    require(end['returncode']==0 and len(end['outputs'])==1,'end')
    receipt=match(end['outputs'][0])
    require(list(post.parent.rglob("RECIBO_SINCRONIZACAO_v418*.json"))==[receipt],'receipt count')
    stop,tests=checks(receipt)
    before=keyset('antes')
    require(before==keyset('depois')==keyset('final'),'inventory change')
    require(read(B/'POST.log')['recibo_sha256']==sha(receipt),'stdout pin')
    times=[start['start'],read(receipt)['inicio_utc'],stop,end['end']]
    moments=[datetime.datetime.fromisoformat(t) for t in times]
    require(moments==sorted(moments),'time')
    precheck=read(receipt)['recibo_pre_selo']
    require(precheck['versao']=='v417' and precheck['selo_cruzado_com_o_manifesto_anterior'] is True and
            precheck['kernel_manifesto_anterior_sha256']==sha(B/'base_v417/tgl_kernel_proof_manifest.json'),'previous pin')
    for part in ('nos','bancada'):
        require(len({read(B/('chaves_'+k+'.json'))[part]['n_entradas'] for k in ('antes','depois','final')})==1,part)
    now=events()
    data=read(R/'MEDICOES.json')
    for entry in data['cadeia']['fontes']+data['kernel']['fontes']+[data['script']]:match(entry)
    obs=sorted(R.glob('GET_CONTRATOS*.json'))[-1]
    files=[B/n for n in ('START.json','END.json','INPUTS.json','PREFLIGHT_BATERIA.json','run_post.py','run_post_verified.py','chaves_antes.json','chaves_depois.json','chaves_final.json','POST.log')]
    files.extend([p for p in B.glob('fp_*') if p.name.endswith(('.json','.json.gz'))])
    files.extend([receipt,obs,R/'MEDICOES.json',R/'BATERIA_CONFERIDA.json',R/'CONDICOES.md',Path(__file__)])
    data=dict(estado="ENSAIO_CONFERIDO_SEM_APROVACAO_DE_PRODUCAO",fim_utc=stop,arquivos=[pin(p) for p in files],grupos=tests,
              candidato=staged(),inventarios_iguais=before,observacao_anterior=read(obs),quadro_ate=max(now),
              portarias=[n for n,e in now.items() if e['tipo']=='SINCRONIZACAO_BANCADA' and e['dados'].get('versao')=='v418'],
              ciclo=[str(p.relative_to(C)) for p in C.glob('bancada_B3*/RECIBO*418*.json')],
              alcance="Somente revisão. Inventários de caminho, tipo, tamanho e mtime e hashes das cinco chaves. Sem recarga ou prova da RAM em v418.")
    return data
if __name__=='__main__':
    data=final()
    put('POS_SELO.json',data)
    print(data['estado'],data['fim_utc'],len(data['grupos']),data['quadro_ate'],data['portarias'],data['ciclo'])
