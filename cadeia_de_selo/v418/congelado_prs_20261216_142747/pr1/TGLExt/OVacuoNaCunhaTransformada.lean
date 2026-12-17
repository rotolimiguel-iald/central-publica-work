import TGLExt.CunhasCovariantes

set_option autoImplicit false
set_option linter.unusedVariables false
set_option maxHeartbeats 1600000

/-!
# O vácuo é cíclico e separante em toda cunha transformada (candidato, 14/12/2026)

`CunhasCovariantes` prova que o vácuo é KMS (β = 1) para o fluxo da cunha transformada e
declara, na sua régua, o que falta para identificar esse fluxo com o grupo modular: «exigiria
o vácuo cíclico e separante para a álgebra transformada, que decorre por conjugação mas não é
enunciado aqui». Este módulo enuncia e prova essa peça.

* `ciclico_por_conjugacao`, `separante_por_conjugacao`: se `Γ` é unitário, fixa `Ω` e leva a
  álgebra `M` em `M'`, então `Ω` cíclico (separante) para `M` é cíclico (separante) para `M'`.
* `vacuo_ciclico_na_cunha_transformada`, `vacuo_separante_na_cunha_transformada`: para todo
  elemento de Poincaré `g` (Lorentz gerado e translação), o vácuo de Fock é cíclico e
  separante para a álgebra de Weyl da cunha `g.region physicalRightWedge`.
* `★ as_tres_pernas_em_toda_cunha`: em toda cunha da família, o vácuo é cíclico, separante e
  KMS a β = 1 para o fluxo da cunha.

O que NÃO está aqui: a identificação do fluxo com o grupo modular da cunha transformada (com
estas três pernas ela é o teorema de unicidade de Takesaki [KNOWN], não aplicado aqui); que o
fluxo seja o fluxo geométrico da região; a forma de área (H3), Clausius, e cunhas de direções
nulas de um atlas curvo. A família é a do grupo gerado `generatedLorentz` com translações. O
`β` do KMS é a temperatura inversa; `β_TGL` não aparece. O gate não se move; sem sorry, sem axiom.
-/

namespace TGLExt.OVacuoNaCunhaTransformada

open TGLExt.ImportedSQ F1Fecho.MaxwellGlobal F1Fecho.MaxwellLocalization F1Fecho.OrbitalSpatial
open F1Fecho.OrbitalScreen F1Fecho.SpacetimeLorentz TGLExt.CunhasCovariantes

noncomputable section

section Geral

variable {F : Type} [NormedAddCommGroup F] [InnerProductSpace ℂ F] [CompleteSpace F]

theorem symm_fixa (Γ : F ≃ₗᵢ[ℂ] F) (Ω : F) (hΩ : Γ Ω = Ω) : Γ.symm Ω = Ω := by
  have h : Γ.symm (Γ Ω) = Ω := Γ.symm_apply_apply Ω
  rwa [hΩ] at h

