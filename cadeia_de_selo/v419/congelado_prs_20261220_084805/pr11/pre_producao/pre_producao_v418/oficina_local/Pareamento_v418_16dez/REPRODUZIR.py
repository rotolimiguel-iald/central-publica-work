"""Run from the local TGL workshop. No network, publication, or um.py.
Use --verify-only for hashes and synthetic controls, --from-base to also
recompile the local dependency closure (requires the existing kernel cache).
"""
from pathlib import Path
import hashlib, json, re, os, sys, subprocess, tempfile, shutil
here=Path(__file__).resolve().parent
def read(name):
    return json.loads((here/name).read_text(encoding='utf8'))
def check(p,h):
    if hashlib.sha256(p.read_bytes()).hexdigest()!=h:
        raise ValueError('SHA256 mismatch: '+str(p))
r=read('RECIBO.json')
for name,h in r['files'].items():
    check(here/name,h)
for script,result in [('control','CONTROL'),('live_control','LIVE'),('grid_control','DIGITAL')]:
    got=json.loads(subprocess.check_output([sys.executable,'-B','-X','utf8',str(here/(script+'.py'))]))
    if got!=read(result+'.json'):
        raise RuntimeError('Control failed: '+script)
print('Hash and control checks passed',flush=True)
if '--verify-only' in sys.argv:
    sys.exit(0)
base=read('BASE.json')
old=Path(r['prior'])
for n,item in base['anchors'].items():
    check(old/(n.replace('.','/')+'.olean'),item['olean'])
cache=json.loads((old/'LenteInteira_3_execution.json').read_text(encoding='utf8'))
lean=cache['lean']
if r['version']!=subprocess.check_output([lean,'--version'],text=True).strip():
    raise RuntimeError('Compiler version mismatch')
out=Path(tempfile.mkdtemp(prefix='replay_',dir=here))
paths=[str(out)]
todo={}
if '--from-base' in sys.argv:
    todo.update(base['base'])
else:
    for n,item in base['base'].items():
        src=Path(item['original'])
        check(src,item['source'])
        check(src.with_suffix('.olean'),item['olean'])
        p=str(src.parents[n.count('.')])
        if p not in paths and p!=str(old):
            paths.append(p)
paths.extend(cache['paths'])
env=dict(os.environ,LEAN_PATH=os.pathsep.join(paths))
todo.update(r['builds'])
for n,item in todo.items():
    src=out/(n.replace('.','/')+'.lean')
    src.parent.mkdir(exist_ok=True,parents=True)
    shutil.copyfile(here/item['file'],src)
    print(n,flush=True)
    rel=src.relative_to(out)
    p=subprocess.run([lean,'-o',str(rel.with_suffix('.olean')),str(rel)],cwd=out,
                     env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    log=p.stdout.decode('utf8')
    with (out/(n+'.log')).open('xb') as f:
        f.write(p.stdout)
    if p.returncode or 'sorryAx' in log or ': error' in log:
        raise RuntimeError(str(out/(n+'.log')))
    if n not in r['builds']:
        continue
    terms=re.findall(r"^'([^']+)' (?:depends on axioms|does not depend)",log,re.M)
    if terms!=item['names']:
        raise RuntimeError('Missing or changed theorem list: '+n)
    for axioms in re.findall(r"depends on axioms: \[([^\]]+)\]",log):
        if not set(x.strip() for x in axioms.split(','))<=set(r['allowed']):
            raise RuntimeError(axioms)
    if n in ('Pay','DigitalGuard'):
        samples=lambda s: [l for l in s.splitlines() if l.startswith(('some ','none','['))]
        if samples(log)!=samples((here/item['log_file']).read_text(encoding='utf8')):
            raise RuntimeError('Sample mismatch: '+n)
print('OK',len(r['checked_terms']),out)
