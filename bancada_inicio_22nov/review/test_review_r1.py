"""Independent, offline review. AST bodies only; no production imports or IO."""
import ast, contextlib, ctypes, datetime, hashlib, inspect, io, json, os, re, sys, types
from pathlib import Path, PureWindowsPath
from unittest.mock import Mock

W = Path(__file__).resolve().parent.parent
OUT = W / 'review'
S = W / 'staged/iniciar_persistente.py'
I = W / 'install.py'
O = Path('C:/IALD/Bancada_Um/ferramentas/iniciar_persistente.py')
source, installer, original = S.read_bytes(), I.read_bytes(), O.read_bytes()
sha = lambda b: hashlib.sha256(b).hexdigest()
tests = []
def test(name, fn):
    try:
        detail = fn()
        tests.append(dict(name=name, status='PASS', detail=detail))
    except Exception as e:
        tests.append(dict(name=name, status='FAIL', error=type(e).__name__, detail=str(e)))
def require(value, message='assertion failed'):
    if not value: raise AssertionError(message)
def deny(*a, **k): raise AssertionError('UNMOCKED_SIDE_EFFECT_FORBIDDEN')
def winerror(code):
    e = OSError(code, 'synthetic Windows failure'); e.winerror = code; return e
def module():
    c = types.SimpleNamespace(**{n:getattr(ctypes,n) for n in ('Structure','c_longlong','c_ulong','c_size_t','c_ulonglong','c_int','c_void_p','byref','sizeof')})
    c.WinDLL = Mock(side_effect=deny); c.WinError = winerror; c.get_last_error = lambda: 5
    sub = types.SimpleNamespace(DETACHED_PROCESS=8, CREATE_NEW_PROCESS_GROUP=512, CREATE_BREAKAWAY_FROM_JOB=0x1000000, CREATE_NO_WINDOW=0x8000000, DEVNULL=-3, Popen=Mock(side_effect=deny), run=Mock(side_effect=deny))
    ns = dict(contextlib=contextlib, ctypes=c, subprocess=sub, hashlib=hashlib, json=json, re=re, os=types.SimpleNamespace(environ={}), time=types.SimpleNamespace(monotonic=Mock(return_value=0),sleep=Mock()), msvcrt=types.SimpleNamespace(locking=Mock(),LK_NBLCK=2,LK_UNLCK=0), ROOT='fixture', PYW='fixture/pythonw.exe', SERVER='fixture/server.py', PS='fixture/ps.exe', INSPECT='never executed', STATE=Mock(), MANIFEST=Mock(), PENDING=Mock())
    tree = ast.parse(source)
    nodes = [n for n in tree.body if isinstance(n,(ast.FunctionDef,ast.ClassDef)) and n.name not in ('NoRedirect','api','drain_and_stop')]
    exec(compile(ast.Module(body=nodes,type_ignores=[]), str(S), 'exec'),ns)
    ns['api']=Mock(side_effect=deny)
    return ns
def raised(fn, step, kind=Exception):
    try: fn()
    except kind as e:
        require(getattr(e,'bancada_step',None)==step, repr(vars(e)))
        return type(e).__name__
    raise AssertionError('expected refusal')
def policy(injob, flags, expected, fail=None):
    n=module(); kernel=Mock()
    def isjob(handle, job, ptr):
        require(handle.value==ctypes.c_void_p(-1).value and job is None)
        if fail=='isjob': return 0
        ptr._obj.value=injob; return 1
    def query(handle, cls, ptr, size, returned):
        require(handle is None and cls==9 and size==144 and returned is None)
        if fail=='query': return 0
        if fail=='typing': raise ctypes.ArgumentError('synthetic pointer type error')
        ptr._obj.basic.flags=flags; return 1
    kernel.IsProcessInJob.side_effect=isjob; kernel.QueryInformationJobObject.side_effect=query
    n['ctypes'].WinDLL=Mock(return_value=kernel)
    if expected is None: raised(n['launch_flags'],'launch.job_policy')
    else: require(n['launch_flags']()==expected)
    if not injob: kernel.QueryInformationJobObject.assert_not_called()
for label,inside,flags,result,error in [
    ('nojob',0,0,520,None),('flags0',1,0,520,None),('breakaway',1,0x800,0x1000208,None),
    ('silent',1,0x1000,520,None),('kill',1,0x2000,None,None),('kill_breakaway',1,0x2800,0x1000208,None),
    ('kill_silent',1,0x3000,520,None),('both_breakaway_bits',1,0x1800,520,None),
    ('query_failure',1,0,None,'query'),('isjob_failure',1,0,None,'isjob'),('ctypes_argument_failure',1,0,None,'typing')]:
    test('policy_'+label,lambda a=inside,b=flags,c=result,d=error:policy(a,b,c,d))
