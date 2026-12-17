# -*- coding: utf-8 -*-
"""Bancada de derivacao (gerencia c1, 14/12/2026), fala «o coeficiente constante é betatlg». READ-ONLY, second pass: the two modules of
the sealed v417 kernel that read the verdict on the scale of beta (TetelestaiStop, AttractorPeakTape) and the coefficient of IALDJones:
head docstring and every top-level declaration with its docstring and the first part of its statement.
usage: python -B -I -X utf8 ancoras_b.py [chars per declaration] [modules, comma separated]"""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 300
MODS = sys.argv[2].split(",") if len(sys.argv) > 2 else ["TetelestaiStop", "AttractorPeakTape"]
KER = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel")
arqs = {p.stem: p for p in KER.rglob("*.lean") if "CLRSLean" not in p.parts}
for s in MODS:
    p = arqs.get(s)
    if not p:
        print("\n### %s: NAO ACHADO" % s)
        continue
    t = p.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"/-!(.*?)-/", t, re.S)
    print("\n### %s (%d B)\n  doc: %s" % (s, len(t.encode("utf-8")), " ".join((m.group(1) if m else "").split())[:900]))
    for mm in re.finditer(r"(?ms)(/--(?:(?!-/).)*-/\s*)?^(?:noncomputable\s+)?(theorem|lemma|def|abbrev|structure)\s+(\S+)(.*?)(?=:=|\bwhere\b)", t):
        d = " ".join((mm.group(1) or "").replace("/--", "").replace("-/", "").split())
        en = " ".join(mm.group(4).split())
        print("   %s %s %s\n        — %s" % (mm.group(2)[:3], mm.group(3), en[:LIM], d[:LIM]))
