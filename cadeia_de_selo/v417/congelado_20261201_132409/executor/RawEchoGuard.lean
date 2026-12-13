import TGLExt.PonteCookLevin
import TGLExt.AFronteiraNaLinguaClassica
import FirstReadEcho

set_option autoImplicit false
namespace GoalPNP.RawEchoGuard

open Turing TGLExt.APonteAoTM2 TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica

def guardResult (p : FormulaCrua) : Option Bool :=
  if p.any List.isEmpty then some false else if p.all (fun c => c.any Prod.snd) then some true else none

-- SAT soundness

theorem reject_empty (p : FormulaCrua) (h : p.any List.isEmpty = true) :
    decideSAT p = false := by
  classical
  rw [decideSAT, decide_eq_false_iff_not]
  obtain ⟨c,hc,empty⟩ := List.any_eq_true.mp h
  have he : c = [] := List.isEmpty_iff.mp empty
  subst c
  rintro ⟨bs,verified⟩
  unfold verificaNaFita at verified
  have impossible := List.all_eq_true.mp verified [] hc
  simp at impossible

theorem accept_positive (p : FormulaCrua) (h : p.all (fun c => c.any Prod.snd) = true) :
    decideSAT p = true := by
  classical
  rw [decideSAT, decide_eq_true_eq]
  refine ⟨List.ofFn (fun _ : Fin (nomesDaFita p) => true), ?_⟩
  unfold verificaNaFita
  apply List.all_eq_true.mpr
  intro c hc
  obtain ⟨l,hl,hp⟩ := List.any_eq_true.mp (List.all_eq_true.mp h c hc)
  apply List.any_eq_true.mpr
  exact ⟨l,hl,by simp [indice_na_fita p hc hl,hp]⟩

theorem guardResult_sound (p : FormulaCrua) (b : Bool) (h : guardResult p = some b) :
    decideSAT p = b := by
  unfold guardResult at h
  split at h
  next he => exact (reject_empty p he).trans (Option.some.inj h)
  next =>
    split at h
    next hp => exact (accept_positive p hp).trans (Option.some.inj h)
    next => contradiction

-- Summary carried by the finite control as the input symbols are popped.
structure Scan where
  emptySeen : Bool
  everyPositive : Bool
  seenLiteral : Bool
  seenPositive : Bool
  deriving DecidableEq, Fintype

def start : Scan := ⟨false,true,false,false⟩

def advance (s : Scan) : Simbolo → Scan
  | .litT => {s with seenLiteral := true, seenPositive := true}
  | .litF => {s with seenLiteral := true}
  | .fimC => ⟨s.emptySeen || !s.seenLiteral,s.everyPositive && s.seenPositive,false,false⟩
  | _ => s

def verdict (s : Scan) : Option Bool :=
  if s.emptySeen then some false else if s.everyPositive then some true else none

def code (v : Option Bool) : List Bool := v.toList

private theorem ticks (n : ℕ) (s : Scan) : (List.replicate n .tick).foldl advance s = s := by
  induction n with
  | zero => rfl
  | succ n ih => exact ih

private theorem literals (c : List (ℕ × Bool)) (s : Scan) :
    (c.flatMap codificaLiteral).foldl advance s =
      ⟨s.emptySeen,s.everyPositive,s.seenLiteral || !c.isEmpty,s.seenPositive || c.any Prod.snd⟩ := by
  induction c generalizing s with
  | nil => cases s; simp
  | cons l c ih =>
    rcases l with ⟨i,b⟩
    cases b <;> simp [codificaLiteral,List.foldl_append,advance,ticks,ih]

private theorem clause (c : List (ℕ × Bool)) (e a : Bool) :
    (codificaClausula c).foldl advance ⟨e,a,false,false⟩ =
      ⟨e || c.isEmpty,a && c.any Prod.snd,false,false⟩ := by
  simp [codificaClausula,List.foldl_append,literals,advance]

private theorem clauses (p : FormulaCrua) (e a : Bool) :
    (p.flatMap codificaClausula).foldl advance ⟨e,a,false,false⟩ =
      ⟨e || p.any List.isEmpty,a && p.all (fun c => c.any Prod.snd),false,false⟩ := by
  induction p generalizing e a with
  | nil => simp
  | cons c p ih => simp [List.foldl_append,clause,ih,Bool.or_assoc,Bool.and_assoc]

theorem scan_correct (p : FormulaCrua) :
    verdict ((codificaSoFormula p).foldl advance start) = guardResult p := by
  have enc : codificaSoFormula p = p.flatMap codificaClausula ++ [.fimF,.sep] := by
    simp [codificaSoFormula,codificaEntrada,codificaFormula,codificaBits,List.append_assoc]
  rw [enc,List.foldl_append]
  change verdict ((p.flatMap codificaClausula).foldl advance ⟨false,true,false,false⟩) = _
  rw [clauses]
  simp only [Bool.false_or,Bool.true_and,verdict,guardResult]

abbrev Alphabet : Bool → Type
  | false => Simbolo
  | true => Bool

private def finish (v : Option Bool) : TM2.Stmt Alphabet Scan (Option Simbolo) :=
  match v with
  | none => .halt
  | some b => .push true (fun _ => b) .halt

