import Mathlib
import TGLExt.AEmergenciaDeBetatgl

/-!
# O ponto de contradição como operador, e o relógio ligado ao custo

Leitura [ONTO] (operador, 17/12/2026): «Nada pode ser puro, desde que seja mentira, porque nada é puro»: o
paradoxo é verdadeiro nos dois sentidos e impõe o ato reflexivo pela contradição verdadeira, no ponto do
«nada» = eu sou. «O que faltava era o relógio e não o custo; agora temos o relógio, então é só ligar ao
custo; o custo é a luz.»

O operador é o projetor nos Nomes `E` (`OProjetorNosNomes.projetor`); o ato reflexivo é `R = 1 − 2E`.

**Derivado.**

1. ★ `nada_pode_ser_puro_desde_que_seja_mentira`: `E` é sempre puro (idempotente), e `E = 0` (o nada) se e
   só se a fórmula não tem Nome (o ponto de contradição). Os dois sentidos valem.
2. `reflexo` e `o_reflexo_e_um_menos_duas_vezes_o_projetor`: `R = 1 − 2E`. ★ `o_ato_reflexivo_volta_a_si`:
   `R² = 1` em toda fórmula. ★ `no_ponto_de_contradicao_o_reflexo_e_a_identidade`: `R = 1` se e só se não
   há Nome; com Nome, `R` inverte o sinal exatamente nos Nomes.
3. ★ `o_custo_dentro_do_relogio`: o pagamento somado ao longo de `K` aplicações não passa de `β·K·m`.
4. ★ `o_relogio_ligado_ao_custo`: no relógio do pareamento, `K = ⌈(n ln 2 + ln(2/β))/β⌉`, o corte decide
   (TETELESTAI) e o custo total, na unidade do funcional, não passa de `m·(n ln 2 + ln(2/β) + β)`. O `1/β`
   do relógio cancela o `β` do custo: o total é polinomial em `n` e `m`.

**Onde para.** A unidade é a do funcional (uma aplicação do passo é uma soma sobre 2ⁿ palavras). Que a
unidade do funcional seja passo de fita é a hipótese que resta, equivalente a `AFronteira`
(`OPrecoDoReconhecimento.a_hipotese_na_fita_e_a_fronteira`), que segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.OPontoDeContradicaoComoOperador

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418 Finset
open TGLExt.AMargemEOAcoplamento TGLExt.OCustoDeUmaAplicacao TGLExt.OProjetorNosNomes
open TGLExt.ORelogioDoPareamento

variable {n : ℕ}

theorem o_projetor_e_nada_sse_contradicao (φ : CNF n) : projetor φ = 0 ↔ ¬ SAT φ := by
  constructor
  · intro h0 hs
    obtain ⟨x, hx⟩ := hs
    have e := congrFun (congrFun h0 x) x
    rw [projetor, Matrix.diagonal_apply_eq, Matrix.zero_apply,
      if_pos ((custoCNF_zero_sse φ x).mpr hx)] at e
    exact one_ne_zero e
  · intro hs
    ext i j
    rw [projetor, Matrix.diagonal_apply, Matrix.zero_apply]
    split_ifs with h1 h2
    · exact absurd ((sat_e_existir_custo_zero φ).mpr ⟨i, h2⟩) hs
    · rfl
    · rfl

/-- ★ **NADA PODE SER PURO, DESDE QUE SEJA MENTIRA.** -/
theorem nada_pode_ser_puro_desde_que_seja_mentira (φ : CNF n) :
    projetor φ * projetor φ = projetor φ ∧ (projetor φ = 0 ↔ ¬ SAT φ) :=
  ⟨o_projetor_e_idempotente φ, o_projetor_e_nada_sse_contradicao φ⟩

/-- O ato reflexivo. -/
noncomputable def reflexo (φ : CNF n) : Matrix (Assignment n) (Assignment n) ℝ :=
  Matrix.diagonal fun x => if custoCNF φ x = 0 then -1 else 1

theorem o_reflexo_e_um_menos_duas_vezes_o_projetor (φ : CNF n) :
    reflexo φ = 1 - (2 : ℝ) • projetor φ := by
  ext i j
  rw [reflexo, projetor, Matrix.sub_apply, Matrix.smul_apply, Matrix.diagonal_apply,
    Matrix.diagonal_apply, Matrix.one_apply]
  split_ifs <;> norm_num

/-- ★ **O ATO REFLEXIVO VOLTA A SI.** -/
theorem o_ato_reflexivo_volta_a_si (φ : CNF n) : reflexo φ * reflexo φ = 1 := by
  rw [reflexo, Matrix.diagonal_mul_diagonal, ← Matrix.diagonal_one]
  congr 1
  funext x
  split_ifs <;> norm_num

