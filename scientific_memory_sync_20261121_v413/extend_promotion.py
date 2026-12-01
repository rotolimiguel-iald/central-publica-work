import hashlib,json
from pathlib import Path
from session_ops import W,ACTOR,call,save
approval=W/'PROMOTION_ORDER.txt'
def pin(p):return {'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
a=approval.read_text(encoding='utf-8')
assert 'promoção para caminhos DEFINITIVOS da release inativa v413' in a
p=call('project',False)
save('PROMOTION_SESSION_PROJECT.json',p)
p=call('project')
r=call('extend',actor=ACTOR,expected_revision=p['receipt']['revision'],projection_sha256=p['projection_sha256'],event_id='v413-extend-promotion-activation',reason='Ordem atual de promover a release inativa. CAS posterior ao aceite dos pinos definitivos pelo parent.',sources=[pin(approval)],requirements=[{'id':'promotion','criterion':'Materializar os 16 arquivos pinados nos destinos definitivos da release v413 inativa, verificar 13 documentos e todos os trechos UTF8/linhas/hashes, três modos e preservação; entregar VERIFY_FINAL_PATHS.json para revisor distinto. ACTIVE intocado.','depends_on':['staging']},{'id':'activation','criterion':'Somente após aceite independente de promotion pelo parent: ativação pela API existente com baseline/CAS e verificação em processo novo. Não executar durante materialização.','depends_on':['promotion']}])
save('PROMOTION_EXTENSION.json',r)
p=call('project')
r=call('claim',actor=ACTOR,expected_revision=p['receipt']['revision'],projection_sha256=p['projection_sha256'],event_id='v413-promotion-claim',task_id='promotion',lease_seconds=14400)
save('PROMOTION_CLAIM.json',r)
p=call('project');t=next(t for t in p['projection']['active'] if t['id']=='promotion')
save('PROMOTION_PREFLIGHT.json',call('check',actor=ACTOR,expected_revision=p['receipt']['revision'],projection_sha256=p['projection_sha256'],task_id='promotion',lease_id=t['lease']['id']))
print(json.dumps({'revision':p['receipt']['revision'],'task_id':t['id'],'lease':t['lease']},ensure_ascii=False))
