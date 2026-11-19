# -*- coding: utf-8 -*-
"""Read-only: who, outside the three cold folders, cites a path inside them (14/11/2026).

Files cited by memory, scripts, routes or other work stay unpacked in place; everything else goes into the
ACOM pack. Scans text files (<= 20 MB) under the roots below, never following links, skipping the three
folders themselves and build trees (.git, .lake, node_modules, caches).
"""
import ctypes
import json
import os
import re
import sys
from concurrent.futures import ProcessPoolExecutor


def prioridade_de_fundo():
    """Background mode (CPU, I/O and memory priority low): the native training owns the machine."""
    try:
        k = ctypes.windll.kernel32
        h = k.GetCurrentProcess()
        if not k.SetPriorityClass(h, 0x00100000):
            k.SetPriorityClass(h, 0x00000040)
    except Exception:
        pass

ALVOS = ["rite394_20261015", "fecho_objetivo_o25", "v388_kernel"]
ALVOS_B = [a.encode() for a in ALVOS]
PULAR_RAIZES = {os.path.normcase(os.path.join(r"C:\IALD\Central de Patentes\work", a)) for a in ALVOS}
# the live training vaults are never opened (gerencia c1, 14/11: a reader holding a checkpoint file makes the
# trainer's rename fail with WinError 5); adapters and checkpoints never cite work folders anyway
PULAR_RAIZES.add(os.path.normcase(r"C:\IALD\TGL_IALD_NATIVE_QWEN5090\05_lora_adapters"))
PULAR_NOMES = {".git", ".lake", "node_modules", "__pycache__", ".venv", "venv", "site-packages", ".mypy_cache"}
TEXTO = {".json", ".jsonl", ".txt", ".log", ".md", ".py", ".ps1", ".cmd", ".bat", ".lean", ".tex", ".html",
         ".yaml", ".yml", ".toml", ".csv", ".tsv", ".js", ".ts", ".tsx", ".sh", ".ini", ".cfg"}
TETO = 20 * 1024 * 1024
RAIZES = [r"C:\IALD", r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory",
          r"C:\Users\rotol\.claude\CLAUDE.md"]
# rel path after the folder name: stop at quotes, whitespace, markdown/JSON delimiters
PADRAO = re.compile(r"(rite394_20261015|fecho_objetivo_o25|v388_kernel)((?:[\\/]{1,2}[^\\/\s\"'`<>|*?()\[\],;]+)*)")


def varrer(raiz):
    achados = []
    pilha = [raiz]
    while pilha:
        d = pilha.pop()
        if os.path.normcase(d) in PULAR_RAIZES:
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
                    if os.path.splitext(e.name)[1].lower() not in TEXTO:
                        continue
                    if e.stat(follow_symlinks=False).st_size > TETO:
                        continue
                    with open(e.path, "rb") as fp:
                        b = fp.read()
                    if not any(a in b for a in ALVOS_B):
                        continue
                    txt = b.decode("utf-8", "replace")
                    refs = sorted({(m.group(1), m.group(2).replace("\\\\", "\\").replace("/", "\\").strip("\\"))
                                   for m in PADRAO.finditer(txt)})
                    achados.append({"arquivo": e.path, "refs": refs})
                except OSError:
                    continue
    return achados


def fatias():
    """Split C:\\IALD two levels deep so the pool has work to share."""
    out = []
    for r in RAIZES:
        if os.path.isfile(r):
            out.append(("arquivo", r))
            continue
        if r != r"C:\IALD":
            out.append(("pasta", r))
            continue
        with os.scandir(r) as it:
            for e in it:
                if e.is_symlink() or e.is_junction():
                    continue
                if e.is_dir(follow_symlinks=False):
                    if e.name in PULAR_NOMES:
                        continue
                    sub = []
                    try:
                        with os.scandir(e.path) as it2:
                            for e2 in it2:
                                if e2.is_symlink() or e2.is_junction():
                                    continue
                                if e2.is_dir(follow_symlinks=False):
                                    if e2.name not in PULAR_NOMES:
                                        out.append(("pasta", e2.path))
                                else:
                                    sub.append(e2.path)
                    except OSError:
                        continue
                    out += [("arquivo", s) for s in sub]
                else:
                    out.append(("arquivo", e.path))
    return out


def trabalho(item):
    tipo, p = item
    if tipo == "pasta":
        return varrer(p)
    if os.path.splitext(p)[1].lower() not in TEXTO:
        return []
    try:
        if os.path.getsize(p) > TETO:
            return []
        b = open(p, "rb").read()
    except OSError:
        return []
    if not any(a in b for a in ALVOS_B):
        return []
    txt = b.decode("utf-8", "replace")
    refs = sorted({(m.group(1), m.group(2).replace("\\\\", "\\").replace("/", "\\").strip("\\"))
                   for m in PADRAO.finditer(txt)})
    return [{"arquivo": p, "refs": refs}]


if __name__ == "__main__":
    prioridade_de_fundo()
    itens = fatias()
    achados = []
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    with ProcessPoolExecutor(max_workers=workers, initializer=prioridade_de_fundo) as ex:
        for r in ex.map(trabalho, itens, chunksize=4):
            achados += r
    citados = {}
    for a in achados:
        for pasta, rel in a["refs"]:
            citados.setdefault(pasta, {}).setdefault(rel, []).append(a["arquivo"])
    with open(sys.argv[1], "w", encoding="utf-8") as fp:
        json.dump({"arquivos_que_citam": achados, "citados": citados}, fp, ensure_ascii=False, indent=1)
    print(len(itens), "fatias;", len(achados), "arquivos citam as pastas")
    for pasta, rels in citados.items():
        print("==", pasta, len(rels), "caminhos citados")
