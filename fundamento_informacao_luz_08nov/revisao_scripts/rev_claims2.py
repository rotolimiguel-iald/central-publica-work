# -*- coding: utf-8 -*-
import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
t = Path(r"C:\IALD\Central de Patentes\memory\TGL_ATLAS.md").read_bytes().decode("utf-8").replace("\r\n", "\n")
L = t.split("\n")
for h in (46935, 46943, 46997, 47062, 47109, 47111):
    print("--- linha", h, ":", L[h - 1][:900])
