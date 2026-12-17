import TGLExt.OImpulsoDaCunha

set_option autoImplicit false
set_option linter.unusedVariables false
set_option maxHeartbeats 1600000

/-!
# O fluxo modular de cada cunha é o impulso dela (candidato v418, 15/12/2026)

Bisognano–Wichmann para a FAMÍLIA de cunhas, com as peças seladas e as do PR 1
(`OFluxoDaCunhaEOModular`: o fluxo conjugado é o de Tomita da cunha transformada, e é único) e a
parte geométrica de `OImpulsoDaCunha` (o boost conjugado é o unitário de um elemento de Poincaré
que guarda a cunha).

* `fluxo_e_impulso`: `fluxoDaCunha g t = Γ(U(impulso g (2πt)))`.
* `★ bisognano_wichmann_em_toda_cunha`: para todo `g` (Lorentz gerado e translação), a realização
  de Tomita (predicado do kernel `PairTomitaAnalyticRealizationMeasured`) da álgebra de Weyl da
  cunha `g.region W_R` com o vácuo tem por fluxo `t ↦ Γ(U(impulso g (−2πt)))`: a segunda
  quantização do elemento de Poincaré que leva essa cunha nela mesma.
* `★ o_fluxo_modular_move_a_rede`: esse fluxo age GEOMETRICAMENTE sobre a rede inteira: leva a
  álgebra de toda região `O` na álgebra da região `impulso g (2πt) · O`.
* `o_fluxo_modular_guarda_a_algebra_da_cunha`: em particular guarda a álgebra da própria cunha.
* `★ fluxo_covariante`, `conjugacao_covariante`: dentro da família, o fluxo e a conjugação da
  cunha `h • w` são os da cunha `w` transportados por `Γ(U(h))`.
* `o_fluxo_depende_so_da_regiao`, `a_conjugacao_depende_so_da_regiao`: o fluxo e a conjugação
  dependem só da REGIÃO, não do elemento `g` que a descreve (a ressalva de `CunhasCovariantes`).
* `quem_guarda_a_cunha_comuta_com_o_relogio`: todo elemento de Poincaré que leva a cunha nela
  mesma comuta, no Fock, com o fluxo modular dela.

O que NÃO está aqui. A rede é a de Maxwell livre no espaço de Minkowski plano, e a família é a
órbita da cunha direita pelo grupo gerado `generatedLorentz` com translações. Não há métrica
curva, atlas, cunhas de direções nulas de um espaço-tempo curvo, forma de área (H3), Clausius,
nem solução global da lei de campo: isso segue [OPEN]. «Tomita» é o predicado do kernel (grafo
fechado, polar, resolvente). O sinal de `t` é o da convenção do kernel. `β_TGL` não aparece. Nada
aqui toca `AFronteira`. O gate não se move; sem sorry, sem axiom.
-/

namespace TGLExt.OFluxoModularEOImpulso

open TGLExt.ImportedSQ F1Fecho.MaxwellGlobal F1Fecho.MaxwellLocalization F1Fecho.OrbitalSpatial
open F1Fecho.OrbitalScreen F1Fecho.SpacetimeLorentz TGLExt.CunhasCovariantes
open TGLExt.OImpulsoDaCunha TGLExt.OFluxoDaCunhaEOModular

noncomputable section

/-- O fluxo da cunha é a segunda quantização do impulso da cunha. -/
theorem fluxo_e_impulso (g : PoincareEl) (t : ℝ) :
    fluxoDaCunha g t = F1Rede.BosonicFock.gamma ((impulso g (2 * Real.pi * t)).unitary) := by
  rw [fluxoDaCunha_eq, impulso_unitary]

/-- ★ BISOGNANO–WICHMANN EM TODA CUNHA DA FAMÍLIA: o fluxo de Tomita da álgebra da cunha
    `g.region physicalRightWedge` com o vácuo é a segunda quantização do impulso dessa cunha,
    `t ↦ Γ(U(impulso g (2π·(−t))))`, e a conjugação é `Γ(U(g)) J Γ(U(g))⁻¹`. -/
