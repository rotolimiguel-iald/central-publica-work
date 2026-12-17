"""Independent isolated public kernel checks. Run with python -I -B, no web/app startup."""
import ast, contextlib, gc, hashlib, json, os, sys, tempfile, threading, time, types, weakref
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch
assert sys.flags.isolated and sys.dont_write_bytecode
R=Path(__file__).resolve().parent
G=R.parent
assert R.name=='review' and G.name=='iald_jev_kernel_ram_20261215'
P=G.parent/'iald_carteira_jev_20261215'
def audit(ev,args):
    if ev in ('socket.connect','socket.getaddrinfo','socket.bind','subprocess.Popen','os.system'):
        raise AssertionError('external operation')
    if ev=='open' and isinstance(args[0],(str,bytes)):
        p=Path(os.fsdecode(args[0])).absolute()
        if 'projetos_pyhton' in p.parts: raise AssertionError('live access')
        if args[2] & (os.O_CREAT|os.O_WRONLY|os.O_RDWR|os.O_TRUNC):
            assert p.is_relative_to(R)
sys.addaudithook(audit)
def digest(b): return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_bytes())
def enc(x):return json.dumps(x,ensure_ascii=False,separators=(',',':')).encode()
plan=load(G/'release/PLAN.json')
pins={v['key']:v['after'] for v in plan['rows']}
pins.update({'iald_retrieval.py':plan['lineage']['iald_retrieval.py'],'iald_kernel.py':next(v['after'] for v in load(P/'release/PLAN.json')['rows'] if v['key']=='iald_kernel.py')})
def module_copy(name,path):
    b=path.read_bytes()
    assert digest(b)==pins[name+'.py']
    m=sys.modules[name]=types.ModuleType(name)
    m.__file__=str(path)
    exec(compile(b,name+'.py','exec'),vars(m))
    return m
retr=module_copy('iald_retrieval',P/'latency_c/before/iald_retrieval.py')
kernel=module_copy('iald_kernel',P/'latency_c/stage/iald_kernel.py')
mod=module_copy('iald_science_snapshot',G/'stage/iald_science_snapshot.py')
SYS=mod.ScienceSnapshot
sys.modules['iald_jev_control']=types.SimpleNamespace(validate_contract=lambda cfg:None)
web=(G/'stage/iald_web_server.py').read_bytes()
assert digest(web)==pins['iald_web_server.py']
nodes=[n for n in ast.parse(web).body if isinstance(n,ast.FunctionDef) and n.name in ('_capture_science','_sample_public_index')]
assert len(nodes)==2
checks=[]
def ok(label,cond):
    assert cond,label
    checks.append(label)
def fail(label,callback,expected=ValueError):
    try: callback()
    except expected: checks.append(label)
    else: raise AssertionError(label)
def record(name,data):return {'path':name,'sha256':digest(data),'bytes':len(data)}
def write(path,data):
    assert path.resolve().is_relative_to(R)
    path.write_bytes(data)
