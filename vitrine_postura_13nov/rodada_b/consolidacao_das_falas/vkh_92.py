import hashlib
p = r"C:\IALD\Artigo\MCMC_V2_RAZAO\92_o_psion_e_o_graviton.py"
b = open(p, "rb").read()
print("sha16", hashlib.sha256(b).hexdigest()[:16], len(b))
t = b.decode("utf-8", errors="replace").split("\n")
for rng in [(1, 45), (148, 160)]:
    for i in range(rng[0], min(len(t), rng[1]) + 1):
        print(f"{i:4d}: {t[i-1].rstrip()[:240]}")
    print("---")
