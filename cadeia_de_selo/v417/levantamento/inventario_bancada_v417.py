# -*- coding: utf-8 -*-
"""c1, 01/12/2026: what the bench (the executor's session folders and the bench manager's state) produced AFTER the freeze of the v416.
Reads only. Every .lean under the roots is classified against the frozen sources of the v416 (by sha256, then by file name): SAME, CHANGED
or NEW; the recent orders and reports are listed by name. Writes the full table to a JSON beside this script and prints a compact view.
usage: inventario_bancada_v417.py [max_lines]"""
import datetime
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
MAXL = int(sys.argv[1]) if len(sys.argv) > 1 else 70
C = r"C:\IALD\Central de Patentes"
V416 = os.path.join(C, "work", "cadeia_de_selo", "v416")
ROOTS = [r"C:\IALD\Artigo\.iald_session", os.path.join(C, "work", "gestao_kimi")]
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
fmt = lambda t: datetime.datetime.fromtimestamp(t).strftime("%d/%m %H:%M")
MAN = os.path.join(V416, "MANIFESTO_FONTES_DO_EXECUTOR_v416.json")
CUT = os.path.getmtime(MAN)
print("corte (o congelamento do executor na v416):", fmt(CUT))
# every sha256 the v416 knows: the frozen copies and whatever the manifests cite
conhecidos, nomes416 = set(), set()
for base, _d, fs in os.walk(V416):
    if any(x in base for x in ("ensaio", "revisao" + os.sep + "R", ".bak")):
        continue
    for f in fs:
        if f.endswith(".lean"):
            conhecidos.add(sha(os.path.join(base, f)))
            nomes416.add(f)
for m in (MAN, os.path.join(V416, "fontes_congeladas", "MANIFESTO_FONTES_CONGELADAS_v416.json")):
    if os.path.isfile(m):
        conhecidos |= set(re.findall(r"[0-9a-f]{64}", open(m, encoding="utf-8").read()))
NOSK = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt"
kernel = set(os.listdir(NOSK)) if os.path.isdir(NOSK) else set()
linhas, pastas, docs = [], {}, []
for root in ROOTS:
    for base, dirs, fs in os.walk(root):
        dirs[:] = [d for d in dirs if d not in (".lake", "build", ".git", "__pycache__", "node_modules")]
        for f in fs:
            p = os.path.join(base, f)
            try:
                st = os.stat(p)
            except OSError:
                continue
            rel = os.path.relpath(p, root)
            top = os.path.join(os.path.basename(root), rel.split(os.sep)[0])
            if f.endswith(".lean") and ".bak" not in f:
                h = sha(p)
                txt = open(p, encoding="utf-8", errors="replace").read()
                est = "IGUAL" if h in conhecidos else ("MUDOU" if (f in nomes416 or f in kernel) else "NOVO")
                d = pastas.setdefault(top, {"lean": 0, "IGUAL": 0, "MUDOU": 0, "NOVO": 0, "mais_novo": 0})
                d["lean"] += 1; d[est] += 1; d["mais_novo"] = max(d["mais_novo"], st.st_mtime)
                linhas.append({"estado": est, "arquivo": f, "pasta": os.path.dirname(rel), "raiz": os.path.basename(root), "mtime": st.st_mtime, "quando": fmt(st.st_mtime),
                               "bytes": st.st_size, "sha16": h[:16], "teoremas": len(re.findall(r"^\s*(?:theorem|lemma)\s", txt, re.M)),
                               "sorry": len(re.findall(r"\bsorry\b", txt)), "depois_do_corte": st.st_mtime > CUT, "no_kernel": f in kernel})
            elif st.st_mtime > CUT and f.lower().endswith((".md", ".json", ".txt")) and ".bak" not in f and st.st_size < 3_000_000:
                docs.append((st.st_mtime, top, rel, st.st_size))
print("\npastas (so' as que tem .lean):")
for k, d in sorted(pastas.items(), key=lambda kv: -kv[1]["mais_novo"]):
    print("   %-52s lean %4d | igual %4d | mudou %3d | novo %4d | mais novo %s" % (k[:52], d["lean"], d["IGUAL"], d["MUDOU"], d["NOVO"], fmt(d["mais_novo"])))
alvo = sorted((x for x in linhas if x["estado"] != "IGUAL"), key=lambda x: -x["mtime"])
dep = [x for x in alvo if x["depois_do_corte"]]
print("\n.lean que a v416 nao tem igual: %d (depois do corte: %d; teoremas neles: %d; com sorry: %d)" % (
    len(alvo), len(dep), sum(x["teoremas"] for x in dep), sum(1 for x in dep if x["sorry"])))
for x in dep[:MAXL]:
    print("   %s %-5s %-46s %5d B  teo %3d  sorry %d  %s" % (x["quando"], x["estado"], x["arquivo"][:46], x["bytes"], x["teoremas"], x["sorry"], (x["raiz"] + os.sep + x["pasta"])[:60]))
if len(dep) > MAXL:
    print("   ... (+%d)" % (len(dep) - MAXL))
print("\ndocumentos depois do corte (ordens, relatos, recibos): %d; os 30 mais novos:" % len(docs))
for t, top, rel, n in sorted(docs, reverse=True)[:30]:
    print("   %s %7d B  %s" % (fmt(t), n, (top.split(os.sep)[0] + os.sep + rel)[:120]))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "INVENTARIO_BANCADA_v417.json")
json.dump({"corte": CUT, "pastas": pastas, "lean": linhas, "docs": [list(d) for d in sorted(docs, reverse=True)]}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("\ngravado:", out)
