import Mathlib.Tactic.Module
import Mathlib.Tactic.NoncommRing
import TGLExt.OSemigrupoDeLindbladDaFronteira

/-!
# O transporte do Nome é a imagem do sinal

Palavras do operador (15/12/2026): «o transporte do nome é a imagem do sinal», «que é onde a
derivada do zero se anula, operação do gráviton», «é o espelhamento necessário da leitura
primitiva».

O que este módulo prova, com o gerador de Lindblad de salto `√betatgl · √K_∂`
(`OLindbladDaFronteiraEmH4`) e o seu semigrupo (`OSemigrupoDeLindbladDaFronteira`):

PARTE I, `K_∂` diagonal, dimensão finita qualquer (em particular `H4`):

1. `leitura k ρ`: a LEITURA, que guarda a entrada `(p, q)` quando `k_p = k_q` e apaga as
   outras. É idempotente (`a_leitura_e_idempotente`): ler duas vezes é ler uma.
2. `★ a_imagem_da_leitura_e_o_nucleo_do_gerador`: `gerador ρ = 0 ↔ leitura ρ = ρ`.
   O atrator do transporte é a imagem da leitura.
3. `★ o_ponto_fixo_do_transporte`: para todo tempo `t ≠ 0`,
   `semigrupo t ρ = ρ ↔ leitura ρ = ρ`.
4. `★ a_derivada_no_zero_se_anula_na_imagem`: a derivada do transporte em `t = 0` se anula
   em todas as entradas se e somente se `ρ` está na imagem da leitura.
5. `★ o_transporte_tende_a_leitura`: quando `t → ∞`, o transporte de QUALQUER `ρ` tende à
   leitura de `ρ`; e a leitura atravessa o transporte sem mudar
   (`a_leitura_atravessa_o_transporte`, `o_transporte_fixa_a_imagem`).

PARTE II, sem base: `P` idempotente autoadjunto qualquer, `K_∂ = a² P + b² (1 − P)`:

6. `★ o_gerador_do_idempotente`: com o salto `a P + b (1 − P)`,
   `geradorDe L ρ = −((a − b)²/2) · (P ρ (1 − P) + (1 − P) ρ P)`.
7. `★ o_atrator_do_idempotente`: se `a ≠ b`, `geradorDe L ρ = 0 ↔ leituraDe P ρ = ρ`, com
   `leituraDe P ρ = P ρ P + (1 − P) ρ (1 − P)`: a soma das duas leituras de canto.
8. `o_canto_da_leitura`: o canto `P` da leitura é `P ρ P` (o `jonesReading P ρ` do kernel).
9. `fluxoDe P a b t ρ = leituraDe P ρ + e^{−t(a−b)²/2} • (ρ − leituraDe P ρ)`: o transporte.
   `★ o_gerador_e_a_derivada_do_fluxo` (o gerador é a sua derivada em todo tempo),
   `★ a_derivada_no_zero_se_anula_na_leitura_dos_cantos` (a derivada em `t = 0` se anula
   se e somente se `ρ` está na imagem da leitura), `★ o_fluxo_tende_a_leitura`.

A identificação com o gráviton do kernel (`P = projPlus`) está em
`TGLExt.OGravitonDoKernelNoAtrator`. Nada aqui move `AFronteira` ([OPEN]).
Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OGravitonEAImagemDaLeitura

open Matrix Filter Topology
open TGLExt.OLindbladDaFronteiraEmH4 TGLExt.OSemigrupoDeLindbladDaFronteira

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-! ## Parte I: `K_∂` diagonal -/

/-- A leitura: guarda a entrada `(p, q)` quando os níveis coincidem, apaga as outras. -/
noncomputable def leitura (k : ι → ℝ) (ρ : Matrix ι ι ℂ) : Matrix ι ι ℂ :=
  Matrix.of fun p q => if k p = k q then ρ p q else 0

omit [Fintype ι] [DecidableEq ι] in
@[simp] theorem leitura_apply (k : ι → ℝ) (ρ : Matrix ι ι ℂ) (p q : ι) :
    leitura k ρ p q = if k p = k q then ρ p q else 0 := rfl

omit [Fintype ι] [DecidableEq ι] in
/-- Ler duas vezes é ler uma. -/
theorem a_leitura_e_idempotente (k : ι → ℝ) (ρ : Matrix ι ι ℂ) :
    leitura k (leitura k ρ) = leitura k ρ := by
  ext p q
  by_cases h : k p = k q <;> simp [h]

