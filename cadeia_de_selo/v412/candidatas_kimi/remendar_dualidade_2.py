import io

p = "ADualidade.lean"
s = io.open(p, encoding="utf-8").read()

subs = [
# 1. funcDeMap com LinearMap.ext
("""  map_add' := fun a b => by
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
    rw [Pi.smul_apply, smul_eq_mul, mul_assoc]""",
"""  map_add' := fun a b => by
    apply LinearMap.ext
    intro x
    rw [funcDe_apply, LinearMap.add_apply, funcDe_apply, funcDe_apply, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    rw [Pi.add_apply, add_mul]
  map_smul' := fun r a => by
    apply LinearMap.ext
    intro x
    rw [funcDe_apply, LinearMap.smul_apply, smul_eq_mul, funcDe_apply, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    rw [Pi.smul_apply, smul_eq_mul, mul_assoc]"""),
# 2. o nil do xorComb_de_iniciado com show
("""  | nil =>
    ext i
    simp only [List.foldl_nil, xorPonto]
    cases hb : b i <;> simp_all""",
"""  | nil =>
    ext i
    show b i = (b i != false)
    cases hb : b i <;> decide"""),
# 3. o cons do xorComb_de_iniciado: o cons do replicate precisa do length_cons
("""  | cons a ax ih =>
    rw [List.map_cons, List.replicate_succ, List.cons.injEq, List.forall_mem_cons]""",
"""  | cons a ax ih =>
    rw [List.length_cons, List.map_cons, List.replicate_succ, List.cons.injEq, List.forall_mem_cons]"""),
# 4. a injeção final com a direção certa e o absurd
("""  obtain ⟨m, hsub, hfunc⟩ := hP
  have hm : m = a := by
    have h1 : comoVetor m = comoVetor a := funcDe_inj _ _ hfunc
    ext i
    have h2 := congrFun h1 i
    unfold comoVetor at h2
    cases m i <;> cases a i <;> simp_all
  obtain ⟨sub, hsub, hxor⟩ := hsub
  exact ⟨sub, hsub, by rw [hxor]; exact hm⟩""",
"""  obtain ⟨m, hsub, hfunc⟩ := hP
  have hm : m = a := by
    have h1 : comoVetor m = comoVetor a := funcDe_inj _ _ hfunc.symm
    ext i
    have h2 := congrFun h1 i
    unfold comoVetor at h2
    cases hm2 : m i <;> cases ha2 : a i
    · rfl
    · exact absurd h2 (by decide)
    · exact absurd h2 (by decide)
    · rfl
  obtain ⟨sub, hsub, hxor⟩ := hsub
  exact ⟨sub, hsub, by rw [hxor]; exact hm⟩"""),
]

for i, (a, b) in enumerate(subs, 1):
    n = s.count(a)
    print(f"remendo {i}: {n} ocorrencia(s)")
    assert n == 1, f"remendo {i} nao unico"
    s = s.replace(a, b)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")
