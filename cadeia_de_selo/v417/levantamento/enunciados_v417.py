# -*- coding: utf-8 -*-
"""enunciados_v417.py -- (READ-ONLY) the statements of the executor's modules in goal_p_np: for each named module, every theorem (and, with
--defs, every def/structure/abbrev) from the keyword up to ':=' / 'where' / ':= by', flat and cut; and the newest receipt's scope line.
usage: python -I -B -X utf8 enunciados_v417.py [--max N] [--defs] [--recibo] <Module> [<Module> ...]"""
import glob
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
G = r"C:\IALD\Artigo\.iald_session\goal_p_np"
MAX = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 420
DEFS = "--defs" in sys.argv
mods = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith("--") and sys.argv[i - 1] != "--max"]
if "--recibo" in sys.argv:
    vs = sorted(glob.glob(os.path.join(G, "verificacao_*.json")), key=os.path.getmtime)
    if vs:
        d = json.load(open(vs[-1], encoding="utf-8"))
        print("recibo %s | modulos %d | declaracoes %s | rc %s\n   scope: %s" % (os.path.basename(vs[-1]), len(d.get("modules") or {}), d.get("verified_declarations"),
                                                                             d.get("returncode"), d.get("scope")))
chave = r"theorem|lemma" + (r"|def|abbrev|structure|inductive|class|instance" if DEFS else "")
pat = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*(%s)\s+(\S+)" % chave, re.M)
for m in mods:
    p = os.path.join(G, m + ".lean")
    if not os.path.isfile(p):
        print("== %s: AUSENTE" % m)
        continue
    t = open(p, encoding="utf-8", errors="replace").read()
    sem = re.sub(r"/-.*?-/", lambda x: "\n" * x.group(0).count("\n"), t, flags=re.S)
    sem = re.sub(r"--[^\n]*", "", sem)
    its = list(pat.finditer(sem))
    print("== %s (%d B; %d declaracoes listadas; imports: %s)" % (m, len(t), len(its), ", ".join(re.findall(r"^import\s+(\S+)", t, re.M))[:200]))
    for i, x in enumerate(its):
        fim = its[i + 1].start() if i + 1 < len(its) else len(sem)
        corpo = sem[x.start():fim]
        k = re.search(r":=|\bwhere\b", corpo)
        enun = re.sub(r"\s+", " ", corpo[:k.start()] if k else corpo).strip()
        print("   %s" % (enun[:MAX] + (" …" if len(enun) > MAX else "")))
