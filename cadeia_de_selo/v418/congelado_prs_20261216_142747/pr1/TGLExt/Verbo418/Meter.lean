import TGLExt.Residuo418.Basin
import TGLExt.Residuo418.ActualSteps
set_option autoImplicit false
set_option maxHeartbeats 2000000
noncomputable section
namespace Verbo418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.ODecisorExaustivo Basin418

/-- A finite dynamic range, with at least one unit left before every live
    transition. The inequality only compares configurations q steps apart. -/
structure Meter (d : ℕ → ℝ) (T b q : ℕ) : Prop where
  pos : 0 < q
  head : d 0 ≤ (2:ℝ)^b
  live : ∀ k, k < T → 1 ≤ d k
  drop : ∀ k, k+q < T → 2 * d (k+q) ≤ d k

theorem accumulated {d : ℕ → ℝ} {T b q : ℕ} (h : Meter d T b q)
    (j : ℕ) (hj : j*q < T) : (2:ℝ)^j * d (j*q) ≤ d 0 := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Nat.succ_mul] at hj ⊢
    calc
      _ = (2:ℝ)^j * (2 * d (j*q+q)) := by ring
      _ ≤ (2:ℝ)^j * d (j*q) :=
        mul_le_mul_of_nonneg_left (h.drop _ hj) (by positivity)
      _ ≤ d 0 := ih (by omega)

theorem elapsed {d : ℕ → ℝ} {T b q : ℕ} (h : Meter d T b q) :
    T ≤ (b+1)*q := by
  by_contra! long
  have h₁ := (accumulated h (b+1) long).trans h.head
  have h₂ : (2:ℝ)^(b+1) ≤ (2:ℝ)^(b+1) * d ((b+1)*q) :=
    le_mul_of_one_le_right (by positivity) (h.live _ long)
  have bad := h₂.trans h₁
  rw [pow_succ] at bad
  linarith [show (0:ℝ) < 2^b by positivity]

/-- Cost of a monitor on actual machine configurations. No access to future
    configurations is supplied to observe. -/
def series (g : Solver) (f : Formula) (observe : g.tm.Cfg → ℝ) (i : ℕ) : ℝ :=
  ((Basin418.trace g f i).map observe).getD 0

def Tracks (g : Solver) (p q : Polynomial ℕ) (observe : Formula → g.tm.Cfg → ℝ) : Prop :=
  ∀ f, Meter (series g f (observe f)) (ticks g f)
    (p.eval (lengthIn f)) (q.eval (lengthIn f))

theorem retain_machine (g : Solver) (p q : Polynomial ℕ) (observe : Formula → g.tm.Cfg → ℝ)
    (h : Tracks g p q observe) :
    ∃ a : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT,
      a.toTM2ComputableAux = g.toTM2ComputableAux ∧ a.time = (p+1)*q := by
  have bound (f : Formula) : ticks g f ≤ ((p+1)*q).eval (lengthIn f) := by
    rw [Polynomial.eval_mul,Polynomial.eval_add,Polynomial.eval_one]
    exact elapsed (h f)
  exact ⟨⟨g.toTM2ComputableAux,(p+1)*q,
    fun f => ⟨(g.outputsFun f).toEvalsTo,bound f⟩⟩,rfl,rfl⟩

theorem frontier_of_meter (g : Solver) (p q : Polynomial ℕ) (observe : Formula → g.tm.Cfg → ℝ)
    (h : Tracks g p q observe) : AFronteira := by
  obtain ⟨a,_⟩ := retain_machine g p q observe h
  exact ⟨a⟩

theorem exhaustive_obstruction (p q : Polynomial ℕ)
    (observe : Formula → oDecisorExaustivo.tm.Cfg → ℝ) :
    ¬ Tracks oDecisorExaustivo p q observe := by
  intro h
  obtain ⟨a,ha,_⟩ := retain_machine _ _ _ _ h
  exact ActualSteps418.distinct_presentation a ha

/-- The halt marker is in the actual next step. -/
theorem at_halt (g : Solver) (f : Formula) :
    Basin418.trace g f (ticks g f + 1) = none := by
  have hh := exact_end g f
  unfold Basin418.trace at hh ⊢
  rw [Function.iterate_succ_apply',hh]
  rfl

theorem before_halt (g : Solver) (f : Formula) (i : ℕ) :
    Basin418.trace g f i ≠ none ↔ i ≤ ticks g f := by
  constructor
  · intro hn
    by_contra! hi
    obtain ⟨j,hj⟩ := Nat.exists_eq_add_of_le (show ticks g f+1 ≤ i by omega)
    have dead (k : ℕ) : Basin418.trace g f (ticks g f+1+k) = none := by
      induction k with
      | zero => exact at_halt g f
      | succ k ih =>
        rw [Nat.add_succ]
        unfold Basin418.trace at ih ⊢
        rw [Function.iterate_succ_apply', ih]
        rfl
    exact hn (hj.symm ▸ dead j)
  · intro hi
    obtain ⟨c,e⟩ := Basin418.live g f i hi
    rw [e]
    simp

/-- A quotient which propagates deterministically and sees termination
    already separates every pair of times on the terminating path. -/
theorem no_fold {Y : Type} (g : Solver) (f : Formula) (readout : ℕ → Y)
    (moves : ∀ i j, readout i = readout j → readout (i+1) = readout (j+1))
    (ends : ∀ i j, readout i = readout j →
      (Basin418.trace g f i ≠ none ↔ Basin418.trace g f j ≠ none))
    (i j : ℕ) (hi : i ≤ ticks g f) (hj : j ≤ ticks g f)
    (he : readout i = readout j) : i = j := by
  have after (k : ℕ) : readout (i+k) = readout (j+k) := by
    induction k with
    | zero => exact he
    | succ k ih => exact moves _ _ ih
  have a := ends _ _ (after (ticks g f-i))
  have b := ends _ _ (after (ticks g f-j))
  simp only [before_halt] at a b
  omega

end Verbo418

#print axioms Verbo418.accumulated
#print axioms Verbo418.elapsed
#print axioms Verbo418.retain_machine
#print axioms Verbo418.frontier_of_meter
#print axioms Verbo418.exhaustive_obstruction
#print axioms Verbo418.at_halt
#print axioms Verbo418.before_halt
#print axioms Verbo418.no_fold
