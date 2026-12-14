import TGLExt.FinTM2Verificador
import TGLExt.FinTM2ContratoDoMathlib

/-!
# O verificador no contrato exato do Mathlib (oficina, 10/12/2026)

`FinTM2Verificador` (operador) para com o registrador alterado; por isso cumpre
`PolyOutputs`, mas não o contrato do Mathlib, que pede a configuração final `haltList`
(rótulo `none`, registrador no estado inicial, só a pilha de saída ocupada).

Aqui a mesma máquina ganha uma instrução: depois de escrever o veredito, devolve o
registrador ao estado inicial. Com isso:

* `verificadorLimpo_saida`: para toda fita `xs`, há `Turing.TM2OutputsInTime` com saída
  `verifSpec xs` em `xs.length + 2` passos;
* `o_verificador_esta_na_classe_do_mathlib`: `Turing.TM2ComputableInPolyTime` está
  habitada para `verifSpec`. É a primeira máquina da casa escrita, com programa, dentro
  da classe polinomial do Mathlib: a mesma classe em que `AFronteira` pede a decisão.

O que ela computa é a VERIFICAÇÃO de uma fórmula já pareada com a testemunha, não a
decisão. Nada aqui habita `AFronteira`.
-/

set_option autoImplicit false

namespace TGLExt

/-- O programa do verificador com a devolução do registrador antes de parar. -/
def verifMLimpo : VerifΛ → Turing.TM2.Stmt VerifΓ VerifΛ Verifσ
  | .scan =>
      Turing.TM2.Stmt.pop .entrada verifUpdate
        (Turing.TM2.Stmt.branch (fun s => s.eof)
          (Turing.TM2.Stmt.goto (fun _ => .emit))
          (Turing.TM2.Stmt.goto (fun _ => .scan)))
  | .emit =>
      Turing.TM2.Stmt.push .saida (fun s => s.allSat)
        (Turing.TM2.Stmt.load (fun _ => verifInit) Turing.TM2.Stmt.halt)

/-- O verificador que para na configuração de parada do Mathlib. -/
@[reducible] def finTM2_VerificadorLimpo : Turing.FinTM2 where
  K := VerifK
  k₀ := .entrada
  k₁ := .saida
  Γ := VerifΓ
  Λ := VerifΛ
  main := .scan
  σ := Verifσ
  initialState := verifInit
  m := verifMLimpo
  Γk₀Fin := inferInstanceAs (Fintype TokVerif)

