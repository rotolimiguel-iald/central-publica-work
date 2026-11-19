import sys, json, hashlib
# uso: vkh_linhas.py spec.json  ; spec = [[path, ini, fim], ...]
spec = json.load(open(sys.argv[1], encoding="utf-8"))
for path, ini, fim in spec:
    b = open(path, "rb").read()
    t = b.decode("utf-8", errors="replace").split("\n")
    print("=====", path, "sha16", hashlib.sha256(b).hexdigest()[:16], "linhas", len(t))
    for i in range(max(1, ini), min(len(t), fim) + 1):
        print(f"{i:5d}: {t[i-1].rstrip()}")
