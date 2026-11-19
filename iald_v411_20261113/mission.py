from pathlib import Path
import hashlib, json, subprocess, sys, uuid

W = Path(__file__).resolve().parent
PY = r'C:\Python314\python.exe'
MEM = Path(r'C:\IALD\MEMORIA_IALD')
REF = W / 'SESSION_REFERENCE.json'
ACTOR = 'codex-app-01a094df-v411'
UNIT = 'F9.APP_V411_20261113'

def write_new(path, data):
    path = Path(path)
    raw = data if isinstance(data, bytes) else json.dumps(data, ensure_ascii=False, indent=2).encode()
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        assert path.read_bytes() == raw, str(path)
    else:
        with path.open('xb') as f:
            f.write(raw)
    assert path.read_bytes() == raw

def call(payload, mission=True):
    proc = subprocess.run([PY, '-B', '-X', 'utf8', str(MEM / ('mission_cli.py' if mission else 'session_memory.py'))], input=json.dumps(payload, ensure_ascii=False).encode(), capture_output=True)
    result = json.loads(proc.stdout)
    if proc.returncode or not result.get('ok'):
        raise RuntimeError(result)
    return result['result']

def project():
    return call({'operation': 'project', 'reference': str(REF), 'max_chars': 100000})

def act(op, actor=ACTOR, **kw):
    current = project()
    return call({'operation': op, 'reference': str(REF), 'actor': {'id': actor, 'kind': 'agent'}, 'expected_revision': current['receipt']['revision'], 'projection_sha256': current['projection_sha256'], **kw})

def check(task, actor=ACTOR):
    current = project()
    req = next(t for t in current['projection']['active'] if t['id'] == task)
    return call({'operation': 'check', 'reference': str(REF), 'actor': {'id': actor, 'kind': 'agent'}, 'task_id': task, 'lease_id': req['lease']['id'], 'expected_revision': current['receipt']['revision'], 'projection_sha256': current['projection_sha256'], 'max_chars': 100000})

def evidence(path):
    p = Path(path)
    return {'path': str(p), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()}

def init():
    source = 'atualize o app com a v411 que acabamos de publicar por favor'.encode()
    write_new(W/'ORIGINAL.txt', source)
    if not REF.exists():
        # Recover this actor's exact anchor after reference publication was denied
        # by Windows sandbox hard-link restrictions. No other task is adopted.
        request_path = W/'INIT_REQUEST.json'
        if not request_path.exists():
            write_new(request_path, {'operation': 'init', 'context_id':'e21d9ba3-05cf-54d1-9e73-9756c08b801a', 'objective_file': str(W/'ORIGINAL.txt'), 'objective_sha256': hashlib.sha256(source).hexdigest(), 'request_id': str(uuid.uuid4()), 'scope': {'house': 'IALD', 'principal': 'luiz'}, 'actor': {'id': ACTOR, 'kind': 'agent'}, 'write_reference': str(REF), 'constraints': {'unit': UNIT, 'scientific_sources_read_only': True, 'data_only': True, 'preserve_existing_app': True}})
        result = call(json.loads(request_path.read_bytes()), False)
        write_new(W/'INIT_RECEIPT.json', result)
    current = call({'operation': 'project', 'reference': str(REF)}, False)
    write_new(W/'INITIAL_PROJECT.json', current)
    if not (W/'MISSION_CONFIGURED.json').exists():
        result = call({'operation':'configure', 'reference':str(REF), 'actor':{'id':ACTOR,'kind':'agent'}, 'expected_revision':current['receipt']['revision'], 'projection_sha256':current['projection_sha256'], 'event_id':'v411-configure', 'sources':[evidence(W/'ORIGINAL.txt')], 'requirements':[
            {'id':'package','criterion':'Conferir fontes publicadas/custodiadas v411 e candidato data-only existente, acervo integral, núcleo/JEV/fontes/admissão e ressalvas vinculadas; revisão independente real.','depends_on':[]},
            {'id':'deploy','criterion':'Ativar candidato revisado com autorização aplicável, backup/CAS e verificação de integridade, preservando runtime, usuários, carteira, interface e demais serviços.','depends_on':['package']},
            {'id':'verify','criterion':'Verificar release v411 em processo novo, recuperação e disponibilidade do backend compartilhado; recibo para custódia, mapa e memória.','depends_on':['deploy']} ]}, True)
        write_new(W/'MISSION_CONFIGURED.json', result)
    print(json.dumps({'reference':str(REF), 'revision':project()['receipt']['revision']}))

if __name__ == '__main__':
    init()
