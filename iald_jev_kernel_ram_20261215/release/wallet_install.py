"""Delta-only JEV RAM release. Planning never loads the application or opens its databases."""
import argparse, hashlib, json, os, re, sqlite3, sys
from contextlib import closing, contextmanager
from pathlib import Path

HERE = Path(__file__).resolve().parent
G = HERE.parent
STAGE = G/'stage'
APP = Path('C:/IALD/projetos_pyhton/IALD')
PREV = G.parent/'iald_seis_etapas_20261214'
REFERENCE = PREV/'rc14/PLAN.json'
ENGINE = PREV/'integration/pilot_install_r13.py'
VERIFY = ENGINE.with_name('liveproof_r4.py')
TX = G.parent/'iald_v417_20261214/r2/install.py'
UPDATE = APP/'canonical_releases/v410_608b7108977e/continuous_update'
PLAN = HERE/'PLAN.json'
UNIT = 'F9.APP_JEV_RAM_20261215'
PINS = {'PLAN.json': '4509ef5857032411fc7a6b9c7f2a688f6c482ff00afdda866ba7a86ac6569b73', 'pilot_install_r13.py': 'd33cfc74dd5a3d6735ddc2a107f66a7833eab45cc403f8f77a4eb85801220461', 'liveproof_r4.py': '113dc422b39ef97e3467fad302bad0e3ac74d7da668791565fe5f4b4d34a1197', 'install.py': '0984050c1678331260e1183730da3945156eb95e71c80454d287371070c2bd5d', 'maintenance.py': '949c59a71bc581546eb3f7e50ee9837681652f15bd23d3128f73d2a98e8c1414'}
PARENT = G.parent/'iald_carteira_jev_20261215/release'
ALLOWED = frozenset({'iald_science_snapshot.py','iald_kernel.py','iald_web_server.py','iald_retrieval.py'})
PARENT_KEYS = frozenset({'iald_chat_jobs.py','iald_kernel.py','iald_pilot.py','iald_science_snapshot.py','iald_wallet_routes.py'})
STARTUP_TIMEOUT = 240
LINEAGE = {'wallet_install.py': 'd641092bf2e538d8013c284126bb9c978492956d78863f975c2c7f46aa27c862', 'PLAN.json': '726e8441ecf43a3391c3c5af280cd10b299d28d8f8a1847a8510cb1231f8235c', 'INSTALLED.json': 'b3aa074e4331fe306ebd780f12d7b5ad33e3205a892e602c9fefce3892053147', 'startup_r4': '531b0178fad6c43cf4a36da7492976601f5d8fb6e2cb90dff9933a882d4ddf78', 'iald_retrieval.py': 'b8715388dbe376d9a280a93efdc0a7649ed8e32f71952c261d0b461678cd059a'}
R4_KEYS = ('iald_web_server.py','iald_pilot.py','.iald_runtime/pilot/owner.json','iald_auto_router.py',
           'iald_pilot_wire.py','iald_task_verification.py','iald_science_snapshot.py')

def verify_registration(data,pid,rows):
    expected={r['key']:r['after'] for r in rows}
    need(type(pid) is int and pid>0 and data['pid']==pid and data['schema']=='iald-pilot-live-1' and
         data['routes']=={'/api/iald/pilot':'GET','/api/iald/pilot/pins':'POST'} and
         data['pins']=={name:expected[name] for name in R4_KEYS},'STARTUP_R4_MISMATCH')

