import AttractorPeakTape
import Mathlib.Analysis.Complex.ExponentialBounds

set_option autoImplicit false

namespace GoalPNP.FinitePeakDigit

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga
open AttractorPeakSAT

variable {n m : ℕ}

/-- Enumerate subformulas obtained by deleting at most the given number of clause
occurrences. Equal clauses in different positions may give the same subquery. -/
def variants : (j : ℕ) → CNF n → List (CNF n)
  | 0, p => [p]
  | _+1, [] => [[]]
  | j+1, c :: p => (variants (j+1) p).map (c :: ·) ++ variants j p

theorem mem_variants (p s : CNF n) (j : ℕ) : s ∈ variants j p ↔
    s.Sublist p ∧ p.length ≤ s.length + j := by
  induction p generalizing s j with
  | nil => cases j <;> simp [variants]
  | cons c p ih =>
    cases j with
    | zero =>
      simp only [variants,List.mem_singleton,Nat.add_zero]
      constructor
      · rintro rfl; exact ⟨List.Sublist.refl _,le_rfl⟩
      · rintro ⟨hs,hlen⟩; exact hs.eq_of_length_le hlen
    | succ j =>
      constructor
      · intro hs
        rcases List.mem_append.mp hs with hm | hm
        · obtain ⟨t,ht,rfl⟩ := List.mem_map.mp hm
          obtain ⟨sl,len⟩ := (ih t (j+1)).mp ht
          exact ⟨sl.cons_cons c,by simp only [List.length_cons]; omega⟩
        · obtain ⟨sl,len⟩ := (ih s j).mp hm
          exact ⟨sl.cons c,by simp only [List.length_cons]; omega⟩
      · rintro ⟨hs,hlen⟩
        cases hs with
        | cons _ h =>
          apply List.mem_append_right
          exact (ih _ j).mpr ⟨h,by simp only [List.length_cons] at hlen; omega⟩
        | cons_cons _ h =>
          apply List.mem_append_left
          exact List.mem_map.mpr ⟨_,(ih _ (j+1)).mpr
            ⟨h,by simp only [List.length_cons] at hlen; omega⟩,rfl⟩

theorem variants_length (p : CNF n) (j : ℕ) :
    (variants j p).length ≤ (p.length + 1)^j := by
  induction p generalizing j with
  | nil => cases j <;> simp [variants]
  | cons c p ih =>
    cases j with
    | zero => simp [variants]
    | succ j =>
      simp only [variants, List.length_append, List.length_map, List.length_cons]
      have a := ih (j+1)
      have b := ih j
      have h := Nat.pow_le_pow_left (show p.length + 1 ≤ p.length + 1 + 1 by omega) j
      calc
        _ ≤ (p.length+1)^(j+1) + (p.length+1)^j := Nat.add_le_add a b
        _ = (p.length+1)^j * (p.length+1+1) := by ring
        _ ≤ (p.length+1+1)^j * (p.length+1+1) := Nat.mul_le_mul_right _ h
        _ = _ := (pow_succ _ _).symm

private theorem variants_at (p : CNF n) (x : Fin n → Bool) (j : ℕ) :
    (∃ s ∈ variants j p, custoCNF s x = 0) ↔ custoCNF p x ≤ j := by
  induction p generalizing j with
  | nil => cases j <;> simp [variants, custoCNF]
  | cons c p ih =>
    cases j with
    | zero => simp [variants]
    | succ j =>
      have split : (∃ s ∈ variants (j+1) (c :: p), custoCNF s x = 0) ↔
          (satisfeita c x = true ∧ ∃ s ∈ variants (j+1) p, custoCNF s x = 0)
          ∨ (∃ s ∈ variants j p, custoCNF s x = 0) := by
        constructor
        · rintro ⟨s,hs,hz⟩
          rcases List.mem_append.mp hs with hm | hm
          · obtain ⟨t,ht,rfl⟩ := List.mem_map.mp hm
            cases e : satisfeita c x <;> simp [custoCNF_cons,e] at hz
            exact Or.inl ⟨rfl,t,ht,hz⟩
          · exact Or.inr ⟨s,hm,hz⟩
        · rintro (⟨hc,s,hs,hz⟩ | ⟨s,hs,hz⟩)
          · exact ⟨c::s,List.mem_append_left _ (List.mem_map.mpr ⟨s,hs,rfl⟩),
              by simp [custoCNF_cons,hc,hz]⟩
          · exact ⟨s,List.mem_append_right _ hs,hz⟩
      rw [split, ih, ih, custoCNF_cons]
      cases hc : satisfeita c x
      · simp
      · simp; omega

