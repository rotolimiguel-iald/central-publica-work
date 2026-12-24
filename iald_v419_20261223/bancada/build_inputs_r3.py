from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from benchlib import *

# Initial copy stopped on the pinned, empty package marker. Resume by exact bytes only.
def preserve(path,data):
    if not isinstance(path,Path):path=F/path
    raw=data if isinstance(data,bytes) else (json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode('utf8')
    if path.exists():
        check(path.resolve()==path and path.read_bytes()==raw,path)
    elif raw:
        write(path,raw)
    else:
        check(path==F/'sandbox/B22/bancada/__init__.py' and path.resolve()==path and raw==b'',path)
        with path.open('xb'):pass
        check(sha(path)==digest(raw),path)

# Component-level preparation. No early receipt and no implied authority.
project()
live=context()
check(not board()['sync'] and not (F/'START.json').exists(),'reconcile state')
T=tools()
R=Path(T['esboco_R3_7']['path'])
r=module('reader37',R)
I=work/'iald_v416_20261201/bancada/R2/insumos'
X=F/'sandbox'
X.mkdir(exist_ok=True)
for item in read(F/'T17_INPUT.json')['pins']+read(F/'DELTA.json')['sources']: verify(item)
kp=F/'kernel/KERNEL_RECIBO_v419.json'
cp=F/'vinculo/CRITERIOS_v419.json'
k=read(kp)
check(k['erros']==k['rc']==k['sorry']==0 and 'PASSA' in (F/'T17.log').read_text('utf8'),'local T17')
check(all(k['criterios'][name]['medido']==val for name,val in read(cp)['esperados'].items()),'criteria')
check(k['formal_files_antes']==read(base/'tgl_kernel_proof_manifest.json')['formal_files_sha256'],'previous kernel')
check(read(F/'DELTA.json')['status']=='PASS','third party')
names={'um_py':'um.py','selo':'um_absoluto_selo.json','kernel_manifesto':'tgl_kernel_proof_manifest.json'}
for version,src in [('v415',I/'v415'),('v419',N)]:
    dst=X/version
    dst.mkdir(exist_ok=True)
    for file in [*names.values(),'um_absoluto.json']:
        preserve(dst/file,(src/file).read_bytes())
        check(not (dst/file).samefile(src/file) and sha(dst/file)==sha(src/file),file)
    r.ler_nos(dst,version)
old=I/'B22'
bench=X/'B22'
bench.mkdir(exist_ok=True)
model=read(old/'canonical_contracts.json')
check(set(model)==set(live) and all(model[k]==live[k] for k in model if k not in ('canonical','sources')),'B22 fields')
check(model['canonical']['version']==live['canonical']['version'],'base version')
for key,name in [('script','um.py'),('seal','um_absoluto_selo.json')]:
    row=pin(X/'v415'/name)
    for obj in (model,live):
        check(all(obj['canonical'][key][t]==row[t] for t in ('sha256','bytes')),key)
    model['canonical'][key]=row
for key in ('code','sources'):
    check(len(live[key])==len(model[key]),key)
    for real,spec in zip(live[key],model[key]):
        check(dict(real,path=spec['path'])==spec,key)
        src=L/real['path']
        check(sha(src)==spec['sha256'] and src.stat().st_size==spec['bytes'],src)
        target=bench/spec['path']
        check(target.is_relative_to(bench) and '..' not in target.parts,target)
        target.parent.mkdir(exist_ok=True,parents=True)
        if not target.exists():preserve(target,src.read_bytes())
        check(sha(target)==spec['sha256'] and not target.samefile(src),target)
preserve(bench/'canonical_contracts.json',model)
preserve('BASE_B22_BYTES.json',(L/'canonical_contracts.json').read_bytes())
check(sha(F/'BASE_B22_BYTES.json')==read(F/'PRECHECK.json')['production']['sha256'],'B22')
canonical,_=r.carregar_canonical(bench)
prior=r.estado_anterior(bench,canonical)
check(prior['estado_do_contrato_instalado']=='OK','sandbox B22')
snapshot=read(P/'PLANO_C1.json')
for item in [snapshot['rehearsal'],snapshot['reader'],*snapshot['pinned_inputs'].values()]:verify(item)
pre=read(V.parent/'v418/PINO_RECIBO_PRE_SELO_v418.json')
verify(pre)
check(pre['salto']['proxima_a_selar']=='v418' and pre['salto']['de']['manifesto_da_bancada_sha256']==sha(L/'canonical_contracts.json'),'previous receipt scope')
original=D/'CADEIA_V415_V417.json'
check(pin(original)['sha256']==pre['cadeia_de_selos']['sha256'],'old chain')
series=read(original)
history=[]
for target,src in [('v418',base),('v419',X/'v419')]:
    record,=(V.parent/target).glob('APLICADO_AO_CANONICO_*.json')
    doc=read(record)
    last=series['elos'][-1]
    check(doc['base']==last['versao'] and doc['versao']==target and doc['estado']=='APLICADO' and not doc['ensaio'],'install')
    bp=doc['backups']
    for field,file in names.items():
        check(sha(bp[file]['backup'])==bp[file]['sha256']==last[field]['sha256'],target+' '+field)
    last['substituido_na_instalacao_por']=dict(versao=target,registro=pin(record),backup_um_py=pin(bp['um.py']['backup']),backup_selo=pin(bp['um_absoluto_selo.json']['backup']))
    series['elos'].append(dict(versao=target,**{field:pin(src/file) for field,file in names.items()}))
    check(doc['rodada']['selo_sha256']==sha(src/'um_absoluto_selo.json'),target)
    check(doc['pino_recibo_pre_selo']['ok']==(target=='v418'),target)
for link in series['elos'][:-1]:
    ins=link['substituido_na_instalacao_por']
    ver=ins['versao']
    record=read(ins['registro']['path'])
    decision=work/'custodia_G1/decisoes'/('BN_DISPENSADO_'+ver+'.json')
    vote=read(decision)
    if ver=='v419':check(sha(C/vote['ordem'])==vote['ordem_sha256'],'publication decision')
    history.append(dict(target=ver,installation=ins['registro'],pre=record['pino_recibo_pre_selo']['ok'],publication_decision=pin(decision)))
check([t['pre'] for t in history]==[False,False,True,False],'history')
chain=F/'CADEIA_V415_V419.json'
preserve(chain,series)
cad=r.carregar_cadeia_de_selos(chain,sha(chain))
r.conferir_cadeia_com_a_bancada(cad,prior)
r.conferir_cadeia_com_o_fim(cad,'v419',sha(N/'um.py'),sha(N/'um_absoluto_selo.json'),sha(N/'tgl_kernel_proof_manifest.json'),'sealed program')
preserve('HISTORICO.json',dict(status='VERIFIED_SEAL_LINKS_ONLY',chain=pin(chain),versions=cad['versoes'],history=history,regular_pre_v418=pin(pre['path']),previous_rehearsal=snapshot['rehearsal'],missing_pre_v419=read(M)['pino_recibo_pre_selo'],previous_eligible_for='v418',production_authorized=False))
pins=dict(T,base=pin(L/'canonical_contracts.json'),base_copy=pin(F/'BASE_B22_BYTES.json'),base_sandbox=pin(bench/'canonical_contracts.json'),selo_anterior_v418=pin(base/'um_absoluto_selo.json'),kernel_manifesto_anterior_v418=pin(base/'tgl_kernel_proof_manifest.json'),instalacao=pin(M),candidato_json=pin(V/'CANDIDATO_v419.json'),candidato=pin(N/'um.py'),selo=pin(N/'um_absoluto_selo.json'),kernel_recibo=pin(kp),criterios=pin(cp),delta=pin(F/'DELTA.json'),historico=pin(F/'HISTORICO.json'),recibo_pre_selo=None,evento_c1=None,modo='diagnostic_only',production_authorized=False)
pb=F/'PINOS_BN_v419.json'
preserve(pb,pins)
# Distinct input suites: never copy a sandbox pin to production.
suites=[]
for dest,source,kind,opts in [(F,N,'prepared',['--pinos-bn',str(pb)]),(X,X/'v419','sandbox',['--sandbox'])]:
    pp=dest/'PINO_UM_PY_v419.json'
    suite=dest/'BATERIA_VINCULO_v419.json'
    cmd=PY+[T['gerador_bateria']['path'],'--base',T['bateria_base_R2']['path'],'--base-sha256',T['bateria_base_R2']['sha256'],'--versao','v419','--nos',str(source),'--driver',T['driver_t12_t14']['path'],*opts,'--pino-saida',str(pp),'--saida',str(suite)]
    if not suite.exists():run('generate_'+kind,cmd)
    loaded,_,_=r.carregar_bateria(suite,sha(suite),'ensaio','pos_selo',kind=='sandbox')
    r.conferir_pinos_da_versao(loaded,r.ler_nos(source,'v419'),'v419')
    prev=read(P/'BATERIA_VINCULO_v418.json')
    cur=read(suite)
    for group in (prev,cur):
        check({t['id']:r.sha_teste(t) for t in group['testes']}==group['testes_sha256'],'suite test hashes')
    t=cur['testes'][10]
    check(t['id']=='T12_T13_T14_ATRATOR' and t['fases']==['pre_selo'] and t['fontes'][11]==pin(pp),'pre group')
    check(prev['testes'][10]['fontes'][11]==pin(P/'PINO_UM_PY_v418.json'),'old source pin')
    prev['testes'][10]['fontes'][11]=pin(pp)
    check(cur['testes']==prev['testes'] and cur['copias']==prev['copias'],'test drift')
    for test in cur['testes']:
        for item in test['fontes']:verify(item)
    for row in cur['copias']:verify(dict(row,path=row['de']))
    suites.append(dict(kind=kind,cmd=cmd,suite=pin(suite),program_pin=pin(pp)))
write('PREFLIGHT_BATERIA.json',dict(suites=suites,only_change='T12_T13_T14_ATRATOR.fontes[11]',prior=pin(P/'BATERIA_VINCULO_v418.json'),sandbox=pin(bench/'canonical_contracts.json'),pre_seal_available=False,regular_run_allowed=False))
print('ready for local component test',cad['versoes'])

