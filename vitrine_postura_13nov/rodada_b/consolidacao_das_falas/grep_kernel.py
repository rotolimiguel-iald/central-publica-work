# -*- coding: utf-8 -*-
# So leitura: grep recursivo por script (sem respeitar .gitignore) em todos os .lean do tgl_kernel.
# Conta ocorrencias por padrao e mostra ate N linhas de exemplo; separa linhas de comentario/docstring de linhas de codigo (heuristica).
import os, re, sys
K = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel"
N = int(os.environ.get("NMOSTRA", "6"))
pads = sys.argv[1:]
arqs = []
for r, ds, fs in os.walk(K):
    if ".lake" in r.split(os.sep):
        continue
    for f in fs:
        if f.endswith(".lean"):
            arqs.append(os.path.join(r, f))
print("arquivos .lean (sem .lake):", len(arqs))
for pd in pads:
    rx = re.compile(pd, re.IGNORECASE)
    tot = 0; nfiles = 0; ex = []
    for p in arqs:
        try:
            t = open(p, "rb").read().decode("utf-8", errors="replace")
        except Exception as e:
            print("FALHA", p, e); continue
        hit = False
        for i, line in enumerate(t.splitlines(), 1):
            if rx.search(line):
                tot += 1; hit = True
                if len(ex) < N:
                    ex.append(f"{os.path.relpath(p, K)}:{i}: {line.strip()[:200]}")
        nfiles += hit
    print(f"\n== /{pd}/  linhas {tot}  arquivos {nfiles}")
    for e in ex:
        print("   ", e)
