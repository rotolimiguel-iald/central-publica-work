"""Offline public-source and synthetic runtime tests. No app startup, process or socket."""
import ast
from contextlib import contextmanager, ExitStack
import copy
import gzip
import json
import os
from pathlib import Path
import sys
import tempfile
from types import ModuleType, SimpleNamespace as NS
import unittest
from unittest.mock import Mock, patch

TESTS=Path(__file__).resolve().parent
HERE=TESTS.parent
STAGE=HERE/'stage'
sys.path.insert(0,str(HERE))
import install as s

def fence(event,args):
    if event.startswith(('socket.','subprocess.','sqlite3.connect','os.system','os.startfile','os.kill')):
        raise RuntimeError('FORBIDDEN_INTERFACE')
    if event=='open' and isinstance(args[0],str):
        file=Path(args[0]).absolute()
        if file.is_relative_to(TESTS):
            return
        if args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC) or file.name=='owner.json':
            raise RuntimeError('OUT_OF_SCOPE_IO')
        if file==s.PLAN or file in [s.CANDIDATE/name for name in ('install_plan.json','next_catalog.json')]:
            raise RuntimeError('FINAL_FILE_OUT_OF_SCOPE')
        if file.is_relative_to(s.CANDIDATE/'package/native'):
            raise RuntimeError('NO_NATIVE_BUDGET')
        if file.is_relative_to(s.APP/'.iald_runtime') and not (file.is_relative_to(s.CANDIDATE)
                or file.parent==s.APP/s.PREFIX and file.name.startswith('pins_')
                and file.name.endswith('.json.gz') and s.PREFIX+file.name in PLAN['preserved']):
            raise RuntimeError('RUNTIME_DATA')

sys.addaudithook(fence)
PLAN=json.loads(s.checked(s.LOCAL))
ENGINE=s.runtime(PLAN)
RAW_PLAN=s.checked(s.LOCAL)
PATCH=PLAN['owner_patch']
INFO=PATCH['new']
PKG=s.CANDIDATE/'package'
SHA=s.digest
IDENTITY=PLAN['identity']
BYKEY={r['key']:r for r in PLAN['rows']}
CATALOG=s.checked(STAGE/s.PREFIX/INFO['file'],INFO['sha256'])
DUMMY=s.compact(dict(schema='iald-owner-pilot-1',subject=SHA(b'synthetic'),enabled=True,
          features={key:True for key in ('client','memory','wire','tools','jev','infra')},catalog=PATCH['old']))
TESTPATCH=dict(PATCH,before=SHA(DUMMY))
OWNER=s.bind_owner(DUMMY,TESTPATCH)

def load(path,expected):
    m=ModuleType('offline_'+path.stem)
    m.__file__=str(path)
    exec(compile(s.checked(path,expected),str(path),'exec'),m.__dict__)
    return m

TX=load(ENGINE.TX,ENGINE.PINS[ENGINE.TX.name])
PROOF=load(ENGINE.VERIFY,ENGINE.PINS[ENGINE.VERIFY.name])
sys.modules['flask']=NS(session={},g=None,request=None,jsonify=None,has_request_context=lambda:False)
sys.modules['iald_pilot_cnf']=load(s.APP/'iald_pilot_cnf.py',PLAN['preserved']['iald_pilot_cnf.py'])
cat=sys.modules['iald_pilot_catalog']=load(STAGE/'iald_pilot_catalog.py',BYKEY['iald_pilot_catalog.py']['after'])
pilot=load(STAGE/'iald_pilot.py',BYKEY['iald_pilot.py']['after'])


