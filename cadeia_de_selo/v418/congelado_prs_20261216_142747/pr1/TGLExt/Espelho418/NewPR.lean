import TGLExt.Espelho418.Physics
import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Complex.RealDeriv
import Mathlib.Analysis.Matrix.PosDef
import Mathlib.Tactic.Module
import Mathlib.Tactic.NoncommRing
import TGLExt.IALDGraviton
import TGLExt.OPassoEOFim


/-!
# O semigrupo de Lindblad da fronteira: positividade completa e `K` não diagonal (candidato, 15/12/2026)

Continua `OLindbladDaFronteiraEmH4` (o salto `√betatgl · √K`, o gerador e o passo). Lá ficou
declarado em falta: a positividade do semigrupo para `K` geral e o caso `K` não diagonal.
Este módulo fecha os dois, em dimensão finita.

PARTE I, `K` diagonal não negativo (`K = diagonal k`):

1. `semigrupo betatgl k t ρ`: a entrada `(p, q)` é multiplicada por
   `exp (−t · taxa p q)`, com `taxa p q = (betatgl/2)(√k_p − √k_q)²`.
2. É O SEMIGRUPO DO GERADOR: `no_tempo_zero`, `a_lei_do_semigrupo` e
   `★ o_gerador_e_a_derivada` (a derivada em `t` de cada entrada é o `gerador` aplicado ao
   estado em `t`).
3. `o_semigrupo_preserva_o_traco`.
4. O ATRATOR: `★ o_semigrupo_vai_ao_atrator`: com `betatgl > 0`, quando `t → ∞` a entrada
   `(p, q)` tende a `ρ p q` se `k_p = k_q` e a `0` se não. O limite é o estado sem coerência
   entre níveis distintos de `K`: a jurisdição de `o_atrator_e_a_jurisdicao`.
5. A FORMA DE KRAUS: `★ a_forma_de_kraus_do_semigrupo`: para `t ≥ 0`, `betatgl ≥ 0`,
   `semigrupo t ρ = Σ_n c_n • (D_n ρ D_nᴴ)` (soma convergente, entrada a entrada), com
   `c_n = (t·betatgl)^n / n! ≥ 0` e `D_n` diagonal.
6. `★ o_semigrupo_preserva_a_positividade` e `★ a_positividade_e_completa`: o semigrupo
   leva positivo em positivo, e o mesmo vale para o semigrupo ampliado por qualquer
   sistema auxiliar finito `κ` (o gerador modular `k ∘ fst` sobre `ι × κ`, que age só no
   primeiro fator: `no_produto_o_semigrupo_age_so_no_primeiro_fator`). É a positividade
   completa.

PARTE II, `K` autoadjunto não negativo QUALQUER:

7. `★ todo_K_positivo_se_diagonaliza`: todo `K` positivo semidefinido é `U · diagonal k · Uᴴ`
   com `U` unitária e `k ≥ 0` (teorema espectral do Mathlib). `raizDe U k` é a raiz:
   `a_raiz_ao_quadrado`.
8. `geradorDe L ρ = L ρ Lᴴ − ½ (LᴴL ρ + ρ LᴴL)` é o gerador com um salto `L` qualquer, e
   `★ o_gerador_com_K_qualquer`: com o salto `√betatgl · √K = U · salto · Uᴴ`, o gerador é o
   do caso diagonal visto na base de `K`: `U · gerador (Uᴴ ρ U) · Uᴴ`.
9. `semigrupoDe U betatgl k t ρ := U · semigrupo t (Uᴴ ρ U) · Uᴴ` tem lei de semigrupo
   (`a_lei_do_semigrupo_geral`), preserva o traço (`o_semigrupo_geral_preserva_o_traco`) e
   a positividade (`★ o_semigrupo_geral_preserva_a_positividade`), e o seu gerador se anula
   exatamente nos estados sem coerência entre níveis de `K`
   (`★ o_atrator_com_K_qualquer`).

O QUE CONTINUA FORA, com exatidão (`K_∂` NÃO LIMITADO, dimensão infinita):
(a) `√K_∂` é um operador fechado com domínio denso, não um elemento da álgebra; o gerador
    só está definido nos `ρ` que levam o domínio no domínio, e é preciso provar que ele é
    o gerador de um semigrupo (forma mínima de Davies ou hipótese de Hille–Yosida);
(b) a preservação do traço deixa de ser automática: o semigrupo mínimo pode perder traço, e
    a conservatividade é uma hipótese a verificar (aqui `𝓛 = 𝓛ᴴ` comuta com `K_∂`, o que
    ajuda, mas não está provado no kernel);
(c) a forma de Kraus passa a ser uma integral gaussiana sobre o grupo unitário
    `e^{iξ√K_∂}`, que pede o cálculo funcional de operadores não limitados;
(d) o atrator passa a ser a esperança condicional sobre o comutante de `K_∂`, que só
    existe como aplicação normal se o espectro de `K_∂` for puramente pontual; com
    espectro contínuo não há estado estacionário normal além dos que já comutam.
Nada disso está tipado. O que está tipado vale para toda dimensão finita.

Nada aqui move `AFronteira` ([OPEN]). Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OSemigrupoDeLindbladDaFronteira

open Matrix Filter Topology
open TGLExt.OLindbladDaFronteiraEmH4
open scoped ComplexConjugate ComplexOrder

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-! ## I.1 O semigrupo do caso diagonal -/

/-- A taxa de apagamento da coerência `(p, q)`. -/
noncomputable def taxa (betatgl : ℝ) (k : ι → ℝ) (p q : ι) : ℝ :=
  betatgl / 2 * (Real.sqrt (k p) - Real.sqrt (k q)) ^ 2

/-- O semigrupo: a entrada `(p, q)` é multiplicada por `exp (−t · taxa p q)`. -/
noncomputable def semigrupo (betatgl : ℝ) (k : ι → ℝ) (t : ℝ) (ρ : Matrix ι ι ℂ) :
    Matrix ι ι ℂ :=
  Matrix.of fun p q => ((Real.exp (-(t * taxa betatgl k p q)) : ℝ) : ℂ) * ρ p q

