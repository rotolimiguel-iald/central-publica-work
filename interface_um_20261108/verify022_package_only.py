"""Independent read of the shipping ACOM payload inside the managed PE, plus a scoped uninstall test."""
from pathlib import Path
import hashlib,json,mmap,struct,zlib,tempfile,subprocess
here=Path(__file__).resolve().parent
u=Path(r"C:\IALD\um_interface"); setup=u/"release/UM-Setup.exe"; payload=u/"release/UM-payload.acom"
b=json.loads((u/"native/um-setup/build-info/last-build.json").read_text(encoding="utf8"))
def digest(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
assert digest(setup)==b["setup"]["sha256"] and digest(payload)==b["payload"]["sha256"]
expected={row["name"]:row["sha256"] for row in b["manifest"]}
size=payload.stat().st_size; picked={};names={}
with setup.open("rb") as file,mmap.mmap(file.fileno(),0,access=mmap.ACCESS_READ) as exe:
    first=exe.find(b"ACOMARCH1\0")
    while first>=0:
        if first+size<=len(exe) and hashlib.sha256(memoryview(exe)[first:first+size]).hexdigest()==b["payload"]["sha256"]:break
        first=exe.find(b"ACOMARCH1\0",first+1)
    assert first>=0
    foot=first+size-22;assert exe[foot:foot+10]==b"ACOMAEND1\0"
    off,length=struct.unpack(">QI",exe[foot+10:foot+22]);assert first+off+length==foot
    manifest=json.loads(exe[first+off:foot])
    for row in manifest["entries"]:
        name=row["path"];at=first+row["off"];end=at+row["len"];assert first<at<=end<=first+off
        raw=memoryview(exe)[at:end];data=zlib.decompress(raw) if row["method"]=="zlib" else bytes(raw);del raw
        assert name not in names and row["method"] in ("zlib","store")
        names[name]=hashlib.sha256(data).hexdigest();assert names[name]==row["sha256"]==expected[name]
        if name in {"uninstall.ps1","installed-files.json","LICENSE-IALD.txt","LEIA-PRIMEIRO.txt"}:picked[name]=data
        del data
assert names==expected
inventoryPin=hashlib.sha256(picked["installed-files.json"]).hexdigest()
script=picked["uninstall.ps1"].decode("utf-8-sig").splitlines()
template=(u/"native/um-setup/uninstall.ps1").read_text(encoding="utf8").replace("__UM_INVENTORY_SHA256__",inventoryPin)
assert script==template.splitlines()
result=dict(installerSha256=b["setup"]["sha256"],filesVerified=len(names),embeddedPayloadMatches=True,
    scope="All embedded files decompressed and hashed; uninstaller source and inventory pin match. Final removal not verified.",
    previousFullFileRemoval= json.loads((here/"setup022-verified.json").read_text(encoding="utf8")),finalFullRemovalObserved=False,finalScopedRemovalObserved=False,finalScopedTimeoutSeconds=240,
    finalAttempt1="Extração e conferência em disco concluídas; desinstalação completa não observada em 300 s.",finalAttempt2="Segunda extração não terminou na janela de 180 s.")
(here/"setup022-shipping-verified.json").write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding="utf8")
print("Final embedded records:",len(names),"; final uninstall unconfirmed; sources and inventory match")
