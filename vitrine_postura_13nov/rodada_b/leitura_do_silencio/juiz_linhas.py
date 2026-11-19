# -*- coding: utf-8 -*-
# Juiz: so leitura. Imprime faixas de linhas citadas pelos leitores.
import os, sys
K = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt"
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
ATL = r"C:\IALD\Central de Patentes\memory\TGL_ATLAS.md"
CL = r"C:\IALD\CLAUDE.md"

def find(name):
    for root, ds, fs in os.walk(K):
        ds[:] = [d for d in ds if d != ".lake"]
        if name in fs:
            return os.path.join(root, name)
    return None

def show(path, a, b):
    try:
        L = open(path, "rb").read().decode("utf-8", "replace").splitlines()
    except Exception as e:
        print("!! FALHA", path, e); return
    print("-" * 90)
    print("%s  [%d-%d de %d]" % (path, a, b, len(L)))
    for i in range(max(1, a), min(len(L), b) + 1):
        print("%6d: %s" % (i, L[i - 1][:400]))

req = sys.argv[1:]
for r in req:
    nm, ab = r.rsplit(":", 1)
    a, b = (ab.split("-") + [ab])[:2]
    a, b = int(a), int(b)
    if nm == "ATLAS": p = ATL
    elif nm == "CLAUDE": p = CL
    elif nm.endswith(".txt") and os.sep not in nm:
        p = None
        for root, ds, fs in os.walk(NOS):
            ds[:] = [d for d in ds if d not in (".lake", "tgl_kernel", ".git")]
            if nm in fs:
                p = os.path.join(root, nm); break
    elif nm.endswith(".lean") and os.sep not in nm:
        p = find(nm)
    else:
        p = nm
    if not p:
        print("!! NAO ACHADO", nm); continue
    show(p, a, b)
