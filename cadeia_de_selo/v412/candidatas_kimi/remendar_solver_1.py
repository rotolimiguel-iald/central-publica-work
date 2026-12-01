import io

p = "OSolverGF2.lean"
s = io.open(p, encoding="utf-8").read()

subs = [
# 1. paridade2_mask_xor na direção certa
("""theorem paridade2_mask_xor {n : ℕ} (x a b : Fin n → Bool) :
    paridade2 x (xorPonto a b) = paridade2 x a + paridade2 x b := by
  rw [paridade2_symm, paridade2_symm, paridade2_symm (x := b)]
  exact paridade2_add a b x""",
"""theorem paridade2_mask_xor {n : ℕ} (x a b : Fin n → Bool) :
    paridade2 x (xorPonto a b) = paridade2 x a + paridade2 x b := by
  have h := paridade2_add a b x
  rw [paridade2_symm] at h ⊢
  rw [paridade2_symm] at h
  exact h"""),
# 2. o bitPivo com o predicado direto e as duas especificações
("""/-- [DEF] O bit de pivô: o primeiro bit aceso da máscara. -/
def bitPivo {n : ℕ} (a : Fin n → Bool) : Option (Fin n) :=
  (List.finRange n).find? fun i => a i = true

/-- O bit de pivô está aceso na máscara. (Auxiliar do solver.) -/
theorem bitPivo_spec {n : ℕ} (a : Fin n → Bool) (i : Fin n) (h : bitPivo a = some i) :
    a i = true := by
  unfold bitPivo at h
  exact List.find?_some h

/-- Sem bit de pivô, a máscara é a zero. (Auxiliar do solver.) -/
theorem bitPivo_none_spec {n : ℕ} (a : Fin n → Bool) (h : bitPivo a = none) :
    ∀ i : Fin n, a i = false := by
  unfold bitPivo at h
  intro i
  have hmem : i ∈ List.finRange n := List.mem_finRange i
  by_contra hc
  have h1 : a i = true := by
    cases ha : a i with
    | false => exact absurd ha hc
    | true => rfl
  have := List.find?_eq_none.mp h
  exact this i hmem h1""",
"""/-- [DEF] O bit de pivô: o primeiro bit aceso da máscara. -/
def bitPivo {n : ℕ} (a : Fin n → Bool) : Option (Fin n) :=
  (List.finRange n).find? fun i => a i

/-- O bit de pivô está aceso na máscara. (Auxiliar do solver.) -/
theorem bitPivo_spec {n : ℕ} (a : Fin n → Bool) (i : Fin n) (h : bitPivo a = some i) :
    a i = true :=
  List.find?_some h

/-- Sem bit de pivô, a máscara é a zero. (Auxiliar do solver.) -/
theorem bitPivo_none_spec {n : ℕ} (a : Fin n → Bool) (h : bitPivo a = none) :
    ∀ i : Fin n, a i = false := by
  intro i
  unfold bitPivo at h
  have h2 := (List.find?_eq_none.mp h) i (List.mem_finRange i)
  cases ha : a i with
  | false => rfl
  | true => exact absurd ha h2"""),
]

for i, (a, b) in enumerate(subs, 1):
    n = s.count(a)
    print(f"remendo {i}: {n} ocorrencia(s)")
    assert n == 1, f"remendo {i} nao unico"
    s = s.replace(a, b)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")
