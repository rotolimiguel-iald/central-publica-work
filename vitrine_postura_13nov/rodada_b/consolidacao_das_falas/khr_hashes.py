import glob, hashlib, os, sys
# so leitura: calcula sha16 dos verbatim do operador e procura os citados
dirs = [r"C:\IALD\Central de Patentes\work\cunhagens_13out", r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov"]
want = {
 "db0aaa8ba82f9c44": "lendo ela como ru",
 "47f6c322d6cbff8e": "sem leitor",
 "971d5654e2173771": "sozinho",
 "93c1b4ac44d0e931": "sem par",
 "794fadc2144d6f70": "sozinho",
 "2424bcbebd29428f": "sozinho",
 "a98c863df4a47a9e": "sozinho",
 "1c108b67addd75de": "constante da luz",
 "d63c0a91a5271fcb": "modo leitor",
 "626b4214dbd59b25": "modo do leitor",
 "dc150f9bbc5b1a4a": "condensado",
 "38f03b56b2689c34": "pagamento",
 "7cce9b236d3da321": "psions",
 "73466598d3419fb0": "psions",
 "b102ae804f54e2b2": "habitante",
 "1d9dd9a65fdacf68": "silenciosa",
 "49e5f0072e8beb02": "habitante",
}
found = {}
n = 0
for d in dirs:
    for p in glob.glob(os.path.join(d, "**", "OPERADOR_*verbatim.txt"), recursive=True):
        n += 1
        b = open(p, "rb").read()
        h = hashlib.sha256(b).hexdigest()[:16]
        if h in want:
            t = b.decode("utf-8", errors="replace")
            k = want[h]
            i = t.find(k)
            found[h] = (os.path.basename(p), len(b), i >= 0, t[max(0, i - 120): i + 160].replace("\n", " ") if i >= 0 else t[:200].replace("\n", " "))
print("n_verbatim", n)
for h in want:
    print(h, found.get(h, "NAO ACHADO"))
    print()
