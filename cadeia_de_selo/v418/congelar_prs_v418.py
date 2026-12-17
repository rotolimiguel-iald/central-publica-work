# -*- coding: utf-8 -*-
"""congelar_prs_v418.py -- (gerencia c1) freezes, by bytes, what the open PRs of the_boundary bring to the kernel for the v418.
Works in the chain's OWN clone (C:\\t\\k418\\r, blobless, never the custody's mirror). For each PR: its head (read from the remote now),
its base (main for 1, 4 and 10; the merge base with PR 1 for the stacked ones) and the files its own commits add or change under the
kernel folder (for PR 4 also its Tomita workshop folder and the ACOM mirror; for PR 8 the handoff notebook; for PR 10 the README parts).
Each file is checked out at the PR head, copied to congelado_prs_<stamp>/<pr>/<relative path> and listed in MANIFESTO_PRS.json with
its sha256 and its git blob id recomputed here and compared with the tree's. Nothing is executed: the files are data.
usage: python -B -X utf8 congelar_prs_v418.py"""
import hashlib
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
URL = "https://github.com/rotolimiguel-iald/the_boundary.git"
V = Path(__file__).resolve().parent
R = Path(r"C:\t\k418\r")
STAMP = time.strftime("%Y%m%d_%H%M%S")
UM = "Um (absoluto) — Grande Atrator"
KDIR = UM + "/Lean/tgl_kernel"
PRS = [1, 5, 7, 9, 6, 4, 8, 10]
EMPILHADOS = {5, 6, 7, 8, 9}


def git(*a, check=True, cwd=R):
    # core.autocrlf=false: the bytes of the working tree must be the bytes of the blob (the first run of 16/12 failed its own blob check without it)
    r = subprocess.run(["git", "-c", "core.quotepath=false", "-c", "core.longpaths=true", "-c", "core.autocrlf=false", "-c", "core.eol=lf", *a],
                       cwd=str(cwd), capture_output=True, timeout=3000)
    if check and r.returncode != 0:
        raise RuntimeError("git %s -> %s" % (" ".join(a)[:160], r.stderr.decode("utf-8", "replace")[-400:]))
    return r.stdout.decode("utf-8", "replace")


if not (R / ".git").is_dir():
    R.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "clone", "--filter=blob:none", "--no-checkout", URL, str(R)], check=True, timeout=3000)
git("config", "core.longpaths", "true")
git("fetch", "--filter=blob:none", "origin", "+refs/heads/main:refs/c1/main", *["+refs/pull/%d/head:refs/c1/pr%d" % (n, n) for n in PRS])
head = {n: git("rev-parse", "refs/c1/pr%d" % n).strip() for n in PRS}
main = git("rev-parse", "refs/c1/main").strip()
print("main %s | %s" % (main[:8], " ".join("pr%d=%s" % (n, head[n][:8]) for n in PRS)), flush=True)


def arvore(ref, pasta):
    out = {}
    for l in git("ls-tree", "-r", ref, "--", pasta).splitlines():
        meta, p = l.split("\t", 1)
        out[p] = meta.split()[2]
    return out


man = {"schema": "iald.cadeia.congelado_prs/v1", "quando": time.strftime("%Y-%m-%dT%H:%M:%S"), "por": "claude-c1", "repo": URL, "main": main,
       "estatuto": "instantaneo; os ramos seguem vivos; nada foi executado", "prs": {}}
DEST = V / ("congelado_prs_" + STAMP)
W = R.parent / "w"
total = 0
for n in PRS:
    h = head[n]
    base = git("merge-base", "refs/c1/pr1", h).strip() if n in EMPILHADOS else git("merge-base", main, h).strip()
    nomes = git("diff", "--name-status", "--no-renames", base, h).splitlines()
    proprios = []
    for l in nomes:
        st, p = l.split("\t", 1)
        if st.startswith("D"):
            continue
        kernel = p.startswith(KDIR + "/") and p.endswith(".lean")
        outro = ((n == 4 and (("/tomita_oficina/TGLExt/" in p and p.endswith(".lean")) or p.endswith("/ACOM/Acom_v17_mirror.py")))
                 or (n == 8 and p.endswith(".md")) or (n == 10 and (p.endswith(".md") or p.endswith(".json")))
                 or ("/pre_producao_v418/" in p and p.endswith(".md") and "/oficina_local/" not in p))
        if kernel or outro:
            proprios.append((st, p, kernel))
    blobs = {}
    for pasta in sorted({p.split("/", 1)[0] for _s, p, _k in proprios}):
        blobs.update(arvore(h, pasta))
    wt = W / ("pr%d" % n)
    if wt.exists():
        shutil.rmtree(wt, ignore_errors=True)
    wt.mkdir(parents=True)
    caminhos = [p for _s, p, _k in proprios]
    for i in range(0, len(caminhos), 60):
        git("--work-tree=" + str(wt), "checkout", h, "--", *caminhos[i:i + 60])
    itens = []
    for st, p, kernel in proprios:
        b = (wt / p).read_bytes()
        blob = hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()
        if kernel:
            rel = p[len(KDIR) + 1:]
        elif "/tomita_oficina/TGLExt/" in p:
            rel = "tomita_oficina/TGLExt/" + p.split("/tomita_oficina/TGLExt/", 1)[1]
        else:
            rel = "outros/" + p.rsplit("/", 1)[-1]
        alvo = DEST / ("pr%d" % n) / rel
        alvo.parent.mkdir(parents=True, exist_ok=True)
        alvo.write_bytes(b)
        itens.append({"status": st, "path": p, "rel": rel, "kernel": kernel, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest(),
                      "git_blob": blob, "blob_confere": blob == blobs.get(p)})
    assert all(i["blob_confere"] for i in itens), [i["path"] for i in itens if not i["blob_confere"]][:5]
    nk = [i for i in itens if i["kernel"]]
    sub = {}
    for i in nk:
        partes = i["rel"].split("/")
        chave = "/".join(partes[:2]) if len(partes) > 2 else partes[0]
        sub[chave] = sub.get(chave, 0) + 1
    man["prs"][str(n)] = {"head": h, "base": base, "commits_proprios": len(git("rev-list", "%s..%s" % (base, h)).split()), "arquivos": itens}
    total += len(itens)
    print("pr%-2d head %s base %s | arquivos proprios guardados: %d | Lean no kernel: %d (A %d, M %d) | por pasta: %s" % (
        n, h[:8], base[:8], len(itens), len(nk), sum(1 for i in nk if i["status"].startswith("A")), sum(1 for i in nk if i["status"].startswith("M")),
        dict(sorted(sub.items(), key=lambda kv: -kv[1])[:20])), flush=True)
mp = DEST / "MANIFESTO_PRS.json"
mp.write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
print("congelado em %s | %d arquivos | manifesto sha16 %s" % (DEST, total, hashlib.sha256(mp.read_bytes()).hexdigest()[:16]))