omit [Fintype ι] [DecidableEq ι] in
theorem a_leitura_fixa_sse_sem_coerencia (k : ι → ℝ) (ρ : Matrix ι ι ℂ) :
    leitura k ρ = ρ ↔ ∀ p q, k p ≠ k q → ρ p q = 0 := by
  constructor
  · intro h p q hpq
    have e := congrFun (congrFun h p) q
    simp only [leitura_apply, if_neg hpq] at e
    exact e.symm
  · intro h
    ext p q
    by_cases hpq : k p = k q
    · simp [hpq]
    · simp [hpq, h p q hpq]

omit [Fintype ι] [DecidableEq ι] in
/-- Estar na imagem da leitura é ser fixo por ela. -/
theorem a_imagem_e_o_fixo (k : ι → ℝ) (ρ : Matrix ι ι ℂ) :
    (∃ σ, leitura k σ = ρ) ↔ leitura k ρ = ρ := by
  constructor
  · rintro ⟨σ, rfl⟩
    exact a_leitura_e_idempotente k σ
  · intro h
    exact ⟨ρ, h⟩

/-- ★ O atrator é a imagem da leitura. -/
theorem a_imagem_da_leitura_e_o_nucleo_do_gerador (betatgl : ℝ) (k : ι → ℝ)
    (hb : 0 < betatgl) (hk : ∀ p, 0 ≤ k p) (ρ : Matrix ι ι ℂ) :
    gerador betatgl k ρ = 0 ↔ leitura k ρ = ρ := by
  rw [o_atrator_e_a_jurisdicao betatgl k hb hk, a_leitura_fixa_sse_sem_coerencia]

omit [Fintype ι] [DecidableEq ι] in
theorem a_taxa_se_anula_sse (betatgl : ℝ) (k : ι → ℝ) (hb : 0 < betatgl)
    (hk : ∀ p, 0 ≤ k p) (p q : ι) : taxa betatgl k p q = 0 ↔ k p = k q := by
  unfold taxa
  constructor
  · intro h
    have h2 : (Real.sqrt (k p) - Real.sqrt (k q)) ^ 2 = 0 := by
      rcases mul_eq_zero.mp h with h | h
      · linarith
      · exact h
    have h3 : Real.sqrt (k p) = Real.sqrt (k q) :=
      sub_eq_zero.mp ((pow_eq_zero_iff two_ne_zero).mp h2)
    exact (Real.sqrt_inj (hk p) (hk q)).mp h3
  · intro h
    rw [h]
    simp

omit [Fintype ι] [DecidableEq ι] in
/-- O transporte não mexe na imagem da leitura. -/
theorem o_transporte_fixa_a_imagem (betatgl : ℝ) (k : ι → ℝ) (t : ℝ) (ρ : Matrix ι ι ℂ) :
    semigrupo betatgl k t (leitura k ρ) = leitura k ρ := by
  ext p q
  simp only [semigrupo_apply, leitura_apply]
  by_cases h : k p = k q
  · simp [h, taxa]
  · simp [h]

omit [Fintype ι] [DecidableEq ι] in
/-- A leitura atravessa o transporte: ler depois de transportar é ler. -/
theorem a_leitura_atravessa_o_transporte (betatgl : ℝ) (k : ι → ℝ) (t : ℝ)
    (ρ : Matrix ι ι ℂ) : leitura k (semigrupo betatgl k t ρ) = leitura k ρ := by
  ext p q
  simp only [semigrupo_apply, leitura_apply]
  by_cases h : k p = k q
  · simp [h, taxa]
  · simp [h]

omit [Fintype ι] [DecidableEq ι] in
/-- ★ O transporte de qualquer estado tende à sua leitura. -/
theorem o_transporte_tende_a_leitura (betatgl : ℝ) (k : ι → ℝ) (hb : 0 < betatgl)
    (hk : ∀ p, 0 ≤ k p) (ρ : Matrix ι ι ℂ) (p q : ι) :
    Tendsto (fun t : ℝ => semigrupo betatgl k t ρ p q) atTop (𝓝 (leitura k ρ p q)) :=
  o_semigrupo_vai_ao_atrator betatgl k hb hk ρ p q

