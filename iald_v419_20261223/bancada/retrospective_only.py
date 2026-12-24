from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from benchlib import *

# Read-only previous bytes, independent output. No battery, pre-seal or application.
import ast
R=F/'retrospectiva_v418'
check(not R.exists(),'single use')
context()
mission=project()
record=read(M)
previous=read(P/'PLANO_C1.json')
bt=previous['pinned_inputs']['bateria']
verify(bt)
verify(previous['rehearsal'])
check(read(previous['rehearsal']['path'])['veredito']==previous['rehearsal_result'],'prior scope')
driver=tools()['driver_t12_t14']
reader=module('reader',Path(tools()['esboco_R3_7']['path']))
suite=read(bt['path'])
test,=[x for x in suite['testes'] if x['id']=='T12_T13_T14_ATRATOR']
check(reader.sha_teste(test)==suite['testes_sha256'][test['id']],'test integrity')
for x in test['fontes']:verify(x)
check(test['fontes'][0]['sha256']==driver['sha256'],'driver')
pp=Path(test['fontes'][11]['path'])
check(pp==P/'PINO_UM_PY_v418.json','previous program pin')
prog=read(pp)
check(prog['versao']=='v418' and prog['selo_sha256']==sha(base/'um_absoluto_selo.json') and prog['fonte_dos_pinos']['pinos_bn']['sha256']==sha(P/'PINOS_BN_v418.json'),'v418 pin source')
info=reader.ler_nos(base,'v418')
seal=read(base/'um_absoluto_selo.json')
parameter=prog['um_py']
check(parameter['sha256']==info['um_py']['sha256']==sha(base/'um.py') and parameter['bytes']==(base/'um.py').stat().st_size,'program')
sources=[]
for name in ('um.py','um_absoluto.json','um_absoluto_selo.json','tgl_kernel_proof_manifest.json'):
    item=record['backups'][name]
    check(item['sha256']==sha(item['backup'])==sha(base/name),name)
    if name!='um_absoluto_selo.json':check(sha(base/name)==seal['sha256'][name],name)
    sources.append(pin(base/name))
summary=read(F/'ensaio/RESULTADO.json')
skip,=[t for t in summary['result']['testes'] if t['id']==test['id']]
check(skip['resultado']=='NAO_EXECUTADO' and not skip.get('comando_executado'),'preserve skipped group')
sources += [pin(F/'ensaio/RESULTADO.json'),pin(F/'END.json'),pin(V/'RECIBO_HANDOFF_v419.json'),pin(M),pin(L/'canonical_contracts.json'),pin(N/'um.py'),pin(N/'um_absoluto_selo.json')]
folder=Path(test['fontes'][1]['path']).parent
check(folder==Path(reader.TUNEL_PADRAO)/'F1.ATRATOR','source scope')
old=read(folder/'PREREGISTRO_R1.json')
ad=read(folder/'ADENDO1/PREREGISTRO_ADENDO1_R1.json')
refs=[(e['path'],e['sha256']) for e in old['source_pins'] if Path(e['path']).name!='um.py']+[(e['path'],e['sha256']) for e in ad['reuse']]+[(e[k],e['sha256']) for e in ad['verbatims'] for k in ('source','custody')]
check(all(sha(path)==h for path,h in refs),'frozen input drift')
for index in (2,6,9):
    tree=ast.parse(Path(test['fontes'][index]['path']).read_bytes())
    check(all(node.func.id not in ('eval','exec','__import__','compile') for node in ast.walk(tree) if isinstance(node,ast.Call) and isinstance(node.func,ast.Name)),'unexpected runner')
R.mkdir()
check(R.resolve()==R,'alias')
app=R/'appdata'
app.mkdir()
iso,_,packages=reader.preparar_isolamento(R)
allowed={'PATH','WINDIR','SYSTEMROOT','COMSPEC','PATHEXT','SYSTEMDRIVE','NUMBER_OF_PROCESSORS','PROCESSOR_ARCHITECTURE','PYTHONNOUSERSITE','PYTHONPATH','PYTHONDONTWRITEBYTECODE','PYTHONIOENCODING','APPDATA'}
env={k:v for k,v in reader.ambiente_limpo(app,packages).items() if k.upper() in allowed}
env.update(TMP=str(app),TEMP=str(app),USERPROFILE=str(app),LOCALAPPDATA=str(app),PYTHONSAFEPATH='1')
probe=subprocess.run([sys.executable,'-B','-X','utf8','-c','import numpy,scipy.linalg'],cwd=app,env=env,capture_output=True)
check(probe.returncode==0,'runner dependencies unavailable')
cmpfile=R/'comparacao.json'
cmd=PY+[driver['path'],str(folder),str(R/'copias'),str(cmpfile),str(pp),str(base),parameter['sha256'],str(parameter['bytes'])]
write(R/'START.json',dict(mission=mission,started=now(),mode='retrospective_only',program_executed=False,sources=sources,files=test['fontes'],test_hash=reader.sha_teste(test),cmd=cmd,launcher=iso['lancador'],reference_count=len(refs),historical_preseal=False))
r=subprocess.run(cmd,cwd=R,env=env,capture_output=True)
write(R/'execucao.log',r.stdout+b'\n--- STDERR ---\n'+r.stderr)
write(R/'END.json',dict(finished=now(),code=r.returncode,log=pin(R/'execucao.log'),start=pin(R/'START.json'),result=pin(cmpfile) if cmpfile.exists() else None))
for item in sources+test['fontes']:verify(item)
check(all(sha(path)==h for path,h in refs),'frozen inputs changed')
doc=read(cmpfile)
runs=doc.get('runs',{})
for name,row in runs.items():
    check(Path(row['log']).resolve().is_relative_to(R) and sha(row['log'])==row['log_sha256'],name)
result={name:{key:row.get(key) for key in ('exit','passa','n_mismatch','max_abs_diff','A6')} for name,row in runs.items()}
ok=(r.returncode==0 and doc.get('veredito')=='PASSA' and len(runs)==3 and all(m['passa'] and m['exit']==0 and m['n_mismatch']==0 for m in result.values()))
write(R/'EVIDENCIA.json',dict(escopo='[REAL] Reprodução retrospectiva na cópia selada v418 em data posterior à v419. Sem efeito no histórico ou na autorização de produção.',grupo=test['id'],base='v418',driver=driver,bateria_base=bt,pino_base=pin(pp),resultado_driver=pin(cmpfile),log=pin(R/'execucao.log'),end=pin(R/'END.json'),veredito_driver=doc.get('veredito'),codigo_saida=r.returncode,resultado_comparado=result,passou=ok,manifesto_producao_inalterado=True,recibo_historico_pre_selo=False,autorizacao_b23=False,registro_pos_selo=skip['resultado'],fontes_inalteradas=True))
print(r.returncode,doc.get('veredito'),result,flush=True)
check(ok,'retrospective failed, no retry')

