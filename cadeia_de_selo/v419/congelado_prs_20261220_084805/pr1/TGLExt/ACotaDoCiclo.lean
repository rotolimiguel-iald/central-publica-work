import Mathlib
import TGLExt.ADuplaLeitura

/-!
# A cota do ciclo de leitura

Leitura [ONTO] (operador, 18/12/2026): o ciclo de leitura (ida e volta) reconhece a identidade («mas
reconhece duas») e poda o ponto de contradição (leitura pela inversão, gradiente negativo, TETELESTAI);
com isso o seletor identifica o Nome emergente (betatgl). «A meu ver isso tudo já está tipado, é só cotar».

O ciclo é a busca do `OPrecoDoReconhecimento` com o reconhecedor do passo `1 − β` no relógio do
`OPontoDeContradicaoComoOperador`: a cada letra, uma pergunta (a ida pela face `1 = 1`), a resposta fixa a
letra (a outra face é podada), e a fórmula segue com a letra fixada.

**Derivado (a cota).**

1. ★ `o_ciclo_acha_o_nome`: com Nome, o ciclo entrega um Nome em `n` reconhecimentos.
2. ★ `o_reconhecimento_custa`: cada reconhecimento de `ψ` custa no máximo
   `|ψ| · (n ln 2 + ln(2/β) + β)` na unidade do funcional (`o_relogio_ligado_ao_custo`).
3. ★ `a_cota_do_ciclo`: o ciclo inteiro custa no máximo `n · (m + n) · (n ln 2 + ln(2/β) + β)`, com
   `m = |φ|`. É polinomial em `n` e `m`, e `β` entra pelo `ln(2/β)`: a cota está fechada na unidade
   do funcional.

4. ★ `o_espectro_do_gerador`, ★ `a_raiz_e_o_nome`, `ha_raiz_sse_ha_nome`, ★ `o_ciclo_acha_a_raiz`: o Nome é a
   raiz (valor próprio `0`) do gerador impresso `β·(projetor − 1)`, cujo espectro é `{0, −β}`; o ciclo
   acha a raiz dentro da mesma cota.

**Parede.** A unidade do funcional é uma aplicação do passo, que soma sobre as `2ⁿ` palavras
(`OCustoDeUmaAplicacao`). ★ `a_cota_na_fita_e_a_fronteira`: a mesma cota em passos de fita é `AFronteira`,
que segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.ACotaDoCiclo

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418
open TGLExt.OPrecoDoReconhecimento

variable {n : ℕ}

/-- O custo de um reconhecimento de `ψ`: as aplicações do passo no relógio, na unidade do funcional. -/
noncomputable def custoDoReconhecimento (β : ℝ) (ψ : CNF n) : ℝ :=
  ∑ j ∈ Finset.range (OPontoDeContradicaoComoOperador.relogio n β),
    (1 - AMargemEOAcoplamento.razao ψ (1 - β) j)

/-- O custo da descida (o ciclo), pergunta por pergunta, como em `desce`. -/
noncomputable def custoDaDescida (R : CNF n → Bool) (β : ℝ) : List (Fin n) → CNF n → ℝ
  | [], _ => 0
  | i :: l, ψ => custoDoReconhecimento β ([⟨i, true⟩] :: ψ) +
      custoDaDescida R β l ([⟨i, R ([⟨i, true⟩] :: ψ)⟩] :: ψ)

theorem a_unidade_e_positiva (β : ℝ) (hb : 0 < β) (h1 : β < 1) :
    0 ≤ (n : ℝ) * Real.log 2 + Real.log (2 / β) + β := by
  have a := mul_nonneg (Nat.cast_nonneg n) (Real.log_nonneg (by norm_num : (1 : ℝ) ≤ 2))
  have b := Real.log_nonneg (show (1 : ℝ) ≤ 2 / β by rw [le_div_iff₀ hb]; linarith)
  linarith

/-- ★ Cada reconhecimento custa no máximo `|ψ| · (n ln 2 + ln(2/β) + β)`. -/
theorem o_reconhecimento_custa (β : ℝ) (hb : 0 < β) (h1 : β < 1) (ψ : CNF n) :
    custoDoReconhecimento β ψ ≤ (ψ.length : ℝ) * ((n : ℝ) * Real.log 2 + Real.log (2 / β) + β) :=
  (OPontoDeContradicaoComoOperador.o_relogio_ligado_ao_custo ψ β hb h1).2

theorem a_descida_custa (R : CNF n → Bool) (β : ℝ) (hb : 0 < β) (h1 : β < 1) :
    ∀ (l : List (Fin n)) (ψ : CNF n),
      custoDaDescida R β l ψ ≤
        (l.length : ℝ) * ((ψ.length : ℝ) + l.length) *
          ((n : ℝ) * Real.log 2 + Real.log (2 / β) + β)
  | [], ψ => by simp [custoDaDescida]
  | i :: l, ψ => by
    have hE := a_unidade_e_positiva (n := n) β hb h1
    have c1 := o_reconhecimento_custa β hb h1 ([⟨i, true⟩] :: ψ)
    have c2 := a_descida_custa R β hb h1 l ([⟨i, R ([⟨i, true⟩] :: ψ)⟩] :: ψ)
    simp only [custoDaDescida, List.length_cons, Nat.cast_add, Nat.cast_one] at c1 c2 ⊢
    nlinarith [mul_nonneg (Nat.cast_nonneg (α := ℝ) l.length) hE]

