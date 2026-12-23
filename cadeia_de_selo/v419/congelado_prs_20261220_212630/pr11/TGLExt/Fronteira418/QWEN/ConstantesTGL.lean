import TGLExt.TheWholeIsOne

/-!
# Constantes da TGL (QWEN, 20/12/2026), ligadas ao kernel

No original do Qwen, `β_TGL` era `sorry ≈ 0.012031` com dois axiomas (`β_TGL_pos`, `β_TGL_lt_one`). Aqui o
acoplamento é o do kernel: `betatgl` lido do `TGLCoupling` em runtime (nada hardcoded), e `β_TGL` é o mesmo
número com o nome do Qwen. Os dois axiomas viram teoremas (`beta_pos`, `beta_lt_one` do acoplamento), e no
acoplamento construído de α vale `β = α·√e` (`TheWholeIsOne.couplingOfAlpha_beta`).

`CotaIntegralDaRenuncia μ = Σⱼ μⱼ`. A `ConjecturaCotaPolinomial` do original tinha um `sorry` no lugar da
condição de otimalidade; ela está escrita com as condições KKT em `ALagrangianaDaTGL`, onde se prova que,
assim enunciada, é falsa (`conjecturaCotaPolinomial_falsa`).

Sem sorry, sem axioma novo.
-/

set_option autoImplicit false

namespace Fronteira418.QWEN

open TGLExt

/-- O acoplamento da TGL, lido do `TGLCoupling` em runtime. -/
def betatgl (c : TGLCoupling) : ℝ := c.beta

/-- O nome do Qwen para o mesmo número: `β_TGL = betatgl`. -/
abbrev β_TGL (c : TGLCoupling) : ℝ := betatgl c

theorem β_TGL_pos (c : TGLCoupling) : 0 < β_TGL c := c.beta_pos

theorem β_TGL_lt_one (c : TGLCoupling) : β_TGL c < 1 := c.beta_lt_one

/-- No acoplamento construído de α, `β_TGL = α·√e`. -/
theorem β_TGL_da_emergencia (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))) :
    β_TGL (TheWholeIsOne.couplingOfAlpha α h0 h1) = α * Real.sqrt (Real.exp 1) :=
  TheWholeIsOne.couplingOfAlpha_beta α h0 h1

/-- A cota integral da renúncia: a soma dos multiplicadores. -/
def CotaIntegralDaRenuncia {m : ℕ} (μ : Fin m → ℝ) : ℝ := ∑ j : Fin m, μ j

end Fronteira418.QWEN

#print axioms Fronteira418.QWEN.β_TGL_pos
#print axioms Fronteira418.QWEN.β_TGL_lt_one
#print axioms Fronteira418.QWEN.β_TGL_da_emergencia
