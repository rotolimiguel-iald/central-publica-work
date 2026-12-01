"""Pure mocks reproduce the exact disappearing scheduler owner; no service calls."""
from contextlib import ExitStack
from hashlib import sha256
import json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import psutil
import install_service_v2 as v2
import install_service_v3 as v3

D=Path(__file__).resolve().parent
def exercise(module, case):
    now=[0]
    starts=[]
    samples=[]
    class Leader:
        def exe(self): return module.TASK_EXE
        def cmdline(self): return [module.TASK_EXE,*module.LAUNCH_ARGS]
        def children(self,recursive):
            if now[0]==0: raise psutil.NoSuchProcess(239804)
            return [child]
    child=SimpleNamespace(pid=77,name=lambda:'python.exe',cmdline=lambda:[module.PY,*module.CHILD_ARGS])
    def loading(): return case=='existing' or bool(starts)
    class Task:
        @property
        def State(self): return 4 if now[0]==0 or loading() or case=='multiple' else 3
        def GetInstances(self,arg):
            n=2 if case=='multiple' else int(self.State==4)
            return SimpleNamespace(Count=n,Item=lambda _:SimpleNamespace(EnginePID=239804))
        def Run(self,arg):
            assert self.State==3 and not starts
            starts.append(now[0])
            if case=='uncertain': raise RuntimeError('mock: dispatched before reply')
    def proc(pid):
        return child if pid==77 else Leader()
    def sample(stage,begin,t,pid,p): samples.append((now[0],pid))
    clock=SimpleNamespace(monotonic=lambda:now[0],sleep=lambda seconds:now.__setitem__(0,now[0]+seconds))
    with ExitStack() as stack:
        for key,value in dict(task=Task,psutil=SimpleNamespace(Process=proc,NoSuchProcess=psutil.NoSuchProcess),
                              sockets=lambda _:(77 if now[0]>=245 and loading() else None),
                              process_chain=lambda p:p,props=lambda *_:{'ok':True},time=clock,
                              startup_sample=sample).items():
            stack.enter_context(patch.object(module,key,value))
        if module is v2:
            try: module.reopen(True,'fixture')
            except psutil.NoSuchProcess as exc:
                assert exc.pid==239804 and starts==[] and samples==[]
                return 'reproduced_v2_leader_children_NoSuchProcess_before_first_sample'
            raise AssertionError('V2 regression did not reproduce')
        if case=='multiple':
            try: module.reopen(True,'fixture')
            except module.StartupPending:
                assert not starts
                return 'ambiguous_instances_untouched'
            raise AssertionError('Expected refusal')
        p,props=module.reopen(True,'fixture',allow_launch=case!='existing')
        assert p is child and props['ok'] and len(starts)==int(case!='existing')
        assert now[0]>=245 and any(age>180 for age,pid in samples) and samples[-1][1]==77
        if starts: assert starts[0]>=3
        return case+'_reached_existing_listener'

checks=[exercise(v2,'exit')]+[exercise(v3,c) for c in ('exit','existing','uncertain','multiple')]
v3.record('R2_WATCHER_TESTS',status='PASS',checks=checks,installer_sha256=sha256(Path(v3.__file__).read_bytes()).hexdigest(),
          test_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
print(checks)
