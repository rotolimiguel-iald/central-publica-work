import TGLExt.TM2Ativa418.MassBound
import TGLExt.Residuo418.ActualSteps
set_option autoImplicit false
set_option maxHeartbeats 5000000
namespace Active418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica


abbrev Input := List (List (ℕ × Bool))
def pairs : ℕ → Input
  | 0 => [[(0,true)],[(0,false)]]
  | n+1 => [(n+1,true)]::[(n+1,false)]::pairs n

theorem contradictory (n : ℕ) : ¬ satisfazivel (pairs n) := by
  rintro ⟨w,h⟩
  cases n with
  | zero => exact ActualSteps418.conflict_unsat 0 ⟨w,h⟩
  | succ n =>
    simp [pairs,verificaNaFita] at h
    obtain ⟨h1,h2,_⟩ := h
    rw [h1] at h2
    contradiction

theorem occur (n i : ℕ) (b : Bool) : (i,b) ∈ (pairs n).flatten ↔ i ≤ n := by
  induction n with
  | zero => cases b <;> simp [pairs]
  | succ n ih =>
    cases b <;> simp [pairs,ih] <;> omega

theorem all_mixed (n : ℕ) : (mixedSet (pairs n)).card = n+1 := by
  have e : mixedSet (pairs n) = Finset.range (n+1) := by
    ext i
    rw [mem_mixed,occur,occur,Finset.mem_range]
    omega
  rw [e,Finset.card_range]

theorem pair_cost (n : ℕ) : (codificaSoFormula (pairs n)).length = n^2 + 5*n + 6 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [codificaSoFormula,comprimento_exato] at ih ⊢
    simp only [pairs,List.flatten_cons,List.cons_append,List.nil_append,List.map_cons,
      List.sum_cons,List.length_cons, List.length_nil] at *
    nlinarith

open Polynomial in
theorem beats (p : Polynomial ℕ) :
    ∃ n, p.eval (codificaSoFormula (pairs n)).length < 2^(mixedSet (pairs n)).card := by
  obtain ⟨m,hm⟩ := ActualSteps418.polynomial_loses (p.comp (X^2 + C 5 * X + C 6))
  refine ⟨m,?_⟩
  have h := hm m le_rfl
  rw [eval_comp,eval_add,eval_add,eval_pow,eval_mul,eval_X,eval_C,eval_C] at h
  rw [pair_cost,all_mixed,pow_succ (2:ℕ) m]
  omega

end Active418
#print axioms Active418.contradictory
#print axioms Active418.occur
#print axioms Active418.all_mixed
#print axioms Active418.pair_cost
#print axioms Active418.beats
