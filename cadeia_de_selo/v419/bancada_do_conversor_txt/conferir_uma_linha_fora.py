# -*- coding: utf-8 -*-
"""conferir_uma_linha_fora.py <candidato novo> <candidato anterior> <texto velho> <texto novo> -- read-only: the two programs have the same
number of lines, exactly one line differs, and that line of the new one is the line of the previous one with the old text replaced by the new
text, once. Exit 0 only then."""
import hashlib
import sys

a = open(sys.argv[2], "rb").read()
b = open(sys.argv[1], "rb").read()
velho, novo = sys.argv[3].encode("utf-8"), sys.argv[4].encode("utf-8")
la, lb = a.split(b"\n"), b.split(b"\n")
print("anterior: %d B, sha16 %s, %d linhas | novo: %d B, sha16 %s, %d linhas" % (
    len(a), hashlib.sha256(a).hexdigest()[:16], len(la), len(b), hashlib.sha256(b).hexdigest()[:16], len(lb)))
if len(la) != len(lb):
    print("RESULTADO: NUMERO DE LINHAS DIFERENTE")
    sys.exit(1)
dif = [i for i in range(len(la)) if la[i] != lb[i]]
print("linhas diferentes:", len(dif), [i + 1 for i in dif[:8]])
ok = len(dif) == 1 and la[dif[0]].count(velho) == 1 and la[dif[0]].replace(velho, novo) == lb[dif[0]] and len(b) - len(a) == len(novo) - len(velho)
print("RESULTADO:", "UMA LINHA SO', E E' A TROCA DECLARADA" if ok else "NAO CONFERE")
sys.exit(0 if ok else 1)
