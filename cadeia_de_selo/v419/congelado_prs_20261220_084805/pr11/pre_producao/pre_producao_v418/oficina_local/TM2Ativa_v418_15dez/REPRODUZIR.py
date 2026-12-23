"""Run from the folder containing this script inside the Lean environment of the
existing TGL kernel. In PowerShell: lake env python C:/path/to/REPRODUZIR.py .
All outputs go to a new subdirectory. Does not run the scientific program."""
from pathlib import Path
import hashlib,json,os,re,shutil,subprocess,tempfile
here=Path(__file__).resolve().parent
report=json.loads((here/'RECIBO.json').read_text(encoding='utf8'))
for n,h in report['files'].items():
    if hashlib.sha256((here/n).read_bytes()).hexdigest()!=h:
        raise ValueError('SHA256 mismatch: '+n)
out=Path(tempfile.mkdtemp(prefix='replay_',dir=here))
paths=[str(Path(p).resolve()) for p in os.environ['LEAN_PATH'].split(os.pathsep) if p]
env=dict(os.environ,LEAN_PATH=os.pathsep.join([str(out),*paths]))
lean=shutil.which('lean')
if not lean:
    raise RuntimeError('Lean missing')
compiler=subprocess.check_output([lean,'--print-prefix'],text=True).strip()
binary=Path(compiler)/'bin'/('lean.exe' if os.name=='nt' else 'lean')
actual=subprocess.check_output([binary,'--version'],text=True).strip()
if report['version']!=actual:
    raise RuntimeError('Lean version mismatch: '+actual)
logs=[]
for n in report['builds']:
    shutil.copyfile(here/report['builds'][n]['file'],out/(n+'.lean'))
    print(n,flush=True)
    p=subprocess.run([binary,'-o',n+'.olean',n+'.lean'],cwd=out,env=env,
                     stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    log=p.stdout.decode('utf8')
    with (out/(n+'.log')).open('xb') as f:
        f.write(p.stdout)
    if p.returncode or 'sorryAx' in log or ': error:' in log:
        raise RuntimeError(str(out/(n+'.log')))
    if n in ["Cells","MassBound","Machine","Capacity","Search","Survey","Reader","Lower","Family","Barrier","Checkpoints","Early","Criterion","Bench","Twins"]:
        logs.append(log)
        if n in ('Bench','Twins'):
            outputs=lambda s: re.findall(r'(\d+), some \((\d+), (\d+), \[(true|false)\]\)\)',s)
            recorded=(here/report['builds'][n]['log_file']).read_text(encoding='utf8')
            if not outputs(log) or outputs(log)!=outputs(recorded):
                raise RuntimeError('Actual step replay mismatch: '+n)
log="\n".join(logs)
names=re.findall(r"^'([^']+)' (?:depends on axioms|does not depend)",log,re.M)
if names!=report['checked_terms'] or log.count('warning:')!=report['warnings']:
    raise RuntimeError('Final theorem audit failed')
for terms in re.findall(r"depends on axioms: \[([^\]]+)\]",log):
    if not set(terms.split(', '))<=set(report['allowed']):
        raise RuntimeError(terms)
for s,n in [('control','CONTROL')]:
    import sys
    result=json.loads(subprocess.check_output([sys.executable,'-B','-X','utf8',str(here/(s+'.py'))]))
    if result!=json.loads((here/(n+'.json')).read_text(encoding='utf8')):
        raise RuntimeError('Control failed: '+s)
print('OK',len(names),out)
