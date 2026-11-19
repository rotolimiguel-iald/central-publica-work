# -*- coding: utf-8 -*-
import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ATL = Path(r"C:\IALD\Central de Patentes\memory\TGL_ATLAS.md")
t = ATL.read_bytes().decode("utf-8").replace("\r\n", "\n")
L = t.split("\n")
secX = next(i for i, l in enumerate(L) if l.startswith("## X."))
print("§X comeca na linha", secX + 1, ":", L[secX][:100])
# o Nome que nao esgota o ser / atrator 07/11 em §X
for pat in (r"não esgota o ser", r"O ATRATOR \(07/11", r"atrator.*07/11|07/11.*atrator"):
    hs = [(i + 1) for i in range(secX, len(L)) if re.search(pat, L[i])]
    print(pat, "->", hs[:12])
for h in [(i) for i in range(secX, len(L)) if re.search(r"não esgota o ser", L[i])][:2]:
    print("--- linha", h + 1, ":", L[h][:700])
# ratificacao pendente ou 09/11 sobre FONTE = INFORMA
for pat in (r"FONTE\s*=\s*INFORMA", r"Fonte = Informa", r"Fonte → Registro", r"fonte_informacao_luz"):
    hs = [(i + 1) for i in range(len(L)) if re.search(pat, L[i], re.I)]
    print(pat, "->", hs[:20])
# 'condensada' / 'não entrava como fala'
hs = [(i + 1) for i in range(len(L)) if re.search(r"condensa", L[i]) and re.search(r"09/11|ratifica", L[i])]
print("condensada+09/11:", hs[:10])
