"""R07 / R4. Only isolated functions and the post-swap decision tree, never deploy().
No installation modules imported. All transaction I/O and all identities are synthetic.
"""
import ast
import builtins
import copy
import fnmatch
import hashlib
import json
import sys
import unittest
from contextlib import contextmanager
from pathlib import Path, PureWindowsPath
from types import SimpleNamespace as NS

HERE = Path(__file__).resolve().parent
G = HERE.parents[1]
I = G/'integration'
FILES = dict(installer=I/'pilot_install_r4.py', verifier=I/'liveproof_r4.py',
             preserved_r3=I/'pilot_install_r3.py', review=G/'review/REVIEW_R3.json',
             r3_tests=HERE.parent/'installer-tests/test_recovery.py')
sources = {name:p.read_bytes() for name,p in FILES.items()}
def sha(raw):
    return hashlib.sha256(raw).hexdigest()

pins = {name:sha(raw) for name,raw in sources.items()}
review = json.loads(sources['review'])
assert any(x['id']=='R07' and x['status']=='NEEDS_FIX' for x in review['findings'])
assert review['installer_sha256'] == pins['preserved_r3']
tree = ast.parse(sources['installer'])
functions = {f.name:f for f in tree.body if isinstance(f,ast.FunctionDef)}
deploy = functions['deploy']
startup = next(n for n in deploy.body if isinstance(n,ast.Try)
               and any(isinstance(x,ast.Name) and x.id=='_registration' for x in ast.walk(n)))
rollback = next(n for n in deploy.body if isinstance(n,ast.FunctionDef) and n.name=='rollback')
# A synthetic post-switch fixture starts at the first health check. It has no
# deployment prologue, no switches, no real path handling and no initial writes.
post = deploy.body[deploy.body.index(startup):]
assert isinstance(post[-1], ast.Return) and post[-1].value.id=='receipt'
post = post[:-1]
def isolated(nodes, env):
    unit = ast.Module(body=nodes, type_ignores=[])
    exec(compile(unit,'<mock-only>','exec'),env)

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

# Reuse the original R01 simulations against the new helper without writing R3.
prior = ast.parse(sources['r3_tests'])
classes = [c for c in prior.body if isinstance(c,ast.ClassDef) and c.name in ('Gone','Process','Recovery')]
assert len(classes)==3
classes[-1].body = [n for n in classes[-1].body if getattr(n,'name','') != 'test_r07_callback_and_401']
SimpleNamespace = NS
isolated(classes,globals())

class File(PureWindowsPath):
    """Closed, virtual drive; never returns a real filesystem Path."""
    def exists(self):return self in self.data
    def resolve(self,strict=False):
        if strict and not self.exists():raise FileNotFoundError('synthetic')
        return self
    def is_symlink(self):return self in self.links
    def read_bytes(self):
        if not self.exists():raise FileNotFoundError('synthetic')
        return self.data[self]
    def glob(self,pattern):
        return [p for p in self.data if p.parent==self and fnmatch.fnmatchcase(p.name,pattern)]
    def stat(self):return NS(st_mtime=self.dates.get(self,1002))
    def rename(self,dest):
        if dest.exists():raise FileExistsError('synthetic')
        self.data[dest]=self.data.pop(self)

KEYS=['iald_web_server.py','iald_pilot.py','.iald_runtime/pilot/owner.json','iald_auto_router.py',
      'iald_pilot_wire.py','iald_task_verification.py','iald_science_snapshot.py']
ROUTES={'/api/iald/pilot':'GET','/api/iald/pilot/pins':'POST'}
PID=2417

