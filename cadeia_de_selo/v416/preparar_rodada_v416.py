# -*- coding: utf-8 -*-
"""preparar_rodada_v416.py -- the empty folder of the v416 run (C:\\t\\k416\\rodada) and its data manifest (derived from the v415 one by
gerar_preparar_rodada_v416.py).

The data of the v416 run are exactly the pinned data of the v415 run (the v416 changes only the kernel, a register and the article):
MANIFESTO_DADO_DA_RODADA_v416.json is the v415 data manifest with only the folder changed. Every external file is copied from
its original source and must have the manifest's size and sha256; the side inputs (ao_lado) likewise; the pinned Lean
packages are copied from the folder the v415 preparation used. No kernel build is copied: the zero is the TGL kernel's.
Exit 0 only if every pinned file is in place with the pinned hash and the packages were copied."""
import concurrent.futures as cf
import datetime
import hashlib
import json
import os
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
M14 = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v415\MANIFESTO_DADO_DA_RODADA_v415.json"
M14_SHA = "f55de275d364fbb8d3c149e5c19667d1039f7841552ccec9d214a9dffbdc3017"
RUN = r"C:\t\k416\rodada"
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
UP = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\cache"
OLD = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\TGL_CODE_ONE_REAL_FALSIFIER\release_clean\data"
EXTRA = {"voids/desivast/DESIVAST_BGS_VOLLIM_V2_REVOLVER_NGC.fits": OLD + r"\voids\desivast\DESIVAST_BGS_VOLLIM_V2_REVOLVER_NGC.fits",
         "voids/desivast/DESIVAST_BGS_VOLLIM_V2_REVOLVER_SGC.fits": OLD + r"\voids\desivast\DESIVAST_BGS_VOLLIM_V2_REVOLVER_SGC.fits"}
SIDE = {"results.json": os.path.join(os.path.dirname(NOS), "results.json"),
        "STOKES_A_Prova_do_Contorno.md": os.path.join(NOS, "STOKES_A_Prova_do_Contorno.md"),
        "nivel2_mcmc/12_nivel2_frozen.json": os.path.join(NOS, "nivel2_mcmc", "12_nivel2_frozen.json"),
        "nivel2_mcmc/13_nivel2_resultado.json": os.path.join(NOS, "nivel2_mcmc", "13_nivel2_resultado.json"),
        "um_absoluto_forma_canonica.md": os.path.join(NOS, "um_absoluto_forma_canonica.md")}
PACKAGES = r"C:\t\um_ensaio_kernel_22nov\.lake\packages"
MAN_P = os.path.join(HERE, "MANIFESTO_DADO_DA_RODADA_v416.json")


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(1 << 22), b""):
            h.update(ch)
    return h.hexdigest()


