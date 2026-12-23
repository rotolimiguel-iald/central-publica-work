"""Verify the local receipt and replay in a separate directory on the TGL workstation."""
from pathlib import Path
import hashlib, json, os, re, shutil, subprocess, sys, tempfile
here=Path(__file__).resolve().parent
def load(name):
    return json.loads((here/name).read_text(encoding='utf-8'))
r=load('RECIBO.json')
def check(p,h):
    if hashlib.sha256(p.read_bytes()).hexdigest()!=h:
        raise RuntimeError(str(p))
for n,h in r['files'].items():
    check(here/n,h)
measure=json.loads(subprocess.check_output([sys.executable,'-X','utf8',str(here/'controls.py')]))
if measure!=load('CONTROLES.json'):
    raise RuntimeError('Control result mismatch')
print('Hash and control checks passed',flush=True)
if '--verify-only' in sys.argv:
    sys.exit(0)
for a in r['kernel']:
    check(Path(a['path']),a['sha256'])
lean=r['compiler']
if subprocess.check_output([lean,'--version'],text=True).strip()!=r['version']:
    raise RuntimeError('Unexpected compiler')
out=Path(tempfile.mkdtemp(prefix='build_',dir=here))
paths=[str(out),*r['paths']]
env=dict(os.environ,LEAN_PATH=os.pathsep.join(paths))
for n in r['order']:
    src=n+'.lean'
    shutil.copyfile(here/src,out/src)
    print(n,flush=True)
    p=subprocess.run([lean,'-o',n+'.olean',src],cwd=out,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    with (out/(n+'.log')).open('xb') as f:
        f.write(p.stdout)
    s=p.stdout.decode('utf-8')
    if p.returncode or 'sorryAx' in s or ': error' in s:
        raise RuntimeError(str(out/(n+'.log')))
    if n not in r['builds']:
        continue
    names=re.findall(r"^'([^']+)' (?:depends on axioms|does not depend)",s,re.M)
    if names!=r['builds'][n]['names']:
        raise RuntimeError('Missing declarations: '+n)
    for seq in re.findall(r'depends on axioms: \[([^\]]+)\]',s):
        if not set(x.strip() for x in seq.split(','))<=set(r['allowed']):
            raise RuntimeError(seq)
print('OK',out)
