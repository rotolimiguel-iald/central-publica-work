import FiniteReturnScan
import ProjectedDigitScan
import ProjectedDigitCorrect

set_option autoImplicit false
namespace GoalPNP.ProjectedDigitTM2

open Turing TGLExt.APonteAoTM2 TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica
open GoalPNP.ProjectedDigitBounds (sample)
open GoalPNP.ProjectedDigitScan (Scan start advance verdict scan_spec)
open GoalPNP.FiniteReturnScan (Reader)

/-- The same finite streaming control can emit the scale digit or the final bit. -/
def reader {A : Type} (display : Fin 5 → A) : Reader Scan A where
  start := start
  advance := advance
  verdict s := (verdict s).map display

theorem reads {A : Type} (display : Fin 5 → A) (p : FormulaCrua) :
    (reader display).read (codificaSoFormula p) = (sample p).map display :=
  congrArg (Option.map display) (scan_spec p)

def digitMachine : FinTM2 := (reader (id : Fin 5 → Fin 5)).machine
def bitMachine : FinTM2 := (reader AttractorPeakTape.digitBit).machine

def digitOutputs (p : FormulaCrua) :
    TM2OutputsInTime digitMachine (codificaSoFormula p) (some (sample p).toList)
      ((codificaSoFormula p).length+1) := by
  have h := (reader (id : Fin 5 → Fin 5)).outputs (codificaSoFormula p)
  simpa only [digitMachine, reads, Option.map_id_apply] using h

def bitOutputs (p : FormulaCrua) :
    TM2OutputsInTime bitMachine (codificaSoFormula p)
      (some ((sample p).map AttractorPeakTape.digitBit).toList)
      ((codificaSoFormula p).length+1) := by
  simpa only [bitMachine,reads] using (reader AttractorPeakTape.digitBit).outputs (codificaSoFormula p)

noncomputable def digitPoly :
    TM2ComputableInPolyTime codificaSoFormula Option.toList sample :=
  (reader (id : Fin 5 → Fin 5)).onEncoding codificaSoFormula sample
    (fun p => by simpa only [Option.map_id_apply] using reads (id : Fin 5 → Fin 5) p)

noncomputable def bitPoly :
    TM2ComputableInPolyTime codificaSoFormula Option.toList
      (fun p => (sample p).map AttractorPeakTape.digitBit) :=
  (reader AttractorPeakTape.digitBit).onEncoding codificaSoFormula _ (reads _)

theorem bit_echo (p : FormulaCrua) (j : ℕ) :
    FirstReadEcho.echo bitMachine (codificaSoFormula p) j =
      if j = (codificaSoFormula p).length+1
        then some ((sample p).map AttractorPeakTape.digitBit).toList else none := by
  simpa only [bitMachine,reads] using (reader AttractorPeakTape.digitBit).first_return
    (codificaSoFormula p) j

abbrev Settled := {p : FormulaCrua // (sample p).isSome = true}

private theorem first_answer {n : ℕ} (ask : TGLExt.TraducaoTuring.CNF n → Bool)
    (q : TGLExt.TraducaoTuring.CNF n) :
    AttractorPeakTape.digitBit (FinitePeakDigit.digitFrom ask q) = ask q := by
  unfold FinitePeakDigit.digitFrom
  simp only [FinitePeakDigit.variants, List.any_cons, List.any_nil, Bool.or_false]
  cases ask q <;> split_ifs <;> first | decide | contradiction

theorem settled_bit (p : FormulaCrua) (d : Fin 5) (hd : sample p = some d) :
    AttractorPeakTape.digitBit d = decideSAT p := by
  rw [← ProjectedDigitCorrect.sample_correct p d hd, FactorPeakReader.same_digit,
    PrunedScalePipeline.digit, first_answer]
  exact (PrunedScalePipeline.read_all p).1

/-- On the formulas where the interval determines a digit, the bit is written in
the original output encoding, with no promise or auxiliary data placed on the tape. -/
def decidedOutputs (p : Settled) :
    TM2OutputsInTime bitMachine (codificaSoFormula p.val) (some (codificaSaida (decideSAT p.val)))
      ((codificaSoFormula p.val).length+1) := by
  have encoded : ((sample p.val).map AttractorPeakTape.digitBit).toList =
      codificaSaida (decideSAT p.val) := by
    obtain ⟨d, hd⟩ := Option.isSome_iff_exists.mp p.property
    simp only [hd,Option.map_some,Option.toList_some,settled_bit p.val d hd,codificaSaida]
  rw [← encoded]
  exact bitOutputs p.val

noncomputable def decidedPoly :
    TM2ComputableInPolyTime (fun p : Settled => codificaSoFormula p.val)
      codificaSaida (fun p => decideSAT p.val) where
  tm := bitMachine
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := Polynomial.X + 1
  outputsFun := by
    intro p
    change TM2OutputsInTime bitMachine ((codificaSoFormula p.val).map id)
      (some ((codificaSaida (decideSAT p.val)).map id)) _
    simpa only [List.map_id,Polynomial.eval_add,Polynomial.eval_X,Polynomial.eval_one]
      using decidedOutputs p

end GoalPNP.ProjectedDigitTM2

#print axioms GoalPNP.ProjectedDigitTM2.digitOutputs
#print axioms GoalPNP.ProjectedDigitTM2.bitOutputs
#print axioms GoalPNP.ProjectedDigitTM2.digitPoly
#print axioms GoalPNP.ProjectedDigitTM2.bitPoly
#print axioms GoalPNP.ProjectedDigitTM2.bit_echo
#print axioms GoalPNP.ProjectedDigitTM2.settled_bit
#print axioms GoalPNP.ProjectedDigitTM2.decidedOutputs
#print axioms GoalPNP.ProjectedDigitTM2.decidedPoly
