"""Validate the candidate, independent rank computation and Lean reports."""
import hashlib, json, re, subprocess, sys
from pathlib import Path
from posto import run

base=Path(__file__).resolve().parent
plan=json.loads((base/'BASE.json').read_text('utf8'))
order=plan['modules'][:4]+['TGLExt/SoCaiOQueEForcado','TGLExt/ONomeProprio','LeiDoPar','PonteEstrela','ControlePar','SeisBases','AuditarPar']
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return p.read_text(encoding='utf8')
def require(ok,what):
    if not ok:raise ValueError(str(what))

def audit(folder='oficina1',replay=False):
    out=base/folder
    pins={}
    def pin(f):
        pins[f.relative_to(base).as_posix()]=sha(f)
        return f
    for name in ('BASE.json','bancada.py','posto.py','verificar.py','POSTO.json','SEIS_BASES.csv'):
        pin(base/name)
    rank,tab=run()
    require(rank==json.loads(read(base/'POSTO.json')) and (base/'SEIS_BASES.csv').read_bytes()==tab.encode(),'rank or csv')
    require(rank['rank']==10 and len(set(rank['rank_omitting_one_basis'].values()))==1 and rank['rank_omitting_one_basis']['X']==9,'rank')
    counts={}
    observed=[]
    for name in order:
        a='1' if replay else {'LeiDoPar':'4','PonteEstrela':'2','ControlePar':'3'}.get(name,'1')
        src=pin(base/(name+'.lean'))
        log=pin(out/(name+'_'+a+'.log'))
        r=json.loads(read(pin(out/(name+'_'+a+'.json'))))
        require(r['rc']==0 and not r['diagnostics'] and r['log']==sha(log) and r['module']==name,log)
        require(r['source']==sha(src) and r['olean'],src)
        if name in plan['pins']:require(sha(src)==plan['pins'][name],name)
        if (out/(name+'.olean')).exists():
            require(sha(out/(name+'.olean'))==r['olean'] and sha(out/(name+'.lean'))==r['source'],name)
        if name=='AuditarPar':continue
        text=read(src)
        namespace=re.findall(r'(?m)^namespace (\S+)',text)[0]
        thms=re.findall(r'(?m)^theorem (\S+)',text)
        counts[name]=len(thms)
        observed.extend(namespace+'.'+thm for thm in thms)
    requested=re.findall(r'(?m)^#print axioms (\S+)',read(base/'AuditarPar.lean'))
    log=read(out/'AuditarPar_1.log')
    matches=re.findall(r"(?m)^'([^']+)' (?:depends on axioms:\s*\[([^\]]*)\]|does not depend on any axioms)",log)
    require(sorted(observed)==sorted(requested)==sorted(n for n,_ in matches),'coverage')
    require(len(set(observed))==len(observed),'duplicates')
    extras={ax.strip() for _,s in matches if s for ax in s.split(',')}-{'propext','Classical.choice','Quot.sound'}
    require(not extras,extras)
    return dict(checked=len(matches),new=sum(counts[n] for n in ('LeiDoPar','PonteEstrela','ControlePar','SeisBases')),
        prior=counts['AssinaturaDoPar'],pr=sum(v for n,v in counts.items() if n.startswith('TGLExt/')),
        counts=counts,extra_axioms=sorted(extras),rank=rank,sha256=pins)
if __name__=='__main__':
    original=audit()
    if (base/'RECIBO.json').exists():
        receipt=json.loads(read(base/'RECIBO.json'))
        require(original==receipt['audit'],'receipt')
        for name,digest in receipt['package_pins'].items():
            require(sha(base/name)==digest,name)
    if len(sys.argv)>1:
        folder=sys.argv[1]
        require(re.fullmatch('oficina[2-9][0-9]*',folder) and not (base/folder).exists(),folder)
        runner=[sys.executable,'-B','-X','utf8',str(base/'bancada.py'),folder]
        subprocess.run(runner+['init'],check=True)
        subprocess.run(runner+['1',*order[4:]],check=True)
        rebuilt=audit(folder,True)
        require(rebuilt['counts']==original['counts'],'rebuilt')
    print(json.dumps(dict(status='PASS',**{k:v for k,v in original.items() if k!='sha256'})))
