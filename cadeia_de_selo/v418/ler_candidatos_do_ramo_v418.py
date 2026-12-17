# -*- coding: utf-8 -*-
"""ler_candidatos_do_ramo_v418.py -- (gerencia c1) READ-ONLY. For each Lean candidate of the latest frozen snapshot of the author's branch:
imports, the head docstring (cut), the top-level declarations with the one-line docstring above each, and the count of the words
`sorry`, `axiom`, `admit`, `native_decide`. Whether each import exists in the sealed kernel of the v417 (by module path).
usage: python -B -I -X utf8 ler_candidatos_do_ramo_v418.py [max chars of head docstring] [max chars per declaration]"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
L1 = int(sys.argv[1]) if len(sys.argv) > 1 else 900
L2 = int(sys.argv[2]) if len(sys.argv) > 2 else 230
V = Path(__file__).resolve().parent
KER = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel")
cong = sorted(p for p in V.glob("congelado_*") if (p / "MANIFESTO_CONGELADO.json").is_file())[-1]
man = json.loads((cong / "MANIFESTO_CONGELADO.json").read_text(encoding="utf-8"))
print("instantaneo: %s | head %s" % (cong.name, man["head"][:12]))
for it in man["arquivos"]:
    if not (it.get("no_head") and it["path"].endswith(".lean") and "/TGLExt/" in it["path"]):
        continue
    t = (cong / "ramo_do_autor" / it["guardado_como"]).read_text(encoding="utf-8", errors="replace")
    imps = re.findall(r"(?m)^import\s+(\S+)", t)
    falta = [i for i in imps if i != "Mathlib" and not i.startswith("Mathlib.") and not (KER / (i.replace(".", "/") + ".lean")).is_file()]
    m = re.search(r"/-!(.*?)-/", t, re.S)
    doc = " ".join((m.group(1) if m else "").split())
    proib = {w: len(re.findall(r"\b%s\b" % w, re.sub(r"/-.*?-/", " ", t, flags=re.S))) for w in ("sorry", "axiom", "admit", "native_decide")}
    print("\n### %s | %d B | imports: %s | imports ausentes do kernel selado: %s | %s" % (it["path"].rsplit("/", 1)[-1], it["bytes"], imps, falta or "nenhum", proib))
    print("  doc: " + doc[:L1])
    for mm in re.finditer(r"(?ms)(/--(?:(?!-/).)*-/\s*)?^(?:noncomputable\s+)?(theorem|lemma|def|abbrev|structure|instance)\s+(\S+)", t):
        d = " ".join((mm.group(1) or "").replace("/--", "").replace("-/", "").split())
        print("   %s %s — %s" % (mm.group(2)[:3], mm.group(3), d[:L2]))
