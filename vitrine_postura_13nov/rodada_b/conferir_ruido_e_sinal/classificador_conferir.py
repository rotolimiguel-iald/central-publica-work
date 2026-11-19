# -*- coding: utf-8 -*-
"""So leitura. Confere trechos citados pelos tres buscadores (classificador, 16/11/2026)."""
import hashlib, re, pathlib, json

NOS = pathlib.Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
ATLAS = pathlib.Path(r"C:\IALD\Central de Patentes\memory\TGL_ATLAS.md")
ART = NOS / "um_absoluto_pt.txt"
B92 = pathlib.Path(r"C:\IALD\Artigo\MCMC_V2_RAZAO\92_o_psion_e_o_graviton.py")
KER = NOS / "tgl_kernel"

def lines(p):
    return p.read_text(encoding="utf-8", errors="replace").splitlines()

def show(p, a, b, w=230):
    L = lines(p)
    print(f"== {p.name}:{a}-{b}")
    for i in range(a - 1, min(b, len(L))):
        print(f"{i+1}: {L[i][:w]}")

# 1. Atlas: verbetes Graviton/Psion e o ruido de AEscala
show(ATLAS, 1627, 1636)
show(ATLAS, 2312, 2318)
show(ATLAS, 46982, 46986)
A = lines(ATLAS)
for pat in ["Sozinho ele", "artifício de leitura", "artificio de leitura", "não existe se não conjugado", "pode ser lido"]:
    hits = [i + 1 for i, l in enumerate(A) if pat in l]
    print("ATLAS grep", repr(pat), "->", len(hits), hits[:8])

# 2. Artigo emitido
show(ART, 190, 195)
show(ART, 224, 229)
T = lines(ART)
for pat in ["Sozinho ele", "artifício de leitura", "não existe se não conjugado"]:
    print("ARTIGO grep", repr(pat), "->", sum(1 for l in T if pat in l))

# 3. AEscala 6-7: sinal como simbolo lido
show(KER / "TGLExt" / "AEscala.lean", 1658, 1670)
show(KER / "TGLExt" / "AEscala.lean", 704, 712)

# 4. bancada 92_
b = B92.read_bytes()
print("92_ sha16", hashlib.sha256(b).hexdigest()[:16], "bytes", len(b))
show(B92, 1, 20)
show(B92, 36, 42)
show(B92, 150, 158)

# 5. marginais: ptr aplicado a que objetos; bellUnit
cnt = {}
for f in (KER / "TGLExt").rglob("*.lean"):
    if ".bak" in f.name:
        continue
    s = f.read_text(encoding="utf-8", errors="replace")
    for m in re.finditer(r"\bptr\s+\(?\s*([A-Za-z_][A-Za-z_0-9.]*)", s):
        cnt[m.group(1)] = cnt.get(m.group(1), 0) + 1
for f in (KER / "TGL").rglob("*.lean"):
    if ".bak" in f.name:
        continue
    s = f.read_text(encoding="utf-8", errors="replace")
    for m in re.finditer(r"\bptr\s+\(?\s*([A-Za-z_][A-Za-z_0-9.]*)", s):
        cnt["TGL:" + m.group(1)] = cnt.get("TGL:" + m.group(1), 0) + 1
print("ptr argumentos:", json.dumps(cnt, ensure_ascii=False))
