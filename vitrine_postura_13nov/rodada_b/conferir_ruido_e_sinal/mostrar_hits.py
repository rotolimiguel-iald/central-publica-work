# -*- coding: utf-8 -*-
"""Mostra as linhas de um ou mais termos da saida da busca. Uso: mostrar_hits.py termo [termo...] [--filtro regex] [--excluir regex]"""
import json, os, sys, re
D = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(D, "busca_kernel_por_palavra_saida.json"), encoding="utf-8"))
args = sys.argv[1:]
filt = None; excl = None
if "--filtro" in args:
    i = args.index("--filtro"); filt = re.compile(args[i+1], re.I); del args[i:i+2]
if "--excluir" in args:
    i = args.index("--excluir"); excl = re.compile(args[i+1], re.I); del args[i:i+2]
for k in args:
    print("=====", k)
    for h in data["hits"][k]:
        s = f'{h["f"]}:{h["l"]}: {h["t"]}'
        if filt and not filt.search(s):
            continue
        if excl and excl.search(s):
            continue
        print(s)
