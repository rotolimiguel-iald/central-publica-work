"""Explicit v411 activation through the installed, reviewed data-only transaction.

Requires the operator's separate recorded approval and real ACOM acceptance.
Does not edit runtime code, restart other services, or manufacture a reviewer.
"""
from pathlib import Path
import hashlib, json, sys
import mission as m

R=Path(r'C:\IALD\projetos_pyhton\IALD')
UPDATER=R/'canonical_releases/v410_608b7108977e/continuous_update'
C=R/'.iald_runtime/science_update/candidates/v411_reviewed_R2'

def main():
    approval=m.W/'OPERATOR_ACTIVATION_APPROVAL.json'
    if not approval.is_file():
        raise RuntimeError('Specific operator approval pending; no activation attempted')
    consent=json.loads(approval.read_bytes())
    if consent.get('response')!='Autorizo a ativação completa da v411' or consent.get('source')!='current_user_reply':
        raise RuntimeError('Specific operator approval not recorded')
    m.check('deploy')
    baseline=json.loads((m.W/'PRESERVATION_BASELINE.json').read_bytes())
    for row in baseline:
        assert hashlib.sha256(Path(row['path']).read_bytes()).hexdigest()==row['sha256'],row['path']
    sys.path.insert(0,str(UPDATER))
    from continuous_update_adapter import Adapter
    adapter=Adapter(UPDATER/'config.json')
    verified=adapter.verify_package(C)
    assert verified['identity']['release']=='v411'
    assert adapter.review(C,verified['manifest_sha256']), 'Independent ACOM acceptance not satisfied'
    assert adapter.authorize(json.loads((C/'candidate.json').read_bytes()))
    expected=json.loads((C/'next_catalog.json').read_bytes())
    assert expected['operational_core']['current_release']=='v411'
    plan=json.loads((C/'install_plan.json').read_bytes())
    pointer=next(r for r in plan['files'] if Path(r['destination']).resolve()==(R/'iald_nucleo_fixo.json').resolve())
    assert hashlib.sha256((R/'iald_nucleo_fixo.json').read_bytes()).hexdigest()==pointer['baseline']
    if not adapter.quiet():
        raise RuntimeError('App has admitted work; no activation attempted')
    before=adapter.active()
    m.write_new(m.W/'ACTIVATION_INTENT.json',{'candidate':str(C),'reviewed_manifest':verified,'expected_active':before,'approval':m.evidence(approval),'plan':m.evidence(C/'install_plan.json')})
    adapter.deploy(C,before)
    assert adapter.reconcile(C)=='ACTIVE'
    changed=[row['path'] for row in baseline if hashlib.sha256(Path(row['path']).read_bytes()).hexdigest()!=row['sha256']]
    assert not changed,changed
    out={'status':'ACTIVATED_VERIFIED','identity':plan['identity'],'files':len(plan['files']),'preserved_files':len(baseline),'runtime_updates':False,'transaction':m.evidence(C/'transaction.json'),'restart':m.evidence(C/'restart.json'),'loaded':m.evidence(C/'loaded_verification.json'),'generation_calls':0}
    m.write_new(m.W/'deployment.json',out)
    print(json.dumps(out,ensure_ascii=False))

if __name__=='__main__':main()
