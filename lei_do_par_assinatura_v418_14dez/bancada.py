"""Isolated candidate build. Original source trees and compiled modules stay untouched."""
from pathlib import Path
import sys,os,time,subprocess,hashlib,json,re,shutil

base = Path(__file__).resolve().parent
spec=json.loads((base/'BASE.json').read_text(encoding='utf8'))
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def save(path,value):
    if path.exists(): raise FileExistsError(str(path))
    path.write_bytes(json.dumps(value,ensure_ascii=False,indent=2).encode())

def build(name,attempt,folder):
    src=folder/(name+'.lean')
    out=folder/(name+'.olean')
    log=folder/(name+'_'+attempt+'.log')
    record=folder/(name+'_'+attempt+'.json')
    if log.exists() or record.exists(): raise RuntimeError('Existing attempt')
    if name not in spec['modules']: raise RuntimeError(name)
    if out.exists() and (out.stat().st_nlink!=1 or out.is_symlink()): raise RuntimeError('Refuse linked output')
    pin=sha(src)
    if name in spec['pins']: assert pin==spec['pins'][name]
    before=time.time()
    env=dict(os.environ,LEAN_PATH=os.pathsep.join([str(folder)]+spec['libraries']))
    result=subprocess.run([spec['lean'],'-o',name+'.olean',name+'.lean'],cwd=folder,env=env,capture_output=True)
    assert sha(src)==pin
    stream=(result.stdout+result.stderr).decode('utf8',errors='strict')
    log.write_bytes(stream.encode())
    errors=[l[:180] for l in stream.splitlines() if re.search(r'error:|warning:|sorryAx',l)]
    info=dict(module=name,source=pin,attempt=attempt,rc=result.returncode,elapsed=round(time.time()-before,3),started=time.strftime('%Y-%m-%dT%H:%M:%S',time.localtime(before)),diagnostics=len(errors),log=sha(log),olean=sha(out) if not result.returncode else None)
    save(record,info)
    print(name,info['rc'],info['elapsed'],errors[:8],flush=True)
    if result.returncode:sys.exit(result.returncode)

def prepare(folder):
    assert folder.parent==base and not folder.exists()
    folder.mkdir()
    target=folder/'TGLExt'
    target.mkdir()
    old=Path(spec['office'])/'TGLExt'
    files=[]
    for src in old.rglob('*.olean'):
        dst=target/src.relative_to(old)
        dst.parent.mkdir(exist_ok=True,parents=True)
        if dst.relative_to(folder).with_suffix('').as_posix() in spec['modules']:raise RuntimeError(dst.name)
        try: os.link(src,dst)
        except OSError:shutil.copyfile(src,dst)
        files.append(str(dst.relative_to(folder)))
    assert len(files)>2946
    for name in spec['modules']:
        src=base/(name+'.lean')
        if src.exists():shutil.copyfile(src,folder/(name+'.lean'))
    save(folder/'DEPENDENCIAS.json',dict(linked_or_copied=len(files)))
    print(len(files),flush=True)

if __name__=='__main__':
    folder=base/sys.argv[1]
    assert re.fullmatch(r'oficina[0-9]+',sys.argv[1])
    if sys.argv[2]=='init':
        prepare(folder)
        for name in spec['modules'][:4]:build(name,'1',folder)
    else:
        for name in sys.argv[3:]:
            assert name in spec['modules']
            src=base/(name+'.lean')
            dst=folder/(name+'.lean')
            if dst.exists():assert dst.stat().st_nlink==1 and not dst.is_symlink()
            if not dst.exists() or sha(src)!=sha(dst):
                tmp=dst.with_suffix('.part')
                shutil.copyfile(src,tmp);assert sha(tmp)==sha(src);tmp.replace(dst)
            build(name,sys.argv[2],folder)
