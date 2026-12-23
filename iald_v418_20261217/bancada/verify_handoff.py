from pathlib import Path
import os, sys, json, hashlib
W=Path(__file__).resolve().parent.parent
N=Path(json.loads((W/'bancada/PINOS_BN_v418.json').read_bytes())['candidato']['path']).parent
if not (sys.flags.isolated and sys.dont_write_bytecode):
    raise SystemExit('Use python -I -B -X utf8')
work=W.parent
F=W/'bancada'
S=work/'cadeia_de_selo/v418'
A=work/'iald_v417_20261214/bancada/insumos'
D=A.parent/'R3_8'
B=D/'PRE418'
O=work/'bancada_vinculo_12out'
L=Path('C:/IALD/Bancada_Um')
E=S.parent/'v415/bancada'
Y=E/'gerar_kernel_recibo_e_criterios_v415.py'
U=work/'iald_v416_20261201/bancada/R2/insumos/PINOS_PREPARACAO_v416.json'
R=O/'R3_7/sincronizar_bancada.py'
M=S/'APLICADO_AO_CANONICO_20261217_055240.json'
P=S/'PINO_RECIBO_PRE_SELO_v418.json'
Q=Path('C:/t/k418/rodada')
events=Path('C:/IALD/PROGRAMA_IALD/eventos.jsonl')
def read(p): return json.loads(Path(p).read_bytes())
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def pin(p): return dict(path=str(p),sha256=sha(p),bytes=Path(p).stat().st_size)
def check(ok,msg):
    if not ok: raise RuntimeError(msg)
import gzip
pre=read(P)
out=S/'bateria_pos_selo/ensaio_1'
inputs=read(F/'INPUTS.json')
before=read(F/'chaves_antes.json')
pins=read(F/'PINOS_BN_v418.json')
auth=read(W/'BENCH_ACEITE.json')
check(F.resolve()==F and out.resolve()==out,'output')
def verify(item):
    check(sha(item['path'])==item['sha256'] and ('bytes' not in item or item['bytes']==Path(item['path']).stat().st_size),item['path'])
for name,d in pins.items():
    if isinstance(d,dict) and 'sha256' in d: verify(d)
