import hashlib,json
from pathlib import Path
from session_ops import W,ACTOR,call,save
approval=W.parent/'iald_v411_20261113'/'OPERATOR_ACTIVATION_APPROVAL.json'
def pin(p):return {'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
a=json.loads(approval.read_bytes())
assert a['response']=='Autorizo a ativação completa da v411' and 'write_and_activate_reviewed_queue_v411' in a['scope']
p=call('project',False)
save('PROMOTION_SESSION_PROJECT.json',p)
p=call('project')
r=call('extend',actor=ACTOR,expected_revision=p['receipt']['revision'],projection_sha256=p['projection_sha256'],event_id='v411-extend-promotion-activation',reason='Aceite humano específico recebido. Materializar somente; CAS exige GO posterior do parent após revisão independente dos caminhos definitivos.',sources=[pin(approval)],requirements=[{'id':'promotion','criterion':'Materializar os 16 arquivos pinados nos destinos definitivos da release v411 inativa, verificar 13 documentos e todos os trechos UTF8/linhas/hashes, três modos e preservação; entregar VERIFY_FINAL_PATHS.json para revisor distinto. ACTIVE intocado.','depends_on':['staging']},{'id':'activation','criterion':'Somente após aceite independente de promotion e GO explícito posterior do parent: ativação pela API existente com baseline/CAS e verificação em processo novo. Não executar durante materialização.','depends_on':['promotion']}])
save('PROMOTION_EXTENSION.json',r)
p=call('project')
r=call('claim',actor=ACTOR,expected_revision=p['receipt']['revision'],projection_sha256=p['projection_sha256'],event_id='v411-promotion-claim',task_id='promotion',lease_seconds=14400)
save('PROMOTION_CLAIM.json',r)
p=call('project');t=next(t for t in p['projection']['active'] if t['id']=='promotion')
save('PROMOTION_PREFLIGHT.json',call('check',actor=ACTOR,expected_revision=p['receipt']['revision'],projection_sha256=p['projection_sha256'],task_id='promotion',lease_id=t['lease']['id']))
print(json.dumps({'revision':p['receipt']['revision'],'task_id':t['id'],'lease':t['lease']},ensure_ascii=False))
