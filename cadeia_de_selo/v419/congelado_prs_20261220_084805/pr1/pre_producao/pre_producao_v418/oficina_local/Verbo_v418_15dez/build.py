"""Compile the proof against the actual local v418 candidates and store the checks."""
from pathlib import Path
import hashlib, subprocess, json, os, sys, time, re

here = Path(__file__).resolve().parent
previous = Path('C:/IALD/Central de Patentes/work/tres_zeros_estrela_v418_14dez/cota')
build = json.loads((previous / 'LenteInteira_3_execution.json').read_text(encoding='utf8'))
env = dict(os.environ, LEAN_PATH=os.pathsep.join([str(here),str(here.parent/"Omega_v418_15dez"),str(here.parent/"Bloqueio_v418_15dez"),str(here.parent/"Espelho_v418_15dez"),str(here.parent/"Escolha_v418_15dez"),str(here.parent/"Escolha_v418_15dez/lens"),str(here.parent/"Escolha_v418_15dez/reader"),str(here.parent/"Palavra_v418_15dez"),str(here.parent/"Residuo_v418_15dez"),str(here.parent/"Existencia_v418_15dez"),str(here.parent/"Existencia_v418_15dez/head"),str(here.parent/"Existencia_v418_15dez/latestCost"),*build['paths']]))
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p, data):
    assert not p.exists()
    tmp=p.with_suffix(p.suffix+'.tmp')
    with tmp.open('xb') as out:
        out.write(data)
    assert tmp.read_bytes() == data
    tmp.rename(p)
stem=sys.argv[1]
src=here/(stem+'.lean')
out=here/(stem+'.olean')
if out.exists():
    put(out.with_name(out.name+'.bak_'+time.strftime('%Y%m%d_%H%M%S')),out.read_bytes())
seq=next(i for i in range(1,100) if not (here/f'{stem}_{i}.log').exists())
log=here/f'{stem}_{seq}.log'
start=time.time()
proc=subprocess.run([build['lean'],'-o',out.name,src.name],cwd=src.parent,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
put(log,proc.stdout or b'(no output)')
txt=proc.stdout.decode('utf-8')
names=re.findall(r"^'([^']+)' (?:depends on axioms|does not depend)",txt,re.M)
info=dict(rc=proc.returncode,seconds=round(time.time()-start,3),source=sha(src),log=sha(log),lean=build['lean'],names=names,olean=sha(out) if not proc.returncode else None)
put(log.with_suffix('.json'),json.dumps(info,indent=2).encode())
print(log.name,proc.returncode,len(names),info['seconds'])
if proc.returncode or 'sorryAx' in txt:
    print(txt[:3600])
    raise SystemExit(1)
print(txt[-310:])
