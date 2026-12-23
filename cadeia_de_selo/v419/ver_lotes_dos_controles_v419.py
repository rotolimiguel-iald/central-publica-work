# -*- coding: utf-8 -*-
"""ver_lotes_dos_controles_v419.py -- read-only: prints, in run order, every bench_lean_controls result of the
second short run (r2, current core in C:\\t\\k419\\curta) with its index, kind, seconds, environment flag and the
start of its first error, so the batch of the environment failures can be seen. Writes nothing."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
R2 = os.path.join(r"C:\t\k419\curta", "um_absoluto.json")
with open(R2, "rb") as f:
    bl = json.loads(f.read())["core"]["bench_lean_controls"]
for i, r in enumerate(bl["results"]):
    if not isinstance(r, dict):
        print(i, "nao-dict", str(r)[:120])
        continue
    fe = (r.get("first_error") or "").replace("C:\\t\\k419\\curta\\tgl_kernel\\.lake\\packages\\", "<pk>\\")
    print("%3d %-8s %6.1f s env=%-5s ok=%-5s %s | %s" % (i, r.get("kind"), r.get("seconds") or -1, r.get("environment_error"), r.get("ok"),
                                                       (r.get("control") or "")[-60:], fe[:110]))
