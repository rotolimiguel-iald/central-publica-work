import TGLExt.Residuo418.Pair
/- Separate what survives both sides, what is required only for a given
   bit, and tautologies. Clause order and repeated literals are allowed. -/
set_option autoImplicit false
set_option maxHeartbeats 2200000
namespace Word418
open Exist418 Basin418

def valid (f : Formula) (x : Word) := f.all (litOK x)
theorem valid_iff (f : Formula) (x : Word) : valid f x = true ↔ model f x :=
  List.all_eq_true

def freeAt (i : Nat) (f : Formula) :=
  f.filter fun c => !(hit i false c || hit i true c)

def wing (i : Nat) (b : Bool) (f : Formula) :=
  (f.filter fun c => !(hit i b c) && hit i (!b) c).map (cut [i])

theorem free_literal (i : Nat) (c : Clause)
    (a : hit i false c = false) (b : hit i true c = false) :
    cut [i] c = c := by
  apply List.filter_eq_self.mpr
  rintro ⟨j,v⟩ hv
  have e : j ≠ i := by
    rintro rfl
    have h : hit j v c = true := List.contains_iff_mem.mpr hv
    cases v <;> simp_all
  simp [e]

theorem split_at (i : Nat) (b : Bool) (f : Formula) (x : Word) :
    model f (put x i b) ↔ model (freeAt i f) x ∧ model (wing i b f) x := by
  rw [← fix_model]
  constructor
  · intro h
    constructor
    · intro c hc
      obtain ⟨m,e⟩ := List.mem_filter.mp hc
      simp only [Bool.not_eq_true',Bool.or_eq_false_iff] at e
      have a : hit i b c = false := by cases b; exact e.1; exact e.2
      have t := h (cut [i] c) (List.mem_map.mpr ⟨c,List.mem_filter.mpr ⟨m,by simp [a]⟩,rfl⟩)
      rwa [free_literal i c e.1 e.2] at t
    · intro c hc
      obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hc
      obtain ⟨m,e⟩ := List.mem_filter.mp hd
      exact h _ (List.mem_map.mpr ⟨d,List.mem_filter.mpr ⟨m,(Bool.and_eq_true_iff.mp e).1⟩,rfl⟩)
  · rintro ⟨u,v⟩ c hc
    obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hc
    obtain ⟨m,e⟩ := List.mem_filter.mp hd
    cases o : hit i (!b) d with
    | true => exact v _ (List.mem_map.mpr ⟨d,List.mem_filter.mpr ⟨m,by simp [o,e]⟩,rfl⟩)
    | false =>
      have z : hit i false d = false ∧ hit i true d = false := by
        cases b <;> simp_all
      rw [free_literal i d z.1 z.2]
      exact u d (List.mem_filter.mpr ⟨m,by simp [z]⟩)

def product (a b : Formula) : Formula :=
  a.flatMap fun c => b.map fun d => c ++ d

theorem product_ok (a b : Formula) (x : Word) :
    model (product a b) x ↔ model a x ∨ model b x := by
  constructor
  · intro h
    by_cases v : model a x
    · exact Or.inl v
    · right
      intro d hd
      apply Classical.byContradiction
      intro ne
      apply v
      intro c hc
      have e := h (c++d) (List.mem_flatMap.mpr ⟨c,hc,List.mem_map.mpr ⟨d,hd,rfl⟩⟩)
      have r : litOK x c = true ∨ litOK x d = true := by simpa [litOK] using e
      exact r.resolve_right ne
  · intro h l hl
    obtain ⟨c,hc,e⟩ := List.mem_flatMap.mp hl
    obtain ⟨d,hd,rfl⟩ := List.mem_map.mp e
    have r := Or.imp (fun a => a c hc) (fun b => b d hd) h
    simpa [litOK] using r

def image (i : Nat) (f : Formula) :=
  freeAt i f ++ product (wing i false f) (wing i true f)

theorem image_ok (i : Nat) (f : Formula) (x : Word) :
    model (image i f) x ↔ model f (put x i false) ∨ model f (put x i true) := by
  have app (a b : Formula) : model (a ++ b) x ↔ model a x ∧ model b x := by
    simp only [model,List.forall_mem_append]
  rw [image,app,product_ok,split_at,split_at,and_or_left]

structure Frame where
  pivot : Nat
  preferred : Bool
  tails : Formula
deriving Repr

def atBit (i : Nat) (b : Bool) (f : Formula) : Frame := ⟨i,b,wing i b f⟩
def pick (i : Nat) (f : Formula) := decide (unary (wing i true f) < unary (wing i false f))
def post (i : Nat) (f : Formula) := atBit i (pick i f) f
def restore (r : Frame) (x : Word) : Word :=
  put x r.pivot (if valid r.tails x then r.preferred else !r.preferred)

theorem restore_any (i : Nat) (b : Bool) (f : Formula) (x : Word) :
    model (image i f) x ↔ model f (restore (atBit i b f) x) := by
  simp only [restore,atBit,image_ok,split_at]
  have g (t : Bool) : valid (wing i t f) x = true ↔ model (wing i t f) x := valid_iff _ _
  cases b <;> split <;> simp only [g] at * <;> grind

theorem transfer (i : Nat) (f : Formula) (x : Word) :
    model (image i f) x ↔ model f (restore (post i f) x) :=
  restore_any _ _ _ _

end Word418

#print axioms Word418.valid_iff
#print axioms Word418.free_literal
#print axioms Word418.split_at
#print axioms Word418.product_ok
#print axioms Word418.image_ok
#print axioms Word418.restore_any
#print axioms Word418.transfer
