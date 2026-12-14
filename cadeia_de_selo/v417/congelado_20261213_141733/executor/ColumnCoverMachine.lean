import ClauseCoverDP
import UnaryColumnPass
import UnaryColumnBudget
import RepeatedSweepTM2
import TGLExt.ATetelestaiNaTM2

set_option autoImplicit false
namespace GoalPNP.ColumnCoverMachine
open Turing TGLExt.PonteCookLevin TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open ClauseCoverDP (Mask Frontier initial advance Outcome)
open UnaryColumns (peel hits)
open UnaryColumnBudget (mass)

def next {m : ℕ} (p : FormulaCrua) (f : Frontier m) :=
  advance f (hits m p false) (hits m p true)

/-- The extra pass sees only clause delimiters and returns the attained masks. -/
def finalMasks {m : ℕ} : ℕ → FormulaCrua → Frontier m → Frontier m
  | 0, _, f => f
  | fuel+1, p, f =>
    if p.flatten.isEmpty then f else finalMasks fuel (peel p) (next p f)

private theorem empty_clauses {p : FormulaCrua} (h : p.flatten.isEmpty = true) :
    ∀ c ∈ p, c = [] := by
  intro c hc
  cases c with
  | nil => rfl
  | cons a l =>
    have hm : a ∈ p.flatten := List.mem_flatten.mpr ⟨a::l,hc,List.mem_cons_self⟩
    simp [List.isEmpty_iff.mp h] at hm

theorem final_spec {m : ℕ} (fuel : ℕ) (p : FormulaCrua) (f : Frontier m)
    (large : mass p ≤ fuel) (z : Mask m) : z ∈ finalMasks fuel p f ↔ Outcome p f z := by
  induction fuel generalizing p f with
  | zero =>
    have empty : p.flatten.isEmpty = true := by
      cases h : p.flatten.isEmpty with
      | false => have := UnaryColumnBudget.peel_smaller p h; omega
      | true => rfl
    exact (ClauseCoverDP.terminal_outcome p f z (empty_clauses empty)).symm
  | succ fuel ih =>
    cases empty : p.flatten.isEmpty with
    | true => simpa [finalMasks,empty] using (ClauseCoverDP.terminal_outcome p f z (empty_clauses empty)).symm
    | false =>
      have := UnaryColumnBudget.peel_smaller p empty
      simpa [finalMasks,empty,next] using (ih (peel p) (next p f) (by omega)).trans
        (ClauseCoverDP.step_outcome p f z)

def finalFor (m : ℕ) (p : FormulaCrua) := finalMasks (mass p) p (initial m p)
def satDisplay {m : ℕ} (f : Frontier m) : Bool := decide (∅ ∈ f)

theorem verdict (m : ℕ) (p : FormulaCrua) (cap : p.length ≤ m) :
    satDisplay (finalFor m p) = decideSAT p := by
  apply Bool.eq_iff_iff.mpr
  simp only [satDisplay,finalFor,decideSAT,decide_eq_true_eq,TGLExt.ATetelestaiNaTM2.satisfazivel_iff_satcru]
  exact (final_spec (mass p) p (initial m p) le_rfl ∅).trans (ClauseCoverDP.initial_iff p cap)

abbrev Control (m : ℕ) := Option (Frontier m) × UnaryColumnPass.State m
def beginPass (m : ℕ) (f : Option (Frontier m)) : Control m := (f,UnaryColumnPass.start m)

def driver {m : ℕ} {A : Type} (display : Frontier m → A) :
    RepeatedSweepTM2.Driver (Control m) A where
  start := beginPass m none
  transition s a :=
    let t := UnaryColumnPass.step s.2 a
    ((s.1,t.1),t.2)
  finish s :=
    let f := s.1.getD {Finset.univ.filter fun i : Fin m => i.val < s.2.cursor.val}
    if s.2.live then .inr (beginPass m (some (advance f (s.2.hits false) (s.2.hits true))))
    else .inl (display f)

private theorem pass_eq {m : ℕ} {A : Type} (display : Frontier m → A) (prior : Option (Frontier m))
    (state : UnaryColumnPass.State m) (w : List Simbolo) :
    (driver display).pass (prior,state) w =
      let t := UnaryColumnPass.run state w
      ((prior,t.1),t.2) := by
  induction w generalizing state with
  | nil => rfl
  | cons a w ih =>
    exact congrArg (fun t : Control m × List Simbolo =>
      (t.1,(UnaryColumnPass.step state a).2.toList ++ t.2)) (ih (UnaryColumnPass.step state a).1)

