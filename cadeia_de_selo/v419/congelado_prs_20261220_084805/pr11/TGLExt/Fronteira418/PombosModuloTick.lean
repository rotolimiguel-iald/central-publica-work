import TGLExt.Fronteira418.PombosMontagem

/-!
# Incremento modular por contador regressivo

`counter₁` guarda `r`, `counter₂` guarda `b-r`, e `counter₃` preserva `b`.
Um passo incrementa `r`. No envolvente, a base é copiada para o contador
regressivo e depois restaurada usando `work₁`. O prazo uniforme é `6b+4`.
-/
set_option autoImplicit false
set_option maxHeartbeats 800000
noncomputable section

namespace Fronteira418

open CLRS.Chapter34.Turing.PolyBuilder
open StateTransition

inductive ModTickLabel : Type
  | inicio | decide | decideWrap | incDepois | limpaRes | copiaBase | guardaBase | incConta
  | restauraBase | incBase | pronto
  deriving DecidableEq, Fintype

/-- Programa do incremento modular, sem entrada nem saída. -/
def modTickProgram : Program Unit Unit where
  Label := ModTickLabel
  main := .inicio
  op
    | .inicio => .inc₁ .decide
    | .decide => .dec₂ .limpaRes .decideWrap
    | .decideWrap => .dec₂ .limpaRes .incDepois
    | .incDepois => .inc₂ .pronto
    | .limpaRes => .dec₁ .copiaBase .limpaRes
    | .copiaBase => .dec₃ .restauraBase .guardaBase
    | .guardaBase => .pushWork₁ () .incConta
    | .incConta => .inc₂ .copiaBase
    | .restauraBase => .popWork₁ .pronto (fun _ => .incBase)
    | .incBase => .inc₃ .restauraBase
    | .pronto => .halt

/-- Configuração com apenas os três contadores e o backup de base. -/
def modCfg (label : ModTickLabel) (buffer : Option Unit) (test : Bool)
    (res conta base : List Unit) (backup : List Unit) : BuilderCfg modTickProgram where
  label := some label
  buffer₁ := buffer
  buffer₂ := none
  test := test
  input := []
  output := []
  work₁ := backup
  work₂ := []
  counter₁ := res
  counter₂ := conta
  counter₃ := base

/-- Configuração parada com os valores persistidos nos contadores. -/
def modDone (res conta base : List Unit) : BuilderCfg modTickProgram where
  label := none
  buffer₁ := none
  buffer₂ := none
  test := false
  input := []
  output := []
  work₁ := []
  work₂ := []
  counter₁ := res
  counter₂ := conta
  counter₃ := base

abbrev modTick : Option (BuilderCfg modTickProgram) → Option (BuilderCfg modTickProgram) :=
  flip Option.bind (step modTickProgram)

/-- Normalização de listas de unidades entre acumuladores. -/
theorem replicate_unit_append_cons (q : ℕ) (xs : List Unit) :
    List.replicate q () ++ () :: xs = () :: (List.replicate q () ++ xs) := by
  induction q with
  | zero => rfl
  | succ q ih =>
      simp only [List.replicate_succ, List.cons_append]
      exact congrArg (List.cons ()) ih

/-- Drenagem do resíduo no envolvente. -/
theorem limpaRes_eval :
    ∀ (q : ℕ) (test : Bool) (conta base backup : List Unit),
      modTick^[q + 1]
        (some (modCfg .limpaRes none test (List.replicate q ()) conta base backup)) =
      some (modCfg .copiaBase none false [] conta base backup) := by
  intro q
  induction q with
  | zero =>
      intro test conta base backup
      simp [modTick, modCfg, modTickProgram, step, stepOp, flip]
  | succ q ih =>
      intro test conta base backup
      rw [show q + 1 + 1 = (q + 1) + 1 by omega, Function.iterate_succ_apply,
        List.replicate_succ]
      change modTick^[q + 1]
        (some (modCfg .limpaRes none true (List.replicate q ()) conta base backup)) = _
      exact ih true conta base backup

