import Mathlib.Analysis.InnerProductSpace.PiL2

/-!
# O psibit em H4 (candidato, 15/12/2026)

O artigo define `PsiBit(L) = (sign L, sign ∂L)` e diz «4 estados ortonormais, 2 bits». Aqui
isso fica em tipo: `H4` é o espaço de Hilbert complexo sobre o par de bits, de dimensão 4, e
os quatro pares são uma família ortonormal.

* `dim_H4`: `Module.finrank ℂ H4 = 4`.
* `★ os_quatro_estados_sao_ortonormais`: `Orthonormal ℂ ket`.
* `o_produto_dos_estados`: `⟪ket p, ket q⟫ = if p = q then 1 else 0`.
* `o_psibit_nao_confunde`: `ket` é injetora.

O que NÃO está aqui: a dinâmica (quem calcula os dois sinais), a base de Bell, o acoplamento
`betatgl`, nem ligação com os 4 estados do `interleaved_reader`. É a identificação dos 2 bits
com uma base ortonormal, e só. Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OPsibitEmH4

open scoped InnerProductSpace

/-- O espaço do par de bits. -/
abbrev H4 : Type := EuclideanSpace ℂ (Bool × Bool)

/-- O estado do par `(sign L, sign ∂L)`. -/
noncomputable def ket (p : Bool × Bool) : H4 := EuclideanSpace.single p (1 : ℂ)

theorem dim_H4 : Module.finrank ℂ H4 = 4 := by
  rw [finrank_euclideanSpace]
  rfl

/-- ★ Os quatro estados são ortonormais. -/
theorem os_quatro_estados_sao_ortonormais : Orthonormal ℂ ket :=
  EuclideanSpace.orthonormal_single

theorem o_produto_dos_estados (p q : Bool × Bool) :
    ⟪ket p, ket q⟫_ℂ = if p = q then (1 : ℂ) else 0 :=
  orthonormal_iff_ite.mp os_quatro_estados_sao_ortonormais p q

theorem o_psibit_nao_confunde : Function.Injective ket :=
  os_quatro_estados_sao_ortonormais.linearIndependent.injective

end TGLExt.OPsibitEmH4
