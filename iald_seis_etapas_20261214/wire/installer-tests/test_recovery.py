"""In-memory unit seams only. Never import the installer or invoke deploy."""
import ast
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace
from contextlib import contextmanager
import unittest

HERE=Path(__file__).resolve().parent
SOURCE=HERE.parents[1]/'integration'
FILE=SOURCE/'pilot_install_r3.py'
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
tree=ast.parse(FILE.read_bytes())
deploy=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='deploy')
startup=next(n for n in deploy.body if isinstance(n,ast.Try) and any(
    isinstance(x,ast.Name) and x.id=='verify_live' for x in ast.walk(n)))
def require(ok,message):
    if not ok: raise RuntimeError(message)
class Gone(Exception):pass

class Process:
    def __init__(self,f,pid,created):
        self.f,self.pid,self.created=f,pid,created
        self.frozen=False
    def create_time(self):return self.created
    def status(self):return 'stopped' if self.frozen else 'running'
    def cmdline(self):return ['synthetic']
    def ppid(self):return self.f.parent_pid
    def children(self):return list(self.f.web)
    def suspend(self):
        if self.pid==20 and self.f.crash:
            self.f.web.clear()
            raise Gone()
        self.frozen=True
    def resume(self):self.frozen=False
    def terminate(self):
        assert self.pid==20 and self.frozen and self.f.parent.frozen
        self.f.web.clear()
        self.f.killed.append(self.pid)
    def wait(self,timeout):pass

