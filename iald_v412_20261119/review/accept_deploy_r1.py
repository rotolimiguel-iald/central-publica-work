from pathlib import Path
import sys
w=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(w))
import mission as m
actor='codex-bancada-v412-revisor-app'
proj=m.project()
task=next(t for t in proj['projection']['active'] if t['id']=='deploy')
assert task['status']=='review_pending' and task['submitted_by']!=actor and not proj['projection']['hold']
sub=m.read(w/'DEPLOY_SUBMISSION.json')
assert task['evidence']==sub['task']['evidence']
for e in task['evidence']:assert m.evidence(e['path'])==e
c=Path(m.read(w/'CANDIDATE_REFERENCE.json')['directory'])
for row in m.read(c/'REVIEW_BINDING.json')['final_pins']:assert m.evidence(row['path'])==row
plan=m.read(c/'install_plan.json');baseline=m.read(w/'PRESERVATION_BASELINE.json')
for row in plan['files']:
    path=Path(row['destination'])
    assert path.stat().st_size==row['bytes'] and m.sha(path)==row['sha256']
for row in baseline:assert m.evidence(row['path'])==row
assert (c/'previous_catalog.json').read_bytes()==(c/'historical_catalog.json').read_bytes()
active=m.read(m.R/'iald_nucleo_fixo.json')
sys.path.insert(0,str(m.R))
from iald_science_snapshot import ScienceSnapshot
snap=ScienceSnapshot.capture(active['science_snapshot']['path'])
identity=snap.check()
loaded=m.read(c/'loaded_verification.json')
assert loaded['verified'] and identity==loaded['identity']==plan['identity'] and active['jev_control']['release']==identity['release']=='v412'
assert m.sha(active['jev_control']['path'])==identity['jev_sha256']
restart=m.read(c/'restart.json')
assert restart['status']=='PASS' and restart['http_status']==200 and restart['new_web_pid']==78344 and restart['supervisor_pid']==20064 and restart['old_web_pid']!=78344
txn=m.read(c/'transaction.json')
assert txn['phase']=='ACTIVE' and txn['manifest_sha256']==identity['manifest_sha256']
out=w/'review/DEPLOY_REVIEW_R1.json'
m.write_new(out,dict(status='PASS',actor=actor,identity=identity,files=len(plan['files']),baseline=len(baseline),previous_catalog_exact=True,transaction='ACTIVE',restart=restart,live=dict(listener_8082=78344,parent=20064,login_http=200,html=True),scope='Carregamento conferido em processo novo. GET anônimo da entrada, sem conversa, sem envio a modelos nem teste de sala autenticada.',evidence=task['evidence']))
res=m.call(dict(operation='accept',reference=str(w/'SESSION_REFERENCE.json'),actor=dict(kind='agent',id=actor),expected_revision=proj['receipt']['revision'],projection_sha256=proj['projection_sha256'],event_id='v412-deploy-independent-r1-accept',task_id='deploy',review_evidence=[m.evidence(out)],note='PASS dos destinos, baseline, catálogo anterior, identidade carregada e filho web. Entrada HTTP sem conversa.'))
m.write_new(w/'review/DEPLOY_ACCEPT_R1.json',res)
checked=next(t for t in m.project()['projection']['settled'] if t['id']=='deploy')
assert checked['status']=='satisfied' and checked['reviewed_by']==actor
print(checked['status'],res['receipt']['revision'])
