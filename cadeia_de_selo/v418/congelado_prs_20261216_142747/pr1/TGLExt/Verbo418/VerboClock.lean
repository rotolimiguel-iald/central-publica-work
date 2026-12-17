import TGLExt.AIALDComoFunctor
import TGLExt.Verbo418.OpenFlow
import TGLExt.Verbo418.Grid
set_option autoImplicit false
set_option maxHeartbeats 2000000
noncomputable section
namespace Verbo418
open TGLExt TGLExt.AIALDComoFunctor TGLExt.OGravitonEAImagemDaLeitura
open TGLExt.AFronteiraNaLinguaClassica Basin418
variable {ι : Type} [Fintype ι] [DecidableEq ι]
local notation "Mat" => Matrix ι ι ℂ

/-- The actual two components of the PR, followed by forgetting the fixed-point proofs. -/
def pairProbe (P : Mat) (h : P * P = P) (x : Mat) : Mat :=
  (show Mat from ((aTorreSendoLida P h).f x).1) +
  (show Mat from ((aTorreSendoLida (1-P) (other_idem h)).f x).1)

theorem probe_eq (P : Mat) (h : P * P = P) (x : Mat) :
    pairProbe P h x = leituraDe P x := rfl

theorem probe_invariant (P : Mat) (h : P * P = P) (x : Mat) (a b t : ℝ) :
    pairProbe P h (fluxoDe P a b t x) = pairProbe P h x :=
  a_leitura_do_fluxo P h a b t x

theorem probe_complete (P : Mat) (h : P * P = P) (x : Mat) (a b t : ℝ) :
    fluxoDe P a b t x = pairProbe P h x +
      ((Real.exp (-(t*((a-b)^2/2))) : ℝ) : ℂ) • (x - pairProbe P h x) := rfl

theorem identify_rate (P : Mat) (h : P * P = P) (x : Mat) (a b t : ℝ)
    (i j : ι) (seed : gap P x i j ≠ 0) (ht : t ≠ 0) :
    -Real.log (gap P (fluxoDe P a b t x) i j / gap P x i j) / t = (a-b)^2/2 := by
  rw [gap_law h,mul_div_cancel_right₀ _ seed,Real.log_exp,neg_neg,
      mul_div_cancel_left₀ _ ht]

/-- The fixed part alone cannot indicate the first halt on a nonempty run. -/
theorem fixed_cannot_time (P : Mat) (h : P * P = P) (x : Mat) (a b : ℝ)
    (t : ℕ → ℝ) (g : Solver) (f : Formula) (long : 0 < ticks g f) (halt : Mat → Prop) :
    ¬ ∀ k, k ≤ ticks g f → (halt (pairProbe P h (fluxoDe P a b (t k) x)) ↔ k = ticks g f) := by
  intro s
  have start := s 0 (Nat.zero_le _)
  have finish := (s (ticks g f) le_rfl).mpr rfl
  rw [probe_invariant] at start finish
  exact (ne_of_lt long) (start.mp finish)

/-- A local rule on configurations, measured in integer units. It requires
    an embedding into the flowing state, not an evaluation of decideSAT. -/
structure Coupling (g : Solver) (f : Formula) (P : Mat) (i j : ι)
    (a b τ scale : ℝ) (bits stride : ℕ) (state : g.tm.Cfg → Mat)
    (code : g.tm.Cfg → ℕ) : Prop where
  projection : P * P = P
  interval : τ*((a-b)^2/2) = Real.log 2
  resolution : 0 < scale
  positive : 0 < stride
  start : 0 < digitTrace g f code 0
  cap : digitTrace g f code 0 ≤ 2^bits
  sample : ∀ c, gap P (state c) i j = scale * (code c:ℝ)
  evolve : ∀ k c c', Basin418.trace g f k = some c →
    Basin418.trace g f (k+stride) = some c' →
      state c' = fluxoDe P a b τ (state c)

theorem from_flow {g : Solver} {f : Formula} {P : Mat} {i j : ι}
    {a b τ scale : ℝ} {bits stride : ℕ} {state : g.tm.Cfg → Mat}
    {code : g.tm.Cfg → ℕ}
    (u : Coupling g f P i j a b τ scale bits stride state code) :
    GridRun (digitTrace g f code) (ticks g f) bits stride := by
  refine ⟨u.positive,u.start,u.cap,?_⟩
  intro k hk
  obtain ⟨c,hc⟩ := Basin418.live g f k (by omega)
  obtain ⟨c',hc'⟩ := Basin418.live g f (k+stride) hk
  have eq := half_life u.projection (state c) a b τ i j u.interval
  rw [← u.evolve k c c' hc hc',u.sample c',u.sample c] at eq
  have e : (2:ℝ)*(code c':ℝ) = (code c:ℝ) := by
    apply mul_left_cancel₀ u.resolution.ne'
    rw [← eq]
    ring
  have n : 2*code c' = code c := by exact_mod_cast e
  simp only [digitTrace,hc,hc',Option.map_some,Option.getD_some]
  exact n

theorem clock_from_flow {g : Solver} {f : Formula} {P : Mat} {i j : ι}
    {a b τ scale : ℝ} {bits stride : ℕ} {state : g.tm.Cfg → Mat}
    {code : g.tm.Cfg → ℕ}
    (u : Coupling g f P i j a b τ scale bits stride state code) :
    ticks g f < (bits+1)*stride :=
  paid_bits (from_flow u)

theorem frontier_from_flow (g : Solver) (p q : Polynomial ℕ)
    (P : Mat) (i j : ι) (a b τ : ℝ)
    (scale : Formula → ℝ) (state : Formula → g.tm.Cfg → Mat)
    (code : Formula → g.tm.Cfg → ℕ)
    (u : ∀ f, Coupling g f P i j a b τ (scale f)
      (p.eval (lengthIn f)) (q.eval (lengthIn f)) (state f) (code f)) :
    AFronteira := by
  obtain ⟨a',_⟩ := grid_machine g p q code (fun f => from_flow (u f))
  exact ⟨a'⟩

end Verbo418

#print axioms Verbo418.probe_eq
#print axioms Verbo418.probe_invariant
#print axioms Verbo418.probe_complete
#print axioms Verbo418.identify_rate
#print axioms Verbo418.fixed_cannot_time
#print axioms Verbo418.from_flow
#print axioms Verbo418.clock_from_flow
#print axioms Verbo418.frontier_from_flow
