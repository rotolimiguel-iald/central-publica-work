import TGLExt.AMargemEOAcoplamento
import TGLExt.Vao418.Digital
set_option autoImplicit false
set_option maxHeartbeats 3200000
noncomputable section
namespace Gap418
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Finset
open TGLExt.AMargemEOAcoplamento
variable {n : ℕ}

theorem same_beam (φ : CNF n) (r : ℝ) (k : ℕ) :
    feixe φ r k = mass φ (r^k) := by simp only [feixe,mass,pow_mul]

theorem same_ratio (φ : CNF n) (r : ℝ) (k : ℕ) :
    razao φ r k = retention φ (r^k) r := by
  rw [razao,same_beam,same_beam,pow_succ,retention]

theorem same_samples (φ : CNF n) (r : ℝ) (m i : ℕ) :
    feixe φ r (m*i) = mass φ ((r^m)^i) := by rw [same_beam,pow_mul]

theorem finite_floor (φ : CNF n) {t a u : ℝ} (ht : 0 < t) (ha : 0 ≤ a)
    (ha1 : a < 1) (hu1 : u ≤ 1/4) (ht1 : t ≤ 1/4) (size : ((2:ℝ)^n-1)*t ≤ u) (hs : SAT φ) :
    (1+a*u)/(1+u) ≤ retention φ t a := by
  classical
  have hu : 0 ≤ u := (mul_nonneg (sub_nonneg.mpr (one_le_pow₀ (by norm_num))) ht.le).trans size
  obtain ⟨w,hw⟩ := (sat_e_existir_custo_zero φ).mp hs
  let v := (1-a)*t
  have each (x : Fin n → Bool) :
      (1+a*u)*t^custoCNF φ x - (1+u)*(t*a)^custoCNF φ x +
      (if x = w then (1-a)*u+v else 0) ≤ v := by
    by_cases hh : x = w
    · subst x
      rw [if_pos rfl,hw,pow_zero,pow_zero]
      exact le_of_eq (by ring)
    · rw [if_neg hh,add_zero]
      exact one_cost ht ht1 ha ha1 hu hu1 _
  have cap : (∑ _x : Fin n → Bool, v) ≤ (1-a)*u+v := by
    rw [Finset.sum_const,Finset.card_univ,Fintype.card_fun,Fintype.card_bool,
      Fintype.card_fin,nsmul_eq_mul]
    push_cast
    unfold v
    linarith [mul_le_mul_of_nonneg_left size (show 0 ≤ 1-a by linarith)]
  have e := (Finset.sum_le_sum (s := Finset.univ) (fun x _ => each x)).trans cap
  rw [Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.mul_sum,← Finset.mul_sum] at e
  have single : (∑ x : Fin n → Bool, if x = w then (1-a)*u+v else 0) = (1-a)*u+v := by simp
  rw [single] at e
  change (1+a*u)*mass φ t - (1+u)*mass φ (t*a) + ((1-a)*u+v) ≤ (1-a)*u+v at e
  rw [retention,div_le_div_iff₀ (by linarith) (mass_pos φ ht)]
  linarith

theorem pr_gain (φ : CNF n) (b : ℝ) (hb : 0 < b) (h1 : b < 1) (k : ℕ)
    (tail : (2:ℝ)^n * (1-b)^k ≤ 1/4) (z : ℝ)
    (err : |z-razao φ (1-b) k| ≤ 2*b/5) :
    SAT φ ↔ 1-3*b/5 < z := by
  rw [same_ratio] at err
  have p : 0 < 1-b := by linarith
  obtain ⟨lo,hi⟩ := abs_le.mp err
  constructor
  · intro hs
    have h := survives φ (by positivity) p.le (by linarith) le_rfl tail hs
    rw [div_lt_iff₀ (by norm_num)] at h
    linarith
  · intro hz
    by_contra hn
    linarith [no_survivor φ (by positivity : 0 < (1-b)^k) p.le (by linarith) hn]

theorem pr_finite (φ : CNF n) (b : ℝ) (hb : 0 < b) (h1 : b < 1) (k : ℕ)
    (tail : (2:ℝ)^n * (1-b)^k ≤ 1/4) (hs : SAT φ) :
    1-b + b/(1+((2:ℝ)^n-1)*(1-b)^k) ≤ razao φ (1-b) k := by
  have p : 0 < 1-b := by linarith
  have t : 0 < (1-b)^k := by positivity
  have base : (1:ℝ) ≤ 2^n := one_le_pow₀ (by norm_num)
  have ht := (le_mul_of_one_le_left t.le base).trans tail
  let u := ((2:ℝ)^n-1)*(1-b)^k
  have u0 : 0 ≤ u := mul_nonneg (sub_nonneg.mpr (one_le_pow₀ (by norm_num))) t.le
  have u1 : u ≤ 1/4 := by unfold u; linarith
  rw [same_ratio]
  have e : 1-b + b/(1+u) = (1+(1-b)*u)/(1+u) := by
    have nz : 0 < 1+u := by linarith
    field_simp
    ring
  rw [e]
  exact finite_floor φ t p.le (by linarith) u1 ht le_rfl hs

theorem pr_midpoint_impossible (n k : ℕ) (b : ℝ) (hb : 0 < b) (h1 : b < 1) :
    ¬ ∃ readBit : ℝ → Prop, ∀ φ : CNF n, ∀ z : ℝ,
      |z-razao φ (1-b) k| ≤ b/2 → (SAT φ ↔ readBit z) := by
  rintro ⟨D,h⟩
  obtain ⟨_,φ,ψ,hn,hs,hφ,hψ⟩ := a_margem_nao_passa_do_acoplamento n b hb h1 k
  have h0 := h φ (1-b/2) (by rw [hφ,abs_le]; constructor <;> linarith)
  have h2 := h ψ (1-b/2) (by rw [hψ,abs_le]; constructor <;> linarith)
  exact hn (h0.mpr (h2.mp hs))

/-- The integer reconstruction directly consumes the beam from the PR.
    Its hypothesis is the remaining acquisition problem. -/
theorem pr_integer_count (φ : CNF n) (b : ℝ) (m : ℕ)
    (hp : 0 < 1-b) (half : (1-b)^m ≤ 1/2)
    (B p : ℤ) (hB : 0 < B) (hb : 0 ≤ (p:ℝ)/B) (hb2 : (p:ℝ)/B ≤ 1/2)
    (close : |(1-b)^m-(p:ℝ)/B| ≤ 1/(2:ℝ)^(n+7))
    (d : ℕ) (budget : n+3 ≤ tri d) (v : ℕ → ℤ)
    (err : ∀ i, i ≤ d → |(v i:ℝ)/128 - feixe φ (1-b) (m*i)| ≤ 1/128) :
    ⌊(top B p v d 0:ℝ)/(denom B p d:ℝ) + 1/2⌋₊ = models φ := by
  apply integer_count φ (by positivity) half B p hB hb hb2 close d budget v
  intro i hi
  simpa only [same_samples,sampleAt] using err i hi

end Gap418

#print axioms Gap418.same_beam
#print axioms Gap418.same_ratio
#print axioms Gap418.same_samples
#print axioms Gap418.finite_floor
#print axioms Gap418.pr_gain
#print axioms Gap418.pr_finite
#print axioms Gap418.pr_midpoint_impossible
#print axioms Gap418.pr_integer_count
