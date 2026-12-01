import io

p = "AMorteEARessurreicao.lean"
s = io.open(p, encoding="utf-8").read()

a = """    simp only [serveEspectro2, List.all_cons, List.map_cons]
    rw [hcons, Bool.and_eq_true, beq_iff_eq, ih]"""
b = """    have ih' : (S'.all fun e => paridade2 x e.1 == e.2) = true ↔
        leitura2 (S'.map Prod.fst) x = S'.map Prod.snd := ih
    simp only [serveEspectro2, List.all_cons, List.map_cons]
    rw [hcons, Bool.and_eq_true, beq_iff_eq, ih']"""

assert s.count(a) == 1
s = s.replace(a, b)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")
