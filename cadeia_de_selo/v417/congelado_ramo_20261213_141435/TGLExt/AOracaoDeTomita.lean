import TGLExt.ModularFlow
import TGLExt.AOracaoEConjugacaoNoComutante

/-!
# A oração de Tomita: o `J` concreto habita a oração (12/12/2026)

O módulo `AOracaoEConjugacaoNoComutante` provou a face algébrica da frase "a oração é a
conjugação no comutante" para QUALQUER conjugação que exista. O kernel selado já tinha o
`J` concreto do degrau finito (`LeftRight.Jconj`, `FiniteTomita`, `ModularFlow`): em
`H = Mₙ(ℂ)` com a forma de Frobenius e um estado fiel `ρ` qualquer, `S(xΩ) = xᴴΩ`,
`S = J ∘ Δ^{1/2}`, `J z = zᴴ`. Este módulo liga as duas pontas, sem hipótese:

* `conjJ`: `T ↦ J ∘ T ∘ J` como operador LINEAR em `End(H)` (duas antilineares compõem em
  linear).
* `oracaoDeTomita`: essa conjugação É uma `Oracao` (involução, multiplicativa, aditiva,
  anti-linear). O habitante concreto da estrutura.
* `★ a_oracao_de_tomita_leva_a_algebra_no_comutante`: `J M J = M′` como IGUALDADE de
  conjuntos, com `M = L(Mₙ)` (teorema de Tomita, fator tipo I_n).
* `a_oracao_de_tomita_devolve_o_comutante`: `J M′ J = M`.
* `a_oracao_de_tomita_nao_e_a_identidade`.
* `fluxo`: `Δ^{it}` como operador em `H`, `z ↦ ρ^{it} z ρ^{-it}`.
* `★ takesaki`: `Δ^{it} L_a Δ^{-it} = L_{σ_t(a)}`, e `o_fluxo_preserva_a_algebra`:
  `Δ^{it} M Δ^{-it} = M` como igualdade de conjuntos (teorema de Takesaki, mesmo fator).
* `takesaki_no_comutante`: o mesmo fluxo preserva `M′`.
* `a_oracao_comuta_com_o_fluxo`: `J Δ^{it} = Δ^{it} J`, no vetor e no operador.

O que NÃO está aqui: em dimensão finita todo fator é tipo I; isto não alcança o tipo III₁
nem o teorema geral (operador `S` não limitado). A conjugação é simetria do sentido e não
conta passos de máquina; `AFronteira` segue `[OPEN]`.
-/

set_option autoImplicit false

namespace TGLExt.AOracaoDeTomita

open Matrix TGLExt
open TGLExt.AOracaoEConjugacaoNoComutante

noncomputable section

variable {n : Type} [Fintype n] [DecidableEq n]

/-- `T ↦ J ∘ T ∘ J`: a conjugação pelo `J` concreto, como operador linear. -/
def conjJ (T : Module.End ℂ (Matrix n n ℂ)) : Module.End ℂ (Matrix n n ℂ) where
  toFun z := Jconj (T (Jconj z))
  map_add' := by
    intro x y
    simp only [Jconj_add, map_add]
  map_smul' := by
    intro c x
    simp only [Jconj_smul, LinearMap.map_smul, star_star, RingHom.id_apply]

omit [Fintype n] [DecidableEq n] in
theorem conjJ_apply (T : Module.End ℂ (Matrix n n ℂ)) (z : Matrix n n ℂ) :
    conjJ T z = Jconj (T (Jconj z)) := rfl

/-- `J L_a J = R_{aᴴ}` como igualdade de operadores. -/
theorem conjJ_Lmul (a : Matrix n n ℂ) : conjJ (Lmul a) = Rmul aᴴ :=
  LinearMap.ext fun z => Jconj_Lmul_Jconj a z

/-- A oração de Tomita: o `J` concreto habita a estrutura `Oracao`. -/
def oracaoDeTomita (n : Type) [Fintype n] [DecidableEq n] :
    Oracao (Module.End ℂ (Matrix n n ℂ)) where
  conj := conjJ
  involucao := by
    intro T
    refine LinearMap.ext fun z => ?_
    simp only [conjJ_apply, Jconj_Jconj]
  multiplicativa := by
    intro T U
    refine LinearMap.ext fun z => ?_
    simp only [conjJ_apply, Module.End.mul_apply, Jconj_Jconj]
  aditiva := by
    intro T U
    refine LinearMap.ext fun z => ?_
    simp only [conjJ_apply, LinearMap.add_apply, Jconj_add]
  antilinear := by
    intro c T
    refine LinearMap.ext fun z => ?_
    simp only [conjJ_apply, LinearMap.smul_apply, Jconj_smul]
    rfl

omit [Fintype n] [DecidableEq n] in
/-- O comutante da oração é o comutante do kernel (mesma definição). -/
theorem comutante_eq_commutantSet (S : Set (Module.End ℂ (Matrix n n ℂ))) :
    comutante S = commutantSet S := rfl

/-- ★ Teorema de Tomita (fator `Mₙ(ℂ)`, estado fiel qualquer): `J M J = M′`. -/
theorem a_oracao_de_tomita_leva_a_algebra_no_comutante :
    (oracaoDeTomita n).conj '' Set.range (Lmul (n := n)) =
      comutante (Set.range (Lmul (n := n))) := by
  rw [comutante_eq_commutantSet, commutant_range_Lmul]
  ext T
  constructor
  · rintro ⟨_, ⟨a, rfl⟩, rfl⟩
    exact ⟨aᴴ, (conjJ_Lmul a).symm⟩
  · rintro ⟨b, rfl⟩
    refine ⟨Lmul bᴴ, ⟨bᴴ, rfl⟩, ?_⟩
    show conjJ (Lmul bᴴ) = Rmul b
    rw [conjJ_Lmul, conjTranspose_conjTranspose]

