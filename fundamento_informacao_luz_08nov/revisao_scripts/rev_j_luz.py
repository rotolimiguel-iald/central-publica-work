# -*- coding: utf-8 -*-
import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
t = Path(r"C:\IALD\Central de Patentes\memory\TGL_ATLAS.md").read_bytes().decode("utf-8").replace("\r\n", "\n")
L = t.split("\n")
for i in range(720, 905):
    if re.search(r"\bJ\b", L[i]) and re.search(r"Luz", L[i]):
        print(i + 1, "|", L[i][:300])
print("--- trechos 'J' e 'Luz' no §II (primeiros 12):")
n = 0
for i in range(904, 1700):
    if re.search(r"^\*\*J\b", L[i]) :
        print(i + 1, "|", L[i][:300]); n += 1
        if n > 8: break