def layout():
    n=module(); b=n['JobBasicLimits']; e=n['JobExtendedLimits']
    values=dict(pointer=ctypes.sizeof(ctypes.c_void_p),basic=ctypes.sizeof(b),extended=ctypes.sizeof(e),flags=b.flags.offset,io=e.io.offset,memory=e.process_memory.offset)
    require(values==dict(pointer=8,basic=64,extended=144,flags=16,io=64,memory=112),str(values)); return values
test('ctypes_windows_x64_layout',layout)
def static_preservation():
    a=ast.parse(original); b=ast.parse(source)
    def selected(tree,name):
        n=next(n for n in tree.body if getattr(n,'name',None)==name);n.decorator_list=[];return ast.dump(n)
    for name in ('start_lock','process','identity','same_process','api','drain_and_stop'):
        require(selected(a,name)==selected(b,name),name+' changed')
    def constant(tree): return ast.literal_eval(next(n.value for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='INSPECT' for t in n.targets)))
    require(constant(a)==constant(b),'PowerShell identity guard changed')
    require(inspect.signature(module()['verify_listener']).parameters['check_admission'].default is True)
    return 'identity/lock/stop/API unchanged; deployment admission default True'
test('static_identity_lock_and_deployment_guard',static_preservation)
OWNER=dict(pid=73,created='synthetic-time',state='listening')
def listener(mode):
    n=module(); changed=dict(OWNER,pid=74); n['process']=Mock(side_effect=[OWNER,changed] if mode=='race' else None,return_value=OWNER)
    n['api']=Mock(side_effect=lambda route: {'ok':True,'v':'fixture'} if route=='contratos' else {'quiescing': mode=='closed'})
    kw={} if mode in ('default','closed') else {'check_admission':False}
    if mode in ('closed','race'): raised(lambda:n['verify_listener']({'v':'fixture'},owner=OWNER,**kw),'verify.listener')
    elif mode=='wrong_child': raised(lambda:n['verify_listener']({'v':'fixture'},child=types.SimpleNamespace(pid=999,poll=lambda:None),**kw),'verify.listener')
    else: n['verify_listener']({'v':'fixture'},owner=OWNER,**kw)
    routes=[c.args[0] for c in n['api'].call_args_list]
    require(routes==(['contratos','atividades'] if mode in ('default','closed') else [] if mode=='wrong_child' else ['contratos']),str(routes))
for mode in ('default','closed','health','race','wrong_child'):test('listener_'+mode,lambda m=mode:listener(m))
def ensure_case(mode):
    n=module(); events=[]
    @contextlib.contextmanager
    def lock():
        if mode=='lock_fail': raise PermissionError('synthetic lock failure')
        events.append('lock')
        try: yield
        finally: events.append('unlock')
    n['start_lock']=lock
    n['PENDING'].exists.side_effect=[True] if mode=='pending' else [False,True] if mode=='late_pending' else [False,False]
    data=json.dumps({'deployment_id':'fixture','canonical':{'version':'fixture','script':{'sha256':'synthetic'},'seal':{'sha256':'synthetic'}}}).encode()
    n['MANIFEST'].read_bytes.return_value=data
    if mode=='manifest':n['MANIFEST'].read_bytes.side_effect=ValueError('synthetic bad manifest')
    n['process']=Mock(return_value={'state':'absent'} if mode=='cold' else OWNER)
    n['launch']=Mock(return_value=types.SimpleNamespace(pid=73,poll=lambda:None))
    n['api']=Mock(return_value=dict(n['identity'](data),ok=True))
    if mode=='cold':n['process'].side_effect=[{'state':'absent'},OWNER,OWNER]
    if mode in ('pending','manifest','late_pending','lock_fail'):
        raised(n['ensure'],{'pending':'startup.manifest','manifest':'startup.manifest','late_pending':'startup.maintenance','lock_fail':'startup.lock'}[mode])
    else:n['ensure']()
    require(events==([] if mode=='lock_fail' else ['lock','unlock']),str(events))
    if mode in ('pending','manifest','lock_fail'):n['process'].assert_not_called();n['launch'].assert_not_called()
    else:
        require([c.args[0] for c in n['api'].call_args_list]==['contratos'])
        require(n['launch'].call_count==(1 if mode=='cold' else 0))
