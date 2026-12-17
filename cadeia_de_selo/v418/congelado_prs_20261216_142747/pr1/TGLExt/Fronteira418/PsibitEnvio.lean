import TGLExt.Fronteira418.PsibitFonte
import TGLExt.PonteCookLevin
import TGLExt.ATetelestaiNaTM2

/-!
# O envio da fórmula ao psibit pelo relógio β

O peso inscrito é `normalizedSum c (clock m n) φ`; `decodeRho` o leva à
matriz 2×2 da fonte. O retorno `diagExpect` preserva a coordenada do peso.
No relógio suficiente, o limiar normalizado `1 / 2^n` decide SAT.

[REAL] Correção semântica. [OPEN] A soma normalizada ainda percorre o cubo e
é `noncomputable`; este arquivo não produz sua implementação nem o salto TM2.
-/
set_option autoImplicit false
set_option maxHeartbeats 2500000
noncomputable section
namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.AFronteiraNaLinguaClassica
open TGLExt.Psibit TGLExt.PonteCookLevin TGLExt.ATetelestaiNaTM2
open Codex.LeituraBeta Codex.RelogioBeta Codex.QuantizacaoBeta

/-- A inscrição de uma CNF na fonte do psibit pelo peso do feixe β. -/
def envio (c : TGLCoupling) (m : ℕ) {n : ℕ} (φ : CNF n) : fontePsibit.X :=
  decodeRho (normalizedSum c (clock m n) φ) (1 : SignType)

/-- O envio da fórmula crua, usando a CNF dos Nomes da fita. -/
def envioFormula (c : TGLCoupling) (m : ℕ) (f : FormulaCrua) : fontePsibit.X :=
  envio c m (paraCNF f)

theorem envio_peso_admissivel (c : TGLCoupling) (m : ℕ) {n : ℕ} (φ : CNF n) :
    0 ≤ normalizedSum c (clock m n) φ ∧ normalizedSum c (clock m n) φ ≤ 1 :=
  ⟨normalizedSum_nonneg c _ φ, normalizedSum_le_one c _ φ⟩

theorem retorno_envio_00 (c : TGLCoupling) (m : ℕ) {n : ℕ} (φ : CNF n) :
    (fontePsibit.e (envio c m φ)) 0 0 =
      ((normalizedSum c (clock m n) φ : ℝ) : ℂ) := by
  rw [retorno_psibit]
  simp [envio, diagExpect, decodeRho]

theorem leitura_exata_decide_SAT (c : TGLCoupling) (m : ℕ)
    (hm : Real.log 2 / c.beta < (m : ℝ)) {n : ℕ} (φ : CNF n) :
    SAT φ ↔ 1 / (2 : ℝ)^n ≤ ((fontePsibit.e (envio c m φ)) 0 0).re := by
  rw [retorno_envio_00, Complex.ofReal_re, normalizedSum,
    div_le_div_iff_of_pos_right (by positivity : (0 : ℝ) < (2 : ℝ)^n)]
  simpa [weightedSum] using (one_clock_all_formulas c m hm n φ)

theorem leitura_exata_decide_formula (c : TGLCoupling) (m : ℕ)
    (hm : Real.log 2 / c.beta < (m : ℝ)) (f : FormulaCrua) :
    decideSAT f = true ↔
      1 / (2 : ℝ)^(nomesDaFita f) ≤
        ((fontePsibit.e (envioFormula c m f)) 0 0).re := by
  unfold envioFormula
  rw [← leitura_exata_decide_SAT c m hm (paraCNF f)]
  simp only [decideSAT, decide_eq_true_eq]
  exact (satisfazivel_iff_satcru f).trans (sat_cru_sse_sat f)

end Fronteira418

#print axioms Fronteira418.envio
#print axioms Fronteira418.envioFormula
#print axioms Fronteira418.envio_peso_admissivel
#print axioms Fronteira418.retorno_envio_00
#print axioms Fronteira418.leitura_exata_decide_SAT
#print axioms Fronteira418.leitura_exata_decide_formula
