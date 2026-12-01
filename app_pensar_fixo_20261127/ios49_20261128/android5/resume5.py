"""Resume the same offline Gradle project after the recorded terminal transform-cache failure."""
from build5 import *

def tree(p):
    return {f.relative_to(p).as_posix():pin(file(f)) for f in p.rglob('*') if f.is_file()}

def resume():
    prepare()
    failure=read(S/'build-run/gradle.receipt.json')
    check(failure['exit_code']==1 and failure['filtered_lines']==0,'Expected a known terminal failure')
    log=file(failure['log']['path'])
    check(pin(log)==failure['log']['sha256'],'Previous build log drift')
    text=log.read_text(encoding='utf8')
    matches=set(re.findall(r'Could not move temporary workspace \(([^)\r\n]+)\) to immutable location \(([^)\r\n]+)\)',text))
    check(len(matches)==1,'Unrecognized Gradle failure')
    tmp_name,final_name=matches.pop()
    temp,finish=Path(tmp_name),Path(final_name)
    parent=S/'gradle-home/caches/8.14.3/transforms'
    check(temp.resolve()==temp and finish.resolve()==finish and temp.parent==finish.parent==parent and re.fullmatch('[0-9a-f]{32}',finish.name),'Unexpected cache path')
    completed=old/'gradle-home/caches/8.14.3/transforms'/finish.name
    check(completed.is_dir() and (completed/'metadata.bin').is_file(),'No prior completed transform')
    a,b=tree(temp),tree(completed)
    content={n:h for n,h in b.items() if n.startswith('transformed/')}
    check(bool(content) and content=={n:h for n,h in a.items() if n.startswith('transformed/')},'Previous completed transform differs from new transformed files')
    for name,h in b.items():
        raw=file(completed/name).read_bytes()
        check(digest(raw)==h,'Transform changed during preparation')
        put(finish/name,raw)
    check(tree(finish)==b,'Recovered transform differs')
    report(S/'TRANSFORM_RECOVERY.json',{'terminal_failure':str(log),'transform':finish.name,'verified_files':len(content),'previous_completed_directory':str(completed)})
    record=S/'build-resume'
    record.mkdir(exist_ok=False)
    command=read(S/'build-run/gradle.started.json')['command']
    check(command[0]==cfg['distribution']['path'] and '--max-workers=1' in command and '--offline' in command,'Unexpected command')
    result=collect(command,cwd=project,env=environment(),label='gradle',attempt=record)
    check(result['exit_code']==0 and result['filtered_lines']==0,'Retry failed: see sanitized receipt')
    print('BUILD_OK',round(result['seconds'],2))

if __name__=='__main__':
    resume()
