# -*- coding: utf-8 -*-
"""c1, read-only: did the echo input change since the v413 seal? The program's own hash rule against what the core recorded."""
import ast
import datetime
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
CAND = r"C:\t\k414c\candidato_r2\um.py"
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
E = r"C:\IALD\projetos_pyhton\IALD\result_gwtc_echo_v2.json"
with open(CAND, "rb") as f:
    src = f.read().decode("utf-8")
lines = src.replace("\r\n", "\n").split("\n")
for n in ast.parse(src).body:
    if isinstance(n, ast.FunctionDef) and n.name == "_read_external_json_with_hash":
        print("\n".join(lines[n.lineno - 1:n.end_lineno]))
for i in list(range(181871, 181885)) + list(range(182170, 182176)):
    print(i, lines[i - 1].strip()[:200])
with open(os.path.join(NOS, "um_absoluto.json"), encoding="utf-8") as f:
    core = json.load(f)["core"]
print("== o que o nucleo gravou")


def walk(x, w, parent_echo=False):
    if isinstance(x, dict):
        for k, v in x.items():
            walk(v, w + "." + k, parent_echo)
            if isinstance(v, str) and ("echo" in (w + "." + k).lower()) and ("hash" in k.lower() or "sha" in k.lower() or "path" in k.lower()):
                print(" ", (w + "." + k)[-120:], "=", v[:90])
    elif isinstance(x, list):
        for v in x:
            walk(v, w, parent_echo)


walk(core, "core")
st = os.stat(E)
with open(E, "rb") as f:
    b = f.read()
print("== arquivo hoje", len(b), "B mtime", datetime.datetime.fromtimestamp(st.st_mtime).isoformat(timespec="seconds"),
      "sha256", hashlib.sha256(b).hexdigest())
print("selo v413 mtime", datetime.datetime.fromtimestamp(os.path.getmtime(os.path.join(NOS, "um_absoluto_selo.json"))).isoformat(timespec="seconds"))
