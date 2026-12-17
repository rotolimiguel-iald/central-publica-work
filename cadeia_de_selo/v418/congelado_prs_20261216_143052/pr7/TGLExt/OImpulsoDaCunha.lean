import TGLExt.OFluxoDaCunhaEOModular
import TGLExt.F1Fecho394.PhysicalLocalizedBoostR2
import TGLExt.F1Fecho394.PhysicalTensorLorentzR7

set_option autoImplicit false
set_option linter.unusedVariables false
set_option maxHeartbeats 1600000

/-!
# O impulso de cada cunha é um elemento de Poincaré (candidato v418, 15/12/2026)

`CunhasCovariantes` define o boost da cunha transformada por conjugação, `U(g) B0(s) U(g)⁻¹`, e
declara na sua régua: «`fluxoDaCunha g` é "da cunha" por definição (conjugação): não se prova
aqui que seja o fluxo geométrico da região». Este módulo prova a parte geométrica.

Para `g = (M, b)` (Lorentz gerado e translação), o IMPULSO da cunha de `g` é o elemento de
Poincaré `impulso g s = (M Λ(s) M⁻¹, b − M Λ(s) M⁻¹ b)`, isto é, `g ∘ Λ(s) ∘ g⁻¹` escrito sem
inverso de Poincaré (`Λ(s)` é o boost do plano (0,1), `generatedBoost s`).

* `impulso_entrelaca`, `★ impulso_unitary`: o unitário do kernel desse elemento é exatamente o
  boost conjugado: `U(impulso g s) = U(g) B0(s) U(g)⁻¹ = g.boost s`.
* `impulso_region`: como mapa do espaço-tempo, `impulso g s` leva `g.region O` em
  `g.region (Λ(s) O)`, para toda região `O`.
* `boost_guarda_a_cunha_direita`: `Λ(s)` leva a cunha direita nela mesma (igualdade de conjuntos).
* `★ o_impulso_guarda_a_cunha`: `impulso g s` leva a cunha `g.region W_R` nela mesma, para todo `s`.
* `o_impulso_fixa_o_vertice`: `impulso g s` fixa o vértice `b` da cunha.
* `o_impulso_e_um_grupo`: `U(impulso g (s+t)) = U(impulso g s) ∘ U(impulso g t)`.

O que NÃO está aqui: nada sobre o vácuo, Tomita ou KMS (isso é o módulo seguinte,
`OFluxoModularEOImpulso`); nenhuma instância de grupo em `PoincareEl`; nenhum espaço-tempo curvo.
`β_TGL` não aparece. O gate não se move; sem sorry, sem axiom.
-/

namespace TGLExt.OImpulsoDaCunha

open TGLExt.ImportedSQ F1Fecho.MaxwellGlobal F1Fecho.MaxwellLocalization F1Fecho.OrbitalSpatial
open F1Fecho.OrbitalScreen F1Fecho.SpacetimeLorentz TGLExt.CunhasCovariantes

noncomputable section

/-- A parte de Lorentz do impulso da cunha de `g`: `M Λ(s) M⁻¹`. -/
def lorentzDoImpulso (g : PoincareEl) (s : ℝ) : generatedLorentz :=
  g.M * generatedBoost s * g.M⁻¹

/-- O IMPULSO DA CUNHA de `g`: o elemento de Poincaré `g ∘ Λ(s) ∘ g⁻¹`, isto é,
    `x ↦ M Λ(s) M⁻¹ (x − b) + b`. -/
def impulso (g : PoincareEl) (s : ℝ) : PoincareEl :=
  ⟨lorentzDoImpulso g s, g.b - action (lorentzDoImpulso g s).val g.b⟩

theorem lorentzDoImpulso_mul (g : PoincareEl) (s : ℝ) :
    lorentzDoImpulso g s * g.M = g.M * generatedBoost s := by
  unfold lorentzDoImpulso
  exact inv_mul_cancel_right (g.M * generatedBoost s) g.M

/-- a translação composta volta ao vértice: `(b − N b) + N b = b`, em coordenadas. -/
theorem translacao_composta (g : PoincareEl) (s : ℝ) :
    ((fun i => (impulso g s).b i) +
        (lorentzDoImpulso g s).val.val.mulVec (fun i => g.b i)) = fun i => g.b i := by
  funext i
  have h : (lorentzDoImpulso g s).val.val.mulVec (fun i => g.b i) i =
      action (lorentzDoImpulso g s).val g.b i := rfl
  show (g.b - action (lorentzDoImpulso g s).val g.b) i +
      (lorentzDoImpulso g s).val.val.mulVec (fun i => g.b i) i = g.b i
  rw [h, PiLp.sub_apply, sub_add_cancel]

/-- o unitário de `g` aplicado depois do boost do plano (0,1). -/
theorem unitary_depois_do_boost (g : PoincareEl) (s : ℝ) (f : H1) :
    g.unitary (B0 s f) = helicityPoincareH1 (fun i => g.b i) (g.M * generatedBoost s) f := by
  rw [← helicityUnitary_boost s f]
  show U1 (fun i => g.b i) (helicityUnitary g.M (helicityUnitary (generatedBoost s) f)) =
    U1 (fun i => g.b i) (helicityUnitary (g.M * generatedBoost s) f)
  rw [helicityUnitary_mul]

/-- O unitário do impulso entrelaça o boost padrão pelo unitário de `g`:
    `U(impulso g s) U(g) = U(g) B0(s)`. -/
