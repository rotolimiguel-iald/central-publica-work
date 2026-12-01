import io

p = "ADualidade.lean"
s = io.open(p, encoding="utf-8").read()

subs = [
# 1. o map_smul' fecha com simp (o RingHom.id)
("""    apply Finset.sum_congr rfl
    intro i _
    rw [Pi.smul_apply, smul_eq_mul, mul_assoc]""",
"""    apply Finset.sum_congr rfl
    intro i _
    simp [Pi.smul_apply, smul_eq_mul, mul_assoc, RingHom.id_apply]"""),
# 2. o helper do zero antes do xorComb_de_iniciado
("""/-- O xor dobrado com início: dobrar a partir de `b` é o xor de `b` com a dobra pura. (Auxiliar da
extração.) -/
theorem xorComb_de_iniciado {n : ℕ} (b : Fin n → Bool) (l : List (Fin n → Bool)) :
    l.foldl xorPonto b = xorPonto b (l.foldl xorPonto (fun _ => false)) := by
  induction l generalizing b with
  | nil =>
    ext i
    show b i = (b i != false)
    cases hb : b i <;> decide
  | cons a ax ih =>
    simp only [List.foldl_cons]
    rw [ih, ih]
    ext i
    simp only [xorPonto]
    cases hb : b i <;> cases ha : a i <;> cases hF : (ax.foldl xorPonto (fun _ => false)) i <;> simp_all""",
"""/-- O ponto zero é neutro no xor. (Auxiliar da extração.) -/
theorem xorPonto_zero {n : ℕ} (x : Fin n → Bool) : xorPonto x (fun _ => false) = x := by
  ext i
  show (x i != false) = x i
  cases hx : x i <;> decide

/-- O xor dobrado com início: dobrar a partir de `b` é o xor de `b` com a dobra pura. (Auxiliar da
extração.) -/
theorem xorComb_de_iniciado {n : ℕ} (b : Fin n → Bool) (l : List (Fin n → Bool)) :
    l.foldl xorPonto b = xorPonto b (l.foldl xorPonto (fun _ => false)) := by
  induction l generalizing b with
  | nil => exact (xorPonto_zero b).symm
  | cons a ax ih =>
    simp only [List.foldl_cons]
    rw [ih, ih]
    ext i
    simp only [xorPonto]
    cases hb : b i <;> cases ha : a i <;> cases hF : (ax.foldl xorPonto (fun _ => false)) i <;> decide"""),
# 3. a injeção final com revert
("""  have hm : m = a := by
    have h1 : comoVetor m = comoVetor a := funcDe_inj _ _ hfunc.symm
    ext i
    have h2 := congrFun h1 i
    unfold comoVetor at h2
    cases hm2 : m i <;> cases ha2 : a i
    · rfl
    · exact absurd h2 (by decide)
    · exact absurd h2 (by decide)
    · rfl""",
"""  have hm : m = a := by
    have h1 : comoVetor m = comoVetor a := funcDe_inj _ _ hfunc.symm
    ext i
    have h2 := congrFun h1 i
    unfold comoVetor at h2
    revert h2
    cases hm2 : m i <;> cases ha2 : a i
    · intro _; rfl
    · intro h2; exact absurd h2 (by decide)
    · intro h2; exact absurd h2 (by decide)
    · intro _; rfl"""),
# 4. o hfin com a rota do Finset
("""  have hfin : FiniteDimensional (ZMod 2) Φ := by
    apply Module.Finite.span_of_finite
    exact (Set.finite_mem_list axes).image _""",
"""  haveI : FiniteDimensional (ZMod 2) Φ := by
    apply FiniteDimensional.span_of_finite
    have h1 : {m : Fin n → Bool | m ∈ axes} = ↑(List.toFinset axes) := by
      ext m
      simp [List.mem_toFinset]
    rw [h1]
    exact (List.toFinset axes).finite_toSet.image _"""),
]

for i, (a, b) in enumerate(subs, 1):
    n = s.count(a)
    print(f"remendo {i}: {n} ocorrencia(s)")
    assert n == 1, f"remendo {i} nao unico"
    s = s.replace(a, b)

io.open(p, encoding="utf-8").read()

