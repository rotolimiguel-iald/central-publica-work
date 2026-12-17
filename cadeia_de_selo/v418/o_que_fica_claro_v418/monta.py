import sys, os
# uso: monta.py <saida> <parte1> <parte2> ...
# junta as partes na ordem dada; entre partes garante exatamente uma linha em branco; fim com uma quebra de linha
saida = sys.argv[1]
partes = sys.argv[2:]
blocos = []
for p in partes:
    t = open(p, "rb").read().decode("utf-8").replace("\r\n", "\n").strip("\n")
    blocos.append(t)
texto = "\n\n".join(blocos) + "\n"
tmp = saida + ".tmp"
open(tmp, "wb").write(texto.encode("utf-8"))
os.replace(tmp, saida)
print("escrito", saida, len(texto.encode("utf-8")), "bytes;", texto.count("\n## "), "secoes;", texto.count("\n- **"), "itens")