omit [Fintype ι] [DecidableEq ι] in
/-- ★ Os pontos fixos do transporte, em qualquer tempo não nulo, são a imagem da leitura. -/
theorem o_ponto_fixo_do_transporte (betatgl : ℝ) (k : ι → ℝ) (hb : 0 < betatgl)
    (hk : ∀ p, 0 ≤ k p) (t : ℝ) (ht : t ≠ 0) (ρ : Matrix ι ι ℂ) :
    semigrupo betatgl k t ρ = ρ ↔ leitura k ρ = ρ := by
  constructor
  · intro h
    rw [a_leitura_fixa_sse_sem_coerencia]
    intro p q hpq
    have e := congrFun (congrFun h p) q
    simp only [semigrupo_apply] at e
    by_contra hne
    have e1 : ((Real.exp (-(t * taxa betatgl k p q)) : ℝ) : ℂ) = 1 :=
      mul_right_cancel₀ hne (e.trans (one_mul _).symm)
    have e2 : Real.exp (-(t * taxa betatgl k p q)) = 1 := by exact_mod_cast e1
    have e3 : -(t * taxa betatgl k p q) = 0 := (Real.exp_eq_one_iff _).mp e2
    have e4 : taxa betatgl k p q = 0 := by
      rcases mul_eq_zero.mp (neg_eq_zero.mp e3) with h | h
      · exact absurd h ht
      · exact h
    exact hpq ((a_taxa_se_anula_sse betatgl k hb hk p q).mp e4)
  · intro h
    rw [← h]
    exact o_transporte_fixa_a_imagem betatgl k t ρ

/-- ★ A derivada do transporte no zero se anula exatamente na imagem da leitura. -/
theorem a_derivada_no_zero_se_anula_na_imagem (betatgl : ℝ) (k : ι → ℝ) (hb : 0 < betatgl)
    (hk : ∀ p, 0 ≤ k p) (ρ : Matrix ι ι ℂ) :
    (∀ p q, HasDerivAt (fun s : ℝ => semigrupo betatgl k s ρ p q) 0 0) ↔ leitura k ρ = ρ := by
  rw [← a_imagem_da_leitura_e_o_nucleo_do_gerador betatgl k hb hk]
  have hd := fun p q => o_gerador_e_a_derivada betatgl k hb.le ρ 0 p q
  simp only [no_tempo_zero] at hd
  constructor
  · intro h
    ext p q
    exact (hd p q).unique (h p q)
  · intro h p q
    have e := hd p q
    rw [h] at e
    exact e

/-! ## Parte II: sem base, um idempotente autoadjunto qualquer -/

/-- O salto de um gerador modular de dois níveis: `a` sobre `P`, `b` sobre `1 − P`. -/
noncomputable def saltoDe (P : Matrix ι ι ℂ) (a b : ℝ) : Matrix ι ι ℂ :=
  (a : ℂ) • P + (b : ℂ) • (1 - P)

/-- A leitura pelos dois cantos de `P`. -/
noncomputable def leituraDe (P ρ : Matrix ι ι ℂ) : Matrix ι ι ℂ :=
  P * ρ * P + (1 - P) * ρ * (1 - P)

omit [Fintype ι] in
theorem o_salto_e_autoadjunto (P : Matrix ι ι ℂ) (hH : Pᴴ = P) (a b : ℝ) :
    (saltoDe P a b)ᴴ = saltoDe P a b := by
  simp [saltoDe, conjTranspose_add, conjTranspose_smul, conjTranspose_sub, hH]

