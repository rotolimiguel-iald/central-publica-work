# -*- coding: utf-8 -*-
"""caixa_v416.py -- the v416 sandbox kernel (C:\\t\\k415\\final): the v415 kernel exactly as the v415 candidate embeds it, built,
plus the clean v416 stones, then `lake build` and the audit (`lake env lean TGL/Audit.lean`, the same command the rite uses).

usage:
  python -X utf8 caixa_v416.py copiar      -- copy the built v415 kernel of the sealed v415 run (sources + .lake) and check it is
                                              the embedded v415 kernel (formal hash 4fcafc8f..., 1949 files); never twice
  python -X utf8 caixa_v416.py construir   -- place the stones listed in PEDRAS_v416.json (clean form, pinned by sha256), write
                                              TGLExt.lean = the v415 root + one import per stone, build with LEAN_NUM_THREADS
                                              (default 6), run the audit, and write the receipts RECIBO_KERNEL_CANDIDATO_v416_*.json
                                              and RECIBO_AUDIT_CANDIDATO_v416_*.json in kernel\\
Nothing is written in Nós or in the v415 folders. The first v415 run's folder is only read."""
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC_K = r"C:\t\k415\rodada\tgl_kernel"
SB = r"C:\t\k416\final"
LAKE = os.path.expanduser(r"~\.elan\bin\lake.EXE")
NOS_CORE = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um_absoluto.json"   # the sealed v415 core: the hash and the counts are read, never typed
RUN1_CORE = r"C:\t\k415\rodada\um_absoluto.json"
RUN2_CORE = r"C:\t\k415\rodada\um_absoluto.json"     # the sealed v415 run
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
sha = lambda b: hashlib.sha256(b).hexdigest()
rd = lambda p: open(p, "rb").read()
_NOS = json.loads(rd(NOS_CORE))["core"]["kernel_formalization"]
V415_FORMAL = _NOS["formal_source_hash"]


def formal_hash(m):
    h = hashlib.sha256()
    for r in sorted(m):
        h.update(r.encode("utf-8"))
        h.update(m[r].encode("utf-8"))
    return h.hexdigest()


def v415_map():
    kf = json.loads(rd(RUN1_CORE))["core"]["kernel_formalization"]
    m = kf["formal_files_sha256"]
    assert len(m) == len(_NOS["formal_files_sha256"]) and m == _NOS["formal_files_sha256"] and formal_hash(m) == V415_FORMAL == kf["formal_source_hash"]
    return m


def disk_map(root, rels):
    out = {}
    for r in rels:
        p = os.path.join(root, *r.split("/"))
        out[r] = sha(rd(p)) if os.path.isfile(p) else None
    return out


def alive(image):
    r = subprocess.run(["tasklist", "/FI", "IMAGENAME eq " + image, "/FO", "CSV", "/NH"], capture_output=True)
    return sum(1 for ln in r.stdout.decode("mbcs", "replace").splitlines() if ln.lower().startswith('"%s"' % image.lower()))


def copiar():
    assert not os.path.exists(SB), "the sandbox already exists; nothing is copied twice"
    m = v415_map()
    assert disk_map(SRC_K, m) == m, "the first run's kernel sources are not the embedded v415 kernel"
    t0 = time.time()
    r = subprocess.run(["robocopy", SRC_K, SB, "/E", "/XJ", "/COPY:DAT", "/DCOPY:T", "/MT:16", "/R:1", "/W:2", "/NFL", "/NDL", "/NJH", "/NP"],
                       capture_output=True)
    assert r.returncode < 8, ("robocopy", r.returncode, r.stdout[-800:])
    got = disk_map(SB, m)
    assert got == m, "the copy differs"
    print(json.dumps({"copiado": SB, "segundos": round(time.time() - t0), "robocopy_rc": r.returncode, "fontes_v415": len(m),
                      "hash_formal": formal_hash(got)}, ensure_ascii=False))


