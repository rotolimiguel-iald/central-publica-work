"""Create staging handoff only. No production promotion or acceptance."""
import copy,json,hashlib
from pathlib import Path
from session_ops import W,REF,ACTOR,call,save
def read(p):return json.loads(p.read_bytes())
def pin(p):
    b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
p=call('project');t=p['projection']['active'][0]
save('FINAL_PREFLIGHT_RECOVERY.json',call('check',actor=ACTOR,expected_revision=p['receipt']['revision'],projection_sha256=p['projection_sha256'],task_id='staging',lease_id=t['lease']['id']))
prep=read(next(W.glob('PREPARATION_*.json')));base=read(W/'BASELINE_PRODUCTION.json');verify=read(W/'VERIFY_STAGING.json')
assert verify['status']=='PASS' and verify['generation']==base['check']['sealed_generation']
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
plan={'status':'PLAN_ONLY_PARENT_REVIEW_PENDING','release':'v413','epoch':epoch,'generation':prep['generation'],'destination':str(target),'active':base['check']['active_pin'],'files':files,'final_manifest_candidate':pin(W/'MANIFEST_FINAL_CANDIDATE.json'),'path_changes':14,'independent_review':'PENDING','scope_source':'ORIGINAL.txt','activation_api':{'function':'iald_orchestrator.canonical_memory.activate_release','directory':str(target),'unit':'F0.3.MEMORIA_CIENTIFICA_SYNC','member':ACTOR['id'],'expected_active_sha256':base['check']['active_pin']['sha256']},'steps':['Obter revisão independente real deste staging e plano; construtor não aceita.','Encaminhar plano e triagem ao parent; preservar a suspensão de conteúdo operacional de risco. Revalidar claim e preflight.','Revalidar todos os originais, pinos de código, baseline e ausência de destino; divergência exige conciliação, nunca trocar baseline para vencer conflito.','Materializar os 16 arquivos em release inativa nos destinos listados, com manifesto remapeado; não sobrescrever release divergente.','Revalidar integralmente 13 fontes UTF8, todos os trechos e coordenadas de linha, hashes, índice SQLite e três modos nos caminhos definitivos; emitir novo recibo de preparação definitivo e revisão distinta desses bytes. O recibo de staging não é recibo definitivo.','Somente após autorização e revisão: activate_release com expected_active_sha256 original, lock/CAS e backup imediato de bytes.','Em processo novo conferir CURRENT, geração recebida, manifesto e preservação; emitir DELIVERY_TECHNICAL_R1.json no esquema da fila.'],'scope':'Plano não executado. Nenhuma autorização implícita nem reescrita de originais.'}
save('PROMOTION_PLAN.json',plan)
p=call('project')
evidence=[{k:v for k,v in pin(W/n).items() if k!='bytes'} for n in ('VERIFY_STAGING.json','PROMOTION_PLAN.json','PRESERVATION.json','DAMAGE_R1.json')]
result=call('submit',actor=ACTOR,expected_revision=p['receipt']['revision'],projection_sha256=p['projection_sha256'],event_id='v413-staging-recovery-submitted',task_id='staging',lease_id=t['lease']['id'],evidence=evidence)
save('SUBMISSION.json',result)
print(result['receipt']['revision'],pin(W/'PROMOTION_PLAN.json'))