# -*- coding: utf-8 -*-
import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
t = Path(r"C:\IALD\Central de Patentes\memory\TGL_ATLAS.md").read_bytes().decode("utf-8").replace("\r\n", "\n")
L = t.split("\n")
print("total linhas '↳ **AO LADO':", sum(1 for l in L if l.startswith("↳ **AO LADO")), "| '↳ ' em geral:", sum(1 for l in L if l.startswith("↳ ")))
print("--- §IX: inicio")
print("\n".join(x[:200] for x in L[21038:21050]))
print("--- §IX: fim (antes de XI)")
print("\n".join(x[:260] for x in L[27470:27502]))
print("--- marcadores 'atlas_indice' / 'indice' dentro do §IX:")
for i in range(21038, 27502):
    if "<!--" in L[i]:
        print(i + 1, L[i][:140])