class Catalog(unittest.TestCase):
    def setUp(self):
        self.snap=NS(identity=dict(IDENTITY),manifest_sha256=IDENTITY['manifest_sha256'])
        self.data=cat.load(STAGE,INFO,self.snap)

    def test_public_plan_and_prior_ram(self):
        s.validate_local(PLAN)
        s.baseline(PLAN)
        self.assertEqual(ENGINE.UNIT,'F9.APP_JEV_RAM_20261215')
        self.assertEqual(ENGINE.STARTUP_TIMEOUT,240)
        self.assertTrue(ENGINE._load_live_verifier(ENGINE.reference()))
        self.assertEqual(PATCH['before'],json.loads(s.checked(s.LAST/'INSTALLED.json'))['owner_after'])
        self.assertEqual(set(s.PYTHON)|s.R2_KEYS|{s.PREFIX+INFO['file']},set(BYKEY))

    def test_unchanged_policy_and_ram(self):
        def blocks(raw):
            return {f.name:ast.dump(f) for f in ast.parse(raw).body if isinstance(f,ast.FunctionDef)}
        source=blocks((HERE/'baseline/iald_pilot.py').read_bytes())
        actual=blocks((STAGE/'iald_pilot.py').read_bytes())
        self.assertEqual(set(source),set(actual))
        self.assertEqual({k for k in source if source[k]!=actual[k]}, {'retrieve','_snapshot'})
        key='iald_science_snapshot.py'
        s.checked(ENGINE.STAGE/key,PLAN['preserved'][key])
        key='iald_web_server.py'
        s.checked(s.DIALOGUE/'stage3'/key,PLAN['preserved'][key])
        s.checked(s.APP/key,PLAN['preserved'][key])
        for key in ('iald_app_spend.py','iald_auto_router.py','iald_chat_jobs.py','iald_wallet_routes.py',
                    'iald_jev_control.py','app/iald.js','iald_kernel.py'):
            s.checked(s.APP/key,PLAN['preserved'][key])

    def test_release_and_formal_coverage(self):
        data=self.data
        self.assertEqual(data['counts'],dict(THIRD_PARTY=689,SEALED_RELEASE=2711,PR_CANDIDATE=180,RELEASE_DOCUMENT=5))
        self.assertEqual(data['release'],PLAN['target_name'])
        self.assertIn('[OPEN]',cat.GUIDE)
        self.assertNotIn('v418',cat.GUIDE)
        proof=json.loads((PKG/'kernel_verification.json').read_bytes())
        self.assertEqual({'kernel/'+k:p['file_sha256'] for k,p in proof['files'].items()},
                         {k:v['sha256'] for k,v in data['pins'].items() if k.startswith('kernel/')})
        for key,item in data['pins'].items():
            if item['layer']=='PR_CANDIDATE':
                self.assertEqual(SHA(cat.source(STAGE,data,key)),item['sha256'])
            else:
                self.assertEqual((PKG/key).stat().st_size,item['bytes'])
                self.assertEqual(SHA((PKG/key).read_bytes()),item['sha256'])

    def test_names_and_distinct_layers(self):
        out=cat.named_sources(self.data,'Lean a_maquina_com_o_leitor_decide_SAT')
        self.assertTrue(any(e['layer']=='SEALED_RELEASE' and e.get('line') for e in out))
        hits=cat.brief(self.data,'AParedeDaCota.lean')
        self.assertEqual(hits[0]['layer'],'SEALED_RELEASE')
        self.assertIn('PR_CANDIDATE',{e['layer'] for e in hits if e['unit']=='AParedeDaCota.lean'})
        self.assertEqual(cat.brief(self.data,'PR AParedeDaCota.lean')[0]['layer'],'PR_CANDIDATE')
        self.assertFalse(list(cat._hits(self.data,'Bom dia, como está?')))

    def test_canonical_and_shadow_pointer(self):
        target=STAGE/'canonical_releases'/PLAN['target_name']
        resolve=Path.resolve
        read=Path.read_bytes
        link={'science_snapshot':{'path':str(target/'release.json'),'sha256':IDENTITY['manifest_sha256']}}
        def redirect(p,*args,**kwargs):
            if p.is_relative_to(target):
                p=PKG/p.relative_to(target)
            return resolve(p,*args,**kwargs)
        def synthetic(p):
            return s.compact(link) if p==STAGE/'iald_nucleo_fixo.json' else read(p)
        with patch.object(Path,'resolve',redirect),patch.object(Path,'read_bytes',synthetic):
            snap=pilot._snapshot()
            data=cat.load(STAGE,INFO,snap)
            self.assertEqual(cat.page(STAGE,data,'@canonical',0)['layer'],'SEALED_EXCERPT')
            self.assertEqual(cat.page(STAGE,data,'kernel/TGLExt/AFronteiraNaLinguaClassica.lean',0)['layer'],'SEALED_RELEASE')
            link['science_snapshot']['sha256']=IDENTITY['manifest_sha256'][:16]+'0'*48
            with self.assertRaises(ValueError):
                pilot._snapshot()

    def test_reject_mixed_pins(self):
        for key,val in [('manifest','bad'),('program','bad'),('sha256','bad'),('counts',{}),('pr',{}),
                        ('bytes',1),('file','../pins_fake.gz')]:
            with self.subTest(key=key),self.assertRaises(ValueError):
                cat.load(STAGE,dict(INFO,**{key:val}),self.snap)
        for key,val in [('release','v418'),('commit','bad'),('source_sha256','bad'),('manifest_sha256','bad')]:
            with self.subTest(key=key),self.assertRaises(ValueError):
                cat.load(STAGE,INFO,NS(manifest_sha256=self.snap.manifest_sha256,identity=dict(IDENTITY,**{key:val})))
        with self.assertRaises(ValueError):
            cat.load(STAGE,INFO,NS(manifest_sha256='bad',identity=IDENTITY))

    def test_shadow_only_bound_pilot(self):
        snap=self.snap
        snap.pre_retrieve=Mock(return_value={'main':True})
        snap.pre_retrieve_shadow=Mock(return_value={'main':True,'shadow':{'changed':True}})
        self.assertEqual(pilot.retrieve(snap,[],pilot=True),{'main':True})
        pilot.retrieve(snap,[],pilot=False)
        snap.manifest_sha256='different'
        pilot.retrieve(snap,[],pilot=True)
        snap.identity['release']='v418'
        pilot.retrieve(snap,[],pilot=True)
        self.assertEqual(snap.pre_retrieve.call_count,3)
        snap.pre_retrieve_shadow.assert_called_once()

    def test_isolation_and_flags(self):
        read=Path.read_bytes
        cfg=json.loads(OWNER)
        def fixture(path):
            if path==STAGE/s.OWNER:
                return s.compact(cfg)
            return read(path)
        with patch.object(Path,'read_bytes',fixture),patch.object(pilot,'_lookup',lambda u:SHA(b'synthetic')):
            self.assertIsNone(pilot.pins('other',self.snap,'P = NP'))
            self.assertEqual(pilot.pins('luiz',self.snap,'P = NP')['pr_status'],'UNRATIFIED')
            self.assertFalse(pilot.allowed('other','wire'))
            self.assertTrue(pilot.allowed('luiz','wire'))
            cfg['features']['wire']=False
            self.assertFalse(pilot.allowed('luiz','wire'))
            cfg['features']['jev']=False
            self.assertIsNone(pilot.pins('luiz',self.snap,'P = NP'))
            cfg['subject']=SHA(b'new-generation')
            self.assertEqual(pilot.policy('luiz'),{})

    def test_cnf_never_calls_bench(self):
        out=cat.prepare(STAGE,INFO,self.snap,'CNF 2: [[1],[-2]]')
        self.assertTrue(out['sim']['verified'])
        self.assertEqual(out['sim']['models'],1)
        self.assertIn('simulation_refused',cat.prepare(STAGE,INFO,self.snap,'CNF 1: [[2]]'))
        with self.assertRaises(PermissionError):
            pilot.simulation_guard({'pilot_pins':True,'control':{'operator_available':True}})

    def test_owner_exact_bytes(self):
        self.assertEqual(OWNER.replace(s.compact(INFO),s.compact(PATCH['old'])),DUMMY)
        self.assertEqual(len(OWNER)-len(DUMMY),len(s.compact(INFO))-len(s.compact(PATCH['old'])))
        with self.assertRaises(RuntimeError):
            s.bind_owner(DUMMY+b' ',TESTPATCH)
        with self.assertRaises(RuntimeError):
            s.bind_owner(DUMMY,dict(TESTPATCH,old={}))

    def test_r2_identity_and_consent(self):
        data=json.loads((s.R2/'files/iald_r2_pins.json').read_bytes())
        self.assertEqual(data,dict(json.loads((s.APP/'iald_r2_pins.json').read_bytes()),
                                   science_identity=IDENTITY,science_units=json.loads((s.CANDIDATE/'R2_ROLES.json').read_bytes())))
        self.assertEqual((s.APP/'iald_motores.py').read_bytes().replace(b"R2_RELEASE = 'v418'",b"R2_RELEASE = 'v419'"),
                         (s.R2/'files/iald_motores.py').read_bytes())

    def test_staging_is_not_an_install_plan(self):
        self.assertEqual(PLAN['status'],'OFFLINE_ONLY')
        for k in ('science_sha256','science_plan_sha256'):
            self.assertNotIn(k,PLAN)
            with self.assertRaisesRegex(RuntimeError,'STAGING_ONLY'):
                s.validate_local(dict(PLAN,**{k:'ineligible'}))
        with self.assertRaisesRegex(RuntimeError,'FINAL_PLAN_REQUIRED'):
            s.validate(PLAN)
        with self.assertRaisesRegex(RuntimeError,'GO_REQUIRED'):
            s.reviewed(PLAN,None,None,None,None)

    def test_review_and_integrity(self):
        for key in ('r2_plan_sha256','installer_sha256','engine_sha256','previous_science_sha256'):
            with self.subTest(key=key),self.assertRaises(RuntimeError):
                s.validate_local(dict(PLAN,**{key:'0'*64}))
        with self.assertRaises(RuntimeError):
            s.validate_local(dict(PLAN,rows=PLAN['rows']+[PLAN['rows'][0]]))

    def test_post_release_preservation(self):
        base=json.loads(s.checked(s.W/'BASELINE.json'))
        self.assertNotIn('iald_web_server.py',BYKEY)
        self.assertEqual(PLAN['preserved']['iald_web_server.py'],base['web']['sha256'])
        self.assertEqual(BYKEY['iald_motores.py']['before'],base['motores']['sha256'])
        s.checked(s.CONTINUITY/'stage6/iald_motores.py',base['motores']['sha256'])
        s.checked(s.RESTORED,PLAN['inputs'][str(s.RESTORED)])
        for r in json.loads(s.checked(s.W/'PRESERVATION_BASELINE.json')):
            self.assertEqual(PLAN['preserved'][Path(r['path']).relative_to(s.APP).as_posix()],r['sha256'])
        before=json.loads(s.checked(s.LAST/'PLAN.json'))
        changed={key for key,pin in before['preserved'].items() if PLAN['preserved'][key]!=pin}
        self.assertEqual(changed,{'iald_auto_router.py','iald_jev_control.py','iald_web_server.py',
                                  'iald_app_providers.py','iald_app_spend.py'})
        self.assertNotEqual(next(r['after'] for r in before['rows'] if r['key']=='iald_motores.py'),
                            BYKEY['iald_motores.py']['before'])

    def test_stale_or_missing_inputs_rejected(self):
        old=json.loads(s.checked(s.LAST/'PLAN.json'))
        for key in ('iald_web_server.py','iald_jev_control.py','iald_auto_router.py','iald_app_spend.py'):
            stale=dict(PLAN['preserved'],**{key:old['preserved'][key]})
            with self.subTest(key=key),self.assertRaises(RuntimeError):
                s.check_history(dict(PLAN,preserved=stale))
        inputs=dict(PLAN['inputs'])
        del inputs[str(s.RESTORED)]
        with self.assertRaises(RuntimeError):
            s.check_history(dict(PLAN,inputs=inputs))
        with self.assertRaises(RuntimeError):
            s.check_history(dict(PLAN,owner_patch=dict(PATCH,before='0'*64)))

    def test_release_artifacts_and_support(self):
        release=json.loads(s.checked(PKG/'release.json',IDENTITY['manifest_sha256']))
        artifacts={r['path']:r for r in release['artifacts']}
        self.assertEqual(len(artifacts),len(release['artifacts']))
        for name,row in artifacts.items():
            path=PKG/name
            self.assertTrue(path.resolve().is_relative_to(PKG))
            self.assertEqual(path.stat().st_size,row['bytes'])
            self.assertEqual(SHA(path.read_bytes()),row['sha256'])
        manifest=json.loads((PKG/'kernel/kernel_manifest.json').read_bytes())
        self.assertEqual(manifest['source_sha256'],IDENTITY['source_sha256'])
        support=set()
        for row in manifest['files']:
            key='kernel/'+row['path']
            self.assertEqual(artifacts[key]['sha256'],row['sha256'])
            self.assertEqual(artifacts[key]['bytes'],row['bytes'])
            if not key.endswith('.lean'):
                support.add(row['path'])
        self.assertEqual(support,{'README.md','lean-toolchain','lake-manifest.json','lakefile.toml'})
        self.assertEqual(len(manifest['files']),3404)

    def test_preserve_archived_candidates_and_imports(self):
        old=json.loads(gzip.decompress(s.checked(s.LAST/'stage'/s.PREFIX/PATCH['old']['file'],
                                                  PATCH['old']['sha256'])))
        self.assertEqual(self.data['pr'],old['pr'])
        for layer in ('PR_CANDIDATE','THIRD_PARTY'):
            def pins(data):
                return {k:v for k,v in data['pins'].items() if v['layer']==layer}
            self.assertEqual(pins(old),pins(self.data))
        previous=set(old['pins'])
        current=set(self.data['pins'])
        self.assertFalse(previous-current)
        self.assertEqual(len(current-previous),310)
        self.assertTrue(all(self.data['pins'][k]['layer']=='SEALED_RELEASE' for k in current-previous))
        self.assertEqual(len([k for k,v in old['pins'].items() if v['layer']=='SEALED_RELEASE'
                              and self.data['pins'][k]['sha256']!=v['sha256']]),1)

    def test_r2_all_roles(self):
        data=json.loads(s.checked(s.R2/'files/iald_r2_pins.json'))
        self.assertEqual(data,json.loads(s.checked(s.CANDIDATE/'r2/iald_r2_pins.json')))
        roles=data['science_units']
        self.assertEqual(set(roles),{'anchor','panel','qualifiers'})
        units=json.loads((PKG/json.loads(s.checked(PKG/'release.json'))['units_file']).read_bytes())
        for v in roles.values():
            source,=[u for u in units if u['id']==v['id']]
            self.assertEqual(source['sha256'],v['sha256'])
            self.assertEqual(SHA(source['text'].encode()),v['sha256'])
        m=json.loads(s.checked(s.CANDIDATE/'r2/BASELINE.json'))
        for row in m['files']:
            self.assertEqual(row['after'],BYKEY[Path(row['path']).name]['before'])

    def test_only_expected_module_edits(self):
        for key in sorted(s.PYTHON):
            old=s.checked(HERE/'baseline'/key,BYKEY[key]['before'])
            new=s.checked(STAGE/key,BYKEY[key]['after'])
            self.assertEqual(len(old.splitlines()),len(new.splitlines()))
            delta=[i for i,(a,b) in enumerate(zip(old.splitlines(),new.splitlines())) if a!=b]
            self.assertEqual(len(delta),2 if key=='iald_pilot.py' else 3)
            self.assertNotIn(b'v418',new)
            if key=='iald_pilot.py':
                self.assertEqual(new,old.replace(b'v418',b'v419'))
            else:
                def functions(raw):
                    return [ast.dump(f) for f in ast.parse(raw).body if isinstance(f,ast.FunctionDef)]
                self.assertEqual(functions(old.replace(b'v418',b'v419')),functions(new))
                self.assertEqual(cat.MANIFEST,IDENTITY['manifest_sha256'])


