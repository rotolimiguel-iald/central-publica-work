import TGLExt.Existencia418.Reflect
import TGLExt.Existencia418.Link
import TGLExt.Existencia418.Chain
/- Same clauses, same literal ordering, same truth predicate as the maximum-pivot PR. -/
set_option autoImplicit false
namespace Exist418
open TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoDaJanela

theorem log_window_on_pr (w a : Nat) (f : Formula) (h : ∀ c ∈ f, janelaC w c)
    (hw : 2^(w-1) ≤ (unary f+1)^a) :
    (windowAnswer f = true ↔ satisfazivel f) ∧
    windowCost f ≤ poly (unary f) (unary f * (unary f+1)^a) :=
  ⟨down_exact f, log_window w a f h hw⟩

theorem new_input (n : Nat) : newLabels n = Chain418.chain n := rfl

theorem maximum_pivot_separation (n : Nat) :
    2^n ≤ (Chain418.stage n (n+1)).toFinset.card ∧
    let f := mirror (3*n) (Chain418.chain n)
    width (down (3*n+1)) (f.map encode) ≤ 2 ∧
    volume (down (3*n+1)) (f.map encode) ≤ 10*n+1 ∧
    frontPaidDown (3*n+1) f ≤ (6*n+4)*(30*n+9)^2 ∧
    (check (down (3*n+1)) (f.map encode) = true ↔ satisfazivel (Chain418.chain n)) := by
  refine ⟨Chain418.actual_round n,?_⟩
  dsimp only
  rw [← new_input,undo]
  have t := same_chain n
  exact ⟨t.1,t.2.1,cheap n,t.2.2.trans (same_bit n).symm⟩

end Exist418

#print axioms Exist418.log_window_on_pr
#print axioms Exist418.new_input
#print axioms Exist418.maximum_pivot_separation
