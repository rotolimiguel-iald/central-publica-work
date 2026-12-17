import TGLExt.Verbo418.Margin
set_option autoImplicit false
set_option maxHeartbeats 2500000
noncomputable section
namespace Gap418
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Finset
variable {n : ℕ}

def mass (φ : CNF n) (t : ℝ) := ∑ x : Fin n → Bool, t^custoCNF φ x
def retention (φ : CNF n) (t a : ℝ) := mass φ (t*a) / mass φ t

theorem mass_pos (φ : CNF n) {t : ℝ} (ht : 0 < t) : 0 < mass φ t := by
  unfold mass
  exact Finset.sum_pos (fun x _ => by positivity) Finset.univ_nonempty

theorem no_survivor (φ : CNF n) {t a : ℝ} (ht : 0 < t) (ha : 0 ≤ a)
    (ha1 : a < 1) (h : ¬SAT φ) : retention φ t a ≤ a := by
  rw [retention,div_le_iff₀ (mass_pos φ ht)]
  unfold mass
  rw [Finset.mul_sum]
  apply sum_le_sum
  intro x _
  have e : 1 ≤ custoCNF φ x := Nat.one_le_iff_ne_zero.mpr
    (fun hx => h ((sat_e_existir_custo_zero φ).mpr ⟨x,hx⟩))
  rw [mul_pow,mul_comm]
  apply mul_le_mul_of_nonneg_right _ (by positivity)
  simpa using pow_le_pow_of_le_one ha ha1.le e

theorem one_cost {t a u : ℝ} (ht : 0 < t) (ht1 : t ≤ 1/4)
    (ha : 0 ≤ a) (ha1 : a < 1) (hu : 0 ≤ u) (hu1 : u ≤ 1/4) (c : ℕ) :
    (1+a*u)*t^c - (1+u)*(t*a)^c ≤ (1-a)*t := by
  have pos : 0 < (1-a)*t := mul_pos (by linarith) ht
  induction c with
  | zero =>
    simp only [pow_zero,mul_one]
    nlinarith [mul_nonneg (sub_nonneg.mpr ha1.le) hu]
  | succ c ih =>
    by_cases e : c = 0
    · subst c
      exact le_of_eq (by ring)
    have ub : (t*a)^c ≤ t := calc
      _ ≤ (t*a)^1 := pow_le_pow_of_le_one (by positivity) (by nlinarith)
        (Nat.one_le_iff_ne_zero.mpr e)
      _ ≤ _ := by rw [pow_one]; nlinarith
    rw [pow_succ,pow_succ]
    calc
      _ = t*((1+a*u)*t^c - (1+u)*(t*a)^c) + (1+u)*((1-a)*t)*(t*a)^c := by ring
      _ ≤ t*((1-a)*t) + (1+u)*((1-a)*t)*t :=
        add_le_add (mul_le_mul_of_nonneg_left ih ht.le)
          (mul_le_mul_of_nonneg_left ub (mul_nonneg (by linarith) pos.le))
      _ = ((2+u)*t)*((1-a)*t) := by ring
      _ ≤ (1-a)*t := mul_le_of_le_one_left pos.le (by nlinarith)

theorem survives (φ : CNF n) {t a u : ℝ} (ht : 0 < t) (ha : 0 ≤ a)
    (ha1 : a < 1) (hu1 : u ≤ 1/4) (size : (2:ℝ)^n*t ≤ u) (hs : SAT φ) :
    (1+a*u)/(1+u) < retention φ t a := by
  classical
  have hu : 0 ≤ u := le_trans (by positivity) size
  have ht1 : t ≤ 1/4 := calc
    _ ≤ (2:ℝ)^n*t := le_mul_of_one_le_left ht.le (one_le_pow₀ (by norm_num))
    _ ≤ _ := size.trans hu1
  obtain ⟨w,hw⟩ := (sat_e_existir_custo_zero φ).mp hs
  let v := (1-a)*t
  have hv : 0 < v := mul_pos (by linarith) ht
  have each (x : Fin n → Bool) :
      (1+a*u)*t^custoCNF φ x - (1+u)*(t*a)^custoCNF φ x +
      (if x = w then (1-a)*u+v else 0) ≤ v := by
    by_cases hh : x = w
    · subst x
      rw [if_pos rfl,hw,pow_zero,pow_zero]
      exact le_of_eq (by ring)
    · rw [if_neg hh,add_zero]
      exact one_cost ht ht1 ha ha1 hu hu1 _
  have cap : (∑ _x : Fin n → Bool, v) ≤ (1-a)*u := by
    rw [Finset.sum_const,Finset.card_univ,Fintype.card_fun,Fintype.card_bool,
      Fintype.card_fin,nsmul_eq_mul]
    push_cast
    unfold v
    rw [← mul_assoc,mul_comm _ (1-a),mul_assoc]
    exact mul_le_mul_of_nonneg_left size (by linarith)
  have e := (Finset.sum_le_sum (s := Finset.univ) (fun x _ => each x)).trans cap
  rw [Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.mul_sum,← Finset.mul_sum] at e
  have single : (∑ x : Fin n → Bool, if x = w then (1-a)*u+v else 0) = (1-a)*u+v := by simp
  rw [single] at e
  change (1+a*u)*mass φ t - (1+u)*mass φ (t*a) + ((1-a)*u+v) ≤ (1-a)*u at e
  rw [retention,div_lt_div_iff₀ (by linarith) (mass_pos φ ht)]
  linarith

theorem normalized (φ : CNF n) {t a : ℝ} (ht : 0 < t) (ha : 0 ≤ a)
    (ha1 : a < 1) (size : (2:ℝ)^n*t ≤ 1/4) :
    (SAT φ → (1-retention φ t a)/(1-a) < 1/5) ∧
    (¬SAT φ → 1 ≤ (1-retention φ t a)/(1-a)) := by
  have pos : 0 < 1-a := by linarith
  constructor
  · intro h
    rw [div_lt_iff₀ pos]
    have s := survives φ ht ha ha1 le_rfl size h
    rw [div_lt_iff₀ (by norm_num)] at s
    linarith
  · intro h
    rw [le_div_iff₀ pos]
    linarith [no_survivor φ ht ha ha1 h]

theorem fixed_cut (φ : CNF n) {t a : ℝ} (ht : 0 < t) (ha : 0 ≤ a)
    (ha1 : a ≤ 1/2) (size : (2:ℝ)^n*t ≤ a^2) (z : ℝ)
    (err : |z-retention φ t a| ≤ 1/5) : SAT φ ↔ 7/10 < z := by
  obtain ⟨lo,hi⟩ := abs_le.mp err
  have h1 : a < 1 := by linarith
  constructor
  · intro h
    have s := survives φ ht ha h1 (by nlinarith : a^2 ≤ 1/4) size h
    have e : (9/10:ℝ) ≤ (1+a*a^2)/(1+a^2) := by
      rw [le_div_iff₀ (by positivity)]
      have p : 0 ≤ 1/5 + 2/5*a - a^2 := by nlinarith
      nlinarith [mul_nonneg (sub_nonneg.mpr ha1) p]
    linarith
  · intro hz
    by_contra hn
    linarith [no_survivor φ ht ha h1 hn]

end Gap418

#print axioms Gap418.mass_pos
#print axioms Gap418.no_survivor
#print axioms Gap418.one_cost
#print axioms Gap418.survives
#print axioms Gap418.normalized
#print axioms Gap418.fixed_cut
