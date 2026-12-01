import io

p = "ADualidade.lean"
s = io.open(p, encoding="utf-8").read()

subs = [
# 1. funcDeMap com ext
("""def funcDeMap {n : ℕ} : (Fin n → ZMod 2) →ₗ[ZMod 2] Module.Dual (ZMod 2) (Fin n → ZMod 2) where
  toFun := funcDe
  map_add' := fun a b => by
    unfold funcDe
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    rw [Pi.add_apply, add_smul]
  map_smul' := fun r a => by
    unfold funcDe
    rw [Finset.smul_sum]
    apply Finset.sum_congr rfl
    intro i _
    rw [Pi.smul_apply, smul_eq_mul, mul_smul]""",
"""def funcDeMap {n : ℕ} : (Fin n → ZMod 2) →ₗ[ZMod 2] Module.Dual (ZMod 2) (Fin n → ZMod 2) where
  toFun := funcDe
  map_add' := fun a b => by
    ext x
    rw [funcDe_apply, LinearMap.add_apply, funcDe_apply, funcDe_apply, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    rw [Pi.add_apply, add_mul]
  map_smul' := fun r a => by
    ext x
    rw [funcDe_apply, LinearMap.smul_apply, smul_eq_mul, funcDe_apply, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    rw [Pi.smul_apply, smul_eq_mul, mul_assoc]"""),
# 2. funcDe_xorPonto com a aplicação quebrada antes dos cases
("""theorem funcDe_xorPonto {n : ℕ} (x y : Fin n → Bool) :
    comoVetor (xorPonto x y) = comoVetor x + comoVetor y := by
  ext i
  unfold comoVetor xorPonto
  cases x i <;> cases y i <;> decide""",
"""theorem funcDe_xorPonto {n : ℕ} (x y : Fin n → Bool) :
    comoVetor (xorPonto x y) = comoVetor x + comoVetor y := by
  ext i
  simp only [Pi.add_apply]
  unfold comoVetor xorPonto
  cases hx : x i <;> cases hy : y i <;> decide"""),
# 3. xorComb_de_iniciado: nil com redução, cons com simp_all
("""  | nil =>
    ext i
    unfold xorPonto
    cases hb : b i <;> decide
  | cons a ax ih =>
    simp only [List.foldl_cons]
    rw [ih, ih]
    ext i
    unfold xorPonto
    cases hb : b i <;> cases ha : a i <;> cases hF : (ax.foldl xorPonto (fun _ => false)) i <;> decide""",
"""  | nil =>
    ext i
    simp only [List.foldl_nil, xorPonto]
    cases hb : b i <;> simp_all
  | cons a ax ih =>
    simp only [List.foldl_cons]
    rw [ih, ih]
    ext i
    simp only [xorPonto]
    cases hb : b i <;> cases ha : a i <;> cases hF : (ax.foldl xorPonto (fun _ => false)) i <;> simp_all"""),
]

for i, (a, b) in enumerate(subs, 1):
    n = s.count(a)
    print(f"remendo {i}: {n} ocorrencia(s)")
    assert n == 1, f"remendo {i} nao unico"
    s = s.replace(a, b)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")
