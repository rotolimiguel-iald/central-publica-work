"""Local receipts for the v415 app delivery."""
from pathlib import Path
import hashlib, json, subprocess, sys, uuid

W = Path(__file__).resolve().parent
R = Path(r'C:\IALD\projetos_pyhton\IALD')
PY = r'C:\Python314\python.exe'
MEM = Path(r'C:\IALD\MEMORIA_IALD')
REF = W/'SESSION_REFERENCE.json'
ACTOR = 'codex-app-v415-01a094df'
UNIT = 'F9.APP_V413_20261126'
def read(path): return json.loads(Path(path).read_bytes())
def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()
def evidence(path): return {'path':str(path),'sha256':sha(path)}
def write_new(path,data):
    path=Path(path)
    raw=data if isinstance(data,bytes) else json.dumps(data,ensure_ascii=False,indent=2).encode()
    if path.exists():
        if path.read_bytes()!=raw: raise ValueError(f'Conflicting receipt {path}')
        return
    temp=path.with_name(path.name+'.'+uuid.uuid4().hex+'.tmp')
    temp.write_bytes(raw)
    assert temp.read_bytes()==raw
    temp.rename(path)
def call(payload,mission=True):
    proc=subprocess.run([PY,'-B','-X','utf8',str(MEM/('mission_cli.py' if mission else 'session_memory.py'))],input=json.dumps(payload,ensure_ascii=False).encode(),capture_output=True)
    result=json.loads(proc.stdout)
    if not result.get('ok'): raise RuntimeError(result)
    return result['result']
def project(): return call({'operation':'project','reference':str(REF),'max_chars':100000})
def act(operation,actor=ACTOR,**kwargs):
    p=project()
    return call({'operation':operation,'reference':str(REF),'actor':{'id':actor,'kind':'agent'},'expected_revision':p['receipt']['revision'],'projection_sha256':p['projection_sha256'],**kwargs})
def check(task):
    row=next(r for r in project()['projection']['active'] if r['id']==task)
    return act('check',task_id=task,lease_id=row['lease']['id'])
def submit(task,files):
    lease=check(task)['lease_id']
    return act('submit',task_id=task,lease_id=lease,event_id=f'v415-{task}-submit',evidence=[evidence(p) for p in files])
