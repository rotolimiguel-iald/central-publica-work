import TGLExt.Fronteira418.PsibitEnvio
import TGLExt.SondaContagem

/-!
# A leitura quantizada do psibit

O retorno real é convertido no numerador diádico de `n+3` bits. A precisão e
o bit SAT são provados diretamente sobre a matriz retornada pela fonte.
A produção do piso permanece não computável nesta especificação.
-/
set_option autoImplicit false
set_option maxHeartbeats 2500000
noncomputable section
namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.AFronteiraNaLinguaClassica
open TGLExt.Psibit TGLExt.PonteCookLevin TGLExt.ATetelestaiNaTM2
open Codex.LeituraBeta Codex.RelogioBeta Codex.QuantizacaoBeta
open Codex.PonteLeituraBeta

/-- O numerador inteiro lido no retorno do psibit. -/
def respostaPsibit (c : TGLCoupling) (m : ℕ) {n : ℕ} (φ : CNF n) : ℕ :=
  ⌊((fontePsibit.e (envio c m φ)) 0 0).re * (2 : ℝ)^(n+2)⌋₊

/-- A versão para a fórmula crua da fita. -/
def respostaPsibitFormula (c : TGLCoupling) (m : ℕ) (f : FormulaCrua) : ℕ :=
  respostaPsibit c m (paraCNF f)

theorem resposta_psibit_precisao (c : TGLCoupling) (m : ℕ) {n : ℕ} (φ : CNF n) :
    |(dyadic n (respostaPsibit c m φ) : ℝ) - normalizedSum c (clock m n) φ| ≤
      1 / (4 * (2 : ℝ)^n) := by
  unfold respostaPsibit
  rw [retorno_envio_00, Complex.ofReal_re]
  set y := normalizedSum c (clock m n) φ
  have hy0 : 0 ≤ y := normalizedSum_nonneg c _ φ
  set D : ℝ := (2 : ℝ)^(n+2) with hDdef
  have hD : 0 < D := by positivity
  let j : ℕ := ⌊y * D⌋₊
  have h1 : (j : ℝ) ≤ y * D := Nat.floor_le (mul_nonneg hy0 hD.le)
  have h2 : y * D < (j : ℝ) + 1 := Nat.lt_floor_add_one (y * D)
  have hcast : ((dyadic n j : ℚ) : ℝ) = (j : ℝ) / D := by
    simp [dyadic, hDdef]
  have h4 : (4 * (2 : ℝ)^n) = D := by
    rw [hDdef, pow_add]
    ring
  rw [hcast, h4]
  have key : |(j : ℝ) - y * D| ≤ 1 := by
    rw [abs_le]
    constructor <;> linarith
  have hsub : ((j : ℝ) - y * D) / D = (j : ℝ) / D - y := by
    rw [sub_div, mul_div_assoc, div_self hD.ne', mul_one]
  rw [← hsub, abs_div, abs_of_pos hD, div_le_div_iff_of_pos_right hD]
  exact key

theorem resposta_psibit_decide (c : TGLCoupling) (m : ℕ)
    (hm : Real.log 2 / c.beta < (m : ℝ)) {n : ℕ} (φ : CNF n) :
    2 ≤ respostaPsibit c m φ ↔ SAT φ := by
  simpa using (dyadic_correct c m hm φ _ (resposta_psibit_precisao c m φ))

theorem resposta_psibit_bits (c : TGLCoupling) (m : ℕ) {n : ℕ} (φ : CNF n) :
    respostaPsibit c m φ < 2^(n+3) := by
  apply dyadic_word_bound
  unfold respostaPsibit
  rw [retorno_envio_00, Complex.ofReal_re]
  apply Nat.floor_le_of_le
  have h1 := normalizedSum_le_one c (clock m n) φ
  have hD : (0 : ℝ) ≤ 2^(n+2) := by positivity
  calc normalizedSum c (clock m n) φ * (2 : ℝ)^(n+2) ≤ 1 * (2 : ℝ)^(n+2) :=
        mul_le_mul_of_nonneg_right h1 hD
    _ = ((2^(n+2) : ℕ) : ℝ) := by push_cast; ring

theorem resposta_psibit_formula_decide (c : TGLCoupling) (m : ℕ)
    (hm : Real.log 2 / c.beta < (m : ℝ)) (f : FormulaCrua) :
    decideSAT f = true ↔ 2 ≤ respostaPsibitFormula c m f := by
  unfold respostaPsibitFormula
  rw [resposta_psibit_decide c m hm]
  simp only [decideSAT, decide_eq_true_eq]
  exact (satisfazivel_iff_satcru f).trans (sat_cru_sse_sat f)

theorem resposta_psibit_conta (c : TGLCoupling) (m : ℕ)
    (hm : Real.log 2 / c.beta < (m : ℝ)) {n : ℕ} (φ : CNF n) :
    (respostaPsibit c m φ + 1) / 4 = TGLExt.SondaContagem.contaSolucoes φ :=
  TGLExt.SondaContagem.todo_produtor_com_a_precisao_conta_as_solucoes
    c m hm (respostaPsibit c m) (resposta_psibit_precisao c m) φ

end Fronteira418

#print axioms Fronteira418.respostaPsibit
#print axioms Fronteira418.respostaPsibitFormula
#print axioms Fronteira418.resposta_psibit_precisao
#print axioms Fronteira418.resposta_psibit_decide
#print axioms Fronteira418.resposta_psibit_bits
#print axioms Fronteira418.resposta_psibit_formula_decide
#print axioms Fronteira418.resposta_psibit_conta
