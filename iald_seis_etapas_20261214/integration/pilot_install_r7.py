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


def _recover_startup(owner,preflight,rollback,state):
    """Recover a crashed release with the original supervisor, even between children."""
    import maintenance as m
    import psutil
    pid,created=owner['supervisor_pid'],owner['supervisor_created']

    def supervisor(frozen):
        # A fresh process handle avoids relying on a cached creation time after PID reuse.
        parent=psutil.Process(pid)
        require(parent.create_time()==created and m._has_script(parent,m.ROOT/'start_iald_web.ps1')
                and not any(a.casefold()=='-nosupervise' for a in parent.cmdline()),'Supervisor changed')
        require((parent.status()==psutil.STATUS_STOPPED)==frozen,'Unexpected supervisor state')
        return parent

    def snapshot(parent):
        web=m._web_processes()
        listeners=m._listeners()
        require(len(web)<=1 and len(listeners)<=1,'Ambiguous web ownership')
        child=web[0] if web else None
        require(not listeners or (child is not None and listeners[0].pid==child.pid),'Foreign listener')
        if child is not None:
            require(child.ppid()==pid and child.create_time()>=created
                    and m._has_script(child,m.ROOT/'iald_web_server.py'),'Foreign web child')
        # Includes a process still starting whose script cannot yet be identified.
        require(all(child is not None and p.pid==child.pid and p.create_time()==child.create_time()
                    for p in parent.children()),'Unidentified supervisor child')
        return child

    state['phase']='identify'
    require(m._active is None,'Nested maintenance refused')
    parent=supervisor(False)
    # Keep the standard maintenance window for a listening child. If the child
    # vanishes on entry, only fall through before any rollback was attempted.
    if m._listeners():
        entered=False
        def same():
            require(snapshot(supervisor(True)) is not None,'Web child disappeared')
            preflight()
        try:
            snapshot(parent)
            with stopped_web(same) as recovery:
                entered=True
                state.update(phase='restore',supervisor_held=True)
                require(recovery['supervisor_pid']==pid and recovery['supervisor_created']==created,
                        'Recovery owner changed')
                rollback(assert_quiesced)
                assert_quiesced()
                recovery['resume_allowed']=True
            state['supervisor_held']=False
            return recovery
        except (RuntimeError,psutil.NoSuchProcess):
            if entered or m._listeners():raise
            parent=supervisor(False)

    # stopped_web requires one listener. In the no-listener window use the same
    # probes for every CAS, without setting or overriding maintenance._active.
    identity=dict(supervisor_pid=pid,supervisor_created=created,
                  old_web_pid=owner['old_web_pid'],resume_allowed=False)
    def quiesced():
        require(m._active is None and snapshot(supervisor(True)) is None,'Web admissions not frozen')

    suspended=child_frozen=restoring=False
    child=None
    try:
        state['phase']='freeze'
        parent.suspend()
        suspended=True
        state['supervisor_held']=True
        # The supervisor can no longer respawn. A dying child may disappear
        # at any point in this block. Never treat disappearance as proof of quiet.
        try:
            child=snapshot(supervisor(True))
            if child is not None:
                require(child.status()!=psutil.STATUS_STOPPED,'Child already suspended')
                child.suspend()
                child_frozen=True
                current=snapshot(supervisor(True))
                require(current is not None and current.pid==child.pid
                        and current.create_time()==child.create_time()
                        and child.status()==psutil.STATUS_STOPPED,'Web child changed')
                preflight()
                identity['old_web_pid']=child.pid
                child.terminate()
                child.wait(timeout=5)
                child_frozen=False
        except psutil.NoSuchProcess:
            # Only the disappearance of the verified web child is tolerable.
            quiesced()
            child_frozen=False
        quiesced()
        state['phase']='preflight'
        preflight()
        quiesced()
        state['phase']='restore'
        restoring=True
        rollback(quiesced)
        quiesced()
        identity['resume_allowed']=True
    finally:
        try:
            if child_frozen:
                try:child.resume()
                except psutil.NoSuchProcess:pass
        finally:
            if suspended and (not restoring or identity['resume_allowed']):
                supervisor(True).resume()
                state['supervisor_held']=False
    return identity

