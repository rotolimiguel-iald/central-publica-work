import RawTotalSAT
import ClauseJonesProduct
import CookLevinMachineBridge

set_option autoImplicit false
namespace GoalPNP.ClauseCostTape
open Turing TGLExt.APonteAoTM2 TGLExt.AMaquinaTM2DaVerificacao TGLExt.SimTM2
open TGLExt.PonteCookLevin

-- Cost semantics

open TGLExt.TraducaoTuring

/-- Number of clauses rejected by the concrete witness on the tape. -/
def rawCost (f : List (List (Nat × Bool))) (bs : List Bool) : Nat :=
  f.countP fun c => !(c.any fun p => bs[p.1]? == some p.2)

theorem rawCost_eq_custoCNF {n : ℕ} (φ : CNF n) (x : Fin n → Bool) :
    rawCost (aFormulaNaFita φ) (aAtribuicaoNaFita x) = custoCNF φ x := by
  simp only [rawCost, aFormulaNaFita, aAtribuicaoNaFita, custoCNF, List.countP_map,
    Function.comp_def, List.any_map, o_bit_da_fita_e_o_da_casa, satisfeita]

/-- A single assignment's coefficient of the Jones product, read from its integral tape cost. -/
theorem jones_coordinate_from_tape {n : ℕ} (φ : CNF n) (s : ℝ)
    (v : ClauseJonesProduct.State n) (x : Fin n → Bool) :
    WithLp.ofLp (ClauseJonesProduct.product φ s v) x =
      ((Real.exp (-(s * (rawCost (aFormulaNaFita φ) (aAtribuicaoNaFita x) : ℝ))) : ℝ) : ℂ)
        * WithLp.ofLp v x := by
  rw [ClauseJonesProduct.product_eq_travaOp, travaOp_apply, trava_ofLp, rawCost_eq_custoCNF]

-- Unary marks are written directly on the external output stack.
def unary (n : ℕ) : Word := List.replicate n .um

def program : RawTotalSAT.Label → RawTotalSAT.Stmt
  | .inr .limparFormula =>
    .peek (.inr .formula) (fun v x => (v.1, x == some .fimC, v.2.2))
      (.branch (fun v => v.2.1)
        (.pop (.inr .formula) (fun v _ => v) (.push (.inl .count) (fun _ => .um)
          (.goto (fun _ => .inr .lerClausula))))
        (.pop (.inr .formula) (fun v _ => v) (.goto (fun _ => .inr .limparEntrada))))
  | .inr .escrever => .load (fun _ => RawTotalSAT.z) .halt
  | .inr l => RawTotalSAT.liftVerifier (oPrograma l)
  | .inl _ => .halt

def machine : FinTM2 := { RawTotalSAT.machine with
  k₁ := .inl .count
  main := .inr .preparar
  m := program }

def marked (n : ℕ) := RawTotalSAT.embedded [] (unary n) []
def R (n : ℕ) (a b : RawTotalSAT.Cfg) : Prop :=
  Nonempty (StateTransition.EvalsToInTime machine.step a (some b) n)
namespace R
variable {a b c : RawTotalSAT.Cfg} {n m : ℕ}
theorem one (h : machine.step a = some b) : R 1 a b := ⟨⟨⟨1,h⟩,le_rfl⟩⟩
theorem trans (h : R n a b) (g : R m b c) : R (n+m) a c := by
  obtain ⟨h⟩ := h
  obtain ⟨g⟩ := g
  rw [Nat.add_comm]
  exact ⟨StateTransition.EvalsToInTime.trans _ _ _ _ _ _ h g⟩
theorem mono (h : R n a b) (e : n ≤ m) : R m a b := by
  obtain ⟨h⟩ := h
  exact ⟨⟨h.toEvalsTo,h.steps_le_m.trans e⟩⟩
end R

-- Simulation of v415 segments before their cleanup boundary.

def good : Option Rotulo → Bool
  | none | some .limparFormula | some .limparEntrada | some .escrever => false
  | _ => true

