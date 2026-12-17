import TGLExt.AResolucaoDoPsibitEmH4

/-!
# O par ligado e o superoperador de leitura; o fator 2 do gerador (16/12/2026)

Dois abertos da resolução das cinco definições (`AResolucaoDoPsibitEmH4`) saem aqui em teorema.

**O fator 2 deixa de ser hipótese solta.** Com `K_∂ = c (1 − P)` e o salto `√betatgl · √K_∂`,
o passo devolve a leitura inteira e o resto com fator `1 − c·betatgl/2` (`o_passo_com_fator`).
Exigir que o sinal volte com tamanho `1 − betatgl` (palavras do operador, 16/12) força `c = 2`
(`o_fator_dois_e_forcado`), desde que `betatgl ≠ 0` e que haja coerência a apagar.
E o 2 tem nome: `2 (1 − P) = 1 − M`, com `M = 2P − 1` o reflexo em torno do par
(`K_e_um_menos_o_reflexo`), involução autoadjunta.

**A leitura é uma esperança condicional** (o Nome como superoperador idempotente):
idempotente, unital, guarda traço e adjunto, positiva, bimodular sobre o que comuta com `P`,
e os seus pontos fixos são exatamente o que comuta com `P` (`a_leitura_fixa_o_que_comuta`).
Ela é a média da dobra: `leitura ρ = ½ (ρ + M ρ M)` (`a_leitura_e_a_media_da_dobra`), e o passo
é a mistura `(1 − betatgl/2) ρ + (betatgl/2) M ρ M` (`o_passo_e_mistura_com_o_reflexo`).

**A marca.** Com `betatgl = 1` o passo é a leitura (coincidência total); com `betatgl ≠ 1` o
passo só coincide com a leitura onde já não havia nada a ler (`o_passo_guarda_a_marca`).

O que NÃO está aqui: que a exigência «volta com `1 − betatgl`» seja lei da natureza (é a
definição adotada); `K_∂` não limitado. Nada aqui move `AFronteira` ([OPEN]). Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OParLigadoEOSuperoperadorDeLeitura

open Matrix
open TGLExt.OSemigrupoDeLindbladDaFronteira TGLExt.OGravitonEAImagemDaLeitura
open TGLExt.AResolucaoDoPsibitEmH4
open scoped ComplexOrder

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-! ## 1. O reflexo em torno do par -/

/-- O reflexo em torno de `P`: `+1` sobre `P`, `−1` sobre `1 − P`. -/
def reflexo (P : Matrix ι ι ℂ) : Matrix ι ι ℂ := P - (1 - P)

omit [Fintype ι] in
/-- ★ `K_∂ = 2 (1 − P)` é um menos o reflexo. -/
theorem K_e_um_menos_o_reflexo (P : Matrix ι ι ℂ) :
    (2 : ℂ) • (1 - P) = 1 - reflexo P := by
  unfold reflexo
  module

theorem o_reflexo_e_involucao (P : Matrix ι ι ℂ) (hP : P * P = P) :
    reflexo P * reflexo P = 1 := by
  unfold reflexo
  simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.one_mul, Matrix.mul_one, hP]
  abel

omit [Fintype ι] in
theorem o_reflexo_e_autoadjunto (P : Matrix ι ι ℂ) (hH : Pᴴ = P) :
    (reflexo P)ᴴ = reflexo P := by
  simp [reflexo, conjTranspose_sub, hH]

/-- ★ A leitura é a média da dobra: metade do estado, metade do seu reflexo. -/
theorem a_leitura_e_a_media_da_dobra (P ρ : Matrix ι ι ℂ) :
    leituraDe P ρ = (1 / 2 : ℂ) • (ρ + reflexo P * ρ * reflexo P) := by
  unfold leituraDe reflexo
  simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.one_mul, Matrix.mul_one]
  module

/-! ## 2. A leitura como esperança condicional -/

theorem a_leitura_e_unital (P : Matrix ι ι ℂ) (hP : P * P = P) : leituraDe P 1 = 1 := by
  unfold leituraDe
  rw [Matrix.mul_one, Matrix.mul_one, hP, o_complemento_e_idempotente P hP]
  abel

