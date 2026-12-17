import TGLExt.ODecisorExaustivo

/-! Lower bounds for actual Mathlib TM2 executions of the fixed exhaustive
    reader, with the exact PR encoding and its identity alphabet maps.
    No lower bound on a different machine is asserted. -/
set_option autoImplicit false
set_option maxHeartbeats 2800000
set_option maxRecDepth 4096
namespace ActualSteps418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.ODecisorExaustivo
open StateTransition

abbrev Formula := List (List (ℕ × Bool))
abbrev machine := Turing.TM2.step decM

/-- Some real prefix of the deterministic computation is at least this long. -/
def Prefix (a : Cf) (n : ℕ) : Prop :=
  ∃ b : Cf, ∃ h : EvalsTo machine a (some b), n ≤ h.steps

theorem start (a : Cf) : Prefix a 0 :=
  ⟨a,EvalsTo.refl machine a,Nat.le_refl _⟩

theorem join {a b : Cf} {n p : ℕ} (h : Runs p a b) (q : Prefix b n) :
    Prefix a n := by
  obtain ⟨r⟩ := h
  obtain ⟨c,s,hs⟩ := q
  exact ⟨c,EvalsTo.trans machine a b _ r.toEvalsTo s,
    hs.trans (Nat.le_add_right _ _)⟩

/-- A change of control label costs at least one actual step even if the
    inherited proof of reachability provides only an upper bound. -/
theorem charge {a b : Cf} {n p : ℕ} (h : Runs p a b) (hne : a.l ≠ b.l)
    (q : Prefix b n) : Prefix a (n+1) := by
  obtain ⟨r⟩ := h
  obtain ⟨c,s,hs⟩ := q
  have hr : 1 ≤ r.steps := by
    by_contra hh
    have hz : r.steps = 0 := by omega
    have he := r.evals_in_steps
    rw [hz] at he
    change some a = some b at he
    exact hne (congrArg (fun x : Cf => x.l) (Option.some.inj he))
  exact ⟨c,EvalsTo.trans machine a b _ r.toEvalsTo s,Nat.add_le_add hs hr⟩

theorem long_search (f : Formula) (hu : ¬ satisfazivel f) (L n : ℕ) :
    ∀ (d : List Bool) (sg : Bool), d.length = L → val d + n = 2^L →
    Prefix (cf .dec none none sg false (verificaNaFita f d)
      [Simbolo.sep] (codificaFormula f).reverse [] d) n := by
  induction n with
  | zero => exact fun _ _ _ _ => start _
  | succ n ih =>
    intro d sg hL hv
    have hver : verificaNaFita f d = false :=
      Bool.eq_false_iff.mpr (fun h => hu ⟨d,h⟩)
    rw [hver]
    apply charge (dec_nao sg false [Simbolo.sep] (codificaFormula f).reverse [] d) (by change (some DΛ.dec : Option DΛ) ≠ some DΛ.inc; decide)
    rcases forma d with ⟨k,rest,hd⟩ | hd
    · subst d
      have hk : k + 1 + rest.length = L := by
        rw [← hL, List.length_append, List.length_replicate, List.length_cons]
        omega
      have h1 := inc_laco k [] none rest sg false false [Simbolo.sep]
        (codificaFormula f).reverse
      have h2 := vol2_laco (List.replicate k false ++ []) (some false) (true :: rest)
        sg false false [Simbolo.sep] (codificaFormula f).reverse
      have hd2 : (List.replicate k false ++ ([] : List Bool)).reverse ++ true :: rest =
          List.replicate k false ++ true :: rest := by simp
      rw [hd2] at h2
      obtain ⟨sg1,h3⟩ := rodada f (List.replicate k false ++ true :: rest) sg false false
        [Simbolo.sep] (codificaFormula f).reverse (by simp)
      have suffix := ih (List.replicate k false ++ true :: rest) sg1
        (by rw [List.length_append,List.length_replicate,List.length_cons]; omega)
        (by rw [val_inc]; omega)
      exact join h1 (join h2 (join h3 suffix))
    · rw [hL] at hd
      subst d
      have e := val_rep_true L
      have hn : n = 0 := by omega
      rw [hn]
      exact start _

