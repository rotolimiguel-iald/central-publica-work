# -*- coding: utf-8 -*-
"""congelar_ramo_do_autor_v418.py -- (gerencia c1) first snapshot of the author's branch (PR 1 of the_boundary) for the v418.
Reads from the GitHub API (gh) the non-merge commits of the PR made AFTER the commit in which the branch brought the sealed v417
(argument 1, the base), up to the head (argument 2); collects the files they touch that still exist at the head; saves each one, by raw
bytes at the head commit, under congelado_<stamp>/ramo_do_autor/<path>; and writes MANIFESTO_CONGELADO.json (path, bytes, sha256, the git
blob id recomputed here and the one GitHub reports). Nothing is executed: the files are data. Paths are never typed.
usage: python -B -X utf8 congelar_ramo_do_autor_v418.py <base_sha> <head_sha>"""
import hashlib
import json
import subprocess
import sys
import time
import urllib.parse
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REPO = "rotolimiguel-iald/the_boundary"
BASE, HEAD = sys.argv[1], sys.argv[2]
V = Path(__file__).resolve().parent
STAMP = time.strftime("%Y%m%d_%H%M%S")
DEST = V / ("congelado_" + STAMP) / "ramo_do_autor"


def gh(*a, raw=False):
    r = subprocess.run(["gh", "api", *a], capture_output=True, timeout=180)
    assert r.returncode == 0, (a, r.stderr.decode("utf-8", "replace")[:300])
    return r.stdout if raw else json.loads(r.stdout.decode("utf-8"))


do_pr = gh("repos/%s/pulls/1/commits?per_page=100" % REPO)          # only the PR's own commits (not the ones that came from main)
base_full = [c for c in do_pr if c["sha"].startswith(BASE)]
assert len(base_full) == 1, "a base nao e' commit do PR"
t_base = base_full[0]["commit"]["committer"]["date"]
head_full = do_pr[-1]["sha"]
assert head_full.startswith(HEAD), (head_full, HEAD)
proprios = [c for c in do_pr if c["commit"]["committer"]["date"] > t_base and len(c.get("parents") or []) == 1]
print("commits do PR: %d | depois da base (%s), sem os merges: %d | head %s" % (len(do_pr), t_base, len(proprios), head_full[:12]))
# an earlier attempt may have left an empty tree behind (path too long): remove only directories that hold no file
for velho in V.glob("congelado_*"):
    if velho.is_dir() and not any(x.is_file() for x in velho.rglob("*")):
        for d in sorted((x for x in velho.rglob("*") if x.is_dir()), key=lambda x: -len(str(x))):
            d.rmdir()
        velho.rmdir()
caminhos, hist = {}, []
for c in proprios:
    d = gh("repos/%s/commits/%s" % (REPO, c["sha"]))
    hist.append({"sha": c["sha"], "quando": d["commit"]["committer"]["date"], "assunto": d["commit"]["message"].split("\n")[0],
                 "arquivos": [{"status": f["status"], "path": f["filename"], "mais": f["additions"], "menos": f["deletions"]} for f in d["files"]]})
    for f in d["files"]:
        caminhos[f["filename"]] = f["status"]
itens = []
for p in sorted(caminhos):
    q = urllib.parse.quote(p, safe="/")
    try:
        meta = gh("repos/%s/contents/%s?ref=%s" % (REPO, q, head_full))
    except AssertionError:
        itens.append({"path": p, "no_head": False})
        continue
    b = gh("repos/%s/contents/%s?ref=%s" % (REPO, q, head_full), "-H", "Accept: application/vnd.github.raw", raw=True)
    blob = hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()
    DEST.mkdir(parents=True, exist_ok=True)
    alvo = DEST / ("%02d_%s" % (len(itens) + 1, p.rsplit("/", 1)[-1]))     # flat: the repository path is too long for this disk
    with alvo.open("xb") as g:
        g.write(b)
    itens.append({"path": p, "guardado_como": alvo.name, "no_head": True, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest(), "git_blob": blob,
                  "git_blob_do_github": meta.get("sha"), "blob_confere": blob == meta.get("sha")})
man = {"schema": "iald.cadeia.congelado_ramo_do_autor/v1", "quando": time.strftime("%Y-%m-%dT%H:%M:%S"), "por": "claude-c1", "repo": REPO,
       "pr": 1, "base": BASE, "head": head_full, "estatuto": "primeiro instantaneo; o ramo segue vivo; nada foi executado",
       "commits": hist, "arquivos": itens}
mp = DEST.parent / "MANIFESTO_CONGELADO.json"
mp.write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
print("congelado em:", DEST.parent)
for i in itens:
    print("  %s %8s B  blob %s  %s" % ("ok " if i.get("blob_confere") else ("-- " if not i.get("no_head") else "DIF"), i.get("bytes", "-"), str(i.get("git_blob", "-"))[:10], i["path"][-90:]))
print("manifesto: %s | sha16 %s" % (mp.name, hashlib.sha256(mp.read_bytes()).hexdigest()[:16]))
