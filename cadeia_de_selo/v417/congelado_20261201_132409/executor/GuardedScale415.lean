import TGLExt.AContagemEACarga
import TGLExt.LeiDoDiminuto
import TGLExt.PonteCookLevin
import TGLExt.SeletorCompartilhado

set_option autoImplicit false

namespace GoalPNP.GuardedScale415

open TGLExt.TraducaoTuring TGLExt.LeiDoDiminuto TGLExt.AContagemEACarga
open IALD.ParPonderado IALD.SeletorCompartilhado

/-- The fresh selector at index zero disables every clause when true. -/
def guarded {n : ℕ} (φ : CNF n) : CNF (n+1) := φ.map (guardClause true)

theorem guarded_cost {n : ℕ} (φ : CNF n) (b : Bool) (x : Fin n → Bool) :
    custoCNF (guarded φ) (Fin.cases b x) = if b then 0 else custoCNF φ x := by
  cases b <;> simp [guarded, custoCNF, List.countP_map, Function.comp_def, clause_read]

theorem guarded_pair {n : ℕ} (φ : CNF n) (x : Fin n → Bool) :
    pairAt (guarded φ) meioTom x = (meioTom ^ custoCNF φ x, 1) := by
  simp [pairAt, guarded_cost]

theorem squared_scale {n : ℕ} (φ : CNF n) (x : Fin n → Bool) :
    (pack (pairAt (guarded φ) meioTom x)).1 ^ 2 = 1 + (meioTom ^ custoCNF φ x) ^ 2 := by
  rw [guarded_pair]
  change Real.sqrt ((meioTom ^ custoCNF φ x) ^ 2 + 1^2) ^ 2 = _
  rw [Real.sq_sqrt (by positivity)]
  ring

theorem meioTom_square : meioTom ^ 2 = Real.exp (-1) := by
  rw [pow_two, meioTom, ← Real.exp_add]
  congr 1
  ring

theorem meioTom_square_le_half : meioTom ^ 2 ≤ (1:ℝ)/2 := by
  rw [meioTom_square, Real.exp_neg, inv_eq_one_div]
  apply one_div_le_one_div_of_le (by norm_num)
  have h := Real.add_one_le_exp (1:ℝ)
  linarith

theorem scale_threshold {n : ℕ} (φ : CNF n) (x : Fin n → Bool) :
    (3:ℝ)/2 < (pack (pairAt (guarded φ) meioTom x)).1 ^ 2 ↔ custoCNF φ x = 0 := by
  rw [squared_scale]
  cases h : custoCNF φ x with
  | zero => norm_num
  | succ k =>
    have hp : meioTom ^ (k+1) ≤ meioTom := by
      rw [pow_succ]
      simpa only [one_mul] using mul_le_mul_of_nonneg_right
        (pow_le_one₀ meioTom_pos.le meioTom_lt_one.le (n := k)) meioTom_pos.le
    have hs := pow_le_pow_left₀ (pow_nonneg meioTom_pos.le (k+1)) hp 2
    have hb := meioTom_square_le_half
    constructor
    · intro hg; linarith
    · intro hz; contradiction

/-- A Boolean test on a given context, using only literals and clauses on the input. -/
theorem scale_test_on_context {n : ℕ} (φ : CNF n) (x : Fin n → Bool) :
    (3:ℝ)/2 < (pack (pairAt (guarded φ) meioTom x)).1 ^ 2 ↔
      φ.all (fun C => satisfeita C x) = true := by
  rw [scale_threshold, custoCNF_zero_sse, List.all_eq_true]

/-- The threshold is independent of arity, formula size and assignment. The existential
over contexts is exactly the remaining search required for SAT. -/
theorem sat_iff_scale {n : ℕ} (φ : CNF n) :
    SAT φ ↔ ∃ x : Fin n → Bool, (3:ℝ)/2 < (pack (pairAt (guarded φ) meioTom x)).1 ^ 2 := by
  simp only [sat_e_existir_custo_zero, scale_threshold]

/-- A fixed absolute error suffices if the squared scale of this context is supplied.
In a satisfying context it is 2. In every other context it is at most 3/2. -/
theorem estimate_on_context {n : ℕ} (φ : CNF n) (x : Fin n → Bool) {y : ℝ}
    (error : |y - (pack (pairAt (guarded φ) meioTom x)).1 ^ 2| < 1/4) :
    (7:ℝ)/4 < y ↔ custoCNF φ x = 0 := by
  obtain ⟨lower, upper⟩ := abs_lt.mp error
  by_cases h : custoCNF φ x = 0
  · have hs : (pack (pairAt (guarded φ) meioTom x)).1 ^ 2 = 2 := by
      rw [squared_scale, h]; norm_num
    exact ⟨fun _ => h, fun _ => by linarith⟩
  · have hs := le_of_not_gt (fun high => h ((scale_threshold φ x).mp high))
    exact ⟨fun high => by linarith, fun zero => (h zero).elim⟩

open TGLExt.PonteCookLevin (FormulaCrua SATcru paraCNF nomesDaFita sat_cru_sse_sat)

theorem raw_sat_iff_scale (p : FormulaCrua) :
    SATcru p ↔ ∃ x : Fin (nomesDaFita p) → Bool,
      (3:ℝ)/2 < (pack (pairAt (guarded (paraCNF p)) meioTom x)).1 ^ 2 :=
  (sat_cru_sse_sat p).trans (sat_iff_scale (paraCNF p))

end GoalPNP.GuardedScale415

#print axioms GoalPNP.GuardedScale415.guarded_pair
#print axioms GoalPNP.GuardedScale415.squared_scale
#print axioms GoalPNP.GuardedScale415.meioTom_square_le_half
#print axioms GoalPNP.GuardedScale415.scale_test_on_context
#print axioms GoalPNP.GuardedScale415.sat_iff_scale
#print axioms GoalPNP.GuardedScale415.estimate_on_context
#print axioms GoalPNP.GuardedScale415.raw_sat_iff_scale
