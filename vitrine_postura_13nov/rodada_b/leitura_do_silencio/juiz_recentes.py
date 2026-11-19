# -*- coding: utf-8 -*-
# Juiz: so leitura. Lista arquivos de vitrine_postura_13nov modificados em 16/11 depois das 10:50.
import os, datetime
D = r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov"
lim = datetime.datetime(2026, 11, 16, 10, 50)
out = []
for root, ds, fs in os.walk(D):
    for f in fs:
        p = os.path.join(root, f)
        m = datetime.datetime.fromtimestamp(os.path.getmtime(p))
        if m >= lim:
            out.append((m, os.path.getsize(p), p.replace(D, "")))
for m, s, p in sorted(out):
    print(m.isoformat(timespec="seconds"), s, p)