for name in ('precheck','battery','pins','source'): verify(inputs[name])
verify(read(F/'START.json')['inputs'])
for item in read(F/'T17_INPUT.json')['pins']+read(F/'DELTA.json')['sources']: verify(item)
check(read(F/'DELTA.json')['status']=='PASS' and read(F/'DELTA.json')['exception_used'] is False,'delta')
bat=read(F/'BATERIA_VINCULO_v418.json')
older=read(pre['bateria']['path'])
group='T12_T13_T14_ATRATOR'
for suite in (older,bat):
    check({row['id']:hashlib.sha256(json.dumps(row,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf8')).hexdigest() for row in suite['testes']}==suite['testes_sha256'],'test integrity')
for b,pp in [(older,A/'PINO_UM_PY_v417.json'),(bat,F/'PINO_UM_PY_v418.json')]:
    check(b['testes'][10]['id']==group and b['testes'][10]['fontes'][11]==pin(pp),'version pin')
older['testes'][10]['fontes'][11]=pin(F/'PINO_UM_PY_v418.json')
check(older['testes']==bat['testes'] and older['testes'][10]['fases']==['pre_selo'],'only version pin differs')
m=read(L/'canonical_contracts.json')
manifest=out/'MANIFESTO_CANDIDATO_B23.json'
new=read(manifest)
staged=out/'raiz/candidate'
check(pin(staged/'canonical_contracts.json')['sha256']==sha(manifest),'candidate copy')
def lost_keys(old,new,head=''):
    lost=[]
    if isinstance(old,dict):
        if not isinstance(new,dict):return [head]
        for k in old:
            if k not in new:lost.append(head+'/'+k)
            else: lost.extend(lost_keys(old[k],new[k],head+'/'+k))
    return lost
loss=lost_keys(m,new)
check(not loss,loss)
check(new['schema']==m['schema'] and new['contracts']==m['contracts'] and new['sources']==m['sources'],'contract or source drift')
check(len(new['code'])==len(m['code'])+1 and all(x in new['code'] for x in m['code']),'code drift')
added=[d for d in new['code'] if d not in m['code']]
check(len(added)==1 and added[0]['path']=='CONTRATO_CANONICO_B23.md' and added[0]['sha256']==sha(out/added[0]['path']),'new contract')
for row in new['code']:
    check(sha(staged/row['path'])==row['sha256'] and (staged/row['path']).stat().st_size==row['bytes'],row['path'])
check('extensions' not in m and 'extensions' not in new,'extensions decision required')
check(sha(L/'canonical_contracts.json')==pre['salto']['de']['manifesto_da_bancada_sha256'],'baseline')
z=new['sincronizacao']
check(z['salto']==pre['salto'] and z['recibo_pre_selo_sha256']==pre['sha256']==sha(pre['path']),'jump')
check(z['anterior']['manifest_sha256']==sha(L/'canonical_contracts.json') and z['anterior']['deployment_id']==m['deployment_id'],'B22')
check(new['canonical']['version']=='v418' and new['deployment_id'].startswith('B23-v418-'),'version')
check(new['canonical']['script']==pin(N/'um.py') and new['canonical']['seal']==pin(N/'um_absoluto_selo.json'),'target identity')
check(z['modo']=='ensaio' and z['evento_c1'] is None and z['evento_c1_hash'] is None and z['gate_effect']=='NONE','mode')
check(z['kernel_recibo_sha256']==sha(F/'kernel/KERNEL_RECIBO_v418.json') and z['kernel_manifesto_sha256']==sha(N/'tgl_kernel_proof_manifest.json'),'kernel')
check(z['gerado_por']['bateria_sha256']==sha(F/'BATERIA_VINCULO_v418.json') and z['gerado_por']['script_sha256']==sha(R),'battery')
print('manifest',len(m['code']),len(m['sources']),len(new['code']),loss)

end=read(F/'END.json')
check(len(end['outputs'])==1,'receipt count')
verify(end['outputs'][0])
postfile=Path(end['outputs'][0]['path'])
check(postfile.parent==out,'output path')
post=read(postfile)
check(post['modo']=='ensaio' and post['fase']=='pos_selo' and post['producao'] is True and post['sandbox'] is False and post['versao_alvo']=='v418','mode')
check(post['evento_c1'] is None and post['aplicacao'] is None and post['sondagens_do_servico']==[] and post['gate_effect']=='NONE','scope')
check(post['salto']==pre['salto'] and post['recibo_pre_selo']['sha256']==pre['sha256'] and post['bateria']['sha256']==sha(F/'BATERIA_VINCULO_v418.json'),'handoff')
check(post['manifesto_novo']['sha256']==sha(manifest)==post['repinagem']['canonical_manifest_sha256'] and post['repinagem']['ok'] is True,'candidate')
check(post['repinagem']['um_py_sha256']==sha(N/'um.py') and post['repinagem']['seal_sha256']==sha(N/'um_absoluto_selo.json'),'seal')
br=post['bateria_resultado']
rows={t['id']:t for t in br['testes']}
check(len(rows)==len(br['testes'])==len(bat['testes']) and {k:t['sha256_do_teste'] for k,t in rows.items()}==bat['testes_sha256'],'test count and hashes')
skipped=rows[group]
check(skipped['resultado']=='NAO_EXECUTADO' and pre['sha256'] in skipped['detalhe'] and not skipped.get('comando_executado'),'no pre-seal repeat')
check(next(t for t in read(pre['path'])['bateria_resultado']['testes'] if t['id']==group)['resultado']=='PASSA','pre result')
success=(end['returncode']==0 and post['recusa'] is None and post['veredito']=='REPINADA_B23__SALTO_v415_v418__ENSAIO__NADA_GRAVADO_NA_BANCADA' and
         br['veredito']=='BATERIA_PASSA' and br['falha']==0 and br['nao_executado']==1 and br['passa']==13 and
         all(t['resultado']=='PASSA' for k,t in rows.items() if k!=group))
print('result',success,post['veredito'],br['veredito'],br['passa'],br['falha'],br['nao_executado'])
def inventory(label):
    keys=read(F/('chaves_'+label+'.json'))
    data={}
    for name in ('bancada','nos'):
        path=F/('fp_'+name+'_'+label+'.json'+('.gz' if name=='nos' else ''))
        lst=json.loads(gzip.decompress(path.read_bytes())) if name=='nos' else read(path)
        h=hashlib.sha256()
        for r,t,s,mtime in lst:
            h.update(('%s\t%s\t%d\t%d\n'%(r,t,s,mtime)).encode('utf8'))
        check(not keys[name]['erros_de_leitura'] and keys[name]['n_entradas']==len(lst) and keys[name]['sha256_da_lista']==h.hexdigest(),'inventory '+name)
        data[name]=dict(entries=len(lst),fingerprint=h.hexdigest())
    for row in keys['chaves']: verify(row)
    return {**data,'keys':keys['chaves']}

check(rows['T17_LEAN_KERNEL']['kernel_recibo']['sha256']==z['kernel_recibo_sha256'],'T17 link')
snapshots={tag:inventory(tag) for tag in ('antes','depois','final')}
unchanged=all(x==snapshots['antes'] for x in snapshots.values())
for el in read(pins['cadeia_de_selos']['path'])['elos']:
    for key in ('um_py','selo','kernel_manifesto'): verify(el[key])
    link=el.get('substituido_na_instalacao_por')
    if link:
        for key in ('registro','backup_um_py','backup_selo'): verify(link[key])
        check(link['backup_um_py']['sha256']==el['um_py']['sha256'] and link['backup_selo']['sha256']==el['selo']['sha256'],'historical backups')
for n in ('um.py','um_absoluto_selo.json','um_absoluto.json','tgl_kernel_proof_manifest.json'):
    ref=read(M)['backups'][n]
    check(sha(ref['backup'])==ref['sha256']==sha(F/'base_v417'/n),'v417 '+n)
check(read(M)['pino_recibo_pre_selo']['sha256']==sha(P),'v418 installation')
for name,digest in read(N/'tgl_kernel_proof_manifest.json')['formal_files_sha256'].items():
    check('..' not in Path(name).parts and not Path(name).anchor,'formal path')
    check(sha(N/'tgl_kernel'/name)==sha(F/'kernel/arvore_so_fontes_bn'/name)==digest,name)
for tag in ('audit','build'):
    file='tgl_kernel_'+tag+'_capture'
    check(sha(F/'kernel/logs_rodada_v418'/(file+'_v418.txt'))==sha(Q/(file+'.txt')),tag)
last='0'*64
seen=set()
matching=[]
for line in events.read_text('utf8').splitlines():
    if not line.strip(): continue
    e=json.loads(line)
    expected=hashlib.sha256(json.dumps({k:v for k,v in e.items() if k!='hash'},ensure_ascii=False,sort_keys=True).encode('utf8')).hexdigest()
    check(e['anterior']==last and e['hash']==expected and e['seq'] not in seen,'event chain')
    last=e['hash']
    seen.add(e['seq'])
    if e['seq']==1809: check(e==read(B/'ACEITE.json'),'operator decision')
    if e['tipo']=='SINCRONIZACAO_BANCADA' and e['quem']=='claude-c1' and e['dados'].get('versao')=='v418':matching.append(e['seq'])
check(1809 in seen,'operator decision missing')
board=dict(through=e['seq'],hash=last,matching=matching)
print('inventory',unchanged, 'event chain', board)

check(success and unchanged,'post-seal or inventory failure')
check(json.loads((F/'POST.log').read_bytes())['recibo_sha256']==sha(postfile),'stdout receipt')
handoff=read(F/'ENTREGA.json')
check(handoff['status']=='POST_SEAL_PASS_AWAITING_OWNER' and handoff['activated'] is False,'status')
for a in handoff['evidence']:
    verify(a)
for a in read(F/'PREPARACAO.json')['source_pins']: verify(a)
for a in read(F/'PREPARACAO.json')['inputs'].values(): verify(a)
check(handoff['post_seal']==pin(postfile) and handoff['snapshots']==snapshots,'evidence')
plan=read(F/'PLANO_C1.json')
check(plan['event_after_utc']==post['fim_utc'] and plan['rehearsal_result']==post['veredito'],'plan')
print('PASS: verified preparation only. Owner decision and separate release receipts required.')
