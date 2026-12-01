"""PUB011 only. Default is read-only. The parent supplies a reviewed plan and human GO."""
import argparse
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

D = Path(__file__).resolve().parent
A = Path('C:/IALD/projetos_pyhton/IALD')
UPDATE = A/'canonical_releases/v410_608b7108977e/continuous_update'
NAMES = {'iald_r2_pins.json','iald_motores.py','iald_r2_chat.py'}


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def read(path):
    return json.loads(path.read_bytes())


def pin(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def stamp():
    return datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S_%f')


def record(path, data):
    # Exclusive creation also serializes two operators using the same staged plan.
    with path.open('xb') as stream:
        stream.write((json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode())
        stream.flush()
        os.fsync(stream.fileno())


def check_plan(plan, root=A, folder=D):
    rows = plan['files']
    require(len(rows)==3 and {Path(r['path']).name for r in rows}==NAMES,'Unexpected destination set')
    targets = []
    for row in rows:
        dest, source = Path(row['path']), Path(row['source'])
        require(dest==root/dest.name and source==folder/'files'/dest.name
                and dest.resolve(strict=True)==dest and source.resolve(strict=True)==source,
                'Unexpected source or destination')
        require(row['before']!=row['after'] and all(re.fullmatch('[0-9a-f]{64}',row[k])
                for k in ('before','after')) and pin(source)==row['after'], 'Staged bytes differ')
        if dest.suffix=='.py':
            compile(source.read_bytes(),str(dest),'exec')
        targets.append((dest, source, row['before'], row['after']))
    return targets


def check_science(plan, root=A):
    pointer = root/'iald_nucleo_fixo.json'
    raw = pointer.read_bytes()
    data = json.loads(raw)
    identity = plan['identity']
    release_file = Path(data['science_snapshot']['path']).resolve(strict=True)
    require(release_file.is_relative_to((root/'canonical_releases').resolve())
            and data['science_snapshot']['sha256']==identity['manifest_sha256']
            and data['selected_science_identity']==identity
            and data['operational_core']['current_release']==data['jev_control']['release']==identity['release'],
            'Active science is not the reviewed candidate')
    manifest = release_file.read_bytes()
    require(hashlib.sha256(manifest).hexdigest()==identity['manifest_sha256']
            and dict(json.loads(manifest)['identity'],manifest_sha256=identity['manifest_sha256'])==identity
            and pointer.read_bytes()==raw,'Active manifest diverged')


def copy_new(src, dest, expected):
    with dest.open('xb') as out:
        out.write(src.read_bytes())
        out.flush()
        os.fsync(out.fileno())
    require(pin(dest)==expected, 'Byte copy diverged')


def backups_for(targets, suffix):
    require(re.fullmatch(r'\d{8}_\d{6}_\d{6}',suffix), 'Invalid backup stamp')
    return {dest:dest.with_name(dest.name+'.bak_'+suffix) for dest,_,_,_ in targets}


def swap(src, dest, before, after, tag, quiesced):
    quiesced()
    temp = dest.with_name(dest.name+'.tmp_'+tag)
    copy_new(src,temp,after)
    quiesced()
    require(dest.resolve(strict=True)==dest and pin(dest)==before,'Destination CAS mismatch')
    os.replace(temp,dest)
    require(pin(dest)==after,'Post-replace verification failed')


def coherent(targets, index):
    return all(pin(row[0])==row[index] for row in targets)


def restore(targets, backups, quiesced):
    # Preflight all backups and the whole destination set before restoring any.
    for dest, _, before, after in targets:
        require(dest.resolve(strict=True)==dest and pin(dest) in (before,after), 'Third-party change: recovery held')
        if pin(dest)==after:
            require(pin(backups[dest])==before,'Backup unavailable or changed')
    tag = 'restore_'+stamp()
    for dest, _, before, after in reversed(targets):
        if pin(dest)==after:
            swap(backups[dest],dest,after,before,tag,quiesced)
    require(coherent(targets,2),'Reversion incomplete')


def apply_frozen(targets, backups, tag, quiesced):
    require(coherent(targets,2),'Baseline CAS mismatch')
    for dest, _, before, _ in targets:
        quiesced()
        copy_new(dest,backups[dest],before)
    for dest, source, before, after in targets:
        swap(source,dest,before,after,tag,quiesced)
    require(coherent(targets,3),'Mixed installed bytes')


def pinned_json(path, expected):
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest()==expected,'Reviewed JSON changed: '+path.name)
    return json.loads(raw)


def validate_authority(expected_plan, expected_review):
    plan_path, review_path = D/'PLAN.json', D/'REVIEW.json'
    plan = pinned_json(plan_path,expected_plan)
    review = pinned_json(review_path,expected_review)
    require(review['status']=='PASS' and review['plan_sha256']==expected_plan and review['reviewer'], 'Independent review required')
    delivery = pinned_json(D/'DELIVERY.json',review['delivery_sha256'])
    require(delivery['plan_sha256']==expected_plan,'Delivery plan mismatch')
    for artifact in delivery['artifacts'] + delivery['maintenance']:
        require(pin(Path(artifact['path']))==artifact['sha256'],'Reviewed artifact changed')
    return plan


def run(args):
    if args.action=='check':
        plan = read(D/'PLAN.json')
        rows = check_plan(plan,A,D)
        require(coherent(rows,2),'Baseline CAS mismatch')
        print('STAGING_VALID',pin(D/'PLAN.json'),len(rows))
        return
    require(args.go and args.review_sha256,'Explicit GO and review pins required')
    plan = validate_authority(args.go,args.review_sha256)
    rows = check_plan(plan,A,D)
    sys.path.insert(0,str(UPDATE))
    from continuous_update_adapter import Adapter
    from maintenance import assert_quiesced, await_restart, stopped_web
    adapter = Adapter(UPDATE/'config.json')
    def quiet():
        require(adapter.quiet(),'Conversations active')
        check_science(plan,A)
    quiet()
    applying = args.action=='apply'
    index = 2 if applying else 3
    require(coherent(rows,index),'Initial CAS mismatch')
    tag = stamp()
    if not applying:
        previous = read(D/'INSTALL_INTENT.json')
        require(previous['plan_sha256']==args.go and read(D/'RESTART.json')['status']=='PASS',
                'Manual rollback requires a completed install for this plan')
        backup_tag = previous['stamp']
    else:
        backup_tag = tag
    backups = backups_for(rows,backup_tag)
    prefix = 'INSTALL' if applying else 'REVERT'
    record(D/(prefix+'_INTENT.json'),dict(plan_sha256=args.go,review_sha256=args.review_sha256,stamp=tag,
                                         backups={str(d):str(b) for d,b in backups.items()}))
    with stopped_web(quiet) as identity:
        try:
            quiet()
            require(coherent(rows,index),'Frozen CAS mismatch')
            if applying:
                apply_frozen(rows,backups,tag,assert_quiesced)
            else:
                restore(rows,backups,assert_quiesced)
            check_science(plan,A)
            record(D/(prefix+'_BYTES.json'),dict(plan_sha256=args.go,stamp=tag))
            identity['resume_allowed'] = True
        except BaseException:
            if applying:
                restore(rows,backups,assert_quiesced)
            identity['resume_allowed'] = coherent(rows,2) or (not applying and coherent(rows,3))
            record(D/(prefix+'_FAILURE.json'),dict(coherent_for_resume=identity['resume_allowed']))
            raise
    try:
        result = await_restart(identity)
        require(coherent(rows,3 if applying else 2),'Bytes changed after maintenance')
        check_science(plan,A)
    except Exception as exc:
        record(D/(prefix+'_STARTUP_FAILURE.json'),dict(error=type(exc).__name__,identity=identity))
        if applying:
            import psutil
            def same_supervisor_quiet():
                parent = psutil.Process(identity['supervisor_pid'])
                require(parent.create_time()==identity['supervisor_created'],'Supervisor changed')
                listeners = [c for c in psutil.net_connections(kind='tcp') if c.status==psutil.CONN_LISTEN
                             and c.laddr.port==8082]
                require(len(listeners)==1 and psutil.Process(listeners[0].pid).ppid()==parent.pid,
                        'Recovery lacks verified web child')
                quiet()
                require(coherent(rows,3),'Post-startup CAS mismatch')
            with stopped_web(same_supervisor_quiet) as recovery:
                restore(rows,backups,assert_quiesced)
                recovery['resume_allowed'] = True
            record(D/'STARTUP_ROLLBACK.json',await_restart(recovery))
        raise
    record(D/('RESTART.json' if applying else 'REVERT_RESTART.json'),result)


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',nargs='?',choices=['check','apply','revert'],default='check')
    parser.add_argument('--go',metavar='REVIEWED_PLAN_SHA256')
    parser.add_argument('--review-sha256')
    run(parser.parse_args())
