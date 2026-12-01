"""Release common checks and immutable receipts for the fixed-thinking mobile client."""
from pathlib import Path
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
W = HERE.parent
PREVIOUS = W.parent / 'app_login_seletor_20261126'
REPO = Path(r'C:\IALD\projetos_pyhton\IALD\iald-app')
UNIT = 'F9.APP_PENSAR_FIXO_20261127'
BRANCH = 'refs/heads/codex/mobile-release'
IOS = 'ios/App/App.xcodeproj/project.pbxproj'
ANDROID = 'android/app/build.gradle'
ROOTS = ('www', 'ios/App/App/public', 'android/app/src/main/assets/public')

def require(condition, message):
    if not condition:
        raise ValueError(message)

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def read(path):
    return json.loads(Path(path).read_bytes())

def put(path, raw):
    path = Path(path)
    require(path.resolve() == path and path.is_relative_to(HERE), 'Unsafe staging path')
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        require(path.read_bytes() == raw, 'Receipt or staged input conflict: ' + path.name)
        return
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        tmp = Path(stream.name)
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    try:
        require(tmp.read_bytes() == raw, 'Staging verification failed')
        tmp.rename(path)
    finally:
        tmp.unlink(missing_ok=True)

def report(path, data):
    put(path, (json.dumps(data, ensure_ascii=False, indent=2) + '\n').encode())

def call(*args, data=None):
    result = subprocess.run(args, input=data, capture_output=True, timeout=120)
    require(result.returncode == 0, args[0] + ' failed: ' + str(result.returncode))
    return result.stdout

def git(*args, data=None):
    return call('git', '--no-optional-locks', '-C', str(REPO), *args, data=data)

def blob(raw):
    return git('hash-object', '--no-filters', '--stdin', data=raw).decode().strip()

def safe_file(path):
    path = Path(path)
    require(path.is_absolute() and path.resolve(strict=True) == path and path.is_file(), 'Unexpected or redirected path')
    return path

def mission_check():
    payload = {'operation':'project', 'reference':str(W/'SESSION_REFERENCE.json')}
    obj = json.loads(call(sys.executable, '-B', '-X', 'utf8', r'C:\IALD\MEMORIA_IALD\mission_cli.py', data=json.dumps(payload).encode()))
    task, = [t for t in obj['result']['projection']['active'] if t['id']=='chat']
    import time
    require(task['status']=='working' and task['lease']['expires_at']>time.time() and not obj['result']['projection'].get('hold'), 'Mission changed or lease expired')
    return obj['result']['receipt']['revision']

def version(name, raw):
    if name == IOS:
        require(re.findall(rb'MARKETING_VERSION = ([\d.]+);', raw) == [b'4.1']*2, 'Unexpected iOS marketing version')
        fields = re.findall(rb'CURRENT_PROJECT_VERSION = (\d+);', raw)
        require(len(fields)==2 and len(set(fields))==1,'Unexpected iOS build fields')
        pattern = rb'(?m)^([ \t]*CURRENT_PROJECT_VERSION = )(\d+)(;[ \t]*\r?$)'
    else:
        require(re.findall(rb'versionName "([\d.]+)"',raw)==[b'4.1'],'Unexpected Android marketing version')
        fields = re.findall(rb'(?m)^\s*versionCode (\d+)',raw)
        require(len(fields)==1,'Unexpected Android build field')
        pattern = rb'(?m)^([ \t]*versionCode )(\d+)([ \t]*\r?$)'
    number = int(fields[0])
    new, count = re.subn(pattern, lambda m:m[1]+str(number+1).encode()+m[3],raw)
    require(count==len(fields),'Version replacement failed')
    return number,new

def baseline():
    previous = read(PREVIOUS/'RELEASE_PUSH.json')
    base = previous['commit']
    require(previous['private'] and previous['branch']==BRANCH and git('symbolic-ref','HEAD').decode().strip()==BRANCH,'Wrong release branch')
    require(git('rev-parse','HEAD').decode().strip()==base and not git('diff','--cached','--name-only'), 'Branch/index changed')
    changed = set(git('diff','--no-ext-diff','--name-only','HEAD').decode().splitlines())
    require(changed<={ANDROID}, 'Unexpected tracked changes')
    if ANDROID in changed:
        require(git('cat-file','blob',base+':'+ANDROID)==(REPO/ANDROID).read_bytes(), 'Gradle checkout changed')
    ios = version(IOS,(REPO/IOS).read_bytes())[0]
    android = version(ANDROID,(REPO/ANDROID).read_bytes())[0]
    require(read(PREVIOUS/'mobile/HANDOFF_R2.json')['current_head_observed']==base,'Previous handoff differs')
    return {'unit':UNIT,'base_commit':base,'branch':BRANCH,'ios':ios+1,'android':android+1,'current_ios':ios,'current_android':android,'version':'4.1'}

