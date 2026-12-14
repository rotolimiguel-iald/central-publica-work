import TGLExt.ADensidadeDoEstadoFielEPositiva
import TGLExt.OTransporteDaOracao

/-!
# Tomita finito geral (13/12/2026)

O teorema do comutante de Tomita para um par `(M, Ω)` QUALQUER em dimensão finita: `M` é
uma subálgebra-* de `Mₙ(ℂ)` agindo em `ℂⁿ`, e `Ω ∈ ℂⁿ` é cíclico (`MΩ = ℂⁿ`) e separador
(`xΩ = 0` com `x ∈ M` implica `x = 0`). Não se supõe fator, nem densidade, nem traço dado.

Caminho: `x ↦ xΩ` é uma bijeção linear `M ≃ ℂⁿ` que troca a multiplicação à esquerda em
`M` pela ação de `M` em `ℂⁿ` (`acao_pelo_vetor`). O estado `φ(x) = ⟨Ω, xΩ⟩` é hermitiano
(`estado_hermitiano`) e fiel (`estado_fiel`), então `tomita_do_estado_fiel` dá a oração
na forma GNS, e `OTransporteDaOracao` a leva para `ℂⁿ`.

* `★ tomita_finito_geral`: existe uma oração `o` em `End(ℂⁿ)` (involução multiplicativa,
  aditiva e anti-linear) com `o.conj '' M = M′`, onde `M` é visto como conjunto de
  operadores em `ℂⁿ` e `M′` é o seu comutante em `End(ℂⁿ)`.

O que NÃO está aqui: a oração é dada no nível dos operadores (`T ↦ J T J`); a conjugação
`J` como mapa antiunitário de `ℂⁿ` com `JΩ = Ω`, e o fluxo `Δ^{it}` nesse `ℂⁿ`, não estão
enunciados. Em dimensão finita toda álgebra de von Neumann é tipo I; isto não alcança o
tipo III₁ nem o teorema geral com `S` não limitado. `AFronteira` segue `[OPEN]`.
-/

set_option autoImplicit false

namespace TGLExt.ATomitaFinitoGeral

open Matrix TGLExt
open TGLExt.AOracaoEConjugacaoNoComutante TGLExt.ATomitaOndeHaTraco
open TGLExt.ARaizDaDensidadeMoraNaAlgebra TGLExt.ADensidadeDoEstadoFielEPositiva
open TGLExt.OTransporteDaOracao
open scoped ComplexOrder MatrixOrder

noncomputable section

variable {n : Type} [Fintype n] [DecidableEq n]

/-- `M` visto como conjunto de operadores em `ℂⁿ`. -/
def operadoresDe (M : StarSubalgebra ℂ (Matrix n n ℂ)) : Set (Module.End ℂ (n → ℂ)) :=
  {T | ∃ a ∈ M, T = Matrix.mulVecLin a}

/-- `x ↦ xΩ`, de `M` em `ℂⁿ`. -/
def peloVetor (M : StarSubalgebra ℂ (Matrix n n ℂ)) (Ω : n → ℂ) : M →ₗ[ℂ] (n → ℂ) where
  toFun x := (x : Matrix n n ℂ) *ᵥ Ω
  map_add' x y := Matrix.add_mulVec (x : Matrix n n ℂ) (y : Matrix n n ℂ) Ω
  map_smul' c x := Matrix.smul_mulVec c (x : Matrix n n ℂ) Ω

theorem peloVetor_bijetivo (M : StarSubalgebra ℂ (Matrix n n ℂ)) (Ω : n → ℂ)
    (hcic : ∀ v : n → ℂ, ∃ x ∈ M, x *ᵥ Ω = v)
    (hsep : ∀ x ∈ M, x *ᵥ Ω = 0 → x = 0) : Function.Bijective (peloVetor M Ω) := by
  constructor
  · rw [injective_iff_map_eq_zero]
    intro x hx
    exact Subtype.ext (hsep _ x.2 hx)
  · intro v
    obtain ⟨x, hx, hv⟩ := hcic v
    exact ⟨⟨x, hx⟩, hv⟩

/-- A bijeção `M ≃ ℂⁿ` troca a multiplicação à esquerda pela ação no vetor. -/
theorem acao_pelo_vetor (M : StarSubalgebra ℂ (Matrix n n ℂ)) (Ω : n → ℂ)
    (hb : Function.Bijective (peloVetor M Ω)) (a : M) :
    (LinearEquiv.ofBijective (peloVetor M Ω) hb).conjAlgEquiv ℂ (L a) =
      Matrix.mulVecLin (a : Matrix n n ℂ) := by
  refine LinearMap.ext fun v => ?_
  have h1 : ((LinearEquiv.ofBijective (peloVetor M Ω) hb).conjAlgEquiv ℂ (L a)) v =
      ((a : Matrix n n ℂ) *
        (((LinearEquiv.ofBijective (peloVetor M Ω) hb).symm v : M) : Matrix n n ℂ)) *ᵥ Ω := rfl
  have h2 : (((LinearEquiv.ofBijective (peloVetor M Ω) hb).symm v : M) : Matrix n n ℂ) *ᵥ Ω
      = v := (LinearEquiv.ofBijective (peloVetor M Ω) hb).apply_symm_apply v
  rw [h1, ← Matrix.mulVec_mulVec, h2, Matrix.mulVecLin_apply]

