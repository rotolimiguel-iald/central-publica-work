import ConditionalPrefixReader
import CookLevinMachineBridge
import CLRSLean.Chapter_34.Section_34_1_Polynomial_Time.Composition

set_option autoImplicit false

namespace GoalPNP.PreparedPrefixScan

open Turing Turing.TM2.Stmt TGLExt.PonteCookLevin TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica (codificaSoFormula)
open GoalPNP.ConditionalPrefixReader
open Turing.TM2Comp.TM2ComputableInPolyTime (comp_scratch)

abbrev Input := FormulaCrua × List Bool
private abbrev Tag := Option Bool
private abbrev src : Tag := none
private abbrev aux : Tag := some false
private abbrev out : Tag := some true
private abbrev form : Tag := none
private abbrev bits : Tag := some false
private abbrev emit : Tag := some true
private abbrev Stmt := TM2.Stmt (fun _ : Tag => Simbolo) Tag (Option Simbolo)
private def next (q : Tag) : Stmt := load (fun _ => none) (goto fun _ => q)
private def sym (b : Bool) : Simbolo := if b then .um else .zero
private def bitPair (b : Bool) : List Simbolo := [sym (!b), sym b]
private def pad (n : ℕ) : List Simbolo := List.replicate (2*n) .um
private theorem pad_succ (n : ℕ) : pad (n+1) = .um :: .um :: pad n := by
  unfold pad
  rw [show 2*(n+1) = (2*n+1)+1 by omega, List.replicate_succ, List.replicate_succ]

/-- Known bits replace one pair of open rails. Bits beyond the formula's address budget
are consumed but leave no additional cells. -/
private def place (b : Bool) : Stmt :=
  peek out (fun _ x => x) (branch Option.isSome
    (pop out (fun s _ => s) (pop out (fun s _ => s)
      (push aux (fun _ => sym (!b)) (push aux (fun _ => sym b) (next bits)))))
    (next bits))

def prepareMachine : FinTM2 where
  K := Tag
  k₀ := src
  k₁ := out
  Γ := fun _ => Simbolo
  Λ := Tag
  main := form
  σ := Option Simbolo
  initialState := none
  m
    | none => pop src (fun _ x => x) (branch (fun | some .sep => true | _ => false)
        (push aux (fun _ => .sep) (next bits))
        (push aux (fun s => s.getD .sep)
          (push out (fun _ => .um) (push out (fun _ => .um) (next form)))))
    | some false => pop src (fun _ x => x) (branch Option.isSome
        (branch (fun | some .um => true | _ => false) (place true) (place false)) (next emit))
    | some true => pop aux (fun _ x => x) (branch Option.isSome
        (push out (fun s => s.getD .sep) (next emit)) halt)

private abbrev Config := prepareMachine.Cfg
private def cfg (l : Option Tag) (i a o : List Simbolo) : Config :=
  ⟨l, none, fun | none => i | some false => a | some true => o⟩
