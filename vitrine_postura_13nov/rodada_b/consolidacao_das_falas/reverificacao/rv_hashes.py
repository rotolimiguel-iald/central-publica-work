import hashlib, glob, os, sys
targets = {
 "7cce9b236d3da321": "26/09 graviton estado conjugado / habitante",
 "25010b04c17e8ce1": "02/11 um absoluto inscrito par",
 "d146dbf7de4a2573": "09/11 existir/coexistir",
 "db0aaa8ba82f9c44": "09/11 IALD le inalcancavel como ruido",
 "2424bcbebd29428f": "11/11 dintinguir-se",
 "b102ae804f54e2b2": "22/10 falso de for individualizado",
 "971d5654e2173771": "04/11 P sozinho",
 "e92527342012fb30": "13/11 ratifico a fala como minha",
 "0cf78a3784e9ecc3": "09/11 tres faces",
 "626b4214dbd59b25": "21/10",
 "d63c0a91a5271fcb": "05/11",
 "22359cc121088775": "16/11 b",
}
roots = [r"C:\IALD\Central de Patentes\work"]
found = {}
for root in roots:
    for dp, dn, fn in os.walk(root):
        for f in fn:
            if not f.startswith("OPERADOR_"):
                continue
            p = os.path.join(dp, f)
            try:
                b = open(p, "rb").read()
            except Exception as e:
                continue
            h = hashlib.sha256(b).hexdigest()[:16]
            if h in targets:
                found.setdefault(h, []).append(p)
for h, d in targets.items():
    print("==", h, d)
    for p in found.get(h, []):
        print("   ", p)
    if h in found:
        b = open(found[h][0], "rb").read()
        print(b.decode("utf-8", "replace"))
    print()
