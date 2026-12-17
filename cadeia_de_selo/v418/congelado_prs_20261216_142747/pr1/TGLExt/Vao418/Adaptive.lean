import TGLExt.Vao418.Gain
import TGLExt.Vao418.Jumps
set_option autoImplicit false
set_option maxHeartbeats 2500000
noncomputable section
namespace Gap418
open TGLExt TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.ALigacaoComORelogio Basin418 Codex.RelogioBeta

/-- A local obligation on the reachable configurations, including the actual
    input encoding. The stride is allowed to depend on the configuration.
    Neither a clock nor a time-to-halt function is provided to observe. -/
structure Watch (g : Solver) (f : Formula) (b : ℝ) (bits q : ℕ)
    (observe : g.tm.Cfg → ℝ) : Prop where
  stride : 0 < q
  head : observe (start g f) ≤ (2:ℝ)^bits
  localStep : ∀ i, let x := path g f i
    passoDaFita g.tm x ≠ x → 1 ≤ observe x ∧
    ∃ r : ℕ, 0 < r ∧ r ≤ q ∧
      observe ((passoDaFita g.tm)^[r] x) ≤ (1-b) * observe x

theorem moving (g : Solver) (f : Formula) (i : ℕ) :
    passoDaFita g.tm (path g f i) ≠ path g f i ↔ i < ticks g f := by
  have h := first_repeat g f i (i+1) (by omega)
  rw [path_add] at h
  rw [ne_eq,eq_comm,← not_le]
  exact not_congr h

theorem adaptive_bound (g : Solver) (f : Formula) {b : ℝ} {bits q m : ℕ}
    {observe : g.tm.Cfg → ℝ} (hb : 0 < 1-b) (hm : (1-b)^m ≤ 1/2)
    (w : Watch g f b bits q observe) : ticks g f ≤ (bits+1)*m*q := by
  by_contra! long
  let L := (bits+1)*m
  have chain (k : ℕ) (hk : k ≤ L) :
      ∃ i, i ≤ k*q ∧ observe (path g f i) ≤ (1-b)^k * (2:ℝ)^bits := by
    induction k with
    | zero =>
      refine ⟨0,Nat.zero_le _,?_⟩
      rw [pow_zero,one_mul]
      exact w.head
    | succ k ih =>
      obtain ⟨i,hi,hd⟩ := ih (by omega)
      have live : i < ticks g f := lt_of_le_of_lt
        (hi.trans (Nat.mul_le_mul_right q (show k ≤ L by omega))) long
      obtain ⟨r,_,hr,drop⟩ := (w.localStep i ((moving g f i).mpr live)).2
      refine ⟨i+r,by rw [Nat.succ_mul]; omega,?_⟩
      rw [path_add,pow_succ',mul_assoc]
      exact drop.trans (mul_le_mul_of_nonneg_left hd hb.le)
  obtain ⟨i,hi,hd⟩ := chain L le_rfl
  have hl := (w.localStep i ((moving g f i).mpr (hi.trans_lt long))).1
  have small : (1-b)^L * (2:ℝ)^bits ≤ 1/2 := by
    unfold L
    rw [Nat.mul_comm, pow_mul]
    calc
      _ ≤ (1/2:ℝ)^(bits+1) * 2^bits :=
        mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by positivity) hm _) (by positivity)
      _ = 1/2 := by rw [pow_succ',mul_assoc,← mul_pow]; norm_num
  linarith

theorem bounded_machine (g : Solver) (b : ℝ) (m : ℕ) (hb : 0 < 1-b)
    (hm : (1-b)^m ≤ 1/2) (p q : Polynomial ℕ) (observe : Formula → g.tm.Cfg → ℝ)
    (h : ∀ f, Watch g f b (p.eval (lengthIn f)) (q.eval (lengthIn f)) (observe f)) :
    ∃ a : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT,
      a.toTM2ComputableAux = g.toTM2ComputableAux ∧
      a.time = (p+1)*Polynomial.C m*q := by
  have bound (f : Formula) : ticks g f ≤ ((p+1)*Polynomial.C m*q).eval (lengthIn f) := by
    rw [Polynomial.eval_mul,Polynomial.eval_mul,Polynomial.eval_add,
        Polynomial.eval_one,Polynomial.eval_C]
    exact adaptive_bound g f hb hm (h f)
  exact ⟨⟨g.toTM2ComputableAux,(p+1)*Polynomial.C m*q,
    fun f => ⟨(g.outputsFun f).toEvalsTo,bound f⟩⟩,rfl,rfl⟩

theorem conditional_frontier (g : Solver) (c : TGLCoupling)
    (p q : Polynomial ℕ) (observe : Formula → g.tm.Cfg → ℝ)
    (h : ∀ f, Watch g f c.beta (p.eval (lengthIn f)) (q.eval (lengthIn f)) (observe f)) :
    AFronteira := by
  obtain ⟨m,hm⟩ := fixed_slope_exists c
  obtain ⟨a,_⟩ := bounded_machine g c.beta m (by linarith [c.beta_lt_one])
    (half_block c m hm).le p q observe h
  exact ⟨a⟩

end Gap418

#print axioms Gap418.moving
#print axioms Gap418.adaptive_bound
#print axioms Gap418.bounded_machine
#print axioms Gap418.conditional_frontier
