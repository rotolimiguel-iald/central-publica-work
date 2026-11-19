# -*- coding: utf-8 -*-
# So leitura: imprime faixas de linhas de arquivos do kernel, com sha16 do arquivo.
import hashlib, os, sys, json

K = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel"
spec = json.load(open(sys.argv[1], encoding="utf-8"))
for rel, ranges in spec:
    p = os.path.join(K, rel)
    try:
        b = open(p, "rb").read()
    except Exception as e:
        print(f"##### FALHA DE LEITURA {rel}: {e}")
        continue
    lines = b.decode("utf-8", errors="replace").splitlines()
    print(f"##### {rel} ({len(lines)} linhas, sha16 {hashlib.sha256(b).hexdigest()[:16]})")
    for a, z in ranges:
        for i in range(a, min(z, len(lines)) + 1):
            s = lines[i - 1]
            if len(s) > 260:
                s = s[:260] + " [...]"
            print(f"{i:5d}| {s}")
        print("     ---")
