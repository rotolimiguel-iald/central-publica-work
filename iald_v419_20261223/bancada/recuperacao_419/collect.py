"""Collect a review fixture. Original files and live service are never written."""
import hashlib,json,sys,os
from pathlib import Path
D=Path(__file__).resolve().parent
B=D.parent
W=B.parent
WORK=W.parent
assert D==Path('C:/IALD/Central de Patentes/work/iald_v419_20261223/bancada/recuperacao_419') and not sys.flags.optimize
old=WORK/'iald_v417_20261214/bancada/R3_8'
prev=WORK/'iald_v418_20261217/bancada'
def j(p):return json.loads(Path(p).read_bytes())
def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def put(p,raw):
    assert raw and p.resolve()==p and p.is_relative_to(D)
    if p.exists():
        assert p.read_bytes()==raw
        return
    temp=p.with_name(p.name+'.part')
    with temp.open('xb') as f:f.write(raw)
    assert temp.read_bytes()==raw
    temp.rename(p)
def save(p,x):put(p,(json.dumps(x,ensure_ascii=False,indent=2,sort_keys=True)+'\n').encode())
def pin(p):return dict(path=str(p),sha256=sha(p),bytes=Path(p).stat().st_size)
def checked(o):
    p=Path(o['path'])
    assert sha(p)==o['sha256'] and p.stat().st_size==o.get('bytes',p.stat().st_size),p
    return p
def collect():
    out=D/'fixture'
    out.mkdir(exist_ok=True)
    idx={}
    def take(name,p):
        p=Path(p)
        assert name not in idx
        put(out/name,p.read_bytes())
        idx[name]=pin(p)
    entry=j(B/'ENTREGA.json')
    sources={Path(o['path']):o for o in entry['evidence']}
    def retained(name,p):take(name,checked(sources[p]))
    for f in ['ORIGINAL.txt','ACEITE_OPERADOR_v419.txt']:take(f,W/f)
    for f in ['BASE_B22_BYTES.json','PLANO_C1.json','HISTORICO.json','CADEIA_V415_V418.json','CADEIA_V415_V419.json','PINOS_BN_v419.json','DELTA.json','START.json','END.json','CONFERENCIA.json','BATERIA_VINCULO_v419.json','PINO_UM_PY_v419.json']:
        retained(f,B/f)
    for name,p in {'post.json':'ensaio/RESULTADO.json','suite.json':'sandbox/BATERIA_VINCULO_v419.json','base_copy.json':'sandbox/B22/canonical_contracts.json','t17.json':'kernel/KERNEL_RECIBO_v419.json','criteria.json':'vinculo/CRITERIOS_v419.json','retro.json':'retrospectiva_v418/EVIDENCIA.json','comparison.json':'retrospectiva_v418/comparacao.json','retro_start.json':'retrospectiva_v418/START.json','retro_end.json':'retrospectiva_v418/END.json'}.items():
        retained(name,B/p)
    take('candidate.json',checked(j(B/'START.json')['candidate']))
    plan=j(B/'PLANO_C1.json')
    for i,item in enumerate(plan['retrospective']['comparisons'],12):
        for key in ('archive','copy','log'):take(str(i)+'_'+key,checked(item[key]))
    take('driver.py.txt',checked(j(out/'retro.json')['driver']))
    take('v418_pin.json',checked(j(out/'retro.json')['pino_base']))
    take('v418_suite.json',checked(j(out/'retro.json')['bateria_base']))
    res=j(B/'HISTORICO.json')
    for item in res['history']:
        v=item['target']
        take(v+'_install.json',checked(item['installation']))
        take(v+'_waiver.json',checked(item['publication_decision']))
        dec=j(out/(v+'_waiver.json'))
        take(v+'_order.txt',checked(dict(path=str(WORK.parent/dec['ordem']),sha256=dec['ordem_sha256'])))
    take('pre418_pin.json',WORK/'cadeia_de_selo/v418/PINO_RECIBO_PRE_SELO_v418.json')
    take('pre418.json',checked(res['regular_pre_v418']))
    take('pre418_chain.json',checked(j(out/'pre418_pin.json')['cadeia_de_selos']))
    for item in j(out/'CADEIA_V415_V419.json')['elos']:
        v=item['versao']
        for k in ('um_py','selo','kernel_manifesto'):
            take(v+'_'+k,checked(item[k]))
    for v,root in [('v418',B/'base_v418'),('v419',B/'sandbox/v419')]:
        take(v+'_core',checked({'path':str(root/'um_absoluto.json'),'sha256':j(out/(v+'_selo'))['sha256']['um_absoluto.json']}))
    for k in ['audit_log','build_full_log']:take(k,checked(j(out/'t17.json')[k]))
    take('chain_policy.md',checked(plan['management_rule']))
    take('delivery.json',B/'ENTREGA.json')
    save(D/'LOCK.json',idx)
    print('fixture',len(idx),sha(D/'LOCK.json'))
if __name__=='__main__':collect()

