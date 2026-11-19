# -*- coding: utf-8 -*-
"""Read-only, second pass of the citation scan (14/11/2026): what referencias_frias.py did not read.

referencias_frias.py reads text files up to 20 MB. Measured at 19:05 on 14/11: the public index of central-publica-work
is split into parts of 47 MB (and a 159 MB whole), and the ACOM memory is a 602 MB SQLite file; neither was read.
This pass streams (32 MB chunks with overlap) every text file above 20 MB under the same roots, plus the live ACOM
memory database and its WAL, and extracts the same references with the same pattern. Output in the same format.
"""
import json
import os
import re
import sys
import time
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from referencias_frias import (ALVOS, ALVOS_B, PADRAO, PULAR_NOMES, PULAR_RAIZES, RAIZES, TETO, TEXTO,  # noqa: E402
                               prioridade_de_fundo)

BLOCO = 32 << 20
SOBRA = 4096
PULAR = set(PULAR_RAIZES) | {os.path.normcase(r"C:\IALD\Central de Patentes\work\_ACOM_FRIO_14nov")}
BANCOS = {os.path.normcase(os.path.join(r"C:\IALD\MEMORIA_IALD\state", n)) for n in ("memory.sqlite3", "memory.sqlite3-wal")}


def candidatos():
    out = []
    for raiz in RAIZES:
        if os.path.isfile(raiz):
            continue
        pilha = [raiz]
        while pilha:
            d = pilha.pop()
            if os.path.normcase(d) in PULAR:
                continue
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
                            if e.name not in PULAR_NOMES:
                                pilha.append(e.path)
                            continue
                        st = e.stat(follow_symlinks=False)
                        texto_grande = os.path.splitext(e.name)[1].lower() in TEXTO and st.st_size > TETO
                        if texto_grande or os.path.normcase(e.path) in BANCOS:
                            out.append((e.path, st.st_size))
                    except OSError:
                        continue
    return out


def ler(item):
    p, _tam = item
    refs = set()
    try:
        with open(p, "rb") as fp:
            resto = b""
            while True:
                b = fp.read(BLOCO)
                if not b:
                    break
                bloco = resto + b
                if any(a in bloco for a in ALVOS_B):
                    txt = bloco.decode("utf-8", "replace")
                    for m in PADRAO.finditer(txt):
                        refs.add((m.group(1), m.group(2).replace("\\\\", "\\").replace("/", "\\").strip("\\")))
                resto = bloco[-SOBRA:]
    except OSError as ex:
        return {"arquivo": p, "erro": str(ex)}
    return {"arquivo": p, "refs": sorted(refs)} if refs else None


if __name__ == "__main__":
    prioridade_de_fundo()
    t0 = time.time()
    cand = candidatos()
    print(f"{len(cand)} candidatos, {sum(t for _p, t in cand) / 2**30:.1f} GB, walk {time.time() - t0:.0f}s", flush=True)
    achados, erros = [], []
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    with ProcessPoolExecutor(max_workers=workers, initializer=prioridade_de_fundo) as ex:
        for r in ex.map(ler, sorted(cand, key=lambda x: -x[1]), chunksize=1):
            if r is None:
                continue
            (erros if "erro" in r else achados).append(r)
    citados = {}
    for a in achados:
        for pasta, rel in a["refs"]:
            citados.setdefault(pasta, {}).setdefault(rel, []).append(a["arquivo"])
    with open(sys.argv[1], "w", encoding="utf-8") as fp:
        json.dump({"candidatos": cand, "arquivos_que_citam": achados, "erros": erros, "citados": citados}, fp,
                  ensure_ascii=False, indent=1)
    print(f"{len(achados)} arquivos grandes citam as pastas; {len(erros)} ilegiveis; {time.time() - t0:.0f}s")
    for a in achados:
        print(f"  {len(a['refs']):7d} refs  {a['arquivo']}")
    for e in erros:
        print("  ERRO", e)
