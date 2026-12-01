# -*- coding: utf-8 -*-
"""rastrear_entradas_v414_R2.py (R2: cold calculation memory; child Python processes hooked) -- the main path of the candidate, end to end, in a trace folder, recording every file opened
for reading and every network attempt (audit hook). Lean and the GPU worker are doubled; everything else is the program.

Decides: whether every input read on this path is pinned, and whether the path reaches the provisional seal.
Does not decide: anything of Lean, of the GPU, of nature, of the gate or of accreditation. Never writes in Nós or in the run folder.
usage: python -X utf8 rastrear_entradas_v414.py
"""
import copy
import datetime
import glob
import hashlib
import importlib.util
import json
import os
import re
import shutil
import sys
import time
import traceback

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
RUN = r"C:\t\k414c\rodada"
MEMO = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\cache\tlm_memo"
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
T = r"C:\t\k414c\traco_" + STAMP
LINK_FROM = 50 * 1024 * 1024
man = json.load(open(os.path.join(HERE, "CANDIDATO_v414.json"), encoding="utf-8"))
data = json.load(open(os.path.join(HERE, "MANIFESTO_DADO_DA_RODADA_v414.json"), encoding="utf-8"))
sha_b = lambda b: hashlib.sha256(b).hexdigest()

# ---- the trace folder: the candidate, the inputs beside it, its own cache (large files linked, small ones copied), the memo linked
os.makedirs(os.path.join(T, "cache"))
UM = os.path.join(T, "um.py")
shutil.copyfile(man["candidato"], UM)
assert sha_b(open(UM, "rb").read()) == man["sha256"]
for r in data["ao_lado"]:
    dst = os.path.join(T, *r["rel"].split("/"))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(os.path.join(RUN, *r["rel"].split("/")), dst)
for r in data["arquivos"]:
    src = os.path.join(RUN, "cache", *r["rel"].split("/"))
    dst = os.path.join(T, "cache", *r["rel"].split("/"))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if r["bytes"] >= LINK_FROM:
        os.link(src, dst)
    else:
        shutil.copyfile(src, dst)
memo_dst = os.path.join(T, "cache", "tlm_memo")      # R2: cold -- the memo is recomputed by the program itself
HOOK = os.path.join(T, "_gancho")
os.makedirs(HOOK)
with open(os.path.join(HOOK, "sitecustomize.py"), "w", encoding="utf-8") as f:
    f.write("""import json, os, sys
_LOG = open(os.path.join(%r, "filho_%%d.jsonl" %% os.getpid()), "a", encoding="utf-8")
def _h(ev, args):
    try:
        if ev == "open" and args and isinstance(args[0], (str, bytes, os.PathLike)):
            mode = args[1] if len(args) > 1 and isinstance(args[1], str) else ""
            flags = args[2] if len(args) > 2 and isinstance(args[2], int) else 0
            w = any(c in mode for c in "wax+") or flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT)
            _LOG.write(json.dumps(["w" if w else "r", os.path.abspath(os.fsdecode(args[0]))]) + "\\n")
        elif ev in ("urllib.Request", "socket.connect", "socket.getaddrinfo"):
            _LOG.write(json.dumps(["net", str(args[0])[:200]]) + "\\n")
    except Exception:
        pass
sys.addaudithook(_h)
""" % HOOK)
for f in glob.glob(os.path.join(NOS, "fig_*.pdf")) + glob.glob(os.path.join(NOS, "fig_*.png")):
    shutil.copyfile(f, os.path.join(T, os.path.basename(f)))
before = set()
for dp, dn, fn in os.walk(T):
    for f in fn:
        before.add(os.path.normcase(os.path.abspath(os.path.join(dp, f))))
pyroots = tuple(os.path.normcase(os.path.abspath(p)) for p in {sys.prefix, sys.base_prefix, sys.exec_prefix} | set(p for p in sys.path if "site-packages" in p))

# ---- the hook
reads, writes, net, procs = {}, set(), [], []


