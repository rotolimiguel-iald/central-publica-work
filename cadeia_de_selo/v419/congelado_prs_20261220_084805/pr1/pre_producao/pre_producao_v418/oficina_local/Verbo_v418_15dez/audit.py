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
old=d.parent/'Omega_v418_15dez'
prior=get(old/'RECIBO.json')
res=d.parent/'Residuo_v418_15dez'
c=Path("C:/IALD/Central de Patentes/work/tres_zeros_estrela_v418_14dez/cota")
base=Path("C:/t/k417/rodada/tgl_kernel")
builds={}
anchors={}
for n in ['IALDJones','TheIALDSelector','AFronteiraNaLinguaClassica','APonteAoTM2','ODecisorExaustivo','TraducaoTuring','AContagemEACarga','OPassoEOFim']:
    src=Path('TGLExt')/(n+'.lean')
    candidate=d.parents[1]/'Haja_Luz'/'A Ponte e o Um'/'Nós'/'tgl_kernel'/src
    anchors[n]=dict(kernel_source=sha(candidate),base_source=sha(base/src),
                 olean=sha(c/src.with_suffix('.olean')),base_olean=sha(base/'.lake/build/lib/lean'/src.with_suffix('.olean')))
for n in ['Physics','IndexPR','ProbePR','NewPR','Espelhamento']:
 builds[n]=prior['builds'][n]
for n in ['ActualSteps','Basin']:
 path=res/'machine/ActualSteps_3.json' if n=='ActualSteps' else res/'Basin_2.json'
 builds[n]={k:get(path)[k] for k in ('rc','seconds','source','olean','log')}
pr=get('GITHUB.json')
assert pr['compiled']['sha256']==sha('FunctorPR.lean')
builds['FunctorPR']={k:get('FunctorPR_1.json')[k] for k in ('rc','seconds','source','olean','log')}
files=['FunctorPR_1.log','FunctorPR_1.json','GITHUB.json','moments_lib.py','control.py','CONTROL_R2.json','REPRODUZIR.py','audit.py']
for n,info in builds.items():
 assert not info['rc'] and info['source']==sha(n+'.lean') and info['olean']==sha(n+'.olean')
 files.append(n+'.lean')
names=[]
for n in ["Meter","Grid","OpenFlow","VerboClock","TwoReadings","Margin","TapeResponse","BinaryCost","RawClock"]:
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
for s,n in [('control','CONTROL_R2')]:
 result=json.loads(subprocess.check_output([sys.executable,'-X','utf8',str(d/(s+'.py'))]))
 assert result==get(n+'.json')
print('replay 1/1',len(names))
write('RECIBO.json',json.dumps(dict(grade='LOCAL_CHECKED_CANDIDATE',version=version,base=sha(old/'RECIBO.json'),anchors=anchors,builds=builds,theorems=names,allowed=prior['allowed'],python_replay=1,files={n:sha(n) for n in files}),ensure_ascii=False,indent=2).encode())