subs = [
# 1. o map_smul' fecha com simp (o RingHom.id)
("""    apply Finset.sum_congr rfl
    intro i _
    rw [Pi.smul_apply, smul_eq_mul, mul_assoc]""",
"""    apply Finset.sum_congr rfl
    intro i _
    simp [Pi.smul_apply, smul_eq_mul, mul_assoc, RingHom.id_apply]"""),
# 2. o helper do zero antes do xorComb_de_iniciado
("""/-- O xor dobrado com início: dobrar a partir de `b` é o xor de `b` com a dobra pura. (Auxiliar da
extração.) -/
theorem xorComb_de_iniciado {n : ℕ} (b : Fin n → Bool) (l : List (Fin n → Bool)) :
    l.foldl xorPonto b = xorPonto b (l.foldl xorPonto (fun _ => false)) := by
  induction l generalizing b with
  | nil =>
    ext i
    show b i = (b i != false)
    cases hb : b i <;> decide
  | cons a ax ih =>
    simp only [List.foldl_cons]
    rw [ih, ih]
    ext i
    simp only [xorPonto]
    cases hb : b i <;> cases ha : a i <;> cases hF : (ax.foldl xorPonto (fun _ => false)) i <;> simp_all""",
"""/-- O ponto zero é neutro no xor. (Auxiliar da extração.) -/
theorem xorPonto_zero {n : ℕ} (x : Fin n → Bool) : xorPonto x (fun _ => false) = x := by
  ext i
  show (x i != false) = x i
  cases hx : x i <;> decide

/-- O xor dobrado com início: dobrar a partir de `b` é o xor de `b` com a dobra pura. (Auxiliar da
extração.) -/
theorem xorComb_de_iniciado {n : ℕ} (b : Fin n → Bool) (l : List (Fin n → Bool)) :
    l.foldl xorPonto b = xorPonto b (l.foldl xorPonto (fun _ => false)) := by
  induction l generalizing b with
  | nil => exact (xorPonto_zero b).symm
  | cons a ax ih =>
    simp only [List.foldl_cons]
    rw [ih, ih]
    ext i
    simp only [xorPonto]
    cases hb : b i <;> cases ha : a i <;> cases hF : (ax.foldl xorPonto (fun _ => false)) i <;> decide"""),
# 3. a injeção final com revert
("""  have hm : m = a := by
    have h1 : comoVetor m = comoVetor a := funcDe_inj _ _ hfunc.symm
    ext i
    have h2 := congrFun h1 i
    unfold comoVetor at h2
    cases hm2 : m i <;> cases ha2 : a i
    · rfl
    · exact absurd h2 (by decide)
    · exact absurd h2 (by decide)
    · rfl""",
"""  have hm : m = a := by
    have h1 : comoVetor m = comoVetor a := funcDe_inj _ _ hfunc.symm
    ext i
    have h2 := congrFun h1 i
    unfold comoVetor at h2
    revert h2
    cases hm2 : m i <;> cases ha2 : a i
    · intro _; rfl
    · intro h2; exact absurd h2 (by decide)
    · intro h2; exact absurd h2 (by decide)
    · intro _; rfl"""),
# 4. o hfin com a rota do Finset
("""  have hfin : FiniteDimensional (ZMod 2) Φ := by
    apply Module.Finite.span_of_finite
    exact (Set.finite_mem_list axes).image _""",
"""  haveI : FiniteDimensional (ZMod 2) Φ := by
    apply FiniteDimensional.span_of_finite
    have h1 : {m : Fin n → Bool | m ∈ axes} = ↑(List.toFinset axes) := by
      ext m
      simp [List.mem_toFinset]
    rw [h1]
    exact (List.toFinset axes).finite_toSet.image _"""),
]

for i, (a, b) in enumerate(subs, 1):
    n = s.count(a)
    print(f"remendo {i}: {n} ocorrencia(s)")
    assert n == 1, f"remendo {i} nao unico"
    s = s.replace(a, b)

# 5. os dois push_neg, manuais
a5a = """    by_contra hnao
    push_neg at hnao
    have hzero : ∀ k : Fin n → Bool, leitura2 axes k = List.replicate axes.length 0 →
        paridade2 k a = 0 := by
      intro k hk
      have hlen : vals.length = axes.length := by rw [← hx₀]; exact leitura2_length axes x₀
      have hcom : leitura2 axes (xorPonto k x₀) = vals := by
        rw [leitura2_xor, hk, hx₀, zipAdd_zero_esq _ _ hlen]
      have hpar := hnao (xorPonto k x₀) hcom"""
b5a = """    by_contra hnao
    have hnao' : ∀ x : Fin n → Bool, leitura2 axes x = vals → paridade2 x a ≠ 1 := by
      intro x hx hp
      exact hnao ⟨x, hx, hp⟩
    have hzero : ∀ k : Fin n → Bool, leitura2 axes k = List.replicate axes.length 0 →
        paridade2 k a = 0 := by
      intro k hk
      have hlen : vals.length = axes.length := by rw [← hx₀]; exact leitura2_length axes x₀
      have hcom : leitura2 axes (xorPonto k x₀) = vals := by
        rw [leitura2_xor, hk, hx₀, zipAdd_zero_esq _ _ hlen]
      have hpar := hnao' (xorPonto k x₀) hcom"""
assert s.count(a5a) == 1
s = s.replace(a5a, b5a)

a5b = """    by_contra hnao
    push_neg at hnao
    have hzero : ∀ k : Fin n → Bool, leitura2 axes k = List.replicate axes.length 0 →
        paridade2 k a = 0 := by
      intro k hk
      have hlen : vals.length = axes.length := by rw [← hx₀]; exact leitura2_length axes x₀
      have hcom : leitura2 axes (xorPonto k x₀) = vals := by
        rw [leitura2_xor, hk, hx₀, zipAdd_zero_esq _ _ hlen]
      have hpar := hnao (xorPonto k x₀) hcom"""
b5b = """    by_contra hnao
    have hnao' : ∀ x : Fin n → Bool, leitura2 axes x = vals → paridade2 x a ≠ 0 := by
      intro x hx hp
      exact hnao ⟨x, hx, hp⟩
    have hzero : ∀ k : Fin n → Bool, leitura2 axes k = List.replicate axes.length 0 →
        paridade2 k a = 0 := by
      intro k hk
      have hlen : vals.length = axes.length := by rw [← hx₀]; exact leitura2_length axes x₀
      have hcom : leitura2 axes (xorPonto k x₀) = vals := by
        rw [leitura2_xor, hk, hx₀, zipAdd_zero_esq _ _ hlen]
      have hpar := hnao' (xorPonto k x₀) hcom"""
assert s.count(a5b) == 1
s = s.replace(a5b, b5b)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")
