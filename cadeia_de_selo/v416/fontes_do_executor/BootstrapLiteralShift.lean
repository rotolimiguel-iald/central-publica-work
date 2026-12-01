import BootstrapLowPrefixShift

set_option autoImplicit false

/-!
Transport of the literal equation and the three local literal predicates through
the four-coordinate shift, in the presence of an arbitrary low-coordinate
prefix spectrum.  No closure, descent, or recurrence is asserted here.
-/

namespace TGLExt.BootstrapLiteralShift

open TGLExt.TraducaoTuring TGLExt.AMorteEARessurreicao
open TGLExt.OSolverGF2 TGLExt.OSinalDeRetorno TGLExt.OFechoDoCampo
open TGLExt.BootstrapFamilyContext TGLExt.BootstrapFamilyShift
open TGLExt.BootstrapPivotShift TGLExt.BootstrapSolverShift
open TGLExt.BootstrapLowPrefixShift

variable {n m : ℕ}

theorem mascaraDeLiteral_shiftLiteral4 (h : n + 4 ≤ m) (l : Literal n) :
    mascaraDeLiteral (shiftLiteral4 h l) =
      liftMask h (mascaraDeLiteral l) := by
  funext j
  rw [Bool.eq_iff_iff]
  constructor
  · intro hj
    have heq : j = shiftFin4 h l.var := by
      change decide (j = shiftFin4 h l.var) = true at hj
      exact of_decide_eq_true hj
    subst j
    simp [mascaraDeLiteral]
  · intro hj
    obtain ⟨i, hji, hi⟩ := (liftMask_eq_true_iff h (mascaraDeLiteral l) j).mp hj
    have hil : i = l.var := by
      exact of_decide_eq_true (by simpa [mascaraDeLiteral] using hi)
    subst i
    rw [hji]
    simp [mascaraDeLiteral, shiftLiteral4]

@[simp] theorem valorDeLiteral_shiftLiteral4 (h : n + 4 ≤ m) (l : Literal n) :
    valorDeLiteral (shiftLiteral4 h l) = valorDeLiteral l := by
  simp [valorDeLiteral, shiftLiteral4]

theorem literalEquation_shiftLiteral4 (h : n + 4 ≤ m) (l : Literal n) :
    literalEquation (shiftLiteral4 h l) =
      liftEquation h (literalEquation l) := by
  unfold literalEquation liftEquation
  rw [mascaraDeLiteral_shiftLiteral4, valorDeLiteral_shiftLiteral4]

theorem reducaoLiteral_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (l : Literal n) :
    reducaoLiteral (P ++ liftSpectrum h S) (shiftLiteral4 h l) =
      liftEquation h (reducaoLiteral S l) := by
  unfold reducaoLiteral
  rw [mascaraDeLiteral_shiftLiteral4, valorDeLiteral_shiftLiteral4,
    oEscalonado_lowPrefix_lift h P S hP]
  exact reduzirNova_lift_with_low h (mascaraDeLiteral l) (valorDeLiteral l)
    (oEscalonado S) (oEscalonado P) (oEscalonado_low P hP)

theorem literalImplicada_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (l : Literal n) :
    literalImplicada (P ++ liftSpectrum h S) (shiftLiteral4 h l) =
      literalImplicada S l := by
  unfold literalImplicada
  rw [reducaoLiteral_lowPrefix_lift h P S hP l]
  simp [bitPivo_liftMask]
  rfl

theorem literalProibida_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (l : Literal n) :
    literalProibida (P ++ liftSpectrum h S) (shiftLiteral4 h l) =
      literalProibida S l := by
  unfold literalProibida
  rw [reducaoLiteral_lowPrefix_lift h P S hP l]
  simp [bitPivo_liftMask]
  rfl

theorem retornoUtil_lowPrefix_lift (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (hP : lowSpectrum P)
    (l : Literal n) :
    retornoUtil (P ++ liftSpectrum h S) (shiftLiteral4 h l) =
      retornoUtil S l := by
  unfold retornoUtil
  rw [mascaraDeLiteral_shiftLiteral4, valorDeLiteral_shiftLiteral4,
    oEscalonado_lowPrefix_lift h P S hP]
  rw [reduzirNova_lift_with_low h (mascaraDeLiteral l) (valorDeLiteral l)
    (oEscalonado S) (oEscalonado P) (oEscalonado_low P hP)]
  simp [bitPivo_liftMask]

end TGLExt.BootstrapLiteralShift

#print axioms TGLExt.BootstrapLiteralShift.literalEquation_shiftLiteral4
#print axioms TGLExt.BootstrapLiteralShift.reducaoLiteral_lowPrefix_lift
#print axioms TGLExt.BootstrapLiteralShift.literalImplicada_lowPrefix_lift
#print axioms TGLExt.BootstrapLiteralShift.literalProibida_lowPrefix_lift
#print axioms TGLExt.BootstrapLiteralShift.retornoUtil_lowPrefix_lift
