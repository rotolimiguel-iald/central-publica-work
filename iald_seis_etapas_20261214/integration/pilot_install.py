"""Pinned single web child update. Only declared targets; no account mutation."""
import ast, hashlib, json, os, sys, time
from pathlib import Path
ROOT=Path(__file__).resolve().parent
G=ROOT.parent
A=Path('C:/IALD/projetos_pyhton/IALD')
sys.path.insert(0,str(G.parent/'iald_v417_20261214/r2'))
import install as tx
sys.path.insert(0,str(tx.UPDATE))
from continuous_update_adapter import Adapter
from maintenance import assert_quiesced, await_restart, stopped_web
from install import pin,require,record,read
BASE={'iald_auto_router.py','iald_chat_jobs.py','iald_pilot.py','iald_pilot_catalog.py','iald_pilot_cnf.py',
      'iald_pilot_resources.py','iald_pilot_wire.py','iald_science_snapshot.py','iald_task_checks.py',
      'iald_task_session.py','iald_task_verification.py','iald_web_server.py','iald_wire_bases.py',
      'app/iald.js','app/iald.css','app/iald_pilot_wire.mjs','.iald_runtime/pilot/owner.json'}
def validate(plan,folder,active=False):
    require(plan['installer']==pin(Path(__file__)),'Installer changed')
    tx.check_science(plan)
    require(pin(A/'iald_nucleo_fixo.json')==plan['science_pin'],'Science pointer changed')
    conf=read(folder/'stage/.iald_runtime/pilot/owner.json')
    catalog=conf['catalog']
    require(catalog['manifest']==plan['identity']['manifest_sha256'] and plan['identity']['release']=='v417','Wrong release')
    import re
    require(re.fullmatch('pins_[a-f0-9]{16}[.]json[.]gz',catalog['file']),'Catalog')
    names=BASE|{'.iald_runtime/pilot/'+catalog['file']}
    require(len(plan['rows'])==len(names) and {r['key'] for r in plan['rows']}==names,'Unexpected release files')
    targets=[]
    for row in plan['rows']:
        k=row['key']
        dest=A/k;source=folder/'stage'/k
        require(dest.resolve()==dest and source.resolve(strict=True)==source and pin(source)==row['after'],'Source changed')
        if source.suffix=='.py':ast.parse(source.read_bytes().decode('utf-8-sig'))
        before=row['before']
        expected=row['after'] if active else before
        require(not dest.is_symlink() and ((expected is None and not dest.exists()) or (expected is not None and pin(dest)==expected)),'Baseline changed '+k)
        targets.append((dest,source,before,row['after']))
    return targets

def deploy(folder,approval,approved_sha):
    review=tx.pinned_json(approval,approved_sha)
    require(review['verdict']=='PASS','Review refused')
    plan=tx.pinned_json(folder/'PLAN.json',review['plan_sha256'])
    targets=validate(plan,folder)
    old=[r for r in targets if r[2] is not None]
    new=[r for r in targets if r[2] is None]
    adapter=Adapter(tx.UPDATE/'config.json')
    def idle():
        require(adapter.quiet(),'Chat in progress')
        tx.check_science(plan)
    idle()
    tag=tx.stamp()
    backup=tx.backups_for(old,tag)
    require(not (folder/'INSTALL_INTENT.json').exists(),'Inspect previous receipt')
    # New modules are inert until the reviewed server imports them. Do not clobber
    # preexisting paths. On rollback park only bytes introduced by this release.
    created=[]
    def rollback():
        tx.restore(old,backup,assert_quiesced)
        for dest,expected in reversed(created):
            assert_quiesced()
            require(pin(dest)==expected,'Unexpected third-party file')
            dest.rename(dest.with_name(dest.name+'.disabled_'+tag))
        validate(plan,folder)
    def frozen():
        idle()
        validate(plan,folder)
    record(folder/'INSTALL_INTENT.json',dict(tag=tag,plan_sha256=pin(folder/'PLAN.json'),review_sha256=approved_sha,review=str(approval),
            backups=[str(x) for x in backup.values()]))
    with stopped_web(frozen) as owner:
        try:
            for dest,source,_,expected in new:
                assert_quiesced()
                dest.parent.mkdir(exist_ok=True,parents=True)
                require(dest.resolve()==dest and not dest.exists(),'Unsafe or existing destination')
                tmp=dest.with_name(dest.name+'.tmp_'+tag)
                tx.copy_new(source,tmp,expected)
                tmp.rename(dest)
                created.append((dest,expected))
            tx.apply_frozen(old,backup,tag,assert_quiesced)
            validate(plan,folder,True)
            owner['resume_allowed']=True
        except BaseException:
            rollback();owner['resume_allowed']=True
            raise
    try:
        receipt=await_restart(owner,timeout=160)
        validate(plan,folder,True)
        import http.client
        c=http.client.HTTPConnection('127.0.0.1',8082,timeout=5)
        c.request('GET','/api/iald/pilot')
        response=c.getresponse();response.read();c.close()
        require(response.status==401,'Anonymous endpoint status changed')
    except BaseException:
        record(folder/'UNVERIFIED.json',owner)
        import psutil
        def same():
            idle()
            require(psutil.Process(owner['supervisor_pid']).create_time()==owner['supervisor_created'],'Supervisor changed')
            validate(plan,folder,True)
        with stopped_web(same) as recovery:
            rollback();recovery['resume_allowed']=True
        record(folder/'ROLLBACK.json',await_restart(recovery,timeout=160))
        raise
    receipt.update(anonymous_http=response.status,backups_verified=all(pin(backup[r[0]])==r[2] for r in old),
        plan_sha256=pin(folder/'PLAN.json'),targets_verified=len(targets),release=plan['identity']['release'])
    require(receipt['backups_verified'],'Backup verification')
    record(folder/'INSTALLED.json',receipt)
    return receipt
