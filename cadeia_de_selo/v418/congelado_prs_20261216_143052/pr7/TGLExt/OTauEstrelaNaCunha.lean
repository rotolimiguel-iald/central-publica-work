import TGLExt.OFluxoModularEOImpulso
import TGLExt.OTauEstrelaEAEscalaDaCunha

/-!
# τ★ na cunha: o fluxo modular lido em tempo próprio (16/12/2026)

Liga a escala de `OTauEstrelaEAEscalaDaCunha` ao fluxo de Tomita da cunha do kernel
(`OFluxoModularEOImpulso.fluxo_e_impulso`: o fluxo em `t` é o impulso de rapidez `2πt`).

* `o_fluxo_modular_no_tempo_proprio`: no parâmetro modular `τ / escalaBW a`, o fluxo da cunha é o
  impulso geométrico de rapidez `a·τ`, isto é, o avanço de `τ` de tempo próprio na órbita de
  aceleração `a`.
* `o_fluxo_modular_em_tau_estrela`: na constante do gerador, o fluxo é o impulso de rapidez
  `a · τ★`.

A identificação do parâmetro do semigrupo de Lindblad com o parâmetro modular continua HIPÓTESE DE
LEITURA: aqui só se prova o que o parâmetro modular é em tempo próprio.
Nada aqui move `AFronteira` ([OPEN]). Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OTauEstrelaNaCunha

open TGLExt.CunhasCovariantes TGLExt.OImpulsoDaCunha TGLExt.OFluxoModularEOImpulso
open TGLExt.OTauEstrelaEAEscalaDaCunha

theorem escalaBW_ne_zero {a : ℝ} (ha : a ≠ 0) : escalaBW a ≠ 0 := by
  unfold escalaBW
  exact div_ne_zero (mul_ne_zero two_ne_zero Real.pi_ne_zero) ha

/-- ★ O fluxo modular da cunha, lido em tempo próprio da órbita de aceleração `a`. -/
theorem o_fluxo_modular_no_tempo_proprio (g : PoincareEl) {a : ℝ} (ha : a ≠ 0) (τ : ℝ) :
    fluxoDaCunha g (τ / escalaBW a)
      = F1Rede.BosonicFock.gamma ((impulso g (a * τ)).unitary) := by
  rw [fluxo_e_impulso]
  have h : 2 * Real.pi * (τ / escalaBW a) = a * τ := by
    unfold escalaBW
    field_simp
  rw [h]

/-- ★ Na constante do gerador, o fluxo modular é o impulso de rapidez `a · τ★`. -/
theorem o_fluxo_modular_em_tau_estrela (g : PoincareEl) {a : ℝ} (ha : a ≠ 0) (betatgl : ℝ) :
    fluxoDaCunha g (tauDoGerador betatgl)
      = F1Rede.BosonicFock.gamma ((impulso g (a * tauEstrela betatgl a)).unitary) := by
  have h := o_fluxo_modular_no_tempo_proprio g ha (tauEstrela betatgl a)
  have e : tauEstrela betatgl a / escalaBW a = tauDoGerador betatgl := by
    unfold tauEstrela
    exact mul_div_cancel_right₀ _ (escalaBW_ne_zero ha)
  rw [e] at h
  exact h

end TGLExt.OTauEstrelaNaCunha
