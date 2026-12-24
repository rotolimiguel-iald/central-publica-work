from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from benchlib import *

import gzip, collections

def inventory(label):
    data=read(F/('chaves_'+label+'.json'))
    summaries={}
    for key,root in [('nos',N),('bancada',L)]:
        rec=data[key]
        check(not rec['erros_de_leitura'] and Path(rec['raiz'])==root,key)
        f=F/('fp_'+key+'_'+label+'.json'+('.gz' if key=='nos' else ''))
        rows=json.loads(gzip.decompress(f.read_bytes())) if key=='nos' else read(f)
        h=hashlib.sha256()
        for path,kind,size,mtime in rows:
            h.update(('%s\t%s\t%d\t%d\n'%(path,kind,size,mtime)).encode('utf8'))
        check(rec['sha256_da_lista']==h.hexdigest() and rec['n_entradas']==len(rows),key)
        summaries[key]=dict(entries=len(rows),fingerprint=h.hexdigest())
    for item in data['chaves']:verify(item)
    return dict(inventory=summaries,key_files=data['chaves'])

def examine():
    live=context()
    current=board()
    checks=bn()
    check(not current['sync'] and all(not v['found'] and len(v['problems'])==3 for v in checks.values()),'reconcile current status')
    original=read(F/'PRECHECK.json')
    check(current['selected']==original['board']['selected'] and checks==original['bn'],'board or receipt change')
    for p in read(F/'T17_INPUT.json')['pins']+read(F/'DELTA.json')['sources']:verify(p)
    run=read(F/'START.json')
    end=read(F/'END.json')
    for item in (end['start'],end['result'],run['script'],run['candidate'],run['tool'],run['battery'],run['pins'],run['chain']):verify(item)
    pins=read(run['pins']['path'])
    for obj in pins.values():
        if isinstance(obj,dict) and 'path' in obj:verify(obj)
    check(pins['evento_c1'] is pins['recibo_pre_selo'] is None and not pins['production_authorized'],'no authority')
    check(sha(F/'BASE_B22_BYTES.json')==sha(L/'canonical_contracts.json')==read(F/'GET_CONTRATOS.json')['manifest']['sha256'],'base changed')
    lab=F/'sandbox'
    rr=module('r37_check',Path(tools()['esboco_R3_7']['path']))
    history=read(F/'HISTORICO.json')
    verify(history['chain'])
    chain=rr.carregar_cadeia_de_selos(history['chain']['path'],history['chain']['sha256'])
    check(chain['versoes']==history['versions']==['v415','v416','v417','v418','v419'],'links')
    for record in history['history']:
        verify(record['publication_decision'])
        verify(record['installation'])
    check([x['pre'] for x in history['history']]==[False,False,True,False],'historical gap')
    verify(history['regular_pre_v418'])
    check(read(history['regular_pre_v418']['path'])['salto']['proxima_a_selar']=='v418','wrong pre-seal')
    rr.conferir_cadeia_com_a_bancada(chain,dict(version=live['canonical']['version'],um_py_pinado=live['canonical']['script']['sha256'],seal_sha_pinado=live['canonical']['seal']['sha256'],_man=live))
    rr.conferir_cadeia_com_o_fim(chain,'v419',sha(N/'um.py'),sha(N/'um_absoluto_selo.json'),sha(N/'tgl_kernel_proof_manifest.json'),'sealed program')
    old=read(base/'tgl_kernel_proof_manifest.json')['formal_files_sha256']
    new=read(N/'tgl_kernel_proof_manifest.json')['formal_files_sha256']
    k=read(pins['kernel_recibo']['path'])
    criterion=read(pins['criterios']['path'])['esperados']
    check(k['formal_files_antes']==old and k['nos_kernel_impressao']['antes']==k['nos_kernel_impressao']['depois']==rr.impressao_formal(old),'previous formal file map')
    check(k['rc']==k['erros']==k['sorry']==0 and all(k['criterios'][key]['medido']==v for key,v in criterion.items()),'local T17')
    delta=read(F/'DELTA.json')
    check(delta['status']=='PASS' and not delta['exception_used'] and not delta['third_party_delta'] and not delta['removed'],'formal delta')
    check(delta['added']==len(new.keys()-old.keys())==len(k['pedras']) and not old.keys()-new.keys() and [f for f in old if old[f]!=new[f]]==['TGLExt.lean'],'house delta')
    for name,h in new.items():
        check(sha(Path(k['arvore'])/name)==sha(N/'tgl_kernel'/name)==h,name)
    for obj in read(F/'PREFLIGHT_BATERIA.json')['suites']:
        verify(obj['program_pin'])
        verify(obj['suite'])
        suite=read(obj['suite']['path'])
        check(suite['testes_sha256']=={it['id']:rr.sha_teste(it) for it in suite['testes']},'test hash')
        check(suite['testes'][10]['fontes'][11]==obj['program_pin'],'version pin')
    raw=read(end['result']['path'])
    check(raw['sandbox'] and not raw['production'] and raw['pre_seal_receipt'] is raw['event'] is None and not raw['service_probes'],'only components')
    check(raw['stale_control']['recusou'] and raw['stale_control']['codigo']=='PIN_CHANGED','stale control')
    tests=raw['result']['testes']
    outcome={item['id']:item['resultado'] for item in tests}
    check(len(outcome)==len(tests) and read(run['battery']['path'])['testes_sha256']=={x['id']:x['sha256_do_teste'] for x in tests},'execution binding')
    for row in tests:
        if 'log' in row:verify(row['log'])
        if row['id']=='T17_LEAN_KERNEL' and row['resultado']=='PASSA':
            check(row['kernel_recibo']['sha256']==pins['kernel_recibo']['sha256'],'T17')
        if row['id']=='T12_T13_T14_ATRATOR':
            check(row['resultado']=='NAO_EXECUTADO' and '(ausente)' in row['detalhe'] and not row.get('comando_executado'),'pre-seal absent')
    candidate=read(run['candidate']['path'])
    mock=read(lab/'B22/canonical_contracts.json')
    check(set(candidate)==set(live) and candidate['contracts']==live['contracts'] and candidate['sources']==mock['sources'],'top-level keys and policy')
    check(candidate['canonical']['version']=='v419' and candidate['canonical']['script']==pin(lab/'v419/um.py') and candidate['canonical']['seal']==pin(lab/'v419/um_absoluto_selo.json'),'candidate')
    meta=candidate['sincronizacao']
    check(meta['modo']=='ensaio' and meta['evento_c1'] is meta['recibo_pre_selo_sha256'] is None and meta['gate_effect']=='NONE','scope')
    check(len(candidate['code'])==len(live['code'])+1 and all(x in candidate['code'] for x in live['code']),'code preservation')
    for key in ('sources','code'):
        if key=='sources':check(len(mock[key])==len(live[key]) and all(dict(x,path=y['path'])==y for x,y in zip(live[key],mock[key])),'sources')
        for obj in live[key]:verify(dict(obj,path=str(L/obj['path'])))
        for obj in candidate[key]:verify(dict(obj,path=str(Path(run['candidate']['path']).parent/obj['path'])))
    snapshots=[inventory(tag) for tag in ('antes','final')]
    return dict(test_counts=dict(collections.Counter(outcome.values())),tests=outcome,verdict=raw['result']['veredito'],inventories_match=snapshots[0]==snapshots[1],inventories=[s['inventory'] for s in snapshots],deployment_on_disk=live['deployment_id'],deployment_in_copy=candidate['deployment_id'],board=current,receipts=checks)

if __name__=='__main__':
    report=read(F/'ENTREGA.json')
    for item in report['evidence']:verify(item)
    measured=examine()
    check(report['production_authorized'] is False and report['activated'] is False and not report['official_rehearsal'],'no authorization')
    for key in ('tests','test_counts','verdict','inventories_match','inventories','deployment_on_disk','deployment_in_copy','receipts'):
        check(report['verification'][key]==measured[key],key)
    check(measured['inventories_match'] and measured['verdict']=='BATERIA_PASSA' and measured['test_counts']=={'PASSA':13,'NAO_EXECUTADO':1},'review mismatches')
    print('VERIFIED_OFFLINE_ONLY',measured['test_counts'],measured['deployment_on_disk'],'NO_PRODUCTION_AUTHORITY',measured['board']['through'])

