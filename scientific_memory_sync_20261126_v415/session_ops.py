import json, subprocess, sys, hashlib
from pathlib import Path
W=Path(__file__).resolve().parent
REF=str(W/'SESSION_REFERENCE.json')
ACTOR={'id':'codex-f03-v415-staging','kind':'agent'}
def call(op, mission=True, **kw):
    req=dict(operation=op,reference=REF,**kw)
    p=subprocess.run([r'C:\Python314\python.exe','-B','-X','utf8','C:/IALD/MEMORIA_IALD/'+('mission_cli.py' if mission else 'session_memory.py')],input=json.dumps(req).encode(),capture_output=True)
    r=json.loads(p.stdout)
    if not r.get('ok'): raise RuntimeError(r)
    return r['result']
def save(name,obj):
    p=W/name
    if p.exists(): raise ValueError('Already exists: '+name)
    raw=(json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode()
    t=p.with_suffix(p.suffix+'.tmp');t.write_bytes(raw)
    assert t.read_bytes()==raw
    t.replace(p)