omit [Fintype ι] [DecidableEq ι] in
@[simp] theorem semigrupo_apply (betatgl : ℝ) (k : ι → ℝ) (t : ℝ) (ρ : Matrix ι ι ℂ)
    (p q : ι) :
    semigrupo betatgl k t ρ p q = ((Real.exp (-(t * taxa betatgl k p q)) : ℝ) : ℂ) * ρ p q :=
  rfl

omit [Fintype ι] [DecidableEq ι] in
theorem no_tempo_zero (betatgl : ℝ) (k : ι → ℝ) (ρ : Matrix ι ι ℂ) :
    semigrupo betatgl k 0 ρ = ρ := by
  ext p q; simp

omit [Fintype ι] [DecidableEq ι] in
theorem a_lei_do_semigrupo (betatgl : ℝ) (k : ι → ℝ) (s t : ℝ) (ρ : Matrix ι ι ℂ) :
    semigrupo betatgl k (s + t) ρ = semigrupo betatgl k s (semigrupo betatgl k t ρ) := by
  ext p q
  simp only [semigrupo_apply]
  rw [← mul_assoc, ← Complex.ofReal_mul, ← Real.exp_add]
  congr 3
  ring

/-- ★ O gerador é a derivada do semigrupo. -/
theorem o_gerador_e_a_derivada (betatgl : ℝ) (k : ι → ℝ) (hb : 0 ≤ betatgl)
    (ρ : Matrix ι ι ℂ) (t : ℝ) (p q : ι) :
    HasDerivAt (fun s : ℝ => semigrupo betatgl k s ρ p q)
      (gerador betatgl k (semigrupo betatgl k t ρ) p q) t := by
  have h1 : HasDerivAt (fun s : ℝ => Real.exp (-(s * taxa betatgl k p q)))
      (Real.exp (-(t * taxa betatgl k p q)) * -(taxa betatgl k p q)) t := by
    have h0 : HasDerivAt (fun s : ℝ => -(s * taxa betatgl k p q)) (-(taxa betatgl k p q)) t := by
      have h := HasDerivAt.neg (HasDerivAt.mul_const (hasDerivAt_id t) (taxa betatgl k p q))
      simp only [one_mul] at h
      exact h
    exact HasDerivAt.exp h0
  have h2 := HasDerivAt.mul_const (HasDerivAt.ofReal_comp h1) (ρ p q)
  rw [o_gerador_por_entrada betatgl k hb]
  simp only [semigrupo_apply]
  have ht : taxa betatgl k p q = betatgl / 2 * (√(k p) - √(k q)) ^ 2 := rfl
  have e : ((-(betatgl / 2) * (√(k p) - √(k q)) ^ 2 : ℝ) : ℂ)
        * (((Real.exp (-(t * taxa betatgl k p q)) : ℝ) : ℂ) * ρ p q)
      = ((Real.exp (-(t * taxa betatgl k p q)) * -taxa betatgl k p q : ℝ) : ℂ) * ρ p q := by
    rw [ht]; push_cast; ring
  rw [e]
  exact h2

omit [DecidableEq ι] in
theorem o_semigrupo_preserva_o_traco (betatgl : ℝ) (k : ι → ℝ) (t : ℝ) (ρ : Matrix ι ι ℂ) :
    (semigrupo betatgl k t ρ).trace = ρ.trace := by
  unfold Matrix.trace
  refine Finset.sum_congr rfl fun p _ => ?_
  simp [taxa]

omit [Fintype ι] [DecidableEq ι] in
/-- ★ O semigrupo vai ao atrator: a coerência entre níveis distintos de `K` morre, o resto
    fica. -/
theorem o_semigrupo_vai_ao_atrator (betatgl : ℝ) (k : ι → ℝ) (hb : 0 < betatgl)
    (hk : ∀ p, 0 ≤ k p) (ρ : Matrix ι ι ℂ) (p q : ι) :
    Tendsto (fun t : ℝ => semigrupo betatgl k t ρ p q) atTop
      (𝓝 (if k p = k q then ρ p q else 0)) := by
  by_cases h : k p = k q
  · have h0 : taxa betatgl k p q = 0 := by simp [taxa, h]
    simp only [semigrupo_apply, h0, h, if_true]
    simp
  · have hne : Real.sqrt (k p) - Real.sqrt (k q) ≠ 0 := by
      intro e
      exact h ((Real.sqrt_inj (hk p) (hk q)).mp (sub_eq_zero.mp e))
    have hpos : 0 < taxa betatgl k p q := by
      unfold taxa
      have := sq_pos_of_ne_zero hne
      positivity
    have h1 : Tendsto (fun t : ℝ => Real.exp (-(t * taxa betatgl k p q))) atTop (𝓝 0) :=
      Real.tendsto_exp_neg_atTop_nhds_zero.comp (tendsto_id.atTop_mul_const hpos)
    have h2 : Tendsto (fun t : ℝ => ((Real.exp (-(t * taxa betatgl k p q)) : ℝ) : ℂ)) atTop
        (𝓝 ((0 : ℝ) : ℂ)) := (Complex.continuous_ofReal.tendsto 0).comp h1
    have h3 := h2.mul_const (ρ p q)
    simp only [semigrupo_apply, h, if_false]
    simpa using h3

/-! ## I.2 A forma de Kraus e a positividade completa -/

/-- O coeficiente de Kraus: `(t · betatgl)^n / n!`. -/
noncomputable def coef (betatgl t : ℝ) (n : ℕ) : ℝ := (t * betatgl) ^ n / (n.factorial : ℝ)

theorem coef_nonneg (betatgl t : ℝ) (hb : 0 ≤ betatgl) (ht : 0 ≤ t) (n : ℕ) :
    0 ≤ coef betatgl t n := by
  unfold coef
  positivity

/-- O peso diagonal do `n`-ésimo operador de Kraus. -/
noncomputable def peso (betatgl : ℝ) (k : ι → ℝ) (t : ℝ) (n : ℕ) (p : ι) : ℝ :=
  Real.exp (-(t * betatgl / 2 * Real.sqrt (k p) ^ 2)) * Real.sqrt (k p) ^ n

