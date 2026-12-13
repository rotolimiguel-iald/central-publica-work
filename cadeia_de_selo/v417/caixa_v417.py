# -*- coding: utf-8 -*-
"""caixa_v417.py -- the v417 sandbox kernel (C:\\t\\k417\\final): the v416 kernel exactly as the sealed v416 embeds it, built, plus
the files of PEDRAS_v417.json (the third-party library closure and the house modules, in their kernel form), then `lake build` and the
audit (`lake env lean TGL/Audit.lean`, the same command the rite uses).

usage:
  python -X utf8 caixa_v417.py copiar      -- copy the built v416 kernel of the sealed v416 run (sources + .lake) and check it is
                                              the embedded v416 kernel; never twice
  python -X utf8 caixa_v417.py construir [threads]
                                           -- make the sandbox mirror exactly what will be embedded (the v416 files untouched, the
                                              files of PEDRAS_v417.json placed by sha256, anything else under TGL/ and TGLExt/ removed),
                                              write TGLExt.lean = the v416 root + one import per house module, build, run the audit,
                                              and write the receipts RECIBO_KERNEL_CANDIDATO_v417_*.json and
                                              RECIBO_AUDIT_CANDIDATO_v417_*.json in kernel\\
Nothing is written in Nos or in the v416 folders. The sealed v416 run's folder is only read."""
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC_K = r"C:\t\k416\rodada\tgl_kernel"
SB = r"C:\t\k417\final"
LAKE = os.path.expanduser(r"~\.elan\bin\lake.EXE")
NOS_CORE = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um_absoluto.json"   # the sealed v416 core: the hash and the counts are read, never typed
RUN_CORE = r"C:\t\k416\rodada\um_absoluto.json"                              # the core of the sealed v416 run
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
THIRD = "TGLExt.CLRSLean"
sha = lambda b: hashlib.sha256(b).hexdigest()
rd = lambda p: open(p, "rb").read()
_NOS = json.loads(rd(NOS_CORE))["core"]["kernel_formalization"]
BASE_FORMAL = _NOS["formal_source_hash"]


def formal_hash(m):
    h = hashlib.sha256()
    for r in sorted(m):
        h.update(r.encode("utf-8"))
        h.update(m[r].encode("utf-8"))
    return h.hexdigest()


def base_map():
    kf = json.loads(rd(RUN_CORE))["core"]["kernel_formalization"]
    m = kf["formal_files_sha256"]
    assert len(m) == len(_NOS["formal_files_sha256"]) and m == _NOS["formal_files_sha256"] and formal_hash(m) == BASE_FORMAL == kf["formal_source_hash"]
    return m


def disk_map(root, rels):
    out = {}
    for r in rels:
        p = os.path.join(root, *r.split("/"))
        out[r] = sha(rd(p)) if os.path.isfile(p) else None
    return out


def copiar():
    assert not os.path.exists(SB), "the sandbox already exists; nothing is copied twice"
    m = base_map()
    assert disk_map(SRC_K, m) == m, "the sealed run's kernel sources are not the embedded v416 kernel"
    t0 = time.time()
    r = subprocess.run(["robocopy", SRC_K, SB, "/E", "/XJ", "/COPY:DAT", "/DCOPY:T", "/MT:16", "/R:1", "/W:2", "/NFL", "/NDL", "/NJH", "/NP"],
                       capture_output=True)
    assert r.returncode < 8, ("robocopy", r.returncode, r.stdout[-800:])
    got = disk_map(SB, m)
    assert got == m, "the copy differs"
    print(json.dumps({"copiado": SB, "segundos": round(time.time() - t0), "robocopy_rc": r.returncode, "fontes_v416": len(m),
                      "hash_formal": formal_hash(got)}, ensure_ascii=False))


