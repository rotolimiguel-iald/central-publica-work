"""Audit local Lean receipts, source identities and the exact theorem list. No external transport."""
from pathlib import Path
import hashlib,json,re,sys,subprocess
base=Path(__file__).resolve().parent
def read(p):return (base/p).read_text(encoding='utf8')
def get(p):return json.loads(read(p))
def sha(p):return hashlib.sha256((base/p).read_bytes()).hexdigest()
def git(p):
 b=(base/p).read_bytes()
 return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def emit(p,obj):
 dest=base/p
 assert not dest.exists()
 b=json.dumps(obj,ensure_ascii=False,indent=2).encode()
 t=dest.with_suffix('.temp')
 with t.open('xb') as out:out.write(b)
 assert t.read_bytes()==b
 t.rename(dest)
 assert dest.read_bytes()==b
files=[]
results={}
for n in ['Physics','IndexPR','ProbePR','NewPR','Espelhamento']:
 p=max(base.glob(n+'_*.json'),key=lambda p:p.stat().st_mtime_ns)
 j=get(p)
 t=read(p.with_suffix('.log'))
 assert j['rc']==0 and not re.search('sorryAx|: error:',t),n
 assert j['source']==sha(n+'.lean') and j['olean']==sha(n+'.olean') and j['log']==sha(p.with_suffix('.log')),n
 files.extend([n+'.lean',p.name,p.with_suffix('.log').name])
 results[n]=dict(source=j['source'],olean=j['olean'],log=j['log'],rc=j['rc'],seconds=j['seconds'],warnings=t.count('warning:'))
names=['Mirror418.'+n for n in re.findall(r'^theorem (\w+)',read('Espelhamento.lean'),re.M)]
assert names==j['names'] and len(names)==len(set(names))
assert not re.search(r'\b(axiom|admit|sorry|native_decide)\b',read('Espelhamento.lean'))
allowed={'propext','Classical.choice','Quot.sound'}
axioms={n:xs.split(', ') for n,xs in re.findall(r"^'([^']+)' depends on axioms: \[([^\]]+)\]",t,re.M)}
for name in names:
 if name in axioms:assert set(axioms[name])<=allowed
 else:assert f"'{name}' does not depend on any axioms" in t
assert results['Espelhamento']['warnings']==0
snap={}
sources={}
for stem in ['PR1','PR6','PR9','delta/PR6']:
 j0=get('pr/'+stem+'.json')
 snap[stem]={k:j0[k] for k in ['head','url','previous','at','commits'] if k in j0}
 for s,v in j0['diff'].items():
  if '/Lean/tgl_kernel/TGLExt/' not in s or not s.endswith('.lean'):continue
  p='pr/'+('delta/' if 'delta' in stem else '')+s.split('/')[-1]
  if not (base/p).exists() or p in ['pr/OLeitorAosParesEOPsibit.lean','pr/OPsibitDaOrbitaEmH4.lean']:continue
  assert git(p)==v
  sources[p]=dict(path=s,blob=v,head=j0['head'])
for n in ['OPsibitEmH4','OIndiceEIALD']:
 j0=get('pr/'+n+'.json')
 p='pr/'+n+'.lean'
 assert git(p)==j0['sha']
 sources[p]=dict(path=j0['path'],blob=j0['sha'],head=j0['head'])
assert len(sources)==12,sorted(sources)
for s in sources:
 t0=re.sub(r'^import .*?\n','',read(s),flags=re.M)
 n='NewPR' if 'delta' in s else 'IndexPR' if 'IndiceEIALD' in s else 'ProbePR' if 'OEco' in s else 'Physics'
 assert t0 in read(n+'.lean'),s
deps=get('DEPS.json')
assert len(deps)==16
for n,x in deps.items():
 assert x['equal'] and git(Path(x['local']['path']))==x['blob'],n
 assert sha(Path(x['local']['path']))==x['local']['sha256']
for x in deps.values():x.pop('local')
version=subprocess.run([j['lean'],'--version'],check=True,text=True,capture_output=True).stdout.strip()
assert sha('replay1.log')==j['log']
files.append('replay1.log')
files.extend(sorted(sources))
files.extend(['REPRODUZIR.py','audit.py'])
emit('RECIBO.json',dict(status='REAL_LOCAL_LEAN_ONLY',version=version,prs=snap,remote=sources,verified_dependencies=deps,builds=results,
    integrated_queries=len(names),theorems=names,allowed=sorted(allowed),files={n:sha(n) for n in files}))
print('verified',version,len(names),len(files),results['Espelhamento'])
