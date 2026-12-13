import TGLExt.SimCompleta
import ConditionalPrefixReader
import CLRSLean.Chapter_34.Section_34_1_Polynomial_Time.Composition

set_option autoImplicit false

namespace GoalPNP.RawTotalSAT

open Turing TGLExt.PonteCookLevin TGLExt.APonteAoTM2 TGLExt.AMaquinaTM2DaVerificacao
open TGLExt.AFronteiraNaLinguaClassica

-- Pure characterization of a block of consecutive fixed-width assignments.

def Yes (p : FormulaCrua) (k : ℕ) (s : List Bool) : Prop :=
  ∃ low : List Bool, low.length = k ∧ verificaNaFita p (low ++ s).reverse = true

theorem yes_zero (p : FormulaCrua) (s : List Bool) :
    Yes p 0 s ↔ verificaNaFita p s.reverse = true := by
  simp [Yes]

theorem yes_succ (p : FormulaCrua) (k : ℕ) (s : List Bool) :
    Yes p (k+1) s ↔ Yes p k (false :: s) ∨ Yes p k (true :: s) := by
  constructor
  · rintro ⟨low, hlen, hread⟩
    rcases List.eq_nil_or_concat low with rfl | ⟨tail,b,rfl⟩
    · simp at hlen
    · have ht : tail.length = k := by simpa using hlen
      have hb : Yes p k (b :: s) := ⟨tail,ht,by
        simpa only [List.concat_eq_append,List.append_assoc,List.singleton_append] using hread⟩
      cases b
      · exact Or.inl hb
      · exact Or.inr hb
  · rintro (⟨low,hk,hr⟩ | ⟨low,hk,hr⟩)
    · exact ⟨low ++ [false], by simp [hk], by simpa only [List.append_assoc,
        List.singleton_append] using hr⟩
    · exact ⟨low ++ [true], by simp [hk], by simpa only [List.append_assoc,
        List.singleton_append] using hr⟩

theorem yes_root (p : FormulaCrua) : Yes p (codificaSoFormula p).length [] ↔ satisfazivel p := by
  constructor
  · rintro ⟨low,_,h⟩
    exact ⟨low.reverse,by simpa using h⟩
  · rintro ⟨w,hw⟩
    let padded := List.ofFn (fun i : Fin (codificaSoFormula p).length => (w[i.val]?).getD false)
    refine ⟨padded.reverse,by simp [padded],?_⟩
    simp only [List.append_nil, List.reverse_reverse]
    simp only [verificaNaFita, List.all_eq_true, List.any_eq_true, beq_iff_eq] at hw ⊢
    intro c hc
    obtain ⟨l,hl,h⟩ := hw c hc
    have hi : l.1 < (codificaSoFormula p).length := by
      rw [SharedResidualBudget.frontier_length]
      exact (indice_na_fita p hc hl).trans (Nat.lt_succ_self _)
    exact ⟨l,hl,by simp [padded,hi,h]⟩

-- Finite controller and the verifier it calls.

inductive PrivateStack | archive | count | scratch deriving DecidableEq, Fintype
inductive Phase
  | start | copy (archive : Bool) | restore (archive : Bool) | answer | carry | rebuild
  | wipeA (b : Bool) | wipeC (b : Bool) | wipeT (b : Bool)
  deriving DecidableEq, Fintype

abbrev Stack := PrivateStack ⊕ PilhaK
abbrev Label := Phase ⊕ Rotulo
abbrev Alpha : Stack → Type
  | .inl _ => Simbolo
  | .inr k => stackAlphabet k
abbrev Stmt := TM2.Stmt Alpha Label Estado
abbrev Cfg := TM2.Cfg Alpha Label Estado
abbrev z : Estado := (none,false,false)
def sel (b : Bool) : Stack := .inl (if b then .archive else .count)
def jump (l : Label) : Stmt := .load (fun _ => z) (.goto (fun _ => l))
def go (q : Phase) := jump (.inl q)
def getSymbol (s : Estado) := s.1.getD .zero
def popWord (k : Stack) (h : Alpha k = Simbolo) (yes no : Stmt) : Stmt :=
  .pop k (fun _ x => (x.map (cast h),false,false)) (.branch (fun s => s.1.isSome) yes no)