/-- Cópia de uma base positiva para o contador regressivo. -/
theorem copiaBase_eval :
    ∀ (q : ℕ) (buffer : Option Unit) (test : Bool) (conta backup : List Unit),
      modTick^[3 * (q + 1) + 1]
        (some (modCfg .copiaBase buffer test [] conta (List.replicate (q + 1) ()) backup)) =
      some (modCfg .restauraBase buffer false [] (List.replicate (q + 1) () ++ conta) []
        (List.replicate (q + 1) () ++ backup)) := by
  intro q
  induction q with
  | zero =>
      intro buffer test conta backup
      simp [modTick, modCfg, modTickProgram, step, stepOp, flip]
  | succ q ih =>
      intro buffer test conta backup
      rw [show 3 * (q + 1 + 1) + 1 = (3 * (q + 1) + 1) + 1 + 1 + 1 by omega,
        Function.iterate_succ_apply, Function.iterate_succ_apply, Function.iterate_succ_apply,
        List.replicate_succ]
      change modTick^[3 * (q + 1) + 1]
        (some (modCfg .copiaBase buffer true [] (() :: conta) (List.replicate (q + 1) ())
          (() :: backup))) = _
      simpa [List.replicate_succ', List.append_assoc, replicate_unit_append_cons] using
        ih buffer true (() :: conta) (() :: backup)

/-- Restauração da base a partir do backup, incluindo o `halt` final. -/
theorem restauraBase_eval :
    ∀ (q : ℕ) (buffer : Option Unit) (test : Bool) (conta base : List Unit),
      modTick^[2 * q + 2]
        (some (modCfg .restauraBase buffer test [] conta base (List.replicate q ()))) =
      some (modDone [] conta (List.replicate q () ++ base)) := by
  intro q
  induction q with
  | zero =>
      intro buffer test conta base
      simp [modTick, modCfg, modDone, modTickProgram, step, stepOp, flip]
  | succ q ih =>
      intro buffer test conta base
      rw [show 2 * (q + 1) + 2 = (2 * q + 2) + 1 + 1 by omega,
        Function.iterate_succ_apply, Function.iterate_succ_apply, List.replicate_succ]
      change modTick^[2 * q + 2]
        (some (modCfg .restauraBase (some ()) test [] conta (() :: base) (List.replicate q ()))) = _
      simpa [List.replicate_succ', List.append_assoc, replicate_unit_append_cons] using
        ih (some ()) test conta (() :: base)

/-- Incremento sem envolvente: cinco transições. -/
theorem modTick_sem_envolvente (r b : ℕ) (h : r + 1 < b) :
    modTick^[5]
      (some (modCfg .inicio none false (List.replicate r ()) (List.replicate (b - r) ())
        (List.replicate b ()) [])) =
    some (modDone (List.replicate (r + 1) ()) (List.replicate (b - (r + 1)) ())
      (List.replicate b ())) := by
  have hc : b - r = (b - (r + 1)) + 1 := by omega
  have hc2 : b - (r + 1) = (b - (r + 1) - 1) + 1 := by omega
  rw [hc, hc2]
  rfl

/-- O incremento modular completo, com prazo uniforme e base preservada. -/
def modTick_eval (r b : ℕ) (h : r < b) :
    EvalsToInTime (step modTickProgram)
      (modCfg .inicio none false (List.replicate r ()) (List.replicate (b - r) ())
        (List.replicate b ()) [])
      (some (modDone (List.replicate ((r + 1) % b) ())
        (List.replicate (b - (r + 1) % b) ()) (List.replicate b ()))) (6 * b + 8) := by
  by_cases hw : r + 1 = b
  · subst b
    have hr : r + 1 - r = 1 := by omega
    rw [hr, Nat.mod_self, Nat.sub_zero]
    let inicio := modCfg .inicio none false (List.replicate r ()) [()]
      (List.replicate (r + 1) ()) []
    let depoisInicio := modCfg .limpaRes none false (List.replicate (r + 1) ()) []
      (List.replicate (r + 1) ()) []
    let depoisLimpeza := modCfg .copiaBase none false [] [] (List.replicate (r + 1) ()) []
    let depoisCopia := modCfg .restauraBase none false [] (List.replicate (r + 1) ()) []
      (List.replicate (r + 1) ())
    let hpre : EvalsToInTime (step modTickProgram) inicio (some depoisInicio) 3 :=
      ⟨⟨3, by
        have h1 : step modTickProgram
            (modCfg .inicio none false (List.replicate r ()) [()]
              (List.replicate (r + 1) ()) []) =
            some (modCfg .decide none false (List.replicate (r + 1) ()) [()]
              (List.replicate (r + 1) ()) []) := by
          rw [List.replicate_succ]
          rfl
        have h2 : step modTickProgram
            (modCfg .decide none false (List.replicate (r + 1) ()) [()]
              (List.replicate (r + 1) ()) []) =
            some (modCfg .decideWrap none true (List.replicate (r + 1) ()) []
              (List.replicate (r + 1) ()) []) := by
          rfl
        have h3 : step modTickProgram
            (modCfg .decideWrap none true (List.replicate (r + 1) ()) []
              (List.replicate (r + 1) ()) []) =
            some (modCfg .limpaRes none false (List.replicate (r + 1) ()) []
              (List.replicate (r + 1) ()) []) := by
          rfl
        change modTick^[3]
          (some (modCfg .inicio none false (List.replicate r ()) [()]
            (List.replicate (r + 1) ()) [])) = some depoisInicio
        simp only [Function.iterate_succ_apply, Function.iterate_zero_apply,
          flip, Option.bind_some, h1, h2, h3]
        rfl⟩, le_rfl⟩
    let hclear : EvalsToInTime (step modTickProgram) depoisInicio (some depoisLimpeza)
        (r + 1 + 1) :=
      ⟨⟨_, limpaRes_eval (r + 1) false [] (List.replicate (r + 1) ()) []⟩, le_rfl⟩
    let hcopy : EvalsToInTime (step modTickProgram) depoisLimpeza (some depoisCopia)
        (3 * (r + 1) + 1) :=
      ⟨⟨_, by simpa [depoisLimpeza, depoisCopia, modTick, flip] using
        copiaBase_eval r none false [] []⟩, le_rfl⟩
    let hrestore : EvalsToInTime (step modTickProgram) depoisCopia
        (some (modDone [] (List.replicate (r + 1) ()) (List.replicate (r + 1) ())))
        (2 * (r + 1) + 2) :=
      ⟨⟨_, by simpa [depoisCopia, modTick, flip] using
        restauraBase_eval (r + 1) none false (List.replicate (r + 1) ()) []⟩, le_rfl⟩
    let h₁ := EvalsToInTime.trans (step modTickProgram) 3 (r + 1 + 1)
      inicio depoisInicio (some depoisLimpeza) hpre hclear
    let h₂ := EvalsToInTime.trans (step modTickProgram) ((r + 1 + 1) + 3)
      (3 * (r + 1) + 1) inicio depoisLimpeza (some depoisCopia) h₁ hcopy
    let full := EvalsToInTime.trans (step modTickProgram)
      ((3 * (r + 1) + 1) + ((r + 1 + 1) + 3)) (2 * (r + 1) + 2)
      inicio depoisCopia
      (some (modDone [] (List.replicate (r + 1) ()) (List.replicate (r + 1) ())))
      h₂ hrestore
    have hsteps : full.steps ≤ 6 * (r + 1) + 8 := by
      simp only [full, h₂, h₁, hpre, hclear, hcopy, hrestore, evalsToInTime_trans_steps]
      omega
    exact ⟨full.toEvalsTo, hsteps⟩
  · have hlt : r + 1 < b := by omega
    rw [Nat.mod_eq_of_lt hlt]
    refine ⟨⟨5, modTick_sem_envolvente r b hlt⟩, ?_⟩
    change 5 ≤ 6 * b + 8
    omega

end Fronteira418

#print axioms Fronteira418.modTick_sem_envolvente
#print axioms Fronteira418.modTick_eval