private theorem good_before {a b : Config} (step : aMaquinaTM2.step a = some b)
    (hb : good b.l = true) : good a.l = true := by
  rcases a with ⟨_ | l,v,s⟩
  · cases step
  · cases l <;> try rfl
    all_goals simp only [FinTM2.step,TM2.step,aMaquinaTM2,oPrograma,TM2.stepAux] at step
    all_goals cases step
    all_goals try contradiction
    all_goals cases h₁ : (s .formula).head? <;> cases h₂ : (s .entrada).head? <;> simp_all [good]

open RawTotalSAT (banks embedded liftVerifier)

private theorem bankUpdate (m : ℕ) (s : ∀ k, List (stackAlphabet k)) (k : PilhaK)
    (v : List (stackAlphabet k)) :
    Function.update (banks [] (unary m) [] s) (.inr k) v =
      banks [] (unary m) [] (Function.update s k v) := by
  funext j
  rcases j with j | j
  · cases j <;> rfl
  · by_cases h : j = k
    · subst j; simp [banks]
    · have ht : (Sum.inr j : RawTotalSAT.Stack) ≠ .inr k := fun e => h (Sum.inr.inj e)
      simp [Function.update_of_ne ht,Function.update_of_ne h,banks]

private theorem lifted (m : ℕ) (q : aMaquinaTM2.Stmt) (v : Estado)
    (s : ∀ k, List (stackAlphabet k)) :
    TM2.stepAux (liftVerifier q) v (banks [] (unary m) [] s) = marked m (TM2.stepAux q v s) := by
  induction q generalizing v s with
  | push k f q ih => simp only [liftVerifier,TM2.stepAux,bankUpdate]; apply ih
  | pop k f q ih => simp only [liftVerifier,TM2.stepAux,bankUpdate]; apply ih
  | peek k f q ih => exact ih _ _
  | load f q ih => exact ih _ _
  | branch h q r hq hr => cases e : h v <;> simp [liftVerifier,TM2.stepAux,e,hq,hr]
  | goto f => rfl
  | halt => rfl

private theorem sameStep (m : ℕ) {a b : Config} (step : aMaquinaTM2.step a = some b)
    (h : good a.l = true) : machine.step (marked m a) = some (marked m b) := by
  rcases a with ⟨_ | l,v,s⟩
  · contradiction
  · have hb : TM2.stepAux (oPrograma l) v s = b := Option.some.inj step
    subst b
    cases l <;> first | contradiction | exact congrArg some (lifted m _ v s)

