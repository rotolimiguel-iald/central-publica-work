import TGLExt.Residuo418.Returns
import TGLExt.Residuo418.Space
import TGLExt.Residuo418.Tail
import TGLExt.Residuo418.NoTable

/- Compare all observables on the same raw formula and the same TM2 trace. -/
set_option autoImplicit false
set_option maxHeartbeats 2500000
set_option maxRecDepth 4096
noncomputable section
namespace Basin418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.ODecisorExaustivo
open TGLExt.OResiduoEORelogio TGLExt.OTempoEACauda
open StateTransition

theorem stack_and_time (f : Formula) (hu : ¬ satisfazivel f) :
    (∀ k c, frame f k = some c → Space418.cells c ≤ 2 * lengthIn f + 1) ∧
    (∃ k c, k ≤ lengthIn f + 1 ∧ frame f k = some c ∧ Space418.cells c = 2 * lengthIn f) ∧
    ∃ run : EvalsTo delta (initial f) (some (Turing.haltList decTM [decideSAT f])),
      2 ^ lengthIn f ≤ visits run.steps (zone f) 1 ∧ 2 ^ lengthIn f ≤ run.steps := by
  obtain ⟨r,hl,_⟩ := ActualSteps418.actual_sandwich f hu
  exact ⟨Space418.space_bound (codificaSoFormula f), Space418.reaches_double (codificaSoFormula f),
    r, exponential_visits f hu _ r, hl⟩

theorem one_leaf (n : ℕ) : low [] (Tail418.immediate n) := by
  intro c hc
  rcases List.mem_cons.mp hc with rfl | hc
  · exact Nat.zero_le _
  have hp := Tail418.add_pad 0 _ (Tail418.add_pad n _ (Tail418.cover_pad (n+1)))
  obtain ⟨i,rfl⟩ := hp c hc
  exact Nat.le_refl 2

theorem same_input (n : ℕ) (s : ℝ) :
    let f := Tail418.immediate n
    lengthIn f = n*n+6*n+12 ∧
    cauda (Tail418.cost (n+1) f) s = (2:ℝ)^(n+1) * Real.exp (-s) ∧
    podada (n+1) f = (false,1,1) ∧
    guards f = [] ∧
    reserveName f ≤ bound (Exist418.unary f) (Exist418.binaryReserve (Exist418.unary f)) 1 ∧
    (∀ k c, frame f k = some c → Space418.cells c ≤ 2 * lengthIn f + 1) ∧
    ∃ run : EvalsTo delta (initial f) (some (Turing.haltList decTM [decideSAT f])),
      2 ^ lengthIn f ≤ visits run.steps (zone f) 1 ∧ 2 ^ lengthIn f ≤ run.steps := by
  let f := Tail418.immediate n
  have hu : ¬ satisfazivel f := vazia_nao_tem_nome _ (by
    apply decide_eq_true
    exact List.mem_cons_self)
  have hs := stack_and_time f hu
  have hg : guards f = [] := List.eq_nil_of_length_eq_zero
    (Nat.eq_zero_of_le_zero (near_optimal f [] (one_leaf n)))
  exact ⟨(Tail418.sizes n).1, (Tail418.spectra n s).2.2.1.trans
    (Tail418.constant_spectrum n s).1, (Tail418.clocks n).1, hg,
    any_cover f [] (one_leaf n), hs.1, hs.2.2⟩

end Basin418
end

#print axioms Basin418.stack_and_time
#print axioms Basin418.one_leaf
#print axioms Basin418.same_input
