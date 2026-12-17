import TGLExt.Paridade418.Mixed
import Mathlib.Data.Finset.Card

/-! A complete class of forbidden words is recognized by counting distinct
    words of one parity on a common support. The class list exists only in
    the proof. The executable test does not generate that list. -/
set_option autoImplicit false
set_option maxHeartbeats 1000000
namespace Affine418
variable {n : Nat}

def parity : Output → Bool
  | [] => false
  | a::w => a ^^ parity w

/-- For the proof only. The represented width is k+1. -/
def fiber : Nat → Bool → List Output
  | 0, b => [[b]]
  | k+1, b => (fiber k b).map (false :: ·) ++ (fiber k (!b)).map (true :: ·)

theorem fiber_length (k : Nat) (b : Bool) : (fiber k b).length = 2^k := by
  induction k generalizing b with
  | zero => rfl
  | succ k ih => simp [fiber,ih,Nat.pow_succ,Nat.mul_two]

theorem fiber_simple (k : Nat) (b : Bool) : (fiber k b).Nodup := by
  induction k generalizing b with
  | zero => simp [fiber]
  | succ k ih =>
    rw [fiber,List.nodup_append]
    refine ⟨(ih b).map (by intro a c h; simpa using h),
      (ih (!b)).map (by intro a c h; simpa using h),?_⟩
    intro a ha c hc
    obtain ⟨_,_,rfl⟩ := List.mem_map.mp ha
    obtain ⟨_,_,rfl⟩ := List.mem_map.mp hc
    simp

theorem fiber_spec (k : Nat) (b : Bool) (w : Output) :
    w ∈ fiber k b ↔ w.length = k+1 ∧ parity w = b := by
  induction k generalizing b w with
  | zero =>
    cases w with
    | nil => simp [fiber]
    | cons x w =>
      cases w <;> simp [fiber,parity]
  | succ k ih =>
    cases w with
    | nil => simp [fiber]
    | cons x w =>
      cases x <;> cases b <;> simp [fiber,ih,parity]

def hitClass (k : Nat) (b : Bool) (ws : List Output) : Bool :=
  decide (ws.dedup.length = 2^k) &&
    ws.all (fun w => w.length == k+1 && parity w == b)

theorem by_count (k : Nat) (b : Bool) (ws : List Output)
    (h : hitClass k b ws = true) (y : Output) (hy : y.length = k+1) :
    y ∈ ws ↔ parity y = b := by
  rw [hitClass,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true] at h
  have sub : ws.dedup.toFinset ⊆ (fiber k b).toFinset := by
    intro x hx
    simp only [List.mem_toFinset,List.mem_dedup] at hx
    apply List.mem_toFinset.mpr
    apply (fiber_spec _ _ _).mpr
    simpa using h.2 x hx
  have eq := Finset.eq_of_subset_of_card_le sub (by
    rw [List.toFinset_card_of_nodup (fiber_simple _ _),
      List.toFinset_card_of_nodup (List.nodup_dedup _),fiber_length,h.1])
  have e : y ∈ ws.dedup.toFinset ↔ y ∈ (fiber k b).toFinset := by rw [eq]
  simpa [fiber_spec,hy] using e

def sumRows : System n → Row n
  | [] => constRow n false
  | r::rs => add r (sumRows rs)

theorem sum_correct (g : System n) (x : Bits n) :
    value (sumRows g) x = parity (observe g x) := by
  induction g with
  | nil => exact eval_const _ _
  | cons r g ih =>
    rw [sumRows,eval_add,ih]
    rfl

structure Group (n : Nat) where
  support : System n
  blocked : List Output
  charge : Bool

def recognized (g : Group n) :=
  match g.support.length with
  | 0 => false
  | k+1 => hitClass k g.charge g.blocked

def equation (g : Group n) :=
  add (sumRows g.support) (constRow n (!g.charge))

