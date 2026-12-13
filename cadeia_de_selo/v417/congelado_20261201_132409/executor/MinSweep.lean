import Mathlib.Data.List.FinRange
import Mathlib.Logic.Function.Basic
import Mathlib.Order.MinMax

set_option autoImplicit false

namespace GoalPNP.MinSweep

variable {n : ℕ} {F : Type}

/-- Apply each binary elimination step once, in the supplied order. -/
def sweep (pivot : Fin n → F → F) (vs : List (Fin n)) (f : F) : F :=
  vs.foldl (fun current v => pivot v current) f

variable (score : F → (Fin n → Bool) → ℕ) (pivot : Fin n → F → F)
variable (law : ∀ v f x, score (pivot v f) x =
  min (score f (Function.update x v false)) (score f (Function.update x v true)))

include law

/-- Every threshold is reached exactly when an assignment extending the fixed
coordinates reaches it. Repeated pivots and an empty sweep are allowed. -/
theorem threshold (vs : List (Fin n)) (f : F) (x : Fin n → Bool) (k : ℕ) :
    score (sweep pivot vs f) x ≤ k ↔
      ∃ y, (∀ i, i ∉ vs → y i = x i) ∧ score f y ≤ k := by
  induction vs generalizing f x with
  | nil =>
    change score f x ≤ k ↔ _
    constructor
    · exact fun h => ⟨x, fun _ _ => rfl, h⟩
    · rintro ⟨y, agree, h⟩
      have same : y = x := funext (fun i => agree i List.not_mem_nil)
      simpa only [same] using h
  | cons v vs ih =>
    change score (sweep pivot vs (pivot v f)) x ≤ k ↔ _
    rw [ih]
    constructor
    · rintro ⟨y, agree, h⟩
      have extend (b : Bool) (i : Fin n) (hi : i ∉ v :: vs) :
          (Function.update y v b) i = x i := by
        simp only [List.mem_cons, not_or] at hi
        exact (Function.update_of_ne hi.1 b y).trans (agree i hi.2)
      rw [law, min_le_iff] at h
      exact h.elim (fun lo => ⟨_, extend false, lo⟩) (fun hi => ⟨_, extend true, hi⟩)
    · rintro ⟨y, agree, h⟩
      let z := Function.update y v (x v)
      have outside (i : Fin n) (hi : i ∉ vs) : z i = x i := by
        by_cases e : i = v
        · subst i
          exact Function.update_self ..
        · exact (Function.update_of_ne e _ y).trans (agree i (by simpa [e] using hi))
      have restore : Function.update z v (y v) = y := by
        funext i
        by_cases e : i = v
        · subst i
          exact Function.update_self ..
        · rw [Function.update_of_ne e, show z i = y i from Function.update_of_ne e _ y]
      refine ⟨z, outside, ?_⟩
      rw [law, min_le_iff]
      have choice : score f (Function.update z v (y v)) ≤ k := by
        rw [restore]
        exact h
      cases bit : y v with
      | false => exact Or.inl (by simpa only [bit] using choice)
      | true => exact Or.inr (by simpa only [bit] using choice)

theorem optimum (f : F) :
    let k := score (sweep pivot (List.finRange n) f) (fun _ => false)
    (∀ y, k ≤ score f y) ∧ ∃ y, score f y = k := by
  dsimp only
  let k := score (sweep pivot (List.finRange n) f) (fun _ => false)
  have complete (b : ℕ) : k ≤ b ↔ ∃ y, score f y ≤ b := by
    simpa [k] using threshold score pivot law (List.finRange n) f (fun _ => false) b
  have lower (y : Fin n → Bool) : k ≤ score f y :=
    (complete _).mpr ⟨y, le_rfl⟩
  obtain ⟨w, hw⟩ := (complete k).mp le_rfl
  exact ⟨lower, w, le_antisymm hw (lower w)⟩

end GoalPNP.MinSweep

#print axioms GoalPNP.MinSweep.threshold
#print axioms GoalPNP.MinSweep.optimum