for mode in ('cold','present','pending','late_pending','lock_fail','manifest'):test('ensure_mock_'+mode,lambda m=mode:ensure_case(m))
def stages():
    n=module()
    for exc in (PermissionError('synthetic'), ctypes.ArgumentError('synthetic')):
        try:
            with n['startup_step']('outer'):
                with n['startup_step']('inner'):raise exc
        except Exception as seen:require(seen is exc and seen.bancada_step=='inner')
    n['subprocess'].run.side_effect=PermissionError('synthetic')
    raised(n['process'],'process.inspect')
    n['process']=Mock(return_value={'state':'absent'}); n['MANIFEST'].read_bytes.side_effect=PermissionError('synthetic')
    raised(n['launch'],'launch.prepare')
test('exception_identity_and_innermost_stage',stages)

# Virtual installer filesystem; no import of activity/baseline or production helper.
def install_case(mode):
    files={'stage':b'x=2\n','target':b'x=1\n'}; events=[]; drift=b'x=99\n'
    class VPath:
        def __init__(self,name):self.key=str(name)
        def __truediv__(self,name):return VPath('stage' if str(name)=='staged/iniciar_persistente.py' else str(name))
        @property
        def name(self):return self.key
        def with_name(self,name):return VPath(name)
        def __str__(self):return self.key
        def exists(self):return True
        def read_bytes(self):
            value=files[self.key]
            if self.key=='stage' and mode=='target_drift':files['target']=drift
            if self.key=='stage' and mode=='candidate_drift':files['stage']=b'x=3\n'
            return value
        def open(self,mode):
            require(mode=='xb' and self.key not in files)
            path=self
            class F(io.BytesIO):
                def fileno(self):return 123
                def __exit__(self,*args):files[path.key]=self.getvalue();self.close()
            return F()
    base={'process':{'pid':73},'manifest':'m','server':'s','contract':'c','helper_in_manifest':False,'startup':{'sha256':sha(files['target'])}}
    def read(path):
        k=str(path)
        if k=='BASELINE.json':return base
        if k.endswith('_RUN.json'):return {'startup_sha256':sha(files['stage'])}
        if k.endswith('_TEST.json'):return {'result':'PASS'}
        if k.endswith('_CLEANUP.json'):return {'removed':True}
        return {'status':'FAIL' if mode=='review_fail' else 'PASS','candidate_sha256':sha(files['stage'])}
    def replace(src,dst):events.append('replace');files[str(dst)]=files.pop(str(src))
    def snapshot():return dict(base,startup={'sha256':sha(files['target'])})
    ns=dict(ast=ast,datetime=datetime,json=json,os=types.SimpleNamespace(fsync=lambda fd:None,replace=replace),uuid=types.SimpleNamespace(uuid4=lambda:types.SimpleNamespace(hex='fixture')),m=types.SimpleNamespace(read=read,sha=lambda p:sha(files[str(p)]),evidence=lambda p:{'path':str(p),'sha256':sha(files[str(p)])} if str(p) in files else {'path':str(p)},write_new=lambda p,r:events.append('receipt')),W=VPath('work'),TARGET=VPath('target'),snapshot=snapshot,check=lambda:None)
    node=next(n for n in ast.parse(installer).body if isinstance(n,ast.FunctionDef) and n.name=='install')
    exec(compile(ast.Module(body=[node],type_ignores=[]),str(I),'exec'),ns)
    error=None
    try:
        with contextlib.redirect_stdout(io.StringIO()):ns['install'](VPath('review'))
    except Exception as e:error=type(e).__name__+': '+str(e)
    result=dict(events=events,error=error,target=files['target'].decode(),backup=[v.decode() for k,v in files.items() if '.bak_' in k])
    if mode=='normal':require(error is None and events==['replace','receipt'] and result['backup']==['x=1\n'],str(result))
    if mode=='review_fail':require(error and not events and files['target']==b'x=1\n',str(result))
    if mode=='target_drift':require('replace' not in events,'Baseline drift overwritten: '+str(result))
    if mode=='candidate_drift':require('replace' not in events,'Unreviewed bytes installed before failure: '+str(result))
    return result
for mode in ('normal','review_fail','target_drift','candidate_drift'):test('installer_'+mode,lambda m=mode:install_case(m))