theorem extract_iff (g : Group n) (x : Bits n) (hr : recognized g = true) :
    value (equation g) x = false ↔ observe g.support x ∉ g.blocked := by
  unfold recognized at hr
  cases hk : g.support.length with
  | zero => simp [hk] at hr
  | succ k =>
    rw [hk] at hr
    have hl : (observe g.support x).length = k+1 := by simp [observe,hk]
    rw [equation,eval_add,sum_correct,eval_const,by_count k g.charge _ hr _ hl]
    cases parity (observe g.support x) <;> cases g.charge <;> decide

/-- One forbidden word is the clause asserting some differing bit.
    Words of a wrong length can match no observation and are harmless. -/
def forbid : System n → Output → System n
  | [], [] => []
  | r::rs, b::bs => add r (constRow n b) :: forbid rs bs
  | [], _::_ => [constRow n true]
  | _::_, [] => [constRow n true]

theorem forbid_iff (g : System n) (w : Output) (x : Bits n) :
    (observe (forbid g w) x).any id = true ↔ observe g x ≠ w := by
  induction g generalizing w with
  | nil => cases w <;> simp [observe,forbid,eval_const]
  | cons r g ih =>
    cases w with
    | nil => simp [observe,forbid,eval_const]
    | cons b w =>
      rw [forbid]
      change (value (add r (constRow n b)) x || (observe (forbid g w) x).any id) = true ↔
        value r x :: observe g x ≠ b :: w
      rw [eval_add,eval_const,Bool.or_eq_true,ih]
      cases value r x <;> cases b <;> simp

def equations (gs : List (Group n)) := (gs.filter recognized).map equation
def remaining (gs : List (Group n)) :=
  (gs.filter fun g => !recognized g).flatMap fun g => g.blocked.map (forbid g.support)
def accepts (gs : List (Group n)) (x : Bits n) :=
  ∀ g ∈ gs, observe g.support x ∉ g.blocked

theorem compile_iff (gs : List (Group n)) (x : Bits n) :
    (models (equations gs) x ∧ passes (remaining gs) x = true) ↔ accepts gs x := by
  constructor
  · rintro ⟨he,hp⟩ g hg
    cases hr : recognized g with
    | true =>
      exact (extract_iff g x hr).mp
        (he _ (List.mem_map.mpr ⟨g,List.mem_filter.mpr ⟨hg,hr⟩,rfl⟩))
    | false =>
      intro hw
      have hm : forbid g.support (observe g.support x) ∈ remaining gs :=
        List.mem_flatMap.mpr ⟨g,List.mem_filter.mpr ⟨hg,by simp [hr]⟩,List.mem_map.mpr ⟨_,hw,rfl⟩⟩
      exact (forbid_iff _ _ _).mp (List.all_eq_true.mp hp _ hm) rfl
  · intro h
    constructor
    · intro r hr
      obtain ⟨g,hg,rfl⟩ := List.mem_map.mp hr
      have hh := List.mem_filter.mp hg
      exact (extract_iff g x hh.2).mpr (h g hh.1)
    · apply List.all_eq_true.mpr
      intro c hc
      obtain ⟨g,hg,hm⟩ := List.mem_flatMap.mp hc
      obtain ⟨w,hw,rfl⟩ := List.mem_map.mp hm
      apply (forbid_iff _ _ _).mpr
      intro he
      exact h g (List.mem_filter.mp hg).1 (he.symm ▸ hw)

def decideGroups (gs : List (Group n)) := mixed (equations gs) (remaining gs)

theorem groups_decide (gs : List (Group n)) :
    decideGroups gs = true ↔ ∃ x, accepts gs x := by
  rw [decideGroups,mixed_iff]
  exact exists_congr (compile_iff gs)

end Affine418

#print axioms Affine418.fiber_length
#print axioms Affine418.fiber_simple
#print axioms Affine418.fiber_spec
#print axioms Affine418.by_count
#print axioms Affine418.sum_correct
#print axioms Affine418.extract_iff
#print axioms Affine418.forbid_iff
#print axioms Affine418.compile_iff
#print axioms Affine418.groups_decide
