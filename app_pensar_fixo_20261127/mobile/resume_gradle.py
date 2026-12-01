"""Resume the terminal Gradle cache-move failure with the same project/outputs and one worker."""
from prepare_mobile import *
from mobile_release import require_base, package_verified

def main():
    import argparse
    from check_pipeline import substitute
    args=argparse.ArgumentParser()
    args.add_argument('--greenlight',required=True)
    pin=args.parse_args().greenlight
    ready,_=manifest()
    mission_check()
    _,plan=verified(ready,pin,True)
    require_base(plan)
    root=HERE/'runs'/ready[:12]
    old=read(root/'gradle.receipt.json')
    require(old['exit_code']==1 and old['filtered_lines']==0 and 'Could not move temporary workspace' in safe_file(old['log']['path']).read_text(encoding='utf8'),'Mismatch with terminal Gradle failure')
    require(not (root/'AUDIT.json').exists(),'Already audited')
    prior=read(root/'BUILD_INPUTS.json')
    project=root/'client'
    for source,expected in prior['inputs'].items():
        source=safe_file(source)
        rel=source.relative_to(REPO)
        require(sha(safe_file(project/rel).read_bytes())==expected==sha(source.read_bytes()),'Isolated source drift: '+rel.as_posix())
    require(sha(safe_file(project/ANDROID).read_bytes())==prior['isolated_build_script_sha256'],'Signing path shim drift')
    for row in plan['rows']:
        if row['name'].startswith(ROOTS[2]+'/'):
            require(sha(safe_file(project/row['name']).read_bytes())==row['new'],'Installed asset drift')
    code=(HERE/'build_android.py').read_text(encoding='utf8')
    require(sha((HERE/'build_android.py').read_bytes())==read(HERE/'PREFLIGHT.json')['scripts']['build_android.py'],'Build driver changed')
    code=substitute(code,'    a.mkdir(parents=True,exist_ok=False)',"    record=a/'resume_one_worker'\n    record.mkdir(exist_ok=False)")
    code=substitute(code,"report(a/'INTENT.json'","report(record/'INTENT.json'")
    code=substitute(code,'project=source_tree(a,plan,cfg)',"project=a/'client/android'")
    code=substitute(code,'scratch.mkdir()','scratch.mkdir(exist_ok=True)')
    code=substitute(code,"'--offline','--no-daemon'","'--offline','--max-workers=1','--no-watch-fs','--no-daemon'")
    code=code.replace('attempt=a)','attempt=record)')
    target=HERE/'build_android_resume_one_worker.py'
    put(target,code.encode())
    from build_android_resume_one_worker import run
    run(ready,pin)
    package_verified(plan,pin,ready)

if __name__=='__main__':
    main()
