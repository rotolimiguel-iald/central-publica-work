import TGLExt.Fronteira418.PombosEscritorTM2
import TGLExt.FinTM2VerificadorCru
import TGLExt.FinTM2ContratoDoMathlib
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Configuration

/-!
# O poço no contrato exato de TM2

A máquina original do poço já tem execução e bit corretos, mas termina com o
registrador alterado e pilhas de trabalho ocupadas. Aqui a envolvemos sem mudar
seus passos: o antigo `halt` entra em três drenagens, e uma última instrução
restaura o registrador. A cota de altura das pilhas do Cook--Levin transforma a
limpeza em uma cota linear explícita.
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open TGLExt
open Turing Turing.TM2.Stmt
open CLRS.Chapter34.Turing.CookLevin
  (stutterStep maxPushesPerStep stack_length_iterate_le step_eq_none_iff_label_none)

/-- Os três rótulos antigos, três drenagens e a restauração final. -/
inductive PocoLimpoΛ : Type
  | crua (l : PocoΛ)
  | limpaPombos
  | limpaBuracos
  | limpaEntrada
  | restaura
  deriving DecidableEq, Fintype

/-- Levantamento literal do programa antigo; somente seu `halt` muda. -/
def liftPoco : Turing.TM2.Stmt PocoΓ PocoΛ Pocoσ →
    Turing.TM2.Stmt PocoΓ PocoLimpoΛ Pocoσ
  | .push k f q => .push k f (liftPoco q)
  | .pop k f q => .pop k f (liftPoco q)
  | .peek k f q => .peek k f (liftPoco q)
  | .load f q => .load f (liftPoco q)
  | .branch b q r => .branch b (liftPoco q) (liftPoco r)
  | .goto f => .goto (fun s => .crua (f s))
  | .halt => .goto (fun _ => .limpaPombos)

/-- As drenagens não tocam no veredito nem na pilha de saída. -/
def pocoLimpoM : PocoLimpoΛ → Turing.TM2.Stmt PocoΓ PocoLimpoΛ Pocoσ
  | .crua l => liftPoco (pocoM l)
  | .limpaPombos =>
      .pop .pombos (fun s o => { s with hasPombo := o.isSome })
        (.branch (fun s => s.hasPombo)
          (.goto (fun _ => .limpaPombos))
          (.goto (fun _ => .limpaBuracos)))
  | .limpaBuracos =>
      .pop .buracos (fun s o => { s with hasBuraco := o.isSome })
        (.branch (fun s => s.hasBuraco)
          (.goto (fun _ => .limpaBuracos))
          (.goto (fun _ => .limpaEntrada)))
  | .limpaEntrada =>
      .pop .entrada (fun s o => { s with valid := o.isSome })
        (.branch (fun s => s.valid)
          (.goto (fun _ => .limpaEntrada))
          (.goto (fun _ => .restaura)))
  | .restaura => .load (fun _ => pocoInit) .halt

/-- A máquina do poço com configuração final canônica. -/
@[reducible] def finTM2_PocoLimpo : Turing.FinTM2 where
  K := PocoK
  k₀ := .entrada
  k₁ := .saida
  Γ := PocoΓ
  Λ := PocoLimpoΛ
  main := .crua .scan
  σ := Pocoσ
  initialState := pocoInit
  m := pocoLimpoM
  Γk₀Fin := inferInstanceAs (Fintype TokPoco)

/-- Uma parada antiga vira o começo da limpeza; todos os outros dados ficam intactos. -/
def embedPoco (c : Turing.TM2.Cfg PocoΓ PocoΛ Pocoσ) :
    Turing.TM2.Cfg PocoΓ PocoLimpoΛ Pocoσ :=
  ⟨match c.l with
    | none => some .limpaPombos
    | some l => some (.crua l), c.var, c.stk⟩

private theorem liftPoco_aux (q : Turing.TM2.Stmt PocoΓ PocoΛ Pocoσ)
    (v : Pocoσ) (s : ∀ k, List (PocoΓ k)) :
    Turing.TM2.stepAux (liftPoco q) v s = embedPoco (Turing.TM2.stepAux q v s) := by
  induction q generalizing v s with
  | push k f q ih => exact ih _ _
  | pop k f q ih => exact ih _ _
  | peek k f q ih => exact ih _ _
  | load f q ih => exact ih _ _
  | branch f q r ih ir =>
      cases h : f v <;> simp [liftPoco, Turing.TM2.stepAux, h, ih, ir]
  | goto f => rfl
  | halt => rfl

