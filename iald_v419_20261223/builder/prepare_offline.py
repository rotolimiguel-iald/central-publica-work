"""Prepara os derivados locais da rodada selada. Executar com Python -B."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import NamedTemporaryFile

ROOT = Path(__file__).resolve().parent
MISSION = ROOT.parent
WORK = MISSION.parent
OLD = WORK / "iald_v418_20261217"
RUN = WORK.parent/"vault/originals_copy/um_unificado_v419"
CHAIN = WORK / "cadeia_de_selo/v419"
REF = MISSION / "SESSION_REFERENCE.json"

def raw_json(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()

def read(path):
    return json.loads(path.read_bytes())

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def pin(path):
    data = path.read_bytes()
    return dict(path=str(path), bytes=len(data), sha256=digest(data))

def save(name, value):
    target = ROOT / name
    data = raw_json(value)
    if target.exists():
        if target.read_bytes() != data:
            raise ValueError("Saída existente diverge: " + name)
    else:
        with NamedTemporaryFile(dir=ROOT, delete=False) as f:
            f.write(data)
        temp = Path(f.name)
        assert temp.read_bytes() == data
        temp.rename(target)
    return pin(target)

def mission(operation, **params):
    proc = subprocess.run([sys.executable, "-B", "-X", "utf8", "C:/IALD/MEMORIA_IALD/mission_cli.py"],
                          input=raw_json(dict(reference=str(REF), operation=operation, **params)),
                          capture_output=True, check=True)
    reply = json.loads(proc.stdout)
    assert reply["ok"]
    return reply["result"]

def roundtrip(snap,ident,expected):
    sha=hashlib.sha256()
    offset=pages=size=0
    while True:
        page=snap.execute_tool("fetch_tgl",{"id":ident,"offset":offset,"max_chars":50000})
        assert page["offset"]==offset and page["identity"]==snap.check() and page["sha256"]==expected
        raw=page["text"].encode()
        pages+=1
        size+=len(raw)
        sha.update(raw)
        if page["next_offset"] is None:
            break
        assert page["next_offset"]>offset
        offset=page["next_offset"]
    assert sha.hexdigest()==expected
    return {"id":ident,"bytes":size,"pages":pages,"sha256":expected}
