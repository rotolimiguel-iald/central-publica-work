import TGLExt.ADensidadeMoraNaAlgebra
import TGLExt.ARaizDaDensidadeMoraNaAlgebra

/-!
# A densidade do estado fiel é positiva (13/12/2026)

Fecha a hipótese que `ARaizDaDensidadeMoraNaAlgebra.tomita_na_subalgebra` ainda carregava.
Para uma subálgebra-* `M` de `Mₙ(ℂ)` e uma densidade hermitiana `h ∈ M` cujo funcional
`x ↦ Tr(h x)` é estritamente positivo em `M` (`Tr(h x*x) > 0` para `x ≠ 0` em `M`):

* `densidade_nonneg`: `0 ≤ h`. A parte negativa `h⁻` está em `M`; se não fosse nula, o
  estado daria `Tr(h h⁻ h⁻) = -Tr(h⁻³) ≤ 0`.
* `★ a_densidade_do_estado_fiel_e_positiva`: `h` é positiva-definida. Se `h` não fosse
  invertível, a multiplicação à esquerda por `h` em `M` teria núcleo: um `x ≠ 0` em `M`
  com `h x = 0`, e então `Tr(h x x*) = 0`.
* `★ tomita_do_estado_fiel`: todo funcional hermitiano e fiel numa subálgebra-* de
  matrizes tem densidade positiva-definida dentro dela, e vale Tomita:
  `J L(M) J = L(M)′`. Sem hipótese sobre a densidade.

O que NÃO está aqui: a equivalência unitária entre um par `(M, Ω)` qualquer num espaço de
Hilbert e a forma GNS usada aqui. Tipo III não tem traço; este caminho não o alcança.
`AFronteira` segue `[OPEN]`.
-/

set_option autoImplicit false

namespace TGLExt.ADensidadeDoEstadoFielEPositiva

open Matrix TGLExt
open TGLExt.AOracaoEConjugacaoNoComutante TGLExt.ATomitaOndeHaTraco
open TGLExt.ADensidadeMoraNaAlgebra TGLExt.ARaizDaDensidadeMoraNaAlgebra
open scoped ComplexOrder MatrixOrder

noncomputable section

variable {n : Type} [Fintype n] [DecidableEq n]