theorem variants_sat (p : CNF n) (j : ℕ) :
    (∃ s ∈ variants j p, SAT s) ↔ ∃ x, custoCNF p x ≤ j := by
  constructor
  · rintro ⟨s,hs,h⟩
    obtain ⟨x,hx⟩ := (sat_e_existir_custo_zero s).mp h
    exact ⟨x,(variants_at p x j).mp ⟨s,hs,hx⟩⟩
  · rintro ⟨x,h⟩
    obtain ⟨s,hs,hx⟩ := (variants_at p x j).mpr h
    exact ⟨s,hs,(sat_e_existir_custo_zero s).mpr ⟨x,hx⟩⟩

private theorem represented (p : CNF n) : ∃ k : ℕ, ∃ x, custoCNF p x = k :=
  ⟨_,(fun _ => false),rfl⟩

noncomputable def minimum (p : CNF n) : ℕ := Nat.find (represented p)

private theorem attaining (p : CNF n) : ∃ x, custoCNF p x = minimum p :=
  Nat.find_spec (represented p)

private theorem lower (p : CNF n) (x : Fin n → Bool) : minimum p ≤ custoCNF p x :=
  Nat.find_min' (represented p) ⟨x,rfl⟩

theorem peak_at_half (p : CNF n) (e : Fin m ≃ (Fin n → Bool)) (β t : ℝ)
    (charge : t*β = 1/2) :
    peak p e β t = Real.exp (-(1/2 : ℝ)) ^ minimum p := by
  rw [← Real.exp_nat_mul]
  apply le_antisymm
  · apply Finset.sup'_le
    intro i _
    simp only [diagFlow, energy, mul_one, charge]
    apply Real.exp_le_exp.mpr
    have h : (minimum p : ℝ) ≤ custoCNF p (e i) := by exact_mod_cast lower p (e i)
    linarith
  · obtain ⟨x,hx⟩ := attaining p
    have h := Finset.le_sup' (f := diagFlow β (energy p e) t (fun _ => 1))
      (Finset.mem_univ (e.symm x))
    have he : diagFlow β (energy p e) t (fun _ => 1) (e.symm x) =
        Real.exp ((minimum p : ℝ) * (-(1/2 : ℝ))) := by
      simp only [diagFlow, energy, e.apply_symm_apply, hx, charge, mul_one]
      congr 1
      ring
    rw [he] at h
    exact h

def digitFrom (ask : CNF n → Bool) (p : CNF n) : Fin 5 :=
  if (variants 0 p).any ask then 4 else
  if (variants 1 p).any ask then 2 else
  if (variants 3 p).any ask then 1 else 0

private def level (k : ℕ) : Fin 5 :=
  if k = 0 then 4 else if k ≤ 1 then 2 else if k ≤ 3 then 1 else 0

theorem calls_bound (p : CNF n) :
    (variants 0 p).length + (variants 1 p).length + (variants 3 p).length ≤
      1 + (p.length + 1) + (p.length + 1)^3 := by
  simpa using Nat.add_le_add (Nat.add_le_add (variants_length p 0) (variants_length p 1))
    (variants_length p 3)

private theorem digit_level (ask : CNF n → Bool) (correct : ∀ s, ask s = true ↔ SAT s) (p : CNF n) :
    digitFrom ask p = level (minimum p) := by
  have iff_at (j : ℕ) : (variants j p).any ask = true ↔ minimum p ≤ j := by
    rw [List.any_eq_true]
    simp only [correct]
    rw [variants_sat]
    constructor
    · rintro ⟨x,h⟩; exact (lower p x).trans h
    · intro h; obtain ⟨x,hx⟩ := attaining p; exact ⟨x,hx ▸ h⟩
  simp [digitFrom, level, iff_at]

