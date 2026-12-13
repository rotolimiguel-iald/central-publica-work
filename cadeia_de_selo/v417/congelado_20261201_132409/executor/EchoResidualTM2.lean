import GuardedReductionTM2
import EchoResidual
import RawEchoGuard
import CLRSLean.Chapter_34.Section_34_1_Polynomial_Time.Composition

set_option autoImplicit false

namespace GoalPNP.EchoResidualTM2

open Turing TGLExt.APonteAoTM2 TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica
open TGLExt.ATetelestaiNaTM2 (satisfazivel_iff_satcru)
open ClauseContinuation GuardedUnit

def prependUnit (p : FormulaCrua) : FormulaCrua := [(0,false)] :: p
def reduce (p : FormulaCrua) : FormulaCrua := prependUnit (guarded p)

/-- Input and output are the same stack. One TM2 statement prepends the two symbols. -/
def prefixMachine : FinTM2 where
  K := Unit
  k₀ := ()
  k₁ := ()
  Γ := fun _ => Simbolo
  Γk₀Fin := inferInstanceAs (Fintype Simbolo)
  σ := Unit
  initialState := ()
  Λ := Unit
  main := ()
  m _ := .push () (fun _ => .fimC) (.push () (fun _ => .litF) .halt)

def prefixRun (w : List Simbolo) :
    TM2OutputsInTime prefixMachine w (some (.litF :: .fimC :: w)) 1 := by
  refine ⟨⟨1,?_⟩,le_rfl⟩
  change some (TM2.stepAux (prefixMachine.m ()) () (initList prefixMachine w).stk) =
    some (haltList prefixMachine (.litF :: .fimC :: w))
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k
  rfl

noncomputable def prefixWriter :
    TM2ComputableInPolyTime codificaSoFormula codificaSoFormula prependUnit where
  tm := prefixMachine
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := 1
  outputsFun := by
    intro p
    change TM2OutputsInTime prefixMachine ((codificaSoFormula p).map id)
      (some ((Simbolo.litF :: .fimC :: codificaSoFormula p).map id)) _
    simp only [List.map_id_fun, Polynomial.eval_one]
    exact prefixRun (codificaSoFormula p)

noncomputable def reductionOnTape :
    TM2ComputableInPolyTime codificaSoFormula codificaSoFormula reduce :=
  Classical.choice (TM2Comp.TM2ComputableInPolyTime.comp_scratch guardOnTape prefixWriter)

theorem reduction_spec (p : FormulaCrua) :
    ([] : Clause) ∉ reduce p ∧ [(0,false)] ∈ reduce p ∧
      decideSAT (reduce p) = decideSAT p ∧
      (codificaSoFormula (reduce p)).length ≤ 2 * (codificaSoFormula p).length + 2 := by
  have old := EchoResidual.reduction p
  have same (c : Clause) : c ∈ reduce p ↔ c ∈ guarded p ++ veto [guardLit] := by
    simp [reduce, prependUnit, veto, guardLit, or_comm]
  have sat : SATcru (reduce p) ↔ SATcru (guarded p ++ veto [guardLit]) := by
    unfold SATcru
    simp_rw [same]
  have length : (codificaSoFormula (reduce p)).length =
      (codificaSoFormula (guarded p ++ veto [guardLit])).length := by
    simp [reduce, prependUnit, codificaSoFormula, codificaEntrada, codificaFormula,
      codificaBits, codificaClausula, codificaLiteral, veto, guardLit, List.flatMap_append]
  refine ⟨fun h => old.1 ((same _).mp h), (same _).mpr old.2.1, ?_, length ▸ old.2.2.2⟩
  refine Eq.trans ?_ old.2.2.1
  exact Bool.eq_iff_iff.mpr (by simpa only [decideSAT, decide_eq_true_eq, satisfazivel_iff_satcru] using sat)

theorem guard_defers (p : FormulaCrua) : RawEchoGuard.guardResult (reduce p) = none := by
  apply (RawEchoGuard.continuation_iff _).mpr
  constructor
  · apply Bool.eq_false_iff.mpr
    intro h
    obtain ⟨c, hc, he⟩ := List.any_eq_true.mp h
    exact (reduction_spec p).1 (List.isEmpty_iff.mp he ▸ hc)
  · apply Bool.eq_false_iff.mpr
    intro h
    exact Bool.noConfusion (List.all_eq_true.mp h [(0,false)] (reduction_spec p).2.1)

/-- A promised reader receives only the formula tape and proves its running
time on every formula the guard sends to its continuation. -/
abbrev Residual := {p : FormulaCrua // RawEchoGuard.guardResult p = none}
def residualTape (q : Residual) := codificaSoFormula q.val
noncomputable def residualBit (q : Residual) := decideSAT q.val
def toResidual (p : FormulaCrua) : Residual := ⟨reduce p, guard_defers p⟩

noncomputable def promisedWriter :
    TM2ComputableInPolyTime codificaSoFormula residualTape toResidual :=
  { reductionOnTape with outputsFun := reductionOnTape.outputsFun }

theorem frontier_of_residual_reader
    (d : TM2ComputableInPolyTime residualTape codificaSaida residualBit) : AFronteira := by
  have same : residualBit ∘ toResidual = decideSAT := funext (fun p => (reduction_spec p).2.2.1)
  unfold AFronteira
  rw [← same]
  exact TM2Comp.TM2ComputableInPolyTime.comp_scratch promisedWriter d

end GoalPNP.EchoResidualTM2

#print axioms GoalPNP.EchoResidualTM2.prefixRun
#print axioms GoalPNP.EchoResidualTM2.reductionOnTape
#print axioms GoalPNP.EchoResidualTM2.reduction_spec
#print axioms GoalPNP.EchoResidualTM2.frontier_of_residual_reader
