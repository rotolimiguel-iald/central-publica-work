# -*- coding: utf-8 -*-
"""conferir_subida_v417.py -- (READ-ONLY) whether every file the author keeps in C:\\IALD\\Artigo\\v417 (the two deliveries of the bench,
as extracted, and their zips) is in the branches of the public repository, by CONTENT: the git blob id of each local file is looked up
in the file trees of the heads saved beside this script (ARVORE_pr1.json, ARVORE_pr3.json, ARVORE_main.json: the GitHub API, recursive).
A file counts as uploaded when a blob with its bytes is in the tree (also with the line ends changed, said apart); when only a file of
the same name is there, with other bytes, it is listed as DIFFERENT; otherwise ABSENT. The zips are checked against the extracted folders
member by member. The local files are only read as bytes (never executed).
usage: python -I -B -X utf8 conferir_subida_v417.py"""
import collections
import hashlib
import json
import os
import sys
import zipfile

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
RAIZ = r"C:\IALD\Artigo\v417"
blob = lambda b: hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()
sha = lambda b: hashlib.sha256(b).hexdigest()
ARV = {}
for n in ("pr1", "pr3", "main"):
    d = json.load(open(os.path.join(HERE, "ARVORE_%s.json" % n), encoding="utf-8"))
    assert d.get("truncated") is False
    por_blob, por_nome = collections.defaultdict(list), collections.defaultdict(list)
    for e in d["tree"]:
        if e["type"] == "blob":
            por_blob[e["sha"]].append(e["path"])
            por_nome[e["path"].rsplit("/", 1)[-1]].append((e["path"], e["sha"], e.get("size")))
    ARV[n] = {"sha": d["sha"], "blob": por_blob, "nome": por_nome, "n": sum(1 for e in d["tree"] if e["type"] == "blob")}
print("arvores:", {n: (a["sha"][:10], a["n"]) for n, a in ARV.items()})
rows = []
for dp, ds, fs in os.walk(RAIZ):
    for f in sorted(fs):
        p = os.path.join(dp, f)
        rel = os.path.relpath(p, RAIZ).replace(os.sep, "/")
        b = open(p, "rb").read()
        var = {"como_esta": blob(b), "lf": blob(b.replace(b"\r\n", b"\n")), "crlf": blob(b.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))}
        r = {"rel": rel, "bytes": len(b), "sha256": sha(b), "blob": var["como_esta"], "onde": {}, "estado": {}}
        for n, a in ARV.items():
            achou = None
            for k in ("como_esta", "lf", "crlf"):
                if var[k] in a["blob"]:
                    achou = (k, a["blob"][var[k]])
                    break
            if achou:
                r["estado"][n] = "IGUAL" if achou[0] == "como_esta" else "IGUAL_COM_FIM_DE_LINHA_%s" % achou[0].upper()
                r["onde"][n] = achou[1][:4]
            elif f in a["nome"]:
                r["estado"][n] = "DIFERENTE"
                r["onde"][n] = [(x[0], x[2]) for x in a["nome"][f][:4]]
            else:
                r["estado"][n] = "AUSENTE"
        rows.append(r)
ext = [r for r in rows if "/" in r["rel"]]          # the extracted deliveries
zips = [r for r in rows if "/" not in r["rel"]]
print("arquivos locais: %d (extraidos %d, na raiz %d) | bytes %d" % (len(rows), len(ext), len(zips), sum(r["bytes"] for r in rows)))
for n in ("pr1", "pr3", "main"):
    c = collections.Counter(r["estado"][n] for r in ext)
    print("   contra %-4s: %s" % (n, dict(c)))
# the zips against the extracted folders
zrep = []
for z in zips:
    if not z["rel"].lower().endswith(".zip"):
        continue
    pasta = os.path.join(RAIZ, z["rel"][:-4])
    with zipfile.ZipFile(os.path.join(RAIZ, z["rel"])) as zf:
        membros = [i for i in zf.infolist() if not i.is_dir()]
        dif = []
        for i in membros:
            alvo = os.path.join(pasta, *i.filename.split("/"))
            if not os.path.isfile(alvo) or sha(open(alvo, "rb").read()) != sha(zf.read(i)):
                dif.append(i.filename)
        extra = []
        nomes = {i.filename for i in membros}
        for dp, ds, fs in os.walk(pasta):
            for f in fs:
                rr = os.path.relpath(os.path.join(dp, f), pasta).replace(os.sep, "/")
                if rr not in nomes:
                    extra.append(rr)
    zrep.append({"zip": z["rel"], "membros": len(membros), "diferentes_ou_ausentes_na_pasta": dif, "na_pasta_e_fora_do_zip": extra})
    print("zip %-48s membros %3d | diferem da pasta extraida: %d | na pasta e fora do zip: %d" % (z["rel"][:48], len(membros), len(dif), len(extra)))
print()
for alvo in ("pr3",):
    for estado in ("AUSENTE", "DIFERENTE"):
        lst = [r for r in ext if r["estado"][alvo] == estado]
        print("== %s na cabeca mais nova (%s): %d" % (estado, alvo, len(lst)))
        for r in lst:
            print("   %8d B  %s%s" % (r["bytes"], r["rel"].split("/", 1)[1][:90], ("  | la': %s" % r["onde"][alvo][:2]) if estado == "DIFERENTE" else ""))
fl = [r for r in ext if r["estado"]["pr3"].startswith("IGUAL_COM")]
print("== iguais so' com o fim de linha trocado: %d" % len(fl))
out = os.path.join(HERE, "CONFERENCIA_DA_SUBIDA_v417.json")
json.dump({"raiz": RAIZ, "cabecas": {n: a["sha"] for n, a in ARV.items()}, "arquivos": rows, "zips": zrep}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("gravado:", out)
