# -*- coding: utf-8 -*-
"""medir_imports_v417.py -- (READ-ONLY) how the executor's modules in goal_p_np import: local modules of the folder, modules of the house
kernel (by the TGLExt. path or by a bare name that is a kernel file), the public library, Mathlib/core, and anything else (missing).
Also: the namespaces they open, the tokens the program forbids in kernel code (the program's own stripper and list), names that collide
with kernel files, and modules without a compiled object beside. The kernel is the sealed one of Nos (read-only).
usage: python -I -B -X utf8 medir_imports_v417.py"""
import collections
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
G = r"C:\IALD\Artigo\.iald_session\goal_p_np"
K = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel"
FORB = ["sorry", "admit", "axiom", "native_decide", "unsafe"]


def strip(src):
    out, i, n = [], 0, len(src)
    while i < n:
        if src.startswith("/-", i):
            depth, i = 1, i + 2
            while i < n and depth > 0:
                if src.startswith("/-", i):
                    depth += 1; i += 2
                elif src.startswith("-/", i):
                    depth -= 1; i += 2
                else:
                    i += 1
            continue
        if src.startswith("--", i):
            while i < n and src[i] != "\n":
                i += 1
            continue
        if src[i] == '"':
            i += 1
            while i < n and src[i] != '"':
                i += 2 if src[i] == "\\" else 1
            i += 1
            continue
        out.append(src[i]); i += 1
    return "".join(out)


kern = set()
for dp, ds, fs in os.walk(os.path.join(K, "TGLExt")):
    for f in fs:
        if f.endswith(".lean"):
            kern.add(os.path.relpath(os.path.join(dp, f), K).replace(os.sep, "/")[:-5].replace("/", "."))
mods = sorted(f[:-5] for f in os.listdir(G) if f.endswith(".lean"))
cls = collections.Counter()
falta, bare_kernel, ns, forb, colide, sem_obj, lib = set(), collections.Counter(), collections.Counter(), [], [], [], collections.Counter()
outros_arquivos = [f for f in os.listdir(G) if f.endswith(".lean") and not re.fullmatch(r"[A-Z][A-Za-z0-9_]*\.lean", f)]
for m in mods:
    t = open(os.path.join(G, m + ".lean"), encoding="utf-8").read()
    code = strip(t)
    for tok in FORB:
        if re.search(r"\b%s\b" % tok, code):
            forb.append((m, tok))
    if "TGLExt." + m in kern:
        colide.append(m)
    if not os.path.isfile(os.path.join(G, m + ".olean")):
        sem_obj.append(m)
    for x in re.findall(r"(?m)^namespace\s+(\S+)", code):
        ns[x.split(".")[0]] += 1
    for i in re.findall(r"(?m)^import\s+(\S+)\s*$", t):
        if i in mods:
            cls["local"] += 1
        elif i.startswith("TGLExt.") and i in kern:
            cls["kernel (TGLExt.)"] += 1
        elif "TGLExt." + i in kern:
            cls["kernel (nome nu)"] += 1; bare_kernel[i] += 1
        elif i.startswith("CLRSLean"):
            cls["biblioteca publica"] += 1; lib[i] += 1
        elif i.split(".")[0] in ("Mathlib", "Init", "Std", "Lean", "Batteries", "Aesop", "Qq"):
            cls["Mathlib/core"] += 1
        else:
            cls["SEM FONTE"] += 1; falta.add((m, i))
print("modulos .lean na pasta: %d | nomes fora do padrao: %s" % (len(mods), outros_arquivos or "-"))
print("imports por classe:", dict(cls))
print("kernel por nome nu (%d distintos): %s" % (len(bare_kernel), sorted(bare_kernel)[:60]))
print("biblioteca (imports diretos distintos %d): %s" % (len(lib), sorted(lib)))
print("SEM FONTE:", sorted(falta) or "-")
print("namespaces de topo abertos:", dict(ns))
print("termo proibido no codigo:", forb or "-")
print("nome que ja' e' arquivo do kernel:", colide or "-")
print("sem objeto compilado ao lado (%d): %s" % (len(sem_obj), sem_obj))