def _load_live_verifier(plan):
    path=ROOT/'liveproof_r4.py'
    require(path.resolve(strict=True)==path and not path.is_symlink(),'Verifier path')
    raw=path.read_bytes()
    require(hashlib.sha256(raw).hexdigest()==plan['verifier'],'Verifier changed')
    checked={'__file__':str(path),'__name__':'checked_liveproof'}
    exec(compile(raw,str(path),'exec'),checked)
    return checked['verify_live']

def _registration(receipt,plan,verify):
    pid=receipt['new_web_pid']
    require(type(pid) is int and pid>0 and 'registration' not in receipt,'Fresh proof required')
    require(verify(receipt,plan) is True,'Live verification refused')
    entry=receipt['registration']
    path=Path(entry['path'])
    require(entry['pid']==pid==receipt['new_web_pid'] and path.parent==A/'.iald_runtime/pilot'
            and path.match('startup_'+str(pid)+'_*.json') and path.resolve(strict=True)==path
            and not path.is_symlink() and pin(path)==entry['sha256'],'Bad registration')
    require(pin(ROOT/'liveproof_r4.py')==plan['verifier'],'Changed verifier')
    receipt['verified_by']=plan['verifier']

def deploy(folder,approval,approved_sha):
    review=tx.pinned_json(approval,approved_sha)
    require(review['verdict']=='PASS','Review refused')
    plan=tx.pinned_json(folder/'PLAN.json',review['plan_sha256'])
    targets=[item for item in validate(plan,folder) if item[2]!=item[3]]
    delta={str(d.relative_to(A).as_posix()) for d,_,_,_ in targets}
    require(delta=={'iald_pilot.py','iald_pilot_catalog.py','.iald_runtime/pilot/owner.json',
                   '.iald_runtime/pilot/'+read(folder/'stage/.iald_runtime/pilot/owner.json')['catalog']['file']},
            'Unexpected target set')
    previous=tx.pinned_json(G/'rc5/PLAN.json',plan['previous'])
    require(plan['identity']==previous['identity'] and plan['science_pin']==previous['science_pin'],'Release mismatch')
    original=read(G/'rc5/stage/.iald_runtime/pilot/owner.json')
    updated=read(folder/'stage/.iald_runtime/pilot/owner.json')
    prior=original.pop('catalog')
    upcoming=updated.pop('catalog')
    require(original==updated and prior['program']==upcoming['program'] and prior['manifest']==upcoming['manifest'],
            'Owner, release or permissions changed')
    previous_data=A/'.iald_runtime/pilot'/prior['file']
    require(previous_data.resolve(strict=True)==previous_data and pin(previous_data)==prior['sha256'],'Prior data changed')
    verify_live=_load_live_verifier(plan)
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
    def rollback(quiesced=assert_quiesced):
        quiesced()
        for dest,expected in created:
            require(dest.resolve(strict=True)==dest and pin(dest)==expected,'Unexpected third-party file')
            require(not dest.with_name(dest.name+'.disabled_'+tag).exists(),'Recovery path occupied')
        tx.restore(old,backup,quiesced)
        for dest,expected in reversed(created):
            quiesced()
            require(dest.resolve(strict=True)==dest and pin(dest)==expected,'Unexpected third-party file')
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
        _registration(receipt,plan,verify_live)
    except BaseException:
        record(folder/'UNVERIFIED.json',owner)
        def preflight():
            idle()
            validate(plan,folder,True)
            for dest,_,before,_ in old:
                path=backup[dest]
                require(path.resolve(strict=True)==path and pin(path)==before,'Backup changed')
        state=dict(owner=owner,phase='identify',supervisor_held=False)
        try:
            recovery=_recover_startup(owner,preflight,rollback,state)
            state['phase']='restart'
            restored=await_restart(recovery,timeout=160)
            validate(plan,folder)
            record(folder/'ROLLBACK.json',restored)
        except BaseException as error:
            record(folder/'RECOVERY_PENDING.json',dict(state,status='RECOVERY_PENDING',
                   error=type(error).__name__))
            raise
        raise
    receipt.update(anonymous_http=response.status,backups_verified=all(pin(backup[r[0]])==r[2] for r in old),
        plan_sha256=pin(folder/'PLAN.json'),targets_verified=len(plan['rows']),targets_changed=len(targets),release=plan['identity']['release'])
    require(receipt['backups_verified'],'Backup verification')
    record(folder/'INSTALLED.json',receipt)
    return receipt
