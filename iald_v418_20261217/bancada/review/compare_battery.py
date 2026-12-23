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
def battery():
    old=read(match(pre['bateria']))
    current=read(bat)
    oldtest={t['id']:t for t in old['testes']}
    post={t['id']:t for t in current['testes'] if 'pos_selo' in t['fases']}
    pins=read(pb)
    refs=[v for v in pins.values() if type(v)==dict and 'path' in v]
    for ref in refs: match(ref)
    for key,p in {'bancada_anterior_v415':manifest,'esboco_R3_7':tool,'kernel_recibo':kp,'criterios':cp,'recibo_pre_selo':raw,
          'pino_recibo_pre_selo':pp,'cadeia_de_selos':Path(pre['cadeia_de_selos']['path']),'selo_anterior_v417':B/'base_v417/um_absoluto_selo.json',
          'kernel_manifesto_anterior_v417':B/'base_v417/tgl_kernel_proof_manifest.json','instalacao':inst,'autorizacao_ensaio':W/'BENCH_ACEITE.json'}.items():
        require(Path(pins[key]['path'])==p,key)
    require(pins['evento_c1'] is None,'unexpected event')
    consent=read(W/'BENCH_ACEITE.json')
    require(consent['preparador']!=consent['revisor'] and consent['resposta']=='Autorizo a preparação e o ensaio pós-selo','scope')
    for battery in (old,current):
        require(len(battery['testes'])==len(battery['testes_sha256'])==14 and
            {t['id']:canonical(t) for t in battery['testes']}==battery['testes_sha256'],'test hashes')
    tid='T12_T13_T14_ATRATOR'
    require([t['id'] for t in old['testes']]==[t['id'] for t in current['testes']] and set(post)==oldtest.keys()-{tid},'phases')
    old_pin=Path(pre['bateria']['path']).parent/'PINO_UM_PY_v417.json'
    a=oldtest[tid]
    require(a['fases']==['pre_selo'] and pin(old_pin) in a['fontes'],'pre-only')
    a['fontes']=[pin(pv) if x==pin(old_pin) else x for x in a['fontes']]
    require(old['testes']==current['testes'],'unexpected battery change')
    for t in current['testes']:
        for f in t['fontes']:match(f)
    p=read(pv)
    require(p['versao']=='v418' and p['um_py']['sha256']==sha(Q/'um.py')==current['pinos_da_versao']['um_py_sha256']
            and sha(Q/'um_absoluto_selo.json')==p['selo_sha256']==current['pinos_da_versao']['selo_sha256']
            and match(p['fonte_dos_pinos']['pinos_bn'])==pb,'battery source')
    waiver=read(dec)
    require(sha(D.parent/waiver['ordem'])==waiver['ordem_sha256'] and waiver['versao']=='v418','waiver')
    pilot=read(W/'pilot/INDEX.json')
    require(pilot['identity']['source_sha256']==p['um_py']['sha256'] and pilot['identity']['release']=='v418'
            and pilot['identity']['commit']==read(H/'app/PEDIDO_APP_v418.json')['commit_espelho'],'pilot candidate')
    return dict(fontes=[pin(x) for x in [pb,pv,bat,old_pin,dec,W/'BENCH_ACEITE.json',W/'pilot/INDEX.json',D/'bancada_custodia_14dez/002_CUSTODIA.md',
                 D.parent/'tools/custodia_g1/quadro.py',D.parent/'tools/custodia_g1/fatos.py']],pinos=len(refs),
        hashes_por_bateria=14,comparacao='Só a referência de versão do T12_T13_T14_ATRATOR foi trocada. A fase desse teste é pre_selo.',
        testes_pos_selo=list(post),fontes_conferidas=sum(len(t['fontes']) for t in current['testes']),
        somente_ensaio=True,piloto='Identidade do índice de preparo. Sem medição de carregamento em RAM.')
if __name__=='__main__':
    result=battery()
    put('BATERIA_CONFERIDA.json',result)
    print(result['pinos'],result['fontes_conferidas'],len(result['testes_pos_selo']))
