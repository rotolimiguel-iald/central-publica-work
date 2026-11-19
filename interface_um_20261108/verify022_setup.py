"""Extract the current Windows setup and test file preservation without touching HKCU."""
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

here=Path(__file__).resolve().parent
ui=Path(r"C:\IALD\um_interface")
def digest(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
report=json.loads((ui/'native/um-setup/build-info/last-build.json').read_text(encoding='utf8'))
with tempfile.TemporaryDirectory(prefix="022-setup-",dir=here) as stage:
    product=Path(stage)/'product'
    setup=ui/'release/UM-Setup.exe'
    assert digest(setup)==report['setup']['sha256']
    subprocess.run([str(setup),'--extract',str(product)],check=True,timeout=180)
    inventory=json.loads((product/'installed-files.json').read_text(encoding='utf8'))
    assert len(inventory)+2==len(report['manifest'])
    for entry in report['manifest']:
        assert digest(product/entry['name'])==entry['sha256'],entry['name']
    assert digest(product/'um_py.exe')==digest(ui/'release/um_py.exe')
    (here/'setup022-extracted.json').write_text(json.dumps(dict(installerSha256=digest(setup),filesVerified=len(report['manifest']),registryChanged=False)),encoding='utf8')
    user=product/'web'/'minha-nota.txt';user.write_text('manter',encoding='utf8')
    changed=product/'LEIA-PRIMEIRO.txt';changed.write_text('anotação local',encoding='utf8')
    ps=Path(r'C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe')
    subprocess.run([str(ps),'-NoLogo','-NoProfile','-NonInteractive','-ExecutionPolicy','Bypass','-File',str(product/'uninstall.ps1'),'-FilesOnly'],timeout=900,check=True)
    remaining=sorted(p.relative_to(product).as_posix() for p in product.rglob('*') if p.is_file())
    assert remaining==['LEIA-PRIMEIRO.txt','web/minha-nota.txt'],remaining[:30]
    assert user.read_text(encoding='utf8')=='manter' and changed.read_text(encoding='utf8')=='anotação local'
    result=dict(filesVerified=len(report['manifest']),installerSha256=digest(setup),uninstallPreserved=remaining,registryTested=False,interactiveInstall=False)
    (here/'setup022-verified.json').write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding='utf8')
    print(result)
