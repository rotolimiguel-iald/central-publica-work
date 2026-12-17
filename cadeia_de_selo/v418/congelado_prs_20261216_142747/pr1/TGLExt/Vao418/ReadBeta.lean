import TGLExt.Vao418.Gain
import TGLExt.Vao418.Response
import TGLExt.Verbo418.TapeResponse
set_option autoImplicit false
set_option maxHeartbeats 2500000
noncomputable section
namespace Gap418
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open Verbo418 Basin418 Codex.RelogioBeta
variable {n : ℕ}

/-- Two evaluations of one trace. m sets the preparation slope, r the delay. -/
def reading (φ : CNF n) (b : ℝ) (m r : ℕ) :=
  mass φ ((1-b)^(clock m n+r)) / mass φ ((1-b)^clock m n)

theorem factor_delay (φ : CNF n) (b : ℝ) (m r : ℕ) :
    reading φ b m r = retention φ ((1-b)^clock m n) ((1-b)^r) := by
  rw [reading,pow_add,retention]

theorem sensitivity (φ : CNF n) (c : TGLCoupling) (m r : ℕ)
    (hm : (1-c.beta)^m ≤ 1/2) (hr : 0 < r) :
    (SAT φ → (1-reading φ c.beta m r)/amplified c.beta r < 1/5) ∧
    (¬SAT φ → 1 ≤ (1-reading φ c.beta m r)/amplified c.beta r) := by
  have h : 0 < 1-c.beta := by linarith [c.beta_lt_one]
  have ht := geometric_clock c.beta m n h hm
  have u : ((1-c.beta)^m)^2 ≤ 1/4 := by
    nlinarith [show 0 < (1-c.beta)^m by positivity]
  rw [factor_delay,amplified]
  exact normalized φ (by positivity) (by positivity)
    (pow_lt_one₀ h.le (by linarith [c.beta_pos]) hr.ne') (ht.trans u)

theorem first_difference (φ : CNF n) (c : TGLCoupling) (m : ℕ)
    (hm : (1-c.beta)^m ≤ 1/2) :
    (SAT φ → 1-reading φ c.beta m 1 < c.beta/5) ∧
    (¬SAT φ → c.beta ≤ 1-reading φ c.beta m 1) := by
  have p := sensitivity φ c m 1 hm (by decide)
  rw [show amplified c.beta 1 = c.beta by unfold amplified; ring] at p
  constructor
  · intro h
    linarith [(div_lt_iff₀ c.beta_pos).mp (p.1 h)]
  · intro h
    linarith [(le_div_iff₀ c.beta_pos).mp (p.2 h)]

theorem block_readout (φ : CNF n) (b : ℝ) (m : ℕ) (hb : 0 < 1-b)
    (hm : (1-b)^m ≤ 1/2) (z : ℝ) (err : |z-reading φ b m m| ≤ 1/5) :
    SAT φ ↔ 7/10 < z := by
  rw [factor_delay] at err
  exact fixed_cut φ (by positivity) (by positivity) hm (geometric_clock b m n hb hm) z err

theorem variable_cut (φ : CNF n) (c : TGLCoupling) (m r : ℕ)
    (hm : (1-c.beta)^m ≤ 1/2) (hr : 0 < r) (z : ℝ)
    (err : |z-reading φ c.beta m r| ≤ (2/5)*amplified c.beta r) :
    SAT φ ↔ 1-(3/5)*amplified c.beta r < z := by
  have hp : 0 < 1-c.beta := by linarith [c.beta_lt_one]
  have pos : 0 < amplified c.beta r :=
    sub_pos.mpr (pow_lt_one₀ hp.le (by linarith [c.beta_pos]) hr.ne')
  have p := sensitivity φ c m r hm hr
  obtain ⟨lo,hi⟩ := abs_le.mp err
  constructor
  · intro h
    linarith [(div_lt_iff₀ pos).mp (p.1 h)]
  · intro hz
    by_contra hn
    linarith [(le_div_iff₀ pos).mp (p.2 hn)]

theorem tape_block (f : Formula) (b : ℝ) (m : ℕ) (hb : 0 < 1-b)
    (hm : (1-b)^m ≤ 1/2) (z : ℝ)
    (err : |z-reading (typed f) b m m| ≤ 1/5) :
    decideSAT f = true ↔ 7/10 < z := by
  simp only [decideSAT,decide_eq_true_eq]
  exact (tape_sat f).trans (block_readout (typed f) b m hb hm z err)

theorem one_block_for_every_input (c : TGLCoupling) :
    ∃ m : ℕ, ∀ f : Formula, ∀ z : ℝ,
      |z-reading (typed f) c.beta m m| ≤ 1/5 → (decideSAT f = true ↔ 7/10 < z) := by
  obtain ⟨m,hm⟩ := fixed_slope_exists c
  exact ⟨m,fun f z => tape_block f c.beta m (by linarith [c.beta_lt_one]) (half_block c m hm).le z⟩

end Gap418

#print axioms Gap418.factor_delay
#print axioms Gap418.sensitivity
#print axioms Gap418.first_difference
#print axioms Gap418.block_readout
#print axioms Gap418.variable_cut
#print axioms Gap418.tape_block
#print axioms Gap418.one_block_for_every_input
