# -*- coding: utf-8 -*-
# So leitura: imprime uma linha do Atlas, quebrada em pedacos, e procura marcas das falas de 16/11 nela.
import sys, hashlib
p = r"C:\IALD\Central de Patentes\memory\TGL_ATLAS.md"
b = open(p, "rb").read()
L = b.decode("utf-8", errors="replace").splitlines()
n = int(sys.argv[1])
s = L[n - 1]
print("Atlas sha16", hashlib.sha256(b).hexdigest()[:16], "linhas", len(L), "len linha", len(s))
for i in range(0, len(s), 400):
    print(s[i:i + 400])
for k in ["alcançamos", "núcleo", "bd773db8f98ae64d", "74d57a63726b6b2a", "9d1bfa485cf685a2", "a10dfabd28c0fdfb", "ff65d7499e2ce19e", "5b1fa260893db385", "d540880bfb61cf8b", "89d654be4a703a66"]:
    print(k, "->", k in s)