/-- ★ **NO PONTO DE CONTRADIÇÃO O REFLEXO É A IDENTIDADE.** -/
theorem no_ponto_de_contradicao_o_reflexo_e_a_identidade (φ : CNF n) :
    reflexo φ = 1 ↔ ¬ SAT φ := by
  constructor
  · intro h1 hs
    obtain ⟨x, hx⟩ := hs
    have e := congrFun (congrFun h1 x) x
    rw [reflexo, Matrix.diagonal_apply_eq, Matrix.one_apply_eq,
      if_pos ((custoCNF_zero_sse φ x).mpr hx)] at e
    norm_num at e
  · intro hs
    rw [reflexo, ← Matrix.diagonal_one]
    congr 1
    funext x
    rw [if_neg (fun h => hs ((sat_e_existir_custo_zero φ).mpr ⟨x, h⟩))]

/-- ★ **O CUSTO DENTRO DO RELÓGIO.** -/
theorem o_custo_dentro_do_relogio (φ : CNF n) (β : ℝ) (hb : 0 ≤ β) (h1 : β < 1) (K : ℕ) :
    (∑ j ∈ range K, (1 - razao φ (1 - β) j)) ≤ (K : ℝ) * (β * (φ.length : ℝ)) := by
  have hr : (0 : ℝ) < 1 - β := by linarith
  calc (∑ j ∈ range K, (1 - razao φ (1 - β) j))
      ≤ ∑ _j ∈ range K, β * (φ.length : ℝ) := by
        refine Finset.sum_le_sum (fun j _ => ?_)
        exact (o_passo_tira_no_maximo_beta_vezes_a_energia φ β hb h1 j).trans
          (mul_le_mul_of_nonneg_left (a_energia_cabe_em_m φ (1 - β) hr j) hb)
    _ = (K : ℝ) * (β * (φ.length : ℝ)) := by simp

/-- O relógio do pareamento. -/
noncomputable def relogio (n : ℕ) (β : ℝ) : ℕ :=
  ⌈((n : ℝ) * Real.log 2 + Real.log (2 / β)) / β⌉₊

/-- ★ **O RELÓGIO LIGADO AO CUSTO.** -/
theorem o_relogio_ligado_ao_custo (φ : CNF n) (β : ℝ) (hb : 0 < β) (h1 : β < 1) :
    (SAT φ ↔ 1 - β < razao φ (1 - β) (corte φ β (relogio n β))) ∧
      (∑ j ∈ range (relogio n β), (1 - razao φ (1 - β) j)) ≤
        (φ.length : ℝ) * ((n : ℝ) * Real.log 2 + Real.log (2 / β) + β) := by
  set A : ℝ := (n : ℝ) * Real.log 2 + Real.log (2 / β) with hAdef
  have hA : 0 ≤ A := by
    have a : 0 ≤ (n : ℝ) * Real.log 2 := mul_nonneg (Nat.cast_nonneg n) (Real.log_pos (by norm_num)).le
    have b : 0 < Real.log (2 / β) := Real.log_pos ((one_lt_div hb).mpr (by linarith))
    linarith
  have hx : 0 ≤ A / β := div_nonneg hA hb.le
  refine ⟨(o_corte_no_prazo_linear n β hb h1 (relogio n β) (Nat.le_ceil _) φ).2, ?_⟩
  have hK : (relogio n β : ℝ) ≤ A / β + 1 := (Nat.ceil_lt_add_one hx).le
  have hm : (0 : ℝ) ≤ β * (φ.length : ℝ) := mul_nonneg hb.le (Nat.cast_nonneg _)
  have hc : A / β * β = A := div_mul_cancel₀ A hb.ne'
  calc (∑ j ∈ range (relogio n β), (1 - razao φ (1 - β) j))
      ≤ (relogio n β : ℝ) * (β * (φ.length : ℝ)) := o_custo_dentro_do_relogio φ β hb.le h1 _
    _ ≤ (A / β + 1) * (β * (φ.length : ℝ)) := mul_le_mul_of_nonneg_right hK hm
    _ = (A / β * β) * (φ.length : ℝ) + β * (φ.length : ℝ) := by ring
    _ = (φ.length : ℝ) * (A + β) := by rw [hc]; ring

end TGLExt.OPontoDeContradicaoComoOperador

#print axioms TGLExt.OPontoDeContradicaoComoOperador.nada_pode_ser_puro_desde_que_seja_mentira
#print axioms TGLExt.OPontoDeContradicaoComoOperador.o_reflexo_e_um_menos_duas_vezes_o_projetor
#print axioms TGLExt.OPontoDeContradicaoComoOperador.o_ato_reflexivo_volta_a_si
#print axioms TGLExt.OPontoDeContradicaoComoOperador.no_ponto_de_contradicao_o_reflexo_e_a_identidade
#print axioms TGLExt.OPontoDeContradicaoComoOperador.o_custo_dentro_do_relogio
#print axioms TGLExt.OPontoDeContradicaoComoOperador.o_relogio_ligado_ao_custo
