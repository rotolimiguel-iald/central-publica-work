# -*- coding: utf-8 -*-
"""congelar_prs_v419.py -- (gerencia c1) freezes, by bytes, what the open PRs of the_boundary bring for the v419 (molde: v418\\congelar_prs_v418.py).
Works in the chain's OWN clone (C:\\t\\k419\\r, blobless, never the custody's mirror). For each PR: its head (read from the remote now),
its base (main for 1, 4 and 10; the merge base with PR 1 for the stacked ones) and the files its own commits add or change under the
kernel folder, plus: PR 4 the ACOM mirror and its Tomita workshop; PR 8 and PR 10 the .md/.json; every PR the files under pre_producao_v41x/
(the packages are taken whole: they are data). Each file is checked out at the PR head, copied to congelado_prs_<stamp>/<pr>/<relative path>
and listed in MANIFESTO_PRS.json with its sha256 and its git blob id recomputed here and compared with the tree's. Nothing is executed.
The heads the handoff of 20/12 declares are compared with the remote and the difference, if any, is printed (the frozen head is the remote's).
usage: python -B -X utf8 congelar_prs_v419.py"""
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
R = Path(r"C:\t\k419\r")
STAMP = time.strftime("%Y%m%d_%H%M%S")
UM = "Um (absoluto) — Grande Atrator"
KDIR = UM + "/Lean/tgl_kernel"
PRS = [1, 11, 12, 6, 9, 7, 4, 10, 8, 14]
EMPILHADOS = {6, 7, 8, 9, 11, 12}
# (20/12, night) the operator: «avançamos bastante no PR ... pull/14 e também com os avanços do kimi ... Vamos absorver e incorporar tudo»;
# PR 11 carries the Kimi and Qwen rounds of 20-21/12 (head read on the remote at 21:3x), PR 14 the spectral triple of the pair (on main).
# PR 14's own workflow file is not a kernel file, so it is never taken (its body asks to drop it before merging).
# (20/12, 22h28) third freeze: PR 11 moved to 290bae25 at 21:42 (EscritaDoLeitorNaFita: the loop as a polynomial machine and deciding <->
# writing the reader); the second freeze (212630) had 70ef7f94.
DECLARADO = {"main": "d3ef1fef", 1: "adb5c580", 11: "290bae25", 12: "519e2d0f", 6: "6751fc86", 9: "8f741e67", 7: "6204dc11", 4: "01af3bcd",
             10: "52a129cc", 8: "59ee02b8", 14: "45d74bc2"}


def git(*a, check=True, cwd=R):
    for tentativa in range(4):   # the lazy blob fetch of a blobless clone can fail in transit (17/12: «Empty reply from server»): retry only that
        r = subprocess.run(["git", "-c", "core.quotepath=false", "-c", "core.longpaths=true", "-c", "core.autocrlf=false", "-c", "core.eol=lf", *a],
                           cwd=str(cwd), capture_output=True, timeout=3000)
        err = r.stderr.decode("utf-8", "replace")
        if r.returncode == 0 or not any(k in err for k in ("Empty reply", "unable to access", "could not fetch")):
            break
        print("  (git em transito falhou; tentativa %d de 4)" % (tentativa + 1), flush=True)
        time.sleep(10 * (tentativa + 1))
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
difere = {str(k): {"declarado": v, "remoto": (main if k == "main" else head[k])[:8]} for k, v in DECLARADO.items()
          if not (main if k == "main" else head[k]).startswith(v)}
print("cabecas diferentes das do handoff:", difere or "nenhuma", flush=True)


def arvore(ref, pasta):
    out = {}
    for l in git("ls-tree", "-r", ref, "--", pasta).splitlines():
        meta, p = l.split("\t", 1)
        out[p] = meta.split()[2]
    return out


def classe(n, p):
    if p.startswith(KDIR + "/") and p.endswith(".lean"):
        return "kernel"
    if n == 4 and (("/tomita_oficina/TGLExt/" in p and p.endswith(".lean")) or p.endswith("/ACOM/Acom_v17_mirror.py")):
        return "outro"
    if (n == 8 and p.endswith(".md")) or (n == 10 and (p.endswith(".md") or p.endswith(".json"))):
        return "outro"
    if "/pre_producao_v41" in "/" + p:
        return "pre_producao"
    return None


