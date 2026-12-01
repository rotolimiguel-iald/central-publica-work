"""Verify and stage from WEB_READY. Mutating commands require the explicit plan-specific greenlight."""
import argparse
import uuid
from prepare_mobile import *

def pins(args, installed):
    mission_check()
    ready,_=manifest()
    require(args.greenlight is not None,'Explicit greenlight required')
    path, plan=verified(ready,args.greenlight,installed=installed)
    require(plan['baseline']==read(HERE/'PREFLIGHT.json')['baseline'],'Preflight base differs')
    return path,plan,ready,args.greenlight

def require_base(plan):
    from private_git import remote_tip
    require(git('symbolic-ref','HEAD').decode().strip()==BRANCH and git('rev-parse','HEAD').decode().strip()==plan['baseline']['base_commit']==remote_tip(),'Private branch changed')
    require(not git('diff','--cached','--name-only'),'Unexpected staged edits')

def package_verified(plan,pin,ready):
    audit=read(HERE/'runs'/ready[:12]/'AUDIT.json')
    require(audit['plan_sha256']==pin and audit['status']=='PASS' and audit['ready_sha256']==ready and audit['versionCode']==plan['baseline']['android'],'Wrong build audit')
    for k in ['apk','aab']:
        p=safe_file(audit[k])
        require(p.is_relative_to(HERE/'runs'/ready[:12]) and sha(p.read_bytes())==audit[k+'_sha256'],'Built artifact changed')
    return audit

def publish_git(folder,plan):
    from private_git import remote_tip
    base=plan['baseline']['base_commit']
    files=set(plan['tracked_files'])
    rows={r['name']:r for r in plan['rows'] if r['tracked']}
    require(files==set(rows) and git('symbolic-ref','HEAD').decode().strip()==BRANCH,'Unexpected Git scope')
    commit_receipt=folder/'COMMIT.json'
    if commit_receipt.exists():
        commit=read(commit_receipt)['commit']
    else:
        require_base(plan)
        require(set(git('diff','--name-only','HEAD').decode().splitlines())<=files,'Unrelated Git edits')
        intent=folder/'COMMIT_INTENT.json'
        require(not intent.exists(),'Reconcile commit intent first')
        report(intent,{'files':sorted(files),'base':base})
        for n,row in rows.items():
            oid=git('hash-object','-w','--no-filters',str(REPO/n)).decode().strip()
            require(oid==row['new_blob'],'File drift at Git staging')
            git('update-index','--cacheinfo',f'100644,{oid},{n}')
        require(set(git('diff','--cached','--name-only').decode().splitlines())==files,'Index contains unexpected files')
        tree=git('write-tree').decode().strip()
        require(all(git('rev-parse',tree+':'+n).decode().strip()==r['new_blob'] for n,r in rows.items()),'Tree blob mismatch')
        require(set(git('diff','--name-only',base,tree).decode().splitlines())==files,'Tree scope differs')
        commit=git('commit-tree',tree,'-p',base,'-m','Keep thinking mode enabled in the mobile chat').decode().strip()
        git('update-ref','-m','Release fixed thinking mode',BRANCH,commit,base)
        report(commit_receipt,{'files':sorted(files),'base':base,'commit':commit})
    require(git('rev-parse','HEAD').decode().strip()==commit and git('rev-parse',commit+'^').decode().strip()==base,'Commit ancestry mismatch')
    require(set(git('diff','--name-only',base,commit).decode().splitlines())==files,'Unexpected committed paths')
    for n,r in rows.items():
        require(git('rev-parse',commit+':'+n).decode().strip()==r['new_blob'],'Committed blob mismatch')
    tip=remote_tip()
    if tip!=commit:
        intent=folder/'PUSH_INTENT.json'
        require(tip==base and not intent.exists(),'Push requires reconciliation')
        report(intent,{'branch':BRANCH,'base':base,'commit':commit})
        git('push','--no-follow-tags','--force-with-lease='+BRANCH+':'+base,'origin',commit+':'+BRANCH)
    require(remote_tip()==commit,'Push requires read-only reconciliation')
    report(folder/'PUSH.json',{'private':True,'branch':BRANCH,'base':base,'commit':commit,'files':sorted(files)})
    print('PUSH_VERIFIED',commit)

def publish_apk(folder,plan,audit):
    prior=safe_file(read(HERE/'ANDROID_TOOLS.json')['baseline_apk']['path'])
    android=plan['baseline']['android']
    dest=prior.with_name('IALD-4.1-'+str(android)+'.apk')
    require(dest.parent==REPO.parent/'downloads' and dest.resolve()==dest,'Wrong publication destination')
    expected=audit['apk_sha256']
    prior_files={p.name:sha(safe_file(p).read_bytes()) for p in dest.parent.glob('*.apk') if p!=dest}
    if not dest.exists():
        temp=dest.with_name('.mobile-release-'+uuid.uuid4().hex+'.tmp')
        try:
            with temp.open('xb') as out:
                out.write(safe_file(audit['apk']).read_bytes())
                out.flush()
                os.fsync(out.fileno())
            require(sha(temp.read_bytes())==expected,'APK changed during publication')
            temp.rename(dest)
        finally:
            temp.unlink(missing_ok=True)
    require(sha(safe_file(dest).read_bytes())==expected,'Published APK conflict')
    require(all(sha((dest.parent/n).read_bytes())==h for n,h in prior_files.items()),'Prior APK changed')
    report(folder/'APK_PUBLISHED.json',{'path':str(dest),'sha256':expected,'bytes':dest.stat().st_size,'prior_apks':len(prior_files),'link':'https://demo.iald.ia.br/downloads/'+dest.name})
    print('APK_PUBLISHED',dest.name)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('step',choices=['verify','install','build','push','publish-apk'])
    parser.add_argument('--greenlight',help='Full PLAN SHA-256 explicitly approved after verification')
    args=parser.parse_args()
    mission_check()
    if args.step=='verify':
        plan=plan_files()
        pin=sha(plan.read_bytes())
        verified(manifest()[0],pin,False)
        print('VERIFIED',pin,plan)
        return
    path,plan,ready,pin=pins(args,installed=args.step!='install')
    folder=path.parent
    if args.step=='install':
        from install_mobile import apply_rows
        require_base(plan)
        apply_rows(plan['rows'],folder/'install')
        verified(ready,pin,True)
        print('INSTALLED',len(plan['rows']))
        return
    require((folder/'install/INSTALLED.json').is_file(),'Installation receipt missing')
    if args.step=='build':
        require_base(plan)
        from build_android import run
        if not (HERE/'runs'/ready[:12]/'AUDIT.json').exists():
            run(ready,pin)
        package_verified(plan,pin,ready)
        print('BUILD_VERIFIED')
        return
    audit=package_verified(plan,pin,ready)
    if args.step=='push':
        publish_git(folder,plan)
    else:
        require((folder/'PUSH.json').is_file(),'Verified commit/push receipt missing')
        publish_apk(folder,plan,audit)

if __name__=='__main__':
    main()
