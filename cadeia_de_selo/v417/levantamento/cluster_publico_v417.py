# -*- coding: utf-8 -*-
"""c1, 01/12/2026: inside the executor's goal_p_np, which modules depend (directly or through other modules of the folder) on the public
library, and which stand on the house kernel and Mathlib alone. Also: what the library's README and git config say about origin and license
(text search only). Reads only. usage: cluster_publico_v417.py"""
import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
G = r"C:\IALD\Artigo\.iald_session\goal_p_np"
D = r"C:\IALD\Artigo\.iald_session\goal_p_np_deps"
imp = re.compile(r"^import\s+(\S+)", re.M)
mods, deps, teo = {}, {}, {}
for p in glob.glob(os.path.join(G, "*.lean")):
    m = os.path.basename(p)[:-5]
    t = open(p, encoding="utf-8", errors="replace").read()
    mods[m] = t
    deps[m] = imp.findall(t)
    teo[m] = len(re.findall(r"^\s*(?:theorem|lemma)\s", t, re.M))
direto = {m for m, xs in deps.items() if any(x.split(".")[0] == "CLRSLean" for x in xs)}
pub = set(direto)
mudou = True
while mudou:
    mudou = False
    for m, xs in deps.items():
        if m not in pub and any(x.split(".")[-1] in pub and x.split(".")[-1] in mods for x in xs):
            pub.add(m); mudou = True
casa = sorted(set(mods) - pub)
print("modulos: %d | dependem da biblioteca publica: %d (direto %d), com %d teoremas | so' kernel da casa e Mathlib: %d, com %d teoremas" % (
    len(mods), len(pub), len(direto), sum(teo[m] for m in pub), len(casa), sum(teo[m] for m in casa)))
print("dependem da publica:", ", ".join(sorted(pub)))
print("so' da casa:", ", ".join(casa))
tgl = {}
for m in casa:
    for x in deps[m]:
        if x.startswith("TGLExt"):
            tgl[x] = tgl.get(x, 0) + 1
NOSK = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt"
falt = sorted(x for x in tgl if not os.path.isfile(os.path.join(NOSK, *x.split(".")[1:]) + ".lean"))
print("imports TGLExt dos modulos da casa: %d distintos | que NAO estao no kernel da v416 instalado: %s" % (len(tgl), falt or "nenhum"))
for raiz in sorted(os.listdir(D)):
    rp = os.path.join(D, raiz)
    for nome in ("README.md", os.path.join("upstream_source", "README.md")):
        p = os.path.join(rp, nome)
        if os.path.isfile(p):
            t = open(p, encoding="utf-8", errors="replace").read()
            ls = [re.sub(r"\s+", " ", ln)[:200] for ln in t.split("\n") if re.search(r"licen[sc]|copyright|MIT|Apache|github\.com", ln, re.I)]
            print("== %s\\%s (%d B): %d linha(s) sobre licenca/origem" % (raiz, nome, len(t), len(ls)))
            for ln in ls[:6]:
                print("   ", ln)
    cfg = os.path.join(rp, ".git", "config")
    if os.path.isfile(cfg):
        us = re.findall(r"url\s*=\s*(\S+)", open(cfg, encoding="utf-8", errors="replace").read())
        print("== %s\\.git\\config: remoto %s" % (raiz, us))
    achados = []
    for base, dirs, fs in os.walk(rp):
        dirs[:] = [d for d in dirs if d not in (".lake", "build")]
        if base.count(os.sep) - rp.count(os.sep) > 3:
            dirs[:] = []
        achados += [os.path.relpath(os.path.join(base, f), rp) for f in fs if f.upper().startswith(("LICENSE", "LICENCE", "COPYING"))]
    print("== %s: arquivos de licenca ate' 3 niveis: %s" % (raiz, achados[:5] or "nenhum"))
