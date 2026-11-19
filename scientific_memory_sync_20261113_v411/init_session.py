import json, hashlib, uuid, subprocess
from pathlib import Path
W=Path(__file__).resolve().parent
p=W/'INIT_REQUEST.json'
if not p.exists():
    req={'operation':'init','objective_file':str(W/'ORIGINAL.txt'),'objective_sha256':hashlib.sha256((W/'ORIGINAL.txt').read_bytes()).hexdigest(),'request_id':str(uuid.uuid4()),'scope':{'house':'IALD','principal':'luiz'},'actor':{'id':'codex-f03-v411-staging','kind':'agent'},'write_reference':str(W/'SESSION_REFERENCE.json')}
    raw=json.dumps(req,ensure_ascii=False,indent=2).encode();t=p.with_suffix('.tmp');t.write_bytes(raw);assert t.read_bytes()==raw;t.replace(p)
r=subprocess.run([r'C:\Python314\python.exe','-B','-X','utf8',r'C:\IALD\MEMORIA_IALD\session_memory.py'],input=p.read_bytes(),capture_output=True)
print(r.stdout.decode('utf-8'));print(r.stderr.decode('utf-8'));raise SystemExit(r.returncode)
