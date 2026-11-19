"""Prove native automatic startup on a saved origin and a collision, offline."""
import json
import os
from pathlib import Path
import socket
import subprocess
import tempfile
import time
import urllib.request

HERE=Path(__file__).resolve().parent
EXE=Path(r"C:\IALD\um_interface\release\um_py.exe")
def start(work,preferred):
    env=dict(os.environ,UM_WORK_DIR=str(work),UM_ENABLE_RUN="0",UM_ENABLE_CHAT="0",UM_ALLOW_NETWORK="0")
    proc=subprocess.Popen([str(EXE),"--no-browser"],cwd=work,env=env,creationflags=subprocess.CREATE_NO_WINDOW)
    old=set(work.glob("launch-*/ready.json"))
    try:
        for _ in range(450):
            paths=set(work.glob("launch-*/ready.json"))-old
            if paths:break
            if proc.poll() is not None:raise RuntimeError("launcher exited")
            time.sleep(.2)
        else:raise TimeoutError("own bridge")
        desc=json.loads(next(iter(paths)).read_text(encoding="utf8"))
        port=desc["port"]
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/um-api/status",timeout=15) as f:state=json.load(f)
        assert state["ok"] and state["version"]=="v411" and not state["run"]["allowed"] and not state["chat"]["allowed"]
        assert int((work/"local-port.txt").read_text())==preferred
        return port
    finally:
        if proc.poll() is None:subprocess.run(["taskkill","/PID",str(proc.pid),"/T","/F"],capture_output=True,creationflags=subprocess.CREATE_NO_WINDOW)
        proc.wait(timeout=20)
with tempfile.TemporaryDirectory(prefix="022-ports-",dir=HERE) as tmp:
    work=Path(tmp)
    with socket.socket() as incumbent:
        incumbent.bind(("127.0.0.1",0));incumbent.listen(1);preferred=incumbent.getsockname()[1]
        (work/"local-port.txt").write_text(str(preferred),encoding="ascii")
        alternative=start(work,preferred)
        assert alternative!=preferred
    restored=start(work,preferred);assert restored==preferred
    result=dict(occupiedPortPreserved=True,isolatedAlternative=True,savedOriginRestored=True,version="v411",externalCalls=0)
    (HERE/"launch022.json").write_text(json.dumps(result),encoding="utf8");print(result)
