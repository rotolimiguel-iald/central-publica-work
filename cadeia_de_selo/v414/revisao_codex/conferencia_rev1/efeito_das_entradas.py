# -*- coding: utf-8 -*-
"""c1, read-only: what the sealed v413 core recorded for each hidden input, and whether each file is pinned anywhere."""
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
with open(os.path.join(NOS, "um_absoluto.json"), "rb") as f:
    raw = f.read()
core = json.loads(raw)["core"]
with open(r"C:\t\k414c\candidato\um.py", "rb") as f:
    prog = f.read()


def find(x, key, w="core"):
    if isinstance(x, dict):
        for k, v in x.items():
            if key in k:
                yield w + "." + k, v
            yield from find(v, key, w + "." + k)


for key in ("nivel2", "stokes_contour", "cited_phrase_v10_in", "joint_coincidence_result", "evidence_audit"):
    for w, v in list(find(core, key))[:8]:
        if isinstance(v, dict):
            print(w, {k: str(v.get(k))[:260] for k in ("verdict", "all_verified", "fifth_entry_live") if k in v})
        else:
            print(w, str(v)[:200])
files = [os.path.join(NOS, "STOKES_A_Prova_do_Contorno.md"), os.path.join(os.path.dirname(NOS), "results.json"),
         os.path.join(NOS, "um_absoluto_forma_canonica.md")]
d = os.path.join(NOS, "nivel2_mcmc")
files += [os.path.join(d, n) for n in sorted(os.listdir(d)) if n.endswith(".json")]
for p in files:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        h.update(f.read())
    h = h.hexdigest()
    print("%-70s %s no_programa=%s no_nucleo=%s" % (os.path.relpath(p, os.path.dirname(NOS))[-70:], h[:16],
                                                    h[:16].encode() in prog, h[:16].encode() in raw))
