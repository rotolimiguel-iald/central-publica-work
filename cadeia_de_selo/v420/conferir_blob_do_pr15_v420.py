# -*- coding: utf-8 -*-
"""conferir_blob_do_pr15_v420.py -- (by hand) asks the public repository, read only (`gh api`, the contents endpoint at the commit), for the
git blob and the size of each Lean file of the pull request 15 kept in gerencia_v420\\origem_pr15_23dez, and compares them with the blob
computed from the bytes kept there. Writes origem_pr15_23dez\\BLOBS_NO_COMMIT.json only when every file matches.
The path is percent-encoded here, never typed. Nothing is written in the repository.
usage: python -I -B -X utf8 conferir_blob_do_pr15_v420.py"""
import datetime
import hashlib
import json
import os
import subprocess
import sys
import urllib.parse

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
O = os.path.join(HERE, "gerencia_v420", "origem_pr15_23dez")
rd = lambda p: open(p, "rb").read()  # noqa: E731


def git_blob(b):
    return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()


def main():
    pj = json.loads(rd(os.path.join(O, "MANIFESTO_ORIGEM_PR15.json")))
    repo, commit = pj["repositorio"], pj["commit_de_cabeca"]
    rows = []
    for it in pj["arquivos"]:
        if not it["arquivo"].endswith(".lean"):
            continue
        b = rd(os.path.join(O, it["arquivo"]))
        assert hashlib.sha256(b).hexdigest() == it["sha256"], ("the bytes kept here changed", it["arquivo"])
        url = "repos/%s/contents/%s?ref=%s" % (repo, urllib.parse.quote(it["caminho_no_repositorio"]), commit)
        r = subprocess.run(["gh", "api", url, "--jq", "{sha: .sha, size: .size, path: .path}"], capture_output=True, timeout=120)
        assert r.returncode == 0, ("gh api failed", it["arquivo"], r.stderr.decode("utf-8", "replace")[:300])
        d = json.loads(r.stdout.decode("utf-8"))
        assert d["path"] == it["caminho_no_repositorio"], ("the repository answered another path", d["path"])
        ok = d["sha"] == git_blob(b) and d["size"] == len(b)
        rows.append({"arquivo": it["arquivo"], "caminho_no_repositorio": d["path"], "blob_no_repositorio": d["sha"], "bytes_no_repositorio": d["size"],
                     "blob_dos_bytes_guardados": git_blob(b), "bytes_guardados": len(b), "igual": ok})
        print("%s | blob do repositorio %s | blob dos bytes %s | %s" % (it["arquivo"], d["sha"][:16], git_blob(b)[:16], "IGUAL" if ok else "DIFERENTE"))
    assert rows and all(x["igual"] for x in rows), "a file kept here is not the one the repository holds at the commit"
    rec = {"o_que_e": "o blob git de cada arquivo Lean do PR 15 no commit, como o repositorio o informa, igual ao dos bytes guardados aqui",
           "quando": datetime.datetime.now().isoformat(timespec="seconds"), "repositorio": repo, "commit": commit, "arquivos": rows}
    bts = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    p = os.path.join(O, "BLOBS_NO_COMMIT.json")
    with open(p + ".tmp", "wb") as fh:
        fh.write(bts)
    assert rd(p + ".tmp") == bts
    os.replace(p + ".tmp", p)
    print("BLOBS_NO_COMMIT.json sha16 %s" % hashlib.sha256(bts).hexdigest()[:16])


if __name__ == "__main__":
    main()
