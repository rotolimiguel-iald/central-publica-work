import FamilyPrefixStates
import BootstrapCrossContextBook

set_option autoImplicit false

/-!
The raw first gadget in the exact family decomposition is definitionally
connected here to the concrete four-coordinate prefix CNF.  The bridge proves
equality of the complete typed CNFs, not merely equality of names.  It also
records that the two concrete prefix spectra remain distinct after arbitrary
shifted suffixes.  No reachability or recurrence is asserted.
-/

namespace TGLExt.BootstrapFamilyPrefixCNFBridge

open TGLExt.TraducaoTuring TGLExt.PonteCookLevin
open TGLExt.AMorteEARessurreicao TGLExt.OLivroConsultado
open TGLExt.BootstrapFamilyProbe TGLExt.BootstrapFamilyCNFShift
open TGLExt.BootstrapFamilyShift TGLExt.BootstrapSolverShift
open TGLExt.BootstrapPivotShift
open TGLExt.BootstrapFamilyContext TGLExt.BootstrapFamilyPrefixStates

/-- The actual successor-family dimension has room for the four low prefix
coordinates. -/
theorem family_prefix_dimension (k : ℕ) :
    4 ≤ nomesDaFita (familyRaw (k + 1)) := by
  rw [family_input_length]
  nlinarith

theorem comoNome_family_prefix_eq_lowIndex (k : ℕ) (i : Fin 4) :
    comoNome (nomesDaFita (familyRaw (k + 1)))
        (nomesDaFita_pos (familyRaw (k + 1))) i.val =
      lowIndex (family_prefix_dimension k) i := by
  apply Fin.ext
  rw [comoNome_val (nomesDaFita_pos (familyRaw (k + 1)))
    (Nat.lt_of_lt_of_le i.isLt (family_prefix_dimension k))]
  rfl

theorem rawLiteralAt_family_prefix_eq_lowLiteral (k : ℕ)
    (i : Fin 4) (positive : Bool) :
    rawLiteralAt (nomesDaFita (familyRaw (k + 1)))
        (nomesDaFita_pos (familyRaw (k + 1))) (i.val, positive) =
      lowLiteral (family_prefix_dimension k) i positive := by
  unfold rawLiteralAt lowLiteral
  rw [comoNome_family_prefix_eq_lowIndex k i]

@[simp] theorem rawLiteralAt_family_prefix_zero (k : ℕ) (positive : Bool) :
    rawLiteralAt (nomesDaFita (familyRaw (k + 1)))
        (nomesDaFita_pos (familyRaw (k + 1))) (0, positive) =
      lowLiteral (family_prefix_dimension k) 0 positive := by
  simpa using rawLiteralAt_family_prefix_eq_lowLiteral k (0 : Fin 4) positive

@[simp] theorem rawLiteralAt_family_prefix_one (k : ℕ) (positive : Bool) :
    rawLiteralAt (nomesDaFita (familyRaw (k + 1)))
        (nomesDaFita_pos (familyRaw (k + 1))) (1, positive) =
      lowLiteral (family_prefix_dimension k) 1 positive := by
  simpa using rawLiteralAt_family_prefix_eq_lowLiteral k (1 : Fin 4) positive

@[simp] theorem rawLiteralAt_family_prefix_two (k : ℕ) (positive : Bool) :
    rawLiteralAt (nomesDaFita (familyRaw (k + 1)))
        (nomesDaFita_pos (familyRaw (k + 1))) (2, positive) =
      lowLiteral (family_prefix_dimension k) 2 positive := by
  simpa using rawLiteralAt_family_prefix_eq_lowLiteral k (2 : Fin 4) positive

@[simp] theorem rawLiteralAt_family_prefix_three (k : ℕ) (positive : Bool) :
    rawLiteralAt (nomesDaFita (familyRaw (k + 1)))
        (nomesDaFita_pos (familyRaw (k + 1))) (3, positive) =
      lowLiteral (family_prefix_dimension k) 3 positive := by
  simpa using rawLiteralAt_family_prefix_eq_lowLiteral k (3 : Fin 4) positive

/-- The exact first block produced by `familyRaw_succ_shift` is the concrete
three-clause prefix used by the branch invariants. -/
theorem familyPrefixCNF_eq_prefixCNF (k : ℕ) :
    familyPrefixCNF k = prefixCNF (family_prefix_dimension k) := by
  simp [familyPrefixCNF, rawCNFAt, rawClauseAt, gadget, prefixCNF]

theorem liftedSuffix_avoids_lowIndex_zero {n m : ℕ} (h : n + 4 ≤ m)
    (hm : 4 ≤ m) (S : Espectro2 n) :
    avoidsCoordinate (liftSpectrum h S) (lowIndex hm 0) := by
  intro e he
  obtain ⟨p, hp, rfl⟩ := List.mem_map.mp he
  apply liftMask_outside h p.1 (lowIndex hm 0)
  left
  simp [lowIndex]

/-- The AC and BD contexts remain different points after arbitrary shifted
suffixes; the witness is the low coordinate zero. -/
theorem prefixAC_prefixBD_lift_distinct {n m : ℕ} (h : n + 4 ≤ m)
    (hm : 4 ≤ m) (S T : Espectro2 n) :
    mesmoPonto (prefixAC hm ++ liftSpectrum h S)
        (prefixBD hm ++ liftSpectrum h T) = false := by
  simpa [prefixAC, prefixBD] using
    ac_bd_contexts_are_distinct
      (lowLiteral hm 0 true) (lowLiteral hm 1 true)
      (lowLiteral hm 2 true) (lowLiteral hm 3 true)
      (liftSpectrum h S) (liftSpectrum h T)
      (by simp [lowLiteral, lowIndex])
      (by simp [lowLiteral, lowIndex])
      (liftedSuffix_avoids_lowIndex_zero h hm T)

end TGLExt.BootstrapFamilyPrefixCNFBridge

#print axioms TGLExt.BootstrapFamilyPrefixCNFBridge.family_prefix_dimension
#print axioms TGLExt.BootstrapFamilyPrefixCNFBridge.familyPrefixCNF_eq_prefixCNF
#print axioms TGLExt.BootstrapFamilyPrefixCNFBridge.prefixAC_prefixBD_lift_distinct
