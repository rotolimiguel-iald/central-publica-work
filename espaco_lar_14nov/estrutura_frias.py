# -*- coding: utf-8 -*-
"""Read-only: structure of the three cold folders before ACOM packing (operator's go, 14/11/2026).

Per top-level child: files, bytes, bytes by class, big files (> 64 MB, which the ACOM archive streams with
LZMA instead of the device codec), links (junction/symlink: never followed, listed with their target) and
empty folders (the archive keeps files only, so empty folders are recorded here and in the pack index).
"""
import json
import os
import sys

ROOTS = [r"C:\IALD\Central de Patentes\work\rite394_20261015",
         r"C:\IALD\Central de Patentes\work\fecho_objetivo_o25",
         r"C:\IALD\Central de Patentes\work\v388_kernel"]
TEXTO = {".json", ".jsonl", ".txt", ".log", ".md", ".lean", ".c", ".h", ".tex", ".csv", ".tsv", ".py", ".ir",
         ".ilean", ".trace", ".hash", ".html", ".xml", ".yaml", ".yml", ".toml", ".ps1", ".sh", ".out", ".err"}
CAP = 64 * 1024 * 1024


def classe(nome):
    e = os.path.splitext(nome)[1].lower()
    if e in TEXTO:
        return "texto"
    if e in (".olean", ".fits"):
        return e
    return "outro"


def novo():
    return {"arquivos": 0, "bytes": 0, "por_classe": {"texto": 0, ".olean": 0, ".fits": 0, "outro": 0},
            "grandes": 0, "bytes_grandes": 0, "elos": [], "pastas_vazias": 0, "erros": []}


def somar_arquivo(t, e):
    st = e.stat(follow_symlinks=False)
    t["arquivos"] += 1
    t["bytes"] += st.st_size
    t["por_classe"][classe(e.name)] += st.st_size
    if st.st_size > CAP:
        t["grandes"] += 1
        t["bytes_grandes"] += st.st_size


def medir(raiz, t):
    pilha = [raiz]
    while pilha:
        d = pilha.pop()
        vazio = True
        try:
            it = os.scandir(d)
        except OSError as ex:
            t["erros"].append(f"{d}: {ex}")
            continue
        with it:
            for e in it:
                vazio = False
                try:
                    if e.is_symlink() or e.is_junction():
                        try:
                            alvo = os.readlink(e.path)
                        except OSError:
                            alvo = "?"
                        t["elos"].append([e.path, alvo])
                    elif e.is_dir(follow_symlinks=False):
                        pilha.append(e.path)
                    else:
                        somar_arquivo(t, e)
                except OSError as ex:
                    t["erros"].append(f"{e.path}: {ex}")
        if vazio and d != raiz:
            t["pastas_vazias"] += 1


def gb(n):
    return round(n / 1024**3, 2)


if __name__ == "__main__":
    out = {}
    for r in ROOTS:
        filhos = {}
        soltos = novo()
        with os.scandir(r) as it:
            for e in it:
                if e.is_symlink() or e.is_junction():
                    soltos["elos"].append([e.path, os.readlink(e.path)])
                elif e.is_dir(follow_symlinks=False):
                    t = novo()
                    medir(e.path, t)
                    filhos[e.name] = t
                else:
                    somar_arquivo(soltos, e)
        filhos["<arquivos na raiz>"] = soltos
        out[r] = filhos
        tot = sum(t["bytes"] for t in filhos.values())
        n = sum(t["arquivos"] for t in filhos.values())
        elos = sum(len(t["elos"]) for t in filhos.values())
        print(f"== {r}: {n} arquivos, {gb(tot)} GB, {len(filhos) - 1} subpastas, elos {elos}")
        for nome, t in sorted(filhos.items(), key=lambda kv: -kv[1]["bytes"])[:25]:
            print(f"   {gb(t['bytes']):8.2f} GB {t['arquivos']:7d} arq  grandes {t['grandes']:4d} ({gb(t['bytes_grandes']):6.2f} GB)"
                  f"  elos {len(t['elos'])}  vazias {t['pastas_vazias']}  erros {len(t['erros'])}  {nome}")
    with open(sys.argv[1], "w", encoding="utf-8") as fp:
        json.dump(out, fp, ensure_ascii=False, indent=1)
