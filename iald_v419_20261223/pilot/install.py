"""Companion transaction for the reviewed v419 data-only release. Default: public check."""
import argparse
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import sys
from types import ModuleType

HERE = Path(__file__).resolve().parent
W = HERE.parent
PLAN = HERE/'PLAN.json'
LOCAL = HERE/'PREPARATION.json'
LAST = W.parent/'iald_v418_20261217/pilot'
CONTINUITY = W.parent/'iald_continuidade_20261219'
DIALOGUE = W.parent/'iald_qwen_dialogo_20261222'
RESTORED = W.parent/'iald_nativa_qwen_20261222/max01/RESTORED.json'
UPDATES = (
    (W.parent/'iald_providers_20261219','stage.json',
     {'iald_auto_router.py','iald_jev_control.py','iald_app_providers.py'}),
    (W.parent/'iald_luna_flash_20261219','stage3.json',
     {'iald_auto_router.py','iald_app_spend.py','iald_app_providers.py','iald_motores.py'}),
    (CONTINUITY,'stage6.json',{'iald_motores.py'}),
    (DIALOGUE,'stage3.json',{'iald_web_server.py'}),
)
R2 = W/'r2'
RAM = W.parent/'iald_jev_kernel_ram_20261215/release'
ENGINE = RAM/'wallet_install.py'
APP = Path('C:/IALD/projetos_pyhton/IALD')
CANDIDATE = APP/'.iald_runtime/science_update/candidates/419'
PREFIX = '.iald_runtime/pilot/'
OWNER = PREFIX+'owner.json'
PYTHON = {'iald_pilot.py','iald_pilot_catalog.py'}
R2_KEYS = {'iald_r2_pins.json','iald_motores.py'}
HEX = re.compile('[a-f0-9]{64}')
UNIT = 'F9.APP_V419_20261223'


