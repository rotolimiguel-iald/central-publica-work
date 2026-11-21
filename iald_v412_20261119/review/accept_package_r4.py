import json,sys
from pathlib import Path
w=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(w))
import mission as m
review=w/'review'
actor='codex-bancada-v412-revisor-app'
c=Path(m.read(w/'CANDIDATE_REFERENCE.json')['directory'])
proj=m.project()
task=next(t for t in proj['projection']['active'] if t['id']=='package')
assert task['status']=='review_pending' and task['submitted_by']!=actor and not proj['projection']['hold']
pins=m.read(review/'PLAN_COUNT_R1.json')['pins']
assert all(m.sha(c/p)==v for p,v in pins.items())
for e in task['evidence']: assert m.sha(e['path'])==e['sha256']
alias=c/'SESSION_REFERENCE.json'
assert alias.read_bytes()==(w/'SESSION_REFERENCE.json').read_bytes()
o=m.read(w/'OPENAI_ADMISSION.json')
assert o['source']==m.evidence(m.R/'iald_web_server.py') and o['release']['manifest_sha256']==pins['package/release.json']
for group in ['requests','previous_requests']:
    rows={r['plan']:r for r in o[group]}
    assert set(rows)=={'gratuito','assinante','operador'}
    assert not rows['gratuito']['admitted'] and all(rows[p]['complete'] and rows[p]['input']+rows[p]['output']<=rows[p]['window'] for p in ['assinante','operador'])
assert o['previous_release']['release']=='v411' and o['generation_calls']==0
report=review/'PARECER_FINAL_PACKAGE_R4.json'
m.write_new(report,dict(status='PASS_DATA_ONLY_WITH_LEGACY_FREE_OPENAI_REFUSAL',reviewer=actor,identity=o['release'],pins=pins,receipt_sources=[m.evidence(p) for p in (review/'PUBLIC_R1.json',review/'PLAN_COUNT_R1.json',review/'PARECER_R4_REV4.json',w/'OPENAI_ADMISSION.json',w/'openai_admission.py',m.R/'iald_auto_router.py',m.R/'iald_motores.py',m.R/'iald_web_server.py')],openai=o['requests'],previous=o['previous_requests'],finding='Contas gratuitas admitidas podem ter OpenAI entre os candidatos JEV, sob disponibilidade, consentimento e orçamento. Seleção automática é o padrão. pre_retrieve usa até 120000 bytes; seu prompt entra na instrução, somada à mensagem de sistema. A ampliação gratuita cobre apenas a estimativa do prefixo fixo, deixando 32768 para o restante. montar_mensagens recusa antes do payload final quando falta espaço. O teste reproduz essa montagem essencial em v411 e v412; a linha gratuita não contém uma contagem final o200k. Ensaio sintético de texto com ferramentas kernel; instruções de rota, ferramentas conforme superfície e histórico variam. Nenhuma sessão real foi exercitada.',scope='Aceite somente da atualização documental submetida. Persistem o comportamento gratuito observado nas duas versões e a recuperação por nome limitada na nativa. Verificação de implantação separada.'))
binding=c/'REVIEW_BINDING.json'
m.write_new(binding,dict(manifest_sha256=pins['package/release.json'],reference=str(alias),requirement='package',final_pins=[m.evidence(c/p) for p in pins]))
result=m.call(dict(operation='accept',reference=str(w/'SESSION_REFERENCE.json'),actor=dict(kind='agent',id=actor),expected_revision=proj['receipt']['revision'],projection_sha256=proj['projection_sha256'],event_id='v412-package-independent-r4-accept',task_id='package',review_evidence=[m.evidence(p) for p in (report,binding)],note='Aceite de dados com recusa gratuita OpenAI reproduzida na v411 e na v412. Escopo e hashes no parecer.'))
m.write_new(review/'PACKAGE_ACCEPT_R4.json',result)
settled=next(t for t in m.project()['projection']['settled'] if t['id']=='package')
assert settled['status']=='satisfied' and settled['reviewed_by']==actor and m.evidence(binding) in settled['review_evidence']
print(settled['status'],result['receipt']['revision'])
