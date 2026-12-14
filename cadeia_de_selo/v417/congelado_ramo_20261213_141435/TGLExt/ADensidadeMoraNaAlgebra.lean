import Mathlib

/-!
# A densidade mora na álgebra (13/12/2026)

Primeira metade da pedra que falta entre `ATomitaOndeHaTraco` e a álgebra de von Neumann
de dimensão finita geral. Para um subespaço `M` de `Mₙ(ℂ)` fechado pela estrela (em
particular toda subálgebra-*), a forma do traço `(h, x) ↦ Tr(h x)` restrita a `M` é não
degenerada. Logo todo funcional linear em `M` tem uma densidade ÚNICA dentro de `M`:

* `formaDoTraco_injetiva`: `h ↦ Tr(h ·)` é injetiva em `M`.
* `★ a_densidade_mora_na_algebra`: para todo `φ : M → ℂ` linear existe um único `h ∈ M`
  com `φ(x) = Tr(h x)` para todo `x ∈ M`.
* `a_densidade_e_hermitiana`: se `φ(x*) = conj φ(x)`, então `h* = h`.

O que NÃO está aqui: que `h` seja positiva e invertível quando `φ` é estado fiel, e que
suas raízes fiquem em `M` (segunda metade da pedra). Nada disto conta passos de máquina;
`AFronteira` segue `[OPEN]`.
-/

set_option autoImplicit false

namespace TGLExt.ADensidadeMoraNaAlgebra

open Matrix
open scoped ComplexOrder

variable {n : Type} [Fintype n] [DecidableEq n]

/-- A forma do traço restrita a `M`: `h ↦ (x ↦ Tr(h x))`. -/
noncomputable def formaDoTraco (M : Submodule ℂ (Matrix n n ℂ)) : M →ₗ[ℂ] Module.Dual ℂ M :=
  LinearMap.mk₂ ℂ (fun h x : M => ((h : Matrix n n ℂ) * (x : Matrix n n ℂ)).trace)
    (by intro a b c; simp [add_mul, Matrix.trace_add])
    (by intro c a b; simp [Matrix.trace_smul])
    (by intro a b c; simp [mul_add, Matrix.trace_add])
    (by intro c a b; simp [Matrix.trace_smul])

theorem formaDoTraco_apply (M : Submodule ℂ (Matrix n n ℂ)) (h x : M) :
    formaDoTraco M h x = ((h : Matrix n n ℂ) * (x : Matrix n n ℂ)).trace := rfl

/-- A forma do traço é não degenerada em todo subespaço fechado pela estrela. -/
theorem formaDoTraco_injetiva (M : Submodule ℂ (Matrix n n ℂ))
    (hstar : ∀ x ∈ M, xᴴ ∈ M) : Function.Injective (formaDoTraco M) := by
  rw [injective_iff_map_eq_zero]
  intro h hh
  have h1 : formaDoTraco M h ⟨(h : Matrix n n ℂ)ᴴ, hstar _ h.2⟩ = 0 := by
    rw [hh]
    rfl
  rw [formaDoTraco_apply] at h1
  have h2 : (h : Matrix n n ℂ) = 0 := Matrix.trace_mul_conjTranspose_self_eq_zero_iff.mp h1
  exact Subtype.ext h2

/-- ★ Todo funcional linear em `M` tem densidade única dentro de `M`. -/
theorem a_densidade_mora_na_algebra (M : Submodule ℂ (Matrix n n ℂ))
    (hstar : ∀ x ∈ M, xᴴ ∈ M) (φ : Module.Dual ℂ M) :
    ∃! h : M, ∀ x : M, φ x = ((h : Matrix n n ℂ) * (x : Matrix n n ℂ)).trace := by
  have hinj := formaDoTraco_injetiva M hstar
  have hsurj : Function.Surjective (formaDoTraco M) :=
    (LinearMap.injective_iff_surjective_of_finrank_eq_finrank
      (Subspace.dual_finrank_eq (K := ℂ) (V := M)).symm).mp hinj
  obtain ⟨h, hh⟩ := hsurj φ
  refine ⟨h, fun x => ?_, fun h' hh' => ?_⟩
  · rw [← hh]
    rfl
  · apply hinj
    rw [hh]
    exact LinearMap.ext fun x => (hh' x).symm

/-- Se o funcional é hermitiano, a densidade é hermitiana. -/
theorem a_densidade_e_hermitiana (M : Submodule ℂ (Matrix n n ℂ))
    (hstar : ∀ x ∈ M, xᴴ ∈ M) (φ : Module.Dual ℂ M)
    (hφ : ∀ x : M, φ ⟨(x : Matrix n n ℂ)ᴴ, hstar _ x.2⟩ = star (φ x))
    (h : M) (hh : ∀ x : M, φ x = ((h : Matrix n n ℂ) * (x : Matrix n n ℂ)).trace) :
    (h : Matrix n n ℂ)ᴴ = h := by
  have key : formaDoTraco M ⟨(h : Matrix n n ℂ)ᴴ, hstar _ h.2⟩ = formaDoTraco M h := by
    refine LinearMap.ext fun x => ?_
    have e : ((h : Matrix n n ℂ) * (x : Matrix n n ℂ)ᴴ).trace = star (φ x) :=
      (hh ⟨(x : Matrix n n ℂ)ᴴ, hstar _ x.2⟩).symm.trans (hφ x)
    have e2 := congrArg star e
    rw [star_star, ← Matrix.trace_conjTranspose, Matrix.conjTranspose_mul,
      Matrix.conjTranspose_conjTranspose, Matrix.trace_mul_comm] at e2
    have e3 : formaDoTraco M h x = φ x := (hh x).symm
    rw [e3]
    exact e2
  exact congrArg Subtype.val (formaDoTraco_injetiva M hstar key)

end TGLExt.ADensidadeMoraNaAlgebra
