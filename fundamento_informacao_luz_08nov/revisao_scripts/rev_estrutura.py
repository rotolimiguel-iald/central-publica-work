# -*- coding: utf-8 -*-
import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
t = Path(r"C:\IALD\Central de Patentes\memory\TGL_ATLAS.md").read_bytes().decode("utf-8").replace("\r\n", "\n")
L = t.split("\n")
print("cabecalhos '## ' do arquivo:")
for i, l in enumerate(L):
    if l.startswith("## "):
        print(i + 1, l[:110])
print("total '↳ **AO LADO' no Atlas:", sum(1 for l in L if l.startswith("↳ **AO LADO")), "| em qualquer posicao:", t.count("↳ **AO LADO"))
ex = [i + 1 for i, l in enumerate(L) if l.startswith("↳ **AO LADO")][:6]
print("exemplos de linhas:", ex)
for i in ex[:3]:
    print(i, L[i - 1][:160])
# entrada de indice §IX: existe? e o bloco gerado por versao
ix = [i + 1 for i, l in enumerate(L) if l.startswith("## IX")]
print("§IX linhas:", ix)
for i in ix:
    print("\n".join(L[i - 1:i + 6])[:900])
# a ultima linha util antes da nova data
print([ (i+1, L[i][:80]) for i in range(len(L)-90, len(L)) if L[i].startswith("[13/11/2026")][:5])
