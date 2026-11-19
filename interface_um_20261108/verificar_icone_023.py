"""Read the Windows Shell icon and shipped copies without running the product."""
from ctypes import Structure, byref, c_int, c_void_p, c_wchar, sizeof, windll
from ctypes import wintypes
from pathlib import Path
import hashlib
import json
import mmap
import struct
import zipfile
import zlib

base = Path(__file__).resolve().parent
root = Path(r"C:\IALD\um_interface")
release = root / "release"
exe = root / "um_py.exe"


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


class ShellInfo(Structure):
    _fields_ = [("hIcon", c_void_p), ("iIcon", c_int), ("dwAttributes", wintypes.DWORD),
                ("szDisplayName", c_wchar * 260), ("szTypeName", c_wchar * 80)]


shell = windll.shell32.SHGetFileInfoW
shell.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.LPVOID, wintypes.UINT, wintypes.UINT]
shell.restype = c_void_p
windll.user32.DestroyIcon.argtypes = [c_void_p]
for flags in (0x100, 0x101):
    item = ShellInfo()
    assert shell(str(exe), 0, byref(item), sizeof(item), flags) and item.hIcon
    assert windll.user32.DestroyIcon(item.hIcon)

checked = digest(exe)
assert checked == digest(release / "um_py.exe") and checked in (root / "MEMORIA.md").read_text(encoding="utf8")
assert digest(root / "native/brand/betatgl.png") == digest(Path(r"C:\IALD\Site\tgl\assets\betatgl.png"))
with zipfile.ZipFile(release / "UM-Programa.zip") as archive, archive.open("um_py.exe") as member:
    assert checked == hashlib.file_digest(member, "sha256").hexdigest()
    assert archive.read("fonte/TGL-Um.ico") == (root / "TGL-Um.ico").read_bytes()
receipt = json.loads((root / "native/um-setup/build-info/last-build.json").read_text(encoding="utf8"))
payload = release / "UM-payload.acom"
setup = release / "UM-Setup.exe"
assert digest(payload) == receipt["payload"]["sha256"] and digest(setup) == receipt["setup"]["sha256"]
size = payload.stat().st_size
with setup.open("rb") as stream, mmap.mmap(stream.fileno(), 0, access=mmap.ACCESS_READ) as data:
    start = data.find(b"ACOMARCH1\0")
    assert start >= 0 and hashlib.sha256(memoryview(data)[start:start + size]).hexdigest() == receipt["payload"]["sha256"]
    footer = start + size - 22
    offset, length = struct.unpack_from(">QI", data, footer + 10)
    assert data[footer:footer + 10] == b"ACOMAEND1\0" and start + offset + length == footer
    entries = json.loads(data[start + offset:footer])["entries"]
    file, = (entry for entry in entries if entry["path"] == "um_py.exe")
    assert file["sha256"] == checked and file["method"] in ("store", "zlib")
    hasher = hashlib.sha256()
    decoder = zlib.decompressobj() if file["method"] == "zlib" else None
    begin = start + file["off"]
    end = begin + file["len"]
    for pos in range(begin, end, 1024 * 1024):
        block = data[pos:min(end, pos + 1024 * 1024)]
        hasher.update(decoder.decompress(block) if decoder else block)
    if decoder:
        hasher.update(decoder.flush())
        assert decoder.eof
    assert hasher.hexdigest() == checked

record = dict(edition=json.loads((root / "package.json").read_text(encoding="utf8"))["version"],
              engine=json.loads((root / "native/engine/um_absoluto_selo.json").read_text(encoding="utf8"))["um_version"],
              executable=dict(path=str(exe), sha256=checked, bytes=exe.stat().st_size),
              iconSha256=digest(root / "TGL-Um.ico"), shellLargeAndSmall=True, originalBrandAssetMatches=True,
              identicalExeInRootReleaseZipAndSetup=True, setupVersion=receipt["version"], setupSha256=digest(setup),
              memoryBackupVerifiedAtBuild=True, launchedProduct=False, ranInstaller=False)
out = base / "VERIFICACAO_023.json"
out.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf8")
print(out)