def manifest():
    path = safe_file(W/'WEB_READY.json')
    ready = read(path)
    review = safe_file(ready['review']['path'])
    require(review.is_relative_to(W) and sha(review.read_bytes())==ready['review']['sha256'], 'Review pin mismatch')
    assets = {}
    for a in ready['assets']:
        n=a['name']
        require(re.fullmatch(r'[A-Za-z0-9_-]+\.(?:html|js|mjs|css)',n) and n.lower() not in assets,'Invalid or duplicate asset name')
        src=safe_file(a['path'])
        require(src.is_relative_to(W) and not src.is_relative_to(HERE) and src.name==n and re.fullmatch('[a-f0-9]{64}',a['before']), 'Invalid asset origin')
        new=src.read_bytes()
        require(new and sha(new)==a['sha256'] and a['sha256']!=a['before'] and '\x00' not in new.decode('utf-8'),'Candidate pin or content differs')
        require(not re.search(rb'(?:-----BEGIN (?:[A-Z]+ )*PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30,}|AKIA[0-9A-Z]{16}|sk-(?:proj-)?[A-Za-z0-9_-]{32,})',new),'Credential-shaped client content')
        assets[n.lower()]=a
    require(assets,'Empty manifest')
    return sha(path.read_bytes()),assets

def plan_files():
    ready_pin,assets=manifest()
    state=baseline()
    folder=HERE/'candidates'/ready_pin
    rows=[]
    names={root+'/'+a['name']:a for a in assets.values() for root in ROOTS}
    tracked=[]
    for n in [*names, IOS, ANDROID]:
        dst=safe_file(REPO/n)
        old=dst.read_bytes()
        if n in names:
            a=names[n]
            require(sha(old)==a['before'], 'Platform baseline differs: '+n)
            new=safe_file(a['path']).read_bytes()
            require(sha(new)==a['sha256'],'Asset changed')
        else:
            new=version(n,old)[1]
        is_tracked=bool(git('ls-files','--stage','--',n).strip())
        require(is_tracked==(not n.startswith(ROOTS[2]+'/')), 'Unexpected tracked-file scope: '+n)
        if is_tracked:
            raw=git('cat-file','blob',state['base_commit']+':'+n)
            require(raw==old or raw==old.replace(b'\r\n',b'\n'),'Working copy differs from Git: '+n)
            tracked.append(n)
        backup,src=folder/'backups'/n,folder/'prepared'/n
        put(backup,old)
        put(src,new)
        rows.append(dict(name=n,source=str(src),target=str(dst),backup=str(backup),old=sha(old),new=sha(new),new_blob=blob(new),tracked=is_tracked))
    require(baseline()==state and manifest()[0]==ready_pin,'Preparation race')
    plan={'unit':UNIT,'baseline':state,'ready_sha256':ready_pin,'rows':rows,'tracked_files':tracked}
    report(folder/'PLAN.json',plan)
    return folder/'PLAN.json'

def verified(ready_pin, plan_pin, installed):
    current,assets=manifest()
    require(current==ready_pin and re.fullmatch('[a-f0-9]{64}',plan_pin),'Manifest/plan pin mismatch')
    folder=HERE/'candidates'/ready_pin
    path=safe_file(folder/'PLAN.json')
    require(sha(path.read_bytes())==plan_pin,'Plan changed')
    plan=read(path)
    require(plan['ready_sha256']==current and plan['unit']==UNIT,'Wrong release identity')
    expected={root+'/'+a['name']:a for root in ROOTS for a in assets.values()}
    rows=plan['rows']
    require(len(rows)==len(expected)+2 and {r['name'] for r in rows}==set(expected)|{IOS,ANDROID},'Plan scope mismatch')
    require(set(plan['tracked_files'])=={n for n in [*expected,IOS,ANDROID] if not n.startswith(ROOTS[2]+'/')},'Tracked set mismatch')
    for row in rows:
        n=row['name']
        dst=safe_file(REPO/n)
        src=safe_file(folder/'prepared'/n)
        backup=safe_file(folder/'backups'/n)
        require([str(dst),str(src),str(backup)]==[row['target'],row['source'],row['backup']],'Path drift')
        old,new=backup.read_bytes(),src.read_bytes()
        require(sha(old)==row['old'] and sha(new)==row['new'] and row['new_blob']==blob(new),'Plan bytes changed')
        if n in expected:
            require(row['old']==expected[n]['before'] and row['new']==expected[n]['sha256'],'Asset differs from reviewed change')
        else:
            require(new==version(n,old)[1],'Version file mismatch')
        require(dst.read_bytes()==(new if installed else old),'Working copy conflict: '+n)
    return path,plan
