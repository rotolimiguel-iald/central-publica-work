"""Deterministic offline derivation. R1 is data only. No collection or installation."""
import ast, difflib, hashlib, json, sys, stat
from pathlib import Path
if sys.flags.optimize or not (sys.flags.isolated and sys.dont_write_bytecode and sys.flags.utf8_mode):
    raise SystemExit('Require -I -B -X utf8 without optimization')
D=Path(__file__).resolve().parent
assert D==Path('C:/IALD/Central de Patentes/work/iald_v419_20261223/bancada/recuperacao_419_r2')
R=D.with_name('recuperacao_419')
ANCHOR='e5a65d01c1ff1becc66a297ef4d308d9b8406398f3b0f2be8ebcb049e13162eb'
READER='sincronizar_bancada.py'
LEGACY='''HOSTS_LOCAIS = {"localhost", "127.0.0.1", "::1", ".", socket.gethostname().lower()}
try:
    HOSTS_LOCAIS.add(socket.getfqdn().lower())
except OSError:
    pass
'''
STATIC='''# Offline documentary profile. No host discovery. Approved literals only.
HOSTS_LOCAIS = frozenset(("localhost", "127.0.0.1", "::1", "."))
'''
def clean(p,folder=False):
    assert p.drive.upper()=='C:' and p.is_absolute() and '..' not in p.parts
    for x in (*reversed(p.parents),p):
        assert not x.lstat().st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT,x
    assert p.resolve()==p and (p.is_dir() if folder else p.is_file() and p.stat().st_nlink==1),p
    return p
def sha(p):
    with clean(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def pin(p):return dict(path=str(p),bytes=p.stat().st_size,sha256=sha(p))
def checked(row):
    p=Path(row['path'])
    assert sha(p)==row['sha256'] and p.stat().st_size==row.get('bytes',p.stat().st_size),p
    return p
def j(p):return json.loads(clean(p).read_bytes())
def put(p,raw):
    assert raw and p.parent in (D,D/'fixture')
    clean(p.parent,True)
    if p.exists():
        assert clean(p).read_bytes()==raw,p
        return
    t=p.with_name(p.name+'.part')
    with t.open('xb') as f:f.write(raw)
    assert clean(t).read_bytes()==raw
    t.rename(p)
    assert clean(p).read_bytes()==raw
def save(p,x):
    put(p,(json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode())
def replace(text,old,new):
    assert old and text.count(old)==1,old[:55]
    return text.replace(old,new,1)
def diff(a,b,label):
    return ''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),label+'/'+READER,'R3_8_v419_r2/'+READER)).encode()
def root():
    assert sha(R/'ENTREGA.json')==ANCHOR
    entry=j(R/'ENTREGA.json')
    for row in entry['files']:
        assert Path(row['path']).parent==R and checked(row).parent==R
    assert {x.name for x in R.iterdir()}=={Path(y['path']).name for y in entry['files']}|{'fixture','ENTREGA.json'}
    assert checked(entry['reader'])==R/READER
    return entry
def fixture(copy=False):
    root()
    if copy:
        put(D/'LOCK.json',clean(R/'LOCK.json').read_bytes())
        (D/'fixture').mkdir(exist_ok=True)
    assert sha(D/'LOCK.json')==sha(R/'LOCK.json')==j(R/'TESTES.json')['reader_cli']['index']
    index=j(D/'LOCK.json')
    assert len(index)==72
    for folder in (R/'fixture',D/'fixture'):
        clean(folder,True)
    assert set(index)=={x.name for x in (R/'fixture').iterdir()}
    for k,row in index.items():
        assert Path(k).name==k and ':' not in k
        src,dst=R/'fixture'/k,D/'fixture'/k
        assert sha(src)==row['sha256'] and src.stat().st_size==row['bytes']
        if copy:put(dst,src.read_bytes())
        assert sha(dst)==row['sha256'] and dst.stat().st_size==row['bytes'] and not dst.samefile(src)
    assert set(index)=={x.name for x in (D/'fixture').iterdir()}
    return len(index)
def rebuild(meta):
    # Match R1's pinned R3.7 -> R3.8 transform without running the R1 reader.
    base=checked(meta['source'])
    original=checked(meta['old_derivation'])
    old=j(original)
    assert meta['prior_pins']==old['fontes']
    for row in [*meta['sources'],*meta['prior_pins'],old['candidata']]:checked(row)
    assert checked(j(D/'fixture/PLANO_C1.json')['reader'])==base
    t17=next(checked(x) for x in meta['prior_pins'] if Path(x['path']).name=='build_t17.py')
    assert t17.parent==original.parent/'t17'
    scope={'__file__':str(t17),'__name__':'pinned_transform'}
    exec(compile(t17.read_bytes(),str(t17),'exec'),scope)
    src=base.read_text('utf8')
    text=scope['transform'](src)
    text=replace(text,'REVISAO = "R3.7 (26/11/2026)"','REVISAO = "R3.8 candidata v419 - leitura isolada"')
    text=replace(text,'    return novo, md, rotulo, n','    for key, value in man.items():\n        if key not in novo:\n            novo[key] = value\n    return novo, md, rotulo, n')
    assert text.count('def main(argv=None):')==1
    text=text[:text.index('def main(argv=None):')]
    remove={'rodar_bateria','servico_responde','reverter_aplicacao','aplicar_na_bancada','gravar_novo','montar_staging','copiar_testes','preparar_isolamento','carregar_canonical'}
    nodes=[node for node in ast.parse(text).body if isinstance(node,ast.FunctionDef) and node.name in remove]
    assert len(nodes)==len(remove) and {n.name for n in nodes}==remove
    lines=text.splitlines(True)
    for n in reversed(nodes):
        lines[n.lineno-1:n.end_lineno]=['def '+n.name+'(*args, **kwargs):\n    raise Recusa("READ_ONLY_PROFILE")\n']
    r1=''.join(lines)+replace((R/'reader419.inc').read_text('utf8'),'@LOCK@',sha(D/'LOCK.json'))
    assert r1.encode()==checked(meta['candidate']).read_bytes()==(R/READER).read_bytes()
    r2=replace(replace(r1,'import socket\n',''),LEGACY,STATIC)
    assert 'socket.' not in r2
    compile(r2,READER,'exec')
    return src,r1,r2
def derive():
    clean(D,True)
    n=fixture(copy=True)
    old=j(R/'DERIVACAO.json')
    src,r1,r2=rebuild(old)
    put(D/READER,r2.encode())
    f=D/'R37_R38_v419_r2.diff'
    delta=D/'R1_R2.diff'
    put(f,diff(src,r2,'R3_7'))
    put(delta,diff(r1,r2,'R3_8_v419_r1'))
    out=dict(status='CANDIDATE_OFFLINE_R2_ONLY',source=old['source'],prior_pins=old['prior_pins'],
        sources=[pin(p) for p in (D/'derive.py',D/'LOCK.json',R/'ENTREGA.json',R/'DERIVACAO.json',R/'reader419.inc',R/'test_reader.py',R/READER)],
        r1=pin(R/READER),candidate=pin(D/READER),diff=pin(f),delta=pin(delta),old_derivation=old['old_derivation'],
        negative_r1=dict(source='Hubble / apontamento informado pelo integrador',lines=[270,272],
                         calls=['socket.gethostname','socket.getfqdn'],observed_traffic=None,r1_executed=False),
        fixture_entries=n,collection=False,preseal_v419=None,production=False,official_rehearsal=False,authorization=False)
    save(D/'DERIVACAO.json',out)
    print(out['status'],out['candidate'],n)
if __name__=='__main__':derive()