theorem impulso_entrelaca (g : PoincareEl) (s : ℝ) (f : H1) :
    (impulso g s).unitary (g.unitary f) = g.unitary (B0 s f) := by
  have hL : helicityPoincareH1 (fun i => (impulso g s).b i) (lorentzDoImpulso g s)
      (helicityPoincareH1 (fun i => g.b i) g.M f) =
      helicityPoincareH1 ((fun i => (impulso g s).b i) +
        (lorentzDoImpulso g s).val.val.mulVec (fun i => g.b i)) (lorentzDoImpulso g s * g.M) f :=
    helicityPoincareH1_mul _ _ _ _ f
  rw [translacao_composta, lorentzDoImpulso_mul] at hL
  rw [unitary_depois_do_boost]
  exact hL

/-- ★ O UNITÁRIO DO IMPULSO É O BOOST CONJUGADO: `U(g Λ(s) g⁻¹) = U(g) B0(s) U(g)⁻¹`. O boost da
    cunha transformada, que `CunhasCovariantes` define por conjugação, é o unitário do kernel de
    um elemento de Poincaré explícito. -/
theorem impulso_unitary (g : PoincareEl) (s : ℝ) : (impulso g s).unitary = g.boost s := by
  apply LinearIsometryEquiv.ext
  intro x
  have h := impulso_entrelaca g s (g.unitary.symm x)
  rw [LinearIsometryEquiv.apply_symm_apply] at h
  exact h

/-- duas descrições iguais dão a mesma região. -/
theorem region_congr {M M' : generatedLorentz} {b b' : Spacetime} (hM : M = M') (hb : b = b')
    (O : Set Spacetime) :
    (PoincareEl.mk M b).region O = (PoincareEl.mk M' b').region O := by
  subst hM
  subst hb
  rfl

/-- a região do boost puro (sem translação) é a imagem pelo boost. -/
theorem region_do_boost (s : ℝ) (O : Set Spacetime) :
    (PoincareEl.mk (generatedBoost s) 0).region O = boostRegion s O := by
  ext x
  show x - 0 ∈ action (theBoost s) '' O ↔ x ∈ action (theBoost s) '' O
  rw [sub_zero]

/-- Como mapa do espaço-tempo, o impulso da cunha de `g` leva `g.region O` em
    `g.region (Λ(s) O)`: é `g ∘ Λ(s) ∘ g⁻¹`. -/
theorem impulso_region (g : PoincareEl) (s : ℝ) (O : Set Spacetime) :
    (impulso g s).region (g.region O) = g.region (boostRegion s O) := by
  have h1 : ((impulso g s) • (⟨g.M, g.b⟩ : Frame)).toEl.region O =
      (impulso g s).region (g.region O) := region_smul (impulso g s) ⟨g.M, g.b⟩ O
  have h2 : (g • (⟨generatedBoost s, 0⟩ : Frame)).toEl.region O =
      g.region ((PoincareEl.mk (generatedBoost s) 0).region O) :=
    region_smul g ⟨generatedBoost s, 0⟩ O
  rw [region_do_boost] at h2
  rw [← h1, ← h2]
  show (PoincareEl.mk (lorentzDoImpulso g s * g.M)
      ((g.b - action (lorentzDoImpulso g s).val g.b) +
        action (lorentzDoImpulso g s).val g.b)).region O =
    (PoincareEl.mk (g.M * generatedBoost s) (g.b + action g.M.val 0)).region O
  exact region_congr (lorentzDoImpulso_mul g s)
    (by rw [sub_add_cancel, map_zero, add_zero]) O

/-- O boost do plano (0,1) leva a cunha direita nela mesma (igualdade de conjuntos). -/
theorem boost_guarda_a_cunha_direita (s : ℝ) :
    boostRegion s physicalRightWedge = physicalRightWedge := by
  ext x
  constructor
  · rintro ⟨y, hy, rfl⟩
    exact F1Fecho.PhysicalTensorLorentz.boost_wedge s y hy
  · intro hx
    refine ⟨action (theBoost (-s)) x, F1Fecho.PhysicalTensorLorentz.boost_wedge (-s) x hx, ?_⟩
    have h := boost_action_neg (-s) x
    rwa [neg_neg] at h

/-- ★ O IMPULSO GUARDA A CUNHA: para todo `g` e todo `s`, o elemento de Poincaré `impulso g s`
    leva a cunha `g.region physicalRightWedge` nela mesma. -/
theorem o_impulso_guarda_a_cunha (g : PoincareEl) (s : ℝ) :
    (impulso g s).region (g.region physicalRightWedge) = g.region physicalRightWedge := by
  rw [impulso_region, boost_guarda_a_cunha_direita]

/-- O impulso fixa o vértice da cunha: `N b + (b − N b) = b`. -/
theorem o_impulso_fixa_o_vertice (g : PoincareEl) (s : ℝ) :
    action (impulso g s).M.val g.b + (impulso g s).b = g.b := by
  show action (lorentzDoImpulso g s).val g.b + (g.b - action (lorentzDoImpulso g s).val g.b) = g.b
  abel

/-- O impulso é um grupo a um parâmetro, nos unitários:
    `U(impulso g (s+t)) = U(impulso g s) ∘ U(impulso g t)`. -/
theorem o_impulso_e_um_grupo (g : PoincareEl) (s t : ℝ) (x : H1) :
    (impulso g (s + t)).unitary x = (impulso g s).unitary ((impulso g t).unitary x) := by
  rw [impulso_unitary, impulso_unitary, impulso_unitary]
  unfold PoincareEl.boost
  rw [B0_add]
  simp only [LinearIsometryEquiv.trans_apply, LinearIsometryEquiv.symm_apply_apply]

end

end TGLExt.OImpulsoDaCunha