with tempfile.TemporaryDirectory(dir=R,prefix='lean_fixture_') as tmp:
    root=Path(tmp); files=root/'kernel';files.mkdir()
    pointer=root/'iald_nucleo_fixo.json'
    seed=digest(b'public-control-v1')
    alphabet='lemma SolarAlpha : True := by trivial\n'
    lean=(alphabet*36+'theorem finalBlock : True := by trivial\n').encode()
    data={'TGL.lean':lean,'TGLExt.lean':lean,'Alpha.lean':b'lemma UniformTie : True := by trivial\n','Gamma.lean':b'lemma UniformTie : True := by trivial\n','TGLExt/Ponte.lean':'-- Ação modular, β ponte_estrelar\n'.encode(),'lakefile.toml':b'fixture','lean-toolchain':b'fixture'}
    (files/'TGLExt').mkdir()
    for name,b in data.items():write(files/name,b)
    def manifest(d):
        return enc(dict(format=1,lean_toolchain='fixture',source_sha256=seed,files=[record(n,b) for n,b in d.items()]))
    km=files/'kernel_manifest.json'
    write(km,manifest(data))
    proof=enc(dict(source_sha256=seed,scope='mock',compiler='fixture',dependencies=[],created_at='now',files={'TGL.lean':dict(file_sha256=digest(lean))}))
    write(root/'proof',proof)
    doc='PublicAlpha'
    row=dict(document_id='pub',id='article',start_char=0,end_char=len(doc),text=doc,sha256=digest(doc.encode()))
    blobs={'units':enc([row]),'doc':doc.encode(),'prefix':b'public','jev':enc(dict(release='v417',source_sha256=seed,anchors=[dict(file='TGL.lean',sha256=digest(lean))]))}
    for name,b in blobs.items():write(root/name,b)
    cfg=dict(schema=mod.SCHEMA,identity=dict(release='v417',source_sha256=seed),documents=[dict(id='pub',path='doc')],artifacts=[record(n,b) for n,b in blobs.items()],kernel_root='kernel',kernel_verification='proof',prefix_file='prefix',units_file='units',jev_file='jev')
    raw=enc(cfg);write(root/'manifest',raw)
    cert=enc(dict(deployment=dict(cfg['identity'],manifest_sha256=digest(raw))))
    (root/'pkg').mkdir()
    certfile=root/'pkg/manifest.json';write(certfile,cert)
    ptr=enc(dict(science_snapshot=dict(path=str(root/'manifest'),sha256=digest(raw),packages=dict(haiku55=dict(path=str(root/'pkg'),manifest_sha256=digest(cert))))))
    write(pointer,ptr)
    def job(): return SYS.capture(pointer,expected_pointer=ptr)
    def boot(): return SYS.capture(pointer,prime_public_index=True)
    cold=job()
    ok('miss defers until first search',cold.catalog._index is None)
    eager=SYS.capture(pointer)
    ok('ordinary eager capture does not prime',mod._public_lean==(None,None) and eager.catalog._index is not None)
    fail('reject prime on job',lambda:SYS.capture(pointer,expected_pointer=ptr,prime_public_index=True))
    startup=boot();shared=startup.catalog._index
    x=job();y=job()
    ok('shared immutable index only',x.catalog._index is shared is y.catalog._index and shared is mod._public_lean[1] and x is not y and x.catalog is not y.catalog and x._units is not y._units and x._documents is not y._documents and x.catalog._pending_documents is None)
    ok('same vocabulary only',x._units[0]['_terms'] is startup._units[0]['_terms'] and type(x._units[0]['_terms']) is frozenset)
    queries=['SolarAlpha','finalBlock','True lemma','modular ação','ponte_estrelar','unseenXYZ','SolarAlpha ponte','β ponte']
    for q in queries:
        for limit in (1,3,10):
            assert x.catalog.search(q,limit)==eager.catalog.search(q,limit)==cold.catalog.search(q,limit)
    ok('24 exact equivalences including ties, overlap, missing and accented terms',len(queries)==8)
    ok('no mutation through returned metadata',x.catalog.list_files()==eager.catalog.list_files() and x.catalog.verification()==eager.catalog.verification())
    import operator
    fail('block cannot be edited',lambda:operator.setitem(shared.blocks,0,()),TypeError)
    fail('counts immutable',lambda:operator.setitem(shared.blocks[0][4],'changed',1),TypeError)
    fail('postings immutable',lambda:operator.setitem(shared.postings,'changed',(1,)),TypeError)
    fail('posting sequence immutable',lambda:operator.setitem(next(iter(shared.postings.values())),0,0),TypeError)
    fail('index attribute immutable',lambda:setattr(shared,'postings',{}),AttributeError)
    one=x.catalog.search('SolarAlpha')
    one['results'][0]['matched_terms'].append('injected')
    ok('detached search output',y.catalog.search('SolarAlpha')==eager.catalog.search('SolarAlpha'))
    def worker(i):
        snap=job()
        assert snap.catalog._index is shared
        assert snap.catalog.search('finalBlock')==eager.catalog.search('finalBlock')
        snap.catalog.search('fixturemarker'+str(i))
        return weakref.ref(snap),weakref.ref(snap.catalog)
    with ThreadPoolExecutor(max_workers=8) as pool: refs=list(pool.map(worker,range(24)))
    gc.collect()
    ok('concurrent jobs collectible, no query retained',all(q() is None for pair in refs for q in pair) and 'fixturemarker' not in repr(mod._public_lean))
    for path,body in [(files/'TGL.lean',lean),(root/'doc',doc.encode()),(root/'manifest',raw),(certfile,cert)]:
        write(path,b'X'+body[1:])
        fail('tamper '+path.name,job)
        fail('failed priming '+path.name,boot)
        assert mod._public_lean[1] is shared
        write(path,body)
    write(root/'proof',proof.replace(seed.encode(),b'0'*64))
    fail('wrong evidence',job);write(root/'proof',proof)
    write(km,manifest(dict(reversed(list(data.items())))))
    reordered=job()
    ok('reordered manifest misses',reordered.catalog._index is None)
    ref=SYS.capture(pointer)
    initial_order=x.catalog.search('UniformTie')['results']
    changed_order=reordered.catalog.search('UniformTie')['results']
    ok('equal scores and new tie order',len(changed_order)==2 and changed_order[0]['score']==changed_order[1]['score'] and [v['path'] for v in changed_order]==['Gamma.lean','Alpha.lean'] and initial_order==list(reversed(changed_order)))
    ok('reordered index is local and matches eager ranker',reordered.catalog._index is not shared and all(reordered.catalog.search(q)==ref.catalog.search(q) for q in queries+['UniformTie']))
    write(km,manifest(data))
    updated=dict(data);updated['TGLExt.lean']=lean.replace(b'SolarAlpha',b'LunarAlpha')
    write(files/'TGLExt.lean',updated['TGLExt.lean']);write(km,manifest(updated))
    fresh=job()
    ok('new content gets local index, old snapshot stays stable',fresh.catalog._index is None and fresh.catalog.search('LunarAlpha')['results'] and not x.catalog.search('LunarAlpha')['results'] and mod._public_lean[1] is shared)
    write(files/'TGLExt.lean',lean);write(km,manifest(data))
    write(pointer,ptr+b' ')
    fail('wrong expected pointer',job)
    ok('changed pointer bytes miss',SYS.capture(pointer,expected_pointer=ptr+b' ').catalog._index is None)
    write(pointer,ptr)
    freeze=mod._PublicPassages.freeze
    def replace_at_publication(index):
        obj=freeze(index);write(pointer,ptr+b' ');return obj
    with patch.object(mod._PublicPassages,'freeze',side_effect=replace_at_publication):
        fail('late pointer drift',boot)
    write(pointer,ptr)
    ok('failed prime kept previous entry',mod._public_lean[1] is shared)
    env=types.SimpleNamespace(method='POST',path='/v1/chat/completions',environ={})
    ctx=types.SimpleNamespace(enabled=True,active=True)
    sess={'username':'synthetic_principal_472'}
    fl=types.SimpleNamespace(iald_wallet_job_id='synthetic_job_922')
    ns=dict(os=os,time=time,Path=Path,json=json,SERVE_DIR=str(root),ScienceSnapshot=SYS,request=env,g=fl,session=sess,has_request_context=lambda:ctx.active,iald_pilot=types.SimpleNamespace(current=lambda k:k=='jev' and ctx.enabled),_ram_samples=set(),_ram_generation=1,_ram_sample_lock=threading.Lock(),_startup_science=startup)
    exec(compile(ast.Module(body=nodes,type_ignores=[]),'server_functions','exec'),ns)
    capture=ns['_capture_science']
    folder=root/'.iald_runtime/pilot';folder.mkdir(parents=True)
    for label,obj,attr,value in [('no context',ctx,'active',False),('not pilot',ctx,'enabled',False),('wrong method',env,'method','GET'),('wrong path',env,'path','/other'),('no job',fl,'iald_wallet_job_id',None)]:
        with patch.object(obj,attr,value):
            isolated=capture()
            ok(label,isolated.catalog._index is not shared and not env.environ and not ns['_ram_samples'])
    ns['_sample_public_index']('boot',startup,time.monotonic())
    first=capture()
    ok('only authorized job reuses',first.catalog._index is shared and first is capture())
    with patch.object(fl,'iald_wallet_job_id','another'):
        fail('job drift',capture)
    with patch.dict(sess,username='other'):
        fail('principal drift',capture)
    env.environ={}
    other=capture()
    ok('different request context',other is not first and other.catalog._index is shared)
    logs=[load(p) for p in folder.glob('lean_*.json')]
    ok('two context-free samples',len(logs)==2 and {v['stage'] for v in logs}=={'boot','first'} and all(v['ready'] and v['blocks']==len(shared.blocks) and set(v)=={'schema','pid','stage','release','manifest','blocks','ready','elapsed_ms'} for v in logs) and 'synthetic_' not in str(logs))
    env.environ={};ns['_ram_samples'].clear()
    with patch.dict(ns,{'print':lambda *a,**k:None}):
        with patch.object(Path,'rename',side_effect=OSError('fixture')):
            ok('optional telemetry failure does not block',capture().catalog._index is shared)
    ok('startup index not refreshed from job data',mod._public_lean[1] is shared)
print(json.dumps(dict(result='PASS',checks=checks,threads=8,job_count=24,queries=24,plan_sha256=digest((G/'release/PLAN.json').read_bytes()),sources=pins,script_sha256=digest(Path(__file__).read_bytes()))))
