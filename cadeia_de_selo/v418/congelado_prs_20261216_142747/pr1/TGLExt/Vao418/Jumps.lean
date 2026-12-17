import TGLExt.ALigacaoComORelogio
import TGLExt.Verbo418.Meter
set_option autoImplicit false
set_option maxHeartbeats 2500000
noncomputable section
namespace Gap418
open TGLExt TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.ALigacaoComORelogio Basin418

def start (g : Solver) (f : Formula) : g.tm.Cfg :=
  Turing.initList g.tm ((codificaSoFormula f).map g.inputAlphabet.invFun)

def path (g : Solver) (f : Formula) (k : ℕ) : g.tm.Cfg :=
  (passoDaFita g.tm)^[k] (start g f)

theorem path_add (g : Solver) (f : Formula) (i j : ℕ) :
    path g f (i+j) = (passoDaFita g.tm)^[j] (path g f i) := by
  unfold path
  rw [Nat.add_comm, Function.iterate_add_apply]

theorem path_trace (g : Solver) (f : Formula) (i : ℕ) (hi : i ≤ ticks g f) :
    Basin418.trace g f i = some (path g f i) := by
  induction i with
  | zero => rfl
  | succ i ih =>
    have e := ih (by omega)
    obtain ⟨v,hv⟩ := Basin418.live g f (i+1) hi
    have step : g.tm.step (path g f i) = some v := by
      unfold Basin418.trace at hv e
      rw [Function.iterate_succ_apply',e] at hv
      exact hv
    rw [hv,path_add]
    change some v = some ((g.tm.step (path g f i)).getD (path g f i))
    rw [step]
    rfl

theorem halted (g : Solver) (f : Formula) (i : ℕ) (hi : ticks g f ≤ i) :
    path g f i = path g f (ticks g f) := by
  have stop := Verbo418.at_halt g f
  have e := path_trace g f (ticks g f) le_rfl
  unfold Basin418.trace at stop e
  rw [Function.iterate_succ_apply',e] at stop
  have step : g.tm.step (path g f (ticks g f)) = none := stop
  obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le hi
  rw [path_add]
  exact Function.iterate_fixed (a_fita_parada_nao_move _ _ step) d

/-- A repeated configuration on the stopped orbit pins down the real halt.
    Termination is required only for the designated input. -/
theorem first_repeat (g : Solver) (f : Formula) (i j : ℕ) (lt : i < j) :
    path g f i = path g f j ↔ ticks g f ≤ i := by
  constructor
  · intro h
    by_contra! small
    let k := min j (ticks g f)
    have hk : k ≤ ticks g f := min_le_right _ _
    have he : path g f j = path g f k := by
      by_cases b : j ≤ ticks g f
      · simp [k,min_eq_left b]
      · simpa [k,min_eq_right (le_of_not_ge b)] using halted g f j (by omega)
    have same : Basin418.trace g f i = Basin418.trace g f k := by
      rw [path_trace _ _ _ small.le,path_trace _ _ _ hk,h,he]
    have eq := Verbo418.no_fold g f (Basin418.trace g f)
      (by
        intro u v eq
        unfold Basin418.trace at eq ⊢
        rw [Function.iterate_succ_apply',Function.iterate_succ_apply',eq])
      (by intro u v eq; rw [eq]) i k small.le hk same
    unfold k at eq
    omega
  · intro h
    rw [halted g f i h,halted g f j (by omega)]

/-- One source step can have variable, positive tape cost. Only the image
    of the source orbit through its first certified fixed point is used. -/
theorem simulation_time (g : Solver) (f : Formula) (M : Maquina) (x : M.X)
    (Y : M.X → g.tm.Cfg) (q : ℕ) (init : Y x = start g f)
    (jump : ∀ i, i ≤ M.T x → ∃ r : ℕ, 0 < r ∧ r ≤ q ∧
      Y (M.p (M.p^[i] x)) = (passoDaFita g.tm)^[r] (Y (M.p^[i] x))) :
    ticks g f ≤ M.T x * q := by
  have liftTime (i : ℕ) (hi : i ≤ M.T x) :
      ∃ j, j ≤ i*q ∧ Y (M.p^[i] x) = path g f j := by
    induction i with
    | zero => exact ⟨0,by simp,init⟩
    | succ i ih =>
      obtain ⟨j,hj,e⟩ := ih (by omega)
      obtain ⟨r,_,hr,step⟩ := jump i (by omega)
      refine ⟨j+r,by rw [Nat.succ_mul]; omega,?_⟩
      rw [Function.iterate_succ_apply',step,e,path_add]
  obtain ⟨j,hj,e⟩ := liftTime _ le_rfl
  obtain ⟨r,hr,_,step⟩ := jump _ le_rfl
  rw [M.para,e,← path_add] at step
  exact ((first_repeat g f j (j+r) (by omega)).mp step).trans hj

end Gap418

#print axioms Gap418.path_add
#print axioms Gap418.path_trace
#print axioms Gap418.halted
#print axioms Gap418.first_repeat
#print axioms Gap418.simulation_time
