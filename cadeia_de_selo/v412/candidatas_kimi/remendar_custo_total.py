import io

p = "OLacoDasClausulas.lean"
s = io.open(p, encoding="utf-8").read()

a = """  | cons C Cs' ih =>
    simp [List.map_cons, List.sum_cons, List.flatten_cons, List.map_append, List.sum_append,
      List.length_append, List.length_cons, soma_custoLiteral C, comprimento_da_clausula C, ih]
    omega"""
b = """  | cons C Cs' ih =>
    rw [List.map_cons, List.sum_cons, soma_custoLiteral C, comprimento_da_clausula C, ih]
    simp only [List.flatten_cons, List.map_append, List.sum_append, List.length_append, List.length_cons]
    omega"""
assert s.count(a) == 1, f"alvo nao unico: {s.count(a)}"
s = s.replace(a, b)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")
