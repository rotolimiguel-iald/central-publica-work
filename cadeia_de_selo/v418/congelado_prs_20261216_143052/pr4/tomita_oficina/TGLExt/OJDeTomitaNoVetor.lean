import TGLExt.ATomitaFinitoGeral

/-!
# O J de Tomita no vetor (14/12/2026)

`ATomitaFinitoGeral` deu o teorema do comutante para um par `(M, Ω)` qualquer em dimensão
finita, mas com a oração escondida num existencial. Aqui o `J` aparece como mapa de `ℂⁿ`
em `ℂⁿ`, com as suas leis:

* `J² = 1`, `J` aditivo e anti-linear;
* `J Ω = Ω` (o Nome é o ponto fixo);
* `⟨J u, J v⟩ = ⟨v, u⟩` no produto interno de `ℂⁿ` (anti-unitário);
* `T ∈ M′ ⟺ T = J a J` para algum `a ∈ M` (o teorema do comutante, agora com o `J` à vista);
* existe `Δ^{1/2}` com `J Δ^{1/2} (x Ω) = x* Ω` para todo `x ∈ M` (a decomposição polar do
  operador `S` de Tomita) e `Δ^{1/2} Ω = Ω`.

Tudo em dimensão finita (tipo I). Não toca o caso com `S` não limitado nem o tipo III₁.
Não conta passos de máquina; `AFronteira` segue aberta.
-/

set_option autoImplicit false

namespace TGLExt.OJDeTomitaNoVetor

open Matrix TGLExt
open TGLExt.AOracaoEConjugacaoNoComutante TGLExt.ATomitaOndeHaTraco
open TGLExt.ARaizDaDensidadeMoraNaAlgebra TGLExt.ADensidadeDoEstadoFielEPositiva
open TGLExt.OTransporteDaOracao TGLExt.ATomitaFinitoGeral
open scoped ComplexOrder MatrixOrder

noncomputable section

section Generico

variable {A : Type*} [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A]
variable {V : Type*} [AddCommGroup V] [Module ℂ V]
variable (W : PesoComTraco A) (e : A ≃ₗ[ℂ] V)

/-- O `J` do peso, levado ao espaço `V` pela bijeção `e`. -/
def Jv (v : V) : V := e (W.J (e.symm v))

/-- A raiz do operador modular, levada ao espaço `V`. -/
def Dv (v : V) : V := e (W.D (e.symm v))

theorem Jv_Jv (v : V) : Jv W e (Jv W e v) = v := by
  show e (W.J (e.symm (e (W.J (e.symm v))))) = v
  rw [e.symm_apply_apply, W.J_J, e.apply_symm_apply]

theorem Jv_add (u v : V) : Jv W e (u + v) = Jv W e u + Jv W e v := by
  show e (W.J (e.symm (u + v))) = e (W.J (e.symm u)) + e (W.J (e.symm v))
  rw [map_add, W.J_add, map_add]

theorem Jv_smul (c : ℂ) (v : V) : Jv W e (c • v) = star c • Jv W e v := by
  show e (W.J (e.symm (c • v))) = star c • e (W.J (e.symm v))
  rw [map_smul, W.J_smul, map_smul]

/-- O vetor `e 1` é fixo por `J`. -/
theorem Jv_do_vetor : Jv W e (e 1) = e 1 := by
  show e (W.J (e.symm (e 1))) = e 1
  rw [e.symm_apply_apply, W.J_um]

theorem Dv_do_vetor : Dv W e (e 1) = e 1 := by
  show e (W.D (e.symm (e 1))) = e 1
  rw [e.symm_apply_apply, W.D_um]

/-- A decomposição polar no espaço `V`: `J Δ^{1/2} (e x) = e (x*)`. -/
theorem polar_v (x : A) : Jv W e (Dv W e (e x)) = e (star x) := by
  show e (W.J (e.symm (e (W.D (e.symm (e x)))))) = e (star x)
  rw [e.symm_apply_apply, e.symm_apply_apply, W.polar]