def construir(threads):
    PP = os.path.join(HERE, "PEDRAS_v417.json")
    P = json.loads(rd(PP))
    names = [s["modulo"] for s in P["pedras"]]
    assert len(set(names)) == len(names) and all(re.fullmatch(r"[A-Z][A-Za-z0-9_]+", n) for n in names)
    novos = [(t["rel"], t["fonte_limpa"], t["sha256_limpa"]) for t in P["terceiros"]] + [(s["rel"], s["fonte_limpa"], s["sha256_limpa"]) for s in P["pedras"]]
    assert len({r for r, _, _ in novos}) == len(novos)
    m0 = base_map()
    assert not any(r in m0 for r, _, _ in novos), "a v417 file has the path of a v416 kernel file"
    # the v416 files other than the root must be untouched
    now = disk_map(SB, m0)
    changed = sorted(r for r in m0 if r != "TGLExt.lean" and now[r] != m0[r])
    assert not changed, ("v416 kernel files changed in the sandbox", changed[:5])
    # the sandbox mirrors exactly what will be embedded: any other .lean under TGL/ and TGLExt/ is removed
    keep = set(m0) | {r for r, _, _ in novos}
    removidos = []
    for top in ("TGL", "TGLExt"):
        for dp, ds, fs in os.walk(os.path.join(SB, top)):
            for f in fs:
                if f.endswith(".lean"):
                    rel = os.path.relpath(os.path.join(dp, f), SB).replace(os.sep, "/")
                    if rel not in keep:
                        os.remove(os.path.join(dp, f))
                        removidos.append(rel)
    rows = []
    for rel, src, pin in novos:
        b = rd(src)
        assert sha(b) == pin, ("a kernel form changed after it was pinned", rel)
        dst = os.path.join(SB, *rel.split("/"))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if not (os.path.isfile(dst) and sha(rd(dst)) == pin):       # an unchanged file keeps its date: lake does not rebuild it
            with open(dst, "wb") as f:
                f.write(b)
        rows.append({"rel": rel, "sha256": pin})
    # the root: the v416 root (read from the sealed run's source tree) plus one import per house module, in order
    root0 = rd(os.path.join(SRC_K, "TGLExt.lean")).decode("utf-8")
    assert sha(root0.encode("utf-8")) == m0["TGLExt.lean"]
    nl = "\r\n" if "\r\n" in root0 else "\n"
    root = (root0.rstrip("\r\n") + nl + nl.join("import TGLExt." + n for n in names) + nl).encode("utf-8")
    rp = os.path.join(SB, "TGLExt.lean")
    if rd(rp) != root:
        with open(rp, "wb") as f:
            f.write(root)
    emb = dict(m0)
    emb["TGLExt.lean"] = sha(root)
    for rel, _, pin in novos:
        emb[rel] = pin
    assert disk_map(SB, emb) == emb
    formal = formal_hash(emb)
    env = dict(os.environ, LEAN_NUM_THREADS=str(threads))
    os.makedirs(os.path.join(HERE, "kernel"), exist_ok=True)
    blog = os.path.join(HERE, "kernel", "build_v417_%s.log" % STAMP)
    t0 = time.time()
    with open(blog, "wb") as fh:
        b = subprocess.run([LAKE, "build"], cwd=SB, env=env, stdout=fh, stderr=subprocess.STDOUT)
    tb = round(time.time() - t0)
    bout = rd(blog)
    print("build rc", b.returncode, tb, "s", flush=True)
    bk = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "caixa": SB, "rc": b.returncode, "segundos": tb,
          "lean_num_threads": threads, "log": blog, "log_sha256": sha(bout), "hash_formal_previsto": formal,
          "entradas_do_hash": len(emb), "pedras": [{"modulo": s["modulo"], "sha256": s["sha256_limpa"]} for s in P["pedras"]],
          "n_terceiros": len(P["terceiros"]), "arquivos_novos": rows, "removidos_da_caixa": removidos,
          "raiz_sha256": emb["TGLExt.lean"], "pedras_v417_sha256": sha(rd(PP))}
    bk["falhas"] = re.findall(r"(?m)^- (TGLExt\.[\w.]+)\r?$", bout.decode("utf-8", "replace"))
    p = os.path.join(HERE, "kernel", "RECIBO_KERNEL_CANDIDATO_v417_%s.json" % STAMP)
    open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(bk, ensure_ascii=False, indent=1))
    if b.returncode != 0:
        print("BUILD FALHOU", bk["falhas"][:10], p)
        return 2
    alog = os.path.join(HERE, "kernel", "audit_v417_%s.log" % STAMP)
    t0 = time.time()
    with open(alog, "wb") as fh:
        a = subprocess.run([LAKE, "env", "lean", "TGL/Audit.lean"], cwd=SB, env=env, stdout=fh, stderr=subprocess.STDOUT)
    ta = round(time.time() - t0)
    out = rd(alog).decode("utf-8", "replace")
    # as the program reads them: one row per declaration, split by tabs (a name may carry any other character)
    src = dict(ln.split("\t")[1:3] for ln in out.splitlines() if ln.startswith("TGL_DECL_SOURCE\t") and len(ln.split("\t")) == 3)
    n_src_linhas = len(re.findall(r"(?m)^TGL_DECL_SOURCE\t", out))
    # names may carry primes (foo'): the name runs, non-greedy, up to the quote that opens the verb, never up to the first quote
    axl = dict(re.findall(r"(?m)^'(.+?)' depends on axioms: \[([^\]]*)\]\r?$", out))
    noax = set(re.findall(r"(?m)^'(.+?)' does not depend on any axioms\r?$", out))
    cov = re.search(r"TGL_AXIOM_COVERAGE_TOTAL decl=(\d+) thm=(\d+) fora_do_trio=(\d+)", out)
    base_report = set(json.loads(rd(RUN_CORE))["core"]["kernel_formalization"].get("axiom_report") or {})
    assert len(base_report) == len(_NOS.get("axiom_report") or {}), "the base report is not the sealed v416 one"
    novas = sorted(set(src) - base_report)
    perdidas = sorted(base_report - set(src))
    trio = {"propext", "Classical.choice", "Quot.sound"}
    fora = sorted(n for n in novas if n in axl and not {x.strip() for x in axl[n].split(",") if x.strip()} <= trio)
    # fail-closed: a new declaration the reader did not classify (neither line form) is listed, never counted as clean
    nao_lidas = sorted(n for n in novas if n not in axl and n not in noax)
    de_terceiros = [n for n in novas if src[n] == THIRD or src[n].startswith(THIRD + ".")]
    ad = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "rc": a.returncode, "segundos": ta, "log": alog, "log_sha256": sha(rd(alog)),
          "cobertura": {"decl": int(cov.group(1)), "thm": int(cov.group(2)), "fora_do_trio": int(cov.group(3))} if cov else None,
          "relatorio_v416": len(base_report), "novas": len(novas), "novas_de_terceiros": len(de_terceiros), "novas_da_casa": len(novas) - len(de_terceiros),
          "perdidas": len(perdidas), "perdidas_nomes": perdidas[:50], "fora_do_trio": fora, "nao_lidas": nao_lidas, "n_sem_axioma": len(noax & set(novas)),
          "linhas_de_fonte": n_src_linhas, "nomes_com_espaco": n_src_linhas - len(src),
          "novas_por_modulo": {}, "sorryAx_no_log": out.count("sorryAx")}
    for n in novas:
        if n not in de_terceiros[:0] and not (src[n] == THIRD or src[n].startswith(THIRD + ".")):
            ad["novas_por_modulo"][src[n]] = ad["novas_por_modulo"].get(src[n], 0) + 1
    p2 = os.path.join(HERE, "kernel", "RECIBO_AUDIT_CANDIDATO_v417_%s.json" % STAMP)
    open(p2, "w", encoding="utf-8", newline="\n").write(json.dumps(ad, ensure_ascii=False, indent=1))
    print(json.dumps({"build": [b.returncode, tb], "audit": [a.returncode, ta], "cobertura": ad["cobertura"], "novas": ad["novas"],
                      "novas_de_terceiros": ad["novas_de_terceiros"], "perdidas": len(perdidas), "fora_do_trio": fora[:5], "nao_lidas": nao_lidas[:5],
                      "hash_formal_previsto": formal, "entradas_do_hash": len(emb), "recibos": [p, p2]}, ensure_ascii=False, indent=1))
    return 0 if (a.returncode == 0 and cov and not perdidas and not fora and not nao_lidas and ad["sorryAx_no_log"] == 0) else 2


if __name__ == "__main__":
    if sys.argv[1:2] == ["copiar"]:
        copiar()
    elif sys.argv[1:2] == ["construir"]:
        sys.exit(construir(int(sys.argv[2]) if len(sys.argv) > 2 else 6))
    else:
        raise SystemExit(__doc__)