class Transaction(unittest.TestCase):
    def setUp(self):
        stack=ExitStack()
        self.addCleanup(stack.close)
        self.root=Path(stack.enter_context(tempfile.TemporaryDirectory(dir=TESTS)))
        app=self.root/'mock'
        self.app=app
        (app/s.PREFIX).mkdir(parents=True)
        self.plan=copy.deepcopy(PLAN)
        self.plan['owner_patch']=TESTPATCH
        self.plan['preserved']={}
        self.plan['science_sha256']=SHA(b'pointer')
        (app/'iald_nucleo_fixo.json').write_bytes(b'pointer')
        (app/s.OWNER).write_bytes(DUMMY)
        for key in ENGINE.R4_KEYS:
            if key not in BYKEY and key!=s.OWNER:
                (app/key).write_bytes(b'fixed')
                self.plan['preserved'][key]=SHA(b'fixed')
        for row in self.plan['rows']:
            if row['before']:
                (app/row['key']).write_bytes(b'prior')
                row['before']=SHA(b'prior')
        self.original={p:p.read_bytes() for p in app.rglob('*') if p.is_file()}
        self.planpath=self.root/'mock-transaction.json'
        self.planpath.write_bytes(s.compact(self.plan))
        self.problem=None
        self.frozen=False
        self.boots=0
        self.old_pid=10
        self.pid=11
        self.held=False
        self.valid=True
        self.money=SHA(b'mock-ledger')
        self.fake_tx=NS(stamp=TX.stamp,copy_new=TX.copy_new,backups_for=TX.backups_for,restore=TX.restore,
                        check_science=lambda plan: self.assertEqual(plan['identity'],IDENTITY))
        self.supervisor=NS(pid=401,create_time=lambda:123,status=lambda:'paused' if self.held else 'running',
                           children=lambda:[],cmdline=lambda:[],suspend=lambda:setattr(self,'held',True),
                           resume=lambda:setattr(self,'held',False))
        self.maint=NS(ROOT=app,assert_quiesced=self.quiet,stopped_web=self.stopped,await_restart=self.restart,
                      _active=None,_web_processes=lambda:[],_listeners=lambda:[],_has_script=lambda *a:True)
        self.process=NS(Process=lambda pid:self.supervisor if pid==401 else NS(create_time=lambda:100),
                        STATUS_STOPPED='paused',NoSuchProcess=ProcessLookupError)
        stack.enter_context(patch.dict(sys.modules,{'psutil':self.process,'maintenance':self.maint}))
        stack.enter_context(patch.multiple(s,APP=app,HERE=self.root,PLAN=self.planpath,anonymous=self.anonymous))
        stack.enter_context(patch.multiple(ENGINE,APP=app,snapshot=self.snapshot))
        stack.enter_context(patch.object(s,'check_history',return_value={'owner_patch':TESTPATCH}))

    def snapshot(self,root):
        if self.problem=='busy' and self.frozen:
            raise RuntimeError('CHAT_BUSY')
        return self.money

    def quiet(self):
        self.assertTrue(self.frozen)

    @contextmanager
    def stopped(self,guard):
        self.frozen=True
        try:
            guard()
            owner=dict(supervisor_pid=401,supervisor_created=123,old_web_pid=self.old_pid,resume_allowed=False)
            try:
                yield owner
            finally:
                self.assertTrue(owner['resume_allowed'])
        finally:
            self.frozen=False

    def anonymous(self):
        if self.problem=='auth' and self.boots==1:
            raise RuntimeError('ANONYMOUS_ACCESS')

    def restart(self,owner,timeout):
        self.assertFalse(self.frozen or self.held)
        self.assertEqual(timeout,240)
        self.boots+=1
        if self.boots==1:
            if self.problem=='no-listener':
                raise RuntimeError('START_TIMEOUT')
            if self.problem=='foreign':
                (self.app/'iald_pilot.py').write_bytes(b'external')
                raise RuntimeError('CONCURRENT')
            if self.problem=='wallet':
                self.money=SHA(b'changed')
            if self.problem=='bad-backup':
                next(self.app.glob('iald_pilot.py.bak_*')).write_bytes(b'corrupted')
                raise RuntimeError('BACKUP')
        self.pid+=1
        state=dict(pid=self.pid,schema='iald-pilot-live-1',
                   routes={'/api/iald/pilot':'GET','/api/iald/pilot/pins':'POST'},
                   pins={k:SHA((self.app/k).read_bytes()) for k in ENGINE.R4_KEYS})
        if self.problem=='proof' and self.boots==1:
            state['pins']['iald_pilot.py']='bad'
        file=self.app/s.PREFIX/f'startup_{self.pid}_fixture.json'
        file.write_bytes(s.compact(state))
        return dict(owner,status='PASS',http_status=200,new_web_pid=self.pid)

    def verify(self,receipt,full):
        PROOF.check_root(self.app,receipt,full)
        return True

    def execute(self):
        self.assertTrue(s.APP.resolve().is_relative_to(TESTS) and s.HERE.resolve().is_relative_to(TESTS))
        return s.perform(self.plan,ENGINE,self.fake_tx,self.maint,lambda:SHA(b'test-review'),self.verify)

    def unchanged(self):
        for key,raw in self.original.items():
            self.assertEqual(key.read_bytes(),raw)
        self.assertFalse((self.app/s.PREFIX/INFO['file']).exists())
        self.assertFalse((self.root/'INSTALLED.json').exists())

    def test_valid_receipt(self):
        self.execute()
        result=json.loads((self.root/'INSTALLED.json').read_bytes())
        self.assertEqual(result['changed'],6)
        self.assertEqual(result['receipt']['anonymous_http'],401)
        self.assertTrue(result['receipt']['financial_match'])
        self.assertEqual(len(result['backups']),5)
        self.assertEqual(self.boots,1)
        for path in result['backups']:
            self.assertEqual(Path(path).read_bytes(),self.original[Path(path.split('.bak_')[0])])
        self.assertEqual((self.app/s.OWNER).read_bytes(),OWNER)
        for row in PLAN['rows']:
            self.assertEqual(SHA((self.app/row['key']).read_bytes()),row['after'])

    def restored(self,problem):
        self.problem=problem
        with self.assertRaises(RuntimeError):
            self.execute()
        self.unchanged()
        self.assertEqual(self.boots,2)
        self.assertFalse(self.held)
        self.assertTrue(json.loads((self.root/'ROLLBACK.json').read_bytes())['science_reconciliation_required'])

    def test_wrong_proof_rolls_back(self):
        self.restored('proof')

    def test_no_listener_rolls_back(self):
        self.restored('no-listener')

    def test_anonymous_failure_rolls_back(self):
        self.restored('auth')

    def test_partial_swap(self):
        original=os.replace
        def replace(src,dest):
            if Path(dest).name=='iald_motores.py':
                raise OSError('synthetic')
            original(src,dest)
        with patch.object(os,'replace',replace),self.assertRaises(OSError):
            self.execute()
        self.unchanged()
        self.assertTrue((self.root/'ROLLBACK.json').exists())
        self.assertEqual(self.boots,1)

    def test_busy_at_freeze(self):
        self.problem='busy'
        with self.assertRaisesRegex(RuntimeError,'CHAT_BUSY'):
            self.execute()
        self.assertEqual(self.boots,0)
        self.unchanged()

    def test_foreign_change_preserved(self):
        self.problem='foreign'
        with self.assertRaises(RuntimeError):
            self.execute()
        self.assertEqual((self.app/'iald_pilot.py').read_bytes(),b'external')
        self.assertTrue((self.root/'RECOVERY_PENDING.json').exists())
        self.assertFalse((self.root/'INSTALLED.json').exists())

    def test_wallet_change_holds_recovery(self):
        self.problem='wallet'
        with self.assertRaisesRegex(RuntimeError,'FINANCIAL_CHANGE'):
            self.execute()
        self.assertTrue((self.root/'RECOVERY_PENDING.json').exists())
        self.assertFalse((self.root/'INSTALLED.json').exists())

    def test_corrupt_backup_blocks_restore(self):
        self.problem='bad-backup'
        with self.assertRaises(RuntimeError):
            self.execute()
        self.assertTrue((self.root/'RECOVERY_PENDING.json').exists())
        self.assertFalse((self.root/'INSTALLED.json').exists())

    def test_owner_cas_before_stop(self):
        (self.app/s.OWNER).write_bytes(DUMMY+b' ')
        with self.assertRaises(RuntimeError):
            self.execute()
        self.assertFalse((self.root/'INSTALL_INTENT.json').exists())
        self.assertEqual(self.boots,0)

    def test_wrong_active_pointer(self):
        (self.app/'iald_nucleo_fixo.json').write_bytes(b'v418')
        with self.assertRaises(RuntimeError):
            self.execute()
        self.assertEqual(self.boots,0)
        self.assertFalse((self.root/'INSTALL_INTENT.json').exists())


