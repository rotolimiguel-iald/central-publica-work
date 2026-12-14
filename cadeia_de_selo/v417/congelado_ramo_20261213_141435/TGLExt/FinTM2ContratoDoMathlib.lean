import TGLExt.FinTM2Base

/-!
# Do `HaltsInSteps` ao contrato do Mathlib (oficina, 10/12/2026)

`FinTM2Base` (operador) define a execução `HaltsInSteps` e o contrato `PolyOutputs`. O
contrato que `AFronteira` pede é outro: `Turing.TM2OutputsInTime`, do Mathlib, que exige
que a configuração final seja exatamente `Turing.haltList tm saída` (rótulo `none`,
registrador de volta ao estado inicial, só a pilha de saída ocupada).

Este módulo liga os dois, sem `sorry`:

* `haltsInSteps_itera`: `HaltsInSteps tm c c_fim n` dá a iteração do Mathlib em `n` passos.
* `initCfg_eq_initList`: a configuração inicial do operador é a do Mathlib.
* `saida_no_contrato_do_mathlib`: se a execução termina em `haltList tm saída` dentro de
  `m` passos, então há `TM2OutputsInTime tm l (some saída) m`.

O que falta a uma máquina com `PolyOutputs` para servir à fronteira fica, assim, exato:
terminar em `haltList` (limpar as pilhas de trabalho e devolver o registrador ao estado
inicial) e ter os alfabetos equivalentes aos da casa. Nada aqui habita `AFronteira`.
-/

set_option autoImplicit false

namespace TGLExt

/-- A execução do operador é a iteração do Mathlib. -/
theorem haltsInSteps_itera {tm : Turing.FinTM2}
    {c c_fim : Turing.TM2.Cfg tm.Γ tm.Λ tm.σ} {n : ℕ}
    (h : HaltsInSteps tm c c_fim n) :
    (flip bind tm.step)^[n] (some c) = some c_fim := by
  induction h with
  | halted c hnone => rfl
  | step hstep hrest ih =>
    have e : flip bind tm.step (some _) = some _ := hstep
    rw [Function.iterate_succ_apply, e]
    exact ih

/-- A configuração inicial do operador é a do Mathlib. -/
theorem initCfg_eq_initList (tm : Turing.FinTM2) (l : List (tm.Γ tm.k₀)) :
    initCfg tm l = Turing.initList tm l := by
  unfold initCfg Turing.initList
  congr 1
  funext k
  by_cases h : k = tm.k₀
  · subst h
    simp
  · simp [h]

/-- Terminar em `haltList` dentro de `m` passos é o contrato do Mathlib. -/
theorem saida_no_contrato_do_mathlib (tm : Turing.FinTM2) (l : List (tm.Γ tm.k₀))
    (saida : List (tm.Γ tm.k₁)) (n m : ℕ)
    (h : HaltsInSteps tm (initCfg tm l) (Turing.haltList tm saida) n) (hn : n ≤ m) :
    Nonempty (Turing.TM2OutputsInTime tm l (some saida) m) := by
  rw [initCfg_eq_initList] at h
  exact ⟨⟨⟨n, haltsInSteps_itera h⟩, hn⟩⟩

end TGLExt
