"""Read-only verification of installation receipt and helper bytes; no runtime/API."""
import datetime,hashlib,json
from pathlib import Path
OUT=Path(__file__).resolve().parent
W=OUT.parent
sha=lambda b:hashlib.sha256(b).hexdigest()
receipt_bytes=(W/'INSTALLATION.json').read_bytes()
r=json.loads(receipt_bytes)
r2_bytes=(OUT/'REVIEW_R2.json').read_bytes()
r2=json.loads(r2_bytes)
r1_bytes=(OUT/'REVIEW_R1.json').read_bytes()
r1=json.loads(r1_bytes)
checks=[]
def check(name,ok,detail):checks.append({'name':name,'status':'PASS' if ok else 'FAIL','detail':detail})
target=Path('C:/IALD/Bancada_Um/ferramentas/iniciar_persistente.py')
installed=target.read_bytes()
backup_path=Path(r['backup']['path'])
assert backup_path.parent==target.parent and backup_path.name.startswith(target.name+'.bak_'), 'Unexpected backup path'
backup=backup_path.read_bytes()
check('installed_bytes',sha(installed)==r2['candidate_sha256']==r['after']['startup']['sha256'],'SHA256 actual installed helper == R2 candidate == after receipt')
check('backup_bytes',sha(backup)==r1['original_sha256']==r['before']['startup']['sha256']==r['backup']['sha256'],'SHA256 actual backup == R1 original == before receipt')
check('installer_pin',sha((W/'install.py').read_bytes())==r2['installer_sha256'],'Installer matches R2 reviewed bytes')
check('review_pin',sha(r2_bytes)==r['review']['sha256'] and r2['status']=='PASS','Receipt references exact approved R2')
for field,expected in [('diff',W/'PATCH.diff'),('cold_test',W/'COLD_TEST.json'),('idempotence_test',W/'IDEMPOTENCE_TEST.json')]:
    check(field+'_pin',Path(r[field]['path'])==expected and sha(expected.read_bytes())==r[field]['sha256'],'Linked evidence bytes checked; no scheduler repeat')
for field in ('process','contract','manifest','server'):
    check(field+'_unchanged_in_receipt',r['before'][field]==r['after'][field],'Parent receipt only; reviewer did not query runtime or read scientific artifacts')
check('scope_flags',r['status']=='INSTALLED_NO_RESTART' and r['services_stopped_or_restarted']==[] and r['task_settings_changed'] is False and r['physical_logon_tested'] is False,'No restart/task mutation declared; physical logon remains pending')
check('negative_r1_preserved',r1['status']=='FAIL' and sha(r1_bytes)==r2['previous_review']['sha256'] and sha((OUT/'TESTS_R1.json').read_bytes())==r2['previous_review']['tests_sha256'],'Historical FAIL and both negative tests retained unchanged')
assert (W/'INSTALLATION.json').read_bytes()==receipt_bytes, 'Receipt changed during review'
report={'status':'PASS' if all(c['status']=='PASS' for c in checks) else 'FAIL','candidate_sha256':r2['candidate_sha256'],'installer_sha256':r2['installer_sha256'],'scope':'Final installation receipt and helper/backup bytes only; independent read-only verification','receipt':{'path':str(W/'INSTALLATION.json'),'sha256':sha(receipt_bytes)},'review_r2':{'path':str(OUT/'REVIEW_R2.json'),'sha256':sha(r2_bytes)},'checks':checks,'tests':{'passed':sum(c['status']=='PASS' for c in checks),'failed':sum(c['status']=='FAIL' for c in checks)},'findings':[{'severity':'LOW','status':'RESIDUAL','title':'Assinaturas ctypes implícitas','detail':'Resíduo R1/R2 preservado, sem erro demonstrado e sem nova rodada.'}],'limits':['Same PID/creation, contracts and no-restart assertions are verified for consistency in the parent receipt; not independently queried live.','Physical logon remains untested until restart.','Reviewer performed no production import/launch/ensure/API/scheduler/service operation and no mission mutation.','No new scientific validation.'],'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
data=(json.dumps(report,ensure_ascii=False,indent=2)+'\n').encode()
with (OUT/'REVIEW_FINAL.json').open('xb') as f:f.write(data)
assert (OUT/'REVIEW_FINAL.json').read_bytes()==data
print(json.dumps({'status':report['status'],'tests':report['tests'],'receipt_sha256':report['receipt']['sha256'],'report':str(OUT/'REVIEW_FINAL.json')},ensure_ascii=False))
