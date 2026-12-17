import TGLExt.Residuo418.Guard
set_option autoImplicit false
set_option maxHeartbeats 1800000
namespace Basin418
open Exist418

def model (f : Formula) (x : Word) := ∀ c ∈ f, litOK x c = true

theorem name_iff (f : Formula) : finiteSAT f ↔ ∃ x, model f x := by
  rw [← finite_iff,answer_iff]
  rfl

def conjLit (i : Nat) (p : Nat × Bool) := if p.1 = i then (i,!p.2) else p
def conjugate (i : Nat) (f : Formula) := f.map (List.map (conjLit i))
def reverseAt (i : Nat) (x : Word) : Word := put x i (!x i)

theorem involutive (i : Nat) (f : Formula) : conjugate i (conjugate i f) = f := by
  have e : (conjLit i ∘ conjLit i) = id := by
    funext p
    rcases p with ⟨j,b⟩
    by_cases h : j = i <;> simp [conjLit,h]
  simp [conjugate,List.map_map,Function.comp_def,show ∀ p, conjLit i (conjLit i p) = p from
    fun p => congrFun e p]

theorem swap_bit (i : Nat) (x : Word) (c : Clause) :
    litOK x (c.map (conjLit i)) = litOK (reverseAt i x) c := by
  induction c with
  | nil => rfl
  | cons p c ih =>
    rcases p with ⟨j,b⟩
    simp only [litOK,List.map_cons,List.any_cons] at *
    rw [ih]
    have e : (x (conjLit i (j,b)).1 == (conjLit i (j,b)).2) = (reverseAt i x j == b) := by
      by_cases h : j = i
      · subst j; cases b <;> cases a : x i <;> simp [conjLit,reverseAt,put,a]
      · simp [conjLit,reverseAt,put,h]
    rw [e]

theorem conjugate_model (i : Nat) (f : Formula) (x : Word) :
    model (conjugate i f) x ↔ model f (reverseAt i x) := by
  simp [model,conjugate,swap_bit]

theorem conjugate_iff (i : Nat) (f : Formula) : finiteSAT (conjugate i f) ↔ finiteSAT f := by
  have one (g : Formula) : finiteSAT (conjugate i g) → finiteSAT g := by
    rw [name_iff,name_iff]
    rintro ⟨x,h⟩
    exact ⟨_,(conjugate_model i g x).mp h⟩
  exact ⟨one f,fun h => one _ (by rw [involutive]; exact h)⟩

def hit (i : Nat) (b : Bool) (c : Clause) := c.contains (i,b)
def fixAt (i : Nat) (b : Bool) (f : Formula) :=
  (f.filter fun c => !(hit i b c)).map (cut [i])

theorem fixed_clause (i : Nat) (b : Bool) (c : Clause) (x : Word) :
    litOK (put x i b) c = (hit i b c || litOK x (cut [i] c)) := by
  apply Bool.eq_iff_iff.mpr
  simp only [litOK,List.any_eq_true,beq_iff_eq,Bool.or_eq_true,hit,List.contains_iff_mem,
    cut,List.mem_filter]
  constructor
  · rintro ⟨⟨j,t⟩,hj,e⟩
    change put x i b j = t at e
    by_cases h : j = i
    · subst j; simp [put] at e; subst t; exact Or.inl hj
    · exact Or.inr ⟨(j,t),⟨hj,by simp [h]⟩,by simpa [put,h] using e⟩
  · rintro (hm | ⟨⟨j,t⟩,⟨hj,ne⟩,e⟩)
    · exact ⟨(i,b),hm,by simp [put]⟩
    · simp at ne
      exact ⟨(j,t),hj,by simpa [put,ne] using e⟩

theorem fix_model (i : Nat) (b : Bool) (f : Formula) (x : Word) :
    model (fixAt i b f) x ↔ model f (put x i b) := by
  constructor
  · intro h c hc
    rw [fixed_clause]
    cases e : hit i b c
    · exact h _ (List.mem_map.mpr ⟨c,List.mem_filter.mpr ⟨hc,by rw [e];rfl⟩,rfl⟩)
    · rfl
  · intro h c hc
    obtain ⟨l,hl,rfl⟩ := List.mem_map.mp hc
    obtain ⟨hm,e⟩ := List.mem_filter.mp hl
    have g := h l hm
    have eh : hit i b l = false := by cases z : hit i b l <;> simp [z] at e ⊢
    rw [fixed_clause,eh] at g
    exact g

theorem project_name (i : Nat) (f : Formula) :
    finiteSAT f ↔ finiteSAT (fixAt i false f) ∨ finiteSAT (fixAt i true f) := by
  simp only [name_iff,fix_model]
  constructor
  · rintro ⟨x,h⟩
    have e : put x i (x i) = x := by
      funext j
      by_cases a : j = i <;> simp [put,a]
    cases q : x i
    · exact Or.inl ⟨x,by rw [← q,e]; exact h⟩
    · exact Or.inr ⟨x,by rw [← q,e]; exact h⟩
  · rintro (⟨x,h⟩|⟨x,h⟩) <;> exact ⟨_,h⟩

theorem opposite_faces (i : Nat) (b : Bool) (f : Formula) (x : Word) :
    model (fixAt i b (conjugate i f)) x ↔ model (fixAt i (!b) f) x := by
  have e : reverseAt i (put x i b) = put x i (!b) := by
    funext j
    by_cases a : j=i <;> simp [reverseAt,put,a]
  rw [fix_model,conjugate_model,e,fix_model]

theorem fix_low (i : Nat) (b : Bool) (g : List Nat) (f : Formula)
    (h : low (i::g) f) : low g (fixAt i b f) := by
  intro c hc
  obtain ⟨l,hl,rfl⟩ := List.mem_map.mp hc
  rw [← cut_append]
  exact h _ (List.mem_filter.mp hl).1

def tree (leaf : Formula → Bool) : List Nat → Formula → Bool
  | [], f => leaf f
  | i::g, f => tree leaf g (fixAt i false f) || tree leaf g (fixAt i true f)

def exactLeaf (leaf : Formula → Bool) :=
  ∀ f : Formula, (∀ c ∈ f, c.length ≤ 2) → (leaf f = true ↔ finiteSAT f)

theorem tree_ok (leaf : Formula → Bool) (spec : exactLeaf leaf) (g : List Nat) (f : Formula)
    (h : low g f) : tree leaf g f = true ↔ finiteSAT f := by
  induction g generalizing f with
  | nil =>
    apply spec
    intro c hc
    have a := h c hc
    have e : cut [] c = c := List.filter_eq_self.mpr (fun _ _ => rfl)
    rwa [e] at a
  | cons i g ih =>
    rw [tree,Bool.or_eq_true,ih _ (fix_low i false _ _ h),ih _ (fix_low i true _ _ h)]
    exact (project_name i f).symm

theorem total (leaf : Formula → Bool) (spec : exactLeaf leaf) (f : Formula) :
    tree leaf (guards f) f = true ↔ finiteSAT f :=
  tree_ok _ spec _ f (guards_work f)

end Basin418

#print axioms Basin418.name_iff
#print axioms Basin418.involutive
#print axioms Basin418.swap_bit
#print axioms Basin418.conjugate_model
#print axioms Basin418.conjugate_iff
#print axioms Basin418.fixed_clause
#print axioms Basin418.fix_model
#print axioms Basin418.project_name
#print axioms Basin418.opposite_faces
#print axioms Basin418.fix_low
#print axioms Basin418.tree_ok
#print axioms Basin418.total