def hook(ev, args):
    try:
        if ev == "open" and args and isinstance(args[0], (str, bytes, os.PathLike)):
            p = os.fsdecode(args[0])
            mode = args[1] if len(args) > 1 and isinstance(args[1], str) else ""
            flags = args[2] if len(args) > 2 and isinstance(args[2], int) else 0
            ap = os.path.normcase(os.path.abspath(p))
            if any(c in mode for c in "wax+") or flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT):
                writes.add(ap)
            else:
                reads[ap] = reads.get(ap, 0) + 1
        elif ev in ("urllib.Request", "socket.connect", "socket.getaddrinfo", "http.client.connect"):
            net.append([ev, str(args[0] if args else "")[:200]])
        elif ev == "subprocess.Popen":
            procs.append(str(args[1] if len(args) > 1 else args)[:200])
    except Exception:
        pass


# ---- the program, with Lean and the GPU worker doubled
os.environ.update({"TGL_NO_NETWORK": "1", "TGL_VOID_NO_NETWORK": "1", "PYTHONIOENCODING": "utf-8",
                   "PYTHONPATH": HOOK + os.pathsep + os.environ.get("PYTHONPATH", "")})
for k in ("TGL_CACHE_DIR", "TGL_RITE_CHECKPOINT", "TGL_SKIP_SELFTEST", "TGL_KERNEL_PREBUILT"):
    os.environ.pop(k, None)
spec = importlib.util.spec_from_file_location("um_traco", UM)
M = importlib.util.module_from_spec(spec)
sys.modules["um_traco"] = M
spec.loader.exec_module(M)
assert os.path.normcase(M.CACHE) == os.path.normcase(os.path.join(T, "cache")), M.CACHE
sealed = json.load(open(os.path.join(NOS, "um_absoluto.json"), encoding="utf-8"))["core"]
kf = copy.deepcopy(sealed["kernel_formalization"])
log = open(max(glob.glob(r"C:\t\k414c\audit_v414_*.log")), "rb").read().decode("utf-8", "replace")
ax = {}
for name, a in re.findall(r"'([^'\n]+(?:'[^ \n]*)?)' depends on axioms: \[([^\]]*)\]", log):
    ax[name] = [x.strip() for x in a.split(",") if x.strip()]
for name in re.findall(r"'([^'\n]+(?:'[^ \n]*)?)' does not depend on any axioms", log):
    ax[name] = []
kf["axiom_report"] = ax
for k, n in M._LEAN_THEOREM_FLAGS.items():
    if k.startswith("ext_") and "_414_" in k:
        kf[k] = n in ax
fm = {r: sha_b(t.encode("utf-8")) for r, t in M._EMBEDDED_KERNEL_FILES.items()}
kf.update({"formal_files_sha256": fm, "formal_source_hash": M._v414_embedded_formal_hash(M._EMBEDDED_KERNEL_FILES),
           "formal_base_paths_included": M._v414_base_included(fm), "foreign_not_counted": [],
           "embedded_on_disk_before_build": {"all_same": True, "differs": []}})
cov = re.findall(r"TGL_AXIOM_COVERAGE_TOTAL decl=(\d+) thm=(\d+) fora_do_trio=(\d+)", log)[-1]
kf["axiom_coverage_v392"].update({"decl": int(cov[0]), "thm": int(cov[1]), "fora_do_trio": int(cov[2])})
again = lambda k: copy.deepcopy(sealed.get(k) or {})
pq = os.path.join(NOS, "um_absoluto_pilar_quantico.json")


def pillar_finish(*a, **k):
    shutil.copyfile(pq, os.path.join(M.OUT, "um_absoluto_pilar_quantico.json"))
    rec = again("quantum_pillar_v384")
    rec.update({"mode": "COMPUTE", "out_file_sha256": sha_b(open(pq, "rb").read())})
    return rec


M.verify_tgl_kernel_formalization = lambda: copy.deepcopy(kf)
M.verify_witness_rigidity = lambda *a, **k: again("witness_rigidity")
M.verify_negative_probes = lambda *a, **k: again("negative_probes")
M.prove_bench_lean_controls = lambda *a, **k: again("bench_lean_controls")
M.selftest_fail_closed = lambda: "FAIL_CLOSED_SELFTEST_PASSED"
M.quantum_pillar_start_v384 = lambda: {"mode": "TRACE"}
M.quantum_pillar_previous_v385 = lambda *a, **k: {}
M.quantum_pillar_finish_v384 = pillar_finish
M.quantum_pillar_reuse_v386 = lambda *a, **k: again("quantum_pillar_reuse_v386")
M.quantum_pillar_reproducibility_v385 = lambda *a, **k: again("quantum_pillar_reproducibility_v385")
M.input = lambda *a: "1"
sys.argv = [UM]
os.chdir(T)
out_log = open(os.path.join(T, "traco_stdout.txt"), "w", encoding="utf-8")
real_out = sys.stdout
t0, rc, err = time.time(), None, None
sys.addaudithook(hook)
sys.stdout = out_log
try:
    M._unified_main()
    rc = 0
