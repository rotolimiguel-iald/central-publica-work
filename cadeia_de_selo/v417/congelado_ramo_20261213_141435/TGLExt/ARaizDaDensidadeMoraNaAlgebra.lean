import TGLExt.FiniteTomita
import TGLExt.ATomitaOndeHaTraco

/-!
# A raiz da densidade mora na álgebra (13/12/2026)

Segunda metade da pedra entre `ATomitaOndeHaTraco` e a álgebra de von Neumann de dimensão
finita geral. Para uma subálgebra-* `M` de `Mₙ(ℂ)`:

* `subalgebra_fechada`: `M` é fechada (dimensão finita).
* `raiz_mem`: se `a ∈ M` e `0 ≤ a`, então `√a ∈ M` (cálculo funcional contínuo).
* `inversa_mem`: se `a ∈ M` é positiva-definida, então `a⁻¹ ∈ M`.
* `pesoDaSubalgebra`: dada a densidade `h ∈ M` positiva-definida, a álgebra `M` com o traço
  de matrizes restrito e a raiz quarta `√√h` é um `PesoComTraco`.
* `pesoDaSubalgebra_phi`: o estado desse peso é `x ↦ Tr(h x)`.
* `★ tomita_na_subalgebra`: logo vale Tomita em `M`: `J L(M) J = L(M)′`, com
  `J x = h^{1/2} x* h^{-1/2}`, para TODA subálgebra-* de matrizes e todo estado com
  densidade positiva-definida em `M`.

O que NÃO está aqui: que a densidade de um estado fiel (dada por
`ADensidadeMoraNaAlgebra`) seja positiva-definida como matriz, e a equivalência unitária
entre um par `(M, Ω)` qualquer e a forma GNS usada aqui. Tipo III não tem traço; este
caminho não o alcança. `AFronteira` segue `[OPEN]`.
-/

set_option autoImplicit false

namespace TGLExt.ARaizDaDensidadeMoraNaAlgebra

open Matrix TGLExt
open TGLExt.AOracaoEConjugacaoNoComutante TGLExt.ATomitaOndeHaTraco
open scoped ComplexOrder MatrixOrder

noncomputable section

variable {n : Type} [Fintype n] [DecidableEq n]

/-- Toda subálgebra-* de matrizes é fechada. -/
theorem subalgebra_fechada (M : StarSubalgebra ℂ (Matrix n n ℂ)) :
    IsClosed (M : Set (Matrix n n ℂ)) :=
  Submodule.closed_of_finiteDimensional (Subalgebra.toSubmodule M.toSubalgebra)

/-- A raiz de um elemento positivo de `M` está em `M`. -/
theorem raiz_mem (M : StarSubalgebra ℂ (Matrix n n ℂ)) {a : Matrix n n ℂ} (ha : a ∈ M)
    (hpos : 0 ≤ a) : CFC.sqrt a ∈ M := by
  haveI : IsClosed (M : Set (Matrix n n ℂ)) := subalgebra_fechada M
  rw [CFC.sqrt_eq_real_sqrt a hpos]
  exact cfcₙ_mem (𝕜' := ℂ) Real.sqrt ha

/-- A inversa de um elemento positivo-definido de `M` está em `M`. -/
theorem inversa_mem (M : StarSubalgebra ℂ (Matrix n n ℂ)) {a : Matrix n n ℂ} (ha : a ∈ M)
    (hpd : a.PosDef) : a⁻¹ ∈ M := by
  haveI : IsClosed (M : Set (Matrix n n ℂ)) := subalgebra_fechada M
  obtain ⟨u, rfl⟩ := hpd.isUnit
  rw [← Matrix.coe_units_inv, ← cfc_inv_id (R := ℝ) u hpd.isHermitian]
  exact cfc_mem (𝕜' := ℂ) _ ha

/-- A subálgebra com o traço restrito e a raiz quarta da densidade é um peso com traço. -/
def pesoDaSubalgebra (M : StarSubalgebra ℂ (Matrix n n ℂ)) (h : Matrix n n ℂ) (hM : h ∈ M)
    (hh : h.PosDef) : PesoComTraco M where
  tr :=
    { toFun := fun x => (x : Matrix n n ℂ).trace
      map_add' := fun x y => Matrix.trace_add (x : Matrix n n ℂ) (y : Matrix n n ℂ)
      map_smul' := fun c x => Matrix.trace_smul c (x : Matrix n n ℂ) }
  tr_comm := fun a b => Matrix.trace_mul_comm (a : Matrix n n ℂ) (b : Matrix n n ℂ)
  r := ⟨Omega (Omega h),
    raiz_mem M (raiz_mem M hM (rho_nonneg h hh)) (rho_nonneg (Omega h) (omega_posDef h hh))⟩
  ri := ⟨(Omega (Omega h))⁻¹,
    inversa_mem M
      (raiz_mem M (raiz_mem M hM (rho_nonneg h hh)) (rho_nonneg (Omega h) (omega_posDef h hh)))
      (omega_posDef (Omega h) (omega_posDef h hh))⟩
  r_star := Subtype.ext (omega_conjTranspose (Omega h))
  r_ri := Subtype.ext
    (Matrix.mul_nonsing_inv _ (omega_det_isUnit (Omega h) (omega_posDef h hh)))
  ri_r := Subtype.ext
    (Matrix.nonsing_inv_mul _ (omega_det_isUnit (Omega h) (omega_posDef h hh)))

/-- O estado do peso da subálgebra é `x ↦ Tr(h x)`. -/
theorem pesoDaSubalgebra_phi (M : StarSubalgebra ℂ (Matrix n n ℂ)) (h : Matrix n n ℂ)
    (hM : h ∈ M) (hh : h.PosDef) (x : M) :
    (pesoDaSubalgebra M h hM hh).phi x = (h * (x : Matrix n n ℂ)).trace := by
  show ((Omega (Omega h) * Omega (Omega h)) * (Omega (Omega h) * Omega (Omega h)) *
    (x : Matrix n n ℂ)).trace = _
  rw [omega_mul_self (Omega h) (omega_posDef h hh), omega_mul_self h hh]

/-- ★ Tomita em toda subálgebra-* de matrizes com densidade positiva-definida. -/
theorem tomita_na_subalgebra (M : StarSubalgebra ℂ (Matrix n n ℂ)) (h : Matrix n n ℂ)
    (hM : h ∈ M) (hh : h.PosDef) :
    ∃ W : PesoComTraco M, (∀ x : M, W.phi x = (h * (x : Matrix n n ℂ)).trace) ∧
      W.oracao.conj '' Set.range (L (A := M)) = comutante (Set.range (L (A := M))) :=
  ⟨pesoDaSubalgebra M h hM hh, pesoDaSubalgebra_phi M h hM hh,
    (pesoDaSubalgebra M h hM hh).tomita⟩

end

end TGLExt.ARaizDaDensidadeMoraNaAlgebra
