import TGLExt.Vao418.Sieve
import TGLExt.Vao418.ReadBeta
set_option autoImplicit false
set_option maxHeartbeats 3500000
noncomputable section
namespace Gap418
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Finset
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica Verbo418 Basin418
variable {n : ℕ}

theorem envelope (x y : ℝ) (_hx : 0 ≤ x) (hx1 : x ≤ 1/2)
    (_hy : 0 ≤ y) (hy1 : y ≤ x/2) :
    (1-x)^2*(1+y) ≤ (1-y)^3 := by
  calc
    _ ≤ (1-x)^2*(1+x/2) := by gcongr
    _ ≤ (1-x/2)^3 := by
      nlinarith [mul_nonneg (sq_nonneg x) (show 0 ≤ 6-5*x by linarith)]
    _ ≤ (1-y)^3 := by gcongr; linarith

def cap (a : ℝ) : ℕ → ℝ
  | 0 => 1
  | d+1 => 12*(1-a^(d+1))^2

theorem cap_step {a : ℝ} (ha : 0 ≤ a) (ha2 : a ≤ 1/2) (d : ℕ) :
    cap a d * (1+a^(d+1)) ≤ cap a (d+1) * (1-a^(d+1)) := by
  cases d with
  | zero =>
    norm_num [cap]
    have h := pow_le_pow_left₀ (show (0:ℝ) ≤ 1/2 by norm_num)
      (show (1/2:ℝ) ≤ 1-a by linarith) 3
    nlinarith
  | succ d =>
    rw [cap,cap]
    have h := envelope (a^(d+1)) (a^(d+1+1)) (by positivity)
      (upper_power ha ha2 d) (by positivity) (by
        rw [pow_succ a (d+1)]
        nlinarith [mul_le_mul_of_nonneg_left ha2 (show 0 ≤ a^(d+1) by positivity)])
    linarith

theorem stable {a : ℝ} (ha : 0 ≤ a) (ha2 : a ≤ 1/2) (f g : ℕ → ℝ)
    (d i : ℕ) (err : ∀ k, i ≤ k → k ≤ i+d → |f k - g k| ≤ 1/64) :
    |sieve a f d i - sieve a g d i| ≤ cap a d / 64 := by
  induction d generalizing i with
  | zero => exact err i le_rfl le_rfl
  | succ d ih =>
    have e := ih i (by intro k lo hi; exact err k lo (by omega))
    have u := ih (i+1) (by intro k lo hi; exact err k (by omega) (by omega))
    have p : 0 < 1-a^(d+1) := by linarith [upper_power ha ha2 d]
    rw [sieve,sieve,← sub_div,abs_div,abs_of_pos p,div_le_iff₀ p]
    rw [show sieve a f d (i+1) - a^(d+1)*sieve a f d i -
        (sieve a g d (i+1) - a^(d+1)*sieve a g d i) =
        (sieve a f d (i+1) - sieve a g d (i+1)) -
        a^(d+1)*(sieve a f d i - sieve a g d i) by ring]
    apply (abs_sub _ _).trans
    rw [abs_mul,abs_of_nonneg (show 0 ≤ a^(d+1) by positivity)]
    linarith [mul_le_mul_of_nonneg_left e (show 0 ≤ a^(d+1) by positivity),cap_step ha ha2 d]

theorem count_from_samples (φ : CNF n) {a : ℝ} (ha : 0 ≤ a) (ha2 : a ≤ 1/2)
    (d : ℕ) (budget : n+3 ≤ tri d) (f : ℕ → ℝ)
    (err : ∀ i, i ≤ d → |f i - sampleAt φ a i| ≤ 1/64) :
    |sieve a f d 0 - count φ| ≤ 5/16 := by
  have e := stable ha ha2 f (sampleAt φ a) d 0 (by
    intro k _ hk
    exact err k (by simpa using hk))
  have ub : cap a d ≤ 12 := by
    cases d with
    | zero => norm_num [cap]
    | succ d =>
      rw [cap]
      nlinarith [upper_power ha ha2 d,show 0 ≤ a^(d+1) by positivity]
  apply (abs_sub_le _ (sieve a (sampleAt φ a) d 0) _).trans
  linarith [count_error φ ha ha2 d budget]

def models (φ : CNF n) := (Finset.univ.filter (fun x : Fin n → Bool =>
    custoCNF φ x = 0)).card

theorem real_models (φ : CNF n) : count φ = (models φ : ℝ) := by
  unfold count models
  rw [← Finset.sum_filter]
  simp

theorem recover (φ : CNF n) {a : ℝ} (ha : 0 ≤ a) (ha2 : a ≤ 1/2)
    (d : ℕ) (budget : n+3 ≤ tri d) (f : ℕ → ℝ)
    (err : ∀ i, i ≤ d → |f i - sampleAt φ a i| ≤ 1/64) :
    ⌊sieve a f d 0 + 1/2⌋₊ = models φ := by
  have h := count_from_samples φ ha ha2 d budget f err
  rw [real_models] at h
  obtain ⟨lo,hi⟩ := abs_le.mp h
  have pos : 0 ≤ (models φ:ℝ) := by positivity
  exact (Nat.floor_eq_iff (by linarith)).mpr ⟨by linarith,by linarith⟩

theorem decide_on_tape (u : Formula) {a : ℝ} (ha : 0 ≤ a) (ha2 : a ≤ 1/2)
    (d : ℕ) (budget : lengthIn u + 3 ≤ tri d) (f : ℕ → ℝ)
    (err : ∀ i, i ≤ d → |f i - sampleAt (typed u) a i| ≤ 1/64) :
    decideSAT u = true ↔ 1/2 < sieve a f d 0 := by
  simp only [decideSAT,decide_eq_true_eq]
  rw [tape_sat,sat_e_existir_custo_zero]
  have h := count_from_samples (typed u) ha ha2 d budget f err
  rw [real_models] at h
  obtain ⟨lo,hi⟩ := abs_le.mp h
  have ex : (∃ x, custoCNF (typed u) x = 0) ↔ 0 < models (typed u) := by
    simp [models,Finset.card_pos,Finset.Nonempty]
  rw [ex]
  constructor
  · intro p
    have lb : (1:ℝ) ≤ (models (typed u):ℝ) := by
      exact_mod_cast (show 1 ≤ models (typed u) by omega)
    linarith
  · intro p
    by_contra! hn
    rw [show models (typed u) = 0 by omega] at hi
    norm_num at hi
    linarith

end Gap418

#print axioms Gap418.envelope
#print axioms Gap418.cap_step
#print axioms Gap418.stable
#print axioms Gap418.count_from_samples
#print axioms Gap418.real_models
#print axioms Gap418.recover
#print axioms Gap418.decide_on_tape
