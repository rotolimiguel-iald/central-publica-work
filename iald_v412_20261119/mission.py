"""Local receipts for the v412 app and bench delivery."""
from pathlib import Path
import hashlib, json, subprocess, sys, uuid

W = Path(__file__).resolve().parent
R = Path(r'C:\IALD\projetos_pyhton\IALD')
PY = r'C:\Python314\python.exe'
MEM = Path(r'C:\IALD\MEMORIA_IALD')
REF = W/'SESSION_REFERENCE.json'
ACTOR = 'codex-app-v412-01a094df'
UNIT = 'F9.APP_V412_20261119'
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
    return act('submit',task_id=task,lease_id=lease,event_id=f'v412-{task}-submit',evidence=[evidence(p) for p in files])
def init():
    src=W/'ORIGINAL.txt';write_new(src,'atualize o app e a bancada com a versão mais recente do um.py v412 por favor'.encode())
    req=W/'INIT_REQUEST.json'
    if not req.exists():
        write_new(req,{'operation':'init','context_id':str(uuid.uuid4()),'objective_file':str(src),'objective_sha256':sha(src),'request_id':str(uuid.uuid4()),'scope':{'house':'IALD','principal':'luiz'},'actor':{'id':ACTOR,'kind':'agent'},'write_reference':str(REF),'constraints':{'unit':UNIT,'scientific_originals_read_only':True,'application_update':'data-only'}})
    if not REF.exists():write_new(W/'INIT_RECEIPT.json',call(read(req),False))
    base=call({'operation':'project','reference':str(REF)},False)
    if base['receipt']['revision']==0:
        call({'operation':'configure','reference':str(REF),'expected_revision':0,'actor':{'kind':'agent','id':ACTOR},'event_id':'v412-configure','requirements':[{'id':'package','criterion':'Pacote v412 e admissões verificados por revisor distinto.','depends_on':[]},{'id':'deploy','criterion':'App e JEV v412 ativados, identidade aferida em processo novo.','depends_on':['package']},{'id':'verify','criterion':'Disponibilidade do app, memória científica e Bancada verificadas e resultado reportado.','depends_on':['deploy']}],'sources':[evidence(src)]})
    if next(r for r in project()['projection']['active'] if r['id']=='package')['status']=='open':act('claim',task_id='package',event_id='v412-package-claim',lease_seconds=21600)
    print(check('package')['ready'],REF)
if __name__=='__main__':init()