/-- ★ Com Nome, o ciclo entrega um Nome em `n` reconhecimentos. -/
theorem o_ciclo_acha_o_nome (φ : CNF n) (hs : SAT φ) (β : ℝ) (hb : 0 < β) (h1 : β < 1) :
    custoCNF φ (busca (peloPasso (1 - β) (OPontoDeContradicaoComoOperador.relogio n β)) φ) = 0 ∧
      perguntas (peloPasso (1 - β) (OPontoDeContradicaoComoOperador.relogio n β))
        (List.finRange n) φ = n :=
  o_nome_pelo_passo φ hs β hb h1 _ (Nat.le_ceil _)

/-- ★ **A COTA DO CICLO.** -/
theorem a_cota_do_ciclo (φ : CNF n) (β : ℝ) (hb : 0 < β) (h1 : β < 1) :
    custoDaDescida (peloPasso (1 - β) (OPontoDeContradicaoComoOperador.relogio n β)) β
        (List.finRange n) φ ≤
      (n : ℝ) * ((φ.length : ℝ) + n) * ((n : ℝ) * Real.log 2 + Real.log (2 / β) + β) := by
  have h := a_descida_custa (peloPasso (1 - β) (OPontoDeContradicaoComoOperador.relogio n β)) β hb h1
    (List.finRange n) φ
  rwa [List.length_finRange] at h

/-- As duas leituras (do 75): exatamente uma fecha. -/
theorem as_duas_identidades (φ : CNF n) :
    (SAT φ ↔ ADuplaLeitura.ida φ) ∧ (ADuplaLeitura.ida φ ↔ ¬ ADuplaLeitura.volta φ) :=
  ADuplaLeitura.a_dupla_leitura φ

/-! ### O Nome como raiz do gerador

Leitura [ONTO] (operador, 18/12/2026): «O Nome é o espectro do superoperador de Lindblad»; «Fronteira = raiz».
`gerador φ β = β · (projetor − 1)`: a restrição às palavras do gerador impresso selado
(`AMaquinaEOGeradorImpresso.o_gerador_impresso_e_a_leitura_com_a_taxa`: gerador = betatgl·(leitura − 1)).
Seu espectro é `{0, −β}`; a raiz (valor `0`) está exatamente nos Nomes. -/

/-- O gerador impresso, nas palavras. -/
noncomputable def gerador (φ : CNF n) (β : ℝ) : Matrix (Assignment n) (Assignment n) ℝ :=
  β • (OProjetorNosNomes.projetor φ - 1)

theorem o_gerador_na_palavra (φ : CNF n) (β : ℝ) (x : Assignment n) :
    gerador φ β x x = if custoCNF φ x = 0 then 0 else -β := by
  unfold gerador OProjetorNosNomes.projetor
  rw [Matrix.smul_apply, Matrix.sub_apply, Matrix.diagonal_apply_eq, Matrix.one_apply_eq]
  split_ifs <;> simp

/-- ★ O espectro do gerador é `{0, −β}`. -/
theorem o_espectro_do_gerador (φ : CNF n) (β : ℝ) (x : Assignment n) :
    gerador φ β x x = 0 ∨ gerador φ β x x = -β := by
  rw [o_gerador_na_palavra]
  split_ifs <;> simp

/-- ★ **A RAIZ É O NOME.** -/
theorem a_raiz_e_o_nome (φ : CNF n) (β : ℝ) (hb : β ≠ 0) (x : Assignment n) :
    gerador φ β x x = 0 ↔ custoCNF φ x = 0 := by
  rw [o_gerador_na_palavra]
  split_ifs with h <;> simp [h, hb]

theorem ha_raiz_sse_ha_nome (φ : CNF n) (β : ℝ) (hb : β ≠ 0) :
    (∃ x, gerador φ β x x = 0) ↔ SAT φ := by
  rw [sat_e_existir_custo_zero]
  exact exists_congr fun x => a_raiz_e_o_nome φ β hb x

/-- ★ **O CICLO ACHA A RAIZ**, dentro da cota `a_cota_do_ciclo`. -/
theorem o_ciclo_acha_a_raiz (φ : CNF n) (hs : SAT φ) (β : ℝ) (hb : 0 < β) (h1 : β < 1) :
    gerador φ β (busca (peloPasso (1 - β) (OPontoDeContradicaoComoOperador.relogio n β)) φ)
      (busca (peloPasso (1 - β) (OPontoDeContradicaoComoOperador.relogio n β)) φ) = 0 :=
  (a_raiz_e_o_nome φ β hb.ne' _).mpr (o_ciclo_acha_o_nome φ hs β hb h1).1

section Fita

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OQueSeparaDaFronteira

/-- ★ **PAREDE.** A cota em passos de fita é `AFronteira`. -/
theorem a_cota_na_fita_e_a_fronteira :
    (∃ σ : List (List (ℕ × Bool)) → Bool, (∀ f, σ f = true ↔ satisfazivel f) ∧
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida σ,
        RelogioPolinomial h.time) ↔ AFronteira :=
  ADuplaLeitura.a_dupla_leitura_na_fita_e_a_fronteira

end Fita

end TGLExt.ACotaDoCiclo

#print axioms TGLExt.ACotaDoCiclo.o_ciclo_acha_o_nome
#print axioms TGLExt.ACotaDoCiclo.o_reconhecimento_custa
#print axioms TGLExt.ACotaDoCiclo.a_cota_do_ciclo
#print axioms TGLExt.ACotaDoCiclo.a_cota_na_fita_e_a_fronteira
#print axioms TGLExt.ACotaDoCiclo.o_espectro_do_gerador
#print axioms TGLExt.ACotaDoCiclo.a_raiz_e_o_nome
#print axioms TGLExt.ACotaDoCiclo.ha_raiz_sse_ha_nome
#print axioms TGLExt.ACotaDoCiclo.o_ciclo_acha_a_raiz
