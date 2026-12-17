import TGLExt.OVacuoNaCunhaTransformada
import TGLExt.TipoIIIControles

set_option autoImplicit false
set_option linter.unusedVariables false
set_option maxHeartbeats 1600000

/-!
# O fluxo da cunha transformada é o fluxo de Tomita dela (candidato, 14/12/2026)

`CunhasCovariantes` declara na sua régua: o KMS da cunha transformada «não é a identificação
do fluxo com o grupo modular da cunha transformada». O kernel já tem essa identificação para
as cartas de observador (`K07.Horizon.TransportCenter.observer_vacuum_pair_tomita`), noutra
parametrização da família. Este módulo faz a fiação para as cunhas `g.region` de
`CunhasCovariantes`, com as peças seladas, sem matemática nova.

* `fluxo_conjugado_eq`: o fluxo de Fock conjugado por `Γ(g.unitary)` é `t ↦ fluxoDaCunha g (-t)`.
* `★ o_fluxo_da_cunha_e_o_de_tomita`: para todo `g`, o par (conjugação `Γ J Γ⁻¹`, fluxo
  `t ↦ fluxoDaCunha g (-t)`) é a realização analítica de Tomita, no predicado do kernel
  `PairTomitaAnalyticRealizationMeasured`, da álgebra da cunha `g.region physicalRightWedge`
  com o vácuo. Vem de `pair_tomita` (cunha padrão) por `measured_pair_transport`.
* `o_fluxo_da_cunha_nao_tem_escolha`: qualquer outra realização para a mesma álgebra e o mesmo
  vácuo tem esse mesmo fluxo e essa mesma conjugação. Em particular o fluxo depende só da
  álgebra da cunha e do vácuo, não do `g` que a descreve.

O que NÃO está aqui: que o fluxo seja o fluxo geométrico da região no espaço-tempo; a forma de
área (H3), Clausius, e as cunhas de direções nulas de um atlas curvo; solução global da lei de
campo. «Tomita» aqui é o predicado do kernel (grafo fechado, polar e resolvente), não uma
teoria modular geral de biblioteca. O sinal de `t` é o da convenção do kernel
(`fockFlow.U t = Γ(B0(-(2πt)))`). `β_TGL` não aparece. O gate não se move; sem sorry, sem axiom.
-/

namespace TGLExt.OFluxoDaCunhaEOModular

open TGLExt.ImportedSQ F1Fecho.MaxwellGlobal F1Fecho.MaxwellLocalization F1Fecho.OrbitalSpatial
open F1Fecho.OrbitalScreen F1Fecho.SpacetimeLorentz TGLExt.CunhasCovariantes

noncomputable section

/-- O fluxo de Fock conjugado pelo unitário de `g` é o fluxo da cunha, com o sinal do kernel. -/
theorem fluxo_conjugado_eq (g : PoincareEl) (t : ℝ) :
    (K07.Horizon.TransportCenter.conjugateFlow (F1Rede.BosonicFock.gamma g.unitary)
      F1Fecho.CanonicalFockRegular.fockFlow).U t = fluxoDaCunha g (-t) := by
  apply LinearIsometryEquiv.ext
  intro x
  have h : (2 * Real.pi * (-t)) = -(2 * Real.pi * t) := by ring
  unfold fluxoDaCunha
  rw [h]
  rfl

/-- ★ O fluxo da cunha transformada é o fluxo de Tomita dela, e a conjugação é `Γ J Γ⁻¹`. -/
theorem o_fluxo_da_cunha_e_o_de_tomita (g : PoincareEl) :
    ORDEM016.D6.PairTomitaAnalyticRealizationMeasured
      (F1Fecho.FieldWeyl.R (compactLocalized (g.region physicalRightWedge))).toStarSubalgebra
      F1Rede.BosonicFock.vacuum
      (((F1Rede.BosonicFock.gamma g.unitary).symm.trans F1Fecho.Antilinear.canonicalFockJ).trans
        (F1Rede.BosonicFock.gamma g.unitary))
      (fun t => fluxoDaCunha g (-t)) := by
  have hp := K07.Horizon.TransportCenter.measured_pair_transport
    (F1Fecho.FieldWeyl.R (compactLocalized physicalRightWedge))
    (F1Fecho.FieldWeyl.R (compactLocalized (g.region physicalRightWedge)))
    F1Rede.BosonicFock.vacuum (F1Rede.BosonicFock.gamma g.unitary)
    F1Fecho.Antilinear.canonicalFockJ F1Fecho.CanonicalFockRegular.fockFlow
    (fun x => F1Fecho.FieldWeyl.R_covariance g.unitary _ _
      (cunha_covariante g physicalRightWedge) x)
    F1Fecho.PhysicalFockNet.pair_tomita
  have hf : (K07.Horizon.TransportCenter.conjugateFlow (F1Rede.BosonicFock.gamma g.unitary)
      F1Fecho.CanonicalFockRegular.fockFlow).U = fun t => fluxoDaCunha g (-t) :=
    funext (fluxo_conjugado_eq g)
  rw [F1Rede.BosonicFock.gamma_vacuum, hf] at hp
  exact hp

/-- O fluxo e a conjugação da cunha não têm escolha: toda realização de Tomita da álgebra da
    cunha com o vácuo tem o fluxo `t ↦ fluxoDaCunha g (-t)` e a conjugação `Γ J Γ⁻¹`. -/
theorem o_fluxo_da_cunha_nao_tem_escolha (g : PoincareEl)
    (J' : F1Rede.BosonicFock.F ≃ₛₗᵢ[starRingEnd ℂ] F1Rede.BosonicFock.F)
    (f' : ℝ → F1Rede.BosonicFock.F ≃ₗᵢ[ℂ] F1Rede.BosonicFock.F)
    (h : ORDEM016.D6.PairTomitaAnalyticRealizationMeasured
      (F1Fecho.FieldWeyl.R (compactLocalized (g.region physicalRightWedge))).toStarSubalgebra
      F1Rede.BosonicFock.vacuum J' f') :
    f' = (fun t => fluxoDaCunha g (-t)) ∧
    J' = (((F1Rede.BosonicFock.gamma g.unitary).symm.trans F1Fecho.Antilinear.canonicalFockJ).trans
        (F1Rede.BosonicFock.gamma g.unitary)) :=
  Vinculo.Controles.o_fluxo_e_a_conjugacao_de_tomita_sao_unicos h
    (o_fluxo_da_cunha_e_o_de_tomita g)

/-- Dois elementos que descrevem a mesma álgebra de cunha dão o mesmo fluxo. -/
theorem o_fluxo_depende_so_da_algebra (g g' : PoincareEl)
    (hR : F1Fecho.FieldWeyl.R (compactLocalized (g.region physicalRightWedge)) =
      F1Fecho.FieldWeyl.R (compactLocalized (g'.region physicalRightWedge))) :
    (fun t => fluxoDaCunha g (-t)) = (fun t => fluxoDaCunha g' (-t)) := by
  have h' := o_fluxo_da_cunha_e_o_de_tomita g'
  rw [← hR] at h'
  exact (o_fluxo_da_cunha_nao_tem_escolha g _ _ h').1.symm

end

end TGLExt.OFluxoDaCunhaEOModular
