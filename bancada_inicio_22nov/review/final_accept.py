"""Final receipt review; optional single explicitly authorized mission accept."""
import datetime,hashlib,json,os,subprocess,sys
from pathlib import Path
OUT=Path(__file__).resolve().parent
W=OUT.parent
REF=W/'SESSION_REFERENCE.json'
CLI=Path('C:/IALD/MEMORIA_IALD/mission_cli.py')
ACTOR={'id':'independent-codex-reviewer','kind':'agent'}
sha=lambda b:hashlib.sha256(b).hexdigest()
def read(p):return json.loads(p.read_bytes())
def pin(p):return {'path':str(p),'sha256':sha(p.read_bytes())}
def write_new(p,obj):
    assert not p.exists(), 'Refusing overwrite: '+str(p)
    data=(json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode()
    tmp=p.with_name(p.name+'.tmp')
    with tmp.open('xb') as f:f.write(data);f.flush();os.fsync(f.fileno())
    assert tmp.read_bytes()==data and not p.exists()
    os.rename(tmp,p)
def call(payload):
    r=subprocess.run([sys.executable,'-B','-X','utf8',str(CLI)],input=json.dumps(payload,ensure_ascii=False).encode(),stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=30)
    obj=json.loads(r.stdout)
    if r.returncode or not obj.get('ok'):raise RuntimeError(json.dumps(obj,ensure_ascii=False))
    return obj['result']
def project():return call({'operation':'project','reference':str(REF)})
def task(p):return next(t for t in p['projection']['active']+p['projection']['settled'] if t['id']=='startup')
def verify_pins(pins):
    result=[]
    for entry in pins:
        path=Path(entry['path']).resolve()
        assert path.is_relative_to(W.resolve()), 'Outside receipt scope'
        actual=sha(path.read_bytes())
        result.append({'path':str(path),'expected':entry['sha256'],'actual':actual,'ok':actual==entry['sha256']})
    return result
if sys.argv[-1]=='review':
    p=project();t=task(p)
    assert t['status']=='review_pending' and t['submitted_by']!=ACTOR['id']
    installation=read(W/'INSTALLATION.json');post=read(W/'POST_INSTALL.json');delivery=read(W/'TECHNICAL_DELIVERY.json')
    r2=read(OUT/'REVIEW_R2.json');r1=read(OUT/'REVIEW_R1.json');prior=read(OUT/'REVIEW_FINAL.json')
    checks=[]
    def check(name,ok):checks.append({'name':name,'ok':bool(ok)})
    evidence=verify_pins(delivery['evidence']);submitted=verify_pins(t['evidence'])
    check('all_delivery_evidence_pins',all(e['ok'] for e in evidence))
    check('all_submitted_evidence_pins',all(e['ok'] for e in submitted))
    check('post_install_matches_installation_after',post==installation['after'])
    target=Path('C:/IALD/Bancada_Um/ferramentas/iniciar_persistente.py')
    check('installed_helper_pin',sha(target.read_bytes())==r2['candidate_sha256']==post['startup']['sha256'])
    check('one_installed_helper',delivery['installed_files']==[post['startup']])
    backup=Path(installation['backup']['path'])
    assert backup.parent==target.parent and backup.name.startswith(target.name+'.bak_')
    check('backup_original_bytes',sha(backup.read_bytes())==r1['original_sha256']==installation['backup']['sha256']==delivery['backup']['sha256'])
    check('reviewed_installer_pin',sha((W/'install.py').read_bytes())==r2['installer_sha256'])
    check('review_chain',r2['status']==prior['status']=='PASS' and r1['status']=='FAIL' and sha((OUT/'REVIEW_R1.json').read_bytes())==r2['previous_review']['sha256'])
    check('same_process_in_parent_receipts',delivery['live_process']==post['process']==installation['before']['process'])
    check('same_contract_in_parent_receipts',delivery['contract']==post['contract']==installation['before']['contract'])
    check('no_restart_or_task_changes_reported',installation['services_stopped_or_restarted']==[] and installation['task_settings_changed'] is False and delivery['forbidden_operations_performed']==[])
    check('cold_idempotence_receipts_unchanged',delivery['tests']['cold']==read(W/'COLD_TEST.json') and delivery['tests']['idempotence']==read(W/'IDEMPOTENCE_TEST.json'))
    cleanup=read(W/'CLEANUP_VERIFIED.json')
    check('exact_cleanup_receipt',delivery['cleanup']==cleanup and cleanup['status']=='PASS' and cleanup['fixture_processes_remaining']==0 and cleanup['original_task_unchanged'] is True and len(cleanup['removed_exact_tasks'])==2)
    check('physical_logon_explicitly_pending',installation['physical_logon_tested'] is False and 'PHYSICAL_LOGON_PENDING' in delivery['status'] and 'logon físico explicitamente pendente' in t['criterion'])
    report={'status':'PASS' if all(c['ok'] for c in checks) else 'FAIL','reviewer':ACTOR,'candidate_sha256':r2['candidate_sha256'],'installer_sha256':r2['installer_sha256'],'task_id':'startup','criterion':t['criterion'],'scope':'Independent final engineering review of submitted receipts and pins; no new runtime/scheduler/API experiments','mission_reference':str(REF),'mission_reviewed':{'revision':p['receipt']['revision'],'projection_sha256':p['projection_sha256'],'state_sha256':p['receipt']['state_sha256'],'submitted_by':t['submitted_by'],'evidence':t['evidence']},'checks':checks,'evidence_pins':evidence,'submitted_pins':submitted,'tests':{'new_experiments':0,'receipt_checks_passed':sum(c['ok'] for c in checks),'receipt_checks_failed':sum(not c['ok'] for c in checks),'delivery_pins_checked':len(evidence),'submitted_pins_checked':len(submitted),'prior_reviews':[pin(OUT/'REVIEW_R2.json'),pin(OUT/'REVIEW_FINAL.json')]},'findings':[{'severity':'MEDIUM','status':'RESOLVED','count':2,'evidence':str(OUT/'REVIEW_R2.json')},{'severity':'LOW','status':'RESIDUAL','title':'Assinaturas ctypes implícitas; nenhum erro demonstrado'}],'limits':['Physical logon remains unproved until the next restart; this is explicit in the engineering acceptance criterion.','Live process/no-restart/cleanup facts were checked in pinned parent receipts, not independently queried again.','No scientific validation or seal change; no production operation by reviewer.','No FECHADA update to the board; final 001 delivery remains the parent responsibility after routes/deposit, with no assertion that it already exists.'],'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
    assert all(pin(Path(e['path']))['sha256']==e['sha256'] for e in t['evidence'])
    write_new(OUT/'FINAL_REVIEW.json',report)
    print(json.dumps({'status':report['status'],'tests':report['tests'],'revision':p['receipt']['revision']},ensure_ascii=False))
elif sys.argv[-1]=='accept':
    report=read(OUT/'FINAL_REVIEW.json');assert report['status']=='PASS'
    p=project();t=task(p)
    assert t['status']=='review_pending' and t['submitted_by']!=ACTOR['id']
    assert t['evidence']==report['mission_reviewed']['evidence'] and t['criterion']==report['criterion']
    assert all(x['ok'] for x in verify_pins(t['evidence']))
    request={'operation':'accept','reference':str(REF),'actor':ACTOR,'expected_revision':p['receipt']['revision'],'projection_sha256':p['projection_sha256'],'event_id':'startup-22nov-independent-final-accept','task_id':'startup','review_evidence':[pin(OUT/'FINAL_REVIEW.json')],'note':'PASS engenharia operacional: recibos e pinos revistos independentemente; logon físico pendente explícito. Não é fechamento do quadro nem validação científica.'}
    write_new(OUT/'FINAL_ACCEPT_REQUEST.json',request)
    result=call(request)
    write_new(W/'MISSION_ACCEPT.json',result)
    after=project();accepted=task(after)
    assert accepted['status']=='satisfied' and accepted['reviewed_by']==ACTOR['id']
    write_new(OUT/'FINAL_ACCEPT_VERIFIED.json',{'receipt':after['receipt'],'projection_sha256':after['projection_sha256'],'task':accepted,'tetelestai':after['projection']['tetelestai']})
    print(json.dumps({'status':accepted['status'],'reviewed_by':accepted['reviewed_by'],'revision':after['receipt']['revision'],'event_hash':after['receipt']['event_hash'],'tetelestai':after['projection']['tetelestai'],'receipt':str(W/'MISSION_ACCEPT.json')},ensure_ascii=False))
else:raise SystemExit('Expected review or accept')