class Registration(unittest.TestCase):
    def setUp(self):
        File.data,File.dates,File.links={},{},set()
        self.root=File('X:/mock/integration')
        self.folder=File('X:/mock/plan')
        self.app=File('X:/mock/app')
        self.path=self.root/'liveproof_r4.py'
        self.path.data[self.path]=sources['verifier']
        self.entry=self.app/'.iald_runtime/pilot/startup_2417_test.json'
        self.old=[]
        self.created=[]
        self.backups={}
        self.targets=[]
        self.records={}
        self.actions=[]
        self.frozen=False
        self.restart_fail=False
        self.status=401
        self.registrations=0
        self.partial=False
        self.mutate=None
        self.born=1000.0
        self.plan=dict(verifier=pins['verifier'],installer=pins['installer'],identity={'release':'v417'},rows=[])
        for i,key in enumerate(KEYS):
            dest=self.app/key
            fresh=('after-'+str(i)).encode()
            File.data[dest]=fresh
            before=None
            if i % 2:
                self.created.append((dest,sha(fresh)))
            else:
                backup=dest.with_name(dest.name+'.bak_synthetic')
                self.backups[dest]=backup
                File.data[backup]=('before-'+str(i)).encode()
                before=sha(File.data[backup])
                self.old.append((dest,None,before,sha(fresh)))
            self.targets.append((dest,None,before,sha(fresh)))
            self.plan['rows'].append(dict(key=key,before=before,after=sha(fresh)))
        self.proof=dict(schema='iald-pilot-live-1',pid=PID,routes=dict(ROUTES),
                        pins={r['key']:r['after'] for r in self.plan['rows']})
        self.publish()
        File.data[self.folder/'PLAN.json']=json.dumps(self.plan).encode()
        self.owner=dict(old_web_pid=99,supervisor_pid=10,supervisor_created=777,resume_allowed=True)
        self.parent=NS(pid=10,create_time=lambda:777,status=lambda:'stopped' if self.frozen else 'running',
                       cmdline=lambda:[],children=lambda:[] if self.quiet else [self.child])
        self.child=NS(pid=PID,create_time=lambda:self.born,ppid=lambda:10)
        self.quiet=False
        self.maint=NS(ROOT=self.app,_active=None,_has_script=lambda *args:True,
                      _listeners=lambda:[] if self.quiet else [NS(pid=PID)],
                      _web_processes=lambda:[] if self.quiet else [self.child])
        self.ps=NS(Process=self.process,STATUS_STOPPED='stopped',NoSuchProcess=Gone)
        def pin(path):
            assert isinstance(path,File)
            return sha(path.read_bytes())
        self.globals={'__builtins__':self.builtins(),'ROOT':self.root,'A':self.app,'Path':File,
            'hashlib':hashlib,'pin':pin,'require':require,'exec':self.checked_exec,
            'stopped_web':self.stopped,'assert_quiesced':self.assert_quiet,
            'await_restart':self.restart,'validate':self.validate,'record':self.record,
            'tx':NS(restore=self.restore),'idle':self.assert_frozen,'owner':self.owner,
            'old':self.old,'backup':self.backups,'created':self.created,'targets':self.targets,
            'tag':'fixture','plan':self.plan,'folder':self.folder}
        isolated([functions[k] for k in ('_load_live_verifier','_registration','_recover_startup')]+[rollback],
                 self.globals)

    def builtins(self):
        return dict(vars(builtins),__import__=self.mock_import,open=self.forbidden)

    def forbidden(self,*args,**kwargs):
        self.fail('External I/O attempted')

    def process(self,pid):
        if pid==PID:return self.child
        if pid==10:return self.parent
        raise Gone()

    def mock_import(self,name,*args,**kwargs):
        def vpath(p):
            # Route the pinned proof's constant root only to an in-memory drive.
            assert str(p)=='C:/IALD/projetos_pyhton/IALD'
            return self.app
        table={'hashlib':hashlib,'json':json,'os':NS(),'time':NS(),'pathlib':NS(Path=vpath),
               'psutil':self.ps,'maintenance':self.maint,'http.client':NS(client=NS(HTTPConnection=self.http))}
        if name not in table:raise AssertionError('unexpected import '+name)
        return table[name]

    def checked_exec(self,code,env):
        self.assertEqual(self.path.read_bytes(),sources['verifier'])
        self.actions.append('verifier_loaded')
        env['__builtins__']=self.builtins()
        exec(code,env)

    def publish(self):
        File.data[self.entry]=json.dumps(self.proof,sort_keys=True).encode()

    def http(self,*args,**kwargs):
        def request(method,path):
            self.assertEqual((method,path),('GET','/api/iald/pilot'))
            self.actions.append('anonymous')
        return NS(request=request,getresponse=lambda:NS(read=lambda:b'',status=self.status),close=lambda:None)

    def assert_frozen(self):require(self.frozen,'unfrozen')
    def assert_quiet(self):require(self.frozen and self.quiet,'not quiescent')

    @contextmanager
    def stopped(self,same):
        self.frozen=True
        same()
        self.quiet=True
        r=dict(self.owner,old_web_pid=PID,resume_allowed=False)
        try:yield r
        finally:
            if r['resume_allowed']:
                self.frozen=False

    def restart(self,owner,timeout):
        self.assertEqual(timeout,160)
        require(not self.frozen and owner['resume_allowed'],'unsafe restart')
        second=owner['old_web_pid']==PID
        self.actions.append('restored_health' if second else 'new_health')
        if second and self.restart_fail:raise RuntimeError('synthetic restart failure')
        return dict(owner,new_web_pid=PID+1 if second else PID,status='PASS',http_status=200)

    def validate(self,plan,folder,active=False):
        for dest,_,before,after in self.targets:
            expected=after if active else before
            require((not dest.exists()) if expected is None else sha(dest.read_bytes())==expected,
                    'synthetic CAS failed')
        return self.targets

    def restore(self,targets,backup,guard):
        self.actions.append('restore')
        for dest,_,before,after in reversed(targets):
            guard()
            require(sha(dest.read_bytes())==after and sha(backup[dest].read_bytes())==before,'CAS')
            File.data[dest]=backup[dest].read_bytes()
            if self.partial:raise RuntimeError('synthetic partial rollback')

    def record(self,path,body):
        self.assertEqual(path.parent,self.folder)
        self.assertNotIn(path.name,self.records)
        self.records[path.name]=copy.deepcopy(body)
        self.actions.append(path.name)

    def load(self):
        return self.globals['_load_live_verifier'](self.plan)

    def after_swap(self,verify=None):
        self.globals['verify_live']=self.load() if verify is None else verify
        isolated(post,self.globals)

    def rejected(self,verify=None):
        with self.assertRaises((RuntimeError,KeyError,ValueError,FileNotFoundError,TypeError)):
            self.after_swap(verify)
        self.assertEqual(list(self.records),['UNVERIFIED.json','ROLLBACK.json'])
        self.assertNotIn('INSTALLED.json',self.records)
        self.assertEqual(self.actions.count('restore'),1)
        self.assertEqual(self.records['ROLLBACK.json']['new_web_pid'],PID+1)
        self.assertLess(self.actions.index('restored_health'),self.actions.index('ROLLBACK.json'))
        self.assertFalse(self.frozen)
        self.validate(self.plan,self.folder)
        for dest,expected in self.created:
            self.assertEqual(sha(dest.with_name(dest.name+'.disabled_fixture').read_bytes()),expected)

    def test_order_and_no_external_callback(self):
        self.assertEqual(ast.unparse(deploy.args),'folder, approval, approved_sha')
        body=ast.unparse(deploy)
        self.assertLess(body.index('_load_live_verifier(plan)'),body.index('INSTALL_INTENT.json'))
        self.assertLess(body.index('_load_live_verifier(plan)'),body.index('with stopped_web('))
        self.assertIn('response.status == 401',ast.unparse(startup.body[-2]))
        self.assertEqual(ast.unparse(startup.body[-1]),'_registration(receipt, plan, verify_live)')

    def test_valid_proof(self):
        self.after_swap()
        self.assertEqual(self.actions,['verifier_loaded','new_health','anonymous','INSTALLED.json'])
        self.validate(self.plan,self.folder,True)
        installed=self.records['INSTALLED.json']
        self.assertEqual(installed['verified_by'],pins['verifier'])
        self.assertEqual(installed['registration'],dict(pid=PID,path=str(self.entry),sha256=sha(self.entry.read_bytes())))
        self.assertEqual(installed['new_web_pid'],PID)
        self.assertEqual(installed['anonymous_http'],401)
        self.assertTrue(installed['backups_verified'])

    def test_preflight_wrong_pin(self):
        self.plan['verifier']='0'*64
        with self.assertRaisesRegex(RuntimeError,'Verifier changed'):self.load()
        self.assertFalse(self.actions)

    def test_preflight_file_drift(self):
        File.data[self.path]+=b'\n'
        with self.assertRaisesRegex(RuntimeError,'Verifier changed'):self.load()
        self.assertFalse(self.actions)

    def test_preflight_verifier_symlink(self):
        File.links.add(self.path)
        with self.assertRaisesRegex(RuntimeError,'Verifier path'):self.load()
        self.assertFalse(self.actions)

    def test_missing_proof_even_with_401(self):
        File.data.pop(self.entry)
        self.rejected()
        self.assertIn('anonymous',self.actions)

    def test_wrong_pid(self):
        self.proof['pid']=PID-1
        self.publish()
        self.rejected()

    def test_missing_route(self):
        self.proof['routes'].pop('/api/iald/pilot')
        self.publish()
        self.rejected()

    def test_wrong_method(self):
        self.proof['routes']['/api/iald/pilot/pins']='GET'
        self.publish()
        self.rejected()

    def test_invalid_schema(self):
        self.proof['schema']='old'
        self.publish()
        self.rejected()

    def test_stale(self):
        File.dates[self.entry]=self.born-2
        self.rejected()

    def test_duplicate(self):
        File.data[self.entry.with_name('startup_2417_second.json')]=self.entry.read_bytes()
        self.rejected()

    def test_malformed(self):
        File.data[self.entry]=b'{'
        self.rejected()

    def test_symlink_registration(self):
        File.links.add(self.entry)
        self.rejected()

    def test_missing_pin(self):
        self.proof['pins'].pop(KEYS[2])
        self.publish()
        self.rejected()

    def test_anonymous_not_denied(self):
        self.status=200
        self.rejected()

    def test_empty_callback(self):
        self.rejected(lambda receipt,plan:None)

    def test_true_without_registration(self):
        self.rejected(lambda receipt,plan:True)

    def test_numeric_success_rejected(self):
        official=self.load()
        def returns_number(receipt,plan):
            official(receipt,plan)
            return 1
        self.rejected(returns_number)

    def test_wrong_directory(self):
        official=self.load()
        def moved(r,p):
            official(r,p)
            other=self.root/self.entry.name
            File.data[other]=self.entry.read_bytes()
            r['registration']['path']=str(other)
            return True
        self.rejected(moved)

    def test_pid_changed_after_check(self):
        official=self.load()
        def changed(r,p):
            official(r,p)
            r['new_web_pid']=PID+1
            return True
        self.rejected(changed)

    def test_proof_changed_after_check(self):
        official=self.load()
        def changed(r,p):
            official(r,p)
            File.data[self.entry]+=b'\n'
            return True
        self.rejected(changed)

    def test_verifier_changed_after_load(self):
        official=self.load()
        File.data[self.path]+=b'\n'
        self.rejected(official)

    def pending(self):
        File.data.pop(self.entry)
        with self.assertRaises(RuntimeError):self.after_swap()
        self.assertEqual(list(self.records),['UNVERIFIED.json','RECOVERY_PENDING.json'])
        self.assertNotIn('INSTALLED.json',self.records)
        self.assertNotIn('ROLLBACK.json',self.records)

    def test_partial_restore_pending(self):
        self.partial=True
        self.pending()
        self.assertTrue(self.records['RECOVERY_PENDING.json']['supervisor_held'])
        self.assertTrue(self.frozen)

    def test_recovery_health_failed(self):
        self.restart_fail=True
        self.pending()
        self.assertEqual(self.records['RECOVERY_PENDING.json']['phase'],'restart')
        self.validate(self.plan,self.folder)

    def test_backup_changed_pending(self):
        File.data[next(iter(self.backups.values()))]=b'modified'
        self.pending()
        self.assertNotIn('restore',self.actions)

