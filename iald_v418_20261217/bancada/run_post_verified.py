from pathlib import Path
import os, sys, json, hashlib
W,N=map(Path,sys.argv[1:3])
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
def write(p,data):
    check(F in p.parents and p.resolve()==p and not p.exists(),str(p))
    raw=data if isinstance(data,bytes) else (json.dumps(data,indent=2,ensure_ascii=False)+'\n').encode('utf8')
    with p.with_suffix(p.suffix+'.tmp').open('xb') as f: f.write(raw)
    tmp=Path(f.name)
    check(tmp.read_bytes()==raw,str(p))
    tmp.rename(p)

import subprocess, datetime
def now(): return datetime.datetime.now().astimezone().isoformat()
def run(name,cmd,cwd=F):
    r=subprocess.run(list(map(str,cmd)),cwd=cwd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    write(F/(name+'.log'),r.stdout)
    print(name,r.returncode,r.stdout.decode('utf8','replace')[-500:],flush=True)
    return r.returncode
def snapshot(label):
    check(run(label,py+[snap,label,F])==0,label)
    d=read(F/('chaves_'+label+'.json'))
    for key,p in [('bancada',L),('nos',N)]:
        check(Path(d[key]['raiz'])==p and not d[key]['erros_de_leitura'],key)
    return d
def no_prior():
    for root in (S,O,work/'v418_bateria',F):
        for path,dirs,files in os.walk(root):
            dirs[:]=[d for d in dirs if d.lower() not in ('review','.lake','tgl_kernel','__pycache__','arvore_so_fontes_bn')]
            for f in files: check('recibo_sincronizacao_v418' not in f.lower(),'prior rehearsal')
    check(not out.parent.exists() and S.resolve()==S and not (F/'START.json').exists(),'prior run or alias')
check(Path(__file__).resolve().parent==F and F.resolve()==F and sys.flags.isolated and sys.dont_write_bytecode,'scope')
receipt=W/'BENCH_ACEITE.json'
auth=read(receipt)
check(auth['origem'].endswith('call_9b8c0e358e904e5d8935ef49bd704e23') and auth['preparador']=='01a275e8-fb69-7fc2-b539-39bc24c28b51' and auth['resposta']=='Autorizo a preparação e o ensaio pós-selo','consent')
out=S/'bateria_pos_selo'/'ensaio_1'
no_prior()
py=[sys.executable,'-I','-B','-X','utf8']
snap=E/'snap_producao_v415.py'
pre=read(P)
base=F/'base_v417'
cp=D/'CADEIA_V415_V417.json'
kp=F/'kernel/KERNEL_RECIBO_v418.json'
criteria=F/'vinculo/CRITERIOS_v418.json'
tools=read(U)['tools']
check(read(F/'DELTA.json')['status']=='PASS','delta')
for a in [*read(F/'T17_INPUT.json')['pins'],*read(F/'DELTA.json')['sources'],*tools.values()]:
    check(sha(a['path'])==a['sha256'],a['path'])
check(read(M)['pino_recibo_pre_selo']['sha256']==sha(P) and pre['utilizavel_como_recibo_pre_selo_do_B_n'] is True,'pre')
check(read(kp)['rc']==read(kp)['sorry']==read(kp)['erros']==0 and 'PASSA' in (F/'T17_SHORT.log').read_text('utf8'),'T17')
check(all(read(kp)['criterios'][k]['medido']==v for k,v in read(criteria)['esperados'].items()),'criteria')
check(sha(cp)==pre['cadeia_de_selos']['sha256'] and sha(pre['path'])==pre['sha256'],'jump')
installed=L/'canonical_contracts.json'
check(sha(installed)==pre['salto']['de']['manifesto_da_bancada_sha256'],'changed manifest')
for k in ['um.py','um_absoluto_selo.json','tgl_kernel_proof_manifest.json']:
    check(sha(base/k)==read(M)['backups'][k]['sha256'],k)
cand=S/'CANDIDATO_v418.json'
check(read(cand)['sha256']==sha(N/'um.py')==read(M)['candidato']['um_py_sha256'],'candidate')
pins=dict(tools,autorizacao_ensaio=pin(receipt),bancada_anterior_v415=pin(installed),selo_anterior_v417=pin(base/'um_absoluto_selo.json'),
          kernel_manifesto_anterior_v417=pin(base/'tgl_kernel_proof_manifest.json'),recibo_pre_selo=pin(pre['path']),
          pino_recibo_pre_selo=pin(P),cadeia_de_selos=pin(cp),instalacao=pin(M),candidato_json=pin(cand),
          candidato=pin(N/'um.py'),selo=pin(N/'um_absoluto_selo.json'),kernel_recibo=pin(kp),criterios=pin(criteria),
          inventario=pin(snap),delta=pin(F/'DELTA.json'),origem='codex-app-piloto-01a094df',evento_c1=None,
          escopo='[REAL] Insumos técnicos de ensaio. A ativação exige decisão própria de c1.')
pb=F/'PINOS_BN_v418.json'
check(read(pb)==pins,'prepared pins changed')
bat=F/'BATERIA_VINCULO_v418.json'
t=tools['bateria_base_R2']
gen=py+[tools['gerador_bateria']['path'],'--base',t['path'],'--base-sha256',t['sha256'],'--versao','v418','--nos',N,
        '--driver',tools['driver_t12_t14']['path'],'--pinos-bn',pb,'--pino-saida',F/'PINO_UM_PY_v418.json','--saida',bat]
check(bat.is_file() and (F/'generate.log').is_file(),'use prepared battery')
check(sha(pre['bateria']['path'])==pre['bateria']['sha256'],'previous battery')
old=read(pre['bateria']['path'])
new=read(bat)
def hashes(suite):
    result={item['id']:hashlib.sha256(json.dumps(item,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf8')).hexdigest() for item in suite['testes']}
    check(len(result)==len(suite['testes']) and result==suite['testes_sha256'],'test hash')
    return result
old_hash,new_hash=hashes(old),hashes(new)
tid='T12_T13_T14_ATRATOR'
check(old_hash.keys()==new_hash.keys() and [k for k in old_hash if old_hash[k]!=new_hash[k]]==[tid],'test drift')
check(old['testes'][10]['id']==tid and old['testes'][10]['fases']==['pre_selo'],'pre only')
record=next(row for row in read(pre['path'])['bateria_resultado']['testes'] if row['id']==tid)
check(record['resultado']=='PASSA' and record['sha256_do_teste']==old_hash[tid],'raw pre-seal')
for suite,root,program,version in [(old,A,base,'v417'),(new,F,N,'v418')]:
    pp=root/('PINO_UM_PY_'+version+'.json')
    check(suite['testes'][10]['fontes'][11]==pin(pp),version)
    item=read(pp)
    check(item['versao']==version and item['um_py']['sha256']==sha(program/'um.py') and item['um_py']['bytes']==(program/'um.py').stat().st_size and item['selo_sha256']==sha(program/'um_absoluto_selo.json'),version)
check(item['fonte_dos_pinos']['pinos_bn']['sha256']==sha(pb),'battery provenance')
expected=read(pre['bateria']['path'])['testes']
expected[10]['fontes'][11]=pin(F/'PINO_UM_PY_v418.json')
check(expected==new['testes'],'only version pin may differ')
write(F/'PREFLIGHT_BATERIA.json',dict(initial_preparation='unexpected tests',initial_script=pin(F/'run_post.py'),
    launch_record_at_failure=False,group=tid,pre_only=True,pre_record=pin(pre['path']),old_hash=old_hash[tid],
    new_hash=new_hash[tid],identical_groups=len(old_hash)-1,only_change='testes[10].fontes[11]',verified=True))
for test in read(bat)['testes']:
    if 'pos_selo' not in test['fases']: continue
    for source in test['fontes']:
        check(sha(source['path'])==source['sha256'],test['id'])
check(sha(receipt)==pins['autorizacao_ensaio']['sha256'],'consent changed')
args=py+[R,'--modo','ensaio','--producao','--fase','pos_selo','--versao','v418','--saida',out,'--bancada',L,'--nos',N]
for name,file in [('bateria',bat),('kernel-recibo',kp),('criterios',criteria),('recibo-pre-selo',pre['path']),('cadeia-de-selos',cp)]:
    args.extend(['--'+name,file,'--'+name+'-sha256',sha(file)])
args.extend(['--selo-anterior',base/'um_absoluto_selo.json','--kernel-manifesto-anterior',base/'tgl_kernel_proof_manifest.json'])
write(F/'INPUTS.json',dict(command=list(map(str,args)),generate=list(map(str,gen)),pins=pin(pb),battery=pin(bat),source=pin(__file__),precheck=pin(F/'PREFLIGHT_BATERIA.json')))
tmp=F/'tmp'
tmp.mkdir()
os.environ.update(TMP=str(tmp),TEMP=str(tmp),TMPDIR=str(tmp))
before=snapshot('antes')
no_prior()
check(sha(installed)==pins['bancada_anterior_v415']['sha256'] and sha(R)==pins['esboco_R3_7']['sha256'],'change before run')
write(F/'START.json',dict(start=now(),inputs=pin(F/'INPUTS.json')))
out.parent.mkdir()
check(out.parent.resolve()==out.parent and not out.exists(),'destination')
try:
    rc=run('POST',args)
finally:
    after=snapshot('depois')
write(F/'END.json',dict(end=now(),returncode=rc,outputs=[pin(x) for x in out.glob('RECIBO_SINCRONIZACAO_v418*.json')]))
sys.exit(rc)