private theorem liftSteps (m k : ℕ) {a b : Config}
    (h : (flip bind aMaquinaTM2.step)^[k] (some a) = some b) (hb : good b.l = true) :
    (flip bind machine.step)^[k] (some (marked m a)) = some (marked m b) := by
  induction k generalizing b with
  | zero => cases Option.some.inj h; rfl
  | succ k ih =>
    rw [Function.iterate_succ_apply'] at h ⊢
    cases e : (flip bind aMaquinaTM2.step)^[k] (some a) with
    | none => rw [e] at h; cases h
    | some c =>
      rw [e] at h
      have st : aMaquinaTM2.step c = some b := h
      have hc := good_before st hb
      rw [ih e hc]
      exact sameStep m st hc

theorem liftGood {n : ℕ} {a b : Config} (m : ℕ) (seg : Runs n a b) (h : good b.l = true) :
    R n (marked m a) (marked m b) := by
  obtain ⟨s⟩ := seg
  exact ⟨⟨⟨s.steps, liftSteps m s.steps s.evals_in_steps h⟩,s.steps_le_m⟩⟩

macro "cost_step" : tactic => `(tactic|
  (simp [FinTM2.step,TM2.step,TM2.stepAux,machine,program,marked,embedded,banks,cfg,tapes,
    unary,List.replicate_succ,oPrograma,liftVerifier,Option.elim, *] <;>
    first | rfl | (apply congrArg some; apply (TM2.Cfg.mk.injEq ..).mpr; refine ⟨rfl,rfl,?_⟩; funext k; cases k with
      | inl e => cases e <;> rfl
      | inr e => cases e <;> rfl)))

-- Scan clauses and accumulate unary marks.

def hit (bs : List Bool) (p : ℕ × Bool) : Bool := bs[p.1]? == some p.2

def clauseCost (c : List (ℕ × Bool)) : ℕ :=
  4 * (c.map Prod.fst).sum + 10 * c.length + (codificaClausula c).length + 1

private theorem encC_cons (p : ℕ × Bool) (c : List (ℕ × Bool)) :
    codificaClausula (p :: c) = codificaLiteral p ++ codificaClausula c := by
  simp [codificaClausula, List.append_assoc]

private theorem costC_cons (p : ℕ × Bool) (c : List (ℕ × Bool)) :
    clauseCost (p :: c) = 4*p.1 + 10 + (codificaLiteral p).length + clauseCost c := by
  simp [clauseCost, encC_cons, Nat.mul_add]
  omega

private theorem safeTail (c : List (ℕ × Bool)) (tail : Word) :
    (codificaClausula c ++ tail).head? ≠ some Simbolo.tick := by
  cases c with
  | nil => simp [codificaClausula]
  | cons p c =>
    rcases p with ⟨i,b⟩
    cases b <;> simp [encC_cons, codificaLiteral]

/-- Process one clause, keep the entire witness, and charge one mark precisely upon rejection. -/
theorem clause_run (c : List (ℕ × Bool)) (tail : Word) (bs : List Bool) (s : Estado)
    (entry : Rotulo) (he : entry = .lerClausula ∨ entry = .proximoLiteralCheck) (m : ℕ) :
    ∃ t : Estado, R (clauseCost c)
      (marked m (cfg entry s (codificaBits bs) (codificaClausula c ++ tail) [] []))
      (marked (if c.any (hit bs) then m else m+1) (cfg .lerClausula t (codificaBits bs) tail [] [])) := by
  induction c generalizing s entry with
  | nil =>
    let clean : Estado := (s.1,false,s.2.2)
    let resume : Estado := (s.1,true,s.2.2)
    have enter : R 1 (marked m (cfg entry s (codificaBits bs) (.fimC :: tail) [] []))
        (marked m (cfg .limparFormula clean (codificaBits bs) (.fimC :: tail) [] [])) := by
      apply R.one
      rcases he with rfl | rfl <;> dsimp only [clean] <;> cost_step
    have charge : R 1 (marked m (cfg .limparFormula clean (codificaBits bs) (.fimC :: tail) [] []))
        (marked (m+1) (cfg .lerClausula resume (codificaBits bs) tail [] [])) := by
      apply R.one
      dsimp only [clean, resume]
      cost_step
    exact ⟨resume, enter.trans charge⟩
  | cons p c ih =>
    rw [encC_cons, List.append_assoc]
    let state : Estado := (s.1,false,s.2.2)
    have first : Runs 1
        (cfg entry s (codificaBits bs) (codificaLiteral p ++ (codificaClausula c ++ tail)) [] [])
        (cfg .lerLiteral state (codificaBits bs) (codificaLiteral p ++ (codificaClausula c ++ tail)) [] []) := by
      apply Runs.one
      rcases p with ⟨j,b⟩
      rcases he with rfl | rfl <;> cases b <;> simp only [state,codificaLiteral,
        Bool.false_eq_true, ↓reduceIte, List.cons_append] <;> tmstep
    obtain ⟨u, lu⟩ := literal_run p bs (codificaClausula c ++ tail) (safeTail c tail) state
    rw [← show hit bs p = (bs[p.1]? == some p.2) from rfl] at lu
    have init := liftGood m first (by rfl)
    cases hh : hit bs p with
    | false =>
      simp only [hh, Bool.false_eq_true, ↓reduceIte] at lu
      obtain ⟨t,rest⟩ := ih u .proximoLiteralCheck (Or.inr rfl)
      refine ⟨t, ?_⟩
      simp only [List.any_cons, hh, Bool.false_or]
      apply ((init.trans (liftGood m lu (by rfl))).trans rest).mono
      rw [costC_cons]
      omega
    | true =>
      simp only [hh, ↓reduceIte] at lu
      obtain ⟨t, skip⟩ := skip_run c tail (codificaBits bs) u
      refine ⟨t, ?_⟩
      simp only [List.any_cons, hh, Bool.true_or, ↓reduceIte]
      apply ((init.trans (liftGood m lu (by rfl))).trans (liftGood m skip (by rfl))).mono
      rw [costC_cons]
      unfold clauseCost
      omega

-- Finish on empty tapes and account for all moves.

private theorem cleanInput (i : Word) (s : Estado) (m : ℕ) :
    R (i.length+2) (marked m (cfg .limparEntrada s i [] [] [])) (haltList machine (unary m)) := by
  induction i generalizing s with
  | nil =>
    have go : R 1 (marked m (cfg .limparEntrada s [] [] [] []))
        (marked m (cfg .escrever (s.1,s.2.1,true) [] [] [] [])) := by apply R.one; cost_step
    have stop : R 1 (marked m (cfg .escrever (s.1,s.2.1,true) [] [] [] []))
        (haltList machine (unary m)) := by
      apply R.one
      have halt : haltList machine (unary m) =
          (⟨none,RawTotalSAT.z,banks [] (unary m) [] (tapes [] [] [] [] [])⟩ : RawTotalSAT.Cfg) := by
        unfold haltList
        congr 1
        funext k
        rcases k with j | j <;> cases j <;> rfl
      rw [halt]; cost_step
    exact go.trans stop
  | cons x xs ih =>
    have go : R 1 (marked m (cfg .limparEntrada s (x::xs) [] [] []))
        (marked m (cfg .limparEntrada (s.1,s.2.1,false) xs [] [] [])) := by apply R.one; cost_step
    exact (go.trans (ih _)).mono (by simp; omega)

private def formulaCost (f : List (List (ℕ × Bool))) : ℕ :=
  4*(f.flatten.map Prod.fst).sum + 10*f.flatten.length + (codificaFormula f).length + f.length

private theorem encF_cons (c : List (ℕ × Bool)) (f : List (List (ℕ × Bool))) :
    codificaFormula (c::f) = codificaClausula c ++ codificaFormula f := by
  simp [codificaFormula,List.append_assoc]

private theorem costF_cons (c : List (ℕ × Bool)) (f : List (List (ℕ × Bool))) :
    formulaCost (c::f) = clauseCost c + formulaCost f := by
  simp [clauseCost,formulaCost,encF_cons,Nat.mul_add]
  omega

private theorem formula_run (f : List (List (ℕ × Bool))) (bs : List Bool) (s : Estado) (m : ℕ) :
    R (formulaCost f + bs.length + 3) (marked m (cfg .lerClausula s (codificaBits bs) (codificaFormula f) [] []))
      (haltList machine (unary (m + rawCost f bs))) := by
  induction f generalizing m s with
  | nil =>
    have endClause : R 1 (marked m (cfg .lerClausula s (codificaBits bs) [.fimF] [] []))
        (marked m (cfg .limparFormula (s.1,true,s.2.2) (codificaBits bs) [.fimF] [] [])) := by
      apply R.one; cost_step
    have endFormula : R 1 (marked m (cfg .limparFormula (s.1,true,s.2.2) (codificaBits bs) [.fimF] [] []))
        (marked m (cfg .limparEntrada (s.1,false,s.2.2) (codificaBits bs) [] [] [])) := by
      apply R.one; cost_step
    simpa [formulaCost,rawCost,codificaFormula,codificaBits,Nat.add_comm,Nat.add_left_comm,Nat.add_assoc] using
      (endClause.trans endFormula).trans (cleanInput (codificaBits bs) (s.1,false,s.2.2) m)
  | cons c f ih =>
    have seg := clause_run c (codificaFormula f) bs s .lerClausula (.inl rfl) m
    obtain ⟨t,seg⟩ := seg
    rw [encF_cons,costF_cons]
    have count : rawCost (c::f) bs = rawCost f bs + (if c.any (hit bs) then 0 else 1) := by
      change List.countP (fun d => !(d.any (hit bs))) (c::f) =
        List.countP (fun d => !(d.any (hit bs))) f + _
      cases e : c.any (hit bs) <;> simp [e]
    rw [count]
    cases e : c.any (hit bs) <;> simp only [e,Bool.false_eq_true,↓reduceIte,Nat.add_zero] at seg ⊢
    · simpa [Nat.add_assoc,Nat.add_comm,Nat.add_left_comm] using seg.trans (ih t (m+1))
    · simpa [Nat.add_assoc,Nat.add_comm,Nat.add_left_comm] using seg.trans (ih t m)

def readCost (p : List (List (ℕ × Bool)) × List Bool) : ℕ := rawCost p.1 p.2

theorem outputs (f : List (List (ℕ × Bool))) (bs : List Bool) :
    Nonempty (TM2OutputsInTime machine (codificaEntrada (f,bs)) (some (unary (rawCost f bs)))
      (20*(codificaEntrada (f,bs)).length+5)) := by
  obtain ⟨s,pre⟩ := prepare_run f bs
  have prep := liftGood 0 pre (by rfl)
  have ini : marked 0 (initList aMaquinaTM2 (codificaEntrada (f,bs))) =
      initList machine (codificaEntrada (f,bs)) := by
    unfold marked embedded initList
    congr 1
    funext k
    rcases k with j | j <;> cases j <;> rfl
  rw [ini] at prep
  have run := prep.trans (formula_run f bs s 0)
  simp only [Nat.zero_add] at run
  apply run.mono
  have h := a_forma_do_custo_e_polinomial (f,bs)
  simp only [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_X, Polynomial.eval_C] at h
  simp only [formulaCost,contaFases] at *
  omega

noncomputable def reader : TM2ComputableInPolyTime codificaEntrada unary readCost where
  tm := machine
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := Polynomial.C 20 * Polynomial.X + Polynomial.C 5
  outputsFun := by
    rintro ⟨f,bs⟩
    change TM2OutputsInTime machine ((codificaEntrada (f,bs)).map id) (some ((unary (rawCost f bs)).map id)) _
    simpa only [List.map_id,Polynomial.eval_add,Polynomial.eval_mul,Polynomial.eval_X,Polynomial.eval_C]
      using (Classical.choice (outputs f bs))

theorem outputs_custoCNF {n : ℕ} (φ : CNF n) (x : Fin n → Bool) :
    let tape := codificaEntrada (aFormulaNaFita φ,aAtribuicaoNaFita x)
    Nonempty (TM2OutputsInTime machine tape (some (unary (custoCNF φ x))) (20*tape.length+5)) := by
  simpa only [rawCost_eq_custoCNF] using (outputs (aFormulaNaFita φ) (aAtribuicaoNaFita x))

/-- Any observed clean output supplies the exact exponent for the selected coordinate. -/
theorem jones_of_output {n : ℕ} (φ : CNF n) (x : Fin n → Bool) (s : ℝ)
    (v : ClauseJonesProduct.State n) {out : Word} {steps : ℕ}
    (run : TM2OutputsInTime machine (codificaEntrada (aFormulaNaFita φ,aAtribuicaoNaFita x))
      (some out) steps) :
    WithLp.ofLp (ClauseJonesProduct.product φ s v) x =
      ((Real.exp (-(s * (out.length : ℝ))) : ℝ) : ℂ) * WithLp.ofLp v x := by
  obtain ⟨canonical⟩ := outputs_custoCNF φ x
  have word : out = unary (custoCNF φ x) :=
    GoalPNP.CookLevinMachineBridge.output_unique machine run canonical
  rw [word, unary, List.length_replicate]
  simpa only [rawCost_eq_custoCNF] using jones_coordinate_from_tape φ s v x

end GoalPNP.ClauseCostTape

#print axioms GoalPNP.ClauseCostTape.reader
#print axioms GoalPNP.ClauseCostTape.outputs_custoCNF
#print axioms GoalPNP.ClauseCostTape.jones_coordinate_from_tape
#print axioms GoalPNP.ClauseCostTape.jones_of_output