raw = open(M14, "rb").read()
assert hashlib.sha256(raw).hexdigest() == M14_SHA, "the v415 data manifest changed"
man = json.loads(raw)
assert man["pasta"] == r"C:\t\k415\rodada" and man.get("pronto") and man.get("ao_lado")
man["pasta"] = RUN
_seal = json.loads(open(os.path.join(NOS, "um_absoluto_selo.json"), "rb").read())
assert _seal["um_version"] == "v415"
_fc = [r for r in man["ao_lado"] if r["rel"] == "um_absoluto_forma_canonica.md"]
assert len(_fc) == 1 and sha(SIDE["um_absoluto_forma_canonica.md"]) == _seal["sha256"]["um_absoluto_forma_canonica.md"]
_fc[0].update(bytes=os.path.getsize(SIDE["um_absoluto_forma_canonica.md"]), sha256=_seal["sha256"]["um_absoluto_forma_canonica.md"])
man["origem"] = {"manifesto_v415": M14, "sha256": M14_SHA, "mudou_so": ["pasta", "ao_lado: um_absoluto_forma_canonica.md, a da base selada (v415)"]}
new = (json.dumps(man, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
if os.path.exists(MAN_P):
    assert open(MAN_P, "rb").read() == new, "a different v416 data manifest already exists"
else:
    open(MAN_P + ".tmp", "wb").write(new)
    os.replace(MAN_P + ".tmp", MAN_P)
assert not any(os.path.exists(os.path.join(RUN, x)) for x in ("um.py", "um_absoluto.json", "um_absoluto_selo.json", os.path.join("tgl_kernel", ".lake", "build"))), \
    "the v416 run folder already holds a run"
assert shutil.disk_usage("C:\\").free > 150 * 2 ** 30, "less than 150 GiB free"
assert os.path.isdir(PACKAGES), "the packages source is gone"

jobs = [("cache/" + r["rel"], EXTRA.get(r["rel"], os.path.join(UP, *r["rel"].split("/"))), os.path.join(RUN, "cache", *r["rel"].split("/")), r)
        for r in man["arquivos"]]
for r in man["ao_lado"]:
    assert r["rel"] in SIDE, ("a side input without a known source", r["rel"])
    jobs.append((r["rel"], SIDE[r["rel"]], os.path.join(RUN, *r["rel"].split("/")), r))


def copy(job):
    name, src, dst, r = job
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.path.isfile(dst) and os.path.getsize(dst) == r["bytes"] and sha(dst) == r["sha256"]:
        return {"rel": name, "ok": True}
    if os.path.isfile(src) and os.path.getsize(src) == r["bytes"]:
        shutil.copy2(src, dst)
        if sha(dst) == r["sha256"]:
            return {"rel": name, "ok": True}
        os.remove(dst)
    return {"rel": name, "ok": False}


os.makedirs(os.path.join(RUN, "cache"), exist_ok=True)
with cf.ThreadPoolExecutor(6) as ex:
    rows = sorted(ex.map(copy, jobs), key=lambda x: x["rel"])
bad = [x["rel"] for x in rows if not x["ok"]]
pk = subprocess.run(["robocopy", PACKAGES, os.path.join(RUN, "tgl_kernel", ".lake", "packages"), "/E", "/XJ", "/COPY:DAT", "/DCOPY:T",
                     "/MT:16", "/R:1", "/W:2", "/NFL", "/NDL", "/NJH", "/NP"], capture_output=True)
olean = os.path.join(RUN, "tgl_kernel", ".lake", "packages", "mathlib", ".lake", "build", "lib", "lean", "Mathlib.olean")
rec = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "pasta": RUN, "manifesto_sha256": hashlib.sha256(new).hexdigest(),
       "n_pinados": len(jobs), "n_no_lugar_com_o_hash_pinado": sum(x["ok"] for x in rows), "faltando_ou_diferentes": bad,
       "pacotes_rc": pk.returncode, "pacotes_ok": pk.returncode < 8, "mathlib_olean": os.path.isfile(olean) and os.path.getsize(olean) > 64 * 1024,
       "build_do_kernel_copiado": os.path.exists(os.path.join(RUN, "tgl_kernel", ".lake", "build")),
       "selo_na_pasta": os.path.exists(os.path.join(RUN, "um_absoluto_selo.json"))}
rec["pronto"] = not bad and rec["pacotes_ok"] and rec["mathlib_olean"] and not rec["build_do_kernel_copiado"] and not rec["selo_na_pasta"]
p = os.path.join(HERE, "PREPARO_DA_PASTA_v416_%s.json" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S"))
open(p + ".tmp", "w", encoding="utf-8", newline="\n").write(json.dumps(rec, ensure_ascii=False, indent=1))
os.replace(p + ".tmp", p)
print(json.dumps({k: rec[k] for k in ("n_pinados", "n_no_lugar_com_o_hash_pinado", "faltando_ou_diferentes", "pacotes_rc", "pronto")}, ensure_ascii=False))
print(p)
sys.exit(0 if rec["pronto"] else 2)