theorem bisognano_wichmann_em_toda_cunha (g : PoincareEl) :
    ORDEM016.D6.PairTomitaAnalyticRealizationMeasured
      (F1Fecho.FieldWeyl.R (compactLocalized (g.region physicalRightWedge))).toStarSubalgebra
      F1Rede.BosonicFock.vacuum
      (((F1Rede.BosonicFock.gamma g.unitary).symm.trans F1Fecho.Antilinear.canonicalFockJ).trans
        (F1Rede.BosonicFock.gamma g.unitary))
      (fun t => F1Rede.BosonicFock.gamma ((impulso g (2 * Real.pi * (-t))).unitary)) := by
  have hf : (fun t => fluxoDaCunha g (-t)) =
      (fun t => F1Rede.BosonicFock.gamma ((impulso g (2 * Real.pi * (-t))).unitary)) :=
    funext (fun t => fluxo_e_impulso g (-t))
  exact hf ▸ o_fluxo_da_cunha_e_o_de_tomita g

/-- ★ O FLUXO MODULAR MOVE A REDE PELO IMPULSO: para toda região `O`, a conjugação pelo fluxo da
    cunha de `g` no tempo `t` leva a álgebra de `O` na álgebra de `impulso g (2πt) · O`. -/
theorem o_fluxo_modular_move_a_rede (g : PoincareEl) (t : ℝ) (O : Set Spacetime)
    (x : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F) :
    x ∈ F1Fecho.FieldWeyl.R (compactLocalized O) ↔
      (fluxoDaCunha g t).conjStarAlgEquiv x ∈
        F1Fecho.FieldWeyl.R (compactLocalized ((impulso g (2 * Real.pi * t)).region O)) := by
  rw [fluxo_e_impulso]
  exact F1Fecho.FieldWeyl.R_covariance _ _ _
    (cunha_covariante (impulso g (2 * Real.pi * t)) O) x

/-- O fluxo modular da cunha guarda a álgebra da própria cunha. -/
theorem o_fluxo_modular_guarda_a_algebra_da_cunha (g : PoincareEl) (t : ℝ)
    (x : F1Rede.BosonicFock.F →L[ℂ] F1Rede.BosonicFock.F) :
    x ∈ F1Fecho.FieldWeyl.R (compactLocalized (g.region physicalRightWedge)) ↔
      (fluxoDaCunha g t).conjStarAlgEquiv x ∈
        F1Fecho.FieldWeyl.R (compactLocalized (g.region physicalRightWedge)) := by
  have h := o_fluxo_modular_move_a_rede g t (g.region physicalRightWedge) x
  rw [o_impulso_guarda_a_cunha] at h
  exact h

/-! ## A covariância dentro da família -/

/-- o unitário da descrição composta é a composta dos unitários. -/
theorem unitary_smul (h : PoincareEl) (w : Frame) (f : H1) :
    (h • w).toEl.unitary f = h.unitary (w.toEl.unitary f) := by
  have hm : helicityPoincareH1 (fun i => h.b i) h.M (helicityPoincareH1 (fun i => w.c i) w.N f) =
      helicityPoincareH1 ((fun i => h.b i) + h.M.val.val.mulVec (fun i => w.c i)) (h.M * w.N) f :=
    helicityPoincareH1_mul _ _ _ _ f
  have hb : (fun i => (h.b + action h.M.val w.c) i) =
      (fun i => h.b i) + h.M.val.val.mulVec (fun i => w.c i) := by
    funext i
    show (h.b + action h.M.val w.c) i = h.b i + action h.M.val w.c i
    rw [PiLp.add_apply]
  show helicityPoincareH1 (fun i => (h.b + action h.M.val w.c) i) (h.M * w.N) f =
    helicityPoincareH1 (fun i => h.b i) h.M (helicityPoincareH1 (fun i => w.c i) w.N f)
  exact (congrArg (fun a => helicityPoincareH1 a (h.M * w.N) f) hb).trans hm.symm

theorem unitary_smul_eq (h : PoincareEl) (w : Frame) :
    (h • w).toEl.unitary = w.toEl.unitary.trans h.unitary :=
  LinearIsometryEquiv.ext (fun f => unitary_smul h w f)

theorem gamma_smul (h : PoincareEl) (w : Frame) :
    F1Rede.BosonicFock.gamma (h • w).toEl.unitary =
      (F1Rede.BosonicFock.gamma w.toEl.unitary).trans (F1Rede.BosonicFock.gamma h.unitary) := by
  rw [unitary_smul_eq, F1Rede.BosonicFock.gamma_trans]

/-- ★ O FLUXO É COVARIANTE NA FAMÍLIA: o fluxo da cunha `h • w` é o da cunha `w` transportado por
    `Γ(U(h))`. -/
