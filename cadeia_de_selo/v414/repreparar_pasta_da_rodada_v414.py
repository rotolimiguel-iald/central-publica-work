# -*- coding: utf-8 -*-
"""repreparar_pasta_da_rodada_v414.py -- the run folder for a SECOND run of the same candidate.

Why: the first run (3091fd68...) ended with code 0 but its kernel build failed in two modules for lack of virtual memory
in the machine (Windows event 2004 at 15:45; the compiler could not read two files of its own toolchain), so the program,
fail-closed, did not seal. The candidate, the launcher, the checker and the data manifest do not change.

What this does, and nothing else:
  1. keeps the first run's folder WHOLE under another name (a rename; nothing is deleted);
  2. builds the run folder again to match the SAME pinned data manifest, which is NOT rewritten: every external file is
     copied from its original source and must have the manifest's size and sha256 (if a source changed since, the first
     run's copy is used only when it still has the manifest's sha256, and that is reported);
  3. copies the pinned Lean packages from the folder the first preparation used (no kernel build is copied).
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
RUN = r"C:\t\k414c\rodada"
RUN1 = r"C:\t\k414c\rodada_1_3091fd68"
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
MAN_P = os.path.join(HERE, "MANIFESTO_DADO_DA_RODADA_v414.json")
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(1 << 22), b""):
            h.update(ch)
    return h.hexdigest()


def alive(image):
    r = subprocess.run(["tasklist", "/FI", "IMAGENAME eq " + image, "/FO", "CSV", "/NH"], capture_output=True)
    return sum(1 for ln in r.stdout.decode("mbcs", "replace").splitlines() if ln.lower().startswith('"%s"' % image.lower()))


man_sha_before = sha(MAN_P)
man = json.loads(open(MAN_P, "rb").read())
assert man.get("pronto") and man.get("ao_lado") and man["pasta"] == RUN
assert alive("lean.exe") == 0 and alive("lake.exe") == 0, "a Lean compiler or lake is alive"
assert shutil.disk_usage("C:\\").free > 150 * 2 ** 30, "less than 150 GiB free"
assert os.path.isdir(PACKAGES), "the packages source is gone"

# 1. the first run's folder is kept whole, under another name
if os.path.exists(RUN):
    assert not os.path.exists(RUN1), "the name for the first run's folder is taken"
    assert os.path.isfile(os.path.join(RUN, "um_absoluto_selo.json")), "the run folder is not a finished run's folder"
    os.rename(RUN, RUN1)
assert os.path.isdir(RUN1) and not os.path.exists(RUN)

# 2. every pinned file, from its original source, with the manifest's size and sha256
jobs = [("cache/" + r["rel"], EXTRA.get(r["rel"], os.path.join(UP, *r["rel"].split("/"))),
         os.path.join(RUN1, "cache", *r["rel"].split("/")), os.path.join(RUN, "cache", *r["rel"].split("/")), r) for r in man["arquivos"]]
for r in man["ao_lado"]:
    assert r["rel"] in SIDE, ("a side input without a known source", r["rel"])
    jobs.append((r["rel"], SIDE[r["rel"]], None, os.path.join(RUN, *r["rel"].split("/")), r))


def copy(job):
    name, src, alt, dst, r = job
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    used = None
    for label, s in (("origem", src), ("copia da primeira rodada", alt)):
        if s and os.path.isfile(s) and os.path.getsize(s) == r["bytes"]:
            shutil.copy2(s, dst)
            if sha(dst) == r["sha256"]:
                used = label
                break
            os.remove(dst)
    return {"rel": name, "de": used, "ok": used is not None}


os.makedirs(os.path.join(RUN, "cache"))
with cf.ThreadPoolExecutor(6) as ex:
    rows = sorted(ex.map(copy, jobs), key=lambda x: x["rel"])
bad = [x["rel"] for x in rows if not x["ok"]]
alt_used = [x["rel"] for x in rows if x["de"] == "copia da primeira rodada"]

# 3. the pinned Lean packages (the kernel's own build is not copied: the zero is the TGL kernel's)
pk = subprocess.run(["robocopy", PACKAGES, os.path.join(RUN, "tgl_kernel", ".lake", "packages"), "/E", "/XJ", "/COPY:DAT", "/DCOPY:T",
                     "/MT:16", "/R:1", "/W:2", "/NFL", "/NDL", "/NJH", "/NP"], capture_output=True)
olean = os.path.join(RUN, "tgl_kernel", ".lake", "packages", "mathlib", ".lake", "build", "lib", "lean", "Mathlib.olean")
rec = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "pasta": RUN, "pasta_da_primeira_rodada": RUN1,
       "manifesto_sha256": man_sha_before, "manifesto_inalterado": sha(MAN_P) == man_sha_before,
       "n_pinados": len(jobs), "n_no_lugar_com_o_hash_pinado": sum(x["ok"] for x in rows), "faltando_ou_diferentes": bad,
       "vindos_da_copia_da_primeira_rodada": alt_used, "pacotes_rc": pk.returncode, "pacotes_ok": pk.returncode < 8,
       "mathlib_olean": os.path.isfile(olean) and os.path.getsize(olean) > 64 * 1024,
       "build_do_kernel_copiado": os.path.exists(os.path.join(RUN, "tgl_kernel", ".lake", "build")),
       "selo_na_pasta": os.path.exists(os.path.join(RUN, "um_absoluto_selo.json"))}
rec["pronto"] = (not bad and rec["pacotes_ok"] and rec["mathlib_olean"] and rec["manifesto_inalterado"]
                 and not rec["build_do_kernel_copiado"] and not rec["selo_na_pasta"])
p = os.path.join(HERE, "REPREPARO_DA_PASTA_v414_%s.json" % STAMP)
with open(p + ".tmp", "w", encoding="utf-8", newline="\n") as f:
    json.dump(rec, f, ensure_ascii=False, indent=1)
os.replace(p + ".tmp", p)
print(json.dumps({k: rec[k] for k in ("n_pinados", "n_no_lugar_com_o_hash_pinado", "faltando_ou_diferentes",
                                      "vindos_da_copia_da_primeira_rodada", "pacotes_rc", "manifesto_inalterado", "pronto")}, ensure_ascii=False))
print(p)
sys.exit(0 if rec["pronto"] else 2)
