import TGLExt.Fronteira418.LoopMachine

set_option autoImplicit false

/-!
# O laço completo da autoredutibilidade

O combustível é canônico por construção: `n` marcas idênticas. A primeira
rodada é sempre executada; as marcas contam os reinícios posteriores.
-/

namespace Fronteira418

open Turing TGLExt.APonteAoTM2 TGLExt.PonteCookLevin
open TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome

abbrev DecisorCompleto :=
  Turing.TM2ComputableInPolyTime codificaEntrada codificaEntrada (passoParcial decideSAT)

abbrev Fuel (M : DecisorCompleto) := List (Option (Sum Simbolo (M.tm.Γ M.tm.k₁)))

/-- `n` marcas de combustível, todas com a forma exigida pelo controlador. -/
def canonicalFuel (M : DecisorCompleto) (n : ℕ) : Fuel M :=
  List.replicate n (some (Sum.inl Simbolo.sep))

/-- Conversão da saída de `M` para a próxima entrada da mesma máquina. -/
def readOutM (M : DecisorCompleto) : M.tm.Γ M.tm.k₁ → M.tm.Γ M.tm.k₀ :=
  fun x => M.inputAlphabet.invFun (M.outputAlphabet x)

/-- O relógio do laço, contando a primeira rodada e todos os reinícios. -/
noncomputable def loopClock (M : DecisorCompleto) : ℕ → EstadoParcial → ℕ
  | 0, s => M.time.eval (codificaEntrada s).length + 1
  | n + 1, s =>
      (M.time.eval (codificaEntrada s).length +
          2 * (codificaEntrada (passoParcial decideSAT s)).length + 3) +
        loopClock M n (passoParcial decideSAT s)

/-- Execução completa do laço, com saída e relógio explícitos. -/
noncomputable def loop_run (M : DecisorCompleto)
    [Fintype (M.tm.Γ M.tm.k₁)] (n : ℕ) (s : EstadoParcial) :
    StateTransition.EvalsToInTime
      (machine M.tm Simbolo.sep M.inputAlphabet.invFun (readOutM M)).step
      (entryLoop M.tm (canonicalFuel M n)
        (List.map M.inputAlphabet.invFun (codificaEntrada s)))
      (some (haltList (machine M.tm Simbolo.sep M.inputAlphabet.invFun (readOutM M))
        (List.map M.outputAlphabet.invFun
          (codificaEntrada ((passoParcial decideSAT)^[n + 1] s)))))
      (loopClock M n s) := by
  induction n generalizing s with
  | zero =>
    have h := M.outputsFun s
    have hr : StateTransition.EvalsToInTime
        (machine M.tm Simbolo.sep M.inputAlphabet.invFun (readOutM M)).step
        (entryLoop M.tm []
          (List.map M.inputAlphabet.invFun (codificaEntrada s)))
        (some (checkStage M.tm []
          (List.map M.outputAlphabet.invFun (codificaEntrada (passoParcial decideSAT s)))))
        (M.time.eval (codificaEntrada s).length) := by
      rw [← loopMap_init_eq_entry, ← loopMap_halt_eq_check]
      exact lift_round M.tm Simbolo.sep M.inputAlphabet.invFun (readOutM M) [] [] h (by rfl)
    have chain := StateTransition.EvalsToInTime.trans
      (machine M.tm Simbolo.sep M.inputAlphabet.invFun (readOutM M)).step
      (M.time.eval (codificaEntrada s).length) 1 _ _ _ hr
      (finish_outputs M.tm Simbolo.sep M.inputAlphabet.invFun (readOutM M)
        (List.map M.outputAlphabet.invFun (codificaEntrada (passoParcial decideSAT s))))
    convert chain using 1 <;>
      simp [loopClock, Nat.add_comm] <;> rfl
  | succ n ih =>
    have h := M.outputsFun s
    have one := one_more_round M.tm Simbolo.sep M.inputAlphabet.invFun (readOutM M)
      (canonicalFuel M n)
      (List.map M.inputAlphabet.invFun (codificaEntrada s))
      (List.map M.outputAlphabet.invFun (codificaEntrada (passoParcial decideSAT s)))
      (M.time.eval (codificaEntrada s).length) h
    have next := ih (passoParcial decideSAT s)
    rw [Function.iterate_succ_apply] at next
    have next' : StateTransition.EvalsToInTime
        (machine M.tm Simbolo.sep M.inputAlphabet.invFun (readOutM M)).step
        (entryLoop M.tm (canonicalFuel M n)
          ((List.map M.outputAlphabet.invFun (codificaEntrada (passoParcial decideSAT s))).map
            (readOutM M)))
        (some (haltList (machine M.tm Simbolo.sep M.inputAlphabet.invFun (readOutM M))
          (List.map M.outputAlphabet.invFun
            (codificaEntrada ((passoParcial decideSAT)^[n + 1]
              (passoParcial decideSAT s))))))
        (loopClock M n (passoParcial decideSAT s)) := by
      simpa [readOutM, Function.comp_def, List.map_map] using next
    have chain := StateTransition.EvalsToInTime.trans
      (machine M.tm Simbolo.sep M.inputAlphabet.invFun (readOutM M)).step
      (M.time.eval (codificaEntrada s).length +
        2 * (List.map M.outputAlphabet.invFun
          (codificaEntrada (passoParcial decideSAT s))).length + 3)
      (loopClock M n (passoParcial decideSAT s)) _ _ _ one next'
    convert chain using 1
    · simp [canonicalFuel, List.replicate_succ]
    · rfl
    · simp [loopClock, Nat.add_comm]

end Fronteira418

#print axioms Fronteira418.loop_run
