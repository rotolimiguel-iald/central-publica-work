import io

p = "ADualidade.lean"
s = io.open(p, encoding="utf-8").read()

# 1. map_smul'
a1 = """    apply Finset.sum_congr rfl
    intro i _
    rw [Pi.smul_apply, smul_eq_mul, mul_assoc]"""
b1 = """    apply Finset.sum_congr rfl
    intro i _
    simp [Pi.smul_apply, smul_eq_mul, mul_assoc, RingHom.id_apply]"""
assert s.count(a1) == 1, "r1"
s = s.replace(a1, b1)

# 2. xorComb_de_iniciado
a2 = """theorem xorComb_de_iniciado {n : ℕ} (b : Fin n → Bool) (l : List (Fin n → Bool)) :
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
    cases hb : b i <;> cases ha : a i <;> cases hF : (ax.foldl xorPonto (fun _ => false)) i <;> simp_all"""
b2 = """/-- O ponto zero é neutro no xor. (Auxiliar da extração.) -/
theorem xorPonto_zero {n : ℕ} (x : Fin n → Bool) : xorPonto x (fun _ => false) = x := by
  ext i
  show (x i != false) = x i
  cases hx : x i <;> decide

theorem xorComb_de_iniciado {n : ℕ} (b : Fin n → Bool) (l : List (Fin n → Bool)) :
    l.foldl xorPonto b = xorPonto b (l.foldl xorPonto (fun _ => false)) := by
  induction l generalizing b with
  | nil => exact (xorPonto_zero b).symm
  | cons a ax ih =>
    simp only [List.foldl_cons]
    rw [ih, ih]
    ext i
    simp only [xorPonto]
    cases hb : b i <;> cases ha : a i <;> cases hF : (ax.foldl xorPonto (fun _ => false)) i <;> decide"""
assert s.count(a2) == 1, "r2"
s = s.replace(a2, b2)

# 3. a injeção: rw + simp em h2
a3 = """    cases hm2 : m i <;> cases ha2 : a i
    · rfl
    · exact absurd h2 (by decide)
    · exact absurd h2 (by decide)
    · rfl"""
b3 = """    cases hm2 : m i <;> cases ha2 : a i
    · rfl
    · rw [hm2, ha2] at h2; simp at h2
    · rw [hm2, ha2] at h2; simp at h2
    · rfl"""
assert s.count(a3) == 1, "r3"
s = s.replace(a3, b3)

# 4. hfin
a4 = """  have hfin : FiniteDimensional (ZMod 2) Φ := by
    apply Module.Finite.span_of_finite
    exact (Set.finite_mem_list axes).image _"""
b4 = """  haveI : FiniteDimensional (ZMod 2) Φ := by
    apply FiniteDimensional.span_of_finite
    have h1 : {m : Fin n → Bool | m ∈ axes} = ↑(List.toFinset axes) := by
      ext m
      simp [List.mem_toFinset]
    rw [h1]
    exact (List.toFinset axes).finite_toSet.image _"""
assert s.count(a4) == 1, "r4"
s = s.replace(a4, b4)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")
