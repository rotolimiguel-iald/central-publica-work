from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from benchlib import *

# Based on the component harness ensaio_v417.py. This is not the official CLI
# or a recovery reader. A measured history is kept apart from pre-seal evidence.
X=F/'sandbox'
A=X/'B22'
B=X/'v419'
out=F/'ensaio'
one=F/'START.json'
check(not one.exists() and not out.exists(),'single use only')
live=context()
check(not board()['sync'],'reconcile new events')
T=tools()
pins=read(F/'PINOS_BN_v419.json')
for obj in pins.values():
    if isinstance(obj,dict) and 'path' in obj:verify(obj)
for obj in read(F/'T17_INPUT.json')['pins']+read(F/'DELTA.json')['sources']:verify(obj)
su=read(F/'PREFLIGHT_BATERIA.json')['suites'][1]
verify(su['suite'])
verify(su['program_pin'])
kp=Path(pins['kernel_recibo']['path'])
cp=Path(pins['criterios']['path'])
s=Path(su['suite']['path'])
tool=Path(T['esboco_R3_7']['path'])
r=module('r37_component',tool)
for obj in (A,B,out,s,kp,cp,X/'v415'):
    check(obj.resolve()==obj and obj.is_relative_to(F),obj)
for d in (A,B,X/'v415'):
    for e in d.rglob('*'):
        check(e.resolve()==e and (e.is_dir() or e.stat().st_nlink==1),e)
check(not A.samefile(L) and not B.samefile(N),'physical scope')
canonical,_=r.carregar_canonical(A)
before=r.estado_anterior(A,canonical)
check(before['estado_do_contrato_instalado']=='OK','stale copy')
info=r.ler_nos(B,'v419')
check(info['um_py']['sha256']==sha(N/'um.py') and info['selo']['sha256']==sha(N/'um_absoluto_selo.json'),'target')
history=read(F/'HISTORICO.json')
verify(history['chain'])
cad=r.carregar_cadeia_de_selos(history['chain']['path'],history['chain']['sha256'])
r.conferir_cadeia_com_a_bancada(cad,before)
r.conferir_cadeia_com_o_fim(cad,'v419',info['um_py']['sha256'],info['selo']['sha256'],info['kernel']['sha256'],'copy')
check([x['pre'] for x in history['history']]==[False,False,True,False],'pre-seal')
suite,_,_=r.carregar_bateria(s,sha(s),'ensaio','pos_selo',True)
r.conferir_pinos_da_versao(suite,info,'v419')
for t in suite['testes']:
    for src in t['fontes']:verify(src)
for src in suite['copias']:verify(dict(src,path=src['de']))
criteria=r.carregar_criterios(cp,sha(cp),'v419')
drift=r.sonda_pos_selo_em_ram(A,canonical,before,info)
check(drift['recusou'] and drift['codigo']=='PIN_CHANGED','stale pin control')
stamp=time.strftime('%Y%m%d_%H%M%S')
man,contract,label,g=r.regenerar(A,before,info,'v419',None,sha(tool),sha(s),'ensaio',False,stamp,None,False)
check(man['sincronizacao']['recibo_pre_selo_sha256'] is None and man['sincronizacao']['evento_c1'] is None and man['sincronizacao']['gate_effect']=='NONE','no authority')
check(man['contracts']==live['contracts'] and man['sources']==read(A/'canonical_contracts.json')['sources'] and set(man)==set(live),'policy or key drift')
check(len(man['code'])==len(live['code'])+1 and all(x in man['code'] for x in live['code']),'code drift')
check(not (V/'bateria_pos_selo').exists(),'earlier run')
mission=project()
out.mkdir()
stage=out/'raiz'
candidate,_=r.montar_staging(A,man,stage,r.json_bytes(man),(label,contract))
identity=r.conferir_repinagem(canonical,candidate,info,'v419','ensaio_pos_selo_em_copia')
copies=r.copiar_testes(suite,stage)
ctx=dict(py=sys.executable,raiz=str(stage),candidate=str(candidate),nos=str(B),versao='v419',
         recibos=str(out/'recibos'),tunel=str(r.TUNEL_PADRAO),saida=str(out),rotulo='V'+stamp,
         kernel_recibo=str(kp),kernel_recibo_sha256=sha(kp),um_py_path=info['um_py']['path'],
         um_py_sha256=info['um_py']['sha256'],um_py_bytes=info['um_py']['bytes'],selo_sha256=info['selo']['sha256'])
check(Path(candidate).resolve().is_relative_to(out) and Path(candidate)!=L,'staging')
write(one,dict(time=now(),mission=mission,mode='OFFLINE_COMPONENTS_ONLY',sandbox=True,production=False,
               tool=pin(tool),script=pin(Path(__file__)),battery=pin(s),pins=pin(F/'PINOS_BN_v419.json'),
               candidate=pin(candidate/'canonical_contracts.json'),chain=history['chain'],pre_seal_receipt=None,event=None))
print('Starting single offline battery',flush=True)
try:
    result=r.rodar_bateria(suite,ctx,out/'recibos','ensaio','pos_selo',True,None,info,copies,criteria)
    write(out/'RESULTADO.json',dict(scope='OFFLINE_COMPONENTS_ONLY',start=pin(one),generation=g,identity=identity,stale_control=drift,
                                   sandbox=True,production=False,pre_seal_receipt=None,event=None,service_probes=[],result=result))
    write('END.json',dict(time=now(),start=pin(one),result=pin(out/'RESULTADO.json'),verdict=result['veredito']))
    print([(item['id'],item['resultado']) for item in result['testes']],flush=True)
except Exception as exc:
    write('ERROR.json',dict(time=now(),start=pin(one),error=type(exc).__name__,retry=False))
    raise
check(result['veredito']=='BATERIA_PASSA','offline component failure')

