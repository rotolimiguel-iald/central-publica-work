import TGLExt.Fronteira418.LoopEmbed

set_option autoImplicit false

/-! Máquina de iteração com combustível externo e recarga ordenada da saída. -/

namespace Fronteira418

open Turing Turing.TM2.Stmt
open GoalPNP.IgnoreCertificate (Cell Reg banks banks_right)

variable {γ : Type} [Fintype γ]
variable (R : FinTM2) [Fintype (R.Γ R.k₁)]
variable (fallback : γ) (readIn : γ → R.Γ R.k₀) (readOut : R.Γ R.k₁ → R.Γ R.k₀)

attribute [local instance] FinTM2.kFin FinTM2.ΛFin FinTM2.σFin

/-- Apenas a entrada da rodada é escrita em suas pilhas; o combustível fica fora delas. -/
def contents (w : List (R.Γ R.k₀)) : ∀ k, List (R.Γ k) :=
  Function.update (fun _ => []) R.k₀ w

/-- Configuração inicial da rodada depois da carga. -/
def entry (w : List (R.Γ R.k₀)) : R.Cfg :=
  ⟨some R.main, R.initialState, contents R w⟩

/-- Continuação externa que limpa a célula lida e preserva o estado da rodada. -/
def nextLoop (phase : LoopPhase) :
    TM2.Stmt (Cell R (Option (Sum γ (R.Γ R.k₁)))) (LoopLabel R)
      (Reg R (Option (Sum γ (R.Γ R.k₁)))) :=
  load (fun r => (none, r.2)) (goto fun _ => .inl phase)

/-- Controlador de iteração. -/
def machine : FinTM2 where
  K := Sum Bool R.K
  k₀ := .inl false
  k₁ := .inr R.k₁
  Γ := Cell R (Option (Sum γ (R.Γ R.k₁)))
  Λ := LoopLabel R
  main := .inl .scan
  σ := Reg R (Option (Sum γ (R.Γ R.k₁)))
  initialState := (none, R.initialState)
  m
    | .inl .scan =>
        pop (.inl false) (fun r s => (s, r.2))
          (branch (fun r => r.1.isSome)
            (push (.inl true) (fun r => r.1.getD none) (nextLoop R .scan))
            (goto fun _ => .inl .read))
    | .inl .read =>
        pop (.inl true) (fun r s => (s, r.2))
          (branch (fun r => r.1.isSome)
            (branch (fun r => (r.1.getD none).isSome)
              (push (.inr R.k₀) (fun r =>
                match r.1.getD none with
                  | some (.inl a) => readIn a
                  | some (.inr b) => readOut b
                  | none => readIn fallback)
                (nextLoop R .read))
              (push (.inl false) (fun _ => some (Sum.inl fallback))
                (nextLoop R .read)))
            (goto fun _ => .inr R.main))
    | .inl .check =>
        pop (.inl false) (fun r x => (x, r.2))
          (branch (fun r => r.1.isSome)
            (nextLoop R .restart)
            (load (fun _ => (none, R.initialState)) halt))
    | .inl .restart =>
        pop (.inr R.k₁) (fun r x => (x.map (fun c => some (Sum.inr c)), r.2))
          (branch (fun r => r.1.isSome)
            (push (.inl true) (fun r => r.1.join) (nextLoop R .restart))
            (goto fun _ => .inl .read))
    | .inr l => liftLoop R (Option (Sum γ (R.Γ R.k₁))) (R.m l)

/-- Configuração de uma fase externa com a rodada pronta para sua entrada. -/
def stage (q : LoopPhase) (raw temp : List (Option (Sum γ (R.Γ R.k₁))))
    (w : List (R.Γ R.k₀)) : LoopConfig R (Option (Sum γ (R.Γ R.k₁))) :=
  ⟨some (.inl q), (none, R.initialState), banks R raw temp (contents R w)⟩

/-- Um passo do controlador. -/
abbrev step (c : Option (LoopConfig R (Option (Sum γ (R.Γ R.k₁))))) :=
  c.bind (machine R fallback readIn readOut).step

