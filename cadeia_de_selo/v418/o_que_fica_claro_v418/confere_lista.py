import json, sys, os
base = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v418"
d = json.load(open(os.path.join(base, "PEDRAS_PRS_v418.json"), encoding="utf-8"))
mods = [p["modulo"] for p in d["pedras"]]
print("n pedras:", len(mods))
print("chaves:", list(d.keys()))
lidos = open(os.path.join(base, "o_que_fica_claro_v418", "lidos.txt"), encoding="utf-8").read().split()
print("n lidos:", len(lidos))
print("em lidos e nao em pedras:", sorted(set(lidos) - set(mods)))
print("em pedras e nao em lidos:", sorted(set(mods) - set(lidos)))
ext = json.load(open(os.path.join(base, "o_que_fica_claro_v418", "_extrato.json"), encoding="utf-8"))
ek = list(ext.keys()) if isinstance(ext, dict) else [e.get("modulo") for e in ext]
print("n extrato:", len(ek))
for m in ["OCustoDeUmaAplicacao", "Espelho418.Physics", "Espelho418.NewPR", "Espelho418.Espelhamento", "Espelho418.EspelhamentoNoKernel", "Espelho418.ProbePR", "OEcoEOPisoDosVazios"]:
    print(m, "em pedras:", m in mods, "em extrato:", m in ek)
print("fora_do_candidato:", list(d.get("fora_do_candidato", {}).keys()))
print("sha de pedras com Espelho418:", [(p["modulo"], p["rel"], p["origem"]) for p in d["pedras"] if p["modulo"].startswith("Espelho418")])