private def tick (c : Option Config) := c.bind prepareMachine.step
private theorem tick_some (c : Config) : tick (some c) = prepareMachine.step c := rfl
local macro "pulse" : tactic => `(tactic|
  (simp [FinTM2.step, TM2.step, TM2.stepAux, prepareMachine, next, place, cfg, sym, pad,
      List.tail, List.head?, *] <;>
    congr <;> funext k <;> rcases k with _ | (_ | _) <;> rfl))

private theorem formula_cell (x : Simbolo) (h : x ≠ .sep) (w a : List Simbolo) (k : ℕ) :
    prepareMachine.step (cfg (some form) (x::w) a (pad k)) =
      some (cfg (some form) w (x::a) (pad (k+1))) := by
  rw [pad_succ]; cases x <;> first | exact (h rfl).elim | pulse

private theorem formula_end (w a : List Simbolo) (k : ℕ) :
    prepareMachine.step (cfg (some form) (.sep::w) a (pad k)) =
      some (cfg (some bits) w (.sep::a) (pad k)) := by pulse

private theorem known_cell (b : Bool) (w a : List Simbolo) (n : ℕ) :
    prepareMachine.step (cfg (some bits) (sym b :: w) a (pad (n+1))) =
      some (cfg (some bits) w (sym b :: sym (!b) :: a) (pad n)) := by
  rw [pad_succ]; cases b <;> pulse

private theorem extra_cell (b : Bool) (w a : List Simbolo) :
    prepareMachine.step (cfg (some bits) (sym b :: w) a []) =
      some (cfg (some bits) w a []) := by cases b <;> pulse

private theorem bits_end (a o : List Simbolo) :
    prepareMachine.step (cfg (some bits) [] a o) = some (cfg (some emit) [] a o) := by pulse

private theorem emit_cell (x : Simbolo) (a o : List Simbolo) :
    prepareMachine.step (cfg (some emit) [] (x::a) o) =
      some (cfg (some emit) [] a (x::o)) := by pulse

private theorem emit_end (o : List Simbolo) :
    prepareMachine.step (cfg (some emit) [] [] o) = some (cfg none [] [] o) := by pulse

private theorem scan_formula (f w a : List Simbolo) (safe : Simbolo.sep ∉ f) (k : ℕ) :
    tick^[f.length+1] (some (cfg (some form) (f ++ .sep::w) a (pad k))) =
      some (cfg (some bits) w (.sep :: (f.reverse ++ a)) (pad (k+f.length))) := by
  induction f generalizing k a with
  | nil => simpa [tick] using formula_end w a k
  | cons x xs ih =>
    have hx : x ≠ .sep := by intro e; subst x; simp at safe
    have hs : Simbolo.sep ∉ xs := fun h => safe (List.mem_cons_of_mem _ h)
    rw [List.length_cons, List.cons_append, Function.iterate_succ_apply, tick_some,
      formula_cell _ hx, ih _ hs]
    simp [List.reverse_cons, List.append_assoc, Nat.add_comm, Nat.add_left_comm]

private def known (k : ℕ) (bs : List Bool) := (bs.take k).flatMap bitPair

private theorem scan_bits (bs : List Bool) (n : ℕ) (a : List Simbolo) :
    tick^[bs.length+1] (some (cfg (some bits) (codificaBits bs) a (pad n))) =
      some (cfg (some emit) [] ((known n bs).reverse ++ a) (pad (n-bs.length))) := by
  induction bs generalizing a n with
  | nil => simpa [known, codificaBits,tick] using bits_end a (pad n)
  | cons b bs ih =>
    change tick^[bs.length+1+1] (some (cfg (some bits) (sym b :: codificaBits bs) a (pad n))) = _
    rw [Function.iterate_succ_apply, tick_some]
    cases n with
    | zero =>
      rw [show pad 0 = [] from rfl, extra_cell]
      simpa [known,pad] using ih 0 a
    | succ n =>
      rw [known_cell, ih]
      simp [known,bitPair,List.append_assoc]

private theorem restore (a o : List Simbolo) :
    tick^[a.length+1] (some (cfg (some emit) [] a o)) = some (cfg none [] [] (a.reverse ++ o)) := by
  induction a generalizing o with
  | nil => simpa [tick] using emit_end o
  | cons x a ih =>
    rw [List.length_cons, Function.iterate_succ_apply, tick_some, emit_cell, ih]
    simp [List.reverse_cons,List.append_assoc]

private theorem known_length (n : ℕ) (bs : List Bool) : (known n bs).length = 2*min n bs.length := by
  induction bs generalizing n with
  | nil => simp [known]
  | cons b bs ih =>
    cases n with
    | zero => simp [known]
    | succ n =>
      change (bitPair b ++ known n bs).length = _
      rw [List.length_append, ih, List.length_cons, Nat.succ_min_succ]
      change 2 + 2*min n bs.length = 2*(min n bs.length + 1)
      omega

private def ready (n : ℕ) (bs : List Bool) := known n bs ++ pad (n-bs.length)
private theorem ready_size (n : ℕ) (bs : List Bool) : (ready n bs).length = 2*n := by
  simp [ready, known_length, pad]
  omega

private theorem ready_read (n : ℕ) (bs : List Bool) (i : ℕ) (hl : i < n) (b : Bool) :
    (ready n bs)[2*i+(if b then 1 else 0)]? = some (sym (allowed bs[i]? b)) := by
  induction n generalizing bs i with
  | zero => omega
  | succ n ih =>
    cases bs with
    | nil =>
      cases b <;> simp [ready,known,pad,allowed,sym,
        show 2*i < 2*(n+1) by omega, show 2*i+1 < 2*(n+1) by omega]
    | cons v bs =>
      have cons : ready (n+1) (v::bs) = sym (!v) :: sym v :: ready n bs := by
        simp [ready,known,bitPair]
      rw [cons]
      cases i with
      | zero => cases b <;> cases v <;> rfl
      | succ i =>
        have e : 2*(i+1)+(if b then 1 else 0) = (2*i+(if b then 1 else 0))+1+1 := by omega
        rw [e,List.getElem?_cons_succ,List.getElem?_cons_succ,List.getElem?_cons_succ]
        exact ih _ _ (by omega)

private theorem ready_eq (n : ℕ) (bs : List Bool) : ready n bs = codificaBits (railBits n bs) := by
  apply List.ext_getElem?
  intro j
  by_cases hj : j < 2*n
  · let b : Bool := j%2 == 1
    have e : 2*(j/2)+(if b then 1 else 0) = j := by
      dsimp only [b]
      split <;> rename_i h
      · have : j%2 = 1 := by simpa using h
        omega
      · have : j%2 ≠ 1 := by simpa using h
        omega
    have read := ready_read n bs (j/2) (by omega) b
    rw [e] at read
    simpa [codificaBits,railBits,List.getElem?_ofFn,hj,sym,b] using read
  · rw [List.getElem?_eq_none (by rw [ready_size]; omega), List.getElem?_eq_none]
    simp [codificaBits, railBits]; omega

private theorem init_cfg (w : List Simbolo) : initList prepareMachine w = cfg (some form) w [] [] := by
  unfold initList cfg
  congr
  funext k
  rcases k with _ | (_ | _) <;> rfl

private theorem halt_cfg (w : List Simbolo) : haltList prepareMachine w = cfg none [] [] w := by
  unfold haltList cfg
  congr
  funext k
  rcases k with _ | (_ | _) <;> rfl

private theorem no_sep (p : FormulaCrua) : Simbolo.sep ∉ codificaFormula p := by
  have lit (l : ℕ × Bool) : Simbolo.sep ∉ codificaLiteral l := by
    rcases l with ⟨i,b⟩; cases b <;> simp [codificaLiteral]
  have clause (c : List (ℕ × Bool)) : Simbolo.sep ∉ codificaClausula c := by
    simp [codificaClausula,lit]
  simp [codificaFormula,clause]

def padded (q : Input) : Input := (q.1, railBits (nomesDaFita q.1) q.2)

/-- Exact output: two permission cells per raw index, even for empty/oversized prefixes. -/
def prepare_outputs (p : FormulaCrua) (bs : List Bool) :
    TM2OutputsInTime prepareMachine (codificaEntrada (p,bs))
      (some (codificaEntrada (padded (p,bs)))) (3*(codificaEntrada (p,bs)).length + 2) := by
  let f := codificaFormula p
  let n := f.length
  let k := known n bs
  let scratch := k.reverse ++ (.sep::f.reverse)
  let t := (n+1) + (bs.length+1) + (scratch.length+1)
  refine ⟨⟨t, ?_⟩, ?_⟩
  · change tick^[t] (some (initList prepareMachine (codificaEntrada (p,bs)))) =
      some (haltList prepareMachine (codificaEntrada (padded (p,bs))))
    rw [init_cfg,halt_cfg]
    have a := scan_formula f (codificaBits bs) [] (no_sep p) 0
    simp only [Nat.zero_add,List.append_nil] at a
    have c := scan_bits bs n (.sep::f.reverse)
    change tick^[n+1] (some (cfg (some form) (f ++ ([.sep] ++ codificaBits bs)) [] [])) =
      some (cfg (some bits) (codificaBits bs) (.sep::f.reverse) (pad n)) at a
    change tick^[bs.length+1] (some (cfg (some bits) (codificaBits bs) (.sep::f.reverse) (pad n))) =
      some (cfg (some emit) [] scratch (pad (n-bs.length))) at c
    change tick^[((n+1)+(bs.length+1))+(scratch.length+1)] (some (cfg (some form)
      ((f++[.sep])++codificaBits bs) [] [])) = _
    have phases (u v : ℕ) (q : Option Config) : tick^[u+v] q = tick^[v] (tick^[u] q) := by
      rw [Nat.add_comm u v, Function.iterate_add_apply]
    rw [List.append_assoc, phases (n+1+(bs.length+1)) (scratch.length+1),
      phases (n+1) (bs.length+1), a, c, restore scratch (pad (n-bs.length))]
    have out : f ++ .sep :: (k ++ pad (n-bs.length)) = codificaEntrada (padded (p,bs)) := by
      change f ++ .sep :: ready n bs = (f ++ [.sep]) ++ _
      rw [ready_eq,List.append_assoc]; rfl
    simpa [scratch,k,List.reverse_append,List.reverse_cons,List.append_assoc] using
      congrArg (fun x => some (cfg none [] [] x)) out
  · have conv : (codificaEntrada (p,bs)).length = n + 1 + bs.length := by
      simp [codificaEntrada,codificaBits,n,f,Nat.add_assoc,Nat.add_comm]
    rw [conv]
    dsimp only [t,scratch,k]
    simp only [List.length_append, List.length_cons,List.length_reverse,known_length]
    change n+1+(bs.length+1)+(2*min n bs.length+(n+1)+1) ≤ 3*(n+1+bs.length)+2
    omega

noncomputable def prepare_cert : TM2ComputableInPolyTime codificaEntrada codificaEntrada padded where
  tm := prepareMachine
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := 3*Polynomial.X+2
  outputsFun := by
    rintro ⟨p,bs⟩
    change TM2OutputsInTime prepareMachine ((codificaEntrada (p,bs)).map id)
      (some ((codificaEntrada (padded (p,bs))).map id)) _
    simpa using prepare_outputs p bs

private theorem rewrite_suffix (bs : List Bool) :
    Ordem011.PairRewrite.rewriteWord firstMark extraMark (codificaBits bs) = codificaBits bs := by
  induction bs with
  | nil => rfl
  | cons b bs ih =>
    change Ordem011.PairRewrite.image firstMark extraMark (sym b) ++
      Ordem011.PairRewrite.rewriteWord firstMark extraMark (codificaBits bs) =
      sym b :: codificaBits bs
    rw [ih]
    cases b <;> rfl

def doubleLabels (q : Input) : Input := (railFormula q.1,q.2)
noncomputable def double_cert : TM2ComputableInPolyTime codificaEntrada codificaEntrada doubleLabels where
  tm := Ordem011.PairRewrite.machine firstMark extraMark
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := 2*Polynomial.X+2
  outputsFun := by
    rintro ⟨p,bs⟩
    have formula := GoalPNP.CookLevinMachineBridge.output_unique _
      (Ordem011.PairRewrite.outputs firstMark extraMark (codificaSoFormula p)) (compile_formula p)
    have eqword : Ordem011.PairRewrite.rewriteWord firstMark extraMark (codificaEntrada (p,bs)) =
        codificaEntrada (doubleLabels (p,bs)) := by
      have split (q : FormulaCrua) : codificaEntrada (q,bs) = codificaSoFormula q ++ codificaBits bs := by
        simp [codificaEntrada,codificaSoFormula,codificaBits]
      change _ = codificaEntrada (railFormula p,bs)
      rw [split,split]
      exact (List.flatMap_append ..).trans (congrArg₂ List.append formula (rewrite_suffix bs))
    change TM2OutputsInTime (Ordem011.PairRewrite.machine firstMark extraMark) ((codificaEntrada (p,bs)).map id)
      (some ((codificaEntrada (doubleLabels (p,bs))).map id)) _
    simp only [List.map_id]
    rw [← eqword]
    simpa using Ordem011.PairRewrite.outputs firstMark extraMark (codificaEntrada (p,bs))

/-- Single composed finite TM2 from the ordinary formula/prefix input to the clean viability bit. -/
theorem reader : Nonempty (TM2ComputableInPolyTime codificaEntrada codificaSaida
    (fun q : Input => viable q.1 q.2)) := by
  obtain ⟨machine12⟩ := comp_scratch prepare_cert double_cert
  obtain ⟨verifier⟩ := TGLExt.SimTM2.verificacao_tm2_polinomial
  have output := comp_scratch machine12 verifier
  have agreement : ((fun q : Input => verificaNaFita q.1 q.2) ∘ doubleLabels ∘ padded) =
      (fun q : Input => viable q.1 q.2) := by
    funext q
    exact same_scan q.1 q.2
  simpa only [agreement] using output

end GoalPNP.PreparedPrefixScan

#print axioms GoalPNP.PreparedPrefixScan.prepare_outputs
#print axioms GoalPNP.PreparedPrefixScan.reader
