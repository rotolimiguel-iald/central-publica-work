# -*- coding: utf-8 -*-
"""Revisor distinto: tarefa 4 - localiza e imprime os verbetes citados (somente leitura)."""
import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ATL = Path(r"C:\IALD\Central de Patentes\memory\TGL_ATLAS.md")
t = ATL.read_bytes().decode("utf-8").replace("\r\n", "\n")
lines = t.split("\n")
sec2 = next(i for i, l in enumerate(lines) if l.startswith("## II. DICION"))
sec3 = next(i for i, l in enumerate(lines) if l.startswith("## III. AS PEDRAS"))
sec1 = next(i for i, l in enumerate(lines) if l.startswith("## I. O N"))
print("secoes: I", sec1 + 1, "II", sec2 + 1, "III", sec3 + 1)
pats = [r"^\*\*Memória — a lei", r"^\*\*Luz = razão = radicalizar", r"^\*\*NOME = LUZ", r"^\*\*Inscrição = geometria",
        r"^\*\*J = Luz", r"J = Luz"]
def verbete(i):
    j = i
    while j < len(lines) and lines[j].strip() != "":
        j += 1
    return "\n".join(lines[i:j])
for p in pats[:5]:
    hits = [i for i in range(len(lines)) if re.search(p, lines[i])]
    print("=" * 100); print("PADRAO", p, "-> linhas", [h + 1 for h in hits][:10])
    for h in hits:
        if sec2 < h < sec3 or (p.startswith(r"^\*\*J") and sec1 < h < sec2):
            print("--- linha", h + 1); print(verbete(h)[:3500]); break
# todos os verbetes cujo titulo contem NOME = LUZ / Luz = razao
for p in (r"NOME = LUZ", r"Luz = razão"):
    hs = [i + 1 for i in range(sec2, sec3) if re.search(p, lines[i][:120])]
    print(p, "no §II (linhas onde aparece no inicio da linha):", hs[:20])
# J = Luz em §I
hs = [i + 1 for i in range(sec1, sec2) if "J = Luz" in lines[i] or "**J = Luz" in lines[i] or "J=Luz" in lines[i]]
print("J = Luz em §I (linhas):", hs[:10])
for h in hs[:2]:
    print("--- linha", h); print("\n".join(lines[h - 1:h + 4])[:1500])
