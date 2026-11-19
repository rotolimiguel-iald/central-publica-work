# -*- coding: utf-8 -*-
# So leitura: procura textos nos OPERADOR_*verbatim*.txt de cunhagens_13out e de vitrine_postura_13nov; imprime nome, tamanho, sha16 e sha256.
import glob, os, hashlib, sys
pastas = [r"C:\IALD\Central de Patentes\work\cunhagens_13out", r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov"]
arqs = []
for d in pastas:
    arqs += glob.glob(os.path.join(d, "OPERADOR_*verbatim*.txt"))
print("arquivos:", len(arqs))
for k in sys.argv[1:]:
    print(f"== «{k}»")
    n = 0
    for p in arqs:
        b = open(p, "rb").read()
        t = b.decode("utf-8", errors="replace")
        i = t.find(k)
        if i >= 0:
            n += 1
            h = hashlib.sha256(b).hexdigest()
            print(f"  {os.path.basename(p)} ({len(b)} B) sha16 {h[:16]}")
            print("    ...", t[max(0, i - 120): i + len(k) + 160].replace("\n", " "), "...")
    print("  total:", n)
