# -*- coding: utf-8 -*-
"""provar_troca_de_import_v418.py -- (gerencia c1) a one-module check BEFORE the box: does a frozen module still compile when ONE of its
import lines is changed to another module? It decides only that: the module's own proofs close against the other module's names. It does not
decide the box (the whole set under one root): that is caixa_v418.py. A failure here means the two modules are not interchangeable for
this importer, and the import change cannot be declared in trocas_v418.json.
Reads the frozen source of the latest congelado_prs_*, the .olean files of the latest workshop sandbox (C:\\t\\k418\\of_*) and of the kernel
built by the sealed v417 run; writes only under C:\\t\\k418\\prova_import.
usage: python -B -X utf8 provar_troca_de_import_v418.py <rel under TGLExt, e.g. Bloqueio418/Gradient> <old module> <new module>"""
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
V = Path(__file__).resolve().parent
KB = Path(r"C:\t\k417\rodada\tgl_kernel")
LEAN = r"C:\Users\rotol\.elan\bin\lean.exe"
rel, de, para = sys.argv[1], sys.argv[2], sys.argv[3]
cong = sorted(p for p in V.glob("congelado_prs_*") if (p / "LEVANTAMENTO_UNIAO.json").is_file())[-1]
lev = json.loads((cong / "LEVANTAMENTO_UNIAO.json").read_text(encoding="utf-8"))
full = "TGLExt/" + rel + ".lean"
fonte = None
for n in ("1", "5", "7", "9", "6", "4"):
    for cand in (cong / ("pr" + n) / full, cong / ("pr" + n) / "tomita_oficina" / full):
        if cand.is_file() and fonte is None:
            fonte = cand
assert fonte is not None and full in lev["modulos"], full
of = sorted(p for p in Path(r"C:\t\k418").glob("of_*") if (p / "out" / "TGLExt").is_dir())[-1]
assert (of / "out" / (para.replace(".", "/") + ".olean")).is_file(), ("the new module has no .olean in the workshop", para)
raw = fonte.read_bytes().decode("utf-8")
pat = r"(?m)^(import[ \t]+)%s([ \t]*)$" % re.escape(de)
assert len(re.findall(pat, raw)) == 1, ("the old import line is not there exactly once", de)
novo = re.sub(pat, lambda m: m.group(1) + para + m.group(2), raw)
SB = Path(r"C:\t\k418\prova_import")
(SB / "src").mkdir(parents=True, exist_ok=True)
(SB / "out").mkdir(parents=True, exist_ok=True)
src = SB / "src" / (rel.replace("/", "__") + ".lean")
src.write_bytes(novo.encode("utf-8"))
lib = [KB / ".lake" / "build" / "lib" / "lean"] + sorted(p for p in (KB / ".lake" / "packages").glob("*/.lake/build/lib/lean") if p.is_dir())
env = dict(os.environ, LEAN_PATH=";".join([str(of / "out")] + [str(p) for p in lib]))
if not (SB / "lean-toolchain").is_file():
    (SB / "lean-toolchain").write_bytes((KB / "lean-toolchain").read_bytes())
t0 = time.time()
r = subprocess.run([LEAN, "-o", str(SB / "out" / (rel.replace("/", "__") + ".olean")), str(src)], cwd=str(SB), env=env, capture_output=True, timeout=2400)
txt = (r.stdout + r.stderr).decode("utf-8", "replace")
print(json.dumps({"modulo": rel, "fonte": str(fonte.relative_to(V)), "import_antigo": de, "import_novo": para, "oficina": of.name, "rc": r.returncode,
                  "segundos": round(time.time() - t0, 1), "erros": len(re.findall(r": error", txt)), "sorry": "sorry" in txt.lower(),
                  "cauda": "" if r.returncode == 0 else txt[-1500:]}, ensure_ascii=False, indent=1))
sys.exit(0 if r.returncode == 0 else 2)
