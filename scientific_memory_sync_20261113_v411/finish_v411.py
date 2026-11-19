"""Create staging handoff only. No production promotion or acceptance."""
import copy,json,hashlib
from pathlib import Path
from session_ops import W,REF,ACTOR,call,save
def read(p):return json.loads(p.read_bytes())
def pin(p):
    b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
p=call('project');t=p['projection']['active'][0]
save('FINAL_PREFLIGHT.json',call('check',actor=ACTOR,expected_revision=p['receipt']['revision'],projection_sha256=p['projection_sha256'],task_id='staging',lease_id=t['lease']['id']))
prep=read(next(W.glob('PREPARATION_*.json')));base=read(W/'BASELINE_PRODUCTION.json');verify=read(W/'VERIFY_STAGING.json')
assert verify['status']=='PASS' and verify['generation']==base['check']['sealed_generation']
parent=read(W.parent/'iald_v411_20261113'/'QUEUE_READONLY_CHECK.json')
assert parent==base['check']
src=Path(prep['target']);epoch=prep['epoch'];active=Path(base['check']['active_pin']['path']);target=active.parent/'releases'/epoch
assert pin(active)==base['check']['active_pin'] and not target.exists()
manifest=read(src/'manifest.json');final=copy.deepcopy(manifest);root=target/'snapshots'/epoch
final['snapshot_root']=str(root)
for d in final['documents']:d['path']=str(root/d['name'])
save('MANIFEST_FINAL_CANDIDATE.json',final)
files=[]
for f in sorted(src.rglob('*')):
    if f.is_file() and '.bak_' not in f.name:
        item=pin(f);item['relative_path']=str(f.relative_to(src));item['destination']=str(target/f.relative_to(src));item['planned_sha256']=pin(W/'MANIFEST_FINAL_CANDIDATE.json')['sha256'] if f.name=='manifest.json' else item['sha256'];files.append(item)
assert len(files)==16
plan={'status':'PLAN_ONLY_OPERATOR_GATE_REQUIRED','release':'v411','epoch':epoch,'generation':prep['generation'],'destination':str(target),'active':base['check']['active_pin'],'files':files,'final_manifest_candidate':pin(W/'MANIFEST_FINAL_CANDIDATE.json'),'path_changes':14,'independent_review':'PENDING','operator_authorization':'PENDING','activation_api':{'function':'iald_orchestrator.canonical_memory.activate_release','directory':str(target),'unit':'F0.3.MEMORIA_CIENTIFICA_SYNC','member':ACTOR['id'],'expected_active_sha256':base['check']['active_pin']['sha256']},'steps':['Obter revisão independente real deste staging e plano; construtor não aceita.','Aguardar autorização humana específica da escrita Chatgpt, vinculada aos pinos; claim e preflight atuais.','Revalidar todos os originais, pinos de código, baseline e ausência de destino; divergência exige conciliação, nunca trocar baseline para vencer conflito.','Materializar os 16 arquivos em release inativa nos destinos listados, com manifesto remapeado; não sobrescrever release divergente.','Revalidar integralmente 13 fontes UTF8, todos os trechos e coordenadas de linha, hashes, índice SQLite e três modos nos caminhos definitivos; emitir novo recibo de preparação definitivo e revisão distinta desses bytes. O recibo de staging não é recibo definitivo.','Somente após autorização e revisão: activate_release com expected_active_sha256 original, lock/CAS e backup imediato de bytes.','Em processo novo conferir CURRENT, geração recebida, manifesto e preservação; emitir DELIVERY_TECHNICAL_R1.json no esquema da fila.'],'scientific_scope':pin(W/'H0DN_SCOPE.json'),'scope':'Plano não executado. Nenhuma autorização implícita nem reescrita de originais. Respostas que apresentem H0DN devem carregar o par e as ressalvas do arquivo de escopo; recuperação parcial sozinha não garante essa composição.'}
save('PROMOTION_PLAN.json',plan)
receipts=[W/n for n in ('VERIFY_STAGING.json','PRESERVATION.json','PROMOTION_PLAN.json','PREFLIGHT.json','FINAL_PREFLIGHT.json','H0DN_SCOPE.json','NO_NEW_LEAN_AUDIT.json')]+[next(W.glob('PREPARATION_*.json'))]
inputs=[W/'ORIGINAL.txt',W/'INIT_REQUEST.json',W.parent/'custodia_v411_13nov'/'ORDEM_013_release_v411_do_app.md',W.parent/'scientific_memory_sync_20261013'/'scientific_memory_sync.py',W.parent/'scientific_memory_sync_20261106_v409'/'stage_v409.py',W.parent/'scientific_memory_sync_20261106_v409'/'finish_staging.py',W/'stage_v411.py',W/'finish_v411.py']
summary={'status':'STAGING_VERIFIED_NOT_ACTIVATED','release':'v411','builder':ACTOR,'reference':REF,'epoch':epoch,'generation':prep['generation'],'documents':prep['documents'],'chunks':prep['chunks'],'stage_manifest':pin(src/'manifest.json'),'stage_index':pin(src/'index.sqlite3'),'initial_check':base['check'],'production_observed':read(W/'PRESERVATION.json'),'receipts':[pin(f) for f in receipts],'inputs':[pin(f) for f in inputs],'pending':['Revisão independente real','Autorização específica de escrita Chatgpt','Verificação nos caminhos definitivos e ativação CAS: não executadas'],'init_recovery':'Hardlink inicialmente recusado no sandbox; mesma operação INIT_REQUEST.json executada com escalonamento autorizado, mesmo request_id persistido, sem duplicar inscrição.','limits':['Verificação documental, sem executar um.py/Lean, provedores ou reinício.','13 originais integrais preservados; trechos de recuperação são parciais e não garantem automaticamente o par H0DN em toda resposta futura.','Mapa e memórias alheias não escritos, conforme escopo exclusivo desta subtarefa.'],'claim_event':1622}
save('STAGING_R1.json',summary)
p=call('project')
r=call('submit',actor=ACTOR,expected_revision=p['receipt']['revision'],projection_sha256=p['projection_sha256'],event_id='v411-staging-submitted',task_id='staging',lease_id=t['lease']['id'],evidence=[{k:v for k,v in pin(f).items() if k!='bytes'} for f in (W/'STAGING_R1.json',W/'PROMOTION_PLAN.json')])
save('SUBMISSION.json',r)
print(json.dumps({'status':summary['status'],'documents':prep['documents'],'chunks':prep['chunks'],'stage':pin(W/'STAGING_R1.json'),'plan':pin(W/'PROMOTION_PLAN.json'),'revision':r['receipt']['revision']},ensure_ascii=False))
