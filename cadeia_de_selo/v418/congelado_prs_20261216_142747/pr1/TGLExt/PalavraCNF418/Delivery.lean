import TGLExt.PalavraCNF418.Post
/- Residuals travel forward. Reconstruction runs in reverse using the
   recorded rows of one cofactor. The decoder cannot call the SAT reader. -/
set_option autoImplicit false
set_option maxHeartbeats 2600000
namespace Word418
open Exist418 Basin418

def dedup {α : Type} [DecidableEq α] : List α → List α
  | [] => []
  | c::f => if c ∈ f then dedup f else c :: dedup f

theorem occurs {α : Type} [DecidableEq α] (f : List α) (c : α) :
    c ∈ dedup f ↔ c ∈ f := by
  induction f with
  | nil => simp [dedup]
  | cons p f ih =>
    rw [dedup]
    split
    · rename_i h
      rw [ih,List.mem_cons]
      exact ⟨Or.inr,fun t => t.elim (fun e => e.symm ▸ h) id⟩
    · simp [ih]

def compact (f : Formula) : Formula := dedup (f.map dedup)
def advance (i : Nat) (f : Formula) := compact (image i f)
theorem compact_ok (f : Formula) (x : Word) : model (compact f) x ↔ model f x := by
  simp only [model,compact,occurs,List.forall_mem_map,litOK,List.any_eq_true]

theorem step_ok (i : Nat) (f : Formula) (x : Word) :
    model (advance i f) x ↔ model f (restore (post i f) x) :=
  (compact_ok _ _).trans (transfer _ _ _)

theorem step_sat (i : Nat) (f : Formula) : finiteSAT (advance i f) ↔ finiteSAT f := by
  rw [name_iff,name_iff]
  constructor
  · rintro ⟨x,h⟩
    exact ⟨_,(step_ok i f x).mp h⟩
  · rintro ⟨x,h⟩
    refine ⟨x,(compact_ok _ _).mpr ((image_ok _ _ _).mpr ?_)⟩
    have a : put x i (x i) = x := by
      funext j
      by_cases e : j=i <;> simp [put,e]
    cases e : x i
    · exact Or.inl (by rw [← e,a]; exact h)
    · exact Or.inr (by rw [← e,a]; exact h)

def below (k : Nat) (f : Formula) := ∀ c ∈ f, ∀ p ∈ c, p.1 < k

theorem descends (k : Nat) (f : Formula) (h : below (k+1) f) :
    below k (advance k f) := by
  have side (b : Bool) : below k (wing k b f) := by
    intro c hc p hp
    obtain ⟨l,hl,rfl⟩ := List.mem_map.mp hc
    obtain ⟨u,v⟩ := List.mem_filter.mp hp
    have a := h l (List.mem_filter.mp hl).1 p u
    simp at v
    omega
  intro c hc p hp
  obtain ⟨l,hl,rfl⟩ := List.mem_map.mp ((occurs _ _).mp hc)
  have m := (occurs _ _).mp hp
  rcases List.mem_append.mp hl with left|right
  · obtain ⟨hl,b⟩ := List.mem_filter.mp left
    have a := h l hl p m
    have ne : p.1 ≠ k := by
      intro e
      have q : hit k p.2 l = true := List.contains_iff_mem.mpr (by rw [← e]; exact m)
      cases u : p.2 <;> rw [u] at q <;> simp [q] at b
    omega
  · obtain ⟨d,hd,hp'⟩ := List.mem_flatMap.mp right
    obtain ⟨r,hr,rfl⟩ := List.mem_map.mp hp'
    rcases List.mem_append.mp m with a|a
    · exact side false d hd p a
    · exact side true r hr p a

def blank : Word := fun _ => false

theorem end_signal (f : Formula) (h : below 0 f) :
    valid f blank = true ↔ finiteSAT f := by
  rw [valid_iff,name_iff]
  constructor
  · exact fun a => ⟨_,a⟩
  · rintro ⟨x,hx⟩ c hc
    obtain ⟨p,hp,_⟩ := List.any_eq_true.mp (hx c hc)
    exact False.elim (Nat.not_lt_zero _ (h c hc p hp))

def send : Nat → Formula → Bool × List Frame
  | 0, f => (valid f blank,[])
  | k+1, f =>
    let t := send k (advance k f)
    (t.1,post k f :: t.2)

def recover : List Frame → Word
  | [] => blank
  | r::rs => restore r (recover rs)

theorem exact_transfer (n : Nat) (f : Formula) :
    (send n f).1 = true ↔ model f (recover (send n f).2) := by
  induction n generalizing f with
  | zero => exact valid_iff _ _
  | succ k ih =>
    simp only [send,recover]
    exact (ih _).trans (step_ok _ _ _)

theorem complete (n : Nat) (f : Formula) (h : below n f) :
    (send n f).1 = true ↔ finiteSAT f := by
  induction n generalizing f with
  | zero => exact end_signal _ h
  | succ k ih => exact (ih _ (descends _ _ h)).trans (step_sat k f)

theorem frames (n : Nat) (f : Formula) : (send n f).2.length = n := by
  induction n generalizing f with
  | zero => rfl
  | succ k ih => simp only [send,List.length_cons,ih]

def spell (n : Nat) (x : Word) : List Bool := List.ofFn fun i : Fin n => x i.val

def receive (s : Bool × List Frame) : Option (List Bool) :=
  if s.1 then some (spell s.2.length (recover s.2)) else none

def checks (f : Formula) (w : List Bool) :=
  f.all fun c => c.any fun p => w[p.1]? == some p.2

theorem spelling (n : Nat) (f : Formula) (x : Word) (h : below n f) (a : model f x) :
    checks f (spell n x) = true := by
  apply List.all_eq_true.mpr
  intro c hc
  obtain ⟨p,hp,e⟩ := List.any_eq_true.mp (a c hc)
  refine List.any_eq_true.mpr ⟨p,hp,?_⟩
  have l := h _ hc _ hp
  rw [List.getElem?_eq_getElem (by simp [spell,l])]
  simp [spell,beq_iff_eq.mp e]

theorem reconstruction (n : Nat) (f : Formula) (h : below n f) :
    (receive (send n f) = none ↔ ¬ finiteSAT f) ∧
    (∀ w, receive (send n f) = some w → w.length = n ∧ checks f w = true) := by
  rw [← complete n f h]
  unfold receive
  cases e : (send n f).1
  · simp
  · have a := (exact_transfer _ _).mp e
    rw [frames]
    simp only [if_true,reduceCtorEq,not_true_eq_false,iff_self,Option.some.injEq,true_and]
    rintro w rfl
    exact ⟨by simp [spell],spelling _ _ _ h a⟩

theorem all_cnf (f : Formula) :
    let p := send (unary f) f
    (receive p = none ↔ ¬ finiteSAT f) ∧
    ∀ w, receive p = some w → w.length = unary f ∧ checks f w = true :=
  reconstruction _ _ (bound_index f)

end Word418

#print axioms Word418.occurs
#print axioms Word418.compact_ok
#print axioms Word418.step_ok
#print axioms Word418.step_sat
#print axioms Word418.descends
#print axioms Word418.end_signal
#print axioms Word418.exact_transfer
#print axioms Word418.complete
#print axioms Word418.frames
#print axioms Word418.spelling
#print axioms Word418.reconstruction
#print axioms Word418.all_cnf