theorem exponential_prefix (f : Formula) (hu : ¬ satisfazivel f) :
    Prefix (Turing.initList decTM (codificaSoFormula f)) (2^(codificaSoFormula f).length) := by
  let w := codificaSoFormula f
  have hw : w = codificaFormula f ++ [Simbolo.sep] := by
    simp [w,codificaSoFormula,codificaEntrada,codificaBits]
  have h1 := (ini_laco w none [] []).conv rfl
    (cf_congr rfl rfl rfl (List.append_nil _) rfl (List.append_nil _)) (le_refl _)
  obtain ⟨sg,h2⟩ := rodada f (List.replicate w.length false) false false true [] w.reverse
    (by rw [hw]; simp)
  rw [init_eq]
  exact join h1 (join h2 (long_search f hu w.length _ _ sg (List.length_replicate ..)
    (by rw [val_rep_false,Nat.zero_add])))

theorem prefix_le_halt {a b : Cf} {n : ℕ} (q : Prefix a n) (stop : machine b = none)
    (run : EvalsTo machine a (some b)) : n ≤ run.steps := by
  obtain ⟨c,r,hr⟩ := q
  let next : Option Cf → Option Cf := flip bind machine
  have dead (j : ℕ) : next^[j] none = none := by
    induction j with
    | zero => rfl
    | succ j ih => rw [Function.iterate_succ_apply',ih]; rfl
  by_contra h
  obtain ⟨j,hj⟩ := Nat.exists_eq_add_of_le (show run.steps+1 ≤ r.steps by omega)
  have he : next^[r.steps] (some a) = some c := r.evals_in_steps
  have he' : next^[run.steps] (some a) = some b := run.evals_in_steps
  have halt : next (some b) = none := stop
  rw [show r.steps = j + (run.steps+1) by omega,Function.iterate_add_apply,
      Function.iterate_succ_apply' next run.steps,he',halt,dead] at he
  contradiction

theorem actual_lower (f : Formula) (hu : ¬ satisfazivel f) (out : List Bool)
    (run : EvalsTo machine (Turing.initList decTM (codificaSoFormula f))
      (some (Turing.haltList decTM out))) :
    2^(codificaSoFormula f).length ≤ run.steps :=
  prefix_le_halt (exponential_prefix f hu) rfl run

theorem paid_lower (f : Formula) (hu : ¬ satisfazivel f) (out : List Bool) (bound : ℕ)
    (run : Turing.TM2OutputsInTime decTM (codificaSoFormula f) (some out) bound) :
    2^(codificaSoFormula f).length ≤ bound := by
  change EvalsToInTime machine (Turing.initList decTM (codificaSoFormula f))
    (some (Turing.haltList decTM out)) bound at run
  exact (actual_lower f hu out run.toEvalsTo).trans run.steps_le_m

theorem actual_sandwich (f : Formula) (hu : ¬ satisfazivel f) :
    ∃ run : EvalsTo machine (Turing.initList decTM (codificaSoFormula f))
      (some (Turing.haltList decTM [decideSAT f])),
      2^(codificaSoFormula f).length ≤ run.steps ∧
      run.steps ≤ tempo (codificaSoFormula f).length := by
  obtain ⟨run⟩ := execucao f
  exact ⟨run.toEvalsTo,actual_lower f hu _ run.toEvalsTo,run.steps_le_m⟩

def conflict (i : ℕ) : Formula := [[(i,true)],[(i,false)]]

theorem conflict_unsat (i : ℕ) : ¬ satisfazivel (conflict i) := by
  rintro ⟨w,h⟩
  simp [conflict,verificaNaFita] at h
  obtain ⟨ht,hf⟩ := h
  rw [ht] at hf
  contradiction

theorem conflict_length (i : ℕ) :
    (codificaSoFormula (conflict i)).length = 2*i+6 := by
  simp [conflict,codificaSoFormula,codificaEntrada,codificaBits,codificaFormula,
    codificaClausula,codificaLiteral]
  omega

open Asymptotics Filter

theorem polynomial_small (p : Polynomial ℕ) :
    (fun n : ℕ => ((p.eval n : ℕ) : ℝ)) =o[atTop] (fun n => (2:ℝ)^n) := by
  induction p using Polynomial.induction_on' with
  | add p q hp hq => simpa only [Polynomial.eval_add,Nat.cast_add] using hp.add hq
  | monomial i a =>
    have h := isLittleO_pow_const_const_pow_of_one_lt (R:=ℝ) i (show 1 < (2:ℝ) by norm_num)
    simpa only [Polynomial.eval_monomial,Nat.cast_mul,Nat.cast_pow] using h.const_mul_left (a:ℝ)

theorem polynomial_loses (p : Polynomial ℕ) :
    ∃ m : ℕ, ∀ n ≥ m, p.eval n < 2^n := by
  obtain ⟨m,hm⟩ := eventually_atTop.1 ((polynomial_small p).def (show (0:ℝ)<1/2 by norm_num))
  refine ⟨m,?_⟩
  intro n hn
  have h := hm n hn
  simp only [Real.norm_of_nonneg (Nat.cast_nonneg (p.eval n)),
    Real.norm_of_nonneg (show (0:ℝ) ≤ 2^n by positivity)] at h
  have h' : ((p.eval n : ℕ) : ℝ) < (2:ℝ)^n := by
    have hp : (0:ℝ) < 2^n := by positivity
    linarith
  exact_mod_cast h'

theorem no_polynomial_clock (p : Polynomial ℕ) :
    ¬ (∀ f : Formula, Nonempty (Turing.TM2OutputsInTime decTM (codificaSoFormula f)
      (some (codificaSaida (decideSAT f))) (p.eval (codificaSoFormula f).length))) := by
  intro h
  obtain ⟨m,hm⟩ := polynomial_loses p
  obtain ⟨r⟩ := h (conflict m)
  have lb := paid_lower _ (conflict_unsat m) _ _ r
  have hl := conflict_length m
  exact (Nat.not_lt_of_ge lb) (hm _ (by omega))

/-- A polynomial decider would need a different machine or alphabet maps
    from the data of this fixed exhaustive decider. -/
theorem distinct_presentation
    (M : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT) :
    M.toTM2ComputableAux ≠ oDecisorExaustivo.toTM2ComputableAux := by
  rcases M with ⟨B,p,h⟩
  change B ≠ oDecisorExaustivo.toTM2ComputableAux
  intro e
  subst B
  apply no_polynomial_clock p
  intro f
  have r := h f
  change Turing.TM2OutputsInTime decTM (List.map id (codificaSoFormula f))
    (some (List.map id (codificaSaida (decideSAT f))))
    (p.eval (codificaSoFormula f).length) at r
  rw [List.map_id,List.map_id] at r
  exact ⟨r⟩

end ActualSteps418

#print axioms ActualSteps418.start
#print axioms ActualSteps418.join
#print axioms ActualSteps418.charge
#print axioms ActualSteps418.long_search
#print axioms ActualSteps418.exponential_prefix
#print axioms ActualSteps418.prefix_le_halt
#print axioms ActualSteps418.actual_lower
#print axioms ActualSteps418.paid_lower
#print axioms ActualSteps418.actual_sandwich
#print axioms ActualSteps418.conflict_unsat
#print axioms ActualSteps418.conflict_length
#print axioms ActualSteps418.polynomial_small
#print axioms ActualSteps418.polynomial_loses
#print axioms ActualSteps418.no_polynomial_clock
#print axioms ActualSteps418.distinct_presentation