theorem fluxo_covariante (h : PoincareEl) (w : Frame) (t : ℝ) :
    fluxoDaCunha (h • w).toEl t =
      (F1Rede.BosonicFock.gamma h.unitary).symm.trans
        ((fluxoDaCunha w.toEl t).trans (F1Rede.BosonicFock.gamma h.unitary)) := by
  apply LinearIsometryEquiv.ext
  intro x
  unfold fluxoDaCunha
  rw [gamma_smul]
  simp only [LinearIsometryEquiv.trans_apply, LinearIsometryEquiv.symm_trans]

/-- A conjugação modular da cunha de `g`: `Γ(U(g)) J Γ(U(g))⁻¹`. -/
def conjugacaoDaCunha (g : PoincareEl) :
    F1Rede.BosonicFock.F ≃ₛₗᵢ[starRingEnd ℂ] F1Rede.BosonicFock.F :=
  ((F1Rede.BosonicFock.gamma g.unitary).symm.trans F1Fecho.Antilinear.canonicalFockJ).trans
    (F1Rede.BosonicFock.gamma g.unitary)

/-- A conjugação é covariante na família. -/
theorem conjugacao_covariante (h : PoincareEl) (w : Frame) (x : F1Rede.BosonicFock.F) :
    conjugacaoDaCunha (h • w).toEl x =
      F1Rede.BosonicFock.gamma h.unitary
        (conjugacaoDaCunha w.toEl ((F1Rede.BosonicFock.gamma h.unitary).symm x)) := by
  unfold conjugacaoDaCunha
  rw [gamma_smul]
  rfl

/-! ## O fluxo e a conjugação são da região -/

/-- O fluxo depende só da região: duas descrições da mesma cunha dão o mesmo fluxo. -/
theorem o_fluxo_depende_so_da_regiao (g g' : PoincareEl)
    (hR : g.region physicalRightWedge = g'.region physicalRightWedge) (t : ℝ) :
    fluxoDaCunha g t = fluxoDaCunha g' t := by
  have h := o_fluxo_depende_so_da_algebra g g' (by rw [hR])
  have ht := congrFun h (-t)
  simpa only [neg_neg] using ht

/-- A conjugação depende só da região. -/
theorem a_conjugacao_depende_so_da_regiao (g g' : PoincareEl)
    (hR : g.region physicalRightWedge = g'.region physicalRightWedge) :
    conjugacaoDaCunha g = conjugacaoDaCunha g' := by
  have h' := o_fluxo_da_cunha_e_o_de_tomita g'
  rw [← hR] at h'
  exact ((o_fluxo_da_cunha_nao_tem_escolha g _ _ h').2).symm

/-- Quem guarda a cunha comuta com o relógio dela: se o elemento de Poincaré `h` leva a cunha de
    `w` nela mesma, então `Γ(U(h))` comuta com o fluxo modular dessa cunha. -/
theorem quem_guarda_a_cunha_comuta_com_o_relogio (h : PoincareEl) (w : Frame)
    (hW : h.region w.wedge = w.wedge) (t : ℝ) (x : F1Rede.BosonicFock.F) :
    F1Rede.BosonicFock.gamma h.unitary (fluxoDaCunha w.toEl t x) =
      fluxoDaCunha w.toEl t (F1Rede.BosonicFock.gamma h.unitary x) := by
  have hreg : (h • w).toEl.region physicalRightWedge = w.toEl.region physicalRightWedge :=
    (wedge_smul h w).trans hW
  have hf := o_fluxo_depende_so_da_regiao (h • w).toEl w.toEl hreg t
  rw [fluxo_covariante] at hf
  have hx : F1Rede.BosonicFock.gamma h.unitary (fluxoDaCunha w.toEl t
      ((F1Rede.BosonicFock.gamma h.unitary).symm (F1Rede.BosonicFock.gamma h.unitary x))) =
      fluxoDaCunha w.toEl t (F1Rede.BosonicFock.gamma h.unitary x) :=
    congrArg (fun e : F1Rede.BosonicFock.F ≃ₗᵢ[ℂ] F1Rede.BosonicFock.F =>
      e (F1Rede.BosonicFock.gamma h.unitary x)) hf
  rwa [LinearIsometryEquiv.symm_apply_apply] at hx

end

end TGLExt.OFluxoModularEOImpulso
