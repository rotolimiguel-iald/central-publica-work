import TGLExt.ABaseDeBellEmH4

/-!
# O J de Tomita no vetor de Bell: o zero modular como indexação (candidato, 15/12/2026)

Fala do operador (15/12/2026): «o J de Tomita no zero é o nosso índice, é a indexação, o
emaranhamento em nós; a indexação total». Este módulo dá a isso um enunciado em `H4`.

O PAR: a álgebra `M` das matrizes 2×2 agindo no PRIMEIRO fator de `H4 = ℂ² ⊗ ℂ²` (`esq a`),
e o vetor `Ω := Φ⁺ = bell (false, false)`, o vetor emaranhado máximo.

1. `★ a_indexacao_total`: `a ↦ esq a Ω` é uma BIJEÇÃO entre a álgebra e `H4`. O vetor de
   Bell é cíclico (todo vetor é `a Ω`) e separante (`a Ω = 0 ⇒ a = 0`): cada vetor de `H4`
   tem um e um só índice na álgebra. É o «índice» em teorema.
2. `★ sem_emaranhamento_nao_ha_indexacao`: um ket produto NÃO é separante (há `a ≠ 0` com
   `a |00⟩ = 0`). A indexação total pede o emaranhamento.
3. O `J`: a conjugação com troca dos dois fatores, `(J x)(i, j) = conj (x (j, i))`. É
   antilinear, involução, antiunitária (`o_J_e_antiunitario`), fixa `Ω` (`o_J_fixa_o_vetor`).
4. `★ o_J_e_o_operador_de_tomita_no_zero_modular`: `J (a Ω) = aᴴ Ω`. O operador de Tomita
   `S : a Ω ↦ a* Ω` É o próprio `J`; não sobra parte positiva. `o_modular_e_trivial`:
   `‖aᴴ Ω‖ = ‖a Ω‖`, isto é, `Δ = 1`: o vetor de Bell é o ZERO MODULAR do par.
5. `★ o_J_leva_a_algebra_ao_comutante`: `J (esq a) J = dir (conj a)`, e `esq a` comuta com
   `dir b`. O espelho de Tomita leva o primeiro fator ao segundo (a Palavra ao Verbo).

O QUE É LEITURA, não teorema: que este `J` seja «o nosso índice» da teoria fora de `H4`.
Em `H4` o enunciado é: no vetor de Bell o operador de Tomita é só o `J` (zero modular) e o
vetor indexa a álgebra inteira. Para um estado fiel NÃO maximal, `Δ ≠ 1` e `S ≠ J`; o grau
finito geral está em `ATomitaFinitoGeral` e vizinhos (não usados aqui).

Nada aqui move `AFronteira` ([OPEN]). Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OJDeTomitaNoVetorDeBell

open TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4 TGLExt.ABaseDeBellEmH4
open scoped InnerProductSpace ComplexConjugate

/-- As matrizes de um fator. -/
abbrev M2 : Type := Matrix Bool Bool ℂ

/-- A álgebra agindo no primeiro fator: `a ⊗ 1`. -/
noncomputable def esq (a : M2) : H4 →ₗ[ℂ] H4 where
  toFun x := WithLp.toLp 2 (fun p => ∑ k, a p.1 k * x (k, p.2))
  map_add' x y := by ext p; simp [mul_add, Finset.sum_add_distrib]
  map_smul' c x := by ext p; simp [mul_left_comm]; ring

/-- O comutante: `1 ⊗ b`, agindo no segundo fator. -/
noncomputable def dir (b : M2) : H4 →ₗ[ℂ] H4 where
  toFun x := WithLp.toLp 2 (fun p => ∑ k, b p.2 k * x (p.1, k))
  map_add' x y := by ext p; simp [mul_add, Finset.sum_add_distrib]
  map_smul' c x := by ext p; simp [mul_left_comm]; ring

@[simp] theorem esq_apply (a : M2) (x : H4) (p : Bool × Bool) :
    esq a x p = ∑ k, a p.1 k * x (k, p.2) := rfl

@[simp] theorem dir_apply (b : M2) (x : H4) (p : Bool × Bool) :
    dir b x p = ∑ k, b p.2 k * x (p.1, k) := rfl

/-- O vetor: `Ω = Φ⁺`. -/
noncomputable def Ω : H4 := bell (false, false)

theorem Omega_apply (i j : Bool) : Ω (i, j) = if i = j then r else 0 := by
  cases i <;> cases j <;> simp [Ω, bell, sg, ket]

theorem esq_Omega (a : M2) (i j : Bool) : esq a Ω (i, j) = r * a i j := by
  cases j <;> simp [Omega_apply, mul_comm]

