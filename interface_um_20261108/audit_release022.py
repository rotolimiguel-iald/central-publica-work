"""Check release lineage and assemble the single engineering receipt."""
from pathlib import Path
import ast
import hashlib
import json
import subprocess
import zipfile
from PyInstaller.archive.readers import CArchiveReader

here=Path(__file__).resolve().parent
u=Path(r"C:\IALD\um_interface")
n=Path("C:/IALD/Artigo/Haja_Luz/A Ponte e o Um/Nós")
mirror=Path("C:/IALD/Artigo/the_boundary")
def h(data):return hashlib.sha256(data).hexdigest()
def pin(p):
    with p.open("rb") as stream:return hashlib.file_digest(stream,"sha256").hexdigest()
def read(p):return json.loads(p.read_text(encoding="utf-8-sig"))
def git(*args):return subprocess.check_output(["git","-C",str(mirror),*args])
arc=CArchiveReader(str(u/"release/um_py.exe"))
members={key.replace("\\","/"):key for key in arc.toc}
def archived(key):return h(arc.extract(members[key]))
files={}
for filename in ("um.py","um_absoluto.json","um_absoluto_selo.json","um_absoluto_selo_acom.json"):
    digest=pin(n/filename)
    assert digest==pin(u/"native/engine"/filename)==archived("engine/"+filename)
    files[filename]=digest
listing=git("ls-tree","-r","--name-only","-z","HEAD").decode().split("\x00")
relative,=[k for k in listing if k.endswith("/um.py")]
mirrorSha=h(git("show","HEAD:"+relative)); assert mirrorSha==files["um.py"]
for k in ("index.html","src/main.js","src/gallery.css","src/domains.js","src/domains/door-cosmological.svg","src/domains/door-computational.svg","src/domains/door-particles.svg"):
    assert pin(u/k)==archived("web/"+k)
for k in ("scripts/dev-server.mjs","scripts/um-api.mjs"):
    assert pin(u/k)==archived(k)
with zipfile.ZipFile(u/"release/UM-Programa.zip") as z,z.open("um_py.exe") as member:
    assert hashlib.file_digest(member,"sha256").hexdigest()==pin(u/"release/um_py.exe")
with (n/"um.py").open(encoding="utf-8-sig") as f:tree=ast.parse(f.read())
web=read(u/"verification/results.json");native=read(u/"verification/native-results.json")
assert web["ok"] and native["ok"] and all(x["pass"] for x in web["checks"]+native["checks"])
assert native["executable"]["sha256"]==pin(u/"release/um_py.exe")
ports=read(here/"launch022.json")
assert ports['savedOriginRestored'] and ports['occupiedPortPreserved']
gallery=read(here/"gallery022.json")
setup=read(here/"setup022-shipping-verified.json")
assert setup["installerSha256"]==pin(u/"release/UM-Setup.exe")
releaseFiles={k:dict(path=str(u/"release"/k),sha256=pin(u/"release"/k),bytes=(u/"release"/k).stat().st_size) for k in ("UM-Setup.exe","um_py.exe","UM-payload.acom","UM-Programa.zip")}
api=read(u/"native/engine/um_absoluto_selo.json");assert api["um_version"]=="v411"
lastRun=read(u/"verification/live-run-results.json")
result=dict(date="2026-11-16",scope="Engenharia do produto; nenhuma nova rodada científica ou uso de provedor externo.",ui=read(u/"package.json")["version"],installer=read(u/"native/um-setup/build-info/last-build.json")["version"],motor=api["um_version"],sealTime=api["timestamp"],canonical=n.as_posix(),verifiedInExe=files,
    precedingChecks=["O sandbox recusou a conexão HTTP em loopback; a suíte web foi realizada localmente com rede externa desativada para os testes.", "O ensaio de desinstalação da montagem final no sandbox ultrapassou o tempo de observação de 300 s após conferência dos arquivos extraídos. O ensaio isolado com registro desativado é documentado separadamente."],
    sourceStructure=dict(linesThroughLastStatement=tree.body[-1].end_lineno,topLevelFunctions=sum(isinstance(v,ast.FunctionDef) for v in tree.body),topLevelClasses=sum(isinstance(v,ast.ClassDef) for v in tree.body)),
    mirror=dict(localHead=git("rev-parse","HEAD").decode().strip(),path=relative,engineSha256=mirrorSha),
    webChecks=len(web["checks"]),nativeChecks=len(native["checks"]),oldProfilePreserved=True,automaticPortTest=ports,galleryMeasurement=gallery,setupTest=setup,release=releaseFiles,
    testedScreens=["01-abertura-desktop.png","09a-portas-visuais.png","12-bancada-ar-desktop.png","15-bancada-mobile.png"],
    remaining=dict(priorEngineIntegrationFinalState=lastRun.get("finalState"),freshEndToEndRun=False,physicalGpuValidation=False,conversationOnCleanMachine=False,actualRegistryChanged=False,signature="unsigned",languagesWithEditorialCatalog=["pt","en","ar"],portugueseTerminalOriginalUnchanged=True))
out=here/"REVISAO_022.json"
out.write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding="utf8")
print(result["motor"],result["ui"],result["installer"],result["webChecks"],result["nativeChecks"],setup["filesVerified"])
