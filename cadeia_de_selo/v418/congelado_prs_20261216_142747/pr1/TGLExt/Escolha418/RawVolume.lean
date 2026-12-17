import TGLExt.Existencia418.Multiplicity
import TGLExt.Existencia418.Link

/-! Real row multiplicity in the raw maximum-pivot list. The witness is
    UNSAT, with four distinct non-tautological input clauses. The empty
    clause already appears at round one. No early exit is assumed here. -/
set_option autoImplicit false
set_option maxHeartbeats 1800000
namespace Raw418
open Maximum418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OFechoCompleto TGLExt.OFechoTruncado

def family (i : ℕ) : Formula := pair ++ [[(i+2,true)],[(i+2,false)]]

theorem input_size (i : ℕ) : Exist418.unary (family i) = 2*i+16 := by
  simp [Exist418.unary,family,pair]
  omega

theorem encoded_size (i : ℕ) : (codificaSoFormula (family i)).length = 2*i+18 := by
  rw [Exist418.encoding_size,input_size]

theorem axis_any (f : Formula) (n : ℕ) (hn : 2 ≤ n) :
    copies f * copies f ≤ copies (resolventes n f) := by
  induction n, hn using Nat.le_induction with
  | base => exact axis f
  | succ n h ih =>
    unfold resolventes at *
    rw [List.range_succ,List.flatMap_append,copies_add]
    exact ih.trans (Nat.le_add_right _ _)

theorem raw_step (f : Formula) (k n : ℕ) (hk : 2 ≤ k) (hn : 2 ≤ n) :
    copies f + copies f * copies f ≤ copies (passoK k n f) := by
  have keep : decide (seed.length ≤ k) = true := decide_eq_true hk
  rw [passoK,copies_add,copies_keep (fun c => decide (c.length ≤ k)) keep]
  exact Nat.add_le_add (Nat.le_refl _) (axis_any f n hn)

theorem positive (f : Formula) (h : seed ∈ f) : 1 ≤ copies f := by
  induction f with
  | nil => cases h
  | cons c f ih =>
    rw [copies]
    split
    · omega
    · rename_i ne
      exact ih ((List.mem_cons.mp h).resolve_left (Ne.symm ne))

theorem first (i k n : ℕ) (hk : 2 ≤ k) (hn : i+2 < n) :
    seed ∈ sucK k n 1 (family i) ∧ ([] : Row) ∈ sucK k n 1 (family i) := by
  have mk (j : ℕ) (a b : Row) (lt : j < n)
      (ha : a ∈ family i) (hb : b ∈ family i)
      (pos : (j,true) ∈ a) (neg : (j,false) ∈ b)
      (u : ∀ p ∈ a, p.1 ≤ j) (v : ∀ p ∈ b, p.1 ≤ j)
      (len : (resolvente j a b).length ≤ k) :
      resolvente j a b ∈ sucK k n 1 (family i) := by
    exact List.mem_append_right _ (List.mem_filter.mpr
      ⟨mem_resolventes_intro n (family i) j lt a b ha hb pos neg u v,decide_eq_true len⟩)
  constructor
  · exact mk 1 [(1,true),(0,false)] [(1,false),(0,true)] (by omega)
      (by simp [family,pair]) (by simp [family,pair])
      (by decide) (by decide) (by decide) (by decide) hk
  · have e : resolvente (i+2) [(i+2,true)] [(i+2,false)] = [] := by
      simp [resolvente,tira]
    rw [← e]
    exact mk (i+2) _ _ hn (by simp [family]) (by simp [family])
      (by simp) (by simp) (by simp) (by simp) (by simp [e])

theorem full_run (i k n t : ℕ) (hk : 2 ≤ k) (hn : i+2 < n) :
    2^(2^t) ≤ copies (sucK k n (t+2) (family i)) := by
  induction t with
  | zero =>
    have a := positive _ (first i k n hk hn).1
    have b := Nat.mul_le_mul a a
    have c := raw_step (sucK k n 1 (family i)) k n hk (by omega)
    change 2 ≤ copies (passoK k n (sucK k n 1 (family i)))
    omega
  | succ t ih =>
    rw [pow_succ,Nat.mul_two,pow_add]
    exact (Nat.mul_le_mul ih ih).trans ((Nat.le_add_left _ _).trans
      (raw_step _ k n hk (by omega)))

/-- Exactly the width and round count used by Reader418.reader. -/
theorem actual_schedule (i : ℕ) :
    let f := family i
    let n := Exist418.unary f
    ¬ satisfazivel f ∧ ([] : Row) ∈ sucK (n-1) n 1 f ∧
      2^(2^(2*i+14)) ≤ (sucK (n-1) n n f).length := by
  dsimp only
  rw [input_size]
  have a := (first i (2*i+16-1) (2*i+16) (by omega) (by omega)).2
  exact ⟨o_fecho_truncado_e_correto _ _ _ _ a,a,
    (full_run i (2*i+16-1) (2*i+16) (2*i+14) (by omega) (by omega)).trans
      (copies_le _)⟩

end Raw418

#print axioms Raw418.input_size
#print axioms Raw418.encoded_size
#print axioms Raw418.axis_any
#print axioms Raw418.raw_step
#print axioms Raw418.positive
#print axioms Raw418.first
#print axioms Raw418.full_run
#print axioms Raw418.actual_schedule
