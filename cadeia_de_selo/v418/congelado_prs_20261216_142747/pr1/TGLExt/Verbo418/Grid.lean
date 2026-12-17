import TGLExt.Verbo418.Meter
set_option autoImplicit false
set_option maxHeartbeats 2000000
noncomputable section
namespace Verbo418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.ODecisorExaustivo Basin418

/-- Exact sampling on one fixed grid per input. No nonzero threshold is
    imposed on future readings. Only the initial sample has to be positive. -/
structure GridRun (d : ℕ → ℕ) (T b q : ℕ) : Prop where
  pos : 0 < q
  seed : 0 < d 0
  range : d 0 ≤ 2^b
  law : ∀ k, k+q ≤ T → 2*d (k+q) = d k

theorem exact_count {d : ℕ → ℕ} {T b q : ℕ} (h : GridRun d T b q)
    (j : ℕ) (hj : j*q ≤ T) : 2^j * d (j*q) = d 0 := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Nat.succ_mul] at hj ⊢
    rw [pow_succ,Nat.mul_assoc,h.law _ hj,ih (by omega)]

theorem paid_bits {d : ℕ → ℕ} {T b q : ℕ} (h : GridRun d T b q) :
    T < (b+1)*q := by
  by_contra! long
  have e := exact_count h (b+1) long
  have hn : 1 ≤ d ((b+1)*q) := by
    by_contra! none
    have hz : d ((b+1)*q) = 0 := by omega
    rw [hz,mul_zero] at e
    have := h.seed
    omega
  have bad : 2^(b+1) ≤ 2^b := calc
    _ ≤ 2^(b+1) * d ((b+1)*q) := Nat.le_mul_of_pos_right _ hn
    _ = d 0 := e
    _ ≤ _ := h.range
  rw [pow_succ] at bad
  have hp : 0 < (2:ℕ)^b := by positivity
  omega

def digitTrace (g : Solver) (f : Formula) (digit : g.tm.Cfg → ℕ) (k : ℕ) : ℕ :=
  ((Basin418.trace g f k).map digit).getD 0

def GridTracks (g : Solver) (p q : Polynomial ℕ) (digit : Formula → g.tm.Cfg → ℕ) : Prop :=
  ∀ f, GridRun (digitTrace g f (digit f)) (ticks g f)
    (p.eval (lengthIn f)) (q.eval (lengthIn f))

theorem grid_machine (g : Solver) (p q : Polynomial ℕ) (digit : Formula → g.tm.Cfg → ℕ)
    (h : GridTracks g p q digit) :
    ∃ a : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT,
      a.toTM2ComputableAux = g.toTM2ComputableAux ∧ a.time = (p+1)*q := by
  have bound (f : Formula) : ticks g f ≤ ((p+1)*q).eval (lengthIn f) := by
    rw [Polynomial.eval_mul,Polynomial.eval_add,Polynomial.eval_one]
    exact (paid_bits (h f)).le
  exact ⟨⟨g.toTM2ComputableAux,(p+1)*q,
    fun f => ⟨(g.outputsFun f).toEvalsTo,bound f⟩⟩,rfl,rfl⟩

theorem grid_exhaustive_obstruction (p q : Polynomial ℕ)
    (digit : Formula → oDecisorExaustivo.tm.Cfg → ℕ) :
    ¬ GridTracks oDecisorExaustivo p q digit := by
  intro h
  obtain ⟨a,ha,_⟩ := grid_machine _ _ _ _ h
  exact ActualSteps418.distinct_presentation a ha

/-- The odd part of a nonzero grid reading cannot pay for any further halving. -/
theorem odd_stop {d : ℕ → ℕ} {T b q : ℕ} (h : GridRun d T b q)
    (k : ℕ) (odd : d k % 2 = 1) : T < k+q := by
  by_contra! e
  have := h.law _ e
  omega

end Verbo418

#print axioms Verbo418.exact_count
#print axioms Verbo418.paid_bits
#print axioms Verbo418.grid_machine
#print axioms Verbo418.grid_exhaustive_obstruction
#print axioms Verbo418.odd_stop
