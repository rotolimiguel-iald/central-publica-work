"""Reuse the previous audited staging and build functions for the manifest format of this unit."""
from prepare_mobile import *

def substitute(s, old, new):
    require(s.count(old)==1,'Prior script no longer matches: '+old[:50])
    return s.replace(old,new)

def inherit(src,name,changes):
    text=(PREVIOUS/src).read_text(encoding='utf8')
    for old,new in changes:
        text=substitute(text,old,new)
    put(HERE/name,text.encode())

def generate():
    scripts=PREVIOUS/'mobile'
    put(HERE/'build_log.py',(scripts/'build_log.py').read_bytes())
    install=(scripts/'install_mobile.py').read_text()
    helpers=install[install.index('def replace_saved'):install.index("if __name__")]
    put(HERE/'install_mobile.py',('import os, ctypes\nfrom ctypes import wintypes\nfrom prepare_mobile import *\n\n'+helpers).encode())
    inherit('mobile/shadow_project.py','shadow_project.py',[
        ('PREVIOUS, JS, ANDROID','PREVIOUS, ROOTS, ANDROID'),
        ("""            require(sha(raw)==sha(src.read_bytes()),'Checkout asset differs from signed APK 42: '+rel)
            if rel=='public/iald.js':
                raw=Path(reviewed[JS[2]]['source']).read_bytes()
                require(sha(raw)==plan['candidate']['sha256'],'JS mismatch in isolated build')""",
         """            name = src.relative_to(REPO).as_posix()
            if name in reviewed:
                row = reviewed[name]
                require(sha(raw)==row['old'],'Prior signed asset differs: '+rel)
                raw=Path(row['source']).read_bytes()
                require(sha(raw)==row['new'],'Reviewed source drift')
            require(raw==src.read_bytes(),'Installed Android asset differs: '+rel)"""),
        ('APK 42 changed','Previous APK changed')])
    inherit('mobile/build_android43.py','build_android.py',[
        ('from install_mobile import selected','from prepare_mobile import verified, ROOTS'),
        ('sha, verify','sha'),
        ('selected(js_pin,plan_pin)','verified(js_pin,plan_pin,installed=True)'),
        ("'android':43,'ios':48","'android':plan['baseline']['android'],'ios':plan['baseline']['ios']"),
        ("    expected['public/iald.js']=js_pin","    for row in plan['rows']:\n        if row['name'].startswith(ROOTS[2]+'/'):\n            expected['public/'+Path(row['name']).name]=row['new']"),
        ('"versionCode=\'43\'"','("versionCode=\'%s\'" % plan["baseline"]["android"])'),
        ('verify(plan_path,plan_pin)','verified(js_pin,plan_pin,installed=True)'),
        ("'versionCode':43","'versionCode':plan['baseline']['android']"),
        ("'signer_matches_apk42'","'signer_matches_previous_apk'"),
        ("'js_sha256':js_pin,'versionCode'", "'ready_sha256':js_pin,'versionCode'"),
        ("'js_sha256':js_pin,'plan_sha256'", "'ready_sha256':js_pin,'plan_sha256'"),
        ("if __name__=='__main__':","if __name__=='__main__':\n    raise SystemExit('Use mobile_release.py with the reviewed plan pin')")])
    old=(PREVIOUS/'release_private.py').read_text(encoding='utf8')
    helpers=old[old.index('def call('):old.index('def main():')]
    put(HERE/'private_git.py',("import subprocess, json\nfrom prepare_mobile import REPO as repo, BRANCH as branch\nremote_name = 'rotolimiguel-iald/iald-app'\n\n"+helpers).encode())

def check():
    mission_check()
    generate()
    state=baseline()
    from private_git import remote_tip
    require(remote_tip()==state['base_commit'],'Remote differs from local HEAD')
    cfg=read(PREVIOUS/'mobile/ANDROID_TOOLS.json')
    for t in [*cfg['tool_pins'], cfg['distribution']]:
        require(sha(safe_file(t['path']).read_bytes())==t['sha256'],'Android tool drift')
    require((Path(cfg['gradle_user_home'])/'caches/modules-2/files-2.1').is_dir(),'Offline dependency cache missing')
    handoff=read(PREVIOUS/'mobile/HANDOFF_R2.json')
    audit=read(handoff['build']['path'])
    require(audit['status']=='PASS' and audit['versionCode']==state['current_android'] and sha(safe_file(handoff['build']['path']).read_bytes())==handoff['build']['sha256'],'Prior Android audit mismatch')
    for k in ['apk','aab']:
        require(sha(safe_file(audit[k]).read_bytes())==audit[k+'_sha256'],'Prior signed artifact drift')
    published=read(PREVIOUS/'APK_PUBLISHED.json')['asset']
    require(sha(safe_file(published['path']).read_bytes())==published['sha256']==audit['apk_sha256'],'Previous published APK mismatch')
    cfg['baseline_apk']=published
    report(HERE/'ANDROID_TOOLS.json',cfg)
    import ast
    for path in HERE.glob('*.py'):
        ast.parse(path.read_bytes())
    import private_git
    doc=json.loads(private_git.call('gh','api','repos/'+private_git.remote_name+'/commits/'+state['base_commit']+'/check-suites'))
    cloud=[{k:s.get(k) for k in ('id','status','conclusion','head_sha')} for s in doc['check_suites'] if s.get('app',{}).get('slug')=='xcode-cloud']
    report(HERE/'PREFLIGHT.json',{'baseline':state,'previous_cloud':cloud,'prior_gradle':{'apk':audit['apk_sha256'],'aab':audit['aab_sha256']},'tool_pins_verified':len(cfg['tool_pins'])+1,'scripts':{p.name:sha(p.read_bytes()) for p in sorted(HERE.glob('*.py'))},'stage':'WAIT_WEB_READY_THEN_EXPLICIT_GREENLIGHT'})
    print('PREFLIGHT_OK',state['ios'],state['android'],cloud)

if __name__=='__main__':
    check()
