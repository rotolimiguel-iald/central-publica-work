"""Make an isolated Android source tree. The installed Gradle signing logic consumes its original private configuration."""
from pathlib import Path
import re
import zipfile
from prepare_mobile import REPO, HERE, PREVIOUS, ROOTS, ANDROID, git, put, read, report, require, sha

def source_tree(attempt, plan, tools):
    root=attempt/'client'
    project=root/'android'
    inputs={}
    def copy_source(src,dst):
        require(src.resolve(strict=True)==src and src.is_file(),'Redirected build input')
        require(not re.search(r'(?i)(keystore\.properties|(?:^|/)\.env(?:\.|$)|\.(jks|keystore|p12|p8|pem|key)$)',src.as_posix()),'Private configuration refused as copy input')
        raw=src.read_bytes()
        put(dst,raw)
        inputs[str(src)]=sha(raw)
    # Track only the project build scripts, native resources and source files.
    paths=git('ls-tree','-rz','--name-only',plan['baseline']['base_commit'],'--','android').decode().strip('\0').split('\0')
    require(set(git('diff','--no-ext-diff','--name-only','-z','HEAD','--','android').decode().split('\0'))<={'',ANDROID},'Unexpected Android checkout edits')
    for rel in paths:
        if rel.endswith('.gitignore') or rel==ANDROID or rel.startswith('android/app/src/main/assets/'):
            continue
        src=REPO/rel
        copy_source(src,root/rel)
    row=next(r for r in plan['rows'] if r['name']==ANDROID)
    build=Path(row['source']).read_bytes()
    # Relocate just the two signing path lookups in this throwaway build tree.
    # Gradle reads the established configuration directly. The agent never opens it.
    replacements={
        b"rootProject.file('keystore.properties')": ("new File('"+(REPO/'android/keystore.properties').as_posix()+"')").encode(),
        b"storeFile file(signingValue('STORE_FILE'))": ("storeFile new File('"+(REPO/'android/app').as_posix()+"').toPath().resolve(signingValue('STORE_FILE')).toFile()").encode()}
    for before,after in replacements.items():
        require(build.count(before)==1,'Signing path shim no longer matches')
        build=build.replace(before,after)
    put(root/ANDROID,build)
    # Generated Capacitor/Cordova project and plugin Android sources are local dependencies.
    def library(src,dst):
        for n in ('build.gradle','cordova.variables.gradle','proguard-rules.pro','consumer-rules.pro','lint-baseline.xml','lint.xml'):
            if (src/n).is_file(): copy_source(src/n,dst/n)
        for folder in ('src','libs'):
            for p in (src/folder).rglob('*'):
                if p.is_file() and p.name!='.DS_Store':
                    copy_source(p,dst/p.relative_to(src))
    cordova=Path('android/capacitor-cordova-android-plugins')
    library(REPO/cordova,root/cordova)
    settings=(project/'capacitor.settings.gradle').read_text(encoding='utf8')
    for rel in re.findall(r"projectDir\s*=\s*new File\('(\.\./node_modules/[^']+)'\)",settings):
        src=(REPO/'android'/rel).resolve(strict=True)
        require(src.is_relative_to(REPO/'node_modules'),'Unexpected plugin directory')
        library(src,root/src.relative_to(REPO))
    previous=tools['baseline_apk']
    require(sha(Path(previous['path']).read_bytes())==previous['sha256'],'Previous APK changed')
    assets=REPO/'android/app/src/main/assets'
    reviewed={r['name']:r for r in plan['rows']}
    with zipfile.ZipFile(previous['path']) as previous_zip:
        for src in assets.rglob('*'):
            if not src.is_file():
                continue
            rel=src.relative_to(assets).as_posix()
            require(src.resolve(strict=True)==src,'Redirected Android asset')
            # Only a named resource in the signed baseline can enter the shadow tree.
            raw=previous_zip.read('assets/'+rel)
            name = src.relative_to(REPO).as_posix()
            if name in reviewed:
                row = reviewed[name]
                require(sha(raw)==row['old'],'Prior signed asset differs: '+rel)
                raw=Path(row['source']).read_bytes()
                require(sha(raw)==row['new'],'Reviewed source drift')
            require(raw==src.read_bytes(),'Installed Android asset differs: '+rel)
            put(project/'app/src/main/assets'/rel,raw)
        archived={n for n in previous_zip.namelist() if n.startswith('assets/') and not n.startswith('assets/dexopt/') and n!='assets/native-bridge.js' and not n.endswith('/')}
        staged={'assets/'+p.relative_to(project/'app/src/main/assets').as_posix() for p in (project/'app/src/main/assets').rglob('*') if p.is_file()}
        require(staged==archived,'Shadow assets differ from signed baseline inventory')
    report(attempt/'BUILD_INPUTS.json',{'inputs':inputs,'staged_android_version_source_sha256':row['new'],'isolated_build_script_sha256':sha(build),'signing_paths_rebased_only':True,'previous_apk':previous})
    return project