class Recovery(unittest.TestCase):
    def setUp(self):
        self.web,self.listeners,self.killed=[],[],[]
        self.parent_pid=10
        self.parent=Process(self,10,101)
        self.owner={'old_web_pid':19,'supervisor_pid':10,'supervisor_created':101}
        self.crash=False
        self.changed=False
        self.busy=False
        self.partial=False
        self.guard_calls=0
        self.state={}
        self.targets=['new','new','added']
        self.maint=SimpleNamespace(_active=None,ROOT=HERE,
            _web_processes=lambda:list(self.web),_listeners=lambda:list(self.listeners),
            _has_script=lambda proc,path:True)
        self.fake=SimpleNamespace(Process=lambda pid:self.parent,STATUS_STOPPED='stopped',NoSuchProcess=Gone)
        def isolated(name,*args,**kwargs):
            return {'maintenance':self.maint,'psutil':self.fake}[name]
        self.env={'__builtins__':dict(vars(__import__('builtins')),__import__=isolated),
                  'require':require,'assert_quiesced':self.guard,'stopped_web':self.stopped}
        helper=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='_recover_startup')
        # This is the only executable function extracted from the new source.
        # Its imports can resolve only to the two in-memory doubles above.
        exec(compile(ast.Module([helper],type_ignores=[]),'isolated-recovery','exec'),self.env)

    @contextmanager
    def stopped(self,preflight):
        self.parent.suspend()
        preflight()
        self.web.clear()
        self.listeners.clear()
        r=dict(self.owner,resume_allowed=False)
        try:yield r
        finally:
            if r['resume_allowed']:self.parent.resume()

    def guard(self):
        require(self.parent.frozen and not self.web and not self.listeners,'not quiet')

    def preflight(self):
        require(self.parent.frozen and all(c.frozen or self.listeners for c in self.web),'not frozen')
        require(not self.changed and not self.busy,'CAS or busy')

    def rollback(self,guard):
        for i,value in enumerate(['old','old','parked']):
            guard()
            self.guard_calls+=1
            self.targets[i]=value
            if self.partial and i==0:
                raise RuntimeError('partial restore')

    def recover(self):
        return self.env['_recover_startup'](self.owner,self.preflight,self.rollback,self.state)

    def good(self):
        r=self.recover()
        self.assertEqual(r['supervisor_pid'],10)
        self.assertEqual(r['supervisor_created'],101)
        self.assertTrue(r['resume_allowed'])
        self.assertFalse(self.parent.frozen)
        self.assertEqual(self.targets,['old','old','parked'])
        self.assertEqual(self.guard_calls,3)

    def refused(self):
        with self.assertRaises(RuntimeError):self.recover()
        self.assertEqual(self.targets,['new','new','added'])
        self.assertFalse(self.killed)

    def test_import_failure_no_child(self): self.good()
    def test_no_listener(self):
        self.web=[Process(self,20,102)]
        self.good()
        self.assertEqual(self.killed,[20])

    def test_crash_in_suspend(self):
        self.web=[Process(self,20,102)]
        self.crash=True
        self.good()
        self.assertFalse(self.killed)

    def test_healthy_child(self):
        self.web=[Process(self,20,102)]
        self.listeners=[SimpleNamespace(pid=20)]
        self.good()

    def test_foreign_port(self):
        self.listeners=[SimpleNamespace(pid=99)]
        self.refused()
        self.assertFalse(self.parent.frozen)

    def test_supervisor_replaced(self):
        self.parent.created=200
        self.refused()

    def test_supervisor_wrong_script(self):
        self.maint._has_script=lambda *args:False
        self.refused()

    def test_unrelated_child(self):
        self.parent_pid=99
        self.web=[Process(self,20,102)]
        self.refused()

    def test_ambiguous(self):
        self.web=[Process(self,20,102),Process(self,21,103)]
        self.refused()

    def test_busy(self):
        self.web=[Process(self,20,102)]
        self.busy=True
        self.refused()
        self.assertFalse(self.web[0].frozen)

    def test_third_party_before_write(self):
        self.changed=True
        self.refused()

    def test_mid_restore_error_holds(self):
        self.partial=True
        with self.assertRaisesRegex(RuntimeError,'partial'):self.recover()
        self.assertTrue(self.parent.frozen and self.state['supervisor_held'])
        self.assertEqual(self.targets,['old','new','added'])

    def test_port_changed_before_second_write(self):
        def restore(guard):
            guard()
            self.listeners=[SimpleNamespace(pid=99)]
            guard()
        self.rollback=restore
        with self.assertRaises(RuntimeError):self.recover()
        self.assertTrue(self.parent.frozen)

    def test_r07_callback_and_401(self):
        self.assertEqual(ast.unparse(deploy.args),'folder, approval, approved_sha, verify_live')
        self.assertIn('response.status == 401',ast.unparse(startup.body[-2]))
        node=startup.body[-1]
        self.assertIn('verify_live(receipt, plan) is not False',ast.unparse(node))
        calls=[]
        def check(fn):
            # Evaluate only the callback expression against synthetic values.
            return eval(compile(ast.Expression(node.value),'isolated-callback','eval'),
                        dict(require=require,receipt=1,plan=2,verify_live=fn))
        check(lambda r,p:calls.append((r,p)))
        self.assertEqual(calls,[(1,2)])
        with self.assertRaises(RuntimeError):check(lambda r,p:False)
        with self.assertRaises(ValueError):check(lambda r,p:(_ for _ in ()).throw(ValueError('route missing')))

    def test_receipts_and_guards_static(self):
        handler=ast.unparse(startup.handlers[0])
        self.assertIn('RECOVERY_PENDING.json',handler)
        self.assertIn('pin(path) == before',handler)
        self.assertLess(handler.index('await_restart(recovery'),handler.index('ROLLBACK.json'))
        self.assertIn('validate(plan, folder, True)',handler)
        self.assertNotIn('INSTALLED.json',handler)
        self.assertNotIn('maintenance._active =',ast.unparse(tree))

if __name__=='__main__':
    results=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Recovery))
    if not results.wasSuccessful():raise SystemExit(1)
    print(json.dumps(dict(status='PASS_SIMULATED_ONLY',checks=results.testsRun,origin=sha(SOURCE/'pilot_install.py'),
          candidate=sha(FILE),tests=sha(Path(__file__)),installer_run=False,live=False,
          scope='Isolated recovery helper with process and restore doubles. Static receipt and callback placement. No deployment, live accounts, processes or network.')))

