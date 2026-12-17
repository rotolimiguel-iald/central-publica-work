import sys
# uso: tira_item.py <arquivo> <prefixo-da-linha-a-tirar>
# tira a linha que comeca pelo prefixo (exatamente uma) e confere o tamanho antes e depois
p, pref = sys.argv[1], sys.argv[2]
raw = open(p, "rb").read()
txt = raw.decode("utf-8")
linhas = txt.split("\n")
alvo = [i for i, l in enumerate(linhas) if l.startswith(pref)]
if len(alvo) != 1:
    print("ERRO: achei", len(alvo), "linhas com o prefixo")
    sys.exit(1)
i = alvo[0]
print("tirando a linha", i + 1, "com", len(linhas[i]), "caracteres")
novo = "\n".join(linhas[:i] + linhas[i + 1:])
open(p + ".tmp", "wb").write(novo.encode("utf-8"))
import os
os.replace(p + ".tmp", p)
print("antes", len(raw), "bytes; depois", len(novo.encode("utf-8")), "bytes")
