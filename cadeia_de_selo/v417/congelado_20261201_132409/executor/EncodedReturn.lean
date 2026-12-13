import PruningReader
import TGLExt.ATetelestaiNaTM2
import TGLExt.JonesReturnMeasured

set_option autoImplicit false

namespace EncodedReturn

open TGLExt.APonteAoTM2 TGLExt.PonteCookLevin
open TGLExt.AFronteiraNaLinguaClassica TGLExt.TraducaoTuring
open TGLExt.ATetelestaiNaTM2 (satisfazivel_iff_satcru)
open TGLExt.JonesReturnMeasured
open GoalPNP.MonotoneSupport (readRaw readRaw_correct)
open ClauseContinuation (models pruneFrom pruneFrom_models)

/-- All operations on the execution path act on finite data from the input. -/
def bit (p : FormulaCrua) : Bool := readRaw (pruneFrom [] p)

def run (input : List Simbolo) : Option (List Bool) :=
  match decodificaEntrada input with
  | some (p, []) => some (codificaSaida (bit p))
  | _ => none

theorem bit_correct (p : FormulaCrua) : bit p = true ↔ SATcru p := by
  rw [bit, readRaw_correct]
  change (∃ a, models a (pruneFrom [] p)) ↔ (∃ a, models a p)
  simp_rw [pruneFrom_models]
  simp [models]

theorem bit_eq_decideSAT (p : FormulaCrua) : bit p = decideSAT p := by
  classical
  apply Bool.eq_iff_iff.mpr
  rw [bit_correct, decideSAT, decide_eq_true_eq, satisfazivel_iff_satcru]

theorem run_formula (p : FormulaCrua) :
    run (codificaSoFormula p) = some (codificaSaida (decideSAT p)) := by
  rw [run, codificaSoFormula, decodifica_codifica]
  exact congrArg (fun b => some (codificaSaida b)) (bit_eq_decideSAT p)

theorem bit_reads_jones (p : FormulaCrua) (r t : ℝ) :
    bit p = true ↔ returnWeight (custoCNF (paraCNF p)) r t ≠ 0 :=
  (bit_correct p).trans ((sat_cru_sse_sat p).trans (sat_iff_returnWeight_ne_zero _ r t))

theorem false_reads_jones (p : FormulaCrua) (r t : ℝ) :
    bit p = false ↔ returnWeight (custoCNF (paraCNF p)) r t = 0 := by
  simpa using not_congr (bit_reads_jones p r t)

example : run (codificaSoFormula []) = some [true] := by decide
example : run (codificaSoFormula [[]]) = some [false] := by decide
example : run (codificaSoFormula [[(1,true)],[(1,false)]]) = some [false] := by decide

end EncodedReturn

#print axioms EncodedReturn.run_formula
#print axioms EncodedReturn.bit_reads_jones
#print axioms EncodedReturn.false_reads_jones
