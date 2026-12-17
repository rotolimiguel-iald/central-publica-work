import TGLExt.Existencia418.Decide
set_option autoImplicit false
namespace Exist418

def finiteSAT (f : Formula) : Prop :=
  ∃ w : List Bool, (f.all fun c => c.any fun p => w[p.1]? == some p.2) = true

def slots (f : Formula) := (support (f.map encode)).length

def unary (f : Formula) :=
  (f.map fun c => 1 + (c.map fun p => p.1 + 1).sum).sum

theorem unary_cons (c : Clause) (f : Formula) :
    unary (c::f) = 1 + (c.map fun p => p.1 + 1).sum + unary f := by
  simp [unary]

theorem len_bound (c : Clause) :
    c.length ≤ (c.map fun p => p.1 + 1).sum := by
  induction c with
  | nil => exact Nat.le_refl _
  | cons p c ih => simp only [List.length_cons, List.map_cons, List.sum_cons]; omega

theorem fit (f : Formula) : f.length + slots f ≤ unary f := by
  induction f with
  | nil => exact Nat.le_refl _
  | cons c f ih =>
    have eq : slots (c::f) = c.length + slots f := by
      simp [slots, support, encode]
    rw [unary_cons, eq, List.length_cons]
    have h := len_bound c
    omega

theorem bound_index (f : Formula) (c : Clause) (hc : c ∈ f) (p : Nat × Bool) (hp : p ∈ c) :
    p.1 < unary f := by
  have h : p.1 < (c.map fun a => a.1 + 1).sum := by
    clear hc
    induction c with
    | nil => simp at hp
    | cons q c ih =>
      rw [List.map_cons, List.sum_cons]
      rcases List.mem_cons.mp hp with e|e
      · subst q; omega
      · have := ih e; omega
  induction f with
  | nil => simp at hc
  | cons a f ih =>
    rw [unary_cons]
    rcases List.mem_cons.mp hc with e|e
    · subst a; omega
    · have := ih e; omega

theorem finite_iff (f : Formula) : answer f = true ↔ finiteSAT f := by
  rw [answer_iff]
  simp only [finiteSAT,List.all_eq_true,List.any_eq_true,litOK,beq_iff_eq]
  constructor
  · rintro ⟨x,h⟩
    refine ⟨List.ofFn (fun j : Fin (unary f) => x j.val), ?_⟩
    intro c hc
    obtain ⟨p,hp,he⟩ := h c hc
    refine ⟨p,hp,?_⟩
    have hi := bound_index f c hc p hp
    rw [List.getElem?_eq_getElem (by simpa using hi)]
    simp [he]
  · rintro ⟨w,h⟩
    refine ⟨fun i => w[i]?.getD false, ?_⟩
    intro c hc
    obtain ⟨p,hp,he⟩ := h c hc
    exact ⟨p,hp,by simp [he]⟩

end Exist418

#print axioms Exist418.unary_cons
#print axioms Exist418.len_bound
#print axioms Exist418.fit
#print axioms Exist418.bound_index
#print axioms Exist418.finite_iff
