import Mathlib

/-!
# O vetor dominado mora na álgebra (14/12/2026)

Primeira pedra do teorema de Tomita em dimensão QUALQUER (sem traço, sem dimensão finita).
É o lema de Radon–Nikodym no comutante, na forma de vetor:

se `Ω` é cíclico para o comutante `M′` e um vetor `η` é dominado por `Ω` sobre `M′`
(`‖a′ η‖ ≤ C ‖a′ Ω‖` para todo `a′ ∈ M′`), então `η = x Ω` para um `x ∈ M`, com `‖x‖ ≤ C`.

* `extensao`: para uma subálgebra `N` de operadores limitados, `Ω` com `N Ω` denso e `η`
  dominado, existe `X` limitado com `X (a Ω) = a η`, `X Ω = η`, `‖X y‖ ≤ C ‖y‖`, e `X`
  comuta com todo elemento de `N`.
* `★ o_vetor_dominado_mora_na_algebra`: com `N = M′`, o operador `X` está em `M′′ = M`.

O que isto NÃO é: não é o teorema de Tomita (`J M J = M′` com `S` não limitado). É o passo
que, na prova clássica, devolve à álgebra um vetor produzido pelo resolvente do operador
modular. Não conta passos de máquina; `AFronteira` segue aberta.
-/

set_option autoImplicit false

namespace TGLExt.OVetorDominadoMoraNaAlgebra

universe u

variable {H : Type u} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

/-- `a ↦ a ξ`, da subálgebra `N` no espaço. -/
def noVetor (N : Subalgebra ℂ (H →L[ℂ] H)) (ξ : H) : N →ₗ[ℂ] H where
  toFun a := (a : H →L[ℂ] H) ξ
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

omit [CompleteSpace H] in
theorem noVetor_apply (N : Subalgebra ℂ (H →L[ℂ] H)) (ξ : H) (a : N) :
    noVetor N ξ a = (a : H →L[ℂ] H) ξ := rfl

/-- O operador `a Ω ↦ a η`, estendido ao espaço todo, comuta com `N`. -/
theorem extensao (N : Subalgebra ℂ (H →L[ℂ] H)) (Ω η : H)
    (hd : DenseRange (noVetor N Ω)) (C : ℝ)
    (hC : ∀ a : N, ‖(a : H →L[ℂ] H) η‖ ≤ C * ‖(a : H →L[ℂ] H) Ω‖) :
    ∃ X : H →L[ℂ] H,
      (∀ a : N, X ((a : H →L[ℂ] H) Ω) = (a : H →L[ℂ] H) η) ∧
      X Ω = η ∧
      (∀ y, ‖X y‖ ≤ C * ‖y‖) ∧
      (∀ b ∈ N, X * b = b * X) := by
  have hX : ∀ a : N, (noVetor N η).extendOfNorm (noVetor N Ω) ((a : H →L[ℂ] H) Ω) =
      (a : H →L[ℂ] H) η := fun a => LinearMap.extendOfNorm_eq hd ⟨C, hC⟩ a
  refine ⟨(noVetor N η).extendOfNorm (noVetor N Ω), hX, ?_,
    LinearMap.norm_extendOfNorm_apply_le hd C hC, ?_⟩
  · have h1 := hX 1
    simpa using h1
  · intro b hb
    have h := hd.equalizer
      (((noVetor N η).extendOfNorm (noVetor N Ω)) * b).continuous
      (b * ((noVetor N η).extendOfNorm (noVetor N Ω))).continuous
      (funext fun a => by
        show (noVetor N η).extendOfNorm (noVetor N Ω) (b ((a : H →L[ℂ] H) Ω)) =
          b ((noVetor N η).extendOfNorm (noVetor N Ω) ((a : H →L[ℂ] H) Ω))
        rw [hX a]
        exact hX ⟨b * (a : H →L[ℂ] H), N.mul_mem hb a.2⟩)
    exact ContinuousLinearMap.ext fun x => congrFun h x

/-- ★ Radon–Nikodym no comutante, na forma de vetor: o vetor dominado por `Ω` sobre `M′`
é `x Ω` com `x ∈ M`. -/
theorem o_vetor_dominado_mora_na_algebra (M : VonNeumannAlgebra H) (Ω η : H)
    (hd : DenseRange (noVetor M.commutant.toStarSubalgebra.toSubalgebra Ω)) (C : ℝ)
    (hC : ∀ a ∈ M.commutant, ‖a η‖ ≤ C * ‖a Ω‖) :
    ∃ x ∈ M, x Ω = η ∧ ∀ y, ‖x y‖ ≤ C * ‖y‖ := by
  obtain ⟨X, -, hΩ, hn, hcom⟩ := extensao M.commutant.toStarSubalgebra.toSubalgebra Ω η hd C
    (fun a => hC a a.2)
  refine ⟨X, ?_, hΩ, hn⟩
  rw [← VonNeumannAlgebra.commutant_commutant M, VonNeumannAlgebra.mem_commutant_iff]
  intro g hg
  exact (hcom g hg).symm

end TGLExt.OVetorDominadoMoraNaAlgebra
