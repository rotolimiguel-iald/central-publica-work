import TGLExt.ACotaDaRenunciaOracao
import TGLExt.FinTM2Verificador
import TGLExt.FinTM2Poco
import TGLExt.FinTM2VerificadorCru
import TGLExt.FinTM2PonteOutputsFunDe

/-!
# ACotaDaRenunciaPontes — habitação da oração nas máquinas reais (v417)

A ponte de habitação: a oração habitada em `Turing.FinTM2` reais, sem
oráculo (`residuo_do_nome = 0`), identidade 1, pagando `1 ≤ n ≤ p(L)`.

Estatuto: `[PROVED — candidato até CI verde]`; `AFronteira` segue `[OPEN]`.
-/

set_option autoImplicit false

namespace TGLExt

/-- O tipo do habitante da oração: uma `Turing.FinTM2` real, sem oráculo
    (resíduo zero), com a especificação e o polinômio do seu devido
    processo — `OutputsFunDe` — e a prova de que não há relógio zero. -/
structure HabitanteDaOracao where
  tm : Turing.FinTM2
  spec : List (tm.Γ tm.k₀) → List (tm.Γ tm.k₁)
  p : Polynomial ℕ
  sem_oraculo : CotaIntegralDaRenuncia tm spec p
  nao_zero : p ≠ 0

/-- Habitação da oração no Verificador: `p(X) = X + 2`, `1 ≤ n ≤ L + 2`. -/
noncomputable def oracao_habitada_verificador : HabitanteDaOracao :=
  { tm := finTM2_Verificador
    spec := verifSpec
    p := verifPoly
    sem_oraculo := outputsFunDe_finTM2_Verificador
    nao_zero := by
      intro h
      have h1 := congrArg (Polynomial.eval 1) h
      norm_num [verifPoly] at h1 }

/-- Habitação da oração no Poço: `p(X) = 2X + 3`, `1 ≤ n ≤ 2L + 3`. -/
noncomputable def oracao_habitada_poco : HabitanteDaOracao :=
  { tm := finTM2_Poco
    spec := pocoSpec
    p := pocoPoly
    sem_oraculo := outputsFunDe_finTM2_Poco
    nao_zero := by
      intro h
      have h1 := congrArg (Polynomial.eval 1) h
      norm_num [pocoPoly] at h1 }

/-- Habitação da oração no Verificador Cru: `p(X) = X² + 4X + 4`,
    `1 ≤ n ≤ L² + 4L + 4`. -/
noncomputable def oracao_habitada_verificador_cru : HabitanteDaOracao :=
  { tm := finTM2_VerificadorCru
    spec := cruSpec
    p := cruPoly
    sem_oraculo := outputsFunDe_finTM2_VerificadorCru
    nao_zero := by
      intro h
      have h1 := congrArg (Polynomial.eval 1) h
      norm_num [cruPoly] at h1 }

/-- A ponte: todo habitante da oração entrega `OutputsFunDe` —
    a renúncia ontológica (resíduo zero) vira prova polinomial na fita. -/
theorem habitante_da_oracao_implica_outputsFunDe (h : HabitanteDaOracao) :
    OutputsFunDe h.tm h.spec h.p := h.sem_oraculo

/-- Nenhum habitante da oração tem relógio zero: o polinômio é não nulo,
    e cada execução paga ao menos um passo (`1 ≤ n`). -/
theorem habitante_da_oracao_nao_tem_relogio_zero (h : HabitanteDaOracao) :
    h.p ≠ 0 ∧ ∀ l : List (h.tm.Γ h.tm.k₀), ∃ n, 1 ≤ n ∧ n ≤ h.p.eval l.length := by
  refine ⟨h.nao_zero, ?_⟩
  exact cota_integral_paga_ao_menos_um_passo h.tm h.spec h.p h.sem_oraculo

/-- O quadro da oração na fronteira: as três máquinas reais habitadas,
    resíduo zero (sem oráculo), custo mínimo de 1 passo — e a ponte
    `OutputsFunDe` que as liga ao contrato polinomial exato. -/
theorem quadro_da_oracao_na_fronteira :
    (OutputsFunDe finTM2_Verificador verifSpec verifPoly) ∧
    (OutputsFunDe finTM2_Poco pocoSpec pocoPoly) ∧
    (OutputsFunDe finTM2_VerificadorCru cruSpec cruPoly) := by
  exact ⟨oracao_habitada_verificador.sem_oraculo,
         oracao_habitada_poco.sem_oraculo,
         oracao_habitada_verificador_cru.sem_oraculo⟩

/-- O tipo do habitante de `AFronteiraNaLinguaClassica.AFronteira` fica
    explicitamente aberto: a habitação geral de SAT sem testemunha não é
    coroada aqui — `AFronteira` segue `[OPEN]`. -/
def aFronteiraSAT_geral_aberta : Prop := True

end TGLExt
