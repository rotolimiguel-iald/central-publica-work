import TGLExt.TM2Ativa418.Bench
import TGLExt.TM2Ativa418.Criterion
import TGLExt.TM2Ativa418.Family
set_option autoImplicit false
set_option maxHeartbeats 5000000
namespace Active418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

open Slot

-- The two formulas have identical variable indices and opposite polarities.
def twin (s : Bool) : ℕ → Raw
  | 0 => [[(0,s)]]
  | n+1 => [(n+1,s)]::[(n+1,!s),(0,s)]::twin s n

theorem twin_length (s : Bool) (n : ℕ) :
    lengthOf (twin s n) = n^2 + 6*n + 4 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [lengthOf,codificaSoFormula,comprimento_exato] at ih ⊢
    simp only [twin,List.flatten_cons,List.cons_append,List.nil_append,List.map_cons,
      List.sum_cons,List.length_cons,List.length_nil] at *
    nlinarith

theorem twin_occurs (s : Bool) (n i : ℕ) (b : Bool) :
    (i,b) ∈ (twin s n).flatten ↔ (i = 0 ∧ b = s) ∨ (0 < i ∧ i ≤ n) := by
  induction n with
  | zero => simp [twin]; omega
  | succ n ih =>
    cases s <;> cases b <;> simp [twin,ih] <;> omega

theorem twin_width (s : Bool) (n : ℕ) : width (twin s n) = n := by
  have e : mixedSet (twin s n) = (Finset.range (n+1)).erase 0 := by
    ext i
    rw [mem_mixed,twin_occurs,twin_occurs,Finset.mem_erase,Finset.mem_range]
    cases s <;> simp <;> omega
  rw [width,e,Finset.card_erase_of_mem (by simp),Finset.card_range]
  omega

theorem twin_valid (s : Bool) (n : ℕ) (w : List Bool) :
    verificaNaFita (twin s n) w = true ↔ ∀ i ≤ n, w[i]? = some s := by
  induction n with
  | zero => simp [twin,verificaNaFita]
  | succ n ih =>
    have h : verificaNaFita (twin s (n+1)) w = true ↔
        w[n+1]? = some s ∧ (w[n+1]? = some (!s) ∨ w[0]? = some s) ∧
        verificaNaFita (twin s n) w = true := by simp [twin,verificaNaFita]
    rw [h,ih]
    constructor
    · rintro ⟨t,_,r⟩ i hi
      by_cases e : i = n+1
      · rwa [e]
      exact r i (by omega)
    · exact fun f => ⟨f _ le_rfl,Or.inr (f 0 (by omega)),fun i hi => f i (by omega)⟩

theorem twin_sat (s : Bool) (n : ℕ) : satisfazivel (twin s n) := by
  refine ⟨List.replicate (n+1) s,(twin_valid _ _ _).mpr ?_⟩
  intro i hi
  simp [show i < n+1 by omega]

theorem low_success (n : ℕ) :
    verificaNaFita (twin false n) ((table (twin false n)).map value) = true := by
  apply (twin_valid _ _ _).mpr
  intro i hi
  have hl : i < lengthOf (twin false n) := by rw [twin_length];omega
  rw [List.getElem?_map,table_at _ i hl]
  simp only [kind,twin_occurs]
  by_cases e : i = 0
  · simp [e,value]
  · simp [e,hi,show 0 < i by omega,value]

theorem at_top (x : List Slot) (h : lo ∉ x) : rank x + 1 = 2^count x := by
  induction x with
  | nil => rfl
  | cons a x ih =>
    simp only [List.mem_cons,not_or] at h
    have := ih h.2
    cases a <;> first | exact absurd rfl h.1 | (simp only [rank,count,pow_add,pow_one]; omega)

theorem high_success (n : ℕ) (x : List Slot) (hm : x.map reset = table (twin true n))
    (h : verificaNaFita (twin true n) (x.map value) = true) : rank x + 1 = 2^n := by
  have hc := congrArg count hm
  rw [count_reset,count_eq] at hc
  have cn : count x = n := hc.trans (twin_width true n)
  rw [← cn]
  apply at_top
  intro h0
  obtain ⟨i,hi⟩ := List.mem_iff_getElem?.mp h0
  have eq : (table (twin true n))[i]? = some lo := by
    rw [← hm,List.getElem?_map,hi];rfl
  have lt := (List.getElem?_eq_some_iff.mp eq).choose
  rw [table_length] at lt
  rw [table_at _ i lt] at eq
  have e : i ≤ n := by
    by_contra! hf
    simp only [kind,twin_occurs] at eq
    simp [show i ≠ 0 by omega,not_le.mpr hf] at eq
  have bad := (twin_valid true n _).mp h i e
  rw [List.getElem?_map,hi] at bad
  contradiction

open Basin418

theorem high_cost (n : ℕ) : 2^n ≤ ticks solver (twin true n)+1 := by
  have h := early_necessary (twin true n)
  change early _ (ticks solver (twin true n)+1) at h
  rcases h with h | ⟨x,hm,hr,hit⟩
  · rwa [twin_width] at h
  · rw [← high_success n x hm hit]
    omega

theorem orientation (n : ℕ) :
    satisfazivel (twin false n) ∧ satisfazivel (twin true n) ∧
    lengthIn (twin false n) = lengthIn (twin true n) ∧
    width (twin false n) = n ∧ width (twin true n) = n ∧
    ticks solver (twin false n) ≤ 14*lengthIn (twin false n)+14 ∧
    2^n ≤ ticks solver (twin true n)+1 :=
  ⟨twin_sat _ _,twin_sat _ _,(twin_length false n).trans (twin_length true n).symm,
    twin_width _ _,twin_width _ _,first_success _ (low_success n),high_cost n⟩

open Polynomial in
theorem sat_alone_loses (p : Polynomial ℕ) :
    ∃ n, satisfazivel (twin true n) ∧
      p.eval (lengthIn (twin true n)) < ticks solver (twin true n) := by
  obtain ⟨m,hm⟩ := ActualSteps418.polynomial_loses ((p+1).comp (X^2 + C 6 * X + C 4))
  refine ⟨m,twin_sat _ _,?_⟩
  have h := hm m le_rfl
  rw [eval_comp,eval_add,eval_one,eval_add,eval_add,eval_pow,eval_mul,eval_X,eval_C,eval_C] at h
  change p.eval (lengthOf (twin true m)) < _
  rw [twin_length]
  have ht := high_cost m
  omega

#eval (List.range 6).map fun n => (demo (twin false n),demo (twin true n))

end Active418
#print axioms Active418.twin_length
#print axioms Active418.twin_occurs
#print axioms Active418.twin_width
#print axioms Active418.twin_valid
#print axioms Active418.twin_sat
#print axioms Active418.low_success
#print axioms Active418.at_top
#print axioms Active418.high_success
#print axioms Active418.high_cost
#print axioms Active418.orientation
#print axioms Active418.sat_alone_loses
