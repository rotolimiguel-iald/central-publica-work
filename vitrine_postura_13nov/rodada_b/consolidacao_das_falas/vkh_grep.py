import os, re, sys, json
ROOT = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel"
files = []
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d != ".lake"]
    for f in fn:
        if f.endswith(".lean"):
            files.append(os.path.join(dp, f))
print("n_lean", len(files))
pats = json.load(open(sys.argv[1], encoding="utf-8"))
maxshow = int(sys.argv[2]) if len(sys.argv) > 2 else 12
for pat in pats:
    rx = re.compile(pat, re.IGNORECASE)
    hits = []
    for p in files:
        try:
            t = open(p, "rb").read().decode("utf-8", errors="replace").split("\n")
        except Exception as e:
            print("ERRO", p, e); continue
        for i, l in enumerate(t, 1):
            if rx.search(l):
                hits.append((os.path.relpath(p, ROOT), i, l.strip()[:220]))
    print("#####", pat, "->", len(hits))
    for h in hits[:maxshow]:
        print("  ", h[0], h[1], h[2])
