import FamilyContextSeparation

set_option autoImplicit false

/-!
The raw shift and the finite-index embedding used by the proposed recurrence.
No transition simulation or recurrence is claimed in this file.
-/

namespace TGLExt.BootstrapFamilyShift

open TGLExt.TraducaoTuring TGLExt.PonteCookLevin
open TGLExt.BootstrapFamilyProbe

def shiftPair4 (p : ℕ × Bool) : ℕ × Bool := (p.1 + 4, p.2)

def shiftClause4 (C : List (ℕ × Bool)) : List (ℕ × Bool) :=
  C.map shiftPair4

def shiftRaw4 (φ : FormulaCrua) : FormulaCrua :=
  φ.map shiftClause4

theorem shiftRaw4_append (φ ψ : FormulaCrua) :
    shiftRaw4 (φ ++ ψ) = shiftRaw4 φ ++ shiftRaw4 ψ := by
  simp [shiftRaw4]

theorem shiftRaw4_gadget (i : ℕ) :
    shiftRaw4 (gadget i) = gadget (i + 1) := by
  simp [shiftRaw4, shiftClause4, shiftPair4, gadget]
  omega

theorem shiftRaw4_core (k : ℕ) :
    shiftRaw4 (condemnedCore k) = condemnedCore (k + 1) := by
  simp [shiftRaw4, shiftClause4, shiftPair4, condemnedCore]
  omega

theorem shiftRaw4_gadgets (k : ℕ) :
    shiftRaw4 ((List.range k).flatMap gadget) =
      (List.range' 1 k).flatMap gadget := by
  induction k with
  | zero => simp [shiftRaw4]
  | succ k ih =>
      rw [List.range_succ, List.flatMap_append]
      simp only [List.flatMap_singleton]
      rw [shiftRaw4_append, ih, shiftRaw4_gadget]
      rw [List.range'_concat]
      simp [Nat.add_comm]

/-- Exact raw decomposition: one gadget followed by a four-coordinate shift of the smaller family. -/
theorem familyRaw_succ_shift (k : ℕ) :
    familyRaw (k + 1) = gadget 0 ++ shiftRaw4 (familyRaw k) := by
  unfold familyRaw
  rw [List.range_eq_range', List.range'_succ]
  simp only [List.flatMap_cons, Nat.zero_add]
  rw [shiftRaw4_append, shiftRaw4_gadgets, shiftRaw4_core]
  rfl

theorem family_dimension_shift_bound (k : ℕ) :
    nomesDaFita (familyRaw k) + 4 ≤ nomesDaFita (familyRaw (k + 1)) := by
  rw [family_input_length, family_input_length]
  nlinarith

def shiftFin4 {n m : ℕ} (h : n + 4 ≤ m) (i : Fin n) : Fin m :=
  ⟨i.val + 4, by omega⟩

@[simp] theorem shiftFin4_val {n m : ℕ} (h : n + 4 ≤ m) (i : Fin n) :
    (shiftFin4 h i).val = i.val + 4 := rfl

def shiftLiteral4 {n m : ℕ} (h : n + 4 ≤ m) (l : Literal n) : Literal m :=
  ⟨shiftFin4 h l.var, l.pos⟩

@[simp] theorem shiftLiteral4_pos {n m : ℕ} (h : n + 4 ≤ m) (l : Literal n) :
    (shiftLiteral4 h l).pos = l.pos := rfl

@[simp] theorem shiftLiteral4_var_val {n m : ℕ} (h : n + 4 ≤ m) (l : Literal n) :
    (shiftLiteral4 h l).var.val = l.var.val + 4 := rfl

theorem shiftLiteral4_var_ge_four {n m : ℕ} (h : n + 4 ≤ m) (l : Literal n) :
    4 ≤ (shiftLiteral4 h l).var.val := by
  simp

theorem comoNome_shift4 {n m : ℕ} (hn : 0 < n) (hm : 0 < m)
    (h : n + 4 ≤ m) (i : ℕ) (hi : i < n) :
    comoNome m hm (i + 4) = shiftFin4 h (comoNome n hn i) := by
  apply Fin.ext
  change (comoNome m hm (i + 4)).val = (comoNome n hn i).val + 4
  rw [comoNome_val hn hi, comoNome_val hm (by omega)]

#print axioms familyRaw_succ_shift
#print axioms family_dimension_shift_bound
#print axioms comoNome_shift4

end TGLExt.BootstrapFamilyShift
