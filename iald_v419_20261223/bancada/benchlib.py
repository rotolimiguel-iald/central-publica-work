from pathlib import Path
import sys, json, hashlib, os, importlib.util, datetime, subprocess, time
if not (sys.flags.isolated and sys.dont_write_bytecode):
    raise SystemExit("Use python -I -B -X utf8")
F=Path(__file__).resolve().parent
work=Path('C:/IALD/Central de Patentes/work')
W=work/'iald_v419_20261223'
C=work.parent
N=Path('C:/IALD/Artigo/Haja_Luz/A Ponte e o Um/Nós')
L=Path('C:/IALD/Bancada_Um')
P=work/'iald_v418_20261217/bancada'
D=work/'iald_v417_20261214/bancada/R3_8'
V=work/'cadeia_de_selo/v419'
Y=V.parent/'v415/bancada/gerar_kernel_recibo_e_criterios_v415.py'
M,=V.glob('APLICADO_AO_CANONICO_*.json')
base=F/'base_v418'
Q=Path('C:/t/k419/rodada')
PY=[sys.executable,'-I','-B','-X','utf8']
def check(ok,reason):
    if not ok: raise ValueError(str(reason))
check(F==W/'bancada' and F.resolve()==F and W.resolve()==W,'scope')
def strict(items):
    d=dict(items)
    check(len(d)==len(items),'duplicate keys')
    return d
def read(p):return json.loads(Path(p).read_bytes(),object_pairs_hook=strict)
def digest(data):return hashlib.sha256(data).hexdigest()
def sha(p):
    with Path(p).open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def pin(p):return dict(path=str(p),sha256=sha(p),bytes=Path(p).stat().st_size)
def verify(obj):
    p=Path(obj['path'])
    check(sha(p)==obj['sha256'] and ('bytes' not in obj or obj['bytes']==p.stat().st_size),p)
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def write(p,obj):
    if not isinstance(p,Path):p=F/p
    check(p.is_relative_to(F) and p.resolve()==p and p.relative_to(F).parts[0].lower()!='review' and not p.exists(),p)
    data=obj if isinstance(obj,bytes) else (json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode('utf8')
    check(len(data)>0,'empty')
    tmp=p.with_name(p.name+'.part')
    with tmp.open('xb') as f: f.write(data)
    check(sha(tmp)==digest(data),tmp)
    tmp.rename(p)
    check(sha(p)==digest(data),p)
def module(name,p):
    spec=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(spec)
    sys.modules[name]=m
    spec.loader.exec_module(m)
    return m
def project():
    original=sha(W/'ORIGINAL.txt')
    task=read(W/'CLAIM_update.json')['task']
    req=json.dumps(dict(operation='project',reference=str(W/'SESSION_REFERENCE.json'))).encode()
    r=subprocess.run(PY+['C:/IALD/MEMORIA_IALD/mission_cli.py'],input=req,capture_output=True,check=True)
    obj=json.loads(r.stdout)['result']
    p=obj['projection']
    item,=[it for it in p['active'] if it['id']=='update']
    check(p['objective_sha256']==original and not p['hold'] and item['status']=='working' and item['lease']==task['lease'] and item['lease']['expires_at']>time.time() and item['criterion']==task['criterion'],'mission changed')
    return dict(revision=p['revision'],projection_sha256=obj['projection_sha256'],objective_sha256=original,checked_at=now(),lease_verified_by_read_only_projection=True)
def tools():
    data=read(work/'iald_v416_20261201/bancada/R2/insumos/PINOS_PREPARACAO_v416.json')['tools']
    for key,o in data.items():
        verify(o)
        check(read(P/'PINOS_BN_v418.json')[key]==o,key)
    return data
def board():
    last='0'*64
    selected={}
    sync=[]
    for line in Path('C:/IALD/PROGRAMA_IALD/eventos.jsonl').read_text('utf8').splitlines():
        if not line.strip():continue
        e=json.loads(line,object_pairs_hook=strict)
        raw=json.dumps({k:v for k,v in e.items() if k!='hash'},ensure_ascii=False,sort_keys=True).encode('utf8')
        check(e['anterior']==last and e['hash']==digest(raw),'event chain')
        last=e['hash']
        if e['seq'] in (1791,1809,1811,1937,1939,1967,1968):selected[str(e['seq'])]=last
        if e['seq']==1809:check(e==read(D/'PRE418/ACEITE.json'),'decision')
        if e['tipo']=='SINCRONIZACAO_BANCADA' and e['dados'].get('versao') in ('v418','v419'):
            sync.append([e['seq'],e['dados']['versao'],e['quem']])
    check(len(selected)==7,'missing board evidence')
    return dict(through=e['seq'],hash=last,selected=selected,sync=sync)
def bn():
    sys.path.insert(0,str(C/'tools'))
    from custodia_g1 import fatos
    from custodia_g1.caminhos import Caminhos
    result={}
    for version in ('v418','v419'):
        receipts,problems=fatos.recibos_bn_resolvidos(Caminhos({}),version)
        result[version]=dict(found=sorted(receipts),problems=problems)
    return result
def context():
    check(not (V/'PINO_RECIBO_PRE_SELO_v419.json').exists() and not (V/'bateria_pre_selo').exists() and not (V/'bateria_pos_selo').exists(),'reconcile existing evidence')
    check(read(M)['pino_recibo_pre_selo']['ok'] is False,'pre-seal state')
    live=read(L/'canonical_contracts.json')
    ad=read(P.parent/'CICLO_C1/ADENDO_CICLO.json')
    for key in ('base','backup','prior','review','parent','handoff','adendo'):verify(ad[key])
    check(live['deployment_id']==read(P/'PLANO_C1.json')['installed_deployment'] and live['canonical']['version']=='v415','live base changed')
    check('extensions' not in live and not (L/'CONTRATO_CANONICO_B23.md').exists(),'reconcile keys/contract')
    return live
def run(label,cmd):
    r=subprocess.run(list(map(str,cmd)),cwd=F,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    write(label+'.log',r.stdout or b'empty output\n')
    print(label,r.returncode,r.stdout.decode('utf8','replace')[-1050:],flush=True)
    check(not r.returncode,label)