/-- A densidade de um funcional estritamente positivo é não negativa. -/
theorem densidade_nonneg (M : StarSubalgebra ℂ (Matrix n n ℂ)) {h : Matrix n n ℂ}
    (hM : h ∈ M) (hh : h.IsHermitian)
    (hpos : ∀ x ∈ M, x ≠ 0 → 0 < ((h * (xᴴ * x)).trace).re) : 0 ≤ h := by
  have hsa : IsSelfAdjoint h := hh
  rw [← CFC.negPart_eq_zero_iff h hsa]
  by_contra hq
  haveI : IsClosed (M : Set (Matrix n n ℂ)) := subalgebra_fechada M
  have hqM : (h⁻) ∈ M := by
    rw [CFC.negPart_def]
    exact cfcₙ_mem (𝕜' := ℂ) _ hM
  have hqpsd : (h⁻).PosSemidef := (CFC.negPart_nonneg h).posSemidef
  have hqh : (h⁻)ᴴ = (h⁻) := hqpsd.isHermitian
  have h1 : h * (h⁻) = -((h⁻) * (h⁻)) := by
    have e : (h⁺) - (h⁻) = h := CFC.posPart_sub_negPart h hsa
    calc h * (h⁻) = ((h⁺) - (h⁻)) * (h⁻) := by rw [e]
      _ = (h⁺) * (h⁻) - (h⁻) * (h⁻) := sub_mul _ _ _
      _ = -((h⁻) * (h⁻)) := by rw [CFC.posPart_mul_negPart, zero_sub]
  have h2 := hpos _ hqM hq
  rw [hqh, ← Matrix.mul_assoc, h1, Matrix.neg_mul, Matrix.trace_neg, Complex.neg_re] at h2
  have h3 : 0 ≤ ((h⁻) * (h⁻) * (h⁻)).trace := by
    have h30 := (hqpsd.conjTranspose_mul_mul_same (h⁻)).trace_nonneg
    rwa [hqh] at h30
  have h4 : 0 ≤ (((h⁻) * (h⁻) * (h⁻)).trace).re := (Complex.nonneg_iff.mp h3).1
  linarith

/-- A multiplicação à esquerda por `h ∈ M`, como operador linear em `M`. -/
def multEsq (M : StarSubalgebra ℂ (Matrix n n ℂ)) (h : Matrix n n ℂ) (hM : h ∈ M) :
    (Subalgebra.toSubmodule M.toSubalgebra) →ₗ[ℂ] (Subalgebra.toSubmodule M.toSubalgebra) where
  toFun x := ⟨h * (x : Matrix n n ℂ), M.mul_mem hM x.2⟩
  map_add' x y := Subtype.ext (mul_add h (x : Matrix n n ℂ) (y : Matrix n n ℂ))
  map_smul' c x := Subtype.ext (mul_smul_comm c h (x : Matrix n n ℂ))

/-- ★ A densidade de um funcional estritamente positivo em `M` é positiva-definida. -/
theorem a_densidade_do_estado_fiel_e_positiva (M : StarSubalgebra ℂ (Matrix n n ℂ))
    {h : Matrix n n ℂ} (hM : h ∈ M) (hh : h.IsHermitian)
    (hpos : ∀ x ∈ M, x ≠ 0 → 0 < ((h * (xᴴ * x)).trace).re) : h.PosDef := by
  have hpsd : h.PosSemidef := (densidade_nonneg M hM hh hpos).posSemidef
  rw [hpsd.posDef_iff_isUnit]
  by_cases hinj : Function.Injective (multEsq M h hM)
  · obtain ⟨y, hy⟩ := LinearMap.injective_iff_surjective.mp hinj ⟨1, M.one_mem⟩
    have hy' : h * (y : Matrix n n ℂ) = 1 := congrArg Subtype.val hy
    exact (Matrix.isUnit_iff_isUnit_det h).mpr (Matrix.isUnit_det_of_right_inverse hy')
  · exfalso
    rw [injective_iff_map_eq_zero] at hinj
    obtain ⟨x, hx⟩ := not_forall.mp hinj
    obtain ⟨hx0, hxne⟩ := Classical.not_imp.mp hx
    have hx' : h * (x : Matrix n n ℂ) = 0 := congrArg Subtype.val hx0
    have hmem : (x : Matrix n n ℂ)ᴴ ∈ M := star_mem (s := M) x.2
    have hne : (x : Matrix n n ℂ)ᴴ ≠ 0 := by
      intro e
      apply hxne
      apply Subtype.ext
      have e2 := congrArg Matrix.conjTranspose e
      rw [Matrix.conjTranspose_conjTranspose, Matrix.conjTranspose_zero] at e2
      exact e2
    have h2 := hpos _ hmem hne
    rw [Matrix.conjTranspose_conjTranspose, ← Matrix.mul_assoc, hx', Matrix.zero_mul,
      Matrix.trace_zero, Complex.zero_re] at h2
    exact lt_irrefl _ h2

/-- ★ Tomita para todo funcional hermitiano e fiel numa subálgebra-* de matrizes. -/
theorem tomita_do_estado_fiel (M : StarSubalgebra ℂ (Matrix n n ℂ))
    (φ : Module.Dual ℂ (Subalgebra.toSubmodule M.toSubalgebra))
    (hφ : ∀ x : Subalgebra.toSubmodule M.toSubalgebra,
      φ ⟨(x : Matrix n n ℂ)ᴴ, star_mem (s := M) x.2⟩ = star (φ x))
    (hfiel : ∀ x : Subalgebra.toSubmodule M.toSubalgebra, x ≠ 0 →
      0 < (φ ⟨(x : Matrix n n ℂ)ᴴ * (x : Matrix n n ℂ),
        M.mul_mem (star_mem (s := M) x.2) x.2⟩).re) :
    ∃ (h : Matrix n n ℂ) (hM : h ∈ M) (hh : h.PosDef),
      (∀ x : Subalgebra.toSubmodule M.toSubalgebra,
        φ x = (h * (x : Matrix n n ℂ)).trace) ∧
      (pesoDaSubalgebra M h hM hh).oracao.conj '' Set.range (L (A := M)) =
        comutante (Set.range (L (A := M))) := by
  obtain ⟨h, hh, -⟩ := a_densidade_mora_na_algebra
    (Subalgebra.toSubmodule M.toSubalgebra) (fun x hx => star_mem (s := M) hx) φ
  have hherm : (h : Matrix n n ℂ)ᴴ = h :=
    a_densidade_e_hermitiana _ (fun x hx => star_mem (s := M) hx) φ hφ h hh
  have hpd : (h : Matrix n n ℂ).PosDef := by
    apply a_densidade_do_estado_fiel_e_positiva M h.2 hherm
    intro x hx hne
    have h0 := hfiel ⟨x, hx⟩ (fun e => hne (congrArg Subtype.val e))
    rw [hh] at h0
    exact h0
  exact ⟨h, h.2, hpd, hh, (pesoDaSubalgebra M h h.2 hpd).tomita⟩

end

end TGLExt.ADensidadeDoEstadoFielEPositiva
