# -*- coding: utf-8 -*-
# So leitura: mostra trechos de um JSON em torno de palavras-chave.
import sys, re
p = sys.argv[1]
t = open(p, "rb").read().decode("utf-8", errors="replace")
for k in sys.argv[2:]:
    for m in list(re.finditer(re.escape(k), t))[:3]:
        a = max(0, m.start() - 350); z = min(len(t), m.end() + 450)
        print(f"== {k} @ {m.start()}")
        print(t[a:z].replace("\\n", " "))
        print()