def need(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def checked(path, expected=None):
    need(path.is_absolute() and path.resolve(strict=True)==path and not path.is_symlink()
         and path.is_file() and path.stat().st_nlink==1, 'UNSAFE_FILE')
    raw = path.read_bytes()
    need(expected is None or (HEX.fullmatch(expected) and digest(raw)==expected), 'FILE_CHANGED')
    return raw


def missing(path):
    return path.resolve()==path and not os.path.lexists(path) and path.parent.resolve(strict=True)==path.parent


def compact(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()


def bind_owner(raw, patch):
    """No private bytes go to the staging directory or the receipts."""
    need(patch['key']==OWNER and digest(raw)==patch['before'], 'OWNER_CAS')
    cfg = json.loads(raw)
    need(cfg['schema']=='iald-owner-pilot-1' and cfg['enabled'] is True and cfg['subject']
         and cfg['catalog']==patch['old'] and cfg['features'].get('jev') is True, 'OWNER_POLICY')
    prior = compact(patch['old'])
    need(raw.count(prior)==1, 'OWNER_ENCODING')
    out = raw.replace(prior,compact(patch['new']),1)
    need(json.loads(out)==dict(cfg,catalog=patch['new']) and out!=raw, 'OWNER_PATCH')
    return out


def reviewed(plan, go, review, approval, science):
    need(all(type(v) is str and HEX.fullmatch(v) for v in (go,approval,science)), 'GO_REQUIRED')
    need(review and review.is_absolute() and review.is_relative_to(W) and review.suffix=='.json', 'REVIEW_PATH')
    result=json.loads(checked(review,approval))
    decisions=[result[k] for k in ('status','verdict') if k in result]
    need(decisions and set(decisions)=={'PASS'} and not result.get('blocking')
         and result['plan_sha256']==go and type(result['reviewer']) is str and result['reviewer'].strip()
         and result.get('installer_sha256',plan['installer_sha256'])==plan['installer_sha256']
         and plan['science_sha256']==science and json.loads(checked(PLAN,go))==plan, 'REVIEW_REQUIRED')


def history():
    """Verify public v418 records. Anchor web directly to the last installed dialogue build."""
    inputs={}
    def capture(path):
        raw=checked(path)
        inputs[str(path)]=digest(raw)
        return raw
    def read(path):
        return json.loads(capture(path))
    prev=read(LAST/'PLAN.json')
    receipt=read(LAST/'INSTALLED.json')
    review=read(LAST/'review/REVIEW.json')
    base=read(W/'BASELINE.json')
    need(prev['identity']['release']=='v418' and prev['identity']==receipt['identity']==review['identity']
         and prev['science_sha256']==receipt['science_sha256']==base['catalogo']['sha256']
         and receipt['plan_sha256']==review['plan_sha256']==inputs[str(LAST/'PLAN.json')]
         and receipt['review_sha256']==inputs[str(LAST/'review/REVIEW.json')]
         and receipt['receipt']['status']==receipt['status']==review['status']==review['verdict']=='PASS'
         and receipt['receipt']['financial_match'] is True and not review['blocking']
         and prev['installer_sha256']==digest(capture(LAST/'install.py')), 'PREVIOUS_RECEIPT')
    values=dict(prev['preserved'])
    for row in prev['rows']:
        need(row['key'] not in values,'HISTORICAL_COLLISION')
        values[row['key']]=row['after']
    values[OWNER]=receipt['owner_after']
    need(HEX.fullmatch(values[OWNER]) and prev['owner_patch']['new']==read(LAST/'CATALOG.json'),'OWNER_HISTORY')
    for parent,stage,keys in UPDATES:
        rows=read(parent/stage)
        rec=read(parent/'INSTALLED.json')
        need(rec['matched'] is True and rec['receipt']['status']=='PASS'
             and rec['plan_sha256']==inputs[str(parent/stage)]
             and rec['science_sha256']==prev['science_sha256'],'UPDATE_RECEIPT')
        if parent==CONTINUITY:
            need(Path(base['continuity_plan']['path'])==parent/stage and
                 base['continuity_plan']['sha256']==rec['plan_sha256'],'CONTINUITY')
        for key in sorted(keys):
            row,=[r for r in rows if r['key']==key]
            src=parent/Path(stage).stem/key
            need(Path(row['source'])==src and digest(capture(src))==row['after'],'UPDATE_INPUT')
            if parent!=DIALOGUE:
                need(values[key]==row['before'],'UPDATE_GAP')
            values[key]=row['after']
    for role,key in [('web','iald_web_server.py'),('motores','iald_motores.py')]:
        need(Path(base[role]['path'])==APP/key and base[role]['sha256']==values[key],'BASELINE_ROLE')
    for rec in read(W/'PRESERVATION_BASELINE.json'):
        key=Path(rec['path']).relative_to(APP).as_posix()
        need(values[key]==rec['sha256'],'PRESERVATION_BASELINE')
    need(isinstance(read(RESTORED),dict),'RESTORED_RECORD')
    return prev,values,inputs


def check_history(plan):
    prev,values,inputs=history()
    patch=plan['owner_patch']
    need(plan['previous_science_sha256']==prev['science_sha256'] and
         all(plan['inputs'].get(k)==v for k,v in inputs.items()),'RECEIPT_CHANGED')
    need(patch['old']==prev['owner_patch']['new'] and patch['before']==values.pop(OWNER),'OWNER_CAS_SOURCE')
    for row in plan['rows']:
        if row['before'] is not None:
            need(values.pop(row['key'])==row['before'],'HISTORY')
    need(values==plan['preserved'],'PRESERVATION_SET')
    return prev


def check_package(plan):
    need(plan.get('schema')=='iald.pilot-delta.v419.1' and plan.get('unit')==UNIT,'FINAL_PLAN_REQUIRED')
    local=json.loads(checked(LOCAL,plan['preparation_sha256']))
    need(local['schema']=='iald.pilot-staging.v419.1'
         and all(local[k]==plan[k] for k in ('identity','rows','owner_patch','installer_sha256',
                 'r2_plan_sha256','engine_sha256','target_name','previous_science_sha256','preserved','unit'))
         and all(plan['inputs'].get(k)==v for k,v in local['inputs'].items()),'STAGING_CHANGED')
    ident=plan['identity']
    manifest=ident['manifest_sha256']
    name='v419_'+manifest[:16]
    target=APP/'canonical_releases'/name
    release=json.loads(checked(CANDIDATE/'package/release.json',manifest))
    need(dict(release['identity'],manifest_sha256=manifest)==ident and ident['release']=='v419'
         and plan['target_name']==name,'RELEASE')
    science=json.loads(checked(CANDIDATE/'install_plan.json',plan['science_plan_sha256']))
    nxt=json.loads(checked(CANDIDATE/'next_catalog.json',plan['science_sha256']))
    ptr=APP/'iald_nucleo_fixo.json'
    need(science['runtime_updates'] is False and science['target_name']==name and science['identity']==ident
         and science['schema']=='iald.app.data-only-plan.v1' and Path(science['mutable_pointer'])==ptr
         and nxt['selected_science_identity']==ident and nxt['science_snapshot']['sha256']==manifest
         and Path(nxt['science_snapshot']['path'])==target/'release.json'
         and nxt['historical_catalog']['sha256']==plan['previous_science_sha256'], 'DATA_ONLY_PLAN')
    files=science['files']
    destinations={Path(r['destination']).resolve() for r in files}
    need(len(files)==len(destinations) and ptr in destinations and target/'release.json' in destinations
         and all(p==ptr or p.is_relative_to(target) for p in destinations), 'SCIENCE_SCOPE')
    pointer,=[r for r in files if Path(r['destination'])==ptr]
    need(pointer['sha256']==plan['science_sha256'] and pointer['baseline']==plan['previous_science_sha256']
         and Path(pointer['source'])==CANDIDATE/'next_catalog.json', 'POINTER')
    certs=science['capacity_certificates']
    native=CANDIDATE/'package/native'
    need(len(certs)==2 and {Path(r['path']) for r in certs}==
         {native/n/'manifest.json' for n in ('haiku55','sonnet')},'NATIVE_SCOPE')
    for cert in certs:
        path=Path(cert['path'])
        data=json.loads(checked(path,cert['sha256']))
        need(data['deployment']==ident and data['budget']['ready'] is True
             and nxt['science_snapshot']['packages'][path.parent.name]['manifest_sha256']==cert['sha256']
             and checked(path.parent/'prefix.md',data['prefix_sha256'])==
                 checked(CANDIDATE/'package'/release['prefix_file']),'NATIVE_BINDING')
    return target


def validate_local(plan):
    need(plan.get('schema')=='iald.pilot-staging.v419.1' and plan.get('status')=='OFFLINE_ONLY'
         and 'science_sha256' not in plan and 'science_plan_sha256' not in plan,'STAGING_ONLY')
    checked(APP/'iald_nucleo_fixo.json',plan['previous_science_sha256'])
    validate_files(plan)


def validate(plan):
    check_package(plan)
    validate_files(plan)


def validate_files(plan):
    need(plan['unit']==UNIT,'UNIT')
    check_history(plan)
    checked(Path(__file__).resolve(),plan['installer_sha256'])
    checked(ENGINE,plan['engine_sha256'])
    for path,expected in plan['inputs'].items():
        checked(Path(path),expected)
    ident=plan['identity']
    release=json.loads(checked(CANDIDATE/'package/release.json',ident['manifest_sha256']))
    need(ident['release']=='v419' and release['identity']=={k:v for k,v in ident.items() if k!='manifest_sha256'}
         and plan['target_name']=='v419_'+ident['manifest_sha256'][:16],'IDENTITY')
    patch=plan['owner_patch']
    info=patch['new']
    need(re.fullmatch(r'pins_[a-f0-9]{16}\.json\.gz',info['file'])
         and info['file']=='pins_'+info['sha256'][:16]+'.json.gz' and info['file']!=patch['old']['file']
         and info['manifest']==plan['identity']['manifest_sha256'] and info['program']==plan['identity']['source_sha256']
         and info['pr']==patch['old']['pr'] and patch['key']==OWNER
         and info==json.loads(checked(HERE/'CATALOG.json')), 'CATALOG')
    extra=PREFIX+info['file']
    bykey={r['key']:r for r in plan['rows']}
    need(len(bykey)==len(plan['rows']) and set(bykey)==PYTHON|R2_KEYS|{extra}
         and not set(plan['preserved']) & (set(bykey)|{OWNER}), 'TARGET_SET')
    need(bykey[extra]['after']==info['sha256'] and bykey[extra]['size']==info['bytes'], 'CATALOG_ROW')
    r2=json.loads(checked(R2/'PLAN.json',plan['r2_plan_sha256']))
    need(r2['identity']==plan['identity'] and len(r2['files'])==2
         and {Path(r['path']).name for r in r2['files']}==R2_KEYS,'R2_PLAN')
    for row in r2['files']:
        key=Path(row['path']).name
        need(Path(row['path'])==APP/key and all(row[k]==bykey[key][k] for k in ('source','before','after')), 'R2_BINDING')
    for key,row in bykey.items():
        path=(R2/'files' if key in R2_KEYS else HERE/'stage')/key
        dest=APP/key
        need(Path(row['source'])==path and dest.resolve()==dest
             and ((row['before'] is None) if key==extra else HEX.fullmatch(row['before']))
             and row['before']!=row['after'], 'ROW')
        raw=checked(path,row['after'])
        need(len(raw)==row['size'] and raw,'SOURCE_SIZE')
        if key.endswith('.py'):
            compile(raw,key,'exec')
        if key=='iald_r2_pins.json':
            need(json.loads(raw)['science_identity']==plan['identity'] and
                 json.loads(raw)['science_units']==r2['roles'],'R2_IDENTITY')
    need(r2['roles']==json.loads(checked(CANDIDATE/'R2_ROLES.json')) and
         json.loads(checked(R2/'files/iald_r2_pins.json'))==
         json.loads(checked(CANDIDATE/'r2/iald_r2_pins.json')),'R2_CANDIDATE')


def baseline(plan):
    previous=check_history(plan)
    prior_files={PREFIX+previous['owner_patch'][k]['file'] for k in ('old','new')}
    for key,expected in plan['preserved'].items():
        need((key.startswith(('iald_','app/')) and key.endswith(('.py','.html','.css','.js','.mjs'))
              or key in prior_files) and '..' not in key, 'PRESERVATION_SCOPE')
        checked(APP/key,expected)
    for row in plan['rows']:
        dest=APP/row['key']
        if row['before'] is None:
            need(missing(dest), 'NEW_PATH_OCCUPIED')
        else:
            checked(dest,row['before'])


def runtime(plan):
    # The RAM installer provides the pinned maintenance, wallet and R4 proof primitives.
    # Its CLI and deployment function are never invoked.
    need(sys.flags.isolated and sys.dont_write_bytecode and os.name=='nt','ISOLATED_WINDOWS_REQUIRED')
    module=ModuleType('pinned_ram')
    module.__file__=str(ENGINE)
    exec(compile(checked(ENGINE,plan['engine_sha256']),str(ENGINE),'exec'),module.__dict__)
    need(module.APP==APP and module.STARTUP_TIMEOUT>=240,'ENGINE')
    previous=module.reference()
    last=check_history(plan)
    ram=json.loads(checked(RAM/'PLAN.json',plan['inputs'][str(RAM/'PLAN.json')]))
    need(ram['installer']==plan['engine_sha256'] and ram['dependencies']==module.PINS and
         ram['identity']==previous['identity'] and ram['science_pin']==last['previous_science_sha256'],'LINEAGE')
    rows={r['key']:r['after'] for r in previous['rows']}
    for row in ram['rows']:
        need(rows[row['key']]==row['before'],'RAM_GAP')
        rows[row['key']]=row['after']
    original=dict(last['preserved'])
    original.update({r['key']:r['before'] for r in last['rows']})
    original[OWNER]=last['owner_patch']['before']
    need(all(original[k]==v for k,v in rows.items()) and
         last['engine_sha256']==plan['engine_sha256'],'PILOT_BASELINE')
    return module


def anonymous():
    connection=http.client.HTTPConnection('127.0.0.1',8082,timeout=4)
    try:
        connection.request('GET','/api/iald/pilot')
        response=connection.getresponse()
        need(response.status==401,'ANONYMOUS_ACCESS')
    finally:
        connection.close()


def write_new(path, raw, expected):
    need(missing(path) and digest(raw)==expected,'OUTPUT_CAS')
    with path.open('xb') as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    checked(path,expected)


def perform(plan, engine, tx, maintenance, authority, live_proof):
    """Transactions use the pinned maintenance library. Tests inject local doubles."""
    def science():
        checked(APP/'iald_nucleo_fixo.json',plan['science_sha256'])
        tx.check_science(plan)
    authority()
    science()
    baseline(plan)
    data=bind_owner(checked(APP/OWNER,plan['owner_patch']['before']),plan['owner_patch'])
    after=digest(data)
    owner_row=dict(key=OWNER,before=plan['owner_patch']['before'],after=after,size=len(data))
    rows=[*plan['rows'],owner_row]
    originals=[r for r in rows if r['before'] is not None]
    new,=[r for r in rows if r['before'] is None]
    newpath=APP/new['key']
    targets=[(APP/r['key'],None,r['before'],r['after']) for r in originals]
    tag=tx.stamp()
    backups=tx.backups_for(targets,tag)
    need(all(missing(b) for b in backups.values()),'BACKUP_COLLISION')
    state=dict(tag=tag,unit=UNIT,plan_sha256=digest(checked(PLAN)),review_sha256=authority(),
               owner_after=after,science_sha256=plan['science_sha256'],backups=[str(b) for b in backups.values()])
    before=engine.snapshot(APP)
    created=False

    def note(key,**fields):
        engine.emit(HERE/(key+'.json'),dict(state,**fields))

    def verify_files(active):
        for key,expected in plan['preserved'].items():
            checked(APP/key,expected)
        for row in rows:
            dest=APP/row['key']
            expected=row['after' if active else 'before']
            if expected is None:
                need(missing(dest),'NEW_PATH_OCCUPIED')
            else:
                checked(dest,expected)
        if active:
            for dest,_,expected,_ in targets:
                checked(backups[dest],expected)

    def guard(active):
        authority()
        science()
        verify_files(active)
        engine.unchanged(before,engine.snapshot(APP))

    def rollback(quiet):
        quiet()
        if created:
            checked(newpath,new['after'])
            parked=newpath.with_name(newpath.name+'.disabled_'+tag)
            need(missing(parked),'PARK_COLLISION')
        tx.restore(targets,backups,quiet)
        if created:
            quiet()
            checked(newpath,new['after'])
            newpath.rename(parked)
            checked(parked,new['after'])
        verify_files(False)
        quiet()

    def proof(owner,active):
        receipt=maintenance.await_restart(owner,timeout=engine.STARTUP_TIMEOUT)
        need(receipt['status']=='PASS' and receipt['http_status']==200 and
             receipt['new_web_pid']!=owner['old_web_pid'] and receipt['supervisor_pid']==owner['supervisor_pid']
             and receipt['supervisor_created']==owner['supervisor_created'],'RESTART')
        expected={**plan['preserved'],**{r['key']:r['after' if active else 'before'] for r in rows}}
        full=dict(verifier=engine.PINS[engine.VERIFY.name],
                  rows=[dict(key=k,after=v) for k,v in expected.items() if v is not None])
        anonymous()
        engine._registration(receipt,full,live_proof)
        need(receipt['registration']['pid']==receipt['new_web_pid'] and receipt['verified_by']==full['verifier'],'PROOF')
        guard(active)
        receipt.update(anonymous_http=401,financial_match=True)
        return receipt

    quiet=maintenance.assert_quiesced
    note('INSTALL_INTENT')
    owner=None
    try:
        with maintenance.stopped_web(lambda:guard(False)) as owner:
            try:
                quiet()
                guard(False)
                for dest,_,expected,_ in targets:
                    quiet()
                    tx.copy_new(dest,backups[dest],expected)
                for row in rows:
                    key=row['key']
                    dest=APP/key
                    blob=data if key==OWNER else checked(Path(row['source']),row['after'])
                    tmp=dest.with_name(dest.name+'.tmp_'+tag)
                    quiet()
                    write_new(tmp,blob,row['after'])
                    quiet()
                    checked(tmp,row['after'])
                    if row['before'] is None:
                        need(missing(dest),'CATALOG_COLLISION')
                        tmp.rename(dest)  # Windows refuses a concurrent destination.
                        created=True
                    else:
                        checked(backups[dest],row['before'])
                        checked(dest,row['before'])
                        os.replace(tmp,dest)
                    checked(dest,row['after'])
                guard(True)
                quiet()
                note('BYTES',verified=True)
                owner['resume_allowed']=True
            except BaseException:
                rollback(quiet)
                owner['resume_allowed']=True
                raise
    except BaseException as error:
        if owner is None:
            note('ABORTED',reason=type(error).__name__)
        elif owner.get('resume_allowed'):
            try:
                restored=proof(owner,False)
                note('ROLLBACK',receipt=restored,science_reconciliation_required=True,reason=type(error).__name__)
            except BaseException as failure:
                note('RECOVERY_PENDING',reason=type(failure).__name__,science_reconciliation_required=True)
        else:
            note('RECOVERY_PENDING',reason=type(error).__name__,resume_allowed=False)
        raise
    try:
        receipt=proof(owner,True)
        note('INSTALLED',status='PASS',receipt=receipt,changed=len(rows),identity=plan['identity'])
    except BaseException as error:
        report={'phase':'preflight','supervisor_held':False}
        try:
            guard(True)
            recovered=engine._recover_startup(owner,lambda:guard(True),rollback,report)
            restored=proof(recovered,False)
            note('ROLLBACK',receipt=restored,science_reconciliation_required=True,reason=type(error).__name__)
        except BaseException as failure:
            note('RECOVERY_PENDING',reason=type(failure).__name__,recovery=report,science_reconciliation_required=True)
            raise
        raise


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',nargs='?',choices=('staging','check','apply'),default='staging')
    parser.add_argument('--go')
    parser.add_argument('--review',type=Path)
    parser.add_argument('--review-sha256')
    parser.add_argument('--science-sha256')
    args=parser.parse_args()
    need(sys.flags.isolated and sys.dont_write_bytecode,'USE_ISOLATED_PYTHON')
    if args.action=='staging':
        data=checked(LOCAL)
        staged=json.loads(data)
        validate_local(staged)
        baseline(staged)
        print('OFFLINE_ONLY',digest(data),'NO_FINAL_BINDING','OWNER_CAS_DEFERRED')
        return
    data=checked(PLAN)
    plan=json.loads(data)
    if args.action=='check':
        validate(plan)
        baseline(plan)
        print('PUBLIC_STAGING_PASS',digest(data),'OWNER_CAS_DEFERRED')
        return
    def authority():
        reviewed(plan,args.go,args.review,args.review_sha256,args.science_sha256)
        return args.review_sha256
    need(not any((HERE/name).exists() for name in ('INSTALL_INTENT.json','INSTALLED.json',
         'ABORTED.json','ROLLBACK.json','RECOVERY_PENDING.json')), 'RECONCILIATION_REQUIRED')
    authority()
    validate(plan)
    checked(APP/'iald_nucleo_fixo.json',args.science_sha256)
    engine=runtime(plan)
    tx,maintenance=engine.runtime()
    live_proof=engine._load_live_verifier(engine.reference())
    perform(plan,engine,tx,maintenance,authority,live_proof)
    print('INSTALLED',args.go)


if __name__=='__main__':
    try:
        main()
    except Exception as error:
        code=str(error)
        print('REFUSED',code if re.fullmatch('[A-Z_]{3,55}',code) else type(error).__name__,file=sys.stderr)
        raise SystemExit(1)
