import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Complex.RealDeriv
import Mathlib.Analysis.Matrix.PosDef
import TGLExt.OLindbladDaFronteiraEmH4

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