/-- O `n`-ésimo operador de Kraus (diagonal). -/
noncomputable def Dn (betatgl : ℝ) (k : ι → ℝ) (t : ℝ) (n : ℕ) : Matrix ι ι ℂ :=
  diagonal fun p => ((peso betatgl k t n p : ℝ) : ℂ)

omit [Fintype ι] in
theorem Dn_adjunto (betatgl : ℝ) (k : ι → ℝ) (t : ℝ) (n : ℕ) :
    (Dn betatgl k t n)ᴴ = Dn betatgl k t n := by
  ext p q
  by_cases h : p = q
  · subst h; simp [Dn, conjTranspose_apply]
  · simp [Dn, conjTranspose_apply, h, Ne.symm h]

theorem termo_apply (betatgl : ℝ) (k : ι → ℝ) (t : ℝ) (n : ℕ) (ρ : Matrix ι ι ℂ) (p q : ι) :
    ((coef betatgl t n : ℝ) • (Dn betatgl k t n * ρ * (Dn betatgl k t n)ᴴ)) p q
      = (((t * betatgl * (Real.sqrt (k p) * Real.sqrt (k q))) ^ n / (n.factorial : ℝ) : ℝ) : ℂ)
        * (((Real.exp (-(t * betatgl / 2 * Real.sqrt (k p) ^ 2))
            * Real.exp (-(t * betatgl / 2 * Real.sqrt (k q) ^ 2)) : ℝ) : ℂ) * ρ p q) := by
  rw [Dn_adjunto]
  simp only [Matrix.smul_apply, Dn, diagonal_mul, mul_diagonal, Complex.real_smul, coef, peso]
  push_cast
  ring

/-- ★ A forma de Kraus do semigrupo: soma convergente de `c_n • (D_n ρ D_nᴴ)`. -/
theorem a_forma_de_kraus_do_semigrupo (betatgl : ℝ) (k : ι → ℝ) (t : ℝ) (ρ : Matrix ι ι ℂ)
    (p q : ι) :
    HasSum (fun n : ℕ => ((coef betatgl t n : ℝ) • (Dn betatgl k t n * ρ * (Dn betatgl k t n)ᴴ)) p q)
      (semigrupo betatgl k t ρ p q) := by
  have hs : HasSum (fun n : ℕ => (t * betatgl * (Real.sqrt (k p) * Real.sqrt (k q))) ^ n
      / (n.factorial : ℝ)) (Real.exp (t * betatgl * (Real.sqrt (k p) * Real.sqrt (k q)))) := by
    rw [Real.exp_eq_exp_ℝ]
    exact NormedSpace.expSeries_div_hasSum_exp _
  have hc := (Complex.hasSum_ofReal.mpr hs).mul_right
    (((Real.exp (-(t * betatgl / 2 * Real.sqrt (k p) ^ 2))
        * Real.exp (-(t * betatgl / 2 * Real.sqrt (k q) ^ 2)) : ℝ) : ℂ) * ρ p q)
  have hval : semigrupo betatgl k t ρ p q
      = ((Real.exp (t * betatgl * (Real.sqrt (k p) * Real.sqrt (k q))) : ℝ) : ℂ)
        * (((Real.exp (-(t * betatgl / 2 * Real.sqrt (k p) ^ 2))
            * Real.exp (-(t * betatgl / 2 * Real.sqrt (k q) ^ 2)) : ℝ) : ℂ) * ρ p q) := by
    rw [semigrupo_apply, ← mul_assoc, ← Complex.ofReal_mul, ← Real.exp_add, ← Real.exp_add]
    congr 3
    simp only [taxa]
    ring
  rw [hval]
  refine hc.congr_fun ?_ |>.mono_left le_rfl
  intro n
  exact termo_apply betatgl k t n ρ p q

omit [DecidableEq ι] in
theorem quad (M : Matrix ι ι ℂ) (x : ι → ℂ) :
    star x ⬝ᵥ (M *ᵥ x) = ∑ p, ∑ q, conj (x p) * M p q * x q := by
  simp only [dotProduct, mulVec, Pi.star_apply, Finset.mul_sum, mul_assoc]
  rfl

omit [Fintype ι] [DecidableEq ι] in
theorem taxa_comm (betatgl : ℝ) (k : ι → ℝ) (p q : ι) :
    taxa betatgl k p q = taxa betatgl k q p := by
  unfold taxa; ring

