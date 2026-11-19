# -*- coding: utf-8 -*-
import sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
p = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory\atrator-o-nome-nao-esgota-o-ser-07nov.md.bak_20261113_210804")
L = p.read_text(encoding="utf-8").split("\n")
l = L[15]
i = l.find("condensa")
print(l[max(0, i - 700): i + 500])
