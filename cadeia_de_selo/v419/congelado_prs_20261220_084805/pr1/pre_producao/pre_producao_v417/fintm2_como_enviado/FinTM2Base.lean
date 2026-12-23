import Mathlib.Computability.TMComputable

namespace TGLExt

/-- Configuração inicial canônica de uma `Turing.FinTM2` real do Mathlib:
    controle em `some tm.main`, registrador em `tm.initialState`,
    pilha `tm.k₀` carregada com `l` e demais pilhas vazias. -/
def initCfg (tm : Turing.FinTM2) (l : List (tm.Γ tm.k₀)) :
    Turing.TM2.Cfg tm.Γ tm.Λ tm.σ :=
  ⟨some tm.main, tm.initialState, fun k => if h : k = tm.k₀ then h ▸ l else []⟩

/-- Execução exata em `n` transições de `Turing.TM2.step tm.M` até parada (`step = none`). -/
inductive HaltsInSteps (tm : Turing.FinTM2) :
    Turing.TM2.Cfg tm.Γ tm.Λ tm.σ → Turing.TM2.Cfg tm.Γ tm.Λ tm.σ → ℕ → Prop
  | halted (c : Turing.TM2.Cfg tm.Γ tm.Λ tm.σ)
      (h : Turing.TM2.step tm.M c = none) :
      HaltsInSteps tm c c 0
  | step {c c' c_end : Turing.TM2.Cfg tm.Γ tm.Λ tm.σ} {n : ℕ}
      (hstep : Turing.TM2.step tm.M c = some c')
      (hrest : HaltsInSteps tm c' c_end n) :
      HaltsInSteps tm c c_end (n + 1)

/-- Espelho de `OZeroModularCustaUmPasso`: nenhuma `FinTM2` entrega saída em 0 passos. -/
theorem zero_passos_impossivel (tm : Turing.FinTM2) (l : List (tm.Γ tm.k₀))
    (c_end : Turing.TM2.Cfg tm.Γ tm.Λ tm.σ) :
    ¬ HaltsInSteps tm (initCfg tm l) c_end 0 := by
  intro h
  cases h with
  | halted _ hnone =>
    simp [initCfg, Turing.TM2.step] at hnone

/-- Todo habitante que para paga ao menos 1 passo (`1 ≤ n`). -/
theorem custo_minimo_um_passo {tm : Turing.FinTM2} {l : List (tm.Γ tm.k₀)}
    {c_end : Turing.TM2.Cfg tm.Γ tm.Λ tm.σ} {n : ℕ}
    (h : HaltsInSteps tm (initCfg tm l) c_end n) : 1 ≤ n := by
  cases n with
  | zero => exact False.elim (zero_passos_impossivel tm l c_end h)
  | succ k => exact Nat.succ_le_succ (Nat.zero_le k)

/-- Contrato polinomial honesto de saída de `FinTM2` (com garantia explícita `1 ≤ n`). -/
def PolyOutputs (tm : Turing.FinTM2)
    (spec : List (tm.Γ tm.k₀) → List (tm.Γ tm.k₁))
    (p : Polynomial ℕ) : Prop :=
  ∀ l : List (tm.Γ tm.k₀),
    ∃ n c_end,
      HaltsInSteps tm (initCfg tm l) c_end n ∧
      c_end.stk tm.k₁ = spec l ∧
      1 ≤ n ∧
      n ≤ p.eval l.length

end TGLExt