/-- ★ O semigrupo leva positivo em positivo (`betatgl ≥ 0`, `t ≥ 0`). -/
theorem o_semigrupo_preserva_a_positividade (betatgl : ℝ) (k : ι → ℝ) (t : ℝ)
    (hb : 0 ≤ betatgl) (ht : 0 ≤ t) (ρ : Matrix ι ι ℂ) (hρ : ρ.PosSemidef) :
    (semigrupo betatgl k t ρ).PosSemidef := by
  have hH : (semigrupo betatgl k t ρ).IsHermitian := by
    ext p q
    rw [conjTranspose_apply, semigrupo_apply, semigrupo_apply, star_mul', taxa_comm betatgl k q p]
    have h1 : star (ρ q p) = ρ p q := by
      have := congrFun (congrFun hρ.1 p) q
      rwa [conjTranspose_apply] at this
    rw [h1, Complex.star_def, Complex.conj_ofReal]
  refine PosSemidef.of_dotProduct_mulVec_nonneg hH fun x => ?_
  have hsum : HasSum (fun n : ℕ => star x ⬝ᵥ
      (((coef betatgl t n : ℝ) • (Dn betatgl k t n * ρ * (Dn betatgl k t n)ᴴ)) *ᵥ x))
      (star x ⬝ᵥ (semigrupo betatgl k t ρ *ᵥ x)) := by
    simp only [quad]
    exact hasSum_sum fun p _ => hasSum_sum fun q _ =>
      ((a_forma_de_kraus_do_semigrupo betatgl k t ρ p q).mul_left _).mul_right _
  rw [← hsum.tsum_eq]
  exact tsum_nonneg fun n =>
    ((hρ.mul_mul_conjTranspose_same (Dn betatgl k t n)).smul
      (coef_nonneg betatgl t hb ht n)).dotProduct_mulVec_nonneg x

/-- ★ A positividade é completa: o semigrupo ampliado por um sistema auxiliar finito `κ`
    (gerador modular `k ∘ fst` sobre `ι × κ`) também leva positivo em positivo. -/
theorem a_positividade_e_completa {κ : Type*} [Fintype κ] [DecidableEq κ]
    (betatgl : ℝ) (k : ι → ℝ) (t : ℝ) (hb : 0 ≤ betatgl) (ht : 0 ≤ t)
    (ρ : Matrix (ι × κ) (ι × κ) ℂ) (hρ : ρ.PosSemidef) :
    (semigrupo betatgl (fun p : ι × κ => k p.1) t ρ).PosSemidef :=
  o_semigrupo_preserva_a_positividade betatgl _ t hb ht ρ hρ

omit [Fintype ι] [DecidableEq ι] in
/-- O semigrupo ampliado age só no primeiro fator: num produto `ρ ⊗ σ` dá `(T ρ) ⊗ σ`. -/
theorem no_produto_o_semigrupo_age_so_no_primeiro_fator {κ : Type*}
    (betatgl : ℝ) (k : ι → ℝ) (t : ℝ) (ρ : Matrix ι ι ℂ) (σ : Matrix κ κ ℂ) :
    semigrupo betatgl (fun p : ι × κ => k p.1) t
        (Matrix.of fun p q : ι × κ => ρ p.1 q.1 * σ p.2 q.2)
      = Matrix.of fun p q : ι × κ => semigrupo betatgl k t ρ p.1 q.1 * σ p.2 q.2 := by
  ext p q
  simp only [semigrupo_apply, Matrix.of_apply, taxa]
  ring

/-! ## II. `K` autoadjunto não negativo qualquer -/

/-- ★ Todo `K` positivo semidefinido é `U · diagonal k · Uᴴ` com `U` unitária e `k ≥ 0`. -/
theorem todo_K_positivo_se_diagonaliza (Kq : Matrix ι ι ℂ) (hK : Kq.PosSemidef) :
    ∃ (U : Matrix ι ι ℂ) (k : ι → ℝ), Uᴴ * U = 1 ∧ U * Uᴴ = 1 ∧ (∀ p, 0 ≤ k p)
      ∧ Kq = U * K k * Uᴴ := by
  refine ⟨(hK.1.eigenvectorUnitary : Matrix ι ι ℂ), hK.1.eigenvalues, ?_, ?_,
    hK.eigenvalues_nonneg, ?_⟩
  · exact (Matrix.mem_unitaryGroup_iff'.mp hK.1.eigenvectorUnitary.2)
  · exact (Matrix.mem_unitaryGroup_iff.mp hK.1.eigenvectorUnitary.2)
  · have := hK.1.spectral_theorem
    rw [Unitary.conjStarAlgAut_apply] at this
    exact this

/-- A raiz de `K = U · diagonal k · Uᴴ`. -/
noncomputable def raizDe (U : Matrix ι ι ℂ) (k : ι → ℝ) : Matrix ι ι ℂ := U * raizK k * Uᴴ

theorem a_raiz_ao_quadrado (U : Matrix ι ι ℂ) (k : ι → ℝ) (hU : Uᴴ * U = 1)
    (hk : ∀ p, 0 ≤ k p) : raizDe U k * raizDe U k = U * K k * Uᴴ := by
  have h := (o_salto_e_a_raiz 0 k le_rfl hk).2.1
  unfold raizDe
  calc U * raizK k * Uᴴ * (U * raizK k * Uᴴ)
      = U * raizK k * (Uᴴ * U) * raizK k * Uᴴ := by simp only [Matrix.mul_assoc]
    _ = U * (raizK k * raizK k) * Uᴴ := by rw [hU, Matrix.mul_one]; simp only [Matrix.mul_assoc]
    _ = U * K k * Uᴴ := by rw [h]

/-- O gerador de Lindblad com um salto `L` qualquer. -/
noncomputable def geradorDe (L ρ : Matrix ι ι ℂ) : Matrix ι ι ℂ :=
  L * ρ * Lᴴ - (1 / 2 : ℂ) • (Lᴴ * L * ρ + ρ * (Lᴴ * L))

theorem gerador_e_geradorDe (betatgl : ℝ) (k : ι → ℝ) (ρ : Matrix ι ι ℂ) :
    gerador betatgl k ρ = geradorDe (salto betatgl k) ρ := rfl

/-- O salto com `K` qualquer é `√betatgl • √K`. -/
theorem o_salto_geral_e_a_raiz (U : Matrix ι ι ℂ) (betatgl : ℝ) (k : ι → ℝ)
    (hb : 0 ≤ betatgl) (hk : ∀ p, 0 ≤ k p) :
    U * salto betatgl k * Uᴴ = ((Real.sqrt betatgl : ℝ) : ℂ) • raizDe U k := by
  rw [(o_salto_e_a_raiz betatgl k hb hk).1]
  simp [raizDe]

/-- ★ O gerador com `K` qualquer é o do caso diagonal, visto na base de `K`. -/
theorem o_gerador_com_K_qualquer (U : Matrix ι ι ℂ) (hU : Uᴴ * U = 1) (hU' : U * Uᴴ = 1)
    (betatgl : ℝ) (k : ι → ℝ) (ρ : Matrix ι ι ℂ) :
    geradorDe (U * salto betatgl k * Uᴴ) ρ = U * gerador betatgl k (Uᴴ * ρ * U) * Uᴴ := by
  have h1 : ∀ X : Matrix ι ι ℂ, Uᴴ * (U * X) = X := fun X => by
    rw [← Matrix.mul_assoc, hU, Matrix.one_mul]
  have h2 : ∀ X : Matrix ι ι ℂ, U * (Uᴴ * X) = X := fun X => by
    rw [← Matrix.mul_assoc, hU', Matrix.one_mul]
  rw [gerador_e_geradorDe]
  simp only [geradorDe, conjTranspose_mul, conjTranspose_conjTranspose, Matrix.mul_sub,
    Matrix.sub_mul, Matrix.mul_add, Matrix.add_mul, Matrix.mul_smul, Matrix.smul_mul,
    Matrix.mul_assoc, h1, h2, hU', Matrix.mul_one]

/-- O semigrupo com `K` qualquer. -/
noncomputable def semigrupoDe (U : Matrix ι ι ℂ) (betatgl : ℝ) (k : ι → ℝ) (t : ℝ)
    (ρ : Matrix ι ι ℂ) : Matrix ι ι ℂ :=
  U * semigrupo betatgl k t (Uᴴ * ρ * U) * Uᴴ

theorem a_lei_do_semigrupo_geral (U : Matrix ι ι ℂ) (hU : Uᴴ * U = 1) (hU' : U * Uᴴ = 1)
    (betatgl : ℝ) (k : ι → ℝ) (s t : ℝ) (ρ : Matrix ι ι ℂ) :
    semigrupoDe U betatgl k 0 ρ = ρ
    ∧ semigrupoDe U betatgl k (s + t) ρ
        = semigrupoDe U betatgl k s (semigrupoDe U betatgl k t ρ) := by
  refine ⟨?_, ?_⟩
  · unfold semigrupoDe
    rw [no_tempo_zero]
    calc U * (Uᴴ * ρ * U) * Uᴴ = (U * Uᴴ) * ρ * (U * Uᴴ) := by simp only [Matrix.mul_assoc]
      _ = ρ := by rw [hU', Matrix.one_mul, Matrix.mul_one]
  · unfold semigrupoDe
    rw [a_lei_do_semigrupo]
    congr 3
    calc semigrupo betatgl k t (Uᴴ * ρ * U)
        = (Uᴴ * U) * semigrupo betatgl k t (Uᴴ * ρ * U) * (Uᴴ * U) := by
          rw [hU, Matrix.one_mul, Matrix.mul_one]
      _ = Uᴴ * (U * semigrupo betatgl k t (Uᴴ * ρ * U) * Uᴴ) * U := by
          simp only [Matrix.mul_assoc]

theorem o_semigrupo_geral_preserva_o_traco (U : Matrix ι ι ℂ) (hU : Uᴴ * U = 1)
    (hU' : U * Uᴴ = 1) (betatgl : ℝ) (k : ι → ℝ) (t : ℝ) (ρ : Matrix ι ι ℂ) :
    (semigrupoDe U betatgl k t ρ).trace = ρ.trace := by
  unfold semigrupoDe
  rw [Matrix.trace_mul_cycle, hU, Matrix.one_mul, o_semigrupo_preserva_o_traco,
    Matrix.trace_mul_cycle, hU', Matrix.one_mul]

/-- ★ Com `K` qualquer, o semigrupo leva positivo em positivo. -/
theorem o_semigrupo_geral_preserva_a_positividade (U : Matrix ι ι ℂ) (betatgl : ℝ)
    (k : ι → ℝ) (t : ℝ) (hb : 0 ≤ betatgl) (ht : 0 ≤ t) (ρ : Matrix ι ι ℂ)
    (hρ : ρ.PosSemidef) : (semigrupoDe U betatgl k t ρ).PosSemidef := by
  unfold semigrupoDe
  have h1 : (Uᴴ * ρ * U).PosSemidef := hρ.conjTranspose_mul_mul_same U
  exact (o_semigrupo_preserva_a_positividade betatgl k t hb ht _ h1).mul_mul_conjTranspose_same U

/-- ★ O atrator com `K` qualquer: o gerador se anula exatamente nos estados sem coerência,
    na base de `K`, entre níveis distintos. -/
theorem o_atrator_com_K_qualquer (U : Matrix ι ι ℂ) (hU : Uᴴ * U = 1) (hU' : U * Uᴴ = 1)
    (betatgl : ℝ) (k : ι → ℝ) (hb : 0 < betatgl) (hk : ∀ p, 0 ≤ k p) (ρ : Matrix ι ι ℂ) :
    geradorDe (U * salto betatgl k * Uᴴ) ρ = 0
      ↔ ∀ p q, k p ≠ k q → (Uᴴ * ρ * U) p q = 0 := by
  rw [o_gerador_com_K_qualquer U hU hU', ← o_atrator_e_a_jurisdicao betatgl k hb hk]
  constructor
  · intro h
    have : Uᴴ * (U * gerador betatgl k (Uᴴ * ρ * U) * Uᴴ) * U = 0 := by rw [h]; simp
    calc gerador betatgl k (Uᴴ * ρ * U)
        = (Uᴴ * U) * gerador betatgl k (Uᴴ * ρ * U) * (Uᴴ * U) := by
          rw [hU, Matrix.one_mul, Matrix.mul_one]
      _ = Uᴴ * (U * gerador betatgl k (Uᴴ * ρ * U) * Uᴴ) * U := by
          simp only [Matrix.mul_assoc]
      _ = 0 := this
  · intro h
    rw [h]; simp

end TGLExt.OSemigrupoDeLindbladDaFronteira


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


/-!
# O gráviton do kernel no atrator de Lindblad

Palavras do operador (15/12/2026): «o transporte do nome é a imagem do sinal, que é onde a
derivada do zero se anula, operação do gráviton».

O kernel selado já tem o centro do gráviton: `projPlus`, que é
`¼ · (ε₊⊗ε₊)(ε₋⊗ε₋)` (`IALDGraviton.projPlus_stationed_is_the_helicity_ladder`), e a leitura
primitiva `jonesReading e x = e x e` (`IALDJones`). Este módulo instancia
`OGravitonEAImagemDaLeitura` em `P = projPlus`, com o gerador modular de dois níveis
`K_∂ = a² P₊ + b² P₋` e o salto `a P₊ + b P₋` (a raiz; `betatgl` entra em `a`, `b`):

1. `★ o_centro_e_o_produto_das_duas_luzes`: `projPlus = ½ · ε₊ ε₋ᵀ`. O centro é o produto
   das duas fases conjugadas da luz: é o «gráviton = ψ₊ ⊗ ψ₋» dos artigos, em matriz.
2. `★ a_leitura_primitiva_e_o_graviton`: `jonesReading projPlus ρ = tr(P₊ ρ) • projPlus`.
   A leitura primitiva de QUALQUER `ρ` é o centro do gráviton vezes um número.
3. `★ o_graviton_esta_no_atrator`: o gerador de Lindblad se anula no centro do gráviton.
4. `★ o_atrator_e_gerado_pelo_graviton_e_pelo_conjugado`: se `a ≠ b`,
   `geradorDe L ρ = 0 ↔ ρ = tr(P₊ρ) • P₊ + tr(P₋ρ) • P₋`. O atrator inteiro é o plano
   gerado pelo centro do gráviton e pelo seu conjugado.
5. `★ a_derivada_no_zero_se_anula_no_graviton`: a derivada do transporte em `t = 0` se anula
   se e somente se `ρ` está nesse plano; `o_transporte_tende_ao_graviton`: o transporte de
   qualquer `ρ` tende a `tr(P₊ρ) • P₊ + tr(P₋ρ) • P₋`.
6. `o_canto_do_atrator_e_o_graviton`: o canto `P₊` do atrator é a reta do gráviton.
7. EM `H4`, pela indexação total `a ↦ a Ω` de `OJDeTomitaNoVetorDeBell`:
   `★ o_centro_do_graviton_em_H4`: o centro do gráviton é o vetor PRODUTO `(r/2) • ε₊ ⊗ ε₋`,
   e `★ a_leitura_primitiva_em_H4`: a leitura primitiva de todo vetor de `H4` cai na reta
   desse vetor.

O QUE É LEITURA E NÃO TEOREMA: que `projPlus` seja o gráviton da natureza. O kernel chama
esse objeto de centro da torre da luz e de escada de helicidade; o teorema aqui é só a
álgebra. A escolha `K_∂ = a² P₊ + b² P₋` (gerador modular de dois níveis com as faces
espectrais de `genK`) é HIPÓTESE DE MODELO, nomeada: com outro `K_∂` o atrator é outro.
Nada aqui move `AFronteira` ([OPEN]). Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OGravitonDoKernelNoAtrator

open Matrix Filter Topology
open TGLExt.IALDJones TGLExt.IALDGraviton
open TGLExt.OPsibitEmH4 TGLExt.ABaseDeBellEmH4 TGLExt.OJDeTomitaNoVetorDeBell
open TGLExt.OSemigrupoDeLindbladDaFronteira TGLExt.OGravitonEAImagemDaLeitura

abbrev M : Type := Matrix (Fin 2) (Fin 2) ℂ

theorem hP : projPlus * projPlus = projPlus := spectral_projections_are_idempotent.1

theorem hH : projPlusᴴ = projPlus := projPlus_star

theorem projMinus_entries :
    projMinus = !![(2⁻¹ : ℂ), Complex.I * 2⁻¹; -(Complex.I * 2⁻¹), 2⁻¹] := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [projMinus, genK, Matrix.smul_apply, Matrix.add_apply] <;> ring

/-- ★ O centro é o produto das duas fases conjugadas da luz. -/
theorem o_centro_e_o_produto_das_duas_luzes :
    projPlus = (1 / 2 : ℂ) • Matrix.vecMulVec lightPlus lightMinus := by
  rw [projPlus_entries]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [lightPlus, lightMinus] <;> ring

/-- O mesmo centro, como o kernel o escreve: a escada de helicidade. -/
theorem o_centro_e_a_escada :
    (1 / 4 : ℂ) • (Matrix.vecMulVec lightPlus lightPlus * Matrix.vecMulVec lightMinus lightMinus)
      = projPlus := (projPlus_stationed_is_the_helicity_ladder 0 0).1

theorem o_outro_canto : (1 : M) - projPlus = projMinus := by
  rw [← spectral_projections_split_the_identity.1]
  abel

/-- O conjugado do centro: as duas luzes na outra ordem. -/
theorem o_conjugado_e_o_produto_na_outra_ordem :
    projMinus = (1 / 2 : ℂ) • Matrix.vecMulVec lightMinus lightPlus := by
  rw [projMinus_entries]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [lightPlus, lightMinus] <;> ring

/-- Um operador de posto um lê qualquer `ρ` como um múltiplo de si mesmo. -/
theorem o_posto_um_le_um_numero (c : ℂ) (u v : Fin 2 → ℂ) (ρ : M) :
    (c • Matrix.vecMulVec u v) * ρ * (c • Matrix.vecMulVec u v)
      = ((c • Matrix.vecMulVec u v) * ρ).trace • (c • Matrix.vecMulVec u v) := by
  ext i j
  simp only [Matrix.mul_apply, Fin.sum_univ_two, Matrix.trace, Matrix.diag_apply,
    Matrix.smul_apply, Matrix.vecMulVec_apply, smul_eq_mul]
  ring

/-- ★ A leitura primitiva de qualquer `ρ` é o centro do gráviton vezes um número. -/
theorem a_leitura_primitiva_e_o_graviton (ρ : M) :
    jonesReading projPlus ρ = (projPlus * ρ).trace • projPlus := by
  unfold jonesReading
  rw [o_centro_e_o_produto_das_duas_luzes]
  exact o_posto_um_le_um_numero _ _ _ ρ

theorem a_leitura_do_conjugado (ρ : M) :
    jonesReading projMinus ρ = (projMinus * ρ).trace • projMinus := by
  unfold jonesReading
  rw [o_conjugado_e_o_produto_na_outra_ordem]
  exact o_posto_um_le_um_numero _ _ _ ρ

theorem a_leitura_pelos_cantos_no_kernel (ρ : M) :
    leituraDe projPlus ρ = (projPlus * ρ).trace • projPlus + (projMinus * ρ).trace • projMinus := by
  rw [← a_leitura_primitiva_e_o_graviton, ← a_leitura_do_conjugado]
  unfold leituraDe jonesReading
  rw [o_outro_canto]

/-- ★ O gerador de Lindblad se anula no centro do gráviton. -/
theorem o_graviton_esta_no_atrator (a b : ℝ) :
    geradorDe (saltoDe projPlus a b)
      ((1 / 4 : ℂ) • (Matrix.vecMulVec lightPlus lightPlus
        * Matrix.vecMulVec lightMinus lightMinus)) = 0 := by
  rw [o_centro_e_a_escada, o_gerador_do_idempotente projPlus hP hH]
  have h : projPlus * projPlus * (1 - projPlus) + (1 - projPlus) * projPlus * projPlus = 0 := by
    simp only [hP, Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_one, Matrix.one_mul, sub_self,
      Matrix.zero_mul, add_zero]
  rw [h, smul_zero]

/-- ★ O atrator é o plano gerado pelo centro do gráviton e pelo seu conjugado. -/
theorem o_atrator_e_gerado_pelo_graviton_e_pelo_conjugado (a b : ℝ) (hab : a ≠ b) (ρ : M) :
    geradorDe (saltoDe projPlus a b) ρ = 0
      ↔ ρ = (projPlus * ρ).trace • projPlus + (projMinus * ρ).trace • projMinus := by
  rw [o_atrator_do_idempotente projPlus hP hH a b hab, a_leitura_pelos_cantos_no_kernel]
  exact eq_comm

/-- ★ A derivada do transporte no zero se anula exatamente no plano do gráviton. -/
theorem a_derivada_no_zero_se_anula_no_graviton (a b : ℝ) (hab : a ≠ b) (ρ : M) :
    (∀ p q, HasDerivAt (fun s : ℝ => fluxoDe projPlus a b s ρ p q) 0 0)
      ↔ ρ = (projPlus * ρ).trace • projPlus + (projMinus * ρ).trace • projMinus := by
  rw [a_derivada_no_zero_se_anula_na_leitura_dos_cantos projPlus hP hH a b hab,
    a_leitura_pelos_cantos_no_kernel]
  exact eq_comm

/-- O transporte de qualquer estado tende ao plano do gráviton. -/
theorem o_transporte_tende_ao_graviton (a b : ℝ) (hab : a ≠ b) (ρ : M) (p q : Fin 2) :
    Tendsto (fun t : ℝ => fluxoDe projPlus a b t ρ p q) atTop
      (𝓝 (((projPlus * ρ).trace • projPlus + (projMinus * ρ).trace • projMinus) p q)) := by
  rw [← a_leitura_pelos_cantos_no_kernel]
  exact o_fluxo_tende_a_leitura projPlus a b hab ρ p q

/-- O canto `P₊` do atrator é a reta do gráviton. -/
theorem o_canto_do_atrator_e_o_graviton (ρ : M) :
    projPlus * leituraDe projPlus ρ * projPlus = (projPlus * ρ).trace • projPlus := by
  rw [o_canto_da_leitura projPlus hP, ← a_leitura_primitiva_e_o_graviton]
  rfl

/-! ## Em `H4`, pela indexação total -/

/-- A matriz do kernel (índices `Fin 2`) vista com índices de bit. -/
def emBool (a : M) : M2 := Matrix.of fun i j => a (if i then 1 else 0) (if j then 1 else 0)

/-- O vetor do kernel (índices `Fin 2`) como vetor de um bit. -/
noncomputable def vetBool (v : Fin 2 → ℂ) : H2 := WithLp.toLp 2 (fun b => v (if b then 1 else 0))

/-- ★ Em `H4`, o centro do gráviton é o vetor produto das duas fases da luz. -/
theorem o_centro_do_graviton_em_H4 :
    esq (emBool projPlus) Ω = (r / 2) • tensor (vetBool lightPlus) (vetBool lightMinus) := by
  ext ⟨i, j⟩
  rw [esq_Omega, o_centro_e_o_produto_das_duas_luzes]
  cases i <;> cases j <;>
    simp [emBool, vetBool, lightPlus, lightMinus] <;> ring

/-- ★ Em `H4`, a leitura primitiva de todo vetor cai na reta do gráviton. -/
theorem a_leitura_primitiva_em_H4 (a : M) :
    esq (emBool (jonesReading projPlus a)) Ω
      = ((projPlus * a).trace * (r / 2)) • tensor (vetBool lightPlus) (vetBool lightMinus) := by
  have h0 := o_centro_do_graviton_em_H4
  ext ⟨i, j⟩
  have h := congrArg (fun x : H4 => x (i, j)) h0
  simp only [esq_Omega, PiLp.smul_apply, smul_eq_mul] at h
  rw [esq_Omega, a_leitura_primitiva_e_o_graviton]
  simp only [emBool, Matrix.of_apply, Matrix.smul_apply, smul_eq_mul, PiLp.smul_apply] at h ⊢
  linear_combination (projPlus * a).trace * h

end TGLExt.OGravitonDoKernelNoAtrator


/-!
# O passo `1 − betatgl` de `OPassoEOFim` é o fluxo sem salto do Lindblad da fronteira (candidato, 15/12/2026)

A ponte formal que faltava entre `OPassoEOFim` (o peso `(1 − β)^(k · custoCNF φ x)`) e
`OLindbladDaFronteiraEmH4` (o salto `√betatgl · √K`).

O sistema: os estados são as atribuições `Fin n → Bool`. Cada cláusula `C` da fórmula dá um
gerador modular `K_C`, o projetor das atribuições que a violam (`viola C`), e um salto
`√betatgl · K_C`. Um PASSO DA FÓRMULA é a composição dos passos SEM SALTO de todas as
cláusulas (`passoDaFormula`).

* `★ o_passo_da_formula_na_populacao`: um passo multiplica a população da atribuição `x`
  por `(1 − betatgl)^(custoCNF φ x)`.
* `★ depois_de_k_passos_o_peso_e_o_de_OPassoEOFim`: depois de `k` passos, por
  `(1 − betatgl)^(k · custoCNF φ x)`. É, letra por letra, o peso de `OPassoEOFim`.
* `o_nome_fica_inteiro_no_lindblad`: a atribuição que não viola nada guarda a população.
* `a_soma_lida_e_o_traco`: partindo da identidade (todas as atribuições com peso 1), o
  traço depois de `k` passos é a soma lida `∑ₓ (1 − betatgl)^(k · custoCNF φ x)`.
* `★ o_ciclo_fecha_no_traco`: com `0 ≤ betatgl < 1`, o traço depois de `k` passos sem salto
  decide TODA fórmula de `n` variáveis (`SAT φ ↔ 1 ≤ traço`) se e somente se
  `n · ln 2 < k · (−ln (1 − betatgl))`. É `OPassoEOFim.o_passo_um_menos_beta_fecha_o_ciclo`
  dito no estado.

O QUE ISTO DIZ E O QUE NÃO DIZ: o passo de `OPassoEOFim` é a parte SEM SALTO do gerador de
Lindblad com um salto por cláusula; por isso o traço cai (é a soma lida). O gerador
completo devolve no salto o que o passo tirou e preserva o traço
(`OLindbladDaFronteiraEmH4.o_passo_sem_salto_e_o_que_o_salto_devolve`). Como em
`OPassoEOFim`: o passo age sobre os `2ⁿ` pesos de uma vez; contar passos não é contar
letras de máquina. Nada aqui move `AFronteira` ([OPEN]). Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OPassoEOLindblad

open Matrix
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga TGLExt.OLindbladDaFronteiraEmH4

variable {n : ℕ}

/-- As atribuições que violam a cláusula. -/
def viola (C : Clausula n) : (Fin n → Bool) → Bool := fun x => !(satisfeita C x)

/-- Um passo da fórmula: o passo sem salto de cada cláusula, com o salto `√betatgl · K_C`. -/
noncomputable def passoDaFormula (betatgl : ℝ) (φ : CNF n)
    (ρ : Matrix (Fin n → Bool) (Fin n → Bool) ℂ) : Matrix (Fin n → Bool) (Fin n → Bool) ℂ :=
  (φ.map viola).foldr (fun S σ => semSalto betatgl (ind S) σ) ρ

/-- ★ Um passo multiplica a população de `x` por `(1 − betatgl)^(custoCNF φ x)`. -/
theorem o_passo_da_formula_na_populacao (betatgl : ℝ) (hb : 0 ≤ betatgl) (φ : CNF n)
    (ρ : Matrix (Fin n → Bool) (Fin n → Bool) ℂ) (x : Fin n → Bool) :
    passoDaFormula betatgl φ ρ x x = (((1 - betatgl) ^ custoCNF φ x : ℝ) : ℂ) * ρ x x := by
  unfold passoDaFormula
  rw [o_passo_de_muitos_saltos betatgl hb]
  have h : (φ.map viola).countP (fun S => S x) = custoCNF φ x := by
    rw [List.countP_map]
    rfl
  rw [h]

/-- ★ Depois de `k` passos: o peso de `OPassoEOFim`. -/
theorem depois_de_k_passos_o_peso_e_o_de_OPassoEOFim (betatgl : ℝ) (hb : 0 ≤ betatgl)
    (φ : CNF n) (k : ℕ) (ρ : Matrix (Fin n → Bool) (Fin n → Bool) ℂ) (x : Fin n → Bool) :
    ((passoDaFormula betatgl φ)^[k] ρ) x x
      = (((1 - betatgl) ^ (k * custoCNF φ x) : ℝ) : ℂ) * ρ x x := by
  induction k generalizing ρ with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply, ih, o_passo_da_formula_na_populacao betatgl hb]
    rw [Nat.succ_mul, pow_add]
    push_cast
    ring

/-- O Nome fica inteiro: a atribuição que não viola nada guarda a população. -/
theorem o_nome_fica_inteiro_no_lindblad (betatgl : ℝ) (hb : 0 ≤ betatgl) (φ : CNF n) (k : ℕ)
    (ρ : Matrix (Fin n → Bool) (Fin n → Bool) ℂ) (x : Fin n → Bool)
    (hx : custoCNF φ x = 0) : ((passoDaFormula betatgl φ)^[k] ρ) x x = ρ x x := by
  rw [depois_de_k_passos_o_peso_e_o_de_OPassoEOFim betatgl hb, hx]
  simp

/-- A soma lida é o traço do estado depois de `k` passos, partindo da identidade. -/
theorem a_soma_lida_e_o_traco (betatgl : ℝ) (hb : 0 ≤ betatgl) (φ : CNF n) (k : ℕ) :
    ((passoDaFormula betatgl φ)^[k] 1).trace
      = ((∑ x : Fin n → Bool, (1 - betatgl) ^ (k * custoCNF φ x) : ℝ) : ℂ) := by
  unfold Matrix.trace
  push_cast
  refine Finset.sum_congr rfl fun x _ => ?_
  rw [diag_apply, depois_de_k_passos_o_peso_e_o_de_OPassoEOFim betatgl hb]
  simp

/-- ★ O ciclo fecha no traço: o traço depois de `k` passos sem salto decide toda fórmula se
    e somente se os passos pagam a carga. -/
theorem o_ciclo_fecha_no_traco (n : ℕ) (betatgl : ℝ) (hb : 0 ≤ betatgl) (hb1 : betatgl < 1)
    (k : ℕ) :
    (∀ φ : CNF n, (SAT φ ↔ 1 ≤ (((passoDaFormula betatgl φ)^[k] 1).trace).re))
      ↔ (n : ℝ) * Real.log 2 < (k : ℝ) * (-Real.log (1 - betatgl)) := by
  rw [← OPassoEOFim.o_passo_um_menos_beta_fecha_o_ciclo n betatgl hb1 k]
  have h : ∀ φ : CNF n, (((passoDaFormula betatgl φ)^[k] 1).trace).re
      = ∑ x : Fin n → Bool, (1 - betatgl) ^ (k * custoCNF φ x) := fun φ => by
    rw [a_soma_lida_e_o_traco betatgl hb, Complex.ofReal_re]
  simp only [h]

end TGLExt.OPassoEOLindblad