def merge_baseline(base,parent,installed):
    need(parent['unit']=='F9.APP_CARTEIRA_JEV_20261215' and parent['installer']==LINEAGE['wallet_install.py']
         and parent['dependencies']==PINS and parent['identity']==base['identity']
         and parent['science_pin']==base['science_pin'],'PARENT_MISMATCH')
    receipt=installed['receipt']
    need(installed['plan_sha256']==LINEAGE['PLAN.json'] and installed['changed']==len(parent['rows'])
         and receipt['status']=='PASS' and receipt['http_status']==200 and receipt['verified_by']==PINS[VERIFY.name]
         and receipt['new_web_pid']!=receipt['old_web_pid'] and receipt['registration']['pid']==receipt['new_web_pid']
         and receipt['registration']['sha256']==LINEAGE['startup_r4']
         and receipt['supervisor_pid']==installed['owner']['supervisor_pid']
         and receipt['supervisor_created']==installed['owner']['supervisor_created'],'PARENT_NOT_INSTALLED')
    need(installed['digest_format']=='wallet-jev-v2' and installed['matched'] is True
         and receipt['matched'] is True and installed['financial_before']==receipt['financial_before']
         and installed['financial_after']==receipt['financial_after'],'PARENT_ACCOUNTING')
    unchanged(installed['financial_before'],installed['financial_after'])
    rows={r['key']:r for r in base['rows']}
    need(len(rows)==len(base['rows']) and len(parent['rows'])==len(PARENT_KEYS)
         and {r['key'] for r in parent['rows']}==PARENT_KEYS,'PARENT_ROWS')
    for row in parent['rows']:
        key=row['key']
        need(key not in rows or rows[key]['after']==row['before'],'BASELINE_GAP')
        rows[key]=row
    need('iald_retrieval.py' not in rows,'RETRIEVAL_COLLISION')
    rows['iald_retrieval.py']=dict(key='iald_retrieval.py',after=LINEAGE['iald_retrieval.py'])
    need(ALLOWED<=rows.keys(),'INCOMPLETE_BASELINE')
    return dict(base,rows=list(rows.values()))


def need(ok, code):
    if not ok:
        raise RuntimeError(code)

def safe(p):
    need(p.is_absolute() and p.resolve(strict=True)==p and not p.is_symlink()
         and p.is_file() and p.stat().st_nlink==1, 'UNSAFE_FILE')
    return p

def raw(p):
    return safe(p).read_bytes()

def digest(b):
    return hashlib.sha256(b).hexdigest()

def pin(p):
    return digest(raw(p))

def checked(p, expected):
    data=raw(p)
    need(digest(data)==expected, 'HASH_MISMATCH')
    return data

