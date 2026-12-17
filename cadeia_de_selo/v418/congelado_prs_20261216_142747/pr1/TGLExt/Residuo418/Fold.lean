import TGLExt.Residuo418.Orient

/- At each letter both cofactors are constructed. Equality after orientation
   is a sufficient test, entirely syntactic, for paying just one child. -/
set_option autoImplicit false
set_option maxHeartbeats 3000000
namespace Basin418
open Exist418

def remainderBit (a b : Bool) := xor a b

theorem one_bit (a b : Bool) :
    ((a || b) = ((a && b) || remainderBit a b)) ∧
    ((a || b) = (a && b) ↔ remainderBit a b = false) ∧
    (remainderBit a b = false ↔ a = b) := by
  cases a <;> cases b <;> decide

def matchPair (i : Nat) (f : Formula) :=
  orient (fixAt i false f) = orient (fixAt i true f)

theorem matched (i : Nat) (f : Formula) (h : matchPair i f) :
    finiteSAT (fixAt i false f) ↔ finiteSAT (fixAt i true f) := by
  have r (c : Formula) : finiteSAT (orient c) ↔ finiteSAT c := painted_name _ _
  exact (r _).symm.trans ((iff_of_eq (congrArg finiteSAT h)).trans (r _))

theorem single_read (i : Nat) (f : Formula) (h : matchPair i f) :
    (finiteSAT f ↔ finiteSAT (fixAt i false f)) ∧
    (finiteSAT f ↔ finiteSAT (fixAt i false f) ∧ finiteSAT (fixAt i true f)) := by
  rw [project_name i f,matched _ _ h]
  simp

structure Outcome where
  answer : Bool
  singles : Nat
  forks : Nat
  depth : Nat
  nodes : Nat
deriving Repr

def oneChild (a : Outcome) : Outcome :=
  ⟨a.answer,a.singles+1,a.forks,a.depth,a.nodes+1⟩
def bothChildren (a b : Outcome) : Outcome :=
  ⟨a.answer || b.answer,a.singles+b.singles,a.forks+b.forks+1,
   max a.depth b.depth + 1,a.nodes+b.nodes+1⟩

def folded (leaf : Formula → Bool) : List Nat → Formula → Outcome
  | [], f => ⟨leaf f,0,0,0,1⟩
  | i::g, f =>
    let u := fixAt i false f
    let v := fixAt i true f
    if orient u = orient v then oneChild (folded leaf g u)
    else bothChildren (folded leaf g u) (folded leaf g v)

theorem fold_correct (leaf : Formula → Bool) (spec : exactLeaf leaf) (g : List Nat)
    (f : Formula) (h : low g f) : (folded leaf g f).answer = true ↔ finiteSAT f := by
  induction g generalizing f with
  | nil => exact tree_ok _ spec [] f h
  | cons i g ih =>
    have a := ih _ (fix_low i false g f h)
    have b := ih _ (fix_low i true g f h)
    simp only [folded]
    split
    · rename_i e
      exact a.trans (single_read _ _ e).1.symm
    · simp only [bothChildren,Bool.or_eq_true,a,b,← project_name]

def Account (k : Nat) (a : Outcome) :=
  a.nodes = 2*a.forks+a.singles+1 ∧ a.depth ≤ k ∧
  a.forks+1 ≤ 2^a.depth ∧ a.nodes ≤ (k+1)*2^a.depth

theorem keep_account (k : Nat) (a : Outcome) (h : Account k a) :
    Account (k+1) (oneChild a) := by
  unfold Account at *
  simp only [oneChild,Nat.succ_mul (k+1)]
  have pos : 0 < 2^a.depth := Nat.pow_pos (by decide)
  omega

theorem split_account (k : Nat) (a b : Outcome) (ha : Account k a) (hb : Account k b) :
    Account (k+1) (bothChildren a b) := by
  unfold Account at *
  let d := max a.depth b.depth
  have l : 2^a.depth ≤ 2^d := Nat.pow_le_pow_right (by decide) (Nat.le_max_left _ _)
  have r : 2^b.depth ≤ 2^d := Nat.pow_le_pow_right (by decide) (Nat.le_max_right _ _)
  have u := Nat.le_trans ha.2.2.2 (Nat.mul_le_mul_left (k+1) l)
  have v := Nat.le_trans hb.2.2.2 (Nat.mul_le_mul_left (k+1) r)
  have pos : 0 < 2^d := Nat.pow_pos (by decide)
  have dk : d ≤ k := Nat.max_le.mpr ⟨ha.2.1,hb.2.1⟩
  dsimp only [d] at *
  simp only [bothChildren,Nat.pow_succ,Nat.succ_mul (k+1),← Nat.mul_assoc]
  omega

theorem fold_account (leaf : Formula → Bool) (g : List Nat) (f : Formula) :
    Account g.length (folded leaf g f) := by
  induction g generalizing f with
  | nil => simp [folded,Account]
  | cons i g ih =>
    simp only [folded,List.length_cons]
    split
    · exact keep_account _ _ (ih _)
    · exact split_account _ _ _ (ih _) (ih _)

theorem fold_polynomial (leaf : Formula → Bool) (g : List Nat) (f : Formula) (a : Nat)
    (h : 2^(folded leaf g f).depth ≤ (unary f+1)^a) :
    (folded leaf g f).nodes ≤ (g.length+1)*(unary f+1)^a :=
  Nat.le_trans (fold_account _ _ _).2.2.2 (Nat.mul_le_mul_left _ h)

end Basin418

#print axioms Basin418.one_bit
#print axioms Basin418.matched
#print axioms Basin418.single_read
#print axioms Basin418.fold_correct
#print axioms Basin418.keep_account
#print axioms Basin418.split_account
#print axioms Basin418.fold_account
#print axioms Basin418.fold_polynomial
