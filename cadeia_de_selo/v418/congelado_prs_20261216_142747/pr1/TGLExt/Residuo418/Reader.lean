import TGLExt.Residuo418.Fold
import TGLExt.Residuo418.NoTable
import TGLExt.Residuo418.Cases
/- Prefer first letters of long clauses only if this leaves a binary instance.
   Otherwise the general greedy guard is computed. No witness is supplied. -/
set_option autoImplicit false
set_option maxHeartbeats 2600000
namespace Basin418
open Exist418 TGLExt.AFronteiraNaLinguaClassica

def heads : Formula → List Nat
  | [] => []
  | (p::_::_::_)::f => p.1 :: heads f
  | _::f => heads f

def thin : List Nat → List Nat
  | [] => []
  | i::g => if i ∈ g then thin g else i :: thin g

theorem thin_small (g : List Nat) : (thin g).length ≤ g.length := by
  induction g with
  | nil => exact Nat.le_refl _
  | cons i g ih =>
    rw [thin,List.length_cons]
    split
    · omega
    · rw [List.length_cons]; omega

def plan (f : Formula) : List Nat :=
  let h := (thin (heads f))
  if binary (dropVars h f) then h else guards f

theorem plan_good (f : Formula) : low (plan f) f := by
  unfold plan
  dsimp only
  split
  · rename_i a
    intro c hc
    exact (is_binary _).mp a _ (List.mem_map.mpr ⟨c,hc,rfl⟩)
  · exact guards_work _

def prism (f : Formula) := folded smallRead (plan f) f

theorem decide_fold (f : Formula) : (prism f).answer = true ↔ satisfazivel f :=
  fold_correct _ binary_leaf _ _ (plan_good f)

theorem exact_double (f : Formula) :
    (prism f).nodes = 2*(prism f).forks+(prism f).singles+1 ∧
    (prism f).nodes ≤ ((plan f).length+1)*2^(prism f).depth :=
  ⟨(fold_account _ _ _).1,(fold_account _ _ _).2.2.2⟩

theorem heads_small (f : Formula) : (heads f).length ≤ f.length := by
  induction f with
  | nil => exact Nat.le_refl _
  | cons c f ih =>
    match c with
    | [] | [_] | [_,_] | _::_::_::_ => simp only [heads,List.length_cons]; omega

theorem plan_small (f : Formula) : (plan f).length ≤ 3*unary f := by
  have hh := heads_small f
  have he : (thin (heads f)).length ≤ (heads f).length :=
    thin_small _
  have a := fit f
  have b := near_optimal f _ (all_letters f)
  rw [List.length_range] at b
  unfold plan
  dsimp only
  split <;> omega

def perNode (m : Nat) := 4*(m+1)*scan m + binaryReserve m
def prismBill (f : Formula) :=
  (unary f+1)*scan (unary f)*8 + (prism f).nodes * perNode (unary f)

theorem prism_bound (f : Formula) (a : Nat)
    (h : 2^(prism f).depth ≤ (unary f+1)^a) :
    prismBill f ≤ (unary f+1)*scan (unary f)*8 +
      ((3*unary f+1)*(unary f+1)^a) * perNode (unary f) := by
  have t := Nat.le_trans (exact_double f).2 (Nat.mul_le_mul (Nat.add_le_add_right (plan_small f) 1) h)
  exact Nat.add_le_add_left (Nat.mul_le_mul_right _ t) _

def profile (r : Outcome) := (r.singles,r.forks,r.depth,r.nodes)

theorem shape_fixed (a b : Formula → Bool) (g : List Nat) (f : Formula) :
    profile (folded a g f) = profile (folded b g f) := by
  induction g generalizing f with
  | nil => rfl
  | cons i g ih =>
    have l := ih (fixAt i false f)
    have r := ih (fixAt i true f)
    simp only [profile,Prod.mk.injEq] at l r
    simp only [folded]
    split <;> simp only [profile,oneChild,bothChildren,l.1,l.2.1,l.2.2.1,l.2.2.2,
      r.1,r.2.1,r.2.2.1,r.2.2.2]

def plain : Nat → Formula
  | 0 => conflict
  | n+1 => block n true :: plain n

def shape (f : Formula) :=
  let r := folded (fun _ => false) (plan f) f
  ((plan f).length,r.singles,r.forks,r.depth,r.nodes)

#eval [0,1,2,4,8,10].map fun i => (i,shape (difficult i),shape (plain i))
#eval [prism [],prism [[]],prism [[(0,true)]],prism [[(0,true)],[(0,false)]]].map (·.answer)

end Basin418

#print axioms Basin418.thin_small
#print axioms Basin418.plan_good
#print axioms Basin418.decide_fold
#print axioms Basin418.exact_double
#print axioms Basin418.heads_small
#print axioms Basin418.plan_small
#print axioms Basin418.prism_bound
#print axioms Basin418.shape_fixed
