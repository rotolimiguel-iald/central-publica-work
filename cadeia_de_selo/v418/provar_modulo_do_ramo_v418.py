# -*- coding: utf-8 -*-
"""provar_modulo_do_ramo_v418.py -- (gerencia c1) a one-module check BEFORE a new freeze: does the module, as it is at a git ref of my own
clone (C:\\t\\k418\\r), compile against the newest workshop sandbox, and does its output carry `sorry`? It decides only that. It does not
decide the box, nor that the module enters the candidate. Reads the clone (git show), the .olean files of the workshop (C:\\t\\k418\\of_*)
and of the kernel built by the sealed v417 run; writes only under C:\\t\\k418\\prova_import.
usage: python -B -X utf8 provar_modulo_do_ramo_v418.py <git ref, e.g. refs/c1/pr1_b> <rel under TGLExt, e.g. OCustoDeUmaAplicacao>"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
KB = Path(r"C:\t\k417\rodada\tgl_kernel")
REPO = r"C:\t\k418\r"
LEAN = r"C:\Users\rotol\.elan\bin\lean.exe"
ref, rel = sys.argv[1], sys.argv[2]
alvo = "TGLExt/" + rel + ".lean"
ls = subprocess.run(["git", "-C", REPO, "-c", "core.quotepath=false", "ls-tree", "-r", "--name-only", ref], capture_output=True, check=True).stdout.decode("utf-8").split("\n")
achados = [p for p in ls if p.endswith("/tgl_kernel/" + alvo)]
assert len(achados) == 1, ("the module is not exactly once at the ref", alvo, achados)
raw = subprocess.run(["git", "-C", REPO, "show", "%s:%s" % (ref, achados[0])], capture_output=True, check=True).stdout
of = sorted(p for p in Path(r"C:\t\k418").glob("of_*") if (p / "out" / "TGLExt").is_dir())[-1]
imps = re.findall(r"(?m)^import[ \t]+(\S+)", raw.decode("utf-8"))
SB = Path(r"C:\t\k418\prova_import")
(SB / "src").mkdir(parents=True, exist_ok=True)
(SB / "out").mkdir(parents=True, exist_ok=True)
nome = rel.replace("/", "__") + "__" + ref.split("/")[-1]
src = SB / "src" / (nome + ".lean")
src.write_bytes(raw)
lib = [KB / ".lake" / "build" / "lib" / "lean"] + sorted(p for p in (KB / ".lake" / "packages").glob("*/.lake/build/lib/lean") if p.is_dir())
sem_olean = [m for m in imps if not any((d / (m.replace(".", "/") + ".olean")).is_file() for d in [of / "out"] + lib)]
env = dict(os.environ, LEAN_PATH=";".join([str(of / "out")] + [str(p) for p in lib]))
if not (SB / "lean-toolchain").is_file():
    (SB / "lean-toolchain").write_bytes((KB / "lean-toolchain").read_bytes())
t0 = time.time()
r = subprocess.run([LEAN, "-o", str(SB / "out" / (nome + ".olean")), str(src)], cwd=str(SB), env=env, capture_output=True, timeout=2400)
txt = (r.stdout + r.stderr).decode("utf-8", "replace")
print(json.dumps({"modulo": rel, "ref": ref, "caminho": achados[0], "sha256": hashlib.sha256(raw).hexdigest()[:16], "imports": imps, "imports_sem_olean": sem_olean,
                  "oficina": of.name, "rc": r.returncode, "segundos": round(time.time() - t0, 1), "erros": len(re.findall(r": error", txt)),
                  "sorry": len(re.findall(r"sorry", txt)), "avisos": len(re.findall(r": warning", txt)),
                  "cauda": txt[-1200:] if (r.returncode or "sorry" in txt) else ""}, ensure_ascii=False, indent=1))
sys.exit(0 if r.returncode == 0 and "sorry" not in txt else 2)