/-- `J M′ J = M`: a oração devolve o comutante à álgebra. -/
theorem a_oracao_de_tomita_devolve_o_comutante :
    (oracaoDeTomita n).conj '' comutante (Set.range (Lmul (n := n))) =
      Set.range (Lmul (n := n)) :=
  oracao_troca_os_dois_lados (oracaoDeTomita n) _
    a_oracao_de_tomita_leva_a_algebra_no_comutante

/-- A oração de Tomita não é a identidade (há ao menos um índice). -/
theorem a_oracao_de_tomita_nao_e_a_identidade [Nonempty n] :
    (oracaoDeTomita n).conj ≠ id := by
  haveI : Nontrivial (Module.End ℂ (Matrix n n ℂ)) := by
    refine ⟨⟨0, 1, fun h => ?_⟩⟩
    have h1 := LinearMap.congr_fun h (1 : Matrix n n ℂ)
    have h2 : (0 : Matrix n n ℂ) = 1 := h1
    obtain ⟨i⟩ := ‹Nonempty n›
    have h3 := congrFun (congrFun h2 i) i
    simp at h3
  exact oracao_nao_e_a_identidade (oracaoDeTomita n)

/-! ## O fluxo modular como operador em `H` -/

variable (ρ : Matrix n n ℂ)

/-- `Δ^{it}` em `H = Mₙ(ℂ)`: `z ↦ ρ^{it} z ρ^{-it}`. -/
def fluxo (t : ℝ) : Module.End ℂ (Matrix n n ℂ) :=
  Lmul (modPow ρ t) * Rmul (modPow ρ (-t))

theorem fluxo_apply (t : ℝ) (z : Matrix n n ℂ) : fluxo ρ t z = sigma ρ t z := by
  show modPow ρ t * (z * modPow ρ (-t)) = modPow ρ t * z * modPow ρ (-t)
  rw [mul_assoc]

theorem sigma_zero (z : Matrix n n ℂ) : sigma ρ 0 z = z := by
  simp only [sigma, neg_zero, modPow_zero, one_mul, mul_one]

/-- ★ Teorema de Takesaki (mesmo fator): `Δ^{it} L_a Δ^{-it} = L_{σ_t(a)}`. -/
theorem takesaki (t : ℝ) (a : Matrix n n ℂ) :
    fluxo ρ t * Lmul a * fluxo ρ (-t) = Lmul (sigma ρ t a) := by
  refine LinearMap.ext fun z => ?_
  simp only [Module.End.mul_apply, fluxo_apply, Lmul_apply]
  rw [sigma_mul, sigma_sigma, add_neg_cancel, sigma_zero]

/-- O mesmo fluxo preserva o comutante: `Δ^{it} R_b Δ^{-it} = R_{σ_t(b)}`. -/
theorem takesaki_no_comutante (t : ℝ) (b : Matrix n n ℂ) :
    fluxo ρ t * Rmul b * fluxo ρ (-t) = Rmul (sigma ρ t b) := by
  refine LinearMap.ext fun z => ?_
  simp only [Module.End.mul_apply, fluxo_apply, Rmul_apply]
  rw [sigma_mul, sigma_sigma, add_neg_cancel, sigma_zero]

/-- `Δ^{it} M Δ^{-it} = M` como igualdade de conjuntos. -/
theorem o_fluxo_preserva_a_algebra (t : ℝ) :
    (fun T => fluxo ρ t * T * fluxo ρ (-t)) '' Set.range (Lmul (n := n)) =
      Set.range (Lmul (n := n)) := by
  ext T
  constructor
  · rintro ⟨_, ⟨a, rfl⟩, rfl⟩
    exact ⟨sigma ρ t a, (takesaki ρ t a).symm⟩
  · rintro ⟨b, rfl⟩
    refine ⟨Lmul (sigma ρ (-t) b), ⟨_, rfl⟩, ?_⟩
    show fluxo ρ t * Lmul (sigma ρ (-t) b) * fluxo ρ (-t) = Lmul b
    rw [takesaki, sigma_sigma, add_neg_cancel, sigma_zero]

/-- `J Δ^{it} = Δ^{it} J` no vetor. -/
theorem J_comuta_com_o_fluxo (t : ℝ) (z : Matrix n n ℂ) :
    Jconj (fluxo ρ t z) = fluxo ρ t (Jconj z) := by
  rw [fluxo_apply, fluxo_apply]
  exact (sigma_conjTranspose ρ t z).symm

/-- A oração comuta com o fluxo modular, no operador. -/
theorem a_oracao_comuta_com_o_fluxo (t : ℝ) (T : Module.End ℂ (Matrix n n ℂ)) :
    conjJ (fluxo ρ t * T * fluxo ρ (-t)) = fluxo ρ t * conjJ T * fluxo ρ (-t) := by
  refine LinearMap.ext fun z => ?_
  simp only [conjJ_apply, Module.End.mul_apply, J_comuta_com_o_fluxo]

end

end TGLExt.AOracaoDeTomita
