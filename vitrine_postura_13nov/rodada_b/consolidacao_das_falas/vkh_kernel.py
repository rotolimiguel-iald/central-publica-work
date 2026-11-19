import os, sys, json, hashlib
ROOT = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel"
idx = {}
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d != ".lake"]
    for f in fn:
        if f.endswith(".lean"):
            idx.setdefault(f[:-5], []).append(os.path.join(dp, f))
spec = json.load(open(sys.argv[1], encoding="utf-8"))
for name, ranges in spec:
    ps = idx.get(name)
    if not ps:
        print("=====", name, "NAO ACHADO")
        continue
    for p in ps:
        b = open(p, "rb").read()
        t = b.decode("utf-8", errors="replace").split("\n")
        print("=====", os.path.relpath(p, ROOT), "sha16", hashlib.sha256(b).hexdigest()[:16], "linhas", len(t))
        for ini, fim in ranges:
            for i in range(max(1, ini), min(len(t), fim) + 1):
                print(f"{i:5d}: {t[i-1].rstrip()}")
            print("  ---")