/-- A ciclicidade se transporta por conjugação unitária que fixa o vetor. -/
theorem ciclico_por_conjugacao {M M' : VonNeumannAlgebra F} (Ω : F) (Γ : F ≃ₗᵢ[ℂ] F)
    (hΩ : Γ Ω = Ω) (hM : ∀ x : F →L[ℂ] F, x ∈ M ↔ Γ.conjStarAlgEquiv x ∈ M')
    (hc : Dense ((Submodule.span ℂ
      ((fun A : F →L[ℂ] F => A Ω) '' (M : Set (F →L[ℂ] F))) : Submodule ℂ F) : Set F)) :
    Dense ((Submodule.span ℂ
      ((fun A : F →L[ℂ] F => A Ω) '' (M' : Set (F →L[ℂ] F))) : Submodule ℂ F) : Set F) := by
  have hsym := symm_fixa Γ Ω hΩ
  have hle : Submodule.span ℂ ((fun A : F →L[ℂ] F => A Ω) '' (M : Set (F →L[ℂ] F))) ≤
      (Submodule.span ℂ ((fun A : F →L[ℂ] F => A Ω) '' (M' : Set (F →L[ℂ] F)))).comap
        (Γ.toLinearEquiv : F →ₗ[ℂ] F) := by
    apply Submodule.span_le.mpr
    rintro _ ⟨A, hA, rfl⟩
    show Γ (A Ω) ∈ Submodule.span ℂ ((fun A : F →L[ℂ] F => A Ω) '' (M' : Set (F →L[ℂ] F)))
    apply Submodule.subset_span
    refine ⟨Γ.conjStarAlgEquiv A, (hM A).mp hA, ?_⟩
    show (Γ.conjStarAlgEquiv A) Ω = Γ (A Ω)
    rw [LinearIsometryEquiv.conjStarAlgEquiv_apply_apply, hsym]
  have hsub : (⇑Γ) '' ((Submodule.span ℂ
      ((fun A : F →L[ℂ] F => A Ω) '' (M : Set (F →L[ℂ] F))) : Submodule ℂ F) : Set F) ⊆
      ((Submodule.span ℂ
      ((fun A : F →L[ℂ] F => A Ω) '' (M' : Set (F →L[ℂ] F))) : Submodule ℂ F) : Set F) := by
    rintro _ ⟨x, hx, rfl⟩
    exact hle hx
  exact (Γ.surjective.denseRange.dense_image Γ.continuous hc).mono hsub

/-- A propriedade de separar se transporta por conjugação unitária que fixa o vetor. -/
theorem separante_por_conjugacao {M M' : VonNeumannAlgebra F} (Ω : F) (Γ : F ≃ₗᵢ[ℂ] F)
    (hΩ : Γ Ω = Ω) (hM : ∀ x : F →L[ℂ] F, x ∈ M ↔ Γ.conjStarAlgEquiv x ∈ M')
    (hs : ∀ A : F →L[ℂ] F, A ∈ M → A Ω = 0 → A = 0) :
    ∀ B : F →L[ℂ] F, B ∈ M' → B Ω = 0 → B = 0 := by
  intro B hB h0
  have hvolta : Γ.conjStarAlgEquiv (Γ.symm.conjStarAlgEquiv B) = B := by
    ext y
    simp
  have hdesc : Γ.symm.conjStarAlgEquiv B ∈ M := by
    rw [hM, hvolta]
    exact hB
  have hz : (Γ.symm.conjStarAlgEquiv B) Ω = 0 := by
    rw [LinearIsometryEquiv.conjStarAlgEquiv_apply_apply, LinearIsometryEquiv.symm_symm, hΩ, h0,
      map_zero]
  have hA := hs _ hdesc hz
  rw [← hvolta, hA, map_zero]

end Geral

/-- O vácuo é cíclico para a álgebra de toda cunha transformada. -/
theorem vacuo_ciclico_na_cunha_transformada (g : PoincareEl) :
    Dense ((Submodule.span ℂ
      ((fun A : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F => A F1Rede.BosonicFock.vacuum) ''
        (F1Fecho.FieldWeyl.R (compactLocalized (g.region physicalRightWedge)) :
          Set (F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F))) :
        Submodule ℂ F1Rede.BosonicFock.F) : Set F1Rede.BosonicFock.F) :=
  ciclico_por_conjugacao (M := F1Fecho.FieldWeyl.R (compactLocalized physicalRightWedge))
    F1Rede.BosonicFock.vacuum (F1Rede.BosonicFock.gamma g.unitary)
    (F1Rede.BosonicFock.gamma_vacuum g.unitary)
    (fun x => F1Fecho.FieldWeyl.R_covariance g.unitary _ _
      (cunha_covariante g physicalRightWedge) x)
    F1Fecho.PhysicalFockNet.vacuum_cyclic

/-- O vácuo é separante para a álgebra de toda cunha transformada. -/
theorem vacuo_separante_na_cunha_transformada (g : PoincareEl) :
    ∀ B : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F,
      B ∈ F1Fecho.FieldWeyl.R (compactLocalized (g.region physicalRightWedge)) →
        B F1Rede.BosonicFock.vacuum = 0 → B = 0 :=
  separante_por_conjugacao (M := F1Fecho.FieldWeyl.R (compactLocalized physicalRightWedge))
    F1Rede.BosonicFock.vacuum (F1Rede.BosonicFock.gamma g.unitary)
    (F1Rede.BosonicFock.gamma_vacuum g.unitary)
    (fun x => F1Fecho.FieldWeyl.R_covariance g.unitary _ _
      (cunha_covariante g physicalRightWedge) x)
    F1Fecho.PhysicalFockNet.vacuum_separating

/-- ★ As três pernas em toda cunha da família: cíclico, separante e KMS a β = 1. -/
theorem as_tres_pernas_em_toda_cunha (g : PoincareEl) :
    Dense ((Submodule.span ℂ
      ((fun A : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F => A F1Rede.BosonicFock.vacuum) ''
        (F1Fecho.FieldWeyl.R (compactLocalized (g.region physicalRightWedge)) :
          Set (F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F))) :
        Submodule ℂ F1Rede.BosonicFock.F) : Set F1Rede.BosonicFock.F) ∧
    (∀ B : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F,
      B ∈ F1Fecho.FieldWeyl.R (compactLocalized (g.region physicalRightWedge)) →
        B F1Rede.BosonicFock.vacuum = 0 → B = 0) ∧
    KMSBody (F1Fecho.FieldWeyl.R (compactLocalized (g.region physicalRightWedge)))
      F1Rede.BosonicFock.vacuum (fluxoDaCunha g) 1 :=
  ⟨vacuo_ciclico_na_cunha_transformada g, vacuo_separante_na_cunha_transformada g,
    kms_da_cunha_transformada g⟩

end

end TGLExt.OVacuoNaCunhaTransformada