/-- ★ O gerador de Lindblad de um idempotente: só apaga as coerências entre os dois cantos. -/
theorem o_gerador_do_idempotente (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (a b : ℝ) (ρ : Matrix ι ι ℂ) :
    geradorDe (saltoDe P a b) ρ
      = ((-((a - b) ^ 2 / 2) : ℝ) : ℂ) • (P * ρ * (1 - P) + (1 - P) * ρ * P) := by
  unfold geradorDe
  rw [o_salto_e_autoadjunto P hH]
  simp only [saltoDe, Matrix.add_mul, Matrix.mul_add, Matrix.sub_mul, Matrix.mul_sub,
    Matrix.smul_mul, Matrix.mul_smul, Matrix.one_mul, Matrix.mul_one, Matrix.mul_assoc,
    hP, smul_add, smul_sub, smul_smul]
  push_cast
  module

theorem a_decomposicao_pelos_cantos (P ρ : Matrix ι ι ℂ) :
    P * ρ * (1 - P) + (1 - P) * ρ * P = ρ - leituraDe P ρ := by
  unfold leituraDe
  noncomm_ring

/-- ★ O atrator de um idempotente é a imagem da leitura pelos dois cantos. -/
theorem o_atrator_do_idempotente (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (a b : ℝ) (hab : a ≠ b) (ρ : Matrix ι ι ℂ) :
    geradorDe (saltoDe P a b) ρ = 0 ↔ leituraDe P ρ = ρ := by
  rw [o_gerador_do_idempotente P hP hH, a_decomposicao_pelos_cantos]
  have hc : ((-((a - b) ^ 2 / 2) : ℝ) : ℂ) ≠ 0 := by
    have h1 : (a - b) ^ 2 ≠ 0 := pow_ne_zero 2 (sub_ne_zero.mpr hab)
    have h2 : -((a - b) ^ 2 / 2) ≠ 0 := by
      intro h
      apply h1
      linarith
    exact_mod_cast h2
  rw [smul_eq_zero, or_iff_right hc, sub_eq_zero]
  exact eq_comm

/-- O canto `P` da leitura é `P ρ P`. -/
theorem o_canto_da_leitura (P : Matrix ι ι ℂ) (hP : P * P = P) (ρ : Matrix ι ι ℂ) :
    P * leituraDe P ρ * P = P * ρ * P := by
  have hP' : ∀ X : Matrix ι ι ℂ, P * (P * X) = P * X := fun X => by
    rw [← Matrix.mul_assoc, hP]
  unfold leituraDe
  simp only [Matrix.add_mul, Matrix.mul_add, Matrix.sub_mul, Matrix.mul_sub,
    Matrix.one_mul, Matrix.mul_one, Matrix.mul_assoc, hP, hP']
  abel

/-- A leitura pelos cantos é idempotente. -/
theorem a_leitura_pelos_cantos_e_idempotente (P : Matrix ι ι ℂ) (hP : P * P = P)
    (ρ : Matrix ι ι ℂ) : leituraDe P (leituraDe P ρ) = leituraDe P ρ := by
  have hP' : ∀ X : Matrix ι ι ℂ, P * (P * X) = P * X := fun X => by
    rw [← Matrix.mul_assoc, hP]
  unfold leituraDe
  simp only [Matrix.add_mul, Matrix.mul_add, Matrix.sub_mul, Matrix.mul_sub,
    Matrix.one_mul, Matrix.mul_one, Matrix.mul_assoc, hP, hP']
  abel

/-! ### O transporte de dois níveis e a derivada no zero -/

/-- O transporte gerado pelo salto `a P + b (1 − P)`: a leitura fica, o resto decai com
    `exp (−t (a − b)²/2)`. Tem a forma do `jonesFlow` do kernel (leitura + coeficiente vezes
    o que falta), com a leitura pelos dois cantos. -/
noncomputable def fluxoDe (P : Matrix ι ι ℂ) (a b t : ℝ) (ρ : Matrix ι ι ℂ) : Matrix ι ι ℂ :=
  leituraDe P ρ + ((Real.exp (-(t * ((a - b) ^ 2 / 2))) : ℝ) : ℂ) • (ρ - leituraDe P ρ)

theorem o_fluxo_no_tempo_zero (P : Matrix ι ι ℂ) (a b : ℝ) (ρ : Matrix ι ι ℂ) :
    fluxoDe P a b 0 ρ = ρ := by
  simp [fluxoDe]

/-- A leitura atravessa o transporte de dois níveis. -/
theorem a_leitura_do_fluxo (P : Matrix ι ι ℂ) (hP : P * P = P) (a b t : ℝ)
    (ρ : Matrix ι ι ℂ) : leituraDe P (fluxoDe P a b t ρ) = leituraDe P ρ := by
  have h1 : ∀ (c : ℂ) (X Y : Matrix ι ι ℂ),
      leituraDe P (X + c • Y) = leituraDe P X + c • leituraDe P Y := fun c X Y => by
    unfold leituraDe
    simp only [Matrix.add_mul, Matrix.mul_add, Matrix.smul_mul, Matrix.mul_smul]
    module
  have h2 : ∀ X Y : Matrix ι ι ℂ, leituraDe P (X - Y) = leituraDe P X - leituraDe P Y :=
    fun X Y => by
      unfold leituraDe
      simp only [Matrix.sub_mul, Matrix.mul_sub]
      abel
  unfold fluxoDe
  rw [h1, h2, a_leitura_pelos_cantos_e_idempotente P hP, sub_self, smul_zero, add_zero]

/-- O gerador aplicado ao estado transportado. -/
theorem o_gerador_no_fluxo (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P) (a b t : ℝ)
    (ρ : Matrix ι ι ℂ) :
    geradorDe (saltoDe P a b) (fluxoDe P a b t ρ)
      = ((-((a - b) ^ 2 / 2) : ℝ) : ℂ)
          • (((Real.exp (-(t * ((a - b) ^ 2 / 2))) : ℝ) : ℂ) • (ρ - leituraDe P ρ)) := by
  rw [o_gerador_do_idempotente P hP hH, a_decomposicao_pelos_cantos, a_leitura_do_fluxo P hP]
  unfold fluxoDe
  rw [add_sub_cancel_left]

/-- ★ O gerador é a derivada do transporte de dois níveis, em todo tempo. -/
theorem o_gerador_e_a_derivada_do_fluxo (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (a b : ℝ) (ρ : Matrix ι ι ℂ) (t : ℝ) (p q : ι) :
    HasDerivAt (fun s : ℝ => fluxoDe P a b s ρ p q)
      (geradorDe (saltoDe P a b) (fluxoDe P a b t ρ) p q) t := by
  have h1 : HasDerivAt (fun s : ℝ => Real.exp (-(s * ((a - b) ^ 2 / 2))))
      (Real.exp (-(t * ((a - b) ^ 2 / 2))) * -((a - b) ^ 2 / 2)) t := by
    have h0 : HasDerivAt (fun s : ℝ => -(s * ((a - b) ^ 2 / 2))) (-((a - b) ^ 2 / 2)) t := by
      have h := HasDerivAt.neg (HasDerivAt.mul_const (hasDerivAt_id t) ((a - b) ^ 2 / 2))
      simp only [one_mul] at h
      exact h
    exact HasDerivAt.exp h0
  have h2 := HasDerivAt.const_add (leituraDe P ρ p q)
    (HasDerivAt.mul_const (HasDerivAt.ofReal_comp h1) ((ρ - leituraDe P ρ) p q))
  rw [o_gerador_no_fluxo P hP hH]
  have e : (((-((a - b) ^ 2 / 2) : ℝ) : ℂ)
          • (((Real.exp (-(t * ((a - b) ^ 2 / 2))) : ℝ) : ℂ) • (ρ - leituraDe P ρ))) p q
      = ((Real.exp (-(t * ((a - b) ^ 2 / 2))) * -((a - b) ^ 2 / 2) : ℝ) : ℂ)
          * (ρ - leituraDe P ρ) p q := by
    simp only [Matrix.smul_apply, smul_eq_mul]
    push_cast
    ring
  rw [e]
  exact h2

/-- ★ A derivada do transporte no zero se anula exatamente na imagem da leitura. -/
theorem a_derivada_no_zero_se_anula_na_leitura_dos_cantos (P : Matrix ι ι ℂ)
    (hP : P * P = P) (hH : Pᴴ = P) (a b : ℝ) (hab : a ≠ b) (ρ : Matrix ι ι ℂ) :
    (∀ p q, HasDerivAt (fun s : ℝ => fluxoDe P a b s ρ p q) 0 0) ↔ leituraDe P ρ = ρ := by
  rw [← o_atrator_do_idempotente P hP hH a b hab]
  have hd := fun p q => o_gerador_e_a_derivada_do_fluxo P hP hH a b ρ 0 p q
  simp only [o_fluxo_no_tempo_zero] at hd
  constructor
  · intro h
    ext p q
    exact (hd p q).unique (h p q)
  · intro h p q
    have e := hd p q
    rw [h] at e
    exact e

/-- ★ O transporte de dois níveis tende à leitura. -/
theorem o_fluxo_tende_a_leitura (P : Matrix ι ι ℂ) (a b : ℝ) (hab : a ≠ b)
    (ρ : Matrix ι ι ℂ) (p q : ι) :
    Tendsto (fun t : ℝ => fluxoDe P a b t ρ p q) atTop (𝓝 (leituraDe P ρ p q)) := by
  have hg : 0 < (a - b) ^ 2 / 2 := by
    have := sq_pos_of_ne_zero (sub_ne_zero.mpr hab)
    linarith
  have h1 : Tendsto (fun t : ℝ => Real.exp (-(t * ((a - b) ^ 2 / 2)))) atTop (𝓝 0) := by
    have h := Real.tendsto_exp_atBot.comp
      (tendsto_neg_atTop_atBot.comp (Tendsto.atTop_mul_const hg tendsto_id))
    exact h
  have h2 : Tendsto (fun t : ℝ => ((Real.exp (-(t * ((a - b) ^ 2 / 2))) : ℝ) : ℂ))
      atTop (𝓝 0) := by
    have h := (Complex.continuous_ofReal.tendsto 0).comp h1
    rw [Complex.ofReal_zero] at h
    exact h
  have h3 := (h2.mul_const ((ρ - leituraDe P ρ) p q)).const_add (leituraDe P ρ p q)
  simp only [zero_mul, add_zero] at h3
  exact h3

end TGLExt.OGravitonEAImagemDaLeitura
