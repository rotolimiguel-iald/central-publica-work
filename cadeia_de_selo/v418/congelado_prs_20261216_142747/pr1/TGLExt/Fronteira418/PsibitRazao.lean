import TGLExt.Fronteira418.PsibitQuantizado
import TGLExt.Vao418.SharpPR

/-!
# A razão de duas leituras do psibit

A leitura absoluta de `PsibitQuantizado` conta soluções. Aqui a decisão usa
somente a razão entre dois feixes consecutivos e a margem ampliada `2*β/5`.
Nenhuma aproximação é produzida; ela permanece um dado explícito.
-/
set_option autoImplicit false
set_option maxHeartbeats 3000000
noncomputable section
namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.AFronteiraNaLinguaClassica
open TGLExt.Psibit TGLExt.PonteCookLevin
open TGLExt.AMargemEOAcoplamento
open Codex.LeituraBeta Codex.RelogioBeta
open Gap418

/-- A inscrição do feixe em um índice arbitrário do relógio β. -/
def envioTempo (c : TGLCoupling) (k : ℕ) {n : ℕ} (φ : CNF n) : fontePsibit.X :=
  decodeRho (normalizedSum c k φ) (1 : SignType)

theorem retorno_envioTempo_00 (c : TGLCoupling) (k : ℕ) {n : ℕ} (φ : CNF n) :
    (fontePsibit.e (envioTempo c k φ)) 0 0 =
      ((normalizedSum c k φ : ℝ) : ℂ) := by
  rw [retorno_psibit]
  simp [envioTempo, diagExpect, decodeRho]

/-- A razão entre os pesos retornados após `k+1` e `k` passos. -/
def razaoPsibit (c : TGLCoupling) (m : ℕ) {n : ℕ} (φ : CNF n) : ℝ :=
  ((fontePsibit.e (envioTempo c (clock m n + 1) φ)) 0 0).re /
    ((fontePsibit.e (envioTempo c (clock m n) φ)) 0 0).re

theorem razao_psibit_eq (c : TGLCoupling) (m : ℕ) {n : ℕ} (φ : CNF n) :
    razaoPsibit c m φ = razao φ (1-c.beta) (clock m n) := by
  unfold razaoPsibit
  rw [retorno_envioTempo_00, retorno_envioTempo_00, Complex.ofReal_re,
    Complex.ofReal_re]
  unfold razao feixe normalizedSum weightedSum
  have hN : (2 : ℝ)^n ≠ 0 := by positivity
  field_simp

theorem razao_psibit_decide (c : TGLCoupling) (m : ℕ)
    (hm : (1-c.beta)^m ≤ 1/2) {n : ℕ} (φ : CNF n) (z : ℝ)
    (err : |z-razaoPsibit c m φ| ≤ 2*c.beta/5) :
    SAT φ ↔ 1-3*c.beta/5 < z := by
  rw [razao_psibit_eq] at err
  apply pr_gain φ c.beta c.beta_pos c.beta_lt_one (clock m n) _ z err
  calc (2 : ℝ)^n*(1-c.beta)^(clock m n) ≤ ((1-c.beta)^m)^2 :=
        geometric_clock c.beta m n (by linarith [c.beta_lt_one]) hm
    _ ≤ 1/4 := by
      have hq : 0 < 1-c.beta := by linarith [c.beta_lt_one]
      have hp : 0 < (1-c.beta)^m := pow_pos hq _
      nlinarith

/-- A mesma razão decide a fórmula crua, após a tradução à CNF da fita. -/
def razaoPsibitFormula (c : TGLCoupling) (m : ℕ) (f : FormulaCrua) : ℝ :=
  razaoPsibit c m (paraCNF f)

theorem razao_psibit_formula_decide (c : TGLCoupling) (m : ℕ)
    (hm : (1-c.beta)^m ≤ 1/2) (f : FormulaCrua) (z : ℝ)
    (err : |z-razaoPsibitFormula c m f| ≤ 2*c.beta/5) :
    decideSAT f = true ↔ 1-3*c.beta/5 < z := by
  apply Iff.trans ?_ (razao_psibit_decide c m hm (paraCNF f) z
    (by simpa [razaoPsibitFormula] using err))
  simp only [decideSAT, decide_eq_true_eq]
  exact (TGLExt.ATetelestaiNaTM2.satisfazivel_iff_satcru f).trans (sat_cru_sse_sat f)

end Fronteira418

#print axioms Fronteira418.envioTempo
#print axioms Fronteira418.razaoPsibit
#print axioms Fronteira418.razao_psibit_eq
#print axioms Fronteira418.razao_psibit_decide
#print axioms Fronteira418.razaoPsibitFormula
#print axioms Fronteira418.razao_psibit_formula_decide