def wrong_pin(key):
    def test(self):
        self.proof['pins'][key]='0'*64
        self.publish()
        self.rejected()
    return test

for n,key in enumerate(KEYS):
    setattr(Registration,'test_wrong_pin_'+str(n),wrong_pin(key))

if __name__=='__main__':
    tests=unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])
    names=[t.id().removeprefix('__main__.') for suite in tests for t in suite]
    result=unittest.TextTestRunner(verbosity=1).run(tests)
    if not result.wasSuccessful():sys.exit(1)
    assert all(p.read_bytes()==sources[name] for name,p in FILES.items())
    print(json.dumps(dict(status='PASS_SYNTHETIC_ONLY',finding='R07',revision=9,
        installer_sha256=pins['installer'],verifier_sha256=pins['verifier'],
        files={p.name:pins[k] for k,p in FILES.items()},suite_sha256=sha(Path(__file__).read_bytes()),
        r07=sum(n.startswith('Registration.') for n in names),
        r01=sum(n.startswith('Recovery.') for n in names),
        passed=result.testsRun,tests=names,verified_keys=KEYS,
        valid='INSTALLED.json with registration and verified_by',
        invalid='UNVERIFIED.json then ROLLBACK.json after simulated restore and health',
        incomplete='RECOVERY_PENDING.json without successful install or rollback',
        limits='Isolated AST functions and post-swap branch. Simulated files, routes, process identity, suspension, restore and health. No live activation, real clock or authenticated access tested. Freshness tolerance in verifier: 1 second.',
        deployed=False,network=False,runtime_access=False,source_pins_unchanged=True),indent=2))

