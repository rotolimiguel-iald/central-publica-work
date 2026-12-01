# -*- coding: utf-8 -*-
"""c1, 01/12/2026: the public library the executor's goal_p_np modules import (CLRSLean): which modules import it, the transitive closure
inside the library, its size, its license file and what the executor's receipt pins. Reads only. Files of the downloaded library are read as
text only (never executed). usage: medir_dependencia_publica_v417.py"""
import glob
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
G = r"C:\IALD\Artigo\.iald_session\goal_p_np"
D = r"C:\IALD\Artigo\.iald_session\goal_p_np_deps"
imp = re.compile(r"^import\s+(\S+)", re.M)
quem = {}
for p in sorted(glob.glob(os.path.join(G, "*.lean"))):
    t = open(p, encoding="utf-8", errors="replace").read()
    xs = [m for m in imp.findall(t) if m.split(".")[0] == "CLRSLean"]
    if xs:
        quem[os.path.basename(p)[:-5]] = xs
print("modulos da pasta que importam a biblioteca: %d" % len(quem))
for k, v in quem.items():
    print("   %-28s %s" % (k, ", ".join(v)))
print("pastas em goal_p_np_deps:", sorted(os.listdir(D)))
# index every CLRSLean module file under the deps (first root that has it wins)
idx = {}
for base, dirs, fs in os.walk(D):
    dirs[:] = [d for d in dirs if d not in (".lake", ".git", "build")]
    for f in fs:
        if f.endswith(".lean"):
            p = os.path.join(base, f)
            rel = p.replace("\\", "/")
            k = rel.find("/CLRSLean")
            if k >= 0:
                mod = rel[k + 1:-5].replace("/", ".")
                idx.setdefault(mod, []).append(p)
print("modulos CLRSLean achados nas dependencias: %d (com copias em mais de uma pasta: %d)" % (len(idx), sum(1 for v in idx.values() if len(v) > 1)))
fecho, fila, fora = set(), [m for v in quem.values() for m in v], {}
while fila:
    m = fila.pop()
    if m in fecho:
        continue
    if m not in idx:
        fora[m] = fora.get(m, 0) + 1
        continue
    fecho.add(m)
    t = open(idx[m][0], encoding="utf-8", errors="replace").read()
    for x in imp.findall(t):
        r = x.split(".")[0]
        if r == "CLRSLean":
            fila.append(x)
        else:
            fora[r] = fora.get(r, 0) + 1
tam = sum(os.path.getsize(idx[m][0]) for m in fecho)
teo = sum(len(re.findall(r"^\s*(?:theorem|lemma)\s", open(idx[m][0], encoding="utf-8", errors="replace").read(), re.M)) for m in fecho)
sor = [m for m in fecho if re.search(r"\bsorry\b", open(idx[m][0], encoding="utf-8", errors="replace").read())]
axi = [m for m in fecho if re.search(r"^\s*axiom\s", open(idx[m][0], encoding="utf-8", errors="replace").read(), re.M)]
print("fecho transitivo dentro da biblioteca: %d modulos, %d B, %d teoremas | com sorry: %s | com axiom: %s" % (len(fecho), tam, teo, sor[:6], axi[:6]))
print("o que o fecho importa de fora:", dict(sorted(fora.items(), key=lambda kv: -kv[1])))
print("modulos do fecho:", ", ".join(sorted(fecho))[:900])
for raiz in sorted(os.listdir(D)):
    rp = os.path.join(D, raiz)
    if not os.path.isdir(rp):
        continue
    lic = [f for f in os.listdir(rp) if f.upper().startswith(("LICENSE", "LICENCE", "COPYING", "NOTICE"))]
    sub = [d for d in os.listdir(rp) if os.path.isdir(os.path.join(rp, d))][:8]
    print("== %s | licenca na raiz: %s | subpastas: %s" % (raiz, lic or "NENHUM ARQUIVO", sub))
    for f in lic[:2]:
        t = open(os.path.join(rp, f), encoding="utf-8", errors="replace").read()
        print("   %s (%d B, sha16 %s): %s" % (f, len(t), hashlib.sha256(t.encode("utf-8")).hexdigest()[:16], re.sub(r"\s+", " ", t[:260])))
    for sp in sub:
        l2 = [f for f in os.listdir(os.path.join(rp, sp)) if f.upper().startswith(("LICENSE", "LICENCE", "COPYING"))]
        if l2:
            t = open(os.path.join(rp, sp, l2[0]), encoding="utf-8", errors="replace").read()
            print("   %s\\%s (%d B): %s" % (sp, l2[0], len(t), re.sub(r"\s+", " ", t[:200])))
vs = sorted(glob.glob(os.path.join(G, "verificacao_*.json")), key=os.path.getmtime)
rec = json.load(open(vs[-1], encoding="utf-8"))
pd = rec.get("public_dependency") or {}
print("o recibo do executor (%s) pina:" % os.path.basename(vs[-1]), {k: (v if not isinstance(v, (list, dict)) else "%s de %d" % (type(v).__name__, len(v))) for k, v in pd.items()})
pc = rec.get("pinned_contract") or {}
for k, v in pc.items():
    print("   contrato %s: %s" % (k, re.sub(r"\s+", " ", json.dumps(v, ensure_ascii=False))[:330]))
