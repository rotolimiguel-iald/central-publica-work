import GuardedComposition
import TGLExt.ATetelestaiNaTM2
import Mathlib.Logic.Equiv.Bool

set_option autoImplicit false

namespace GuardedComposition

open Turing TGLExt.APonteAoTM2 TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica
open TGLExt.ATetelestaiNaTM2 (satisfazivel_iff_satcru)
open GuardedUnit ClauseContinuation

/-- The only promise on inputs to the supplied decider is satisfiability of the prefix. -/
structure FixedUnitReader where
  tm : FinTM2
  inputAlphabet : tm.Γ tm.k₀ ≃ Simbolo
  outputAlphabet : tm.Γ tm.k₁ ≃ Bool
  time : Polynomial ℕ
  outputs (p : FormulaCrua) (hp : SATcru p) :
    TM2OutputsInTime tm ((codificaSoFormula p).map inputAlphabet.symm)
      (some [outputAlphabet.symm (redundant p [guardLit])]) (time.eval (codificaSoFormula p).length)

private theorem natPolyMono (p : Polynomial ℕ) : Monotone p.eval := by
  induction p using Polynomial.induction_on' with
  | add p q hp hq =>
    intro x y h
    simpa only [Polynomial.eval_add] using Nat.add_le_add (hp h) (hq h)
  | monomial n c =>
    intro x y h
    simpa only [Polynomial.eval_monomial] using Nat.mul_le_mul_left c (Nat.pow_le_pow_left h n)

private theorem forcedBit (p : FormulaCrua) :
    (!(decideSAT p)) = redundant (guarded p) [guardLit] := by
  classical
  have h₁ := fixed_unit_decides p
  have h₂ : decideSAT p = true ↔ SATcru p := by
    rw [decideSAT, decide_eq_true_eq, satisfazivel_iff_satcru]
  cases hb : redundant (guarded p) [guardLit] <;> cases hd : decideSAT p <;> simp_all

/-- A uniform polynomial-time promised unit reader yields a classical SAT machine.
The polarity of the output bit is recorded in the fixed output-alphabet equivalence. -/
noncomputable def decideWithUnit (D : FixedUnitReader) :
    TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT where
  tm := guardedMachine D.tm D.inputAlphabet
  inputAlphabet := Equiv.refl _
  outputAlphabet := D.outputAlphabet.trans Equiv.boolNot
  time := (2 * Polynomial.X + 2) + D.time.comp (2 * Polynomial.X)
  outputsFun := by
    intro p
    have h := D.outputs (guarded p) (guarded_sat p)
    rw [← guard_encoded] at h
    let w := codificaSoFormula p
    have hw := composedOutputs D.tm D.inputAlphabet w
      [D.outputAlphabet.symm (redundant (guarded p) [guardLit])] _ h
    change TM2OutputsInTime (guardedMachine D.tm D.inputAlphabet) (w.map id)
      (some [D.outputAlphabet.symm (!(decideSAT p))]) _
    rw [List.map_id_fun, forcedBit]
    refine ⟨hw.toEvalsTo, hw.steps_le_m.trans ?_⟩
    change 2 * w.length + 2 + D.time.eval (guardWord w).length ≤
      ((2 * Polynomial.X + 2 : Polynomial ℕ) + D.time.comp (2 * Polynomial.X)).eval w.length
    simpa [Polynomial.eval_comp] using
      Nat.add_le_add_left (natPolyMono D.time (word_length w)) (2 * w.length + 2)

theorem frontierOfFixedUnitReader (D : FixedUnitReader) : AFronteira :=
  ⟨decideWithUnit D⟩

#print axioms GuardedComposition.frontierOfFixedUnitReader

end GuardedComposition
