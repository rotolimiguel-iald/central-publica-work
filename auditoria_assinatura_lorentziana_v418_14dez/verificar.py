"""Recheck the isolated candidate against the precompiled kernel, without running um.py."""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TRIO = {"Classical.choice", "propext", "Quot.sound"}

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def audit(source, log):
    names = re.findall(r"^theorem (\w+)", source, re.M)
    requested = re.findall(r"^#print axioms ThreeBoostRigidity\.(\w+)", source, re.M)
    records = re.findall(r"'ThreeBoostRigidity\.(\w+)' depends on axioms:\s*\[([^\]]*)\]", log)
    if not names or sorted(names) != sorted(requested) or sorted(names) != sorted(n for n,_ in records):
        raise ValueError("Incomplete or inconsistent axiom report")
    code = re.sub(r"/-.*?-/", "", source, flags=re.S)
    if re.search(r"\b(sorry|admit|axiom|unsafe|native_decide)\b", code) or "sorryAx" in log:
        raise ValueError("Unverified step")
    if "warning:" in log or "error:" in log:
        raise ValueError("Lean diagnostics")
    axioms = {n:sorted(set(map(str.strip,a.split(',')))) for n,a in records}
    if any(set(a)-TRIO for a in axioms.values()):
        raise ValueError("Extra axiom")
    return axioms

if __name__ == "__main__":
    report = json.loads((HERE/"RECIBO.json").read_text(encoding="utf8"))
    for p, pin in report["sha256"].items():
        path = Path(p)
        if not path.is_absolute():
            path = HERE / path
        if digest(path) != pin:
            raise ValueError(str(path))
    src = HERE / "AssinaturaDoPar.lean"
    execdata = json.loads((HERE/report["execution"]).read_text(encoding="utf8"))
    text = src.read_text(encoding="utf8")
    axioms = audit(text,(HERE/report["log"]).read_text(encoding="utf8"))
    if "--lean" in sys.argv:
        with tempfile.TemporaryDirectory(dir=HERE) as tmp:
            tmp = Path(tmp)
            (tmp/src.name).write_bytes(src.read_bytes())
            env = dict(os.environ,LEAN_PATH=os.pathsep.join(execdata["paths"][1:]))
            p = subprocess.run([execdata["lean"],"-o","AssinaturaDoPar.olean",src.name],
                               cwd=tmp,env=env,capture_output=True)
            log = (p.stdout+p.stderr).decode("utf8")
            if p.returncode or audit(text,log) != axioms:
                raise ValueError(log[:1500])
    print(json.dumps(dict(status="PASS",checked_files=len(report["sha256"]),
                          declarations=len(axioms),recompiled="--lean" in sys.argv)))
