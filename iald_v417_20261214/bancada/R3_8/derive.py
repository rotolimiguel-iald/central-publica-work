"""Build a non-production review candidate from pinned inputs."""
from rehearse import *
import difflib
sys.path.insert(0, str(HERE/'t17'))
import build_late, build_t17

def put(p, data):
    if p.exists():
        if p.read_bytes()==data: return
        backup=p.with_name(p.name+datetime.datetime.now().strftime('.bak_%Y%m%d_%H%M%S'))
        with backup.open('xb') as b: b.write(p.read_bytes())
        if backup.read_bytes()!=p.read_bytes(): raise ValueError('Backup mismatch')
    tmp=p.with_suffix(p.suffix+'.tmp')
    with tmp.open('xb') as out: out.write(data)
    if tmp.read_bytes()!=data or not data: raise ValueError('Temporary file mismatch')
    tmp.replace(p)
    if p.read_bytes()!=data: raise ValueError('Verification failure')

if __name__=='__main__':
    base=pin(BASE)
    if base['sha256']!=read(PREV/'PINOS_PREPARACAO_v416.json')['tools']['esboco_R3_7']['sha256']:
        raise ValueError('R3.7 changed')
    chain=HERE/'CADEIA_V415_V417.json'
    if read(chain)!=links(): raise ValueError('Chain changed')
    code=BASE.read_text(encoding='utf8')
    new=build_late.transform(build_t17.transform(code))
    candidate=HERE/'sincronizar_bancada.py'
    compile(new,str(candidate),'exec')
    patch=''.join(difflib.unified_diff(code.splitlines(True), new.splitlines(True),'R3_7/sincronizar_bancada.py','R3_8/sincronizar_bancada.py'))
    patchfile=HERE/'R37_R38.diff'
    put(candidate,new.encode('utf-8'))
    put(patchfile,patch.encode('utf-8'))
    files=[BASE,Path(__file__),HERE/'EVENTO_1791.json',HERE/'rehearse.py',chain,HISTORY,HERE/'build_late.py',
            HERE/'t17/build_t17.py',*[HERE/'t17'/k for k in build_t17._PINS]]
    report=dict(status='CANDIDATA_EM_COPIA',producao=False,fontes=[pin(p) for p in files],candidata=pin(candidate),diff=pin(patchfile))
    save(HERE/('DERIVACAO_'+pin(candidate)['sha256'][:16]+'.json'),report)
    print(pin(candidate),len(patch.splitlines()))
