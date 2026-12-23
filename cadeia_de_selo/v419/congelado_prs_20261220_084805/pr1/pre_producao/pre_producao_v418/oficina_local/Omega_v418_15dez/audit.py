import hashlib,json,re,sys,subprocess
from pathlib import Path
d=Path(__file__).resolve().parent
def get(name):return json.loads((d/name).read_text(encoding='utf8'))
def sha(name):return hashlib.sha256((d/name).read_bytes()).hexdigest()
def write(name,data):
 p=d/name
 assert not p.exists()
 tmp=d/(name+'.new')
 with tmp.open('xb') as dest:dest.write(data)
 assert tmp.read_bytes()==data
 tmp.rename(p)
 assert p.read_bytes()==data
older=d.parent/'Espelho_v418_15dez'
old=d.parent/'Bloqueio_v418_15dez'
prior=get(old/'RECIBO.json')
builds={n:v for n,v in prior['builds'].items() if n!='Relative'}
files=['moments_lib.py','moments.py','bias_grid.py','MOMENTOS_R2.json','GRADE.json','REPRODUZIR.py','audit.py']
for n,info in builds.items():
 src=n+'.lean'
 assert sha(old/src)==info['source'] and sha((old if n=='Gradient' else older)/(n+'.olean'))==info['olean']
 if not (d/src).exists():write(src,(old/src).read_bytes())
 assert sha(src)==info['source']
 files.append(src)
kernel=Path('C:/t/k417/rodada/tgl_kernel')
live=d.parents[1]/'Haja_Luz'/'A Ponte e o Um'/'Nós'/'tgl_kernel'
anchors={}
for n in ['TheAlphaAndTheOmega','TheFactorObject','TraducaoTuring','TowerDefinite','AContagemEACarga','PowersLadder']:
 a=Path('TGLExt')/(n+'.lean')
 assert sha(kernel/a)==sha(live/a)
 anchors[n]=dict(source=sha(kernel/a),olean=sha(kernel/'.lake/build/lib/lean/TGLExt'/(n+'.olean')))
names=[]
for n in ['Unit','Tower','Absolute','OmegaBridge','Focus']:
 p=max(d.glob(n+'_*.json'),key=lambda p:p.stat().st_mtime_ns)
 j=get(p)
 t=p.with_suffix('.log').read_text(encoding='utf8')
 a=(d/(n+'.lean')).read_text(encoding='utf8')
 assert j['rc']==0 and not re.search('sorryAx|: error|warning:',t)
 assert j['source']==sha(n+'.lean') and j['olean']==sha(n+'.olean') and j['log']==sha(p.with_suffix('.log'))
 assert not re.search(r'\b(axiom|admit|sorry|native_decide)\b',a)
 ns=''
 decl=[]
 for line in a.splitlines():
  if line.startswith('namespace '):ns=line[10:]
  if line.startswith('theorem '):decl.append(ns+'.'+line.split()[1])
 assert decl==j['names'] and len(decl)==len(set(decl))
 for terms in re.findall(r"depends on axioms: \[([^\]]+)\]",t):
  assert set(terms.split(', ')) <= set(prior['allowed'])
 names+=decl
 builds[n]={k:j[k] for k in ('rc','seconds','source','olean','log')}
 files.extend([n+'.lean',p.name,p.with_suffix('.log').name])
version=subprocess.check_output([j['lean'],'--version'],text=True).strip()
assert version==prior['version']
for p in files:
 if p.endswith('.py'):compile((d/p).read_text(encoding='utf8'),p,'exec')
for s,n in [('moments','MOMENTOS_R2'),('bias_grid','GRADE')]:
 result=json.loads(subprocess.check_output([sys.executable,'-X','utf8',str(d/(s+'.py'))]))
 assert result==get(n+'.json')
print('replay 2/2',len(names))
write('RECIBO.json',json.dumps(dict(grade='LOCAL_CHECKED_CANDIDATE',version=version,base=sha(old/'RECIBO.json'),anchors=anchors,builds=builds,theorems=names,allowed=prior['allowed'],python_replay=2,files={n:sha(n) for n in files}),ensure_ascii=False,indent=2).encode())
