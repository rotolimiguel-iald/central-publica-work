# -*- coding: utf-8 -*-
# Leitura apenas: procura, por sha16, o arquivo de bytes da setima fala citada no Atlas.
import hashlib, os
ALVO = "74d57a63726b6b2a"
ROOTS = [r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov",
         r"C:\IALD\Central de Patentes\work\cunhagens_13out"]
for root in ROOTS:
    for dp, dn, fn in os.walk(root):
        for f in fn:
            p = os.path.join(dp, f)
            try:
                if os.path.getsize(p) != 693:
                    continue
                b = open(p, "rb").read()
            except Exception as e:
                print("FALHA", p, e); continue
            h = hashlib.sha256(b).hexdigest()[:16]
            print(p, h)
            if h == ALVO:
                print("ACHADO:", p)
                print(b.decode("utf-8", errors="replace"))
