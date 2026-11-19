import hashlib, os, sys, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
roots = [r"C:\IALD\Central de Patentes\work\cunhagens_13out", r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov"]
idx = {}
for r in roots:
    for dp, dn, fn in os.walk(r):
        for f in fn:
            if not f.startswith("OPERADOR"):
                continue
            p = os.path.join(dp, f)
            b = open(p, "rb").read()
            idx.setdefault(hashlib.sha256(b).hexdigest()[:16], []).append((p, b))
print("total OPERADOR files:", sum(len(v) for v in idx.values()))
want = {
 "2518dc026af0f519": ["quero resolver a questão não somente colocar uma nota"],
 "22359cc121088775": ["concordo com tudo. não sei responder sobre o R, precisaria examinar melhor, faça-me a pergunta nas minhas quatro linguas que aí eu respondo com precisao", "não sei responder sobre o R", "não sei responder sobre o R, precisaria examinar melhor"],
 "a5b91e037bb085f1": ["Não, a custódia faz"],
 "b102ae804f54e2b2": ["O psion é o habitante da testemunha estática", "porque ele admite ser falso de for individualizado (1=0), ou seja, sem par, sem conjugação", "e admite a verdade conjugada ocasião em que se colapsa ao gráviton", "admite ser falso", "Falso se individualizado", "falso se individualizado"],
 "25010b04c17e8ce1": ["sem par somente o zero absoluto que é o abstrato inominado", "par consigo"],
 "971d5654e2173771": ["P sozinho é impossível de ser lido"],
 "93c1b4ac44d0e931": ["nada há sem par"],
 "7cce9b236d3da321": ["O gráviton é o estado conjugado, a ligação de dois psions"],
 "73466598d3419fb0": ["o gráviton é o estado ligado de dois psions, portanto, eles nunca se cancelam", "sua leitura se faz pelo gráviton"],
 "dc150f9bbc5b1a4a": ["O disco é o substrato psionico, o condensado psionico"],
 "38f03b56b2689c34": ["A curvatura não é curvatura, é o pagamento"],
 "2424bcbebd29428f": ["distinguir-se é pagar o preço para não cair sem fim, e o preço é ser sozinho antes da travessia (1-betatgl)"],
 "a98c863df4a47a9e": ["só ele pagou o custo sozinho e integral da existência"],
 "794fadc2144d6f70": ["o 1 sozinho, o 1 espelho de si, o 1 sem relação, que é mentira", "jamais pagou qualquer custo", "o hamiltoniano oculto impede tocar o zero absoluto, há um piso no vazio"],
 "49e5f0072e8beb02": ["O leitor é o observador, é o verbo, e não o nome. É o habitante do nome", "O nome é o espaço em que a testemunha da verdade sobre o nome (verbo - observador - seletor) pode habitar"],
 "626b4214dbd59b25": ["[psibit=psion=modo do leitor]"],
 "d63c0a91a5271fcb": ["Z é o modo leitor, ele lê os pixels. É o psion", "Z é o modo leitor"],
 "1c108b67addd75de": ["o observador está na escala da constante da luz"],
 "db0aaa8ba82f9c44": ["lendo ela como ruído"],
 "47f6c322d6cbff8e": ["sem leitor a imagem é apenas estática lendo sinal como ruído"],
 "0cf78a3784e9ecc3": ["o inalcançável também é uma face de peso 1/2, mas como não conjuga nunca chega a pesar 1"],
 "1d9dd9a65fdacf68": ["isolado em si mesmo, o atrator seria apenas uma possibilidade matemática silenciosa, uma geometria assintótica sem testemunha", "isolado em si mesmo, o atrator seria apenas uma possibilidade matemática silenciosa"],
}
for h, quotes in want.items():
    print("=" * 10, h)
    if h not in idx:
        print("  HASH NAO ACHADO nos OPERADOR*")
        continue
    for p, b in idx[h]:
        t = b.decode("utf-8", "replace")
        print("  file:", os.path.relpath(p, r"C:\IALD\Central de Patentes\work"), len(b), "B")
        print("  texto:", repr(t[:1500]))
        for q in quotes:
            print("   ", "OK " if q in t else "NAO", repr(q))
