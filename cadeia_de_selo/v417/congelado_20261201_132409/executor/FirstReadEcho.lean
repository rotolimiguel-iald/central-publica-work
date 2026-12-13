import RawTotalSAT

set_option autoImplicit false
namespace GoalPNP.FirstReadEcho

open Turing TGLExt.APonteAoTM2 TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica

def tick (M : FinTM2) (q : Option M.Cfg) := q.bind M.step

/-- The actual mathlib trajectory, including the final configuration at its arrival time. -/
def trajectory (M : FinTM2) (w : List (M.Γ M.k₀)) (k : ℕ) :=
  (tick M)^[k] (some (initList M w))

/-- Inspect only the terminal label and physical output stack of the current configuration. -/
def echo (M : FinTM2) (w : List (M.Γ M.k₀)) (k : ℕ) : Option (List (M.Γ M.k₁)) :=
  (trajectory M w k).bind fun c => if c.l.isNone then some (c.stk M.k₁) else none

private theorem after_halt (M : FinTM2) {w : List (M.Γ M.k₀)} {q : M.Cfg} {a b : ℕ}
    (entry : trajectory M w a = some q) (halt : q.l = none) (later : a < b) :
    trajectory M w b = none := by
  have stop : M.step q = none := by rcases q with ⟨l,v,s⟩; cases halt; rfl
  rw [show b = (b-(a+1)+1)+a by omega,trajectory,Function.iterate_add_apply]
  change (tick M)^[b-(a+1)+1] (trajectory M w a) = none
  rw [entry,Function.iterate_succ_apply]
  change (tick M)^[b-(a+1)] (M.step q) = none
  rw [stop]
  exact Function.iterate_fixed (f := tick M) (x := none) rfl _

/-- Every run certified to halt cleanly has exactly one echo, at its own certified step count. -/
theorem echo_at_only (M : FinTM2) {w : List (M.Γ M.k₀)} {out : List (M.Γ M.k₁)}
    (run : TM2Outputs M w (some out)) (k : ℕ) :
    echo M w k = if k = run.steps then some out else none := by
  have endAt : trajectory M w run.steps = some (haltList M out) := run.evals_in_steps
  rcases lt_trichotomy k run.steps with before | eq | after
  · rw [if_neg before.ne]
    unfold echo
    cases e : trajectory M w k with
    | none => rfl
    | some c =>
      cases l : c.l with
      | none => have impossible := after_halt M e l before; rw [endAt] at impossible; cases impossible
      | some _ => simp [l]
  · subst k
    simp [echo,endAt,haltList]
  · rw [if_neg after.ne'] 
    unfold echo
    rw [after_halt M endAt rfl after]
    rfl

/-- The result is already visible in the final transition of a time-bounded run. -/
theorem first_within_bound (M : FinTM2) {w : List (M.Γ M.k₀)} {out : List (M.Γ M.k₁)} {bound : ℕ}
    (run : TM2OutputsInTime M w (some out) bound) :
    ∃ k ≤ bound, trajectory M w k = some (haltList M out) ∧ echo M w k = some out ∧
      ∀ j < k, echo M w j = none := by
  refine ⟨run.steps,run.steps_le_m,run.evals_in_steps,?_,?_⟩
  · exact (echo_at_only M run.toEvalsTo run.steps).trans (if_pos rfl)
  · intro j hj
    simpa only [if_neg hj.ne] using echo_at_only M run.toEvalsTo j

/-- The witness comes from the raw-input SAT machine and contains its clean final configuration. -/
theorem raw_first (p : FormulaCrua) :
    ∃ k > 0, trajectory RawTotalSAT.machine (codificaSoFormula p) k =
        some (haltList RawTotalSAT.machine (codificaSaida (decideSAT p))) ∧
      ∀ j, echo RawTotalSAT.machine (codificaSoFormula p) j =
        if j = k then some (codificaSaida (decideSAT p)) else none := by
  obtain ⟨run⟩ := RawTotalSAT.total_outputs p
  refine ⟨run.steps,?_,run.evals_in_steps,echo_at_only _ run⟩
  by_contra! h
  have time : run.steps = 0 := by omega
  have obs := echo_at_only _ run 0
  rw [time,if_pos rfl] at obs
  cases obs

/-- A negative verdict gives a present, one-bit, false echo. -/
theorem modular_zero (p : FormulaCrua) (negative : decideSAT p = false) :
    ∃ k > 0, echo RawTotalSAT.machine (codificaSoFormula p) k = some [false] ∧
      ∀ j < k, echo RawTotalSAT.machine (codificaSoFormula p) j = none := by
  obtain ⟨k,hk,_,h⟩ := raw_first p
  refine ⟨k,hk,?_,?_⟩
  · rw [h k,if_pos rfl,negative]; rfl
  · intro j hj
    exact (h j).trans (if_neg hj.ne)

/-- Decode the observed bit in either direction using the injective v415 output coding. -/
theorem observed_iff (p : FormulaCrua) (b : Bool) :
    (∃ j, echo RawTotalSAT.machine (codificaSoFormula p) j = some (codificaSaida b)) ↔ decideSAT p = b := by
  obtain ⟨k,_,_,h⟩ := raw_first p
  constructor
  · rintro ⟨j,hj⟩
    rw [h j] at hj
    split at hj
    · exact codificaSaida_injetiva (Option.some.inj hj)
    · cases hj
  · intro eq
    exact ⟨k,(h k).trans (by rw [if_pos rfl,eq])⟩

theorem zero_iff_first_read (p : FormulaCrua) :
    decideSAT p = false ↔ ∃ k, echo RawTotalSAT.machine (codificaSoFormula p) k = some [false] :=
  (observed_iff p false).symm

end GoalPNP.FirstReadEcho

#print axioms GoalPNP.FirstReadEcho.echo_at_only
#print axioms GoalPNP.FirstReadEcho.first_within_bound
#print axioms GoalPNP.FirstReadEcho.raw_first
#print axioms GoalPNP.FirstReadEcho.modular_zero
#print axioms GoalPNP.FirstReadEcho.observed_iff
#print axioms GoalPNP.FirstReadEcho.zero_iff_first_read
