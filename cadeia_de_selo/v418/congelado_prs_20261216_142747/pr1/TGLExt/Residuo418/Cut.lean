import Mathlib
/- A 2-CNF cut. The left letters are x_i and the right letters are y_i.
   Clauses x_i OR y_i and y_i OR y_j (i != j). All 2^n prefix rows
   are different. The full matrix factors through n+1 coordinates.
   Existential projection needs just one of the rows. -/
set_option autoImplicit false
set_option maxHeartbeats 2300000
noncomputable section
namespace Basin418

abbrev Side (n : ℕ) := Fin n → Bool
variable {n : ℕ}

def legal (y : Side n) := ∀ i j, y i = false → y j = false → i = j
def accepts (x y : Side n) := legal y ∧ ∀ i, x i = true ∨ y i = true
def hole (i : Fin n) : Side n := fun j => !(j == i)
def allOn (n : ℕ) : Side n := fun _ => true

theorem hole_reads (x : Side n) (i : Fin n) : accepts x (hole i) ↔ x i = true := by
  constructor
  · intro h
    simpa [hole] using h.2 i
  · intro h
    constructor
    · intro a b ha hb
      simp [hole] at ha hb
      exact ha.trans hb.symm
    · intro j
      by_cases e : j = i
      · exact Or.inl (e.symm ▸ h)
      · exact Or.inr (by simp [hole,e])

theorem maximum_row (y : Side n) :
    ((∃ x : Side n, accepts x y) ↔ accepts (allOn n) y) ∧
    (accepts (allOn n) y ↔ legal y) :=
  ⟨⟨fun h => ⟨h.choose_spec.1,fun _ => Or.inl rfl⟩, fun h => ⟨_,h⟩⟩,
    ⟨And.left, fun h => ⟨h,fun _ => Or.inl rfl⟩⟩⟩

open Classical in
def kernelCut (n : ℕ) : Matrix (Side n) (Side n) ℚ :=
  Matrix.of fun x y => if accepts x y then 1 else 0

theorem rows_distinct (n : ℕ) : Function.Injective (fun x => kernelCut n x) := by
  intro x z h
  funext i
  have q := congrFun h (hole i)
  simp only [kernelCut,Matrix.of_apply,hole_reads] at q
  cases a : x i <;> cases b : z i <;> simp [a,b] at q ⊢

theorem many_images (n : ℕ) :
    (Finset.univ.image fun x => kernelCut n x).card = 2^n := by
  rw [Finset.card_image_of_injective _ (rows_distinct n)]
  simp [Side,Fintype.card_fun]

def sample : Option (Fin n) → Side n
  | none => allOn n
  | some i => hole i

theorem code_exists (y : Side n) (h : legal y) : ∃ k, sample k = y := by
  by_cases a : ∃ i, y i = false
  · obtain ⟨i,hi⟩ := a
    refine ⟨some i,?_⟩
    funext j
    by_cases e : j = i
    · subst j; simp [sample,hole,hi]
    · have t : y j ≠ false := fun m => e (h j i m hi)
      simp [sample,hole,e,t]
  · refine ⟨none,?_⟩
    funext i
    have t : y i ≠ false := fun e => a ⟨i,e⟩
    simp [sample,allOn,t]

def leftFactor (n : ℕ) : Matrix (Side n) (Option (Fin n)) ℚ :=
  Matrix.of fun x k => kernelCut n x (sample k)

open Classical in
def rightFactor (n : ℕ) : Matrix (Option (Fin n)) (Side n) ℚ :=
  Matrix.of fun k y => if h : legal y then
    (if k = (code_exists y h).choose then 1 else 0) else 0

theorem factorized (n : ℕ) : kernelCut n = leftFactor n * rightFactor n := by
  ext x y
  by_cases h : legal y
  · simp [Matrix.mul_apply,leftFactor,rightFactor,h,(code_exists y h).choose_spec]
  · have t : ¬ accepts x y := fun u => h u.1
    simp [Matrix.mul_apply,rightFactor,kernelCut,t,h]

theorem small_rank (n : ℕ) : (kernelCut n).rank ≤ n+1 := by
  rw [factorized]
  exact (Matrix.rank_mul_le_left _ _).trans (by simpa using (Matrix.rank_le_card_width (leftFactor n)))

theorem three_measures (n : ℕ) :
    (Finset.univ.image fun x => kernelCut n x).card = 2^n ∧
    (kernelCut n).rank ≤ n+1 ∧
    ∀ y : Side n, (∃ x, accepts x y) ↔ accepts (allOn n) y :=
  ⟨many_images n,small_rank n,fun y => (maximum_row y).1⟩

end Basin418
end

#print axioms Basin418.hole_reads
#print axioms Basin418.maximum_row
#print axioms Basin418.rows_distinct
#print axioms Basin418.many_images
#print axioms Basin418.code_exists
#print axioms Basin418.factorized
#print axioms Basin418.small_rank
#print axioms Basin418.three_measures