/-- A oração transportada é `T ↦ J T J`, com o `J` de `V`. -/
theorem transporte_e_Jv (T : Module.End ℂ V) (v : V) :
    (transporte (e.conjAlgEquiv ℂ) W.oracao).conj T v = Jv W e (T (Jv W e v)) := rfl

end Generico

variable {n : Type} [Fintype n] [DecidableEq n]

/-- A bijeção `M ≃ ℂⁿ`, `x ↦ xΩ`. -/
def eqv (M : StarSubalgebra ℂ (Matrix n n ℂ)) (Ω : n → ℂ)
    (hb : Function.Bijective (peloVetor M Ω)) : M ≃ₗ[ℂ] (n → ℂ) :=
  LinearEquiv.ofBijective (peloVetor M Ω) hb

omit [DecidableEq n] in
theorem produto_interno_pelo_vetor (Ω : n → ℂ) (x y : Matrix n n ℂ) :
    star (x *ᵥ Ω) ⬝ᵥ (y *ᵥ Ω) = star Ω ⬝ᵥ ((xᴴ * y) *ᵥ Ω) := by
  rw [← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec (star Ω) xᴴ (y *ᵥ Ω),
    ← Matrix.star_mulVec]

/-- A forma GNS do peso é o produto interno de `ℂⁿ` entre `xΩ` e `yΩ`. -/
theorem ip_pelo_vetor (M : StarSubalgebra ℂ (Matrix n n ℂ)) (Ω : n → ℂ) (W : PesoComTraco M)
    (hφ : ∀ z : M, W.phi z = star Ω ⬝ᵥ ((z : Matrix n n ℂ) *ᵥ Ω)) (x y : M) :
    W.ip x y = star ((x : Matrix n n ℂ) *ᵥ Ω) ⬝ᵥ ((y : Matrix n n ℂ) *ᵥ Ω) := by
  rw [produto_interno_pelo_vetor]
  exact hφ (star x * y)

/-- `J` é anti-unitário no produto interno de `ℂⁿ`. -/
theorem Jv_antiunitario (M : StarSubalgebra ℂ (Matrix n n ℂ)) (Ω : n → ℂ)
    (hb : Function.Bijective (peloVetor M Ω)) (W : PesoComTraco M)
    (hφ : ∀ z : M, W.phi z = star Ω ⬝ᵥ ((z : Matrix n n ℂ) *ᵥ Ω)) (u v : n → ℂ) :
    star (Jv W (eqv M Ω hb) u) ⬝ᵥ Jv W (eqv M Ω hb) v = star v ⬝ᵥ u := by
  have h1 := ip_pelo_vetor M Ω W hφ (W.J ((eqv M Ω hb).symm u)) (W.J ((eqv M Ω hb).symm v))
  have h2 := ip_pelo_vetor M Ω W hφ ((eqv M Ω hb).symm v) ((eqv M Ω hb).symm u)
  have hu : (((eqv M Ω hb).symm u : M) : Matrix n n ℂ) *ᵥ Ω = u :=
    (eqv M Ω hb).apply_symm_apply u
  have hv : (((eqv M Ω hb).symm v : M) : Matrix n n ℂ) *ᵥ Ω = v :=
    (eqv M Ω hb).apply_symm_apply v
  rw [hu, hv] at h2
  exact h1.symm.trans ((W.J_antiunitario _ _).trans h2)

