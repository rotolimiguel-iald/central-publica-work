# -*- coding: utf-8 -*-
"""SO LEITURA. Quantos registros do nucleo selado dependem de arquivo fora do um.py (caminho absoluto deste PC)."""
import ast
import json
import os
import re

E = "C:/IALD/um_interface/native/engine/"
with open(E + "um.py", encoding="utf-8") as f:
    src = f.read()
with open(E + "um_absoluto.json", encoding="utf-8") as f:
    core = json.load(f)["core"]

fontes, nao_lit = {}, []
for n in ast.parse(src).body:
    if isinstance(n, ast.FunctionDef) and n.name == "_v392_fonte_bytes":
        print(ast.get_source_segment(src, n))
    if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
        nm = n.targets[0].id
        if nm.startswith("_V") and nm.endswith("_FONTES") and isinstance(n.value, ast.Dict):
            try:
                fontes.update(ast.literal_eval(n.value))
            except (ValueError, TypeError):
                nao_lit.append(nm)
absolutos = [k for k, v in fontes.items() if re.match(r"[A-Za-z]:\\", str(v.get("arquivo", "")))]
print("fontes", len(fontes), "| caminho absoluto deste PC", len(absolutos), "| presentes aqui",
      sum(os.path.isfile(fontes[k]["arquivo"]) for k in absolutos), "| nao literais", nao_lit)

regs = {k: v for k, v in core.items() if isinstance(v, dict) and "fontes" in v and "checks" in v and v.get("does_not_gate_core") is True}
dep = {k: v for k, v in regs.items() if v["fontes"]}
print("registros do motor de registros", len(regs), "| selados", sum(v.get("all_verified") is True for v in regs.values()),
      "| dependem de arquivo externo", len(dep), "| desses, selados", sum(v.get("all_verified") is True for v in dep.values()))
print("v413", {k: len(v["fontes"]) for k, v in regs.items() if k.endswith("_v413")})
