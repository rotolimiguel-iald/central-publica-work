"""Replace only the logon helper. Never starts/stops/restarts any service."""
import ast,datetime,hashlib,json,os,uuid
from activity import m,W,check
from baseline import TARGET,snapshot
def install(review):
    check()
    base=m.read(W/'BASELINE.json');before=snapshot()
    assert before==base,'Production changed since baseline; reconcile first'
    assert before['helper_in_manifest'] is False
    staged=W/'staged/iniciar_persistente.py';new=staged.read_bytes();old=TARGET.read_bytes()
    ast.parse(new)
    new_sha=hashlib.sha256(new).hexdigest()
    old_sha=hashlib.sha256(old).hexdigest()
    assert old_sha==base['startup']['sha256'],'Target changed after baseline read'
    assert new_sha==m.sha(staged)==m.read(W/'COLD_RUN.json')['startup_sha256']==m.read(W/'IDEMPOTENCE_RUN.json')['startup_sha256']
    assert m.read(W/'COLD_TEST.json')['result']==m.read(W/'IDEMPOTENCE_TEST.json')['result']=='PASS'
    assert m.read(W/'PROBE_CLEANUP.json')['removed'] and m.read(W/'FIXTURE_CLEANUP.json')['removed']
    assert (W/'fixture/estado/EXIT_40496718.json').exists()
    report=m.read(review)
    assert report['status']=='PASS' and report['candidate_sha256']==new_sha,'Independent review not approved for these bytes'
    stamp=datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
    backup=TARGET.with_name(TARGET.name+'.bak_'+stamp)
    with backup.open('xb') as f:f.write(old);f.flush();os.fsync(f.fileno())
    assert backup.read_bytes()==old
    temp=TARGET.with_name(TARGET.name+'.'+uuid.uuid4().hex+'.tmp')
    with temp.open('xb') as f:f.write(new);f.flush();os.fsync(f.fileno())
    assert temp.read_bytes()==new and TARGET.read_bytes()==old
    os.replace(temp,TARGET)
    after=snapshot()
    assert after['process']==before['process'] and after['manifest']==before['manifest'] and after['server']==before['server'] and after['contract']==before['contract']
    assert after['startup']['sha256']==new_sha
    result={'status':'INSTALLED_NO_RESTART','before':before,'after':after,'backup':m.evidence(backup),'review':m.evidence(review),'diff':m.evidence(W/'PATCH.diff'),'cold_test':m.evidence(W/'COLD_TEST.json'),'idempotence_test':m.evidence(W/'IDEMPOTENCE_TEST.json'),'physical_logon_tested':False,'task_settings_changed':False,'services_stopped_or_restarted':[],'installed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
    m.write_new(W/'INSTALLATION.json',result);print(json.dumps({'status':result['status'],'installed':after['startup'],'same_live_pid':after['process']['pid'],'backup':str(backup)}))
if __name__=='__main__':
    import sys
    install(W/'review/REVIEW_R2.json')
