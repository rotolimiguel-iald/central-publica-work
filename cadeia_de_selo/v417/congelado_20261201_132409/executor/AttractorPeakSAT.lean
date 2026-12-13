import TGLExt.TheGreatAttractor
import TGLExt.AContagemEACarga

set_option autoImplicit false

namespace GoalPNP.AttractorPeakSAT

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga

noncomputable section

variable {n m : ℕ} (φ : CNF n) (e : Fin m ≃ (Fin n → Bool))

def energy (i : Fin m) : ℝ := custoCNF φ (e i)

theorem energy_nonneg (i : Fin m) : 0 ≤ energy φ e i := Nat.cast_nonneg _

private theorem solution_iff : SAT φ ↔ ∃ i, energy φ e i = 0 := by
  rw [sat_e_existir_custo_zero]
  constructor
  · rintro ⟨a,ha⟩
    exact ⟨e.symm a,by simp [energy,ha]⟩
  · rintro ⟨i,hi⟩
    exact ⟨e i,by simpa [energy] using hi⟩

/-- Input-dependent zero-energy sector of the finite-face dynamics. -/
theorem projected_read (β t : ℝ) :
    observerProj (energy φ e) (diagFlow β (energy φ e) t (fun _ => 1)) ≠ 0 ↔ SAT φ := by
  rw [judgment_of_correspondence, solution_iff φ e]
  constructor
  · contrapose!
    intro h
    funext i
    simp [observerProj,h i]
  · rintro ⟨i,hi⟩ h
    have bad := congrFun h i
    simp [observerProj, hi] at bad

theorem limit_coordinate {β : ℝ} (hβ : 0 < β) (i : Fin m) :
    Filter.Tendsto (fun t => diagFlow β (energy φ e) t (fun _ => 1) i) Filter.atTop
      (nhds (observerProj (energy φ e) (fun _ => 1) i)) :=
  (the_great_attractor hβ _ (energy_nonneg φ e)).1 _ i

def peak (β t : ℝ) : ℝ :=
  Finset.univ.sup' ⟨e.symm (fun _ => false),Finset.mem_univ _⟩
    (diagFlow β (energy φ e) t (fun _ => 1))

/-- At one fixed positive load, the unnormalized peak has a dimension-independent decision gap. -/
theorem peak_separation (β t : ℝ) (pos : 0 ≤ t * β) :
    (SAT φ → peak φ e β t = 1) ∧ (¬ SAT φ → peak φ e β t ≤ Real.exp (-(t*β))) := by
  constructor
  · intro sat
    obtain ⟨i,hi⟩ := (solution_iff φ e).mp sat
    apply le_antisymm
    · apply Finset.sup'_le
      intro j _
      have bound := mul_nonneg pos (energy_nonneg φ e j)
      simp only [diagFlow, mul_one]
      apply Real.exp_le_one_iff.mpr
      linarith
    · have h := Finset.le_sup' (f := diagFlow β (energy φ e) t (fun _ => 1))
        (Finset.mem_univ i)
      simpa only [diagFlow,hi,mul_zero,neg_zero,Real.exp_zero,mul_one,peak] using h
  · intro unsat
    apply Finset.sup'_le
    intro i _
    have ne : custoCNF φ (e i) ≠ 0 := fun h =>
      unsat ((sat_e_existir_custo_zero φ).mpr ⟨e i,h⟩)
    have one : (1:ℝ) ≤ energy φ e i := by
      unfold energy
      exact_mod_cast Nat.one_le_iff_ne_zero.mpr ne
    have bound := mul_le_mul_of_nonneg_left one pos
    simp only [diagFlow,mul_one]
    apply Real.exp_le_exp.mpr
    linarith

/-- A constant absolute precision suffices when applied to this particular global statistic. -/
theorem half_nat_read (β t v : ℝ) (charge : t * β = 1/2)
    (accuracy : |v - peak φ e β t| < 1/6) :
    (5/6 < v) ↔ SAT φ := by
  obtain ⟨yes,no⟩ := peak_separation φ e β t (by rw [charge]; norm_num)
  have bound : Real.exp (-(t*β)) ≤ 2/3 := by
    rw [charge,Real.exp_neg,inv_eq_one_div,div_le_iff₀ (Real.exp_pos _)]
    linarith [Real.add_one_le_exp ((1:ℝ)/2)]
  obtain ⟨lo,hi⟩ := abs_lt.mp accuracy
  constructor
  · intro h
    by_contra hn
    have := (no hn).trans bound
    linarith
  · intro h
    rw [yes h] at lo
    linarith

/-- The true empty conjunction and the false conjunction with one empty clause differ
by a strictly positive scale at every finite time when initialized at unit amplitude. -/
theorem same_ray (β t : ℝ) :
    diagFlow β (energy ([[]] : CNF n) e) t (fun _ => 1) =
      Real.exp (-(t*β)) • diagFlow β (energy ([] : CNF n) e) t (fun _ => 1) := by
  funext i
  simp [diagFlow,energy,custoCNF,satisfeita]

theorem ray_only_read_fails (β t : ℝ) (read : (Fin m → ℝ) → Bool)
    (invariant : ∀ (c : ℝ), 0 < c → ∀ x, read (c • x) = read x) :
    ¬ ∀ p : CNF n, read (diagFlow β (energy p e) t (fun _ => 1)) = true ↔ SAT p := by
  intro spec
  have yes : SAT ([] : CNF n) := ⟨fun _ => false, by simp⟩
  have no : ¬ SAT ([[]] : CNF n) := by simp [SAT, satisfeita]
  apply no
  apply (spec [[]]).mp
  rw [same_ray e β t, invariant _ (Real.exp_pos _), (spec []).mpr yes]

end
end GoalPNP.AttractorPeakSAT

#print axioms GoalPNP.AttractorPeakSAT.projected_read
#print axioms GoalPNP.AttractorPeakSAT.limit_coordinate
#print axioms GoalPNP.AttractorPeakSAT.peak_separation
#print axioms GoalPNP.AttractorPeakSAT.half_nat_read
#print axioms GoalPNP.AttractorPeakSAT.same_ray
#print axioms GoalPNP.AttractorPeakSAT.ray_only_read_fails
