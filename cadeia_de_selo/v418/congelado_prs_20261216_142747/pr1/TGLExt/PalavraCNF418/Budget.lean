import TGLExt.PalavraCNF418.Wire
import TGLExt.Residuo418.Fee
/- Amortized accounting. Reference material is removed when a variable
   is retired. New clauses are counted BEFORE any duplicate is removed. -/
set_option autoImplicit false
set_option maxHeartbeats 2600000
namespace Word418
open Exist418 Basin418

theorem mass_cons (c : Clause) (f : Formula) : unary (c::f) = 1 + sizeC c + unary f :=
  unary_cons c f

theorem mass_append (a b : Formula) : unary (a++b) = unary a + unary b := by
  simp [unary]

theorem charge_once (i : Nat) (f : Formula) :
    unary (freeAt i f) + unary (wing i false f) + unary (wing i true f) ≤ unary f := by
  induction f with
  | nil => exact Nat.le_refl _
  | cons c f ih =>
    have cost := cut_length [i] c
    unfold freeAt wing at *
    simp only [Bool.not_true,Bool.not_false] at ih
    cases a : hit i false c <;> cases b : hit i true c <;>
      simp only [List.filter_cons,a,b,Bool.not_true,Bool.not_false,Bool.or_true,
        Bool.false_or,Bool.true_or,Bool.and_true,Bool.and_false,List.map_cons,
        Bool.false_eq_true,if_true,if_false,mass_cons] <;> omega

theorem half (i : Nat) (f : Formula) :
    unary (freeAt i f) + 2*unary (post i f).tails ≤ unary f := by
  have h := charge_once i f
  simp only [post,atBit,pick]
  by_cases e : unary (wing i true f) < unary (wing i false f)
  · rw [decide_eq_true e]; omega
  · rw [decide_eq_false e]; omega

theorem shorter (f : Formula) : unary (dedup f) ≤ unary f := by
  induction f with
  | nil => exact Nat.le_refl _
  | cons c f ih =>
    rw [dedup,mass_cons]
    split
    · omega
    · rw [mass_cons]; omega

theorem shrink_clause (c : Clause) : sizeC (dedup c) ≤ sizeC c := by
  induction c with
  | nil => exact Nat.le_refl _
  | cons p c ih =>
    unfold sizeC at *
    rw [dedup,List.map_cons,List.sum_cons]
    split
    · omega
    · rw [List.map_cons,List.sum_cons]; omega

theorem shrink (f : Formula) : unary (compact f) ≤ unary f := by
  refine Nat.le_trans (shorter _) ?_
  induction f with
  | nil => exact Nat.le_refl _
  | cons c f ih =>
    rw [List.map_cons,mass_cons,mass_cons]
    have := shrink_clause c
    omega

def created (i : Nat) (f : Formula) :=
  unary (product (wing i false f) (wing i true f))

theorem local_bill (i : Nat) (f : Formula) :
    2*unary (post i f).tails + unary (advance i f) ≤ unary f + created i f := by
  have h : unary (advance i f) ≤ unary (freeAt i f) + created i f := by
    have t := shrink (image i f)
    rw [image,mass_append] at t
    exact t
  have q := half i f
  omega

def generated : Nat → Formula → Nat
  | 0, _ => 0
  | k+1, f => created k f + generated k (advance k f)

def stored (rs : List Frame) := (rs.map fun r => unary r.tails).sum

def last : Nat → Formula → Formula
  | 0, f => f
  | k+1, f => last k (advance k f)

theorem total_bill (n : Nat) (f : Formula) :
    2*stored (send n f).2 + unary (last n f) ≤ unary f + generated n f := by
  induction n generalizing f with
  | zero => simp [stored,send,last,generated]
  | succ k ih =>
    have a := ih (advance k f)
    have b := local_bill k f
    simp only [send,generated,stored,last,List.map_cons,List.sum_cons] at *
    omega

theorem number_length (i : Nat) : (numeral i).length = i+1 := by
  induction i with
  | zero => rfl
  | succ i ih => simp [numeral,ih]

theorem clause_length (c : Clause) : (encList literal c).length ≤ 1+3*sizeC c := by
  induction c with
  | nil => exact Nat.le_refl _
  | cons p c ih =>
    unfold sizeC at *
    rw [encList,List.length_cons,List.length_append,literal,List.length_cons,number_length,
      List.map_cons,List.sum_cons]
    omega

theorem formula_length (f : Formula) : (spellF f).length ≤ 1+3*unary f := by
  induction f with
  | nil => exact Nat.le_refl _
  | cons c f ih =>
    have h := clause_length c
    unfold spellF at *
    rw [encList,List.length_cons,List.length_append,mass_cons]
    omega

theorem wire_length (t : List Frame) :
    (encList letter (t.map key)).length ≤ 1 + 3*t.length + 3*stored t := by
  induction t with
  | nil => exact Nat.le_refl _
  | cons p f ih =>
    have h := formula_length p.tails
    unfold stored at *
    simp only [List.map_cons,List.sum_cons,encList,letter,key,List.length_append,List.length_cons]
    omega

theorem packet_bound (n : Nat) (f : Formula) :
    2*(packet (send n f)).length + 3*unary (last n f) ≤
      4 + 6*n + 3*(unary f + generated n f) := by
  have b := total_bill n f
  have a := wire_length (send n f).2
  rw [frames] at a
  unfold packet
  split <;> simp only [List.length_cons,List.length_nil] <;> omega

end Word418

#print axioms Word418.mass_cons
#print axioms Word418.mass_append
#print axioms Word418.charge_once
#print axioms Word418.half
#print axioms Word418.shorter
#print axioms Word418.shrink_clause
#print axioms Word418.shrink
#print axioms Word418.local_bill
#print axioms Word418.total_bill
#print axioms Word418.number_length
#print axioms Word418.clause_length
#print axioms Word418.formula_length
#print axioms Word418.wire_length
#print axioms Word418.packet_bound