private theorem numeric (k : ℕ) :
    |((level k).val : ℝ)/4 - Real.exp (-(1/2 : ℝ))^k| < 1/6 := by
  let b := Real.exp (-(1/2 : ℝ))
  have bp : 0 < b := Real.exp_pos _
  have prod : b^2 * Real.exp 1 = 1 := by
    dsimp [b]
    rw [sq, ← Real.exp_add, ← Real.exp_add]
    norm_num
  have leE : Real.exp 1 < 11/4 := by linarith [Real.exp_one_lt_d9]
  have geE : 13/5 < Real.exp 1 := by linarith [Real.exp_one_gt_d9]
  have lo : (3:ℝ)/5 ≤ b := by
    have h := mul_lt_mul_of_pos_left leE (sq_pos_of_pos bp)
    by_contra! hsmall
    have hsq := (sq_lt_sq₀ bp.le (by norm_num : (0:ℝ) ≤ 3/5)).mpr hsmall
    nlinarith
  have hi : b ≤ 5/8 := by
    have h := mul_lt_mul_of_pos_left geE (sq_pos_of_pos bp)
    by_contra! hbig
    have hsq := (sq_lt_sq₀ (by norm_num : (0:ℝ) ≤ 5/8) bp.le).mpr hbig
    nlinarith
  have hlo (i : ℕ) := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 3/5) lo i
  have hhi (i : ℕ) := pow_le_pow_left₀ bp.le hi i
  change |((level k).val : ℝ)/4 - b^k| < 1/6
  rw [abs_lt]
  by_cases small : k ≤ 3
  · interval_cases k <;> norm_num [level] at * <;> constructor <;>
      first | linarith [hlo 0,hhi 0] | linarith [hlo 1,hhi 1] |
              linarith [hlo 2,hhi 2] | linarith [hlo 3,hhi 3]
  · have tail : b^k ≤ b^4 := pow_le_pow_of_le_one bp.le (hi.trans (by norm_num)) (by omega)
    have high := hhi 4
    have positive := pow_pos bp k
    have h₀ : k ≠ 0 := by omega
    have h₁ : ¬k ≤ 1 := by omega
    norm_num [level,h₀,h₁,small] at *
    constructor <;> linarith

/-- Finite constant-precision statistic made only from SAT subqueries. The
polynomial bound on their number is independent of the cost of answering each. -/
theorem accuracy (ask : CNF n → Bool) (correct : ∀ s, ask s = true ↔ SAT s)
    (p : CNF n) (e : Fin m ≃ (Fin n → Bool)) (β t : ℝ) (charge : t*β = 1/2) :
    |((digitFrom ask p).val : ℝ)/4 - peak p e β t| < 1/6 := by
  rw [digit_level ask correct, peak_at_half p e β t charge]
  exact numeric (minimum p)

/-- Concrete reference digit. This fallback uses the finite decision procedure
inside a SAT subquery. A polynomial query count does not bound that procedure. -/
def digit (p : CNF n) : Fin 5 :=
  digitFrom (fun s => decide (∃ x, custoCNF s x = 0)) p

theorem digit_accuracy (p : CNF n) (e : Fin m ≃ (Fin n → Bool)) (β t : ℝ)
    (charge : t*β = 1/2) : |((digit p).val : ℝ)/4 - peak p e β t| < 1/6 := by
  apply accuracy
  · intro s; simpa only [decide_eq_true_eq] using (sat_e_existir_custo_zero s).symm
  · exact charge

open TGLExt.PonteCookLevin

def rawDigit (p : FormulaCrua) : Fin 5 := digit (paraCNF p)

theorem raw_accuracy (c : TGLCoupling) (p : FormulaCrua) :
    |((rawDigit p).val : ℝ)/4 - AttractorPeakTape.rawPeak c p| < 1/6 :=
  digit_accuracy (paraCNF p) _ _ _ (AttractorPeakTape.halfTime_charge c)

end GoalPNP.FinitePeakDigit

#print axioms GoalPNP.FinitePeakDigit.variants_sat
#print axioms GoalPNP.FinitePeakDigit.mem_variants
#print axioms GoalPNP.FinitePeakDigit.calls_bound
#print axioms GoalPNP.FinitePeakDigit.accuracy
#print axioms GoalPNP.FinitePeakDigit.raw_accuracy
