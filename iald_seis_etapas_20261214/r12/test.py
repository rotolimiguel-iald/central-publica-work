import sys, os, time, hashlib, json, ast, gc, tempfile
from pathlib import Path
from types import SimpleNamespace
from flask import Flask, g, request, session, has_request_context
from unittest.mock import Mock
work=Path(__file__).resolve().parent
app=Path('C:/IALD/projetos_pyhton/IALD')
sys.path.insert(0,str(app))
from iald_science_snapshot import ScienceSnapshot
real=ScienceSnapshot
iald_pilot=SimpleNamespace(current=lambda key:key=='jev' and session.get('username')=='fixture')
def isolated(source):
    code=source.read_text('utf-8-sig')
    unit=next(o for o in ast.parse(code).body if isinstance(o,ast.FunctionDef) and o.name=='_capture_science')
    scope={}
    exec(compile(ast.Module(body=[unit],type_ignores=[]),str(source),'exec'),globals(),scope)
    return scope['_capture_science']
base=isolated(app/'iald_web_server.py')
changed=isolated(work/'stage/iald_web_server.py')
flask=Flask('synthetic'); flask.secret_key=os.urandom(32)
def call(fn):
    before=time.perf_counter()
    s=fn()
    return s, time.perf_counter()-before
route='/v1/chat/completions'
def bind(ident='fixture'):
    g.iald_wallet_job_id='test01'
    session['username']=ident
def must_fail(fn):
    try:fn()
    except ValueError:return
    raise AssertionError('Unexpected acceptance')
def mockcapture(path):return Mock()
with tempfile.TemporaryDirectory(dir=work) as fake:
    SERVE_DIR=fake
    ptr=Path(fake)/'iald_nucleo_fixo.json'
    ptr.write_bytes(b'fixture')
    ScienceSnapshot=SimpleNamespace(capture=mockcapture)
    assert changed() is not changed()
    for url,method,identity in [(route,'POST','public'),(route,'GET','fixture'),('/other','POST','fixture')]:
        with flask.test_request_context(url,method=method):
            bind(identity);assert changed() is not changed()
    with flask.test_request_context(route,method='POST'):
        assert changed() is not changed()
        bind()
        item=changed();assert item is changed()
        g.iald_wallet_job_id='test02';must_fail(changed)
        bind();item.check.side_effect=ValueError('broken');must_fail(changed)
        item.check.side_effect=None;ptr.write_bytes(b'fixture2');must_fail(changed)
    with flask.test_request_context(route,method='POST'):
        bind();assert item is not changed()
    def race(path):
        ptr.write_bytes(b'fixture3');return Mock()
    with flask.test_request_context(route,method='POST'):
        bind();ScienceSnapshot.capture=race;must_fail(changed)
        assert not hasattr(g,'_iald_job_science')
        ScienceSnapshot.capture=mockcapture;assert changed() is changed()
    with flask.test_request_context(route,method='POST'):
        bind();old=changed();session['username']='public';assert old is not changed()
SERVE_DIR=str(app);ScienceSnapshot=real
results={}
for name,method in [('base',base),('candidate',changed)]:
    with flask.test_request_context(route,method='POST'):
        bind()
        times=[];identities=[]
        for i in range(2):
            snap,elapsed=call(method)
            times.append(round(elapsed,5));identities.append(snap.check())
            print(name,i,times[-1],flush=True)
            del snap
        assert identities[0]==identities[1]
        results[name]=dict(seconds=times,identity=identities[0])
    gc.collect()
assert results['base']['identity']==results['candidate']['identity'] and results['candidate']['identity']['release']=='v417'
results.update(scope='Two captures, one synthetic Flask request per variant. No model or server restart.',guards='PASS',status='PASS')
raw=json.dumps(results,indent=2,ensure_ascii=False).encode()
temp=work/'timing.tmp'
with temp.open('xb')as f:f.write(raw)
assert temp.read_bytes()==raw
temp.rename(work/'TIMING.json')