def evidence():
    receipts=[]
    for stem in ('COLD','IDEMPOTENCE'):
        r=json.loads((W/(stem+'_TEST.json')).read_bytes())
        for key in ('run','scheduler'):
            p=Path(r[key]['path']);require(sha(p.read_bytes())==r[key]['sha256'],key+' hash')
        run=json.loads((W/(stem+'_RUN.json')).read_bytes())
        require(run['startup_sha256']==sha(source),'tested candidate differs')
        require(r['result']=='PASS' and r['runner_exited'] and r['child_alive_after_task_seconds']>27 and r['launch_count']==1 and r['health_paths']==['/api/contratos'])
        receipts.append(r['child'])
    require(receipts[0]==receipts[1])
    for name in ('FIXTURE_CLEANUP.json','PROBE_CLEANUP.json'):require(json.loads((W/name).read_bytes())['removed'])
    require((W/'fixture/estado/EXIT_40496718.json').exists())
    return 'parent evidence hashes verified; scheduler not executed by reviewer'
test('parent_evidence_pins_and_scope',evidence)

def write_new(name,value):
    path=OUT/name;data=(json.dumps(value,ensure_ascii=False,indent=2)+'\n').encode()
    with path.open('xb') as f:f.write(data)
    require(path.read_bytes()==data)
write_new('TESTS_R1.json',dict(tests=tests,passed=sum(x['status']=='PASS' for x in tests),failed=sum(x['status']=='FAIL' for x in tests),safety='AST isolation; all side-effect dependencies mocked; no production import/process/API/scheduler',candidate_sha256=sha(source),installer_sha256=sha(installer)))
findings=[]
for name,title,detail in [
    ('installer_target_drift','Baseline não vinculado aos bytes old','snapshot precede TARGET.read_bytes; mudança nesse intervalo é capturada como old e sobrescrita, apesar de divergir do baseline aprovado. Comparar SHA256(old) com base.startup.sha256 e manter CAS final.'),
    ('installer_candidate_drift','Bytes new não vinculados ao parecer','new é lido antes dos hashes por caminho. Uma troca do staged permite validar outro conteúdo e instalar new não aprovado; o assert posterior detecta somente após a troca, sem restauração. Calcular SHA256(new) uma vez e compará-lo com review e ambos RUN; verificar bytes instalados contra esse mesmo digest.')]:
    t=next(t for t in tests if t['name']==name)
    if t['status']=='FAIL':findings.append(dict(severity='MEDIUM',file=str(I),title=title,detail=detail,reproduction=t))
findings.append(dict(severity='LOW',file=str(S),title='Assinaturas ctypes implícitas',detail='IsProcessInJob/QueryInformationJobObject não declaram argtypes/restype. Layout Windows x64 medido corretamente (64/144 bytes); argumentos atuais usam ponteiros explícitos, portanto nenhum erro de truncamento demonstrado. ArgumentError sintético preservou launch.job_policy. Declarar assinaturas explicita o contrato; residual não bloqueante.'))
report=dict(status='FAIL' if any(t['status']=='FAIL' for t in tests) else 'PASS',candidate_sha256=sha(source),installer_sha256=sha(installer),original_sha256=sha(original),reviewer='independent-codex-reviewer',scope='ORDEM001 startup: staged helper + install.py; no deployment or mission mutation',findings=findings,tests=dict(passed=sum(t['status']=='PASS' for t in tests),failed=sum(t['status']=='FAIL' for t in tests),artifact=str(OUT/'TESTS_R1.json'),sha256=sha((OUT/'TESTS_R1.json').read_bytes())),limits=['Cold/idempotence are parent evidence verified by hash, not repeated.','Physical logon remains untested until restart.','Nested jobs and other Scheduler environments are not covered by flags0 fixture.','No production process, launch, ensure, WinAPI, HTTP request, scheduler or service operation executed. Function bodies ran only in isolated namespaces with mocked side effects.','No science/selos review; no mission claim/accept/transition.'],source_pins={p.name:sha(p.read_bytes()) for p in (W/'PATCH.diff',W/'PROBE_PARENT.json',W/'PROBE_OBSERVED.txt',W/'COLD_TEST.json',W/'IDEMPOTENCE_TEST.json',W/'FIXTURE_CLEANUP.json',W/'PROBE_CLEANUP.json')},created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
require(S.read_bytes()==source and I.read_bytes()==installer and O.read_bytes()==original,'source changed during review')
write_new('REVIEW_R1.json',report)
print(json.dumps({'status':report['status'],'passed':report['tests']['passed'],'failed':report['tests']['failed'],'candidate_sha256':report['candidate_sha256'],'failures':[t for t in tests if t['status']=='FAIL']},ensure_ascii=False,indent=2))
