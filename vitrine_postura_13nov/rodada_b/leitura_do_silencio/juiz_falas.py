# -*- coding: utf-8 -*-
# Juiz: so leitura. Imprime as falas de 16/11 com tamanho, sha16, mtime e texto.
import hashlib, os, glob, datetime
D = r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov"
fs = sorted(glob.glob(os.path.join(D, "OPERADOR_16nov_*")), key=os.path.getmtime)
for f in fs:
    b = open(f, "rb").read()
    print("=" * 100)
    print(os.path.basename(f))
    print(len(b), "B sha16", hashlib.sha256(b).hexdigest()[:16],
          datetime.datetime.fromtimestamp(os.path.getmtime(f)).isoformat())
    for i, l in enumerate(b.decode("utf-8", "replace").splitlines(), 1):
        print("  %d: %s" % (i, l))
