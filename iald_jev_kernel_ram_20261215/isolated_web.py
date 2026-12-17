import ast
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from types import SimpleNamespace

root = Path(__file__).resolve().parent
sys.path[:0] = ['C:/Users/rotol/AppData/Roaming/Python/Python314/site-packages']
from flask import Flask, has_request_context, g, session, request
def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()
fn = root / 'stage' / 'iald_web_server.py'
row = next(x for x in json.loads((root/'release/PLAN.json').read_bytes())['rows'] if x['key']==fn.name)
assert digest(fn)==row['after']
parts = ast.parse(fn.read_bytes())
keep = [x for x in parts.body if
        isinstance(x, ast.FunctionDef) and x.name in ('_capture_science','_sample_public_index') or
        isinstance(x, ast.Assign) and isinstance(x.targets[0],ast.Name) and x.targets[0].id in
        ('_ram_generation', '_ram_samples', '_ram_sample_lock')]
assert len(keep)==5
exec(compile(ast.Module(body=keep,type_ignores=[]),str(fn),'exec'))
catalog_index = SimpleNamespace(blocks=tuple(range(5)))
def fake_snapshot(idx):
    return SimpleNamespace(catalog=SimpleNamespace(_index=idx),identity={'release':'v0'},manifest_sha256='synthetic',check=lambda:None)
_startup_science = fake_snapshot(catalog_index)
class FakeCapture:
    calls=[]
    changed=False
    @classmethod
    def capture(cls,path,*,expected_pointer=None):
        cls.calls.append(expected_pointer)
        if cls.changed:
            Path(path).write_bytes(b'v2')
        return fake_snapshot(catalog_index if expected_pointer else object())
ScienceSnapshot=FakeCapture
iald_pilot=SimpleNamespace(current=lambda key:key=='jev' and session.get('username')=='mock-owner')
app=Flask('trial')
app.secret_key=os.urandom(32)
url='/v1/chat/completions'
with tempfile.TemporaryDirectory(dir=root) as folder:
    SERVE_DIR=folder
    path=Path(folder)/'iald_nucleo_fixo.json'
    path.write_bytes(b'v1')
    metrics=Path(folder)/'.iald_runtime/pilot'
    metrics.mkdir(parents=True)
    _sample_public_index('boot',_startup_science,time.monotonic())
    assert _capture_science().catalog._index is not catalog_index
    for user,endpoint,method,job in [('common',url,'POST',1),('mock-owner','/other','POST',1),
            ('mock-owner',url,'GET',1),('mock-owner',url,'POST',None)]:
        with app.test_request_context(endpoint,method=method):
            session['username']=user
            g.iald_wallet_job_id=job
            assert _capture_science().catalog._index is not catalog_index
            assert 'iald.pilot.job_science' not in request.environ
    assert FakeCapture.calls==[None]*5
    with app.test_request_context(url,method='POST'):
        session['username']='mock-owner';g.iald_wallet_job_id='flip'
        FakeCapture.changed=True
        try:_capture_science()
        except ValueError:pass
        else:raise AssertionError('pointer race')
        assert 'iald.pilot.job_science' not in request.environ and _ram_samples=={'boot'}
        FakeCapture.changed=False
    gate=threading.Barrier(6,timeout=5)
    def job(n):
        with app.test_request_context(url,method='POST'):
            session['username']='mock-owner';g.iald_wallet_job_id='synthetic-'+str(n)
            gate.wait()
            snapshot=_capture_science()
            snapshot.private=n
            assert _capture_science() is snapshot and snapshot.catalog._index is catalog_index
            g.iald_wallet_job_id='unrelated'
            try:_capture_science()
            except ValueError:pass
            else:raise AssertionError('job switch')
            return snapshot
    with ThreadPoolExecutor(max_workers=6) as pool:
        snapshots=list(pool.map(job,range(6)))
    assert len(set(map(id,snapshots)))==6 and [s.private for s in snapshots]==list(range(6))
    assert FakeCapture.calls[6:]==[b'v2']*6
    samples=[json.loads(f.read_bytes()) for f in metrics.glob('*.json')]
    assert len(samples)==2 and {s['stage'] for s in samples}=={'boot','first'}
    assert all(set(s)=={'schema','pid','stage','release','manifest','blocks','ready','elapsed_ms'} and s['ready'] for s in samples)
    with app.test_request_context(url,method='POST'):
        session['username']='mock-owner';g.iald_wallet_job_id='pointer-change'
        _capture_science();path.write_bytes(b'v3')
        try:_capture_science()
        except ValueError:pass
        else:raise AssertionError('pointer switch')
    print(json.dumps(dict(status='PASS',web_sha256=digest(fn),isolated_flask=True,
        concurrent_requests=6,cold_paths=5,scope='synthetic identity and catalog, production functions via AST',
        checks=['route','job','method','pilot','pointer_race','reused_per_request','withdraw_on_job_switch',
        'distinct_concurrent_snapshots','boot_and_first_no_data','withdraw_on_pointer_change'])))
