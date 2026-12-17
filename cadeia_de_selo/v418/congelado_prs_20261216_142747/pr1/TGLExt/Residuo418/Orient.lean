import TGLExt.Residuo418.Mirror
/- Orient every variable by its first occurrence, using the given clause
   and literal order. The action can flip all polarities at once. -/
set_option autoImplicit false
set_option maxHeartbeats 2000000
namespace Basin418
open Exist418

def paint (v : Word) (p : Nat × Bool) := (p.1, v p.1 == p.2)
def recolor (v : Word) (f : Formula) := f.map (List.map (paint v))
def convert (v x : Word) : Word := fun i => v i == x i

theorem convert_back (v x : Word) : convert v (convert v x) = x := by
  funext i
  unfold convert
  cases v i <;> cases x i <;> rfl

theorem painted_clause (v x : Word) (c : Clause) :
    litOK (convert v x) (c.map (paint v)) = litOK x c := by
  induction c with
  | nil => rfl
  | cons p c ih =>
    have b : (convert v x (paint v p).1 == (paint v p).2) = (x p.1 == p.2) := by
      change ((v p.1 == x p.1) == (v p.1 == p.2)) = _
      cases v p.1 <;> cases x p.1 <;> cases p.2 <;> rfl
    simp only [litOK,List.map_cons,List.any_cons] at *
    rw [b,ih]

theorem painted_model (v x : Word) (f : Formula) :
    model (recolor v f) (convert v x) ↔ model f x := by
  simp only [model,recolor,List.forall_mem_map,painted_clause]

theorem painted_name (v : Word) (f : Formula) : finiteSAT (recolor v f) ↔ finiteSAT f := by
  rw [name_iff,name_iff]
  constructor
  · rintro ⟨x,h⟩
    refine ⟨convert v x,(painted_model v _ f).mp ?_⟩
    rwa [convert_back]
  · rintro ⟨x,h⟩
    exact ⟨_,(painted_model v x f).mpr h⟩

def refSign (i : Nat) : Clause → Bool
  | [] => true
  | p::c => if p.1 = i then p.2 else refSign i c

def reference (f : Formula) : Word := fun i => refSign i f.flatten
def orient (f : Formula) := recolor (reference f) f

theorem first_sign (v : Word) (p : Nat × Bool) (c : Clause) (h : p ∈ c) :
    refSign p.1 (c.map (paint v)) = (v p.1 == refSign p.1 c) := by
  induction c with
  | nil => simp at h
  | cons q c ih =>
    by_cases e : q.1 = p.1
    · simp [paint,refSign,e]
    · have m : p ∈ c := (List.mem_cons.mp h).resolve_left (fun a => e (congrArg Prod.fst a.symm))
      simpa only [List.map_cons,refSign,paint,if_neg e] using ih m

theorem orient_invariant (v : Word) (f : Formula) :
    orient (recolor v f) = orient f := by
  have eq : (recolor v f).flatten = f.flatten.map (paint v) := by
    induction f with
    | nil => rfl
    | cons c f ih =>
      unfold recolor at *
      simp only [List.map_cons,List.flatten_cons,List.map_append,ih]
  unfold orient
  rw [show ∀ w g, recolor w g = g.map (List.map (paint w)) from fun _ _ => rfl,
      show recolor (reference f) f = f.map (List.map (paint (reference f))) from rfl]
  change ((f.map (List.map (paint v))).map _) = _
  rw [List.map_map]
  apply List.map_congr_left
  intro c hc
  simp only [Function.comp_apply,List.map_map]
  apply List.map_congr_left
  intro p hp
  have r : reference (recolor v f) p.1 = (v p.1 == reference f p.1) := by
    unfold reference
    rw [eq]
    exact first_sign v p _ (List.mem_flatten.mpr ⟨c,hc,hp⟩)
  simp only [Function.comp_apply,paint,r]
  cases v p.1 <;> cases reference f p.1 <;> cases p.2 <;> rfl

theorem orient_flip (i : Nat) (f : Formula) : orient (conjugate i f) = orient f := by
  have a : conjugate i f = recolor (fun j => !(j == i)) f := by
    have b : conjLit i = paint (fun j => !(j == i)) := by
      funext p
      rcases p with ⟨j,s⟩
      by_cases e : j = i <;> cases s <;> simp [paint,conjLit,e]
    simp [conjugate,recolor,b]
  rw [a,orient_invariant]

theorem colors_size (v : Word) (f : Formula) : unary (recolor v f) = unary f := by
  simp [unary,recolor,List.map_map,Function.comp_def,paint]

theorem colors_low (v : Word) (f : Formula) (h : List Nat) (a : low h f) :
    low h (recolor v f) := by
  intro c hc
  obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hc
  have u : (cut h (d.map (paint v))).length = (cut h d).length := by
    clear hc hd
    induction d with
    | nil => rfl
    | cons p d ih =>
      unfold cut at *
      have ep : (paint v p).1 = p.1 := rfl
      simp only [List.map_cons,List.filter_cons,ep]
      split
      · exact congrArg Nat.succ ih
      · exact ih
  rw [u]
  exact a _ hd

theorem cut_subset (x : Word) (f : Formula) (t : Nat) : findCut x f t ⊆ f := by
  induction t with
  | zero => exact fun _ h => h
  | succ t ih =>
    rw [findCut]
    split
    · exact fun _ h => (List.mem_filter.mp h).1
    · exact ih

end Basin418

#print axioms Basin418.convert_back
#print axioms Basin418.painted_clause
#print axioms Basin418.painted_model
#print axioms Basin418.painted_name
#print axioms Basin418.first_sign
#print axioms Basin418.orient_invariant
#print axioms Basin418.orient_flip
#print axioms Basin418.colors_size
#print axioms Basin418.colors_low
#print axioms Basin418.cut_subset
