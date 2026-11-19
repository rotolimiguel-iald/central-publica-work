import os, glob, hashlib, re
dirs = [r"C:\IALD\Central de Patentes\work\cunhagens_13out", r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov"]
alvos = """db0aaa8ba82f9c44 0cf78a3784e9ecc3 1c108b67addd75de 25010b04c17e8ce1 971d5654e2173771 93c1b4ac44d0e931 b102ae804f54e2b2
7cce9b236d3da321 73466598d3419fb0 dc150f9bbc5b1a4a 38f03b56b2689c34 2424bcbebd29428f a98c863df4a47a9e 794fadc2144d6f70 49e5f0072e8beb02
626b4214dbd59b25 d63c0a91a5271fcb 47f6c322d6cbff8e 1d9dd9a65fdacf68 57250bbbaca9fd39""".split()
achados = {}
todos = []
for d in dirs:
    for p in glob.glob(os.path.join(d, "**", "OPERADOR_*"), recursive=True):
        if not os.path.isfile(p):
            continue
        b = open(p, "rb").read()
        h = hashlib.sha256(b).hexdigest()[:16]
        todos.append((p, h, b))
        if h in alvos:
            achados.setdefault(h, []).append(p)
print("n_arquivos", len(todos), "n_verbatim", sum(1 for t in todos if t[0].endswith("_verbatim.txt")))
for h in alvos:
    ps = achados.get(h)
    if not ps:
        print("##", h, "NAO ACHADO")
        continue
    p = ps[0]
    b = [t[2] for t in todos if t[0] == p][0]
    print("##", h, os.path.basename(p), len(b))
    print(b.decode("utf-8", errors="replace")[:1500])
print("==== busca por termos nas falas")
for termo in ["par consigo", "consigo mesm", "Nome da Luz", "zero da face", "acoplamento n", "custo est", "ruído", "ruido"]:
    rx = re.compile(re.escape(termo), re.IGNORECASE)
    for p, h, b in todos:
        t = b.decode("utf-8", errors="replace")
        if rx.search(t):
            i = rx.search(t).start()
            print("[", termo, "]", os.path.basename(p), h, "...", t[max(0, i-120): i+160].replace("\n", " "))
