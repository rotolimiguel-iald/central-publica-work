# -*- coding: utf-8 -*-
"""preparar_rodada_v414.py -- the empty folder of the v414 run (option A): external data copied and checked by sha256
on both ends, the pinned mathlib packages, nothing of the Nós tree, no calculation memory, no old pillar, no backups.
The program itself (um.py) is copied only after the third-party review."""
import concurrent.futures as cf
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
RUN = r"C:\t\k414c\rodada"
UP = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\cache"
OLD = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\TGL_CODE_ONE_REAL_FALSIFIER\release_clean\data"
EXTRA = [("voids/desivast/DESIVAST_BGS_VOLLIM_V2_REVOLVER_NGC.fits", OLD + r"\voids\desivast\DESIVAST_BGS_VOLLIM_V2_REVOLVER_NGC.fits"),
         ("voids/desivast/DESIVAST_BGS_VOLLIM_V2_REVOLVER_SGC.fits", OLD + r"\voids\desivast\DESIVAST_BGS_VOLLIM_V2_REVOLVER_SGC.fits")]
PACKAGES = r"C:\t\um_ensaio_kernel_22nov\.lake\packages"
CONFIDENTIAL = re.compile(r"iald_stack_v7|iald_psion_state|(^|/)\.env($|\.)|credenc|credential|senha|api_key|(^|/)token", re.I)

assert not os.path.exists(RUN), "the run folder already exists"
assert shutil.disk_usage("C:\\").free > 150 * 2 ** 30, "less than 150 GiB free"


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(1 << 22), b""):
            h.update(ch)
    return h.hexdigest()


items, skipped = [], {}
for dp, dn, fn in os.walk(UP):
    dn[:] = [x for x in dn if not os.path.isjunction(os.path.join(dp, x))]
    for f in fn:
        p = os.path.join(dp, f)
        rel = os.path.relpath(p, UP).replace("\\", "/")
        top = rel.split("/")[0]
        why = ("memoria_de_calculo" if top == "tlm_memo" else "checkpoint" if top == "checkpoints"
               else "gerado" if rel == "CHAIN_OF_CUSTODY.json" else "backup" if ".bak" in f or f.endswith(".tmp")
               else "nome_confidencial" if CONFIDENTIAL.search(rel) else None)
        if why:
            skipped[why] = skipped.get(why, 0) + 1
        else:
            items.append((rel, p))
have = {r for r, _ in items}
items += [(r, p) for r, p in EXTRA if r not in have]


def copy(it):
    rel, src = it
    dst = os.path.join(RUN, "cache", *rel.split("/"))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(src, dst)
    a, b = sha(src), sha(dst)
    return {"rel": rel, "bytes": os.path.getsize(dst), "sha256": b, "igual_a_origem": a == b}


os.makedirs(os.path.join(RUN, "cache"))
with cf.ThreadPoolExecutor(6) as ex:
    rows = sorted(ex.map(copy, items), key=lambda r: r["rel"])
pk = subprocess.run(["robocopy", PACKAGES, os.path.join(RUN, "tgl_kernel", ".lake", "packages"), "/E", "/XJ", "/COPY:DAT", "/DCOPY:T",
                     "/MT:16", "/R:1", "/W:2", "/NFL", "/NDL", "/NJH", "/NP"], capture_output=True)
rec = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "pasta": RUN, "arquivos": rows, "fora": skipped,
       "n": len(rows), "bytes": sum(r["bytes"] for r in rows), "todos_iguais": all(r["igual_a_origem"] for r in rows),
       "pacotes_rc": pk.returncode, "pacotes_ok": pk.returncode < 8,
       "lean_do_nos_copiado": False, "build_do_kernel_copiado": os.path.exists(os.path.join(RUN, "tgl_kernel", ".lake", "build")),
       "estatuto": "a Mathlib entra pronta, pinada pelo manifesto; o zero e' do kernel da TGL e do pilar"}
rec["pronto"] = rec["todos_iguais"] and rec["pacotes_ok"] and not rec["build_do_kernel_copiado"]
p = os.path.join(HERE, "MANIFESTO_DADO_DA_RODADA_v414.json")
with open(p + ".tmp", "w", encoding="utf-8", newline="\n") as f:
    json.dump(rec, f, ensure_ascii=False, indent=1)
os.replace(p + ".tmp", p)
print(json.dumps({k: rec[k] for k in ("n", "bytes", "fora", "todos_iguais", "pacotes_rc", "pronto")}))
sys.exit(0 if rec["pronto"] else 2)