man = {"schema": "iald.cadeia.congelado_prs/v1", "quando": time.strftime("%Y-%m-%dT%H:%M:%S"), "por": "claude-c1", "repo": URL, "main": main,
       "cabecas_diferentes_do_handoff": difere, "estatuto": "instantaneo; os ramos seguem vivos; nada foi executado", "prs": {}}
DEST = V / ("congelado_prs_" + STAMP)
W = R.parent / "w"
total = 0
for n in PRS:
    h = head[n]
    base = git("merge-base", "refs/c1/pr1", h).strip() if n in EMPILHADOS else git("merge-base", main, h).strip()
    proprios = []
    for l in git("diff", "--name-status", "--no-renames", base, h).splitlines():
        st, p = l.split("\t", 1)
        if st.startswith("D"):
            continue
        c = classe(n, p)
        if c:
            proprios.append((st, p, c))
    blobs = {}
    for pasta in sorted({p.split("/", 1)[0] for _s, p, _c in proprios}):
        blobs.update(arvore(h, pasta))
    wt = W / ("pr%d" % n)
    if wt.exists():
        shutil.rmtree(wt, ignore_errors=True)
    wt.mkdir(parents=True)
    caminhos = [p for _s, p, _c in proprios]
    for i in range(0, len(caminhos), 60):
        git("--work-tree=" + str(wt), "checkout", h, "--", *caminhos[i:i + 60])
    itens = []
    for st, p, c in proprios:
        b = (wt / p).read_bytes()
        blob = hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()
        if c == "kernel":
            rel = p[len(KDIR) + 1:]
        elif "/tomita_oficina/TGLExt/" in p:
            rel = "tomita_oficina/TGLExt/" + p.split("/tomita_oficina/TGLExt/", 1)[1]
        elif c == "pre_producao":
            rel = "pre_producao/pre_producao_v41" + ("/" + p).split("/pre_producao_v41", 1)[1]
        else:
            rel = "outros/" + p.rsplit("/", 1)[-1]
        alvo = DEST / ("pr%d" % n) / rel
        alvo.parent.mkdir(parents=True, exist_ok=True)
        alvo.write_bytes(b)
        itens.append({"status": st, "path": p, "rel": rel, "classe": c, "kernel": c == "kernel", "bytes": len(b),
                      "sha256": hashlib.sha256(b).hexdigest(), "git_blob": blob, "blob_confere": blob == blobs.get(p)})
    assert all(i["blob_confere"] for i in itens), [i["path"] for i in itens if not i["blob_confere"]][:5]
    nk = [i for i in itens if i["kernel"]]
    sub = {}
    for i in nk:
        partes = i["rel"].split("/")
        chave = "/".join(partes[:2]) if len(partes) > 2 else partes[0]
        sub[chave] = sub.get(chave, 0) + 1
    man["prs"][str(n)] = {"head": h, "base": base, "commits_proprios": len(git("rev-list", "%s..%s" % (base, h)).split()), "arquivos": itens}
    total += len(itens)
    print("pr%-2d head %s base %s | guardados: %d (%d B) | Lean no kernel: %d (A %d, M %d) | pre_producao: %d | por pasta: %s" % (
        n, h[:8], base[:8], len(itens), sum(i["bytes"] for i in itens), len(nk), sum(1 for i in nk if i["status"].startswith("A")),
        sum(1 for i in nk if i["status"].startswith("M")), sum(1 for i in itens if i["classe"] == "pre_producao"),
        dict(sorted(sub.items(), key=lambda kv: -kv[1])[:24])), flush=True)
mp = DEST / "MANIFESTO_PRS.json"
mp.write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
print("congelado em %s | %d arquivos | manifesto sha16 %s" % (DEST, total, hashlib.sha256(mp.read_bytes()).hexdigest()[:16]))