/-- A transição usada nas induções é a transição da máquina montada. -/
theorem step_def : (step R fallback readIn readOut) =
    flip bind (machine R fallback readIn readOut).step := rfl

omit [Fintype γ] [Fintype (R.Γ R.k₁)] in
private theorem raw_update (a b a' : List (Option (Sum γ (R.Γ R.k₁))))
    (s : ∀ k, List (R.Γ k)) :
    Function.update (banks R a b s) (.inl false) a' = banks R a' b s := by
  funext k
  rcases k with t | k
  · cases t <;> rfl
  · rfl

omit [Fintype γ] [Fintype (R.Γ R.k₁)] in
private theorem temp_update (a b b' : List (Option (Sum γ (R.Γ R.k₁))))
    (s : ∀ k, List (R.Γ k)) :
    Function.update (banks R a b s) (.inl true) b' = banks R a b' s := by
  funext k
  rcases k with t | k
  · cases t <;> rfl
  · rfl

omit [Fintype (R.Γ R.k₁)] in
private theorem fresh_data (v : R.Γ R.k₀) (w : List (R.Γ R.k₀)) :
    Function.update (contents R w) R.k₀ (v :: contents R w R.k₀) = contents R (v :: w) := by
  simp [contents, Function.update_idem]

/-- Uma célula de carga é movida da entrada ao rascunho. -/
theorem step_scan (x : Option (Sum γ (R.Γ R.k₁)))
    (w a : List (Option (Sum γ (R.Γ R.k₁)))) (v : List (R.Γ R.k₀)) :
    step R fallback readIn readOut (some (stage R .scan (x :: w) a v)) =
      some (stage R .scan w (x :: a) v) := by
  simp [step, machine, stage, nextLoop, FinTM2.step, TM2.step, TM2.stepAux, banks]
  erw [raw_update R, temp_update R]

/-- O fim da carga abre a fase de leitura. -/
theorem step_scan_end (a : List (Option (Sum γ (R.Γ R.k₁)))) (v : List (R.Γ R.k₀)) :
    step R fallback readIn readOut (some (stage R .scan [] a v)) =
      some (stage R .read [] a v) := by
  simp [step, machine, stage, FinTM2.step, TM2.step, TM2.stepAux, banks]
  erw [raw_update R]

/-- Um dado de entrada é escrito na entrada da rodada. -/
theorem step_read_inl (x : γ) (a : List (Option (Sum γ (R.Γ R.k₁))))
    (v : List (R.Γ R.k₀)) :
    step R fallback readIn readOut
      (some (stage R .read [] (some (Sum.inl x) :: a) v)) =
        some (stage R .read [] a (readIn x :: v)) := by
  simp [step, machine, stage, nextLoop, FinTM2.step, TM2.step, TM2.stepAux, banks]
  erw [temp_update R]
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  rcases k with t | j
  · cases t <;> simp [banks]
  · by_cases h : j = R.k₀
    · subst j
      simp [banks, contents]
    · simp [banks, contents, h]

/-- Uma marca de combustível é movida para a pilha externa. -/
theorem step_read_fuel (a : List (Option (Sum γ (R.Γ R.k₁)))) (v : List (R.Γ R.k₀)) :
    step R fallback readIn readOut
      (some (stage R .read [] (none :: a) v)) =
        some (stage R .read [some (Sum.inl fallback)] a v) := by
  simp [step, machine, stage, nextLoop, FinTM2.step, TM2.step, TM2.stepAux, banks]
  erw [temp_update R, raw_update R]

/-- Sem combustível, a saída da rodada é devolvida e a máquina para. -/
theorem step_check_empty (v : List (R.Γ R.k₀)) :
    step R fallback readIn readOut (some (stage R .check [] [] v)) =
      some ⟨none, (none, R.initialState), banks R [] [] (contents R v)⟩ := by
  simp [step, machine, stage, FinTM2.step, TM2.step, TM2.stepAux, banks]
  erw [raw_update R]
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

/-- Com combustível, a saída entra na fase de recarga. -/
theorem step_check_mark (v : List (R.Γ R.k₀)) :
    step R fallback readIn readOut
      (some (stage R .check [some (Sum.inl fallback)] [] v)) =
        some (stage R .restart [] [] v) := by
  simp [step, machine, stage, nextLoop, FinTM2.step, TM2.step, TM2.stepAux, banks]
  erw [raw_update R]

/-- Um símbolo da saída é guardado no rascunho antes da recarga. -/
theorem step_restart_cell (x : R.Γ R.k₁) (rest : List (R.Γ R.k₁))
    (raw a : List (Option (Sum γ (R.Γ R.k₁)))) (v : List (R.Γ R.k₀)) :
    step R fallback readIn readOut
      (some ⟨some (.inl .restart), (none, R.initialState),
        banks R raw a (Function.update (contents R v) R.k₁ (x :: rest))⟩) =
      some ⟨some (.inl .restart), (none, R.initialState),
        banks R raw (some (Sum.inr x) :: a) (Function.update (contents R v) R.k₁ rest)⟩ := by
  simp [step, machine, nextLoop, FinTM2.step, TM2.step, TM2.stepAux, banks]
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  rcases k with t | j
  · cases t <;> simp [banks]
  · by_cases h : j = R.k₁
    · subst j
      simp [banks, contents]
    · simp [banks, contents, h]

/-- Uma saída vazia encerra a recarga e abre a fase de leitura.
A recarga real começa com as demais pilhas vazias, portanto não precisa
supor que a fita de saída seja distinta da fita de entrada. -/
theorem step_restart_empty
    (raw a : List (Option (Sum γ (R.Γ R.k₁)))) :
    step R fallback readIn readOut
      (some ⟨some (.inl .restart), (none, R.initialState),
        banks R raw a (Function.update (contents R []) R.k₁ [])⟩) =
      some (stage R .read raw a []) := by
  simp [step, machine, stage, FinTM2.step, TM2.step, TM2.stepAux, banks]
  erw [banks_right R]
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro j
  rcases j with t | k
  · cases t <;> rfl
  · by_cases h : k = R.k₁
    · cases h
      simp [banks, contents]
    · simp [banks, contents, Function.update_of_ne h]

/-- Toda a saída é invertida no rascunho antes de ser relida. -/
theorem restart_cells (out : List (R.Γ R.k₁))
    (raw a : List (Option (Sum γ (R.Γ R.k₁)))) :
    (step R fallback readIn readOut)^[out.length+1]
      (some ⟨some (.inl .restart), (none, R.initialState),
        banks R raw a (Function.update (contents R []) R.k₁ out)⟩) =
      some (stage R .read raw ((out.map (fun x => some (Sum.inr x))).reverseAux a) []) := by
  induction out generalizing a with
  | nil => exact step_restart_empty R fallback readIn readOut raw a
  | cons x xs ih =>
    rw [List.length_cons, Function.iterate_succ_apply]
    have first := step_restart_cell R fallback readIn readOut x xs raw a []
    rw [first]
    exact ih (some (Sum.inr x) :: a)

/-- Leitura uniforme de dados da carga e da saída da rodada. -/
def readSymbol (x : Sum γ (R.Γ R.k₁)) : R.Γ R.k₀ := Sum.elim readIn readOut x

/-- Número de marcas de combustível na entrada empacotada. -/
def ticks (w : List (Option (Sum γ (R.Γ R.k₁)))) := (w.filter Option.isNone).length

/-- Configuração de entrada da rodada com o combustível já separado. -/
def entryLoop (raw : List (Option (Sum γ (R.Γ R.k₁)))) (w : List (R.Γ R.k₀)) :
    LoopConfig R (Option (Sum γ (R.Γ R.k₁))) :=
  ⟨some (.inr R.main), (none, R.initialState), banks R raw [] (contents R w)⟩

/-- Uma célula de dado preserva o combustível já acumulado e escreve a entrada. -/
theorem step_read_data (x : Sum γ (R.Γ R.k₁)) (raw a : List (Option (Sum γ (R.Γ R.k₁))))
    (v : List (R.Γ R.k₀)) :
    step R fallback readIn readOut
      (some (stage R .read raw (some x :: a) v)) =
        some (stage R .read raw a (readSymbol R readIn readOut x :: v)) := by
  cases x <;>
    simp [step, machine, stage, nextLoop, readSymbol, FinTM2.step,
      TM2.step, TM2.stepAux, banks]
  all_goals
    erw [temp_update R]
    apply congrArg some
    apply (TM2.Cfg.mk.injEq ..).mpr
    refine ⟨rfl, rfl, funext ?_⟩
    intro k
    rcases k with t | j
    · cases t <;> simp [banks]
    · by_cases h : j = R.k₀
      · subst j
        simp [banks, contents]
      · simp [banks, contents, h]

/-- Uma nova marca é acrescentada ao combustível já acumulado. -/
theorem step_read_fuel_general (raw a : List (Option (Sum γ (R.Γ R.k₁))))
    (v : List (R.Γ R.k₀)) :
    step R fallback readIn readOut (some (stage R .read raw (none :: a) v)) =
      some (stage R .read (some (Sum.inl fallback) :: raw) a v) := by
  simp [step, machine, stage, nextLoop, FinTM2.step, TM2.step, TM2.stepAux, banks]
  erw [temp_update R, raw_update R]

/-- O fim da leitura entra na `main` da rodada. -/
theorem step_read_end (raw : List (Option (Sum γ (R.Γ R.k₁)))) (v : List (R.Γ R.k₀)) :
    step R fallback readIn readOut (some (stage R .read raw [] v)) =
      some (entryLoop R raw v) := by
  simp [step, machine, stage, entryLoop, FinTM2.step, TM2.step, TM2.stepAux, banks]
  erw [temp_update R]

/-- A configuração inicial é a fase de carga. -/
theorem starts (packed : List (Option (Sum γ (R.Γ R.k₁)))) :
    initList (machine R fallback readIn readOut) packed =
      stage R .scan packed [] [] := by
  unfold initList stage contents
  congr
  funext k
  rcases k with t | j
  · cases t <;> rfl
  · by_cases h : j = R.k₀ <;> simp [banks, machine, h]

/-- A carga inteira termina com o pacote invertido no rascunho. -/
theorem scan_run (w a : List (Option (Sum γ (R.Γ R.k₁)))) (v : List (R.Γ R.k₀)) :
    (step R fallback readIn readOut)^[w.length+1]
      (some (stage R .scan w a v)) =
        some (stage R .read [] (w.reverse ++ a) v) := by
  induction w generalizing a with
  | nil => exact step_scan_end R fallback readIn readOut a v
  | cons x xs ih =>
    rw [List.length_cons, Function.iterate_succ_apply, step_scan, ih]
    simp [List.reverse_cons, List.append_assoc]

private theorem replicate_cons {α : Type} (x : α) (n : ℕ) (raw : List α) :
    List.replicate n x ++ x :: raw = x :: (List.replicate n x ++ raw) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [List.replicate_succ, List.cons_append, ih]

/-- A leitura separa combustível e dados e restaura a ordem original dos dados. -/
theorem read_run (a raw : List (Option (Sum γ (R.Γ R.k₁)))) (v : List (R.Γ R.k₀)) :
    (step R fallback readIn readOut)^[a.length+1]
      (some (stage R .read raw a v)) =
        some (entryLoop R
          (List.replicate (ticks R a) (some (Sum.inl fallback)) ++ raw)
          ((a.filterMap id).reverse.map (readSymbol R readIn readOut) ++ v)) := by
  induction a generalizing raw v with
  | nil => exact step_read_end R fallback readIn readOut raw v
  | cons x xs ih =>
    rw [List.length_cons, Function.iterate_succ_apply]
    cases x with
    | none =>
      rw [step_read_fuel_general, ih]
      simp [ticks, replicate_cons, List.replicate_succ]
    | some y =>
      rw [step_read_data, ih]
      simp [ticks, List.reverse_cons, List.append_assoc]

omit [Fintype γ] [Fintype (R.Γ R.k₁)] in
private theorem ticks_map_some (out : List (R.Γ R.k₁)) :
    ticks R (γ := γ) ((out.map (fun x => some (Sum.inr x))).reverseAux []) = 0 := by
  induction out with
  | nil => rfl
  | cons x xs ih => simp [ticks]

/-- A recarga completa devolve a saída à entrada da rodada, na ordem original. -/
noncomputable def restart_outputs (out : List (R.Γ R.k₁))
    (raw : List (Option (Sum γ (R.Γ R.k₁)))) :
    StateTransition.EvalsToInTime (machine R fallback readIn readOut).step
      ⟨some (.inl .restart), (none, R.initialState),
        banks R raw [] (Function.update (contents R []) R.k₁ out)⟩
      (some (entryLoop R raw (out.map readOut)))
      (2 * out.length + 2) := by
  refine ⟨⟨2 * out.length + 2, ?_⟩, Nat.le_refl _⟩
  change (step R fallback readIn readOut)^[2 * out.length + 2]
    (some ⟨some (.inl .restart), (none, R.initialState),
      banks R raw [] (Function.update (contents R []) R.k₁ out)⟩) =
    some (entryLoop R raw (out.map readOut))
  rw [show 2 * out.length + 2 = (out.length+1)+(out.length+1) by omega,
    Function.iterate_add_apply, restart_cells R fallback readIn readOut]
  have hr := read_run R fallback readIn readOut
    ((out.map (fun x => some (Sum.inr x))).reverseAux []) raw []
  rw [ticks_map_some R out] at hr
  simpa [List.filterMap_map, List.filterMap_reverse,
    List.map_reverse, List.map_map, readSymbol, Function.comp_def] using hr

/-- A carga completa termina antes da primeira transição da rodada. -/
theorem prepared (packed : List (Option (Sum γ (R.Γ R.k₁)))) :
    (step R fallback readIn readOut)^[2*packed.length+2]
      (some (initList (machine R fallback readIn readOut) packed)) =
        some (entryLoop R
          (List.replicate (ticks R packed) (some (Sum.inl fallback)))
          ((packed.filterMap id).map (readSymbol R readIn readOut))) := by
  rw [show 2*packed.length+2 = (packed.length+1)+(packed.length+1) by omega,
    Function.iterate_add_apply, starts, scan_run, List.append_nil]
  have hr := read_run R fallback readIn readOut packed.reverse [] []
  simpa [ticks, List.filterMap_reverse, List.filter_reverse] using hr

/-- A inspeção depois de uma rodada: todas as pilhas não de saída estão vazias. -/
def checkStage (raw : List (Option (Sum γ (R.Γ R.k₁)))) (out : List (R.Γ R.k₁)) :
    LoopConfig R (Option (Sum γ (R.Γ R.k₁))) :=
  ⟨some (.inl .check), (none, R.initialState),
    banks R raw [] (Function.update (contents R []) R.k₁ out)⟩

/-- A configuração exata depois de uma rodada: só a saída permanece ocupada. -/
def restartStage (raw : List (Option (Sum γ (R.Γ R.k₁)))) (out : List (R.Γ R.k₁)) :
    LoopConfig R (Option (Sum γ (R.Γ R.k₁))) :=
  ⟨some (.inl .restart), (none, R.initialState),
    banks R raw [] (Function.update (contents R []) R.k₁ out)⟩

/-- Com uma marca e um resto de combustível, consome-se apenas a marca da vez. -/
theorem step_check_cons (fuel : List (Option (Sum γ (R.Γ R.k₁))))
    (out : List (R.Γ R.k₁)) :
    step R fallback readIn readOut
      (some (checkStage R (some (Sum.inl fallback) :: fuel) out)) =
        some (restartStage R fuel out) := by
  simp [step, machine, checkStage, restartStage, nextLoop, FinTM2.step,
    TM2.step, TM2.stepAux, banks]
  erw [raw_update R]

/-- Uma execução completa da rodada é transportada até `check`, preservando seu relógio. -/
noncomputable def lift_round (raw scratch : List (Option (Sum γ (R.Γ R.k₁))))
    {a b : R.Cfg} {m : ℕ}
    (h : StateTransition.EvalsToInTime R.step a (some b) m)
    (hb : R.step b = none) :
    StateTransition.EvalsToInTime (machine R fallback readIn readOut).step
      (loopMap R (Option (Sum γ (R.Γ R.k₁))) raw scratch a)
      (some (loopMap R (Option (Sum γ (R.Γ R.k₁))) raw scratch b)) m := by
  apply Turing.TM2Comp.evalsToInTime_lift
    (loopMap R (Option (Sum γ (R.Γ R.k₁))) raw scratch) h hb
  rintro ⟨_ | l, v, s⟩ hc
  · exact (hc rfl).elim
  · exact congrArg some
      (stepAux_liftLoop R (Option (Sum γ (R.Γ R.k₁))) (R.m l) v s raw scratch)

omit [Fintype γ] [Fintype (R.Γ R.k₁)] in
/-- A entrada imersa da rodada é a entrada do controlador. -/
theorem loopMap_init_eq_entry (raw : List (Option (Sum γ (R.Γ R.k₁))))
    (input : List (R.Γ R.k₀)) :
    loopMap R (Option (Sum γ (R.Γ R.k₁))) raw [] (initList R input) =
      entryLoop R raw input := by
  unfold loopMap entryLoop contents initList
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  rcases k with t | j
  · cases t <;> rfl
  · by_cases h : j = R.k₀
    · cases h
      simp [banks]
    · simp [banks, h]

omit [Fintype γ] [Fintype (R.Γ R.k₁)] in
/-- O fim imerso da rodada é a inspeção do controlador. -/
theorem loopMap_halt_eq_check (raw : List (Option (Sum γ (R.Γ R.k₁))))
    (out : List (R.Γ R.k₁)) :
    loopMap R (Option (Sum γ (R.Γ R.k₁))) raw [] (haltList R out) =
      checkStage R raw out := by
  unfold loopMap checkStage contents haltList
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  rcases k with t | j
  · cases t <;> rfl
  · by_cases h : j = R.k₁
    · cases h
      simp [banks]
    · simp [banks, h]

/-- Uma rodada e sua recarga, com o relógio total explícito. -/
noncomputable def one_more_round
    (fuel : List (Option (Sum γ (R.Γ R.k₁))))
    (input : List (R.Γ R.k₀)) (out : List (R.Γ R.k₁)) (m : ℕ)
    (h : StateTransition.EvalsToInTime R.step (initList R input) (some (haltList R out)) m) :
    StateTransition.EvalsToInTime (machine R fallback readIn readOut).step
      (entryLoop R (some (Sum.inl fallback) :: fuel) input)
      (some (entryLoop R fuel (out.map readOut)))
      (m + (2 * out.length + 3)) := by
  have hinit : loopMap R (Option (Sum γ (R.Γ R.k₁))) (some (Sum.inl fallback) :: fuel) []
      (initList R input) = entryLoop R (some (Sum.inl fallback) :: fuel) input := by
    unfold loopMap entryLoop contents initList
    apply (TM2.Cfg.mk.injEq ..).mpr
    refine ⟨rfl, rfl, funext ?_⟩
    intro k
    rcases k with t | j
    · cases t <;> rfl
    · by_cases h : j = R.k₀
      · cases h
        simp [banks]
      · simp [banks, h]
  have hend : loopMap R (Option (Sum γ (R.Γ R.k₁))) (some (Sum.inl fallback) :: fuel) []
      (haltList R out) = checkStage R (some (Sum.inl fallback) :: fuel) out := by
    unfold loopMap checkStage contents haltList
    apply (TM2.Cfg.mk.injEq ..).mpr
    refine ⟨rfl, rfl, funext ?_⟩
    intro k
    rcases k with t | j
    · cases t <;> rfl
    · by_cases h : j = R.k₁
      · cases h
        simp [banks]
      · simp [banks, h]
  have hr : StateTransition.EvalsToInTime (machine R fallback readIn readOut).step
      (entryLoop R (some (Sum.inl fallback) :: fuel) input)
      (some (checkStage R (some (Sum.inl fallback) :: fuel) out)) m := by
    rw [← hinit, ← hend]
    exact lift_round R fallback readIn readOut (some (Sum.inl fallback) :: fuel) [] h (by rfl)
  have hc : StateTransition.EvalsToInTime (machine R fallback readIn readOut).step
      (checkStage R (some (Sum.inl fallback) :: fuel) out)
      (some (restartStage R fuel out)) 1 := by
    refine ⟨⟨1, ?_⟩, Nat.le_refl 1⟩
    exact step_check_cons R fallback readIn readOut fuel out
  have rr := restart_outputs R fallback readIn readOut out fuel
  have after := StateTransition.EvalsToInTime.trans (machine R fallback readIn readOut).step
    1 (2 * out.length + 2)
    (checkStage R (some (Sum.inl fallback) :: fuel) out)
    (restartStage R fuel out)
    (some (entryLoop R fuel (out.map readOut))) hc rr
  have chain := StateTransition.EvalsToInTime.trans (machine R fallback readIn readOut).step
    m (2 * out.length + 3)
    (entryLoop R (some (Sum.inl fallback) :: fuel) input)
    (checkStage R (some (Sum.inl fallback) :: fuel) out)
    (some (entryLoop R fuel (out.map readOut))) hr after
  simpa [Nat.add_comm, Nat.add_assoc] using chain

/-- A configuração de saída final do controlador. -/
def haltStage (out : List (R.Γ R.k₁)) : LoopConfig R (Option (Sum γ (R.Γ R.k₁))) :=
  ⟨none, (none, R.initialState), banks R [] [] (Function.update (contents R []) R.k₁ out)⟩

/-- A saída final do controlador coincide com `haltList`. -/
theorem ends (out : List (R.Γ R.k₁)) :
    haltList (machine R fallback readIn readOut) out = haltStage R out := by
  unfold haltList haltStage
  congr
  funext k
  rcases k with t | j
  · cases t <;> rfl
  · by_cases h : j = R.k₁
    · subst j
      simp [banks, machine]
    · have ne : (Sum.inr j : Sum Bool R.K) ≠ .inr R.k₁ := fun he => h (Sum.inr.inj he)
      simp [banks, contents, h, ne, machine]

/-- A parada depois da última rodada devolve a saída em uma transição. -/
noncomputable def finish_outputs (out : List (R.Γ R.k₁)) :
    StateTransition.EvalsToInTime (machine R fallback readIn readOut).step
      (checkStage R [] out) (some (haltList (machine R fallback readIn readOut) out)) 1 := by
  refine ⟨⟨1, ?_⟩, Nat.le_refl 1⟩
  rw [ends R fallback readIn readOut out]
  change step R fallback readIn readOut (some (checkStage R [] out)) =
    some (haltStage R out)
  simp [step, machine, checkStage, haltStage, FinTM2.step, TM2.step, TM2.stepAux, banks]
  erw [raw_update R]

end Fronteira418

#print axioms Fronteira418.step_scan
#print axioms Fronteira418.step_read_inl
#print axioms Fronteira418.step_check_empty
#print axioms Fronteira418.step_check_mark
#print axioms Fronteira418.step_restart_cell
#print axioms Fronteira418.prepared
#print axioms Fronteira418.lift_round
#print axioms Fronteira418.restart_outputs
#print axioms Fronteira418.one_more_round
#print axioms Fronteira418.ends
#print axioms Fronteira418.finish_outputs