def privatePop (k : PrivateStack) := popWord (.inl k) rfl
def sym (b : Bool) : Simbolo := if b then .um else .zero
def W (bs : List Bool) := codificaBits bs

def liftVerifier : aMaquinaTM2.Stmt → Stmt
  | .push k f q => .push (.inr k) f (liftVerifier q)
  | .pop k f q => .pop (.inr k) f (liftVerifier q)
  | .peek k f q => .peek (.inr k) f (liftVerifier q)
  | .load f q => .load f (liftVerifier q)
  | .branch h a b => .branch h (liftVerifier a) (liftVerifier b)
  | .goto l => .goto (fun v => .inr (l v))
  | .halt => .goto (fun _ => .inl .answer)

def controller : Phase → Stmt
  | .start => popWord (.inr .entrada) rfl
      (.push (.inl .archive) getSymbol (.push (.inl .count) (fun _ => .zero) (go .start)))
      (go (.copy false))
  | .copy b => popWord (sel b) (by cases b <;> rfl)
      (.push (.inl .scratch) getSymbol (.push (.inr .entrada) getSymbol (go (.copy b))))
      (go (.restore b))
  | .restore b => privatePop .scratch
      (.push (sel b) (fun s => cast (by cases b <;> rfl) (getSymbol s)) (go (.restore b)))
      (if b then jump (.inr .preparar) else go (.copy true))
  | .answer => .pop (.inr .saida) (fun _ x => (none,x.getD false,false))
      (.branch (fun s => s.2.1) (go (.wipeA true)) (go .carry))
  | .carry => privatePop .count
      (.branch (fun s => match s.1 with | some .um => true | _ => false)
        (.push (.inl .scratch) (fun _ => .zero) (go .carry))
        (.push (.inl .count) (fun _ => .um) (go .rebuild)))
      (go (.wipeA false))
  | .rebuild => privatePop .scratch
      (.push (.inl .count) (fun _ => .zero) (go .rebuild)) (go (.copy false))
  | .wipeA b => privatePop .archive (go (.wipeA b)) (go (.wipeC b))
  | .wipeC b => privatePop .count (go (.wipeC b)) (go (.wipeT b))
  | .wipeT b => privatePop .scratch (go (.wipeT b))
      (.push (.inr .saida) (fun _ => b) (.load (fun _ => z) .halt))

def machine : FinTM2 where
  K := Stack
  k₀ := .inr .entrada
  k₁ := .inr .saida
  Γ := Alpha
  Γk₀Fin := inferInstanceAs (Fintype Simbolo)
  Λ := Label
  main := .inl .start
  σ := Estado
  initialState := z
  m | .inl phase => controller phase | .inr l => liftVerifier (oPrograma l)

def banks (a count tmp : List Simbolo) (cs : ∀ k, List (stackAlphabet k)) : ∀ k, List (Alpha k)
  | .inl .archive => a | .inl .count => count | .inl .scratch => tmp | .inr k => cs k
def ctrl (q : Phase) (a c t input : List Simbolo) (out : List Bool := []) : Cfg :=
  ⟨some (.inl q), z, banks a c t (TGLExt.SimTM2.tapes input [] [] [] out)⟩
def embedded (a count tmp : List Simbolo) (v : aMaquinaTM2.Cfg) : Cfg :=
  ⟨some (v.l.elim (.inl .answer) Sum.inr), v.var, banks a count tmp v.stk⟩

def Goes (a b : Cfg) : Prop := Nonempty (StateTransition.EvalsTo machine.step a (some b))
theorem Goes.one {a b : Cfg} (h : machine.step a = some b) : Goes a b := ⟨⟨1,h⟩⟩
theorem Goes.trans {a b c : Cfg} (u : Goes a b) (v : Goes b c) : Goes a c :=
  u.elim fun x => v.elim fun y => ⟨StateTransition.EvalsTo.trans _ _ _ _ x y⟩