except SystemExit as e:
    rc = e.code
except BaseException:
    err = traceback.format_exc()[-3000:]
finally:
    sys.stdout = real_out
    out_log.close()
secs = round(time.time() - t0)
children = 0
for fn in os.listdir(HOOK):
    if fn.startswith("filho_"):
        children += 1
        with open(os.path.join(HOOK, fn), encoding="utf-8") as fh:
            for ln in fh:
                try:
                    kind, val = json.loads(ln)
                except Exception:
                    continue
                if kind == "net":
                    net.append(["filho", val])
                    continue
                ap = os.path.normcase(os.path.abspath(val))
                if kind == "w":
                    writes.add(ap)
                else:
                    reads[ap] = reads.get(ap, 0) + 1

# ---- classification
Tn = os.path.normcase(os.path.abspath(T))
pinned_cache = {os.path.normcase(os.path.join(T, "cache", *r["rel"].split("/"))) for r in data["arquivos"]}
pinned_side = {os.path.normcase(os.path.join(T, *r["rel"].split("/"))) for r in data["ao_lado"]}
memo = os.path.normcase(memo_dst)
hookdir = os.path.normcase(HOOK)
rows = []
for p, n in sorted(reads.items()):
    if p.startswith(pyroots) or p.startswith(hookdir) or not os.path.isfile(p) or p.endswith((".pyc", ".pyd", ".dll")):
        continue
    created = p not in before and p in writes
    if p.startswith(Tn):
        if created or p not in before:
            continue
        kind = ("pinado_cache" if p in pinned_cache else "pinado_ao_lado" if p in pinned_side else
                "memoria_de_calculo" if p.startswith(memo) else "programa" if p == os.path.normcase(UM) else
                "kernel_materializado" if os.sep + "tgl_kernel" + os.sep in p else
                "figura_copiada" if os.path.basename(p).startswith("fig_") else "NAO_PINADO_NA_PASTA")
        rel = os.path.relpath(p, Tn)
    else:
        kind, rel = "FORA_DA_PASTA", p
    b = open(p, "rb").read()
    rows.append({"tipo": kind, "caminho": rel, "leituras": n, "bytes": len(b), "sha256": sha_b(b)})
fontes = {os.path.normcase(os.path.abspath(f["arquivo"])) for f in M._V392_FONTES.values() if isinstance(f, dict) and f.get("arquivo")}
for r in rows:
    if r["tipo"] == "FORA_DA_PASTA":
        r["tipo"] = "FORA_DA_PASTA_FONTE_PINADA" if r["caminho"] in fontes else "FORA_DA_PASTA_SEM_PINO"
seal_prov = os.path.exists(os.path.join(T, "um_absoluto_selo.provisorio.json"))
rec = {"quando": STAMP, "candidato_sha256": man["sha256"], "pasta": T, "segundos": secs, "rc": rc, "erro": err,
       "chegou_ao_selo_provisorio_ou_exposto": seal_prov or os.path.exists(os.path.join(T, "um_absoluto_selo.json")),
       "tentativas_de_rede": net, "processos": procs[:60], "n_processos": len(procs), "filhos_com_gancho": children,
       "memoria_de_calculo": "fria (recalculada pelo programa)",
       "contagem": {k: sum(1 for r in rows if r["tipo"] == k) for k in sorted({r["tipo"] for r in rows})},
       "entradas": rows, "dublado": ["verificacao Lean", "rigidez", "sondas negativas", "controles Lean da bancada", "autoteste", "pilar na GPU"]}
p = os.path.join(HERE, "RASTRO_ENTRADAS_v414_R2_%s.json" % STAMP)
with open(p + ".tmp", "w", encoding="utf-8", newline="\n") as f:
    json.dump(rec, f, ensure_ascii=False, indent=1)
os.replace(p + ".tmp", p)
print(json.dumps({k: rec[k] for k in ("segundos", "rc", "chegou_ao_selo_provisorio_ou_exposto", "contagem", "n_processos")}, ensure_ascii=False))
print("rede:", net[:10])
print("erro:", (err or "")[-800:])
print(p)