theorem a_leitura_fixa_o_par (P : Matrix ι ι ℂ) (hP : P * P = P) : leituraDe P P = P := by
  unfold leituraDe
  simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.one_mul, Matrix.mul_one, hP]
  abel

theorem a_leitura_guarda_o_adjunto (P : Matrix ι ι ℂ) (hH : Pᴴ = P) (ρ : Matrix ι ι ℂ) :
    (leituraDe P ρ)ᴴ = leituraDe P ρᴴ := by
  unfold leituraDe
  simp only [conjTranspose_add, conjTranspose_mul, conjTranspose_sub, conjTranspose_one, hH,
    Matrix.mul_assoc]

theorem a_leitura_comuta_com_o_par (P : Matrix ι ι ℂ) (hP : P * P = P) (ρ : Matrix ι ι ℂ) :
    P * leituraDe P ρ = leituraDe P ρ * P := by
  have hP' : ∀ X : Matrix ι ι ℂ, P * (P * X) = P * X := fun X => by
    rw [← Matrix.mul_assoc, hP]
  unfold leituraDe
  simp only [Matrix.add_mul, Matrix.mul_add, Matrix.sub_mul, Matrix.mul_sub,
    Matrix.one_mul, Matrix.mul_one, Matrix.mul_assoc, hP, hP']
  abel

/-- ★ Os pontos fixos da leitura são exatamente o que comuta com o par. -/
theorem a_leitura_fixa_o_que_comuta (P : Matrix ι ι ℂ) (hP : P * P = P) (ρ : Matrix ι ι ℂ) :
    leituraDe P ρ = ρ ↔ P * ρ = ρ * P := by
  constructor
  · intro h
    have := a_leitura_comuta_com_o_par P hP ρ
    rwa [h] at this
  · intro hc
    have h : P * ρ * P = P * ρ := by
      rw [Matrix.mul_assoc, ← hc, ← Matrix.mul_assoc, hP]
    unfold leituraDe
    simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.one_mul, Matrix.mul_one]
    rw [h, ← hc]
    abel

/-- ★ Bimodular: o que comuta com o par atravessa a leitura. -/
theorem a_leitura_e_bimodular (P : Matrix ι ι ℂ) (A B ρ : Matrix ι ι ℂ)
    (hA : P * A = A * P) (hB : P * B = B * P) :
    leituraDe P (A * ρ * B) = A * leituraDe P ρ * B := by
  have hA' : (1 - P) * A = A * (1 - P) := by
    rw [Matrix.sub_mul, Matrix.mul_sub, hA, Matrix.one_mul, Matrix.mul_one]
  have hB' : B * (1 - P) = (1 - P) * B := by
    rw [Matrix.sub_mul, Matrix.mul_sub, hB, Matrix.one_mul, Matrix.mul_one]
  unfold leituraDe
  rw [Matrix.mul_add, Matrix.add_mul]
  congr 1
  · calc P * (A * ρ * B) * P = (P * A) * ρ * (B * P) := by simp only [Matrix.mul_assoc]
      _ = (A * P) * ρ * (P * B) := by rw [hA, hB]
      _ = A * (P * ρ * P) * B := by simp only [Matrix.mul_assoc]
  · calc (1 - P) * (A * ρ * B) * (1 - P) = ((1 - P) * A) * ρ * (B * (1 - P)) := by
          simp only [Matrix.mul_assoc]
      _ = (A * (1 - P)) * ρ * ((1 - P) * B) := by rw [hA', hB']
      _ = A * ((1 - P) * ρ * (1 - P)) * B := by simp only [Matrix.mul_assoc]

/-- ★ A leitura é positiva. -/
theorem a_leitura_e_positiva (P : Matrix ι ι ℂ) (hH : Pᴴ = P) (ρ : Matrix ι ι ℂ)
    (hρ : ρ.PosSemidef) : (leituraDe P ρ).PosSemidef := by
  have hQ : (1 - P)ᴴ = 1 - P := by simp [conjTranspose_sub, hH]
  have h1 := hρ.mul_mul_conjTranspose_same P
  have h2 := hρ.mul_mul_conjTranspose_same (1 - P)
  rw [hH] at h1
  rw [hQ] at h2
  exact h1.add h2

