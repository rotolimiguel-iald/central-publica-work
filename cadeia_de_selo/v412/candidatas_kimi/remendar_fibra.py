import io

p = "AFibraECoclasse.lean"
s = io.open(p, encoding="utf-8").read()

subs = [
# 1. o caso nil do zipAdd_zero_esq sem o length_eq_zero
("""  | zero =>
    intro v hv
    simp [List.length_eq_zero] at hv
    subst hv
    rfl""",
"""  | zero =>
    intro v hv
    cases v with
    | nil => rfl
    | cons c cs => simp at hv"""),
# 2. o ramo do núcleo: o comprimento antes da reescrita, e o invol exato
("""    · simp only [Finset.mem_filter, Finset.mem_univ, true_and]
      rw [leitura2_xor, hx, hx₀, zipAdd_self_zero]
      simp [leitura2, List.length_map]
    · exact xorPonto_invol x x₀ ▸ rfl""",
"""    · simp only [Finset.mem_filter, Finset.mem_univ, true_and]
      have hlen : vals.length = axes.length := by rw [← hx₀]; simp [leitura2]
      rw [leitura2_xor, hx, hx₀, zipAdd_self_zero, hlen]
    · exact xorPonto_invol x x₀"""),
# 3. o ramo da imagem: o zipAdd_zero_esq com os argumentos
("""    rw [← hkx, leitura2_xor, hk, hx₀]
    rw [zipAdd_zero_esq]
    simp [leitura2, List.length_map]""",
"""    have hlen : vals.length = axes.length := by rw [← hx₀]; simp [leitura2]
    rw [← hkx, leitura2_xor, hk, hx₀, zipAdd_zero_esq _ _ hlen]"""),
]

for i, (a, b) in enumerate(subs, 1):
    n = s.count(a)
    print(f"remendo {i}: {n} ocorrencia(s)")
    assert n == 1, f"remendo {i} nao unico"
    s = s.replace(a, b)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")
