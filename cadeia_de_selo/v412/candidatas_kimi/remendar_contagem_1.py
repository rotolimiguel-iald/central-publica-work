import io

p = "AContagemDasMortes.lean"
s = io.open(p, encoding="utf-8").read()

subs = [
# 1. o fechamento aritmético da medida da cadeia
("""    have hlen : (S₀ ++ [(a, v)]).length = S₀.length + 1 := by simp
    rw [hlen, pow_succ]
    omega""",
"""    have hlen : (S₀ ++ [(a, v)]).length = S₀.length + 1 := by simp
    rw [hlen, pow_succ]
    have hnonlin :
        (Finset.univ.filter fun x => serveEspectro2 x (S₀ ++ [(a, v)]) = true).card
          * (2 ^ S₀.length * 2)
          = (2 * (Finset.univ.filter fun x => serveEspectro2 x (S₀ ++ [(a, v)]) = true).card)
            * 2 ^ S₀.length := by ring
    rw [hnonlin, hmeio, hih]"""),
# 2. a cota: a forma certa do le_mul_of_pos_left e do le_of_eq
("""  have h2 : 2 ^ S.length ≤ 2 ^ n := by
    have hle := Nat.le_mul_of_pos_left hpos (2 ^ S.length)
    omega
  exact (Nat.pow_le_pow_iff_right (by norm_num)).mp h2""",
"""  have h2 : 2 ^ S.length ≤ 2 ^ n :=
    (Nat.le_mul_of_pos_left (2 ^ S.length) hpos).trans (le_of_eq hmede)
  exact (Nat.pow_le_pow_iff_right (by norm_num)).mp h2"""),
# 3. limpar o aviso do card_cubo
("""    rw [huniv]
    simp [card_cubo, Finset.card_univ]""",
"""    rw [huniv]
    simp [Finset.card_univ]"""),
]

for i, (a, b) in enumerate(subs, 1):
    n = s.count(a)
    print(f"remendo {i}: {n} ocorrencia(s)")
    assert n == 1, f"remendo {i} nao unico"
    s = s.replace(a, b)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")
