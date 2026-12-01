import io, sys

p = "OLacoDasClausulas.lean"
s = io.open(p, encoding="utf-8").read()

a = "++ [Simbolo.fimC] ++ rest) E\n"
b = "++ [Simbolo.fimC] ++ rest) E []\n"
n1 = s.count(a)
s = s.replace(a, b)

c = "++ [Simbolo.fimC] ++ rest)) [] []\n"
d = "++ [Simbolo.fimC] ++ rest)) [] [] []\n"
n2 = s.count(c)
s = s.replace(c, d)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("ciclos corrigidos:", n1, "| passos de fronteira corrigidos:", n2)