private lemma limpo_update_entrada (xs xs' : List TokVerif) (out : List Bool) :
    Function.update (verifStk xs out) VerifK.entrada xs' = verifStk xs' out := by
  funext k; cases k <;> rfl

private lemma limpo_update_saida (xs : List TokVerif) (out out' : List Bool) :
    Function.update (verifStk xs out) VerifK.saida out' = verifStk xs out' := by
  funext k; cases k <;> rfl

private lemma limpo_step_scan_cons (t : TokVerif) (ts : List TokVerif) (s : Verifσ)
    (heof : (verifUpdate s (some t)).eof = false) :
    Turing.TM2.step verifMLimpo
        (⟨some VerifΛ.scan, s, verifStk (t :: ts) []⟩ : Turing.TM2.Cfg VerifΓ VerifΛ Verifσ) =
      some ⟨some VerifΛ.scan, verifUpdate s (some t), verifStk ts []⟩ := by
  have h0 : Turing.TM2.step verifMLimpo
        (⟨some VerifΛ.scan, s, verifStk (t :: ts) []⟩ : Turing.TM2.Cfg VerifΓ VerifΛ Verifσ) =
      some (cond (verifUpdate s (some t)).eof
        ⟨some VerifΛ.emit, verifUpdate s (some t),
          Function.update (verifStk (t :: ts) []) VerifK.entrada ts⟩
        ⟨some VerifΛ.scan, verifUpdate s (some t),
          Function.update (verifStk (t :: ts) []) VerifK.entrada ts⟩) := rfl
  rw [heof, limpo_update_entrada] at h0
  exact h0

private lemma limpo_step_scan_nil (s : Verifσ) :
    Turing.TM2.step verifMLimpo
        (⟨some VerifΛ.scan, s, verifStk [] []⟩ : Turing.TM2.Cfg VerifΓ VerifΛ Verifσ) =
      some ⟨some VerifΛ.emit, { s with eof := true }, verifStk [] []⟩ := by
  have h0 : Turing.TM2.step verifMLimpo
        (⟨some VerifΛ.scan, s, verifStk [] []⟩ : Turing.TM2.Cfg VerifΓ VerifΛ Verifσ) =
      some ⟨some VerifΛ.emit, { s with eof := true },
        Function.update (verifStk [] []) VerifK.entrada []⟩ := rfl
  rw [limpo_update_entrada] at h0
  exact h0

private lemma limpo_step_emit (s : Verifσ) :
    Turing.TM2.step verifMLimpo
        (⟨some VerifΛ.emit, s, verifStk [] []⟩ : Turing.TM2.Cfg VerifΓ VerifΛ Verifσ) =
      some ⟨none, verifInit, verifStk [] [s.allSat]⟩ := by
  have h0 : Turing.TM2.step verifMLimpo
        (⟨some VerifΛ.emit, s, verifStk [] []⟩ : Turing.TM2.Cfg VerifΓ VerifΛ Verifσ) =
      some ⟨none, verifInit, Function.update (verifStk [] []) VerifK.saida [s.allSat]⟩ := rfl
  rw [limpo_update_saida] at h0
  exact h0

/-- A execução inteira: para em `xs.length + 2` passos, com o registrador devolvido. -/
theorem verificadorLimpo_scan_halts (xs : List TokVerif) (s : Verifσ) (hs : s.eof = false) :
    HaltsInSteps finTM2_VerificadorLimpo
      (⟨some VerifΛ.scan, s, verifStk xs []⟩ : Turing.TM2.Cfg VerifΓ VerifΛ Verifσ)
      (⟨none, verifInit, verifStk [] [(verifFold s xs).allSat]⟩ :
        Turing.TM2.Cfg VerifΓ VerifΛ Verifσ)
      (xs.length + 2) := by
  induction xs generalizing s with
  | nil =>
    have h3 : Turing.TM2.step verifMLimpo
        (⟨none, verifInit, verifStk [] [s.allSat]⟩ :
          Turing.TM2.Cfg VerifΓ VerifΛ Verifσ) = none := rfl
    exact HaltsInSteps.step (limpo_step_scan_nil s)
      (HaltsInSteps.step (limpo_step_emit { s with eof := true }) (HaltsInSteps.halted _ h3))
  | cons t ts ih =>
    have heof : (verifUpdate s (some t)).eof = false := by
      cases t
      · exact hs
      · exact hs
      · rfl
    exact HaltsInSteps.step (limpo_step_scan_cons t ts s heof)
      (ih (verifUpdate s (some t)) heof)

private lemma limpo_initCfg (xs : List TokVerif) :
    initCfg finTM2_VerificadorLimpo xs =
      (⟨some VerifΛ.scan, verifInit, verifStk xs []⟩ : Turing.TM2.Cfg VerifΓ VerifΛ Verifσ) := by
  simp only [initCfg]
  congr 1
  funext k
  cases k <;> rfl

private lemma limpo_haltList (out : List Bool) :
    Turing.haltList finTM2_VerificadorLimpo out =
      (⟨none, verifInit, verifStk [] out⟩ : Turing.TM2.Cfg VerifΓ VerifΛ Verifσ) := by
  simp only [Turing.haltList]
  congr 1
  funext k
  cases k <;> rfl

/-- ★ A saída no contrato do Mathlib: `TM2OutputsInTime`, com cota `L + 2`. -/
theorem verificadorLimpo_saida (xs : List TokVerif) :
    Nonempty (Turing.TM2OutputsInTime finTM2_VerificadorLimpo xs (some (verifSpec xs))
      (verifPoly.eval xs.length)) := by
  have h : HaltsInSteps finTM2_VerificadorLimpo (initCfg finTM2_VerificadorLimpo xs)
      (Turing.haltList finTM2_VerificadorLimpo (verifSpec xs)) (xs.length + 2) := by
    rw [limpo_initCfg, limpo_haltList]
    exact verificadorLimpo_scan_halts xs verifInit rfl
  exact saida_no_contrato_do_mathlib finTM2_VerificadorLimpo xs (verifSpec xs) (xs.length + 2) _ h
    (by simp [verifPoly, Polynomial.eval_add, Polynomial.eval_X, Polynomial.eval_C])

/-- O habitante: a verificação pareada na classe polinomial do Mathlib. -/
noncomputable def oVerificadorNaClasseDoMathlib :
    Turing.TM2ComputableInPolyTime (id : List TokVerif → List TokVerif)
      (id : List Bool → List Bool) verifSpec where
  tm := finTM2_VerificadorLimpo
  inputAlphabet := Equiv.refl TokVerif
  outputAlphabet := Equiv.refl Bool
  time := verifPoly
  outputsFun := fun xs => by
    show Turing.TM2OutputsInTime finTM2_VerificadorLimpo (List.map id xs)
      (some (List.map id (verifSpec xs))) (verifPoly.eval xs.length)
    rw [List.map_id, List.map_id]
    exact Classical.choice (verificadorLimpo_saida xs)

/-- ★ A classe polinomial do Mathlib está habitada por uma máquina da casa. -/
theorem o_verificador_esta_na_classe_do_mathlib :
    Nonempty (Turing.TM2ComputableInPolyTime (id : List TokVerif → List TokVerif)
      (id : List Bool → List Bool) verifSpec) :=
  ⟨oVerificadorNaClasseDoMathlib⟩

end TGLExt
