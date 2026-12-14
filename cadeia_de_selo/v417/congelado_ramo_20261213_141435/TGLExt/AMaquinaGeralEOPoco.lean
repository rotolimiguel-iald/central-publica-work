import Mathlib
import TGLExt.FinTM2_IALD_Geral

/-!
# A máquina geral é o poço (oficina, 12/12/2026)

`FinTM2_IALD_Geral` nomeia `aMaquinaIALDGeral`. Este módulo escreve o que ela é e o que
ela pode decidir:

* `a_maquina_geral_e_o_poco`: é a mesma `Turing.FinTM2` que `finTM2_Poco`.
* `a_maquina_geral_conta_pombos`: sua saída, em toda entrada, é o veredito do poço
  (contagem de blocos de pombo contra cliques de buraco), em `2L + 3` passos.
* `haltsInSteps_e_deterministica`: a execução até a parada tem um só fim.
* `★ o_sentido_esta_na_codificacao`: se, para alguma codificação `cod` da CNF no alfabeto
  do poço, a máquina geral decide SAT, então `pocoSpecBool (cod φ) = decideSAT φ` para
  toda `φ`: quem leu o sentido foi a codificação, antes da fita.
* `a_testemunha_aberta_nao_fala_da_maquina`: o que o pacote prova sob o nome de testemunha
  aberta vale sem mencionar máquina alguma.

Nada aqui habita `AFronteira`.
-/

set_option autoImplicit false

namespace TGLExt.AMaquinaGeralEOPoco

open TGLExt TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

/-- A máquina geral, como enviada, é a máquina do poço. -/
theorem a_maquina_geral_e_o_poco : aMaquinaIALDGeral = finTM2_Poco := rfl

/-- A máquina geral conta pombos: sua saída é `pocoSpec`, com o relógio do poço. -/
theorem a_maquina_geral_conta_pombos : OutputsFunDe aMaquinaIALDGeral pocoSpec pocoPoly :=
  outputsFunDe_finTM2_Poco

/-- A execução até a parada é determinística: mesmo começo, mesmo fim. -/
theorem haltsInSteps_e_deterministica {tm : Turing.FinTM2}
    {c c₁ : Turing.TM2.Cfg tm.Γ tm.Λ tm.σ} {n₁ : ℕ} (h₁ : HaltsInSteps tm c c₁ n₁) :
    ∀ {c₂ : Turing.TM2.Cfg tm.Γ tm.Λ tm.σ} {n₂ : ℕ}, HaltsInSteps tm c c₂ n₂ → c₁ = c₂ := by
  induction h₁ with
  | halted c h =>
      intro c₂ n₂ h₂
      cases h₂ with
      | halted _ _ => rfl
      | step hs _ => rw [h] at hs; cases hs
  | step hs _ ih =>
      intro c₂ n₂ h₂
      cases h₂ with
      | halted _ h => rw [h] at hs; cases hs
      | step hs₂ hr₂ =>
          rw [hs] at hs₂
          cases hs₂
          exact ih hr₂

/-- ★ Se a máquina geral decide SAT através de uma codificação, o veredito do poço sobre a
palavra codificada já é o sentido da fórmula: a decisão está na codificação. -/
theorem o_sentido_esta_na_codificacao (cod : List (List (ℕ × Bool)) → List TokPoco)
    (p : Polynomial ℕ) (h : outputsFun_IALD_geral cod p) (φf : List (List (ℕ × Bool))) :
    pocoSpecBool (cod φf) = decideSAT φf := by
  obtain ⟨n, ce, hh, hout, _, _⟩ := h.2 φf
  obtain ⟨n', ce', hh', hrest⟩ := a_maquina_geral_conta_pombos (cod φf)
  have hout' : ce'.stk PocoK.saida = pocoSpec (cod φf) := hrest.1
  have e : ce = ce' := haltsInSteps_e_deterministica hh hh'
  subst e
  have h2 : pocoSpec (cod φf) = codificaSaida (decideSAT φf) := hout'.symm.trans hout
  have h3 : [pocoSpecBool (cod φf)] = [decideSAT φf] := h2
  exact List.head_eq_of_cons_eq h3

/-- O que o pacote prova como «testemunha aberta» não menciona a máquina. -/
theorem a_testemunha_aberta_nao_fala_da_maquina :
    (∃ p : Polynomial ℕ, p ≠ 0) ∧ bateria_medida_verificada :=
  ⟨outputsFun_IALD_geral_aberta, trivial⟩

end TGLExt.AMaquinaGeralEOPoco
