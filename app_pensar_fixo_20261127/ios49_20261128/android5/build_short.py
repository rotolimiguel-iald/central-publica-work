"""Use short Windows paths to the same staging root for Gradle's immutable cache operations."""
from build5 import *
import ctypes

def short(p):
    buf=ctypes.create_unicode_buffer(32768)
    n=ctypes.windll.kernel32.GetShortPathNameW(str(p),buf,len(buf))
    check(0<n<len(buf) and Path(buf.value).samefile(p),'Short path mismatch')
    return Path(buf.value)

def extended(p):
    return Path('\\\\?\\'+str(p))

def main():
    prepare()
    rec=S/'build-short'
    rec.mkdir(exist_ok=False)
    home=S/'g'
    home.mkdir()
    target=home/'caches/8.14.3/transforms'
    target.mkdir(parents=True)
    src=old/'gradle-home/caches/8.14.3/transforms'
    count=size=0
    combined=hashlib.sha256()
    for p in sorted(extended(src).iterdir()):
        if not re.fullmatch('[0-9a-f]{32}',p.name) or not (p/'metadata.bin').is_file():
            continue
        dest=extended(target)/p.name
        dest.mkdir()
        for item in sorted(p.rglob('*')):
            rel=item.relative_to(p)
            out=dest/rel
            check(not item.is_symlink() and not item.is_junction(),'Unexpected transform link')
            if item.is_dir():
                out.mkdir(parents=True,exist_ok=True)
                continue
            check(not re.search(r'(?i)(keystore\.properties|(?:^|/)\.env(?:\.|$)|\.(jks|keystore|p12|p8|pem|key)$)',rel.as_posix()),'Private configuration excluded')
            out.parent.mkdir(parents=True,exist_ok=True)
            raw=item.read_bytes()
            with out.open('xb') as stream:
                stream.write(raw)
            check(out.read_bytes()==raw,'Cache material differs')
            size+=len(raw)
            combined.update(p.name.encode()+b'/'+rel.as_posix().encode()+b'\0'+hashlib.sha256(raw).digest())
        count+=1
    report(rec/'CACHE.json',{'complete_verified_transforms':count,'bytes':size,'material_sha256':combined.hexdigest(),'source':str(src),'stage':str(home)})
    env=environment()
    env.update(GRADLE_USER_HOME=str(short(home)),TMP=str(short(S/'tmp')),TEMP=str(short(S/'tmp')),ANDROID_USER_HOME=str(short(S/'android-home')))
    cmd=read(S/'build-run/gradle.started.json')['command']
    check(cmd[0]==cfg['distribution']['path'] and '--max-workers=1' in cmd and '--offline' in cmd,'Changed build command')
    cmd[cmd.index('--project-cache-dir')+1]=str(short(S/'project-cache'))
    r=collect(cmd,cwd=short(project),env=env,label='gradle',attempt=rec)
    check(r['exit_code']==0 and r['filtered_lines']==0,'Short-path build failed')
    print('BUILD_OK',round(r['seconds'],2),count)

if __name__=='__main__':
    main()