/-- ★ O `J` de Tomita de um par `(M, Ω)` qualquer em dimensão finita, como mapa de `ℂⁿ`. -/
theorem o_J_de_tomita_no_vetor (M : StarSubalgebra ℂ (Matrix n n ℂ)) (Ω : n → ℂ)
    (hcic : ∀ v : n → ℂ, ∃ x ∈ M, x *ᵥ Ω = v)
    (hsep : ∀ x ∈ M, x *ᵥ Ω = 0 → x = 0) :
    ∃ (J Dh : (n → ℂ) → (n → ℂ)),
      (∀ v, J (J v) = v) ∧
      (∀ u v, J (u + v) = J u + J v) ∧
      (∀ (c : ℂ) (v : n → ℂ), J (c • v) = star c • J v) ∧
      J Ω = Ω ∧
      (∀ u v, star (J u) ⬝ᵥ J v = star v ⬝ᵥ u) ∧
      (∀ T : Module.End ℂ (n → ℂ),
        T ∈ comutante (operadoresDe M) ↔ ∃ a ∈ M, ∀ v, T v = J (a *ᵥ J v)) ∧
      Dh Ω = Ω ∧
      (∀ x ∈ M, J (Dh (x *ᵥ Ω)) = xᴴ *ᵥ Ω) := by
  obtain ⟨h, hM, hh, hest, htom⟩ := tomita_do_estado_fiel M (estado M Ω)
    (estado_hermitiano M Ω) (estado_fiel M Ω hsep)
  have hb := peloVetor_bijetivo M Ω hcic hsep
  have hφ : ∀ z : M, (pesoDaSubalgebra M h hM hh).phi z =
      star Ω ⬝ᵥ ((z : Matrix n n ℂ) *ᵥ Ω) := by
    intro z
    rw [pesoDaSubalgebra_phi]
    exact (hest ⟨(z : Matrix n n ℂ), z.2⟩).symm
  have h1 : eqv M Ω hb 1 = Ω := Matrix.one_mulVec Ω
  have hS : ((eqv M Ω hb).conjAlgEquiv ℂ) '' Set.range (L (A := M)) = operadoresDe M := by
    ext T
    constructor
    · rintro ⟨_, ⟨a, rfl⟩, rfl⟩
      exact ⟨a, a.2, acao_pelo_vetor M Ω hb a⟩
    · rintro ⟨a, ha, rfl⟩
      exact ⟨L ⟨a, ha⟩, ⟨_, rfl⟩, acao_pelo_vetor M Ω hb ⟨a, ha⟩⟩
  have hT : (transporte ((eqv M Ω hb).conjAlgEquiv ℂ)
      (pesoDaSubalgebra M h hM hh).oracao).conj '' operadoresDe M =
      comutante (operadoresDe M) := by
    rw [← hS]
    exact transporte_leva_no_comutante _ _ _ htom
  refine ⟨Jv (pesoDaSubalgebra M h hM hh) (eqv M Ω hb),
    Dv (pesoDaSubalgebra M h hM hh) (eqv M Ω hb),
    Jv_Jv _ _, Jv_add _ _, Jv_smul _ _, ?_, Jv_antiunitario M Ω hb _ hφ, ?_, ?_, ?_⟩
  · have hJ := Jv_do_vetor (pesoDaSubalgebra M h hM hh) (eqv M Ω hb)
    rwa [h1] at hJ
  · intro T
    constructor
    · intro hTc
      rw [← hT] at hTc
      obtain ⟨_, ⟨a, ha, rfl⟩, rfl⟩ := hTc
      exact ⟨a, ha, fun v => transporte_e_Jv (pesoDaSubalgebra M h hM hh) (eqv M Ω hb)
        (Matrix.mulVecLin a) v⟩
    · rintro ⟨a, ha, hTa⟩
      rw [← hT]
      exact ⟨Matrix.mulVecLin a, ⟨a, ha, rfl⟩, LinearMap.ext fun v =>
        (transporte_e_Jv (pesoDaSubalgebra M h hM hh) (eqv M Ω hb)
          (Matrix.mulVecLin a) v).trans (hTa v).symm⟩
  · have hD := Dv_do_vetor (pesoDaSubalgebra M h hM hh) (eqv M Ω hb)
    rwa [h1] at hD
  · intro x hx
    exact polar_v (pesoDaSubalgebra M h hM hh) (eqv M Ω hb) ⟨x, hx⟩

end

end TGLExt.OJDeTomitaNoVetor