/-! ## 3. O fator do passo e o 2 forçado -/

theorem a_taxa_com_fator (x : ℝ) (hx : 0 ≤ x) : (0 - Real.sqrt x) ^ 2 / 2 = x / 2 := by
  have h : Real.sqrt x ^ 2 = x := Real.sq_sqrt hx
  nlinarith

/-- Com `K_∂ = c (1 − P)`: o passo devolve a leitura e o resto com `1 − c·betatgl/2`. -/
theorem o_passo_com_fator (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (c betatgl : ℝ) (hcb : 0 ≤ c * betatgl) (ρ : Matrix ι ι ℂ) :
    ρ + geradorDe (saltoDe P 0 (Real.sqrt (c * betatgl))) ρ
      = leituraDe P ρ + ((1 - c * betatgl / 2 : ℝ) : ℂ) • (ρ - leituraDe P ρ) := by
  rw [o_gerador_do_idempotente P hP hH, a_decomposicao_pelos_cantos, a_taxa_com_fator _ hcb]
  push_cast
  module

/-- ★ O 2 é forçado: o sinal volta com `1 − betatgl` se e só se `K_∂ = 2 (1 − P)`. -/
theorem o_fator_dois_e_forcado (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (c betatgl : ℝ) (hcb : 0 ≤ c * betatgl) (hb : betatgl ≠ 0) (ρ : Matrix ι ι ℂ)
    (hρ : leituraDe P ρ ≠ ρ) :
    ρ + geradorDe (saltoDe P 0 (Real.sqrt (c * betatgl))) ρ
        = leituraDe P ρ + ((1 - betatgl : ℝ) : ℂ) • (ρ - leituraDe P ρ)
      ↔ c = 2 := by
  rw [o_passo_com_fator P hP hH c betatgl hcb]
  constructor
  · intro h
    have h1 := add_left_cancel h
    have h2 : (((1 - c * betatgl / 2 : ℝ) : ℂ) - ((1 - betatgl : ℝ) : ℂ))
        • (ρ - leituraDe P ρ) = 0 := by
      rw [sub_smul, h1, sub_self]
    rcases smul_eq_zero.mp h2 with h3 | h3
    · have h4 : (1 - c * betatgl / 2 : ℝ) = 1 - betatgl := by
        exact_mod_cast sub_eq_zero.mp h3
      have h5 : betatgl * (c - 2) = 0 := by linarith
      rcases mul_eq_zero.mp h5 with h6 | h6
      · exact absurd h6 hb
      · linarith
    · exact absurd (sub_eq_zero.mp h3).symm hρ
  · intro h
    subst h
    have : (1 - 2 * betatgl / 2 : ℝ) = 1 - betatgl := by ring
    rw [this]

/-- ★ O passo é mistura do estado com o seu reflexo, pesos `1 − betatgl/2` e `betatgl/2`. -/
theorem o_passo_e_mistura_com_o_reflexo (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (betatgl : ℝ) (hb : 0 ≤ betatgl) (ρ : Matrix ι ι ℂ) :
    ρ + geradorDe (saltoDe P 0 (Real.sqrt (2 * betatgl))) ρ
      = ((1 - betatgl / 2 : ℝ) : ℂ) • ρ
        + ((betatgl / 2 : ℝ) : ℂ) • (reflexo P * ρ * reflexo P) := by
  rw [o_passo_devolve_o_inteiro_possivel P hP hH betatgl hb, a_leitura_e_a_media_da_dobra]
  push_cast
  module

/-- O gerador é o do salto pelo reflexo, com taxa `betatgl/2`. -/
theorem o_gerador_e_o_do_reflexo (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (betatgl : ℝ) (hb : 0 ≤ betatgl) (ρ : Matrix ι ι ℂ) :
    geradorDe (saltoDe P 0 (Real.sqrt (2 * betatgl))) ρ
      = ((betatgl / 2 : ℝ) : ℂ) • (reflexo P * ρ * reflexo P - ρ) := by
  have h := o_passo_e_mistura_com_o_reflexo P hP hH betatgl hb ρ
  have h' : geradorDe (saltoDe P 0 (Real.sqrt (2 * betatgl))) ρ
      = ((1 - betatgl / 2 : ℝ) : ℂ) • ρ
        + ((betatgl / 2 : ℝ) : ℂ) • (reflexo P * ρ * reflexo P) - ρ := by
    rw [← h]; abel
  rw [h']
  push_cast
  module

/-! ## 4. A marca -/

/-- Com `betatgl = 1` o passo é a leitura: coincidência total. -/
theorem com_beta_um_o_passo_e_a_leitura (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (ρ : Matrix ι ι ℂ) :
    ρ + geradorDe (saltoDe P 0 (Real.sqrt (2 * 1))) ρ = leituraDe P ρ := by
  rw [o_passo_devolve_o_inteiro_possivel P hP hH 1 zero_le_one]
  simp

/-- ★ Com `betatgl ≠ 1` o passo só coincide com a leitura onde não havia o que apagar:
    fora daí fica a marca da travessia. -/
theorem o_passo_guarda_a_marca (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (betatgl : ℝ) (hb : 0 ≤ betatgl) (hb1 : betatgl ≠ 1) (ρ : Matrix ι ι ℂ) :
    ρ + geradorDe (saltoDe P 0 (Real.sqrt (2 * betatgl))) ρ = leituraDe P ρ
      ↔ leituraDe P ρ = ρ := by
  rw [o_passo_devolve_o_inteiro_possivel P hP hH betatgl hb]
  have hc : ((1 - betatgl : ℝ) : ℂ) ≠ 0 := by
    have : (1 - betatgl : ℝ) ≠ 0 := sub_ne_zero.mpr (Ne.symm hb1)
    exact_mod_cast this
  constructor
  · intro h
    have h1 : ((1 - betatgl : ℝ) : ℂ) • (ρ - leituraDe P ρ) = 0 := by
      have := congrArg (fun X => X - leituraDe P ρ) h
      simpa using this
    rcases smul_eq_zero.mp h1 with h2 | h2
    · exact absurd h2 hc
    · exact (sub_eq_zero.mp h2).symm
  · intro h
    rw [h, sub_self, smul_zero, add_zero]

/-! ## 5. No par ligado de `H4` -/

/-- ★ No par `Φ⁺` de `H4`: a leitura é esperança condicional sobre o que comuta com o par,
    é a média da dobra, e o gerador com `1 − betatgl` é `1 − reflexo`. -/
theorem o_par_ligado_e_o_superoperador_de_leitura
    (ρ : Matrix (Bool × Bool) (Bool × Bool) ℂ) :
    leituraDe Ppar (leituraDe Ppar ρ) = leituraDe Ppar ρ
    ∧ (leituraDe Ppar ρ).trace = ρ.trace
    ∧ (leituraDe Ppar ρ = ρ ↔ Ppar * ρ = ρ * Ppar)
    ∧ leituraDe Ppar ρ = (1 / 2 : ℂ) • (ρ + reflexo Ppar * ρ * reflexo Ppar)
    ∧ (2 : ℂ) • (1 - Ppar) = 1 - reflexo Ppar
    ∧ leituraDe Ppar Ppar = Ppar :=
  ⟨a_leitura_pelos_cantos_e_idempotente Ppar Ppar_idempotente ρ,
   o_traco_da_leitura Ppar Ppar_idempotente ρ,
   a_leitura_fixa_o_que_comuta Ppar Ppar_idempotente ρ,
   a_leitura_e_a_media_da_dobra Ppar ρ,
   K_e_um_menos_o_reflexo Ppar,
   a_leitura_fixa_o_par Ppar Ppar_idempotente⟩

end TGLExt.OParLigadoEOSuperoperadorDeLeitura