/-- O estado `φ(x) = ⟨Ω, xΩ⟩` em `M`. -/
def estado (M : StarSubalgebra ℂ (Matrix n n ℂ)) (Ω : n → ℂ) :
    Module.Dual ℂ (Subalgebra.toSubmodule M.toSubalgebra) where
  toFun x := star Ω ⬝ᵥ ((x : Matrix n n ℂ) *ᵥ Ω)
  map_add' x y := by
    show star Ω ⬝ᵥ (((x : Matrix n n ℂ) + (y : Matrix n n ℂ)) *ᵥ Ω) = _
    rw [Matrix.add_mulVec, dotProduct_add]
  map_smul' c x := by
    show star Ω ⬝ᵥ ((c • (x : Matrix n n ℂ)) *ᵥ Ω) = _
    rw [Matrix.smul_mulVec, dotProduct_smul]
    rfl

theorem estado_apply (M : StarSubalgebra ℂ (Matrix n n ℂ)) (Ω : n → ℂ)
    (x : Subalgebra.toSubmodule M.toSubalgebra) :
    estado M Ω x = star Ω ⬝ᵥ ((x : Matrix n n ℂ) *ᵥ Ω) := rfl

/-- O estado é hermitiano. -/
theorem estado_hermitiano (M : StarSubalgebra ℂ (Matrix n n ℂ)) (Ω : n → ℂ)
    (x : Subalgebra.toSubmodule M.toSubalgebra) :
    estado M Ω ⟨(x : Matrix n n ℂ)ᴴ, star_mem (s := M) x.2⟩ = star (estado M Ω x) := by
  show star Ω ⬝ᵥ ((x : Matrix n n ℂ)ᴴ *ᵥ Ω) = star (star Ω ⬝ᵥ ((x : Matrix n n ℂ) *ᵥ Ω))
  rw [Matrix.star_dotProduct (v := Ω) (w := (x : Matrix n n ℂ)ᴴ *ᵥ Ω), Matrix.star_mulVec,
    Matrix.conjTranspose_conjTranspose, ← Matrix.dotProduct_mulVec]

/-- O estado é fiel, porque `Ω` é separador. -/
theorem estado_fiel (M : StarSubalgebra ℂ (Matrix n n ℂ)) (Ω : n → ℂ)
    (hsep : ∀ x ∈ M, x *ᵥ Ω = 0 → x = 0)
    (x : Subalgebra.toSubmodule M.toSubalgebra) (hne : x ≠ 0) :
    0 < (estado M Ω ⟨(x : Matrix n n ℂ)ᴴ * (x : Matrix n n ℂ),
      M.mul_mem (star_mem (s := M) x.2) x.2⟩).re := by
  have hv : (x : Matrix n n ℂ) *ᵥ Ω ≠ 0 := fun h0 => hne (Subtype.ext (hsep _ x.2 h0))
  have hp : 0 < star ((x : Matrix n n ℂ) *ᵥ Ω) ⬝ᵥ ((x : Matrix n n ℂ) *ᵥ Ω) :=
    Matrix.dotProduct_star_self_pos_iff.mpr hv
  have e : star Ω ⬝ᵥ (((x : Matrix n n ℂ)ᴴ * (x : Matrix n n ℂ)) *ᵥ Ω) =
      star ((x : Matrix n n ℂ) *ᵥ Ω) ⬝ᵥ ((x : Matrix n n ℂ) *ᵥ Ω) := by
    rw [← Matrix.mulVec_mulVec,
      Matrix.dotProduct_mulVec (star Ω) ((x : Matrix n n ℂ)ᴴ) ((x : Matrix n n ℂ) *ᵥ Ω),
      ← Matrix.star_mulVec]
  show 0 < (star Ω ⬝ᵥ (((x : Matrix n n ℂ)ᴴ * (x : Matrix n n ℂ)) *ᵥ Ω)).re
  rw [e]
  exact (Complex.lt_def.mp hp).1

/-- ★ Tomita para um par `(M, Ω)` qualquer em dimensão finita: `J M J = M′` em `End(ℂⁿ)`. -/
theorem tomita_finito_geral (M : StarSubalgebra ℂ (Matrix n n ℂ)) (Ω : n → ℂ)
    (hcic : ∀ v : n → ℂ, ∃ x ∈ M, x *ᵥ Ω = v)
    (hsep : ∀ x ∈ M, x *ᵥ Ω = 0 → x = 0) :
    ∃ o : Oracao (Module.End ℂ (n → ℂ)),
      o.conj '' operadoresDe M = comutante (operadoresDe M) := by
  obtain ⟨h, hM, hh, -, htom⟩ := tomita_do_estado_fiel M (estado M Ω)
    (estado_hermitiano M Ω) (estado_fiel M Ω hsep)
  have hb := peloVetor_bijetivo M Ω hcic hsep
  have hS : ((LinearEquiv.ofBijective (peloVetor M Ω) hb).conjAlgEquiv ℂ) ''
      Set.range (L (A := M)) = operadoresDe M := by
    ext T
    constructor
    · rintro ⟨_, ⟨a, rfl⟩, rfl⟩
      exact ⟨a, a.2, acao_pelo_vetor M Ω hb a⟩
    · rintro ⟨a, ha, rfl⟩
      exact ⟨L ⟨a, ha⟩, ⟨_, rfl⟩, acao_pelo_vetor M Ω hb ⟨a, ha⟩⟩
  refine ⟨transporte ((LinearEquiv.ofBijective (peloVetor M Ω) hb).conjAlgEquiv ℂ)
    (pesoDaSubalgebra M h hM hh).oracao, ?_⟩
  rw [← hS]
  exact transporte_leva_no_comutante _ _ _ htom

end

end TGLExt.ATomitaFinitoGeral