def emit(path, data):
    need(path.parent.resolve(strict=True)==path.parent and not path.exists(), 'RECEIPT_EXISTS')
    body=(json.dumps(data,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()
    with path.open('xb') as f:
        f.write(body)
        f.flush()
        os.fsync(f.fileno())
    need(raw(path)==body,'RECEIPT_VERIFY')
    return digest(body)

def reference():
    for p in (REFERENCE, ENGINE, VERIFY, TX, UPDATE/'maintenance.py'):
        need(pin(p)==PINS[p.name], 'DEPENDENCY_CHANGED')
    previous=json.loads(checked(REFERENCE,PINS[REFERENCE.name]))
    need(previous['installer']==PINS[ENGINE.name] and previous['verifier']==PINS[VERIFY.name],
         'WRONG_BASELINE')
    checked(PARENT/'wallet_install.py',LINEAGE['wallet_install.py'])
    parent=json.loads(checked(PARENT/'PLAN.json',LINEAGE['PLAN.json']))
    installed=json.loads(checked(PARENT/'INSTALLED.json',LINEAGE['INSTALLED.json']))
    return merge_baseline(previous,parent,installed)

def stage_files(stage):
    need(stage.is_dir() and stage.resolve(strict=True)==stage,'STAGE_PATH')
    def fail(error):
        raise error
    for root,dirs,files in os.walk(stage, onerror=fail):
        for name in dirs:
            path=Path(root)/name
            need(path.resolve(strict=True)==path and not path.is_symlink() and not path.is_junction(),'LINK')
        for name in sorted(files):
            yield safe(Path(root)/name).relative_to(stage).as_posix()

def delta(stage,app,previous):
    baseline={r['key']:r['after'] for r in previous['rows']}
    rows=[]
    for key in sorted(stage_files(stage)):
        need(key in ALLOWED,'UNAPPROVED_TARGET')
        old,new=raw(app/key),raw(stage/key)
        before=digest(old)
        need(baseline.get(key)==before, 'BASELINE_DRIFT')
        if old==new:
            continue
        need(new.strip(),'EMPTY_TARGET')
        if key.endswith('.py'):
            compile(new,key,'exec')
        rows.append(dict(key=key,before=before,after=digest(new),size=len(new)))
    need(rows, 'NO_DELTA')
    return rows

def build():
    for name,expected in PSUTIL_FILES.items():
        checked(PSUTIL/name,expected)
    previous=reference()
    return dict(unit=UNIT,installer=pin(Path(__file__)),dependencies=PINS,lineage=LINEAGE,
                startup_timeout=STARTUP_TIMEOUT,
                identity=previous['identity'],science_pin=previous['science_pin'],
                rows=delta(STAGE,APP,previous))

def validate(plan,active=False,live=False):
    previous=reference()
    need(plan['unit']==UNIT and plan['installer']==pin(Path(__file__)) and plan['dependencies']==PINS and
         plan['lineage']==LINEAGE and plan['startup_timeout']==STARTUP_TIMEOUT and
         plan['identity']==previous['identity'] and plan['science_pin']==previous['science_pin'],'PLAN_CONTEXT')
    if not active:
        need(plan==build(),'CHANGED_DELTA')
    changed={row['key']:row for row in plan['rows']}
    need(changed and len(changed)==len(plan['rows']) and changed.keys()<=ALLOWED,'UNAPPROVED_TARGET')
    originals={r['key']:r['after'] for r in previous['rows']}
    targets=[]
    for key,row in changed.items():
        need(originals[key]==row['before'] and row['before']!=row['after'],'BASELINE_DRIFT')
        dest,source=APP/key,STAGE/key
        need(pin(dest)==row['after' if active else 'before'] and pin(source)==row['after'],'CAS')
        targets.append((dest,source,row['before'],row['after']))
    # All baseline pins are checked on disk. R4 attests only its seven registered paths.
    full={r['key']:r for r in previous['rows']}
    if active:
        full.update(changed)
    if live:
        for key,row in full.items():
            need(pin(APP/key)==row['after'],'PILOT_DRIFT')
        need(pin(APP/'iald_nucleo_fixo.json')==plan['science_pin'],'SCIENCE_DRIFT')
    return targets,dict(previous,rows=list(full.values()))

# Strictly read-only, one consistent SQLite snapshot per ledger. No Wallet constructor.
@contextmanager
def reader(path):
    safe(path)
    with path.open('rb') as fp:
        header=fp.read(20)
    need(header[:16]==b'SQLite format 3\0','DB_FORMAT')
    if header[18:20]!=b'\1\1':
        need(header[18:20]==b'\2\2','DB_FORMAT')
        for suffix in ('-wal','-shm'):
            safe(Path(str(path)+suffix))
    journal=Path(str(path)+'-journal')
    need(not journal.exists() or safe(journal).stat().st_size==0,'JOURNAL_PRESENT')
    with closing(sqlite3.connect(path.as_uri()+'?mode=ro&cache=private',uri=True,
                                 timeout=1,isolation_level=None)) as db:
        db.execute('PRAGMA query_only=ON')
        db.execute('PRAGMA trusted_schema=OFF')
        db.execute('PRAGMA temp_store=MEMORY')
        need(db.execute('PRAGMA query_only').fetchone()==(1,),'NOT_READ_ONLY')
        db.execute('BEGIN')
        yield db

def absent(db,table,where,code):
    need(db.execute('SELECT EXISTS(SELECT 1 FROM '+table+' WHERE '+where+')').fetchone()==(0,),code)

def absorb(h,record):
    data=json.dumps(record,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
    h.update(len(data).to_bytes(8,'big'))
    h.update(data)

def ledger(h,db,tables):
    for name,columns in tables:
        need(db.execute("SELECT type FROM sqlite_schema WHERE name=?",(name,)).fetchone()==('table',),'BAD_SCHEMA')
        absorb(h,[name,columns])
        for row in db.execute('SELECT '+columns+' FROM '+name+' ORDER BY rowid'):
            absorb(h,row)

def wallet(h,db):
    absent(db,'tasks',"status IS NULL OR status NOT IN ('completed','failed','cancelled','interrupted','rejected_balance','rejected_active')",'TASK_PENDING')
    absent(db,'calls',"status IS NOT 'settled'",'CALL_PENDING')
    need(db.execute('SELECT count(*) FROM wallet_meta WHERE id=1').fetchone()==(1,),'WALLET_META')
    ledger(h,db,[('wallet_meta','id,version,policy'),
                 ('accounts','owner,anchor,exempt,balance,cycle_index,released,phase,created_at,last_seen'),
                 ('tasks','task_id,owner,admitted,status,created_at,finished_at'),
                 ('calls','seq,event_id,owner,task_id,cap,provider,model,billing_basis,status,created_at,settled_at'),
                 ('entries','seq,event_id,owner,task_id,kind,delta,balance_after,provider,model,cost_status,effective_at,recorded_at')])

PSUTIL = Path('C:/Users/rotol/AppData/Roaming/Python/Python314/site-packages/psutil')
PSUTIL_FILES = {'__init__.py': '7b6a0675824eb1fa2ff0cb1eb36e358dc454703e51dfa4e9a0e6ccd26a159f0c', '_common.py': '6fc6bf5f86491ba962521374472570238929003cebea8e9b6c55224084b52bb0', '_ntuples.py': '96f42bc24549636b5707a949b7cc92e89c87f7cea7d343a6d17821ac670dfcd2', '_pswindows.py': '0bbd52dcb214735be4168d11a2ae192d5bc7265c8cf72c611179476479687f54', '_psutil_windows.pyd': '0035450801bd7d938e9e146c5ec28e619cb5a5f4a18cdc53ac7e9734c7f94f78'}

def load_psutil():
    # No user site, .pth execution or unverified bytecode. Limit imports to this package.
    import importlib.util
    need(sys.flags.isolated and sys.dont_write_bytecode,'USE_ISOLATED_PYTHON')
    need(not any(k=='psutil' or k.startswith('psutil.') for k in sys.modules),'PSUTIL_PRELOADED')
    paths={('psutil' if name=='__init__.py' else 'psutil.'+Path(name).stem):PSUTIL/name for name in PSUTIL_FILES}
    for path in paths.values():
        checked(path,PSUTIL_FILES[path.name])
    class PinnedPackage:
        def find_spec(self,fullname,path=None,target=None):
            if fullname!='psutil' and not fullname.startswith('psutil.'):
                return None
            need(fullname in paths,'PSUTIL_MEMBER')
            file=paths[fullname]
            verified=checked(file,PSUTIL_FILES[file.name])
            if file.suffix=='.pyd':
                return importlib.util.spec_from_file_location(fullname,file)
            return importlib.util.spec_from_file_location(fullname,file,loader=self,
                submodule_search_locations=[] if fullname=='psutil' else None)
        def create_module(self,spec):
            return None
        def exec_module(self,module):
            file=paths[module.__name__]
            exec(compile(checked(file,PSUTIL_FILES[file.name]),str(file),'exec'),module.__dict__)
    finder=PinnedPackage()
    sys.meta_path.insert(0,finder)
    try:
        import psutil
        for name,file in paths.items():
            need(name in sys.modules and Path(sys.modules[name].__file__)==file,'PSUTIL_ORIGIN')
            checked(file,PSUTIL_FILES[file.name])
        return psutil
    finally:
        sys.meta_path.remove(finder)

def idle_jobs(db):
    absent(db,'jobs',"status IS NULL OR status NOT IN ('completed','failed','cancelled','interrupted')",'CHAT_BUSY')

def comparison(before,after):
    need(all(isinstance(x,str) and re.fullmatch('[0-9a-f]{64}',x) for x in (before,after)),'INVALID_DIGEST')
    return dict(financial_before=before,financial_after=after,matched=before==after)

def reservations(h,db):
    absent(db,'calls',"status IS NULL OR status NOT IN ('settled','estimated_upper_bound','estimated_partial')",'RESERVATION_PENDING')
    ledger(h,db,[('calls','id,user,day,model,cap,actual,status,quota_key,group_name'),
                 ('exceeded','id,day,user,quota_key,cap,actual,at,scope')])

def intents(directory):
    for item in directory.iterdir():
        if item.match('recovery_*.intent.json'):
            safe(item)
            final=item.with_name(item.name.replace('.intent.json','.json'))
            need(final.is_file() and safe(final).stat().st_size>0,'RECOVERY_PENDING')

def snapshot(root):
    runtime=root/'.iald_runtime'
    directory=runtime/'monthly_wallet'
    intents(directory)
    with reader(runtime/'chat_jobs/jobs.sqlite3') as db:
        idle_jobs(db)
    h=hashlib.sha256(b'wallet-jev-v2')
    with reader(directory/'wallet.sqlite3') as db:
        wallet(h,db)
    budgets=sorted(p for p in root.iterdir() if p.match('*.reservas.sqlite3'))
    for dbfile in [runtime/'app_evaluation/public_spend.sqlite3',*budgets]:
        absorb(h,dbfile.relative_to(root).as_posix())
        with reader(dbfile) as db:
            reservations(h,db)
    intents(directory)
    return h.hexdigest()

def unchanged(before,after):
    need(comparison(before,after)['matched'],'FINANCIAL_CHANGE')

def preflight(plan,active=False):
    validate(plan,active,True)
    return snapshot(APP)

# Recovery and registration adapted from pinned R13.
def _recover_startup(owner,preflight,rollback,state):
    """Recover a crashed release with the original supervisor, even between children."""
    import maintenance as m
    stopped_web,assert_quiesced=m.stopped_web,m.assert_quiesced
    import psutil
    pid,created=owner['supervisor_pid'],owner['supervisor_created']

    def supervisor(frozen):
        # A fresh process handle avoids relying on a cached creation time after PID reuse.
        parent=psutil.Process(pid)
        need(parent.create_time()==created and m._has_script(parent,m.ROOT/'start_iald_web.ps1')
                and not any(a.casefold()=='-nosupervise' for a in parent.cmdline()),'Supervisor changed')
        need((parent.status()==psutil.STATUS_STOPPED)==frozen,'Unexpected supervisor state')
        return parent

    def snapshot(parent):
        web=m._web_processes()
        listeners=m._listeners()
        need(len(web)<=1 and len(listeners)<=1,'Ambiguous web ownership')
        child=web[0] if web else None
        need(not listeners or (child is not None and listeners[0].pid==child.pid),'Foreign listener')
        if child is not None:
            need(child.ppid()==pid and child.create_time()>=created
                    and m._has_script(child,m.ROOT/'iald_web_server.py'),'Foreign web child')
        # Includes a process still starting whose script cannot yet be identified.
        need(all(child is not None and p.pid==child.pid and p.create_time()==child.create_time()
                    for p in parent.children()),'Unidentified supervisor child')
        return child

    state['phase']='identify'
    need(m._active is None,'Nested maintenance refused')
    parent=supervisor(False)
    # Keep the standard maintenance window for a listening child. If the child
    # vanishes on entry, only fall through before any rollback was attempted.
    if m._listeners():
        entered=False
        def same():
            need(snapshot(supervisor(True)) is not None,'Web child disappeared')
            preflight()
        try:
            snapshot(parent)
            with stopped_web(same) as recovery:
                entered=True
                state.update(phase='restore',supervisor_held=True)
                need(recovery['supervisor_pid']==pid and recovery['supervisor_created']==created,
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
        need(m._active is None and snapshot(supervisor(True)) is None,'Web admissions not frozen')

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
                need(child.status()!=psutil.STATUS_STOPPED,'Child already suspended')
                child.suspend()
                child_frozen=True
                current=snapshot(supervisor(True))
                need(current is not None and current.pid==child.pid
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
    path=VERIFY
    need(path.resolve(strict=True)==path and not path.is_symlink(),'Verifier path')
    raw=path.read_bytes()
    need(hashlib.sha256(raw).hexdigest()==plan['verifier'],'Verifier changed')
    checked={'__file__':str(path),'__name__':'checked_liveproof'}
    exec(compile(raw,str(path),'exec'),checked)
    return checked['verify_live']

def _registration(receipt,plan,verify):
    pid=receipt['new_web_pid']
    need(type(pid) is int and pid>0 and 'registration' not in receipt,'Fresh proof required')
    need(verify(receipt,plan) is True,'Live verification refused')
    entry=receipt['registration']
    path=Path(entry['path'])
    need(entry['pid']==pid==receipt['new_web_pid'] and path.parent==APP/'.iald_runtime/pilot'
            and path.match('startup_'+str(pid)+'_*.json') and path.resolve(strict=True)==path
            and not path.is_symlink() and pin(path)==entry['sha256'],'Bad registration')
    need(pin(VERIFY)==plan['verifier'],'Changed verifier')
    verify_registration(json.loads(checked(path,entry['sha256'])),pid,plan['rows'])
    receipt['verified_by']=plan['verifier']


def runtime():
    # Only the operator's apply path loads the pinned transaction and process primitives.
    import importlib.util
    def load(name,path):
        spec=importlib.util.spec_from_file_location(name,path)
        module=importlib.util.module_from_spec(spec)
        need(name not in sys.modules,'ALREADY_IMPORTED')
        sys.modules[name]=module
        exec(compile(checked(path,PINS[path.name]),str(path),'exec'),module.__dict__)
        return module
    load_psutil()
    tx=load('install',TX)
    m=load('maintenance',UPDATE/'maintenance.py')
    need(tx.A==m.ROOT==APP and tx.UPDATE==UPDATE,'ENGINE_ROOT')
    return tx,m

def deploy(plan,go,approval,approved):
    need(re.fullmatch('[0-9a-f]{64}',go) and re.fullmatch('[0-9a-f]{64}',approved),'APPROVAL_PINS')
    review=json.loads(checked(approval,approved))
    need(review.get('installer_sha256',plan['installer'])==plan['installer'],'REVIEW_INSTALLER')
    need(review.get('verdict')=='PASS' and review.get('plan_sha256')==go and
         isinstance(review.get('reviewer'),str) and review['reviewer'].strip(),'REVIEW_REQUIRED')
    targets,_=validate(plan,live=True)
    tx,m=runtime()
    tag=tx.stamp()
    backup=tx.backups_for(targets,tag)
    verify=_load_live_verifier(reference())
    def guards(active):
        checked(PLAN,go)
        checked(approval,approved)
        tx.check_science(plan)
        return validate(plan,active,True)[1]
    def backups():
        for dest,_,before,_ in targets:
            need(pin(backup[dest])==before,'BACKUP_CHANGED')
    state=dict(plan_sha256=go,review_sha256=approved,tag=tag,unit=UNIT,
               parent_install_sha256=LINEAGE['INSTALLED.json'],startup_timeout=STARTUP_TIMEOUT,
               backups=[str(backup[d]) for d,_,_,_ in targets])
    def note(name,**fields):
        emit(HERE/(name+'.json'),dict(state,**fields))
    def rollback(quiet):
        quiet()
        tx.restore(targets,backup,quiet)
        validate(plan,False,True)
        quiet()
    def proof(owner,active):
        receipt=m.await_restart(owner,timeout=STARTUP_TIMEOUT)
        need(receipt['new_web_pid']!=owner['old_web_pid'] and receipt['status']=='PASS' and
             receipt['http_status']==200 and receipt['supervisor_pid']==owner['supervisor_pid'] and
             receipt['supervisor_created']==owner['supervisor_created'],'NEW_WEB_IDENTITY')
        full=guards(active)
        _registration(receipt,full,verify)
        label='AFTER' if active else 'AFTER_ROLLBACK'
        try:
            after=snapshot(APP)
        except Exception as error:
            note(label,matched=False,financial_after=None,reason=type(error).__name__)
            raise
        result=comparison(before,after)
        note(label,**result)
        receipt.update(result)
        unchanged(before,after)
        if active:
            backups()
        return receipt
    guards(False)
    before=snapshot(APP)
    state.update(financial_before=before,digest_format='wallet-jev-v2')
    need(all(not p.exists() for p in backup.values()),'BACKUP_COLLISION')
    note('INSTALL_INTENT')
    def frozen():
        # stopped_web calls this AFTER both suspensions and BEFORE termination.
        guards(False)
        unchanged(before,snapshot(APP))
        note('FROZEN',quiet=True)
    try:
        with m.stopped_web(frozen) as owner:
            state['owner']=dict(owner)
            try:
                m.assert_quiesced()
                guards(False)
                unchanged(before,snapshot(APP))
                tx.apply_frozen(targets,backup,tag,m.assert_quiesced)
                backups()
                guards(True)
                unchanged(before,snapshot(APP))
                m.assert_quiesced()
                note('BYTES',verified=True)
                owner['resume_allowed']=True
            except BaseException:
                rollback(m.assert_quiesced)
                owner['resume_allowed']=True
                raise
    except BaseException as error:
        if 'owner' not in state:
            note('ABORTED',reason=type(error).__name__)
        elif owner.get('resume_allowed'):
            try:
                receipt=proof(owner,False)
                note('ROLLBACK',receipt=receipt)
            except BaseException as failure:
                note('RECOVERY_PENDING',reason=type(failure).__name__)
        else:
            note('RECOVERY_PENDING',reason=type(error).__name__,resume_allowed=False)
        raise
    try:
        receipt=proof(owner,True)
        note('INSTALLED',receipt=receipt,financial_after=receipt['financial_after'],matched=True,changed=len(targets))
    except BaseException as error:
        note('UNVERIFIED',reason=type(error).__name__)
        def recovery_preflight():
            guards(True)
            backups()
            unchanged(before,snapshot(APP))
        report={'phase':'preflight','supervisor_held':False}
        try:
            recovery_preflight()
            recovery=_recover_startup(owner,recovery_preflight,rollback,report)
            restored=proof(recovery,False)
            note('ROLLBACK',receipt=restored)
        except BaseException as failure:
            note('RECOVERY_PENDING',reason=type(failure).__name__,recovery=report)
            raise
        raise

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=['plan','check','preflight','apply'])
    parser.add_argument('--go')
    parser.add_argument('--review',type=Path)
    parser.add_argument('--review-sha256')
    args=parser.parse_args()
    if args.action=='plan':
        plan=build()
        print('PLAN',emit(PLAN,plan),[r['key'] for r in plan['rows']])
        return
    data=raw(PLAN)
    plan=json.loads(data)
    validate(plan)
    if args.action=='check':
        print('STATIC_PASS',digest(data),len(plan['rows']))
    elif args.action=='preflight':
        print('QUIET_NOW',preflight(plan))
    else:
        need(args.go==digest(data) and args.review and args.review_sha256,'GO_REQUIRED')
        deploy(plan,args.go,args.review,args.review_sha256)
        print('INSTALLED',args.go)

if __name__=='__main__':
    try:
        main()
    except Exception as error:
        reason=str(error)
        print('REFUSED',reason if re.fullmatch('[A-Z_]{3,55}',reason) else type(error).__name__,file=sys.stderr)
        raise SystemExit(1)
