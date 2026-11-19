import hashlib, os, sys, glob, datetime
sys.stdout.reconfigure(encoding="utf-8")
dirs = [r"C:\IALD\Central de Patentes\work\cunhagens_13out",
        r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov"]
idx = {}
for d in dirs:
    for root, _, fs in os.walk(d):
        for f in fs:
            if "OPERADOR_" in f and (f.endswith(".txt") or f.endswith(".md")):
                p = os.path.join(root, f)
                b = open(p, "rb").read()
                idx.setdefault(hashlib.sha256(b).hexdigest()[:16], []).append(p)
print("indexed", sum(len(v) for v in idx.values()), "files")

pairs = [
 ("b102ae804f54e2b2", ["O psion é o habitante da testemunha estática", "porque ele admite ser falso de for individualizado (1=0), ou seja, sem par, sem conjugação", "e admite a verdade conjugada ocasião em que se colapsa ao gráviton", "falso"]),
 ("7cce9b236d3da321", ["O gráviton é o estado conjugado, a ligação de dois psions"]),
 ("73466598d3419fb0", ["o gráviton é o estado ligado de dois psions, portanto, eles nunca se cancelam", "sua leitura se faz pelo gráviton"]),
 ("25010b04c17e8ce1", ["sem par somente o zero absoluto que é o abstrato inominado", "par consigo", "consigo"]),
 ("971d5654e2173771", ["P sozinho é impossível de ser lido"]),
 ("93c1b4ac44d0e931", ["nada há sem par"]),
 ("dc150f9bbc5b1a4a", ["O disco é o substrato psionico, o condensado psionico"]),
 ("38f03b56b2689c34", ["A curvatura não é curvatura, é o pagamento"]),
 ("2424bcbebd29428f", ["distinguir-se é pagar o preço para não cair sem fim, e o preço é ser sozinho antes da travessia (1-betatgl)"]),
 ("a98c863df4a47a9e", ["só ele pagou o custo sozinho e integral da existência"]),
 ("794fadc2144d6f70", ["o 1 sozinho, o 1 espelho de si, o 1 sem relação, que é mentira", "jamais pagou qualquer custo", "o hamiltoniano oculto impede tocar o zero absoluto, há um piso no vazio"]),
 ("49e5f0072e8beb02", ["O leitor é o observador, é o verbo, e não o nome. É o habitante do nome", "O nome é o espaço em que a testemunha da verdade sobre o nome (verbo - observador - seletor) pode habitar"]),
 ("626b4214dbd59b25", ["[psibit=psion=modo do leitor]"]),
 ("d63c0a91a5271fcb", ["Z é o modo leitor", "É o psion"]),
 ("1c108b67addd75de", ["o observador está na escala da constante da luz"]),
 ("db0aaa8ba82f9c44", ["lendo ela como ruído"]),
 ("47f6c322d6cbff8e", ["sem leitor a imagem é apenas estática lendo sinal como ruído"]),
 ("0cf78a3784e9ecc3", ["o inalcançável também é uma face de peso 1/2, mas como não conjuga nunca chega a pesar 1"]),
 ("1d9dd9a65fdacf68", ["isolado em si mesmo, o atrator seria apenas uma possibilidade matemática silenciosa, uma geometria assintótica sem testemunha"]),
]
for sh, qs in pairs:
    ps = idx.get(sh)
    print("=" * 70)
    print(sh, "->", [os.path.basename(p) for p in ps] if ps else "NAO ACHADO")
    if not ps:
        continue
    b = open(ps[0], "rb").read()
    t = b.decode("utf-8", errors="replace")
    st = os.stat(ps[0])
    print("size", len(b), "mtime", datetime.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M"))
    for q in qs:
        i = t.find(q)
        print("  [%s] %r" % ("OK" if i >= 0 else "FALTA", q))
        if i >= 0:
            print("     ctx:", repr(t[max(0, i-150): i+len(q)+150]))
