import TGLExt.Existencia418.Tape

/- Greedily expose three still-active positions of a long clause.
   A guard hits every such triple, using literal occurrences, including repeats. -/
set_option autoImplicit false
set_option maxHeartbeats 1800000
namespace Basin418
open Exist418

def cut (h : List Nat) (c : Clause) := c.filter fun p => !(h.contains p.1)
def low (h : List Nat) (f : Formula) : Prop := ∀ c ∈ f, (cut h c).length ≤ 2
def dropVars (t : List Nat) (f : Formula) := f.map (cut t)
def pending (t h : List Nat) := h.filter fun i => !(t.contains i)

def first : Formula → Option (List Nat)
  | [] => none
  | (a::b::c::_):: _ => some [a.1,b.1,c.1]
  | _::f => first f

theorem nothing (f : Formula) (e : first f = none) : ∀ c ∈ f, c.length ≤ 2 := by
  induction f with
  | nil => simp
  | cons l f ih =>
    have a : l.length ≤ 2 ∧ first f = none := by
      match l with
      | [] => exact ⟨by decide,e⟩
      | [_] => exact ⟨by simp,e⟩
      | [_,_] => exact ⟨by simp,e⟩
      | _::_::_::_ => simp [first] at e
    intro c hc
    rcases List.mem_cons.mp hc with rfl|h
    · exact a.1
    · exact ih a.2 c h

theorem picked (f : Formula) (t : List Nat) (e : first f = some t) :
    ∃ a b c r, a::b::c::r ∈ f ∧ t = [a.1,b.1,c.1] := by
  induction f with
  | nil => simp [first] at e
  | cons l f ih =>
    by_cases h : l.length ≤ 2
    · have g : first f = some t := by
        match l with
        | [] | [_] | [_,_] => exact e
        | _::_::_::_ => simp at h
      obtain ⟨a,b,c,r,p,q⟩ := ih g
      exact ⟨a,b,c,r,List.mem_cons_of_mem _ p,q⟩
    · match l with
      | [] | [_] | [_,_] => simp at h
      | a::b::c::r =>
        exact ⟨a,b,c,r,List.mem_cons_self,(Option.some.inj e).symm⟩

theorem cut_append (s t : List Nat) (c : Clause) :
    cut (s++t) c = cut t (cut s c) := by
  induction c with
  | nil => rfl
  | cons p c ih =>
    have e : (s++t).contains p.1 = (s.contains p.1 || t.contains p.1) := by
      apply Bool.eq_iff_iff.mpr
      simp
    unfold cut at *
    cases hs : s.contains p.1 <;> cases ht : t.contains p.1 <;>
      simp only [List.filter_cons,e,hs,ht,Bool.false_or,Bool.true_or,Bool.not_false,
        Bool.not_true,Bool.false_eq_true,if_true,if_false,ih]

theorem cut_pending (s t : List Nat) (c : Clause) :
    cut (pending s t) (cut s c) = cut s (cut t c) := by
  rw [← cut_append,← cut_append]
  unfold cut
  apply List.filter_congr
  intro p _
  have e : (s ++ pending s t).contains p.1 = (t ++ s).contains p.1 := by
    apply Bool.eq_iff_iff.mpr
    simp only [List.contains_iff_mem,List.mem_append,pending,List.mem_filter,
      Bool.not_eq_true',Bool.eq_false_iff]
    by_cases g : p.1 ∈ s <;> simp [g]
  rw [e]

theorem remain_low (s t : List Nat) (f : Formula) (h : low t f) :
    low (pending s t) (dropVars s f) := by
  intro c hc
  obtain ⟨l,hl,rfl⟩ := List.mem_map.mp hc
  rw [cut_pending]
  exact Nat.le_trans (List.length_filter_le _ _) (h l hl)

theorem filter_loss (s h : List Nat) (j : Nat) (hs : j ∈ s) (hj : j ∈ h) :
    (pending s h).length < h.length := by
  induction h with
  | nil => simp at hj
  | cons a h ih =>
    unfold pending at *
    rw [List.filter_cons,List.length_cons]
    split
    · rename_i e
      have ne : j ≠ a := by intro u; subst a; simp [hs] at e
      have := ih ((List.mem_cons.mp hj).resolve_left ne)
      rw [List.length_cons]
      omega
    · exact Nat.lt_succ_of_le (List.length_filter_le _ _)

theorem charge_hit (h s : List Nat) (f : Formula) (g : low h f) (e : first f = some s) :
    s.length = 3 ∧ (pending s h).length < h.length := by
  obtain ⟨a,b,c,r,hm,rfl⟩ := picked f s e
  refine ⟨rfl,?_⟩
  by_cases ha : a.1 ∈ h
  · exact filter_loss _ _ a.1 (by simp) ha
  by_cases hb : b.1 ∈ h
  · exact filter_loss _ _ b.1 (by simp) hb
  by_cases hc : c.1 ∈ h
  · exact filter_loss _ _ c.1 (by simp) hc
  have z := g _ hm
  simp [cut,ha,hb,hc] at z

def pack : Nat → Formula → List Nat
  | 0, _ => []
  | k+1, f => match first f with
    | none => []
    | some s => s ++ pack k (dropVars s f)

theorem pack_small (k : Nat) (f : Formula) (h : List Nat) (g : low h f) :
    (pack k f).length ≤ 3*h.length := by
  induction k generalizing f h with
  | zero => exact Nat.zero_le _
  | succ k ih =>
    rw [pack]
    split
    · exact Nat.zero_le _
    · rename_i s e
      have a := charge_hit h s f g e
      have q := ih _ _ (remain_low s h f g)
      rw [List.length_append]
      omega

theorem pack_low (k : Nat) (f : Formula) (h : List Nat) (g : low h f) (l : h.length ≤ k) :
    low (pack k f) f := by
  induction k generalizing f h with
  | zero =>
    have a : h = [] := List.eq_nil_of_length_eq_zero (by omega)
    subst h
    exact g
  | succ k ih =>
    rw [pack]
    split
    · rename_i e
      intro c hc
      exact Nat.le_trans (List.length_filter_le _ _) (nothing _ e c hc)
    · rename_i s e
      have a := charge_hit h s f g e
      have q := ih _ _ (remain_low s h f g) (by omega)
      intro c hc
      rw [cut_append]
      exact q _ (List.mem_map.mpr ⟨c,hc,rfl⟩)

def guards (f : Formula) := pack (unary f) f

theorem all_letters (f : Formula) : low (List.range (unary f)) f := by
  intro c hc
  have e : cut (List.range (unary f)) c = [] := by
    apply List.eq_nil_iff_forall_not_mem.mpr
    intro p hp
    obtain ⟨a,b⟩ := List.mem_filter.mp hp
    simp [bound_index f c hc p a] at b
  rw [e]
  decide

theorem guards_work (f : Formula) : low (guards f) f :=
  pack_low _ _ _ (all_letters f) (by simp)

theorem near_optimal (f : Formula) (h : List Nat) (g : low h f) :
    (guards f).length ≤ 3*h.length := pack_small _ _ _ g

end Basin418

#print axioms Basin418.nothing
#print axioms Basin418.picked
#print axioms Basin418.cut_append
#print axioms Basin418.cut_pending
#print axioms Basin418.remain_low
#print axioms Basin418.filter_loss
#print axioms Basin418.charge_hit
#print axioms Basin418.pack_small
#print axioms Basin418.pack_low
#print axioms Basin418.all_letters
#print axioms Basin418.guards_work
#print axioms Basin418.near_optimal