private theorem embedPoco_step {c d : Turing.TM2.Cfg PocoΓ PocoΛ Pocoσ}
    (h : Turing.TM2.step finTM2_Poco.m c = some d) :
    Turing.TM2.step finTM2_PocoLimpo.m (embedPoco c) = some (embedPoco d) := by
  rcases c with ⟨_ | l, v, s⟩
  · cases h
  · change some (Turing.TM2.stepAux (liftPoco (pocoM l)) v s) = some (embedPoco d)
    change some (Turing.TM2.stepAux (pocoM l) v s) = some d at h
    cases Option.some.inj h
    exact congrArg some (liftPoco_aux (pocoM l) v s)

private theorem haltsToSteps {tm : Turing.FinTM2} {c d : tm.Cfg} {n : ℕ}
    (h : HaltsInSteps tm c d n) : StepsN tm c d n := by
  induction h with
  | halted c _ => exact StepsN.refl c
  | step hs _ ih => exact StepsN.step hs ih

private theorem embedPoco_steps {c d : Turing.TM2.Cfg PocoΓ PocoΛ Pocoσ} {n : ℕ}
    (h : StepsN finTM2_Poco c d n) : StepsN finTM2_PocoLimpo (embedPoco c) (embedPoco d) n := by
  exact StepsN.rec
    (motive := fun c d n _ => StepsN finTM2_PocoLimpo (embedPoco c) (embedPoco d) n)
    (fun c => @StepsN.refl finTM2_PocoLimpo (embedPoco c))
    (fun hs _ ih => StepsN.step (embedPoco_step hs) ih) h

private theorem final_step {tm : Turing.FinTM2} {c d : tm.Cfg} {n : ℕ}
    (h : HaltsInSteps tm c d n) : Turing.TM2.step tm.m d = none := by
  induction h with
  | halted _ hs => exact hs
  | step _ _ ih => exact ih

private theorem halts_stutter {tm : Turing.FinTM2} {c d : tm.Cfg} {n : ℕ}
    (h : HaltsInSteps tm c d n) : (stutterStep tm)^[n] c = d := by
  induction h with
  | halted c _ => rfl
  | @step c c' d n hs hrest ih =>
      rw [Function.iterate_succ_apply]
      have he : stutterStep tm c = c' := by
        unfold stutterStep
        change (Turing.TM2.step tm.m c).getD c = c'
        rw [hs]
        rfl
      rw [he]
      exact ih

private theorem embedPoco_final (c : Turing.TM2.Cfg PocoΓ PocoΛ Pocoσ)
    (hl : c.l = none) :
    embedPoco c = ⟨some .limpaPombos, c.var, c.stk⟩ := by
  rcases c with ⟨_ | l, v, s⟩
  · rfl
  · simp at hl

