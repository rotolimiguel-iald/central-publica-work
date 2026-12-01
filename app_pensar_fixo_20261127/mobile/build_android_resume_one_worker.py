"""Build a signed APK/AAB offline from one validated staged plan."""
import argparse
import os
import re
import sys
import zipfile
from pathlib import Path
from build_log import collect
from prepare_mobile import verified, ROOTS
from prepare_mobile import HERE, REPO, PREVIOUS, put, read, report, require, sha
from shadow_project import source_tree

def run(js_pin,plan_pin):
    require(os.name=='nt' and not sys.flags.optimize,'Windows Python without -O required')
    plan_path,plan=verified(js_pin,plan_pin,installed=True)
    cfg=read(HERE/'ANDROID_TOOLS.json')
    for t in [*cfg['tool_pins'],cfg['baseline_apk'],cfg['distribution']]:
        require(sha(Path(t['path']).read_bytes())==t['sha256'],'Android tool or reference APK drift')
    a=HERE/'runs'/js_pin[:12]
    record=a/'resume_one_worker'
    record.mkdir(exist_ok=False)
    report(record/'INTENT.json',{'unit':plan['unit'],'ready_sha256':js_pin,'plan_sha256':plan_pin,'android':plan['baseline']['android'],'ios':plan['baseline']['ios']})
    project=a/'client/android'
    env=os.environ.copy()
    for name in ('DEBUG','JAVA_OPTS','GRADLE_OPTS','JAVA_TOOL_OPTIONS','JDK_JAVA_OPTIONS','_JAVA_OPTIONS'):
        env.pop(name,None)
    scratch=a/'tmp'
    scratch.mkdir(exist_ok=True)
    cache=Path(cfg['gradle_user_home'])/'caches'
    require((cache/'modules-2/files-2.1').is_dir(),'Offline Gradle cache missing')
    env.update(JAVA_HOME=str(Path(cfg['tools']['java']).parent.parent),ANDROID_HOME=cfg['android_sdk'],ANDROID_SDK_ROOT=cfg['android_sdk'],ANDROID_USER_HOME=str(a/'android-home'),GRADLE_RO_DEP_CACHE=str(cache),GRADLE_USER_HOME=str(a/'gradle-home'),TMP=str(scratch),TEMP=str(scratch))
    command=[cfg['distribution']['path'],'--offline','--max-workers=1','--no-watch-fs','--no-daemon','--console=plain','--no-configuration-cache','--project-cache-dir',str(a/'project-cache'),'-Dfile.encoding=UTF-8','-Dsun.stdout.encoding=UTF-8','-Dsun.stderr.encoding=UTF-8','-Pandroid.builder.sdkDownload=false',':app:bundleRelease',':app:assembleRelease']
    build=collect(command,cwd=project,env=env,label='gradle',attempt=record)
    require(build['exit_code']==0 and build['filtered_lines']==0,'Gradle failed; consult the attempt receipt')
    artifacts={'apk':project/'app/build/outputs/apk/release/app-release.apk','aab':project/'app/build/outputs/bundle/release/app-release.aab'}
    prior_path=cfg['baseline_apk']['path']
    with zipfile.ZipFile(prior_path) as prior:
        expected={p[7:]:sha(prior.read(p)) for p in prior.namelist() if p.startswith('assets/') and not p.endswith('/') and not p.startswith('assets/dexopt/')}
    for row in plan['rows']:
        if row['name'].startswith(ROOTS[2]+'/'):
            expected['public/'+Path(row['name']).name]=row['new']
    for kind,path in artifacts.items():
        prefix='assets/' if kind=='apk' else 'base/assets/'
        with zipfile.ZipFile(path) as z:
            names=z.namelist()
            require(len(names)==len(set(names)) and z.testzip() is None,'Archive integrity failure')
            require(not any(re.search(r'(?i)(keystore\.properties|(?:^|/)\.env(?:\.|$)|\.(jks|keystore|p12|p8|pem|key)$)',n) for n in names),'Sensitive filename in archive')
            current={n[len(prefix):]:sha(z.read(n)) for n in names if n.startswith(prefix) and not n.endswith('/') and not n[len(prefix):].startswith('dexopt/')}
            require(current==expected,'Packaged assets differ from the authorized delta')
    apk=artifacts['apk'];aab=artifacts['aab'];tools=cfg['tools']
    commands={'badging':[tools['aapt'],'dump','badging',str(apk)],'apk_signature':[tools['java'],'-jar',tools['apksigner_jar'],'verify','--verbose','--print-certs',str(apk)],'baseline_signature':[tools['java'],'-jar',tools['apksigner_jar'],'verify','--print-certs',prior_path],'aab_signature':[tools['jarsigner'],'-J-Duser.language=en','-J-Duser.country=US','-verify','-verbose',str(aab)],'aab_certificate':[tools['keytool'],'-J-Duser.language=en','-J-Duser.country=US','-printcert','-jarfile',str(aab)]}
    logs={}
    for name,cmd in commands.items():
        r=collect(cmd,cwd=a,env=env,label=name,attempt=record)
        require(r['exit_code']==0 and r['filtered_lines']==0,'Artifact audit failed: '+name)
        logs[name]=Path(r['log']['path']).read_text(encoding='utf8')
    require("name='br.ia.IALD'" in logs['badging'] and ("versionCode='%s'" % plan["baseline"]["android"]) in logs['badging'] and "versionName='4.1'" in logs['badging'],'APK identity/version failed')
    jar=logs['aab_signature'].lower()
    require('jar verified.' in jar and 'unsigned entries' not in jar and 'jar is unsigned' not in jar and re.search(r'^\s*s[mki? ]*\s+\d+\s+',jar,re.M),'Unsigned AAB or entries')
    def cert(name):
        return re.findall(r'certificate SHA-256 digest:\s*([0-9a-fA-F]{64})',logs[name])
    signer,=cert('apk_signature')
    aab_signer,=re.findall(r'SHA256:\s*([0-9a-fA-F:]+)',logs['aab_certificate'])
    require(cert('baseline_signature')==[signer] and aab_signer.replace(':','').lower()==signer.lower(),'Signer changed')
    verified(js_pin,plan_pin,installed=True)
    receipt={'status':'PASS','plan_sha256':plan_pin,'ready_sha256':js_pin,'versionCode':plan['baseline']['android'],'versionName':'4.1','resources_checked':len(expected),'signer_matches_previous_apk':True,'isolated_project':str(project),'build':build}
    for kind,path in artifacts.items():
        receipt[kind]=str(path)
        receipt[kind+'_sha256']=sha(path.read_bytes())
    report(a/'AUDIT.json',receipt)
    print('AUDIT PASS',a/'AUDIT.json')

if __name__=='__main__':
    raise SystemExit('Use mobile_release.py with the reviewed plan pin')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--js-sha256',required=True);p.add_argument('--plan-sha256',required=True)
    args=p.parse_args()
    run(args.js_sha256,args.plan_sha256)
