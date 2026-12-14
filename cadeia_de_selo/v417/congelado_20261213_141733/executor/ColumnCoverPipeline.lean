import ColumnCoverMachine
import ClauseCoverDigit
import HandoffDecodeTM2
import ProjectedDigitTM2
import RawEchoGuard
import CLRSLean.Chapter_34.Section_34_1_Polynomial_Time.Composition

set_option autoImplicit false
namespace GoalPNP.ColumnCoverPipeline
open Turing TGLExt TGLExt.APonteAoTM2 TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica
open ColumnCoverMachine (Bounded finalFor)

def effective (p : FormulaCrua) : FormulaCrua :=
  match ProjectedDigitBounds.sample p with
  | none => p
  | some d => if AttractorPeakTape.digitBit d then [] else [[]]

theorem effective_bit (p : FormulaCrua) : decideSAT (effective p) = decideSAT p := by
  cases h : ProjectedDigitBounds.sample p with
  | none => simp [effective,h]
  | some d =>
    have same := ProjectedDigitTM2.settled_bit p d h
    unfold effective
    rw [h,←same]
    change decideSAT (if AttractorPeakTape.digitBit d then [] else [[]]) = AttractorPeakTape.digitBit d
    cases b : AttractorPeakTape.digitBit d
    · exact RawEchoGuard.reject_empty [[]] rfl
    · exact RawEchoGuard.accept_positive [] rfl

def boundedReturn (m : ℕ) (q : Bounded (m+1)) : Bounded (m+1) :=
  ⟨effective q.val,by
    unfold effective
    split
    · exact q.property
    · split <;> simp⟩

/-- The previous reader, tag decoder and column continuation run on the same original input. -/
noncomputable def pipeline (m : ℕ) :
    TM2ComputableInPolyTime (fun q : Bounded (m+1) => codificaSoFormula q.val)
      codificaSaida (fun q => decideSAT q.val) := by
  let h : TM2ComputableInPolyTime (fun q : Bounded (m+1) => codificaSoFormula q.val)
      id (fun q => ProjectedDigitHandoff.handoff q.val) :=
    { ProjectedDigitHandoff.poly with outputsFun := fun q => ProjectedDigitHandoff.poly.outputsFun q.val }
  let v := Classical.choice (TM2Comp.TM2ComputableInPolyTime.comp_scratch h HandoffDecodeTM2.decoder)
  let enc := fun q : Bounded (m+1) => codificaSoFormula q.val
  let middle : TM2ComputableInPolyTime enc enc (boundedReturn m) := by
    refine { v with outputsFun := ?_ }
    intro q
    have word : HandoffDecodeTM2.decodeWord (ProjectedDigitHandoff.handoff q.val) = enc (boundedReturn m q) := by
      rw [HandoffDecodeTM2.decode_handoff]
      cases hd : ProjectedDigitBounds.sample q.val <;> simp [enc,boundedReturn,effective,hd]
    simpa only [Function.comp_apply,id_eq,word] using v.outputsFun q
  have same : (fun q : Bounded (m+1) => decideSAT q.val) ∘ boundedReturn m =
      (fun q : Bounded (m+1) => decideSAT q.val) := funext (fun q => effective_bit q.val)
  exact same ▸ Classical.choice
    (TM2Comp.TM2ComputableInPolyTime.comp_scratch middle (ColumnCoverMachine.poly (m+1)))

/-- The scale is computed from the original clauses even when the first bit reader settles. -/
def digit (p : FormulaCrua) := ClauseCoverDigit.terminalDigit (finalFor p.length p)

theorem bounded_digit (m : ℕ) (p : FormulaCrua) (room : p.length ≤ m) :
    ClauseCoverDigit.terminalDigit (finalFor m p) = FactorPeakReader.digit p :=
  ClauseCoverDigit.digit_of_outcomes p room _ (ColumnCoverMachine.final_spec _ _ _ le_rfl)

theorem raw_return (c : TGLCoupling) (p : FormulaCrua) :
    |((digit p).val : ℝ) / 4 - AttractorPeakTape.rawPeak c p| < 1/6 ∧
      AttractorPeakTape.digitBit (digit p) = decideSAT p := by
  simpa only [digit,bounded_digit p.length p le_rfl] using FactorPeakReader.output c p

def digitOutputs (m : ℕ) (p : FormulaCrua) (room : p.length ≤ m) :
    TM2OutputsInTime (ColumnCoverMachine.driver (@ClauseCoverDigit.terminalDigit m)).machine
      (codificaSoFormula p) (some [digit p]) (ColumnCoverMachine.time.eval (codificaSoFormula p).length) := by
  simpa only [digit,bounded_digit m p room,bounded_digit p.length p le_rfl]
    using ColumnCoverMachine.outputs (@ClauseCoverDigit.terminalDigit m) p room

/-- Reading false also leaves an observable bit at a definite, bounded step. -/
theorem verdict_echo (m : ℕ) (p : FormulaCrua) (room : p.length ≤ m) :
    ∃ j ≤ ColumnCoverMachine.time.eval (codificaSoFormula p).length, ∀ k,
      FirstReadEcho.echo (ColumnCoverMachine.driver (@ColumnCoverMachine.satDisplay m)).machine
        (codificaSoFormula p) k = if k = j then some [decideSAT p] else none := by
  have run := ColumnCoverMachine.outputs (@ColumnCoverMachine.satDisplay m) p room
  rw [ColumnCoverMachine.verdict m p room] at run
  exact ⟨run.steps,run.steps_le_m,FirstReadEcho.echo_at_only _ run.toEvalsTo⟩

end GoalPNP.ColumnCoverPipeline

#print axioms GoalPNP.ColumnCoverPipeline.pipeline
#print axioms GoalPNP.ColumnCoverPipeline.raw_return
#print axioms GoalPNP.ColumnCoverPipeline.digitOutputs
#print axioms GoalPNP.ColumnCoverPipeline.verdict_echo