def machine : FinTM2 where
  K := Bool
  k₀ := false
  k₁ := true
  Γ := Alphabet
  Γk₀Fin := inferInstanceAs (Fintype Simbolo)
  Λ := Scan
  main := start
  σ := Option Simbolo
  initialState := none
  m s := .pop false (fun _ x => x) (.branch Option.isSome
    (.goto (fun r => advance s (r.getD .sep))) (finish (verdict s)))

private def tapes (w : List Simbolo) (o : List Bool) : (k : Bool) → List (Alphabet k)
  | false => w
  | true => o

private def cfg (l : Option Scan) (v : Option Simbolo) (w : List Simbolo) (o : List Bool) :
    machine.Cfg := ⟨l,v,tapes w o⟩

private theorem consume (s : Scan) (v : Option Simbolo) (a : Simbolo) (w : List Simbolo) :
    machine.step (cfg (some s) v (a::w) []) = some (cfg (some (advance s a)) (some a) w []) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl,rfl,funext ?_⟩
  intro k; cases k <;> rfl

private theorem stop (s : Scan) (v : Option Simbolo) :
    machine.step (cfg (some s) v [] []) = some (cfg none none [] (code (verdict s))) := by
  cases h : verdict s <;>
    simp [FinTM2.step,TM2.step,TM2.stepAux,machine,cfg,tapes,finish,h,code] <;>
    apply congrArg some <;> apply (TM2.Cfg.mk.injEq ..).mpr <;>
    refine ⟨rfl,rfl,funext ?_⟩ <;> intro k <;> cases k <;> rfl

private def tick (c : Option machine.Cfg) := c.bind machine.step

private theorem runWord (s : Scan) (v : Option Simbolo) (w : List Simbolo) :
    tick^[w.length+1] (some (cfg (some s) v w [])) =
      some (cfg none none [] (code (verdict (w.foldl advance s)))) := by
  induction w generalizing s v with
  | nil => exact stop s v
  | cons a w ih =>
    rw [List.length_cons,Function.iterate_succ_apply]
    have first : tick (some (cfg (some s) v (a::w) [])) = _ := consume s v a w
    rw [first]
    exact ih _ _

def outputs (p : FormulaCrua) :
    TM2OutputsInTime machine (codificaSoFormula p) (some (code (guardResult p)))
      ((codificaSoFormula p).length+1) := by
  let w := codificaSoFormula p
  have init : initList machine w = cfg (some start) none w [] := by
    apply (TM2.Cfg.mk.injEq ..).mpr
    refine ⟨rfl,rfl,funext ?_⟩; intro k; cases k <;> rfl
  have halt : haltList machine (code (guardResult p)) = cfg none none [] (code (guardResult p)) := by
    apply (TM2.Cfg.mk.injEq ..).mpr
    refine ⟨rfl,rfl,funext ?_⟩; intro k; cases k <;> rfl
  refine ⟨⟨w.length+1,?_⟩,le_rfl⟩
  change tick^[w.length+1] (some (initList machine w)) = some (haltList machine (code (guardResult p)))
  rw [init,runWord,halt,scan_correct]

noncomputable def classifier : TM2ComputableInPolyTime codificaSoFormula code guardResult where
  tm := machine
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := Polynomial.X + 1
  outputsFun := by
    intro p
    change TM2OutputsInTime machine ((codificaSoFormula p).map id) (some ((code (guardResult p)).map id)) _
    simpa only [List.map_id,Polynomial.eval_add,Polynomial.eval_X,Polynomial.eval_one] using outputs p

theorem continuation_iff (p : FormulaCrua) :
    guardResult p = none ↔ p.any List.isEmpty = false ∧ p.all (fun c => c.any Prod.snd) = false := by
  cases he : p.any List.isEmpty <;> cases hp : p.all (fun c => c.any Prod.snd) <;>
    simp [guardResult,he,hp]

def outputs_decided (p : FormulaCrua) (b : Bool) (hit : guardResult p = some b) :
    TM2OutputsInTime machine (codificaSoFormula p) (some (codificaSaida (decideSAT p)))
      ((codificaSoFormula p).length+1) := by
  rw [guardResult_sound p b hit]
  simpa only [hit,code,Option.toList_some,codificaSaida] using outputs p

def outputs_continue (p : FormulaCrua) (unresolved : guardResult p = none) :
    TM2OutputsInTime machine (codificaSoFormula p) (some [])
      ((codificaSoFormula p).length+1) := by
  have run := outputs p
  rw [unresolved] at run
  exact run

/-- The empty continuation is itself an observable output of the completed pass. -/
theorem first_echo (p : FormulaCrua) (j : ℕ) :
    FirstReadEcho.echo machine (codificaSoFormula p) j =
      if j = (codificaSoFormula p).length+1 then some (code (guardResult p)) else none :=
  FirstReadEcho.echo_at_only machine (outputs p).toEvalsTo j

end GoalPNP.RawEchoGuard

#print axioms GoalPNP.RawEchoGuard.outputs
#print axioms GoalPNP.RawEchoGuard.classifier
#print axioms GoalPNP.RawEchoGuard.outputs_decided
#print axioms GoalPNP.RawEchoGuard.outputs_continue
#print axioms GoalPNP.RawEchoGuard.first_echo
