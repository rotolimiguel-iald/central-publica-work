"""Prepopulate missing complete transforms from the previous successful Gradle build."""
from build5 import *
import shutil

def main():
    prepare()
    previous=read(S/'build-resume/gradle.receipt.json')
    check(previous['exit_code']==1 and 'Could not move temporary workspace' in file(previous['log']['path']).read_text(encoding='utf8'),'Unexpected state')
    caches=Path('gradle-home/caches/8.14.3/transforms')
    src=old/caches
    dst=S/caches
    check(src.resolve()==src and dst.resolve()==dst,'Unexpected cache root')
    resumed=S/'build-warm'
    resumed.mkdir(exist_ok=False)
    material=hashlib.sha256()
    count=size=0
    for p in sorted(src.iterdir()):
        q=dst/p.name
        if not re.fullmatch('[0-9a-f]{32}',p.name) or not (p/'metadata.bin').is_file() or q.exists():
            continue
        check(p.resolve()==p and q.resolve()==q,'Redirected transform')
        q.mkdir()
        for item in sorted(p.rglob('*')):
            path=q/item.relative_to(p)
            check(item.resolve()==item and path.resolve()==path,'Redirected cache material')
            if item.is_dir():
                path.mkdir(exist_ok=True)
            else:
                check(not re.search(r'(?i)(keystore\.properties|(?:^|/)\.env(?:\.|$)|\.(jks|keystore|p12|p8|pem|key)$)',item.as_posix()),'Private configuration excluded')
                raw=file(item).read_bytes()
                path.parent.mkdir(parents=True,exist_ok=True)
                with path.open('xb') as out:
                    out.write(raw)
                check(path.read_bytes()==raw,'Gradle cache copy drift')
                size+=len(raw)
                material.update(path.relative_to(dst).as_posix().encode()+b'\0'+hashlib.sha256(raw).digest())
        count+=1
    report(resumed/'CACHE.json',{'complete_verified_transforms':count,'bytes':size,'material_sha256':material.hexdigest(),'source':str(src),'prior_run':previous['log']})
    cmd=read(S/'build-run/gradle.started.json')['command']
    check(cmd[0]==cfg['distribution']['path'] and '--max-workers=1' in cmd and '--offline' in cmd,'Command drift')
    result=collect(cmd,cwd=project,env=environment(),label='gradle',attempt=resumed)
    check(result['exit_code']==0 and result['filtered_lines']==0,'Gradle failed with warm cache')
    print('BUILD_OK',round(result['seconds'],2),'warm transforms',count)

if __name__=='__main__':
    main()
