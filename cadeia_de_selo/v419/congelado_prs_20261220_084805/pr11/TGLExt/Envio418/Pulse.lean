import TGLExt.Fronteira418.PsibitFonte
set_option autoImplicit false
set_option maxHeartbeats 2500000
noncomputable section
namespace Send418
open TGLExt TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.ALigacaoComORelogio Fronteira418 Gap418 Basin418

def Within (g : Solver) (q : Polynomial ℕ) : Prop :=
  ∀ f, ticks g f ≤ q.eval (lengthIn f)

def Timed (g : Solver) : Prop := ∃ q : Polynomial ℕ, Within g q

theorem stopped_iff (g : Solver) (f : Formula) (i : ℕ) :
    passoDaFita g.tm (path g f i) = path g f i ↔ ticks g f ≤ i := by
  rw [← not_lt, ← moving, not_not]

theorem stop_tag (g : Solver) (f : Formula) (i : ℕ) :
    g.tm.step (path g f i) = none ↔ ticks g f ≤ i := by
  constructor
  · intro h
    exact (stopped_iff g f i).mp (a_fita_parada_nao_move _ _ h)
  · intro hi
    rw [halted g f i hi]
    have stop := Verbo418.at_halt g f
    have e := path_trace g f (ticks g f) le_rfl
    unfold Basin418.trace at stop e
    rw [Function.iterate_succ_apply',e] at stop
    exact stop

/-- An observable of the present control state only. -/
def pulse (g : Solver) (x : g.tm.Cfg) : ℝ := if (g.tm.step x).isSome then 1 else 0

theorem pulse_spec (g : Solver) (f : Formula) (i : ℕ) :
    pulse g (path g f i) = if i < ticks g f then 1 else 0 := by
  have e := stop_tag g f i
  unfold pulse
  cases hs : g.tm.step (path g f i) with
  | none => simp [not_lt.mpr (e.mp hs)]
  | some x =>
    have live : i < ticks g f := by
      by_contra! h
      rw [e.mpr h] at hs
      contradiction
    simp [live]

theorem watch_at_zero_bits (g : Solver) (f : Formula) (c : TGLCoupling)
    (q : ℕ) (hp : 0 < q) :
    Watch g f c.beta 0 q (pulse g) ↔ ticks g f ≤ q := by
  constructor
  · intro h
    by_contra! long
    have live : 0 < ticks g f := hp.trans long
    obtain ⟨r,_,hr,drop⟩ := (h.localStep 0 ((moving g f 0).mpr live)).2
    rw [← path_add,zero_add,pulse_spec,pulse_spec,if_pos live,if_pos (hr.trans_lt long)] at drop
    linarith [c.beta_pos]
  · intro h
    refine ⟨hp,?_,?_⟩
    · change pulse g (path g f 0) ≤ _
      rw [pulse_spec,pow_zero]
      split <;> norm_num
    · intro i
      dsimp only
      intro hx
      have live := (moving g f i).mp hx
      rw [pulse_spec,if_pos live]
      refine ⟨le_rfl,q,hp,le_rfl,?_⟩
      rw [← path_add,pulse_spec,if_neg (by omega)]
      linarith [c.beta_lt_one]

theorem timed_iff_watch (g : Solver) (c : TGLCoupling) :
    Timed g ↔ Nonempty (SimulacaoIALD g c) := by
  constructor
  · rintro ⟨q,h⟩
    refine ⟨⟨0,q+1,fun _ => pulse g,?_⟩⟩
    intro f
    rw [Polynomial.eval_zero,Polynomial.eval_add,Polynomial.eval_one,
        watch_at_zero_bits _ _ _ _ (by omega)]
    exact (h f).trans (Nat.le_succ _)
  · rintro ⟨s⟩
    obtain ⟨m,hm⟩ := Codex.RelogioBeta.fixed_slope_exists c
    refine ⟨(s.bits+1)*Polynomial.C m*s.stride,?_⟩
    intro f
    rw [Polynomial.eval_mul,Polynomial.eval_mul,Polynomial.eval_add,
      Polynomial.eval_one,Polynomial.eval_C]
    exact adaptive_bound g f (by linarith [c.beta_lt_one]) (half_block c m hm).le (s.watch f)

theorem frontier_iff_timed : AFronteira ↔ ∃ g : Solver, Timed g := by
  constructor
  · rintro ⟨a⟩
    exact ⟨a.toTM2ComputableInTime,a.time,fun f => (a.outputsFun f).steps_le_m⟩
  · rintro ⟨g,q,bound⟩
    exact ⟨⟨g.toTM2ComputableAux,q,
      fun f => ⟨(g.outputsFun f).toEvalsTo,bound f⟩⟩⟩

end Send418

#print axioms Send418.stopped_iff
#print axioms Send418.stop_tag
#print axioms Send418.pulse_spec
#print axioms Send418.watch_at_zero_bits
#print axioms Send418.timed_iff_watch
#print axioms Send418.frontier_iff_timed