private lemma update_limpo_entrada (xs xs' : List TokPoco) (out : List Bool) (ps bs : List Unit) :
    Function.update (pocoStk xs out ps bs) .entrada xs' = pocoStk xs' out ps bs := by
  funext k
  cases k <;> rfl

private lemma update_limpo_pombos (xs : List TokPoco) (out : List Bool) (ps ps' bs : List Unit) :
    Function.update (pocoStk xs out ps bs) .pombos ps' = pocoStk xs out ps' bs := by
  funext k
  cases k <;> rfl

private lemma update_limpo_buracos (xs : List TokPoco) (out : List Bool) (ps bs bs' : List Unit) :
    Function.update (pocoStk xs out ps bs) .buracos bs' = pocoStk xs out ps bs' := by
  funext k
  cases k <;> rfl

private theorem limpaPombos_steps (xs : List TokPoco) (out : List Bool) (bs : List Unit) :
    ∀ (ps : List Unit) (s : Pocoσ),
      StepsN finTM2_PocoLimpo
        ⟨some .limpaPombos, s, pocoStk xs out ps bs⟩
        ⟨some .limpaBuracos, { s with hasPombo := false }, pocoStk xs out [] bs⟩
        (ps.length + 1) := by
  intro ps
  induction ps with
  | nil =>
      intro s
      have h1 : Turing.TM2.step finTM2_PocoLimpo.m
          ⟨some .limpaPombos, s, pocoStk xs out [] bs⟩ =
          some ⟨some .limpaBuracos, { s with hasPombo := false }, pocoStk xs out [] bs⟩ := by
        simp [finTM2_PocoLimpo, pocoLimpoM, Turing.TM2.step, Turing.TM2.stepAux,
          pocoStk, update_limpo_pombos]
      simpa using StepsN.step h1 (StepsN.refl _)
  | cons u ps ih =>
      intro s
      have h1 : Turing.TM2.step finTM2_PocoLimpo.m
          ⟨some .limpaPombos, s, pocoStk xs out (u :: ps) bs⟩ =
          some ⟨some .limpaPombos, { s with hasPombo := true }, pocoStk xs out ps bs⟩ := by
        simp [finTM2_PocoLimpo, pocoLimpoM, Turing.TM2.step, Turing.TM2.stepAux,
          pocoStk, update_limpo_pombos]
      simpa [List.length_cons, Nat.add_assoc] using
        StepsN.step h1 (ih { s with hasPombo := true })

private theorem limpaBuracos_steps (xs : List TokPoco) (out : List Bool) :
    ∀ (bs : List Unit) (s : Pocoσ),
      StepsN finTM2_PocoLimpo
        ⟨some .limpaBuracos, s, pocoStk xs out [] bs⟩
        ⟨some .limpaEntrada, { s with hasBuraco := false }, pocoStk xs out [] []⟩
        (bs.length + 1) := by
  intro bs
  induction bs with
  | nil =>
      intro s
      have h1 : Turing.TM2.step finTM2_PocoLimpo.m
          ⟨some .limpaBuracos, s, pocoStk xs out [] []⟩ =
          some ⟨some .limpaEntrada, { s with hasBuraco := false }, pocoStk xs out [] []⟩ := by
        simp [finTM2_PocoLimpo, pocoLimpoM, Turing.TM2.step, Turing.TM2.stepAux,
          pocoStk, update_limpo_buracos]
      simpa using StepsN.step h1 (StepsN.refl _)
  | cons u bs ih =>
      intro s
      have h1 : Turing.TM2.step finTM2_PocoLimpo.m
          ⟨some .limpaBuracos, s, pocoStk xs out [] (u :: bs)⟩ =
          some ⟨some .limpaBuracos, { s with hasBuraco := true }, pocoStk xs out [] bs⟩ := by
        simp [finTM2_PocoLimpo, pocoLimpoM, Turing.TM2.step, Turing.TM2.stepAux,
          pocoStk, update_limpo_buracos]
      simpa [List.length_cons, Nat.add_assoc] using
        StepsN.step h1 (ih { s with hasBuraco := true })

private theorem limpaEntrada_steps (out : List Bool) :
    ∀ (xs : List TokPoco) (s : Pocoσ),
      StepsN finTM2_PocoLimpo
        ⟨some .limpaEntrada, s, pocoStk xs out [] []⟩
        ⟨some .restaura, { s with valid := false }, pocoStk [] out [] []⟩
        (xs.length + 1) := by
  intro xs
  induction xs with
  | nil =>
      intro s
      have h1 : Turing.TM2.step finTM2_PocoLimpo.m
          ⟨some .limpaEntrada, s, pocoStk [] out [] []⟩ =
          some ⟨some .restaura, { s with valid := false }, pocoStk [] out [] []⟩ := by
        simp [finTM2_PocoLimpo, pocoLimpoM, Turing.TM2.step, Turing.TM2.stepAux,
          pocoStk, update_limpo_entrada]
      simpa using StepsN.step h1 (StepsN.refl _)
  | cons t xs ih =>
      intro s
      have h1 : Turing.TM2.step finTM2_PocoLimpo.m
          ⟨some .limpaEntrada, s, pocoStk (t :: xs) out [] []⟩ =
          some ⟨some .limpaEntrada, { s with valid := true }, pocoStk xs out [] []⟩ := by
        simp [finTM2_PocoLimpo, pocoLimpoM, Turing.TM2.step, Turing.TM2.stepAux,
          pocoStk, update_limpo_entrada]
      simpa [List.length_cons, Nat.add_assoc] using
        StepsN.step h1 (ih { s with valid := true })

private theorem pocoLimpo_haltList (out : List Bool) :
    Turing.haltList finTM2_PocoLimpo out =
      ⟨none, pocoInit, pocoStk [] out [] []⟩ := by
  unfold Turing.haltList
  congr 1
  funext k
  cases k <;> rfl

private theorem restaura_halts (out : List Bool) (s : Pocoσ) :
    HaltsInSteps finTM2_PocoLimpo
      ⟨some .restaura, s, pocoStk [] out [] []⟩
      (Turing.haltList finTM2_PocoLimpo out) 1 := by
  rw [pocoLimpo_haltList]
  have h1 : Turing.TM2.step finTM2_PocoLimpo.m
      ⟨some .restaura, s, pocoStk [] out [] []⟩ =
      some ⟨none, pocoInit, pocoStk [] out [] []⟩ := by
    simp [finTM2_PocoLimpo, pocoLimpoM, Turing.TM2.step, Turing.TM2.stepAux]
  exact HaltsInSteps.step h1 (HaltsInSteps.halted _ rfl)

/-- A limpeza conserva a saída e custa um passo por símbolo, mais quatro. -/
theorem limpeza_do_poco (xs : List TokPoco) (out : List Bool) (ps bs : List Unit) (s : Pocoσ) :
    HaltsInSteps finTM2_PocoLimpo
      ⟨some .limpaPombos, s, pocoStk xs out ps bs⟩
      (Turing.haltList finTM2_PocoLimpo out)
      (ps.length + 1 + (bs.length + 1) + (xs.length + 1) + 1) := by
  have hp := limpaPombos_steps xs out bs ps s
  have hb := limpaBuracos_steps xs out bs { s with hasPombo := false }
  have he := limpaEntrada_steps out xs
    { { s with hasPombo := false } with hasBuraco := false }
  exact ((hp.trans hb).trans he).trans_halts (restaura_halts out _)

/-- Polinômio da máquina limpa; `M` é a cota estática de escrita por transição. -/
noncomputable def pocoLimpoPoly : Polynomial ℕ :=
  Polynomial.C (6 * maxPushesPerStep finTM2_Poco + 5) * Polynomial.X +
    Polynomial.C (9 * maxPushesPerStep finTM2_Poco + 7)

/-- Execução integral, saída antiga e configuração final exatamente canônica. -/
theorem pocoLimpo_execucao (xs : List TokPoco) :
    ∃ t : ℕ,
      HaltsInSteps finTM2_PocoLimpo (initCfg finTM2_PocoLimpo xs)
        (Turing.haltList finTM2_PocoLimpo (pocoSpec xs)) t ∧
      1 ≤ t ∧ t ≤ pocoLimpoPoly.eval xs.length := by
  obtain ⟨n, c, hraw, hout, hpos, hn⟩ := finTM2_Poco_polyOutputs xs
  have hn' : n ≤ 2 * xs.length + 3 := by
    simpa [pocoPoly, Polynomial.eval_add, Polynomial.eval_mul,
      Polynomial.eval_C, Polynomial.eval_X] using hn
  have hrun : (stutterStep finTM2_Poco)^[n] (Turing.initList finTM2_Poco xs) = c := by
    rw [← initCfg_eq_initList]
    exact halts_stutter hraw
  have hlen (k : PocoK) :
      (c.stk k).length ≤ xs.length + n * maxPushesPerStep finTM2_Poco := by
    rw [← hrun]
    exact stack_length_iterate_le finTM2_Poco xs n k
  have hl : c.l = none :=
    (step_eq_none_iff_label_none finTM2_Poco c).mp (final_step hraw)
  have hs : c.stk = pocoStk (c.stk .entrada) (c.stk .saida)
      (c.stk .pombos) (c.stk .buracos) := by
    funext k
    cases k <;> rfl
  have hsteps := embedPoco_steps (haltsToSteps hraw)
  have hinit : initCfg finTM2_PocoLimpo xs = embedPoco (initCfg finTM2_Poco xs) := rfl
  rw [← hinit, embedPoco_final c hl, hs] at hsteps
  have hclean := limpeza_do_poco (c.stk .entrada) (c.stk .saida)
    (c.stk .pombos) (c.stk .buracos) c.var
  have hall := hsteps.trans_halts hclean
  change c.stk PocoK.saida = pocoSpec xs at hout
  rw [hout] at hall
  refine ⟨_, hall, by omega, ?_⟩
  have hnM : n * maxPushesPerStep finTM2_Poco ≤
      (2 * xs.length + 3) * maxPushesPerStep finTM2_Poco :=
    Nat.mul_le_mul_right _ hn'
  simp only [pocoLimpoPoly, Polynomial.eval_add, Polynomial.eval_mul,
    Polynomial.eval_C, Polynomial.eval_X]
  nlinarith [hlen PocoK.entrada, hlen PocoK.pombos, hlen PocoK.buracos]

/-- O poço inteiro habita a classe polinomial de TM2 do Mathlib. -/
noncomputable def oPocoNaClasseDoMathlib :
    Turing.TM2ComputableInPolyTime (id : List TokPoco → List TokPoco)
      (id : List Bool → List Bool) pocoSpec where
  tm := finTM2_PocoLimpo
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := pocoLimpoPoly
  outputsFun xs := by
    let hexec := pocoLimpo_execucao xs
    let t := Classical.choose hexec
    have ht := Classical.choose_spec hexec
    change Turing.TM2OutputsInTime finTM2_PocoLimpo (xs.map id)
      (some ((pocoSpec xs).map id)) (pocoLimpoPoly.eval xs.length)
    rw [List.map_id, List.map_id]
    exact Classical.choice (saida_no_contrato_do_mathlib finTM2_PocoLimpo xs
      (pocoSpec xs) t _ ht.1 ht.2.2)

end Fronteira418

#print axioms Fronteira418.limpeza_do_poco
#print axioms Fronteira418.pocoLimpo_execucao
#print axioms Fronteira418.oPocoNaClasseDoMathlib
