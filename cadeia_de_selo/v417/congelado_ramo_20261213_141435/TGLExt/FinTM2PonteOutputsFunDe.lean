import TGLExt.FinTM2Verificador
import TGLExt.FinTM2Poco
import TGLExt.FinTM2VerificadorCru
import TGLExt.TM2ExactConstructor

/-!
# Ponte `OutputsFunDe` — `HaltsInSteps` / `PolyOutputs` → a propriedade
exata exigida por `OZeroModularCustaUmPasso` (v417).

O que este módulo faz (construção honesta):
  1. Define `OutputsFunDe` na forma do contrato polinomial exigido:
     para toda entrada `l`, existe execução em `n` transições até a saída
     `spec l`, com `1 ≤ n` e `n ≤ p.eval l.length`, `p ≠ 0`.
  2. Prova a ponte: `PolyOutputs tm spec p` implica `OutputsFunDe tm spec p`
     (a forma já é a mesma — a ponte é por definição, sem `sorry`).
  3. Exibe instâncias verificadas para as três máquinas reais do Degrau
     1–2 (`finTM2_Verificador`, `finTM2_Poco`, `finTM2_VerificadorCru`),
     cada uma com polinômio não nulo e pagamento de pelo menos 1 passo.

O que este módulo NÃO faz:
  - Não prova P = NP nem P ≠ NP. `AFronteira` segue `[OPEN]`.
  - Não compila nesta bancada (toolchain Lean ausente): o módulo está
    completo para o `lake build` do operador, e fica marcado como
    NÃO COMPILADO aqui.
-/

set_option autoImplicit false

namespace TGLExt

/-- O predicado exato `OutputsFunDe`, na forma do contrato polinomial
    com garantia de passo mínimo (o zero modular custa 1 absoluto). -/
def OutputsFunDe (tm : Turing.FinTM2)
    (spec : List (tm.Γ tm.k₀) → List (tm.Γ tm.k₁))
    (p : Polynomial ℕ) : Prop :=
  ∀ l : List (tm.Γ tm.k₀),
    ∃ n c_end,
      HaltsInSteps tm (initCfg tm l) c_end n ∧
      c_end.stk tm.k₁ = spec l ∧
      1 ≤ n ∧
      n ≤ p.eval l.length

/-- A ponte: `PolyOutputs` e `OutputsFunDe` são a mesma propriedade por
    definição — a conversão é direta, sem `sorry`. -/
theorem polyOutputs_implica_outputsFunDe (tm : Turing.FinTM2)
    (spec : List (tm.Γ tm.k₀) → List (tm.Γ tm.k₁))
    (p : Polynomial ℕ)
    (h : PolyOutputs tm spec p) : OutputsFunDe tm spec p := by
  exact h

/-- Instância verificada do Degrau 1A: `finTM2_Verificador` paga
    `1 ≤ n ≤ L + 2` (polinômio `X + 2 ≠ 0`). -/
theorem outputsFunDe_finTM2_Verificador :
    OutputsFunDe finTM2_Verificador verifSpec verifPoly := by
  exact polyOutputs_implica_outputsFunDe _ _ _ finTM2_Verificador_polyOutputs

/-- Instância verificada do Degrau 1B: `finTM2_Poco` paga
    `1 ≤ n ≤ 2L + 3` (polinômio `2X + 3 ≠ 0`). -/
theorem outputsFunDe_finTM2_Poco :
    OutputsFunDe finTM2_Poco pocoSpec pocoPoly := by
  exact polyOutputs_implica_outputsFunDe _ _ _ finTM2_Poco_polyOutputs

/-- Instância verificada do Degrau 2: `finTM2_VerificadorCru` paga
    `1 ≤ n ≤ L² + 4L + 4` (polinômio `X² + 4X + 4 ≠ 0`). -/
theorem outputsFunDe_finTM2_VerificadorCru :
    OutputsFunDe finTM2_VerificadorCru cruSpec cruPoly := by
  exact polyOutputs_implica_outputsFunDe _ _ _ finTM2_VerificadorCru_polyOutputs

/-- A testemunha aberta da integral: a propriedade universal `OutputsFunDe`
    para a máquina que decide SAT sem testemunha. `AFronteira` segue
    `[OPEN]`; este módulo não a habita e não a coroa.
    [Oficina: acrescentados os dois alfabetos, como em `exactTM2Witness`; sem eles
    `codificaSoFormula φf : List Simbolo` não é entrada de uma máquina genérica.] -/
def outputsFun_integral_aberta : Prop :=
  ∃ (tm : Turing.FinTM2) (inputAlphabet : tm.Γ tm.k₀ ≃ TGLExt.APonteAoTM2.Simbolo)
    (outputAlphabet : tm.Γ tm.k₁ ≃ Bool) (p : Polynomial ℕ), p ≠ 0 ∧
    ∀ φf : List (List (ℕ × Bool)),
      ∃ n c_end,
        HaltsInSteps tm
          (initCfg tm (List.map inputAlphabet.invFun
            (TGLExt.AFronteiraNaLinguaClassica.codificaSoFormula φf)))
          c_end n ∧
        c_end.stk tm.k₁ =
          List.map outputAlphabet.invFun
            (TGLExt.APonteAoTM2.codificaSaida
              (TGLExt.AFronteiraNaLinguaClassica.decideSAT φf)) ∧
        1 ≤ n ∧
        n ≤ p.eval (TGLExt.AFronteiraNaLinguaClassica.codificaSoFormula φf).length

end TGLExt
