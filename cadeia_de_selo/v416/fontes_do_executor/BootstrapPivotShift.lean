import TGLExt.OSolverGF2_Parte4
import FamilyShiftEmbedding

set_option autoImplicit false

/-!
The least active GF(2) coordinate commutes with the concrete four-coordinate shift.
The lifted mask is zero outside the image of `shiftFin4`; this file does not yet
transport equations, spectra, reduction, or row-echelon insertion.
-/

namespace TGLExt.BootstrapPivotShift

open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte4
open TGLExt.BootstrapFamilyShift TGLExt.AMorteEARessurreicao

variable {n m : ℕ}

theorem shiftFin4_injective (h : n + 4 ≤ m) :
    Function.Injective (shiftFin4 h) := by
  intro i j hij
  apply Fin.ext
  have hv := congrArg Fin.val hij
  simp only [shiftFin4_val] at hv
  omega

/-- A mask shifted by four coordinates and extended by zero away from that image. -/
def liftMask (h : n + 4 ≤ m) (a : Fin n → Bool) (j : Fin m) : Bool :=
  if hj : 4 ≤ j.val ∧ j.val < n + 4 then
    a ⟨j.val - 4, by omega⟩
  else
    false

@[simp] theorem liftMask_shiftFin4 (h : n + 4 ≤ m) (a : Fin n → Bool)
    (i : Fin n) :
    liftMask h a (shiftFin4 h i) = a i := by
  simp [liftMask, shiftFin4]

theorem liftMask_outside (h : n + 4 ≤ m) (a : Fin n → Bool) (j : Fin m)
    (hj : j.val < 4 ∨ n + 4 ≤ j.val) :
    liftMask h a j = false := by
  simp [liftMask]
  omega

theorem liftMask_eq_true_iff (h : n + 4 ≤ m) (a : Fin n → Bool) (j : Fin m) :
    liftMask h a j = true ↔
      ∃ i : Fin n, j = shiftFin4 h i ∧ a i = true := by
  constructor
  · intro hj
    unfold liftMask at hj
    split at hj
    · rename_i hs
      let i : Fin n := ⟨j.val - 4, by omega⟩
      refine ⟨i, ?_, ?_⟩
      · apply Fin.ext
        simp [i, shiftFin4]
        omega
      · exact hj
    · simp at hj
  · rintro ⟨i, rfl, hi⟩
    simpa using hi

theorem liftMask_xor (h : n + 4 ≤ m) (a b : Fin n → Bool) :
    liftMask h (xorPonto a b) = xorPonto (liftMask h a) (liftMask h b) := by
  funext j
  by_cases hj : 4 ≤ j.val ∧ j.val < n + 4
  · simp [liftMask, xorPonto, hj]
  · simp [liftMask, xorPonto, hj]

/-- `bitPivo` chooses the same least active bit after the monotone four-place shift. -/
theorem bitPivo_liftMask (h : n + 4 ≤ m) (a : Fin n → Bool) :
    bitPivo (liftMask h a) = Option.map (shiftFin4 h) (bitPivo a) := by
  cases hp : bitPivo a with
  | none =>
      cases hq : bitPivo (liftMask h a) with
      | none => rfl
      | some j =>
          have hj : liftMask h a j = true := bitPivo_spec (liftMask h a) j hq
          obtain ⟨i, _, hi⟩ := (liftMask_eq_true_iff h a j).mp hj
          have hz : a i = false := bitPivo_none_spec a hp i
          have hfalse : False := by simpa [hz] using hi
          exact hfalse.elim
  | some i =>
      simp only [Option.map_some]
      apply (bitPivo_iff (liftMask h a) (shiftFin4 h i)).2
      constructor
      · simpa using bitPivo_spec a i hp
      · intro j hj
        obtain ⟨k, rfl, hk⟩ := (liftMask_eq_true_iff h a j).mp hj
        have hik : i ≤ k := bitPivo_minimal a i hp k hk
        change i.val + 4 ≤ k.val + 4
        omega

end TGLExt.BootstrapPivotShift

#print axioms TGLExt.BootstrapPivotShift.shiftFin4_injective
#print axioms TGLExt.BootstrapPivotShift.liftMask_shiftFin4
#print axioms TGLExt.BootstrapPivotShift.liftMask_eq_true_iff
#print axioms TGLExt.BootstrapPivotShift.liftMask_xor
#print axioms TGLExt.BootstrapPivotShift.bitPivo_liftMask
