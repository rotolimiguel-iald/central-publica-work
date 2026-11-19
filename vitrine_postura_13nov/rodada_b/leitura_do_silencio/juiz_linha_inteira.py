# -*- coding: utf-8 -*-
# Juiz: so leitura. Imprime linhas inteiras (sem corte) de um arquivo.
import sys
p = sys.argv[1]
L = open(p, "rb").read().decode("utf-8", "replace").splitlines()
for r in sys.argv[2:]:
    a, b = (r.split("-") + [r])[:2]
    for i in range(int(a), int(b) + 1):
        print("%6d: %s" % (i, L[i - 1]))
        print()