private def execution {m : ℕ} {A : Type} (display : Frontier m → A) (fuel : ℕ)
    (p : FormulaCrua) (prior : Option (Frontier m)) (cap : p.length ≤ m) (large : mass p ≤ fuel) :
    Σ n : {i : ℕ // i ≤ fuel+1},
      (driver display).Runs (beginPass m prior) (codificaSoFormula p)
        (display (finalMasks fuel p (prior.getD (initial m p)))) n.val := by
  let d := driver display
  let f := prior.getD (initial m p)
  let s := (d.pass (beginPass m prior) (codificaSoFormula p)).1
  obtain ⟨word,col,live,rows⟩ := UnaryColumnPass.run_spec m p cap
  have actual : s = (prior,(UnaryColumnPass.run (UnaryColumnPass.start m) (codificaSoFormula p)).1) :=
    congrArg Prod.fst (pass_eq display prior _ _)
  have keep : (d.pass (beginPass m prior) (codificaSoFormula p)).2 = codificaSoFormula (peel p) := by
    simpa only [d,beginPass,pass_eq] using word
  have done (h : p.flatten.isEmpty = true) : d.finish s = .inl (display f) := by
    rw [actual]
    simp [d,driver,live,h,rows,f,ClauseCoverDP.initial,ClauseCoverDP.present]
  have again (h : p.flatten.isEmpty = false) :
      d.finish s = .inr (beginPass m (some (next p f))) := by
    rw [actual]
    simp [d,driver,live,h,rows,col,next,f,ClauseCoverDP.initial,ClauseCoverDP.present]
  cases empty : p.flatten.isEmpty with
  | true =>
    have fixed : finalMasks fuel p f = f := by cases fuel <;> simp [finalMasks,empty]
    refine ⟨⟨1,by omega⟩,.stop ?_⟩
    change d.finish s = .inl (display (finalMasks fuel p f))
    rw [fixed]
    exact done empty
  | false =>
    have smaller := UnaryColumnBudget.peel_smaller p empty
    cases fuel with
    | zero => omega
    | succ k =>
      have room : (peel p).length ≤ m := by simpa [UnaryColumns.peel] using cap
      obtain ⟨n,tail⟩ := execution display k (peel p) (some (next p f)) room (by omega)
      refine ⟨⟨n.val+1,by have := n.property; omega⟩, .more (again empty) ?_⟩
      change d.Runs _ (d.pass (beginPass m prior) (codificaSoFormula p)).2 _ _
      rw [keep]
      simpa only [finalMasks,empty,Bool.false_eq_true,if_false,Option.getD_some,f] using tail
termination_by fuel

noncomputable def time : Polynomial ℕ := (Polynomial.X+1)*(2*Polynomial.X+2)

/-- One concrete machine per fixed capacity, with no width or witness supplied on the tape. -/
def outputs {m : ℕ} {A : Type} [Fintype A] (display : Frontier m → A) (p : FormulaCrua)
    (cap : p.length ≤ m) :
    TM2OutputsInTime (driver display).machine (codificaSoFormula p)
      (some [display (finalFor m p)]) (time.eval (codificaSoFormula p).length) := by
  obtain ⟨n,run⟩ := execution display (mass p) p none cap le_rfl
  have h := (driver display).outputs run
  refine ⟨h.toEvalsTo,h.steps_le_m.trans ?_⟩
  have limit : mass p ≤ (codificaSoFormula p).length := by rw [UnaryColumnBudget.tape_length]; omega
  simp only [time,Polynomial.eval_mul,Polynomial.eval_add,Polynomial.eval_X,Polynomial.eval_one,
    Polynomial.eval_ofNat]
  exact Nat.mul_le_mul_right _ (n.property.trans (Nat.succ_le_succ limit))

abbrev Bounded (m : ℕ) := {p : FormulaCrua // p.length ≤ m}
noncomputable def poly (m : ℕ) :
    TM2ComputableInPolyTime (fun q : Bounded m => codificaSoFormula q.val)
      codificaSaida (fun q => decideSAT q.val) where
  tm := (driver (@satDisplay m)).machine
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := time
  outputsFun q := by
    change TM2OutputsInTime (driver (@satDisplay m)).machine ((codificaSoFormula q.val).map id)
      (some ((codificaSaida (decideSAT q.val)).map id)) _
    simp only [List.map_id, codificaSaida]
    rw [← verdict m q.val q.property]
    exact outputs (@satDisplay m) q.val q.property

end GoalPNP.ColumnCoverMachine

#print axioms GoalPNP.ColumnCoverMachine.final_spec
#print axioms GoalPNP.ColumnCoverMachine.verdict
#print axioms GoalPNP.ColumnCoverMachine.outputs
#print axioms GoalPNP.ColumnCoverMachine.poly