def construir(threads):
    P = json.loads(rd(os.path.join(HERE, "PEDRAS_v416.json")))
    names = [s["modulo"] for s in P["pedras"]]
    assert len(set(names)) == len(names) and all(re.fullmatch(r"[A-Z][A-Za-z0-9_]+", n) for n in names)
    m414 = v415_map()
    assert not any(("TGLExt/%s.lean" % n) in m414 for n in names), "a v416 stone has the name of a v415 kernel file"
    # the v415 files other than the root must be untouched
    now = disk_map(SB, m414)
    changed = sorted(r for r in m414 if r != "TGLExt.lean" and now[r] != m414[r])
    assert not changed, ("v415 kernel files changed in the sandbox", changed[:5])
    # remove any earlier v416 stone that is not in the list (the sandbox mirrors exactly what will be embedded)
    ext = os.path.join(SB, "TGLExt")
    keep = {r.split("/", 1)[1] for r in m414 if r.startswith("TGLExt/") and r.count("/") == 1} | {n + ".lean" for n in names}
    for f in os.listdir(ext):
        if f.endswith(".lean") and f not in keep:
            os.remove(os.path.join(ext, f))
    rows = []
    for s in P["pedras"]:
        b = rd(s["fonte_limpa"])
        assert sha(b) == s["sha256_limpa"], ("the clean stone changed after it was pinned", s["modulo"])
        open(os.path.join(ext, s["modulo"] + ".lean"), "wb").write(b)
        rows.append({"modulo": s["modulo"], "sha256": sha(b)})
    # the root: the v415 root (from the run's own map, read from the source tree) plus one import per new stone, in order
    root414 = rd(os.path.join(SRC_K, "TGLExt.lean")).decode("utf-8")
    assert sha(root414.encode("utf-8")) == m414["TGLExt.lean"]
    nl = "\r\n" if "\r\n" in root414 else "\n"
    root = root414.rstrip("\r\n") + nl + nl.join("import TGLExt." + n for n in names) + nl
    open(os.path.join(SB, "TGLExt.lean"), "wb").write(root.encode("utf-8"))
    emb = dict(m414)
    emb["TGLExt.lean"] = sha(root.encode("utf-8"))
    for s in P["pedras"]:
        emb["TGLExt/%s.lean" % s["modulo"]] = s["sha256_limpa"]
    assert disk_map(SB, emb) == emb
    formal = formal_hash(emb)
    env = dict(os.environ, LEAN_NUM_THREADS=str(threads))
    os.makedirs(os.path.join(HERE, "kernel"), exist_ok=True)
    blog = os.path.join(HERE, "kernel", "build_v416_%s.log" % STAMP)
    t0 = time.time()
    b = subprocess.run([LAKE, "build"], cwd=SB, env=env, capture_output=True)
    open(blog, "wb").write(b.stdout + b.stderr)
    tb = round(time.time() - t0)
    print("build rc", b.returncode, tb, "s", flush=True)
    bk = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "caixa": SB, "rc": b.returncode, "segundos": tb,
          "lean_num_threads": threads, "log": blog, "log_sha256": sha(rd(blog)), "hash_formal_previsto": formal,
          "entradas_do_hash": len(emb), "pedras": rows, "raiz_sha256": emb["TGLExt.lean"], "pedras_v416_sha256": sha(rd(os.path.join(HERE, "PEDRAS_v416.json")))}
    cov = re.findall(rb"TGL_AXIOM_COVERAGE_TOTAL decl=(\d+) thm=(\d+) fora_do_trio=(\d+)", b.stdout)
    bk["cobertura_no_build"] = [list(map(int, c)) for c in cov]
    bk["falhas"] = re.findall(r"(?m)^- (TGLExt\.[\w.]+)\r?$", (b.stdout + b.stderr).decode("utf-8", "replace"))
    p = os.path.join(HERE, "kernel", "RECIBO_KERNEL_CANDIDATO_v416_%s.json" % STAMP)
    open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(bk, ensure_ascii=False, indent=1))
    if b.returncode != 0:
        print("BUILD FALHOU", bk["falhas"][:10], p)
        return 2
    alog = os.path.join(HERE, "kernel", "audit_v416_%s.log" % STAMP)
    t0 = time.time()
    a = subprocess.run([LAKE, "env", "lean", "TGL/Audit.lean"], cwd=SB, env=env, capture_output=True)
    open(alog, "wb").write(a.stdout + a.stderr)
    ta = round(time.time() - t0)
    out = a.stdout.decode("utf-8", "replace")
    src = dict(re.findall(r"(?m)^TGL_DECL_SOURCE\t(\S+)\t(\S+)\r?$", out))
    # names may carry primes (foo'): the name runs, non-greedy, up to the quote that opens the verb, never up to the first quote
    axl = dict(re.findall(r"(?m)^'(.+?)' depends on axioms: \[([^\]]*)\]\r?$", out))
    noax = set(re.findall(r"(?m)^'(.+?)' does not depend on any axioms\r?$", out))
    cov = re.search(r"TGL_AXIOM_COVERAGE_TOTAL decl=(\d+) thm=(\d+) fora_do_trio=(\d+)", out)
    # the base set is the v415 run that sealed (TUDO_BATE 48/48 on 24/11): its axiom report has every v415 declaration
    core14 = json.loads(rd(RUN2_CORE))["core"]
    base_report = set(core14["kernel_formalization"].get("axiom_report") or {})
    assert len(base_report) == len(_NOS.get("axiom_report") or {}) and core14["kernel_formalization"].get("formal_source_hash") == V415_FORMAL, "the v415 base report is not the sealed v415 one"
    novas = sorted(set(src) - base_report)
    perdidas = sorted(base_report - set(src))
    trio = {"propext", "Classical.choice", "Quot.sound"}
    fora = sorted(n for n in novas if n in axl and not {x.strip() for x in axl[n].split(",") if x.strip()} <= trio)
    # fail-closed: a new declaration the reader did not classify (neither line form) is listed, never counted as clean
    nao_lidas = sorted(n for n in novas if n not in axl and n not in noax)
    ad = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "rc": a.returncode, "segundos": ta, "log": alog, "log_sha256": sha(rd(alog)),
          "cobertura": {"decl": int(cov.group(1)), "thm": int(cov.group(2)), "fora_do_trio": int(cov.group(3))} if cov else None,
          "relatorio_v415": len(base_report), "novas": len(novas), "perdidas": len(perdidas), "perdidas_nomes": perdidas[:50], "fora_do_trio": fora,
          "nao_lidas": nao_lidas, "n_sem_axioma": len(noax & set(novas)),
          "novas_por_modulo": {}, "sorryAx_no_log": out.count("sorryAx")}
    for n in novas:
        ad["novas_por_modulo"][src[n]] = ad["novas_por_modulo"].get(src[n], 0) + 1
    p2 = os.path.join(HERE, "kernel", "RECIBO_AUDIT_CANDIDATO_v416_%s.json" % STAMP)
    open(p2, "w", encoding="utf-8", newline="\n").write(json.dumps(ad, ensure_ascii=False, indent=1))
    print(json.dumps({"build": [b.returncode, tb], "audit": [a.returncode, ta], "cobertura": ad["cobertura"], "novas": ad["novas"],
                      "perdidas": len(perdidas), "fora_do_trio": fora[:5], "hash_formal_previsto": formal, "entradas_do_hash": len(emb),
                      "recibos": [p, p2]}, ensure_ascii=False, indent=1))
    return 0 if (a.returncode == 0 and cov and not perdidas and not fora and ad["sorryAx_no_log"] == 0) else 2


if __name__ == "__main__":
    if sys.argv[1:2] == ["copiar"]:
        copiar()
    elif sys.argv[1:2] == ["construir"]:
        sys.exit(construir(int(sys.argv[2]) if len(sys.argv) > 2 else 6))
    else:
        raise SystemExit(__doc__)