macro "raw_step" : tactic => `(tactic|
  (simp [FinTM2.step, TM2.step, TM2.stepAux, machine, controller, privatePop, popWord, getSymbol,
     go, jump, sel, sym, ctrl, embedded, banks, TGLExt.SimTM2.tapes, W, codificaBits, *] <;>
    first | rfl | (congr <;> funext k <;> cases k with
      | inl e => cases e <;> rfl
      | inr e => cases e <;> rfl)))

-- Physical transitions of the controller.

private def cpPhase (q : Phase) (b : Bool) (src other tmp input : List Simbolo) : Cfg :=
  if b then ctrl q src other tmp input else ctrl q other src tmp input

private def cpDone (b : Bool) (src other input : List Simbolo) : Cfg :=
  if b then embedded src other [] (initList aMaquinaTM2 input)
  else ctrl (.copy true) other src [] input

private theorem cpDrain (b : Bool) (src other tmp input : List Simbolo) :
    Goes (cpPhase (.copy b) b src other tmp input)
      (cpPhase (.restore b) b [] other (src.reverse ++ tmp) (src.reverse ++ input)) := by
  induction src generalizing tmp input with
  | nil =>
    simp only [List.reverse_nil, List.nil_append]
    apply Goes.one
    cases b <;> simp only [cpPhase, Bool.false_eq_true, ↓reduceIte] <;> raw_step
  | cons x xs ih =>
    have h : Goes (cpPhase (.copy b) b (x :: xs) other tmp input)
        (cpPhase (.copy b) b xs other (x :: tmp) (x :: input)) := by
      apply Goes.one
      cases b <;> simp only [cpPhase, Bool.false_eq_true, ↓reduceIte] <;> raw_step
    simpa only [List.reverse_cons, List.append_assoc, List.singleton_append] using
      h.trans (ih (x :: tmp) (x :: input))

private theorem cpInitVerifier (input : List Simbolo) :
    initList aMaquinaTM2 input =
      (⟨some .preparar,z,TGLExt.SimTM2.tapes input [] [] [] []⟩ : aMaquinaTM2.Cfg) := by
  unfold initList
  congr 1
  funext k
  cases k <;> rfl

private theorem cpRestore (b : Bool) (tmp src other input : List Simbolo) :
    Goes (cpPhase (.restore b) b src other tmp input)
      (cpDone b (tmp.reverse ++ src) other input) := by
  induction tmp generalizing src with
  | nil =>
    simp only [List.reverse_nil, List.nil_append]
    apply Goes.one
    cases b <;> simp only [cpPhase, cpDone, cpInitVerifier, Bool.false_eq_true, ↓reduceIte] <;> raw_step
  | cons x xs ih =>
    have h : Goes (cpPhase (.restore b) b src other (x :: xs) input)
        (cpPhase (.restore b) b (x :: src) other xs input) := by
      apply Goes.one
      cases b <;> simp only [cpPhase, Bool.false_eq_true, ↓reduceIte] <;> raw_step
    simpa only [List.reverse_cons, List.append_assoc, List.singleton_append] using
      h.trans (ih (x :: src))

private theorem cpRound (b : Bool) (src other input : List Simbolo) :
    Goes (cpPhase (.copy b) b src other [] input) (cpDone b src other (src.reverse ++ input)) := by
  have h := cpDrain b src other [] input
  simp only [List.append_nil] at h
  simpa only [List.reverse_reverse, List.append_nil] using
    h.trans (cpRestore b src.reverse [] other (src.reverse ++ input))

private theorem cpStart (w a c : List Simbolo) :
    Goes (ctrl .start a c [] w)
      (ctrl (.copy false) (w.reverse ++ a) (List.replicate w.length .zero ++ c) [] []) := by
  induction w generalizing a c with
  | nil =>
    simp only [List.reverse_nil, List.nil_append, List.length_nil, List.replicate_zero]
    apply Goes.one
    raw_step
  | cons x xs ih =>
    have h : Goes (ctrl .start a c [] (x :: xs)) (ctrl .start (x :: a) (.zero :: c) [] xs) := by
      apply Goes.one
      raw_step
    simpa only [List.reverse_cons, List.append_assoc, List.singleton_append, List.length_cons,
      List.replicate_add, List.replicate_one] using h.trans (ih (x :: a) (.zero :: c))

theorem initial_copy (w : List Simbolo) :
    Goes (initList machine w) (ctrl (.copy false) w.reverse (W (List.replicate w.length false)) [] []) := by
  have hi : initList machine w = ctrl .start [] [] [] w := by
    unfold initList ctrl
    congr 1
    funext k
    rcases k with e | e <;> cases e <;> rfl
  rw [hi]
  simpa [W, codificaBits] using cpStart w [] []

theorem prepare_again (w : List Simbolo) (bs : List Bool) :
    Goes (ctrl (.copy false) w.reverse (W bs) [] [])
      (embedded w.reverse (W bs) [] (initList aMaquinaTM2 (w ++ W bs.reverse))) := by
  have h := cpRound false (W bs) w.reverse []
  simp only [cpPhase, cpDone, Bool.false_eq_true, ↓reduceIte, List.append_nil] at h
  have h' := cpRound true w.reverse (W bs) (W bs).reverse
  simp only [cpPhase, cpDone, ↓reduceIte, List.reverse_reverse] at h'
  simpa [W, codificaBits] using h.trans h'

-- Composition of the runs and total output.

private theorem update_inner (a c t : List Simbolo) (s : ∀ k, List (stackAlphabet k))
    (k : PilhaK) (w : List (stackAlphabet k)) :
    Function.update (banks a c t s) (.inr k) w = banks a c t (Function.update s k w) := by
  funext j
  cases j with
  | inl i => cases i <;> rfl
  | inr i =>
    by_cases h : i = k
    · subst i; simp [banks]
    · have no : (Sum.inr i : Stack) ≠ .inr k := fun e => h (Sum.inr.inj e)
      simp [Function.update_of_ne no,Function.update_of_ne h,banks]

private theorem lift_aux (a c t : List Simbolo) (q : aMaquinaTM2.Stmt) (v : Estado)
    (s : ∀ k, List (stackAlphabet k)) :
    TM2.stepAux (liftVerifier q) v (banks a c t s) = embedded a c t (TM2.stepAux q v s) := by
  induction q generalizing v s with
  | push k f q ih => simp only [liftVerifier, TM2.stepAux, update_inner]; apply ih
  | pop k f q ih => simp only [liftVerifier, TM2.stepAux, update_inner]; apply ih
  | peek k f q ih => exact ih _ _
  | load f q ih => exact ih _ _
  | branch h q r hq hr => cases e : h v <;> simp [liftVerifier,TM2.stepAux,e,hq,hr]
  | goto f => rfl
  | halt => rfl

/-- An actual call returns its verdict without touching the caller's saved original and counter. -/
theorem saved_verifier (p : FormulaCrua) (bs : List Bool) (a c : List Simbolo) :
    Goes (embedded a c [] (initList aMaquinaTM2 (codificaEntrada (p,bs))))
      (ctrl .answer a c [] [] [verificaNaFita p bs]) := by
  obtain ⟨call⟩ := TGLExt.SimTM2.simulacao_completa (p,bs)
  have sim (v : aMaquinaTM2.Cfg) (active : aMaquinaTM2.step v ≠ none) :
      machine.step (embedded a c [] v) = Option.map (embedded a c []) (aMaquinaTM2.step v) := by
    rcases v with ⟨_ | l,r,s⟩
    · exact (active rfl).elim
    · exact congrArg some (lift_aux a c [] (oPrograma l) r s)
  have lifted := Turing.TM2Comp.evalsTo_lift (embedded a c []) call.toEvalsTo (by rfl) sim
  have stop : embedded a c [] (haltList aMaquinaTM2 [verificaNaFita p bs]) =
      ctrl .answer a c [] [] [verificaNaFita p bs] := by
    unfold embedded haltList ctrl
    congr 1
    funext j
    rcases j with k | k <;> cases k <;> rfl
  rw [← stop]
  exact ⟨lifted⟩

private theorem answer_true (a c : List Simbolo) :
    Goes (ctrl .answer a c [] [] [true]) (ctrl (.wipeA true) a c [] []) := by
  apply Goes.one; raw_step
private theorem answer_false (a c : List Simbolo) :
    Goes (ctrl .answer a c [] [] [false]) (ctrl .carry a c [] []) := by
  apply Goes.one; raw_step
private def zeros (n : ℕ) : List Simbolo := List.replicate n .zero
private theorem carry0 (a : List Simbolo) (bs : List Bool) (k : ℕ) :
    Goes (ctrl .carry a (W (false::bs)) (zeros k) [] )
      (ctrl .rebuild a (W (true::bs)) (zeros k) []) := by apply Goes.one; raw_step
private theorem carry1 (a : List Simbolo) (bs : List Bool) (k : ℕ) :
    Goes (ctrl .carry a (W (true::bs)) (zeros k) [] )
      (ctrl .carry a (W bs) (zeros (k+1)) []) := by
  apply Goes.one; simp only [zeros,List.replicate_succ]; raw_step
private theorem full_carry (a : List Simbolo) (k : ℕ) :
    Goes (ctrl .carry a [] (zeros k) []) (ctrl (.wipeA false) a [] (zeros k) []) := by
  apply Goes.one; raw_step

private theorem rebuild (a c : List Simbolo) (k : ℕ) :
    Goes (ctrl .rebuild a c (zeros k) []) (ctrl (.copy false) a (zeros k ++ c) [] []) := by
  induction k generalizing c with
  | zero => apply Goes.one; simp only [zeros,List.replicate_zero,List.nil_append]; raw_step
  | succ k ih =>
    have one : Goes (ctrl .rebuild a c (zeros (k+1)) [])
        (ctrl .rebuild a (.zero::c) (zeros k) []) := by
      apply Goes.one; simp only [zeros,List.replicate_succ]; raw_step
    have perm : zeros k ++ (.zero::c) = zeros (k+1) ++ c := by
      rw [← List.singleton_append, ← List.append_assoc]
      congr 1
      rw [zeros,zeros,List.replicate_succ']
    exact perm ▸ one.trans (ih (.zero::c))

private theorem wipeT (t : List Simbolo) (b : Bool) :
    Goes (ctrl (.wipeT b) [] [] t []) (haltList machine [b]) := by
  induction t with
  | nil =>
    apply Goes.one
    have stop : haltList machine [b] =
        (⟨none,z,banks [] [] [] (TGLExt.SimTM2.tapes [] [] [] [] [b])⟩ : Cfg) := by
      unfold haltList
      congr 1
      funext j
      rcases j with k | k <;> cases k <;> rfl
    rw [stop]; raw_step
  | cons x t ih =>
    apply Goes.trans (b := ctrl (.wipeT b) [] [] t [])
    · apply Goes.one; raw_step
    · exact ih
private theorem wipeC (c t : List Simbolo) (b : Bool) :
    Goes (ctrl (.wipeC b) [] c t []) (haltList machine [b]) := by
  induction c with
  | nil =>
    apply Goes.trans (b := ctrl (.wipeT b) [] [] t [])
    · apply Goes.one; raw_step
    · exact wipeT t b
  | cons x c ih =>
    apply Goes.trans (b := ctrl (.wipeC b) [] c t [])
    · apply Goes.one; raw_step
    · exact ih
private theorem finish (a c t : List Simbolo) (b : Bool) :
    Goes (ctrl (.wipeA b) a c t []) (haltList machine [b]) := by
  induction a with
  | nil =>
    apply Goes.trans (b := ctrl (.wipeC b) [] c t [])
    · apply Goes.one; raw_step
    · exact wipeC c t b
  | cons x a ih =>
    apply Goes.trans (b := ctrl (.wipeA b) a c t [])
    · apply Goes.one; raw_step
    · exact ih

private def startBlock (p : FormulaCrua) (k : ℕ) (s : List Bool) : Cfg :=
  ctrl (.copy false) (codificaSoFormula p).reverse (W (List.replicate k false ++ s)) [] []

private def exhausted (p : FormulaCrua) (k : ℕ) (s : List Bool) : Cfg :=
  ctrl .carry (codificaSoFormula p).reverse (W s) (zeros k) []

/-- The low bits visit their entire block, stopping as soon as a witness is found.
    On refusal the carry returns exactly to the unvisited higher bits. -/
private theorem block (p : FormulaCrua) (k : ℕ) (s : List Bool) :
    (Yes p k s → Goes (startBlock p k s) (haltList machine [true])) ∧
    (¬ Yes p k s → Goes (startBlock p k s) (exhausted p k s)) := by
  induction k generalizing s with
  | zero =>
    let a := (codificaSoFormula p).reverse
    have tape : codificaSoFormula p ++ W s.reverse = codificaEntrada (p,s.reverse) := by
      simp [codificaSoFormula, codificaEntrada, W, codificaBits]
    have prep := prepare_again (codificaSoFormula p) s
    rw [tape] at prep
    have call : Goes (startBlock p 0 s) (ctrl .answer a (W s) [] [] [verificaNaFita p s.reverse]) :=
      prep.trans (saved_verifier p s.reverse a (W s))
    constructor
    · intro hy
      rw [(yes_zero p s).mp hy] at call
      exact (call.trans (answer_true a (W s))).trans (finish a (W s) [] true)
    · intro hn
      have hf : verificaNaFita p s.reverse = false := by
        cases h : verificaNaFita p s.reverse with
        | false => rfl
        | true => exact (hn ((yes_zero p s).mpr h)).elim
      rw [hf] at call
      exact call.trans (answer_false a (W s))
  | succ k ih =>
    let a := (codificaSoFormula p).reverse
    have first : startBlock p (k+1) s = startBlock p k (false :: s) := by
      simp only [startBlock, List.replicate_succ' (a := false), List.append_assoc,
        List.singleton_append]
    have next : Goes (exhausted p k (false :: s)) (startBlock p k (true :: s)) := by
      simpa [exhausted, startBlock, W, zeros, codificaBits, a] using
        (carry0 a s k).trans (rebuild a (W (true::s)) k)
    have doneBlock : Goes (exhausted p k (true :: s)) (exhausted p (k+1) s) := carry1 a s k
    rw [first]
    constructor
    · intro hy
      by_cases hl : Yes p k (false :: s)
      · exact (ih (false :: s)).1 hl
      · have hr := ((yes_succ p k s).mp hy).resolve_left hl
        exact (((ih (false :: s)).2 hl).trans next).trans ((ih (true :: s)).1 hr)
    · intro hn
      have hl : ¬ Yes p k (false :: s) := fun h => hn ((yes_succ p k s).mpr (.inl h))
      have hr : ¬ Yes p k (true :: s) := fun h => hn ((yes_succ p k s).mpr (.inr h))
      exact ((((ih (false :: s)).2 hl).trans next).trans ((ih (true :: s)).2 hr)).trans doneBlock

theorem total_outputs (p : FormulaCrua) :
    Nonempty (TM2Outputs machine (codificaSoFormula p) (some (codificaSaida (decideSAT p)))) := by
  classical
  let w := codificaSoFormula p
  have initial : Goes (initList machine w) (startBlock p w.length []) := by
    simpa only [startBlock, List.append_nil] using initial_copy w
  have run := block p w.length []
  by_cases hs : satisfazivel p
  · have bit : decideSAT p = true := by simp [decideSAT, hs]
    rw [bit]
    exact initial.trans (run.1 ((yes_root p).mpr hs))
  · have bit : decideSAT p = false := by simp [decideSAT, hs]
    rw [bit]
    have no := run.2 (fun hy => hs ((yes_root p).mp hy))
    exact ((initial.trans no).trans (full_carry w.reverse w.length)).trans
      (finish w.reverse [] (zeros w.length) false)

/-- A deterministic TM2 with a clean Boolean output on every encoded raw formula. -/
noncomputable def total : TM2Computable codificaSoFormula codificaSaida decideSAT where
  tm := machine
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  outputsFun p := by
    change TM2Outputs machine ((codificaSoFormula p).map id)
      (some ((codificaSaida (decideSAT p)).map id))
    simpa only [List.map_id] using (Classical.choice (total_outputs p))

end GoalPNP.RawTotalSAT

#print axioms GoalPNP.RawTotalSAT.total_outputs
#print axioms GoalPNP.RawTotalSAT.total
