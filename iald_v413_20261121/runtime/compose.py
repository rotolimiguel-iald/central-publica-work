"""Build the six reviewed files, validating source and destination pins."""
import hashlib
import json
import os
from pathlib import Path

D = Path(__file__).resolve().parent
W = D.parent
A = Path("C:/IALD/projetos_pyhton/IALD")
NAMES = {"iald_r2_chat.py", "iald_r2_pins.json", "iald_motores.py", "iald_web_server.py",
         "iald_chat_jobs.py", "iald_wallet_routes.py"}

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def pin(p):
    try:
        return sha(p.read_bytes())
    except FileNotFoundError:
        return None

def write(p, raw):
    if pin(p) == sha(raw):
        return
    tmp = p.with_suffix(p.suffix + ".review_temp")
    with tmp.open("xb") as out:
        out.write(raw)
    assert pin(tmp) == sha(raw)
    os.replace(tmp, p)

def compose():
    assert not (D/"REVIEW.json").exists(), "Existing opinion must be reconciled"
    native = W/"native"
    manifest = native/"PLAN.json"
    raw = manifest.read_bytes()
    plan = json.loads(raw)
    assert Path(plan["production_root"]) == A and set(plan["files"]) == NAMES
    selector = W/"selector/selector.patch"
    patch = selector.read_text("utf-8").splitlines()
    additions = [s[1:] for s in patch if s.startswith("+") and not s.startswith("+++")]
    assert len(additions) == 2
    approved_selector = json.loads((W/"selector/SELECTOR_DELIVERY.json").read_bytes())
    assert pin(selector) == approved_selector["artefatos"]["selector.patch"]
    folder = D/"files"
    folder.mkdir(exist_ok=True)
    rows = []
    for name, pins in plan["files"].items():
        src, dest = folder/name, A/name
        data = (native/"staged"/name).read_bytes()
        assert sha(data) == pins["staged_sha256"] and pin(dest) == pins["baseline_sha256"], name
        if name == "iald_web_server.py":
            sep = "\r\n" if b"\r\n" in data else "\n"
            old = sep.join(["    username = username.strip().lower()", "    with _TRAVA_USUARIOS:"]).encode()
            insert = b"".join(line[1:] for line in selector.read_bytes().splitlines(keepends=True)
                              if line.startswith(b"+") and not line.startswith(b"+++"))
            new = ("    username = username.strip().lower()"+sep).encode()+insert+b"    with _TRAVA_USUARIOS:"
            start = data.index(b"def admin_definir_motor(")
            end = data.index(b"\n@app.",start)
            block = data[start:end]
            assert block.count(old) == 1
            data = data[:start]+block.replace(old,new)+data[end:]
        if name.endswith(".py"):
            compile(data,str(src),"exec")
        write(src,data)
        rows.append(dict(path=str(dest),source=str(src),before=pins["baseline_sha256"],after=sha(data)))
    assert pin(manifest) == sha(raw)
    write(D/"PLAN.json",(json.dumps(dict(files=rows),indent=2)+"\n").encode())
    return dict(native_plan_sha256=sha(raw),selector_sha256=pin(selector),plan_sha256=pin(D/"PLAN.json"))

if __name__ == "__main__":
    print(json.dumps(compose()))

