import GuardedUnit
import PairRewriteTM2

set_option autoImplicit false

namespace GuardedUnit

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.PonteCookLevin ClauseContinuation
open Ordem011.PairRewrite (machine outputs rewriteWord)

/-- The same physical input/output alphabet is used before and after guarding. -/
noncomputable def guardOnTape :
    Turing.TM2ComputableInPolyTime codificaSoFormula codificaSoFormula guarded where
  tm := machine firstLetter extraLetter
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := 2 * Polynomial.X + 2
  outputsFun := by
    intro p
    change Turing.TM2OutputsInTime (machine firstLetter extraLetter) ((codificaSoFormula p).map id)
      (some ((codificaSoFormula (guarded p)).map id)) _
    simp
    rw [← guard_encoded]
    exact outputs firstLetter extraLetter (codificaSoFormula p)

/-- The image satisfies the promise and the answer to the single fixed-unit
redundancy question determines the original SAT bit. -/
theorem reduction_spec (p : FormulaCrua) :
    SATcru (guarded p) ∧
      (SATcru p ↔ redundant (guarded p) [guardLit] = false) :=
  ⟨guarded_sat p, (fixed_unit_decides p).symm⟩

end GuardedUnit

#print axioms GuardedUnit.guardOnTape
#print axioms GuardedUnit.reduction_spec
