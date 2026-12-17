import TGLExt.Residuo418.Join
import TGLExt.Residuo418.Schedule
/- Uniform decision, the cost of the projected reader and the two controls. -/
set_option autoImplicit false
set_option maxHeartbeats 2000000
namespace Basin418
open Exist418 TGLExt.AFronteiraNaLinguaClassica

def projected (f : Formula) := project smallRead (plan f) f
def projectedBill (f : Formula) :=
  (unary f+1)*scan (unary f)*8 + (projected f).nodes * (2 * perNode (unary f))

theorem every_formula (f : Formula) : (projected f).answer = true ↔ satisfazivel f :=
  project_correct _ binary_leaf _ _ (plan_good f)

theorem projected_bound (f : Formula) :
    (projected f).nodes = 2*(projected f).forks+(projected f).singles+1 ∧
    (projected f).nodes ≤ (3*unary f+1)*2^(projected f).depth := by
  have a := project_account smallRead (plan f) f
  exact ⟨a.1,Nat.le_trans a.2.2.2 (Nat.mul_le_mul_right _ (Nat.add_le_add_right (plan_small f) 1))⟩

theorem projected_polynomial (f : Formula) (a : Nat)
    (h : 2^(projected f).depth ≤ (unary f+1)^a) :
    projectedBill f ≤ (unary f+1)*scan (unary f)*8 +
      ((3*unary f+1)*(unary f+1)^a) * (2 * perNode (unary f)) := by
  have t := Nat.le_trans (projected_bound f).2 (Nat.mul_le_mul_left _ h)
  exact Nat.add_le_add_left (Nat.mul_le_mul_right _ t) _

theorem linear_twins (b : Bool) (n : Nat) :
    (projected (groups b n)).nodes = n+1 := by
  rw [projected,automatic_order]
  exact projected_nodes _ b n [] (by simp [high])

theorem projection_saves (n : Nat) :
    (prism (groups false n)).nodes+1 = 2^(n+1) ∧
    (projected (groups false n)).nodes = n+1 ∧
    (projected (groups true n)).nodes = n+1 :=
  ⟨(count_twins n).2,linear_twins _ _,linear_twins _ _⟩

#eval [0,2,4,8,10,25,50].map fun n =>
  let count := fun b => (project (fun _ => false) (plan (groups b n)) (groups b n)).nodes
  (n,count false,count true)

end Basin418

#print axioms Basin418.every_formula
#print axioms Basin418.projected_bound
#print axioms Basin418.projected_polynomial
#print axioms Basin418.linear_twins
#print axioms Basin418.projection_saves
