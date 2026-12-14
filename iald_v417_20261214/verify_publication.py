"""Verify the public v417 source bindings before the app build. Read-only on all originals."""
import argparse
import datetime
import hashlib
import json
import re
import subprocess
from pathlib import Path

WORK = Path(__file__).resolve().parent
CENTRAL = WORK.parents[1]
REPO = Path("C:/IALD/Artigo/the_boundary")
NOS = REPO.parent / "Haja_Luz/A Ponte e o Um/Nós"
APP = Path("C:/IALD/projetos_pyhton/IALD")
VERSION = "v417"

def read(path):
    return json.loads(path.read_bytes())

def git(*args):
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, check=True).stdout

def pin(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def save_new(path, obj):
    raw = (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode()
    if path.exists():
        if path.read_bytes() != raw:
            raise ValueError("Existing evidence differs: " + path.name)
        return
    with path.open("xb") as stream:
        stream.write(raw)

def bindings(remote):
    if not re.fullmatch(r"[0-9a-f]{40}",remote):
        raise ValueError("Invalid commit")
    if git("rev-parse","--verify",remote+"^{commit}").decode().strip()!=remote:
        raise ValueError("Commit not available locally")
    old = read(APP / "iald_nucleo_fixo.json")
    from urllib.parse import urlsplit,unquote
    sources = []
    for role in ("program","seal","result","proof_manifest"):
        url = urlsplit(old["published_evidence"][role]["url"])
        parts = url.path.split("/")
        if url.scheme != "https" or url.hostname != "raw.githubusercontent.com" or parts[1:3]!=["rotolimiguel-iald","the_boundary"]:
            raise ValueError("Unexpected publication origin")
        rel = unquote("/".join(parts[4:]))
        blob = git("rev-parse",remote+":"+rel).decode().strip()
        raw = git("cat-file","blob",blob)
        digest = hashlib.sha256(raw).hexdigest()
        if digest != pin(NOS/Path(rel).name):
            raise ValueError("Public commit and local canonical differ for "+role)
        sources.append(dict(role=role,path=rel,bytes=len(raw),sha256=digest,git_blob=blob))
    seal = read(NOS/"um_absoluto_selo.json")
    if seal["um_version"]!=VERSION or seal["fail_closed_selftest"]!="FAIL_CLOSED_SELFTEST_PASSED":
        raise ValueError("Incomplete v417 seal")
    for row in sources:
        if row["role"]!="seal" and row["sha256"]!=seal["sha256"][Path(row["path"]).name]:
            raise ValueError("Public source not bound in seal: "+row["role"])
    if seal["formal_source_hash"]!=read(NOS/"tgl_kernel_proof_manifest.json")["formal_source_hash"]:
        raise ValueError("Formal source mismatch")
    return dict(remote_main=remote,release=VERSION,sources=sources)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--record",action="store_true")
    args=parser.parse_args()
    baseline=WORK/"PRESERVATION_BASELINE.json"
    prior=read(CENTRAL/"work/iald_v416_20261201/PRESERVATION_BASELINE.json")
    files=[Path(row["path"]).resolve(strict=True) for row in prior]
    if len(files)!=len(set(files)) or not all(p.is_relative_to(APP) for p in files):
        raise ValueError("Unexpected preservation paths")
    hashes=[dict(path=str(p),sha256=pin(p)) for p in files]
    save_new(baseline,hashes)
    remote=git("ls-remote","origin","refs/heads/main").decode().split()[0]
    vault=CENTRAL/"vault/originals_copy/um_unificado_v417/CUSTODY_MANIFEST.json"
    print("main",remote,"cofre",vault.is_file(),"runtime",len(hashes),flush=True)
    result=bindings(remote)
    if args.record:
        save_new(WORK/"PUBLICACAO_CONFERIDA.json",result)
    print("quatro fontes públicas conferidas")
if __name__=="__main__":
    main()
