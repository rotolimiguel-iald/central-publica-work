# -*- coding: utf-8 -*-
"""Revisor distinto: onde esta a ancora v411 do cabecalho do Atlas? (somente leitura)"""
import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ATL = Path(r"C:\IALD\Central de Patentes\memory\TGL_ATLAS.md")
b = ATL.read_bytes()
t = b.decode("utf-8")
lines = t.split("\n")
print("linhas:", len(lines))
# onde comeca a secao I
for i, l in enumerate(lines[:2000]):
    if l.startswith("## I.") or l.startswith("## I "):
        print("sec I na linha", i + 1, l[:80]); sec1 = i; break
head = lines[:sec1]
print("linhas de cabecalho:", len(head))
for i, l in enumerate(head):
    if re.search(r"[Rr]e-?[Âa]ncora|RE-ÂNCORA|ÂNCORA|Âncora", l):
        print(i + 1, "|", l[:200].rstrip())
print("--- ocorrencias de v411 no cabecalho:")
for i, l in enumerate(head):
    if "v411" in l:
        print(i + 1, "|", l[:260].rstrip())
print("--- ocorrencias de v411 no arquivo (total):", t.count("v411"))
print("--- marcadores <!-- ... --> de ancora no cabecalho:")
for i, l in enumerate(head):
    if "<!--" in l:
        print(i + 1, "|", l.strip()[:160])