if __name__=='__main__':
    suite=unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])
    names=[str(t) for group in suite for t in group]
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    status='PASS' if result.wasSuccessful() and not result.skipped and result.testsRun==len(names)>0 else 'FAIL'
    data=dict(status=status,statute='REAL',scope='Simulação local com fontes públicas, sem contas, instalação, rede ou processos do app.',
              tests=result.testsRun,failed=[str(test) for test,_ in result.failures+result.errors],cases=names,
              preparation_sha256=SHA(RAW_PLAN),installer_sha256=PLAN['installer_sha256'],r2_plan_sha256=PLAN['r2_plan_sha256'],
              test_sha256=SHA(Path(__file__).read_bytes()),catalog_sha256=INFO['sha256'],identity=IDENTITY,
              deferred=['Contagens externas e plano final', 'CAS do titular','Ativação pelo integrador','Prova no processo web e digest da carteira real'])
    target=TESTS/('RESULTS.json' if status=='PASS' else 'NEGATIVE_'+TX.stamp()+'.json')
    if not target.exists():
        ENGINE.emit(target,data)
    elif json.loads(target.read_bytes())!=data:
        raise RuntimeError('different receipt')
    print(status,result.testsRun,SHA(target.read_bytes()))
    raise SystemExit(status!='PASS')