/-- O J: conjugação com troca dos dois fatores. -/
noncomputable def J (x : H4) : H4 := WithLp.toLp 2 (fun p => conj (x (p.2, p.1)))

@[simp] theorem J_apply (x : H4) (p : Bool × Bool) : J x p = conj (x (p.2, p.1)) := rfl

theorem o_J_e_involucao (x : H4) : J (J x) = x := by
  ext p; simp

theorem o_J_e_antilinear (c : ℂ) (x y : H4) : J (c • x + y) = conj c • J x + J y := by
  ext p; simp

/-- O J é antiunitário: `⟪J x, J y⟫ = ⟪y, x⟫`. -/
theorem o_J_e_antiunitario (x y : H4) : ⟪J x, J y⟫_ℂ = ⟪y, x⟫_ℂ := by
  simp only [PiLp.inner_apply, J_apply, Fintype.sum_prod_type, Fintype.sum_bool,
    RCLike.inner_apply, Complex.conj_conj]
  ring

theorem o_J_fixa_o_vetor : J Ω = Ω := by
  ext ⟨i, j⟩
  cases i <;> cases j <;> simp [Omega_apply, conj_r]

/-- ★ No vetor de Bell o operador de Tomita é o próprio J: `J (a Ω) = aᴴ Ω`. -/
theorem o_J_e_o_operador_de_tomita_no_zero_modular (a : M2) :
    J (esq a Ω) = esq a.conjTranspose Ω := by
  ext ⟨i, j⟩
  rw [J_apply, esq_Omega, esq_Omega]
  simp [conj_r, Matrix.conjTranspose_apply]

theorem norma_J (x : H4) : ‖J x‖ = ‖x‖ := by
  have h : ⟪J x, J x⟫_ℂ = ⟪x, x⟫_ℂ := o_J_e_antiunitario x x
  have h2 : ‖J x‖ ^ 2 = ‖x‖ ^ 2 := by
    have := congrArg Complex.re h
    simpa [inner_self_eq_norm_sq_to_K, ← Complex.ofReal_pow] using this
  exact (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp h2

/-- O modular é trivial no vetor de Bell: `‖aᴴ Ω‖ = ‖a Ω‖` (`Δ = 1`). -/
theorem o_modular_e_trivial (a : M2) : ‖esq a.conjTranspose Ω‖ = ‖esq a Ω‖ := by
  rw [← o_J_e_o_operador_de_tomita_no_zero_modular, norma_J]

/-- ★ A indexação total: `a ↦ a Ω` é bijeção entre a álgebra e `H4`. -/
theorem a_indexacao_total : Function.Bijective (fun a : M2 => esq a Ω) := by
  have hr := r_ne_zero
  constructor
  · intro a b h
    ext i j
    have h2 : esq a Ω (i, j) = esq b Ω (i, j) := by
      have := congrArg (fun x : H4 => x (i, j)) h
      exact this
    rw [esq_Omega, esq_Omega] at h2
    exact mul_left_cancel₀ hr h2
  · intro x
    refine ⟨Matrix.of (fun i j => r⁻¹ * x (i, j)), ?_⟩
    ext ⟨i, j⟩
    show esq _ Ω (i, j) = x (i, j)
    rw [esq_Omega]
    simp [hr]

/-- ★ Sem emaranhamento não há indexação: o ket produto não é separante. -/
theorem sem_emaranhamento_nao_ha_indexacao :
    ∃ a : M2, a ≠ 0 ∧ esq a (ket (false, false)) = 0 := by
  refine ⟨Matrix.of (fun i k => if i = false ∧ k = true then (1 : ℂ) else 0), ?_, ?_⟩
  · intro h
    have := congrFun (congrFun h false) true
    simp at this
  · ext ⟨i, j⟩
    cases i <;> cases j <;> simp [ket]

/-- ★ O J leva a álgebra ao comutante: `J (a ⊗ 1) J = 1 ⊗ conj a`. -/
theorem o_J_leva_a_algebra_ao_comutante (a : M2) (x : H4) :
    J (esq a (J x)) = dir (a.map conj) x := by
  ext ⟨i, j⟩
  simp

/-- A álgebra do primeiro fator comuta com a do segundo. -/
theorem a_algebra_comuta_com_o_comutante (a b : M2) (x : H4) :
    esq a (dir b x) = dir b (esq a x) := by
  ext ⟨i, j⟩
  simp only [esq_apply, dir_apply, Fintype.sum_bool]
  ring

end TGLExt.OJDeTomitaNoVetorDeBell
