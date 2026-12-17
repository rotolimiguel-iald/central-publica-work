import json, os
base = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v418"
d = json.load(open(os.path.join(base, "PEDRAS_PRS_v418.json"), encoding="utf-8"))
mods = [p["modulo"] for p in d["pedras"]]
ordem = d["na_ordem_de_dependencia"]
print("tipo ordem:", type(ordem).__name__, "len:", len(ordem))
print("ordem - pedras:", sorted(set(ordem) - set(mods)))
print("pedras - ordem:", sorted(set(mods) - set(ordem)))
print("contrato:", json.dumps(d["contrato"], ensure_ascii=False)[:1500])
print("quando:", d["quando"])
print("instantaneo:", json.dumps(d["instantaneo"], ensure_ascii=False)[:600])
print("cabecas:", json.dumps(d["cabecas"], ensure_ascii=False)[:600])
print("operador_no_sentido_matematico:", json.dumps(d["operador_no_sentido_matematico"], ensure_ascii=False)[:600])
print("pedras por origem:", {o: sum(1 for p in d["pedras"] if p["origem"] == o) for o in sorted(set(p["origem"] for p in d["pedras"]))})
# sources of the 5 outside
for m in d["fora_do_candidato"]:
    print("fora:", m, "->", d["fora_do_candidato"][m][:300])
