import json, os
OUT = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v418\o_que_fica_claro_v418"
old = {r["modulo"]: r for r in json.load(open(os.path.join(OUT, "_extrato_14h39.json"), encoding="utf-8"))}
new = {r["modulo"]: r for r in json.load(open(os.path.join(OUT, "_extrato.json"), encoding="utf-8"))}
print("antigo:", len(old), "novo:", len(new))
print("saiu:", sorted(set(old) - set(new)))
print("entrou:", sorted(set(new) - set(old)))
mudou = []
for m in sorted(set(old) & set(new)):
    o, n = old[m], new[m]
    d = []
    if o["size"] != n["size"]:
        d.append("size %d->%d" % (o["size"], n["size"]))
    if o["header"] != n["header"]:
        d.append("header")
    if o["thms"] != n["thms"]:
        d.append("thms +%s -%s" % (sorted(set(n["thms"]) - set(o["thms"])), sorted(set(o["thms"]) - set(n["thms"]))))
    if o["defs"] != n["defs"]:
        d.append("defs")
    if d:
        mudou.append((m, d))
print("modulos com mudanca:", len(mudou))
for m, d in mudou:
    print(" ", m, "|", "; ".join(d)[:600])
