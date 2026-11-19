# -*- coding: utf-8 -*-
"""Read-only: which cold folders are worth packing with ACOM, and how much would they shrink.

Estimates use the ratios MEASURED on 14/11/2026 with the ACOM archive itself (medida_acom.json):
text-like 96.2 %, .olean 74.3 %, .fits 44.3 %; anything else is assumed incompressible (0 %),
which is conservative. Speed for the estimate: 1.0 MB/s per packer (measured, files <= 64 MB).
"""
import json
import os
import sys
import time

TEXTO = {".json", ".jsonl", ".txt", ".log", ".md", ".lean", ".c", ".h", ".tex", ".csv", ".tsv", ".py", ".ir",
         ".ilean", ".trace", ".hash", ".html", ".xml", ".yaml", ".yml", ".toml", ".ps1", ".sh", ".out", ".err"}
RAZAO = {"texto": 0.962, ".olean": 0.743, ".fits": 0.443}
CANDIDATAS = [
    r"C:\IALD\Central de Patentes\work\rite394_20261015",
    r"C:\IALD\Central de Patentes\work\fecho_objetivo_o25",
    r"C:\IALD\Central de Patentes\work\v388_kernel",
    r"C:\IALD\Central de Patentes\work\memoria_acom_fix_12out",
    r"C:\IALD\Central de Patentes\work\cadeia_de_selo",
    r"C:\IALD\Central de Patentes\work\filmes_v7_20261024",
    r"C:\IALD\Central de Patentes\voice_tmp_20261024",
    r"C:\IALD\Central de Patentes_BACKUPS",
    r"C:\IALD\Central_publica\central-publica-work",
    r"C:\IALD\um_interface\verification",
    r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\video_um",
    r"C:\IALD\Central de Patentes\Chatgpt",
]


def classe(nome):
    e = os.path.splitext(nome)[1].lower()
    if e in TEXTO:
        return "texto"
    if e in (".olean", ".fits"):
        return e
    return "outro"


def medir(raiz):
    por = {"texto": 0, ".olean": 0, ".fits": 0, "outro": 0}
    n = 0
    ultima = 0
    pilha = [raiz]
    while pilha:
        d = pilha.pop()
        try:
            it = os.scandir(d)
        except OSError:
            continue
        with it:
            for e in it:
                try:
                    if e.is_symlink() or e.is_junction():
                        continue
                    if e.is_dir(follow_symlinks=False):
                        pilha.append(e.path)
                    else:
                        st = e.stat(follow_symlinks=False)
                        por[classe(e.name)] += st.st_size
                        n += 1
                        ultima = max(ultima, st.st_mtime)
                except OSError:
                    pass
    tot = sum(por.values())
    depois = sum(b * (1 - RAZAO.get(k, 0.0)) for k, b in por.items())
    return {"pasta": raiz, "gb": round(tot / 1024**3, 1), "arquivos": n,
            "ultima_escrita": time.strftime("%d/%m/%Y", time.localtime(ultima)) if ultima else "-",
            "dias_parada": round((time.time() - ultima) / 86400) if ultima else None,
            "gb_por_classe": {k: round(v / 1024**3, 1) for k, v in por.items()},
            "gb_estimado_depois": round(depois / 1024**3, 1),
            "gb_economia_estimada": round((tot - depois) / 1024**3, 1),
            "horas_estimadas_1_packer": round(tot / 2**20 / 1.0 / 3600, 1)}


if __name__ == "__main__":
    out = [medir(p) for p in CANDIDATAS if os.path.isdir(p)]
    out.sort(key=lambda r: -r["gb_economia_estimada"])
    json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for r in out:
        print("%6.1f GB -> ~%6.1f GB (economia ~%6.1f) | parada %3s d | %8d arq | %s | %s" % (
            r["gb"], r["gb_estimado_depois"], r["gb_economia_estimada"], r["dias_parada"], r["arquivos"],
            json.dumps(r["gb_por_classe"]), r["pasta"]))
