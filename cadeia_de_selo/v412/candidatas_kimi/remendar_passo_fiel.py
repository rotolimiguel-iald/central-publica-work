import io

p = "OPassoFiel.lean"
s = io.open(p, encoding="utf-8").read()

subs = [
# 1. o parêntese a mais no hAPI da terminação genérica
("""          ∃ y : Fin n → Bool, passo2 φ S leu x = (sombraDe (l :: C') :: leu, y)))
    (x : Fin n → Bool) :
    passo2 φ S (descerGenerico passo2 φ S φ.length ([], x)).1""",
"""          ∃ y : Fin n → Bool, passo2 φ S leu x = (sombraDe (l :: C') :: leu, y))
    (x : Fin n → Bool) :
    passo2 φ S (descerGenerico passo2 φ S φ.length ([], x)).1"""),
# 2. o y explícito no ramo de movimento da API do passo fiel
("""        · exact Or.inr ⟨l, C', List.mem_of_find?_eq_some h, hs, _,
            by simp [passoFiel, h, hs, hf]⟩""",
"""        · exact Or.inr ⟨l, C', List.mem_of_find?_eq_some h, hs, virar l.var x,
            by simp [passoFiel, h, hs, hf]⟩"""),
# 3. a instanciação com φ S no lema da API
("""  a_descida_generica_estaciona passoFiel φ S passoFiel_ou_estaciona_ou_cresce x""",
"""  a_descida_generica_estaciona passoFiel φ S (passoFiel_ou_estaciona_ou_cresce φ S) x"""),
]

for i, (a, b) in enumerate(subs, 1):
    n = s.count(a)
    print(f"remendo {i}: {n} ocorrencia(s)")
    assert n == 1, f"remendo {i} nao unico"
    s = s.replace(a, b)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")
