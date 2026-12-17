import TGLExt.Residuo418.Two
/- Existential projection can coalesce ordered branches even without
   symmetry. Fewer clauses allows at least the same completions. -/
set_option autoImplicit false
set_option maxHeartbeats 2400000
namespace Basin418
open Exist418

def within (a b : Formula) := a.all fun c => b.contains c

theorem within_iff (a b : Formula) : within a b = true ↔ a ⊆ b := by
  simp only [within,List.all_eq_true,List.contains_iff_mem]
  exact ⟨fun h _ hc => h _ hc,fun h _ hc => h hc⟩

theorem allow (a b : Formula) (h : within a b = true) : finiteSAT b → finiteSAT a := by
  rw [name_iff,name_iff]
  rintro ⟨w,g⟩
  exact ⟨w,fun c hc => g c ((within_iff a b).mp h hc)⟩

def project (leaf : Formula → Bool) : List Nat → Formula → Outcome
  | [], f => ⟨leaf f,0,0,0,1⟩
  | i::g, f =>
    let u := fixAt i false f
    let v := fixAt i true f
    if orient u = orient v then oneChild (project leaf g u)
    else if within v u then oneChild (project leaf g v)
    else if within u v then oneChild (project leaf g u)
    else bothChildren (project leaf g u) (project leaf g v)

theorem project_correct (leaf : Formula → Bool) (spec : exactLeaf leaf) (g : List Nat)
    (f : Formula) (h : low g f) : (project leaf g f).answer = true ↔ finiteSAT f := by
  induction g generalizing f with
  | nil => exact tree_ok _ spec [] f h
  | cons i g ih =>
    have a := ih _ (fix_low i false g f h)
    have b := ih _ (fix_low i true g f h)
    simp only [project]
    split
    · rename_i e
      exact a.trans (single_read _ _ e).1.symm
    rw [project_name i f]
    split
    · rename_i e
      exact b.trans ⟨Or.inr,fun h => h.elim (allow _ _ e) id⟩
    split
    · rename_i e
      exact a.trans ⟨Or.inl,fun h => h.elim id (allow _ _ e)⟩
    · simp only [bothChildren,Bool.or_eq_true,a,b]

theorem project_account (leaf : Formula → Bool) (g : List Nat) (f : Formula) :
    Account g.length (project leaf g f) := by
  induction g generalizing f with
  | nil => simp [project,Account]
  | cons i g ih =>
    simp only [project,List.length_cons]
    split
    · exact keep_account _ _ (ih _)
    split
    · exact keep_account _ _ (ih _)
    split
    · exact keep_account _ _ (ih _)
    · exact split_account _ _ _ (ih _) (ih _)

theorem dominant (p : Formula) (n : Nat) (h : high p (n+1)) :
    within (fixAt (3*n+2) true (p ++ groups false (n+1)))
           (fixAt (3*n+2) false (p ++ groups false (n+1))) = true := by
  rw [within_iff,sides _ _ h,sides _ _ h]
  simp only [if_true,Bool.false_eq_true,if_false,List.append_nil]
  intro c hc
  simp at hc ⊢
  rcases hc with a|a
  · exact Or.inl a
  · exact Or.inr (Or.inr a)

theorem projected_nodes (leaf : Formula → Bool) (b : Bool) (n : Nat)
    (p : Formula) (h : high p n) :
    (project leaf (select n) (p ++ groups b n)).nodes = n+1 := by
  induction n generalizing p with
  | zero => rfl
  | succ n ih =>
    cases b
    · have m := plain_step p n h
      unfold matchPair at m
      simp only [select,project,if_neg m,dominant p n h,if_true,oneChild]
      rw [sides p n h false true]
      simp only [Bool.false_eq_true,if_true,if_false,List.append_nil]
      exact congrArg Nat.succ (ih _ (down _ _ h))
    · have m := pair_step p n h
      unfold matchPair at m
      simp only [select,project,if_pos m,oneChild]
      rw [sides p n h true false]
      exact congrArg Nat.succ (ih _ (more _ _ h true))

end Basin418

#print axioms Basin418.within_iff
#print axioms Basin418.allow
#print axioms Basin418.project_correct
#print axioms Basin418.project_account
#print axioms Basin418.dominant
#print axioms Basin418.projected_nodes
