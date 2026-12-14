<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 34 of 138 · parte 34 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_033.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_035.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.LikelihoodDensityLog` · v330 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LikelihoodDensityLog.lean)

**instance** `ChatgptAudit.Density033.inst_LikelihoodDensityLog_1`

```lean
local instance inst_LikelihoodDensityLog_1 (P : SiteProfile) : NormedAlgebra ℚ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  NormedAlgebra.restrictScalars ℚ ℂ _
```

**def** `ChatgptAudit.Density033.likelihoodDensity`

```lean
def likelihoodDensity (b : SummableAmplitude) (t : ℝ) :
    TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference :=
  NormedSpace.exp (likelihoodGenerator b t)
```

**def** `ChatgptAudit.Density033.boundedDensityPower`

```lean
def boundedDensityPower (b : SummableAmplitude) (t s : ℝ) :
    TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference :=
  NormedSpace.exp (((s : ℂ)*Complex.I) • CFC.log (likelihoodDensity b t))
```

**theorem** `ChatgptAudit.Density033.likelihood_density_square` (proof elided · prova elidida)

```lean
theorem likelihood_density_square (b : SummableAmplitude) (t : ℝ) :
    likelihoodDensity b t=likelihoodFilter b t*likelihoodFilter b t := …
```

**theorem** `ChatgptAudit.Density033.likelihood_density_positive` (proof elided · prova elidida)

```lean
theorem likelihood_density_positive (b : SummableAmplitude) (t : ℝ) :
    (likelihoodDensity b t).IsPositive := …
```

**theorem** `ChatgptAudit.Density033.likelihood_density_selfadjoint` (proof elided · prova elidida)

```lean
theorem likelihood_density_selfadjoint (b : SummableAmplitude) (t : ℝ) :
    IsSelfAdjoint (likelihoodDensity b t) := …
```

**theorem** `ChatgptAudit.Density033.likelihood_density_invertible` (proof elided · prova elidida)

```lean
theorem likelihood_density_invertible (b : SummableAmplitude) (t : ℝ) :
    IsUnit (likelihoodDensity b t) := …
```

**theorem** `ChatgptAudit.Density033.likelihood_density_mem_factor` (proof elided · prova elidida)

```lean
theorem likelihood_density_mem_factor (b : SummableAmplitude) (t : ℝ) :
    likelihoodDensity b t∈theFactorObject thirdThermalReference := …
```

**theorem** `ChatgptAudit.Density033.likelihood_density_normalized` (proof elided · prova elidida)

```lean
theorem likelihood_density_normalized (b : SummableAmplitude) (t : ℝ) :
    omegaState thirdThermalReference (likelihoodDensity b t)=1 := …
```

**theorem** `ChatgptAudit.Density033.likelihood_density_log` (proof elided · prova elidida)

```lean
theorem likelihood_density_log (b : SummableAmplitude) (t : ℝ) :
    CFC.log (likelihoodDensity b t)=likelihoodGenerator b t := …
```

**theorem** `ChatgptAudit.Density033.likelihood_filter_log` (proof elided · prova elidida)

```lean
theorem likelihood_filter_log (b : SummableAmplitude) (t : ℝ) :
    CFC.log (likelihoodFilter b t)=(1/2 : ℂ) • likelihoodGenerator b t := …
```

**theorem** `ChatgptAudit.Density033.likelihood_density_log_unique` (proof elided · prova elidida)

```lean
theorem likelihood_density_log_unique (b : SummableAmplitude) (t : ℝ)
    (K : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference)
    (hK : IsSelfAdjoint K) (he : NormedSpace.exp K=likelihoodDensity b t) :
    K=likelihoodGenerator b t := …
```

**theorem** `ChatgptAudit.Density033.bounded_density_power_eq_cocycle` (proof elided · prova elidida)

```lean
theorem bounded_density_power_eq_cocycle (b : SummableAmplitude) (t s : ℝ) :
    boundedDensityPower b t s=likelihoodCocycle b t s := …
```

**theorem** `ChatgptAudit.Density033.bounded_density_power_unitary` (proof elided · prova elidida)

```lean
theorem bounded_density_power_unitary (b : SummableAmplitude) (t s : ℝ) :
    boundedDensityPower b t s∈unitary _ := …
```

**theorem** `ChatgptAudit.Density033.likelihood_density_reference` (proof elided · prova elidida)

```lean
theorem likelihood_density_reference (b : SummableAmplitude) :
    likelihoodDensity b 0=1 := …
```

**theorem** `ChatgptAudit.Density033.phase_quadratic_time_even` (proof elided · prova elidida)

```lean
theorem phase_quadratic_time_even (b : SummableAmplitude) (t s : ℝ) :
    phaseQuadratic b t (-s)=phaseQuadratic b t s := …
```

### `TGLExt.LikelihoodPreparedState` · v330 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LikelihoodPreparedState.lean)

**instance** `(instance)`

```lean
local instance (P : SiteProfile) : NormedAlgebra ℚ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  NormedAlgebra.restrictScalars ℚ ℂ _
```

**def** `ChatgptAudit.Cocycle030.towerPiAlgHom`

```lean
def towerPiAlgHom (P : SiteProfile) (N : ℕ) :
    Matrix (chainIdx N) (chainIdx N) ℂ →ₐ[ℂ]
      (TowerHilbert P →L[ℂ] TowerHilbert P) where
  toFun := towerPi P
  map_one' := towerPi_one N
  map_mul' := towerPi_mul N
  map_zero' := (towerPiLinear P N).map_zero
  map_add' := towerPi_add
  commutes' := by
    intro c
    simp only [Algebra.algebraMap_eq_smul_one,towerPi_smul,towerPi_one]
```

**theorem** `ChatgptAudit.Cocycle030.tower_pi_exp` (proof elided · prova elidida)

```lean
theorem tower_pi_exp (P : SiteProfile) (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerPi P (NormedSpace.exp a)=NormedSpace.exp (towerPi P a) := …
```

**def** `ChatgptAudit.Cocycle030.lastSiteLinear`

```lean
def lastSiteLinear (n : ℕ) :
    Matrix (Fin 2) (Fin 2) ℂ →ₗ[ℂ] Matrix (chainIdx n) (chainIdx n) ℂ where
  toFun := lastSiteMatrix n
  map_add' := by
    intro a b
    cases n with
    | zero => rfl
    | succ n =>
      ext i j
      simp [lastSiteMatrix,mul_add]
  map_smul' := by
    intro c a
    cases n with
    | zero => rfl
    | succ n =>
      ext i j
      simp only [lastSiteMatrix,Matrix.kroneckerMap_apply,Matrix.smul_apply,smul_eq_mul,RingHom.id_apply]
      ring
```

**theorem** `ChatgptAudit.Cocycle030.last_site_add` (proof elided · prova elidida)

```lean
theorem last_site_add (n : ℕ) (a b : Matrix (Fin 2) (Fin 2) ℂ) :
    lastSiteMatrix n (a+b)=lastSiteMatrix n a+lastSiteMatrix n b := …
```

**theorem** `ChatgptAudit.Cocycle030.last_site_sub` (proof elided · prova elidida)

```lean
theorem last_site_sub (n : ℕ) (a b : Matrix (Fin 2) (Fin 2) ℂ) :
    lastSiteMatrix n (a-b)=lastSiteMatrix n a-lastSiteMatrix n b := …
```

**theorem** `ChatgptAudit.Cocycle030.last_site_smul` (proof elided · prova elidida)

```lean
theorem last_site_smul (n : ℕ) (c : ℂ) (a : Matrix (Fin 2) (Fin 2) ℂ) :
    lastSiteMatrix n (c • a)=c • lastSiteMatrix n a := …
```

**def** `ChatgptAudit.Cocycle030.matrixLogRatio`

```lean
def matrixLogRatio {ι : Type} [DecidableEq ι] (p q : ι → ℝ) : Matrix ι ι ℂ :=
  Matrix.diagonal (fun i => ((Real.log (q i)-Real.log (p i) : ℝ) : ℂ))
```

**theorem** `ChatgptAudit.Cocycle030.binary_log_matrix` (proof elided · prova elidida)

```lean
theorem binary_log_matrix (p q : ℝ) :
    matrixLogRatio (siteW p) (siteW q)=
      ((Real.log q-Real.log p : ℝ) : ℂ) • (Matrix.single 0 0 1 : Matrix (Fin 2) (Fin 2) ℂ)+
      ((Real.log (1-q)-Real.log (1-p) : ℝ) : ℂ) • (1-Matrix.single 0 0 1) := …
```

**theorem** `ChatgptAudit.Cocycle030.third_log_coefficients` (proof elided · prova elidida)

```lean
theorem third_log_coefficients (x : ℝ) (hx : 0 ≤ x) (hb : x≤1/12) :
    Real.log (1/3-x)-Real.log (1/3)=logZeroRatio x ∧
      Real.log (1-(1/3-x))-Real.log (1-1/3)=logOneRatio x := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_term_local` (proof elided · prova elidida)

```lean
theorem likelihood_term_local (b : SummableAmplitude) (t : ℝ) (n : ℕ) :
    likelihoodTerm b t n=siteOperator thirdThermalReference n
      (matrixLogRatio (siteW (1/3)) (siteW ((amplitudeProfile b t).w n))) := …
```

**theorem** `ChatgptAudit.Cocycle030.matrix_log_product` (proof elided · prova elidida)

```lean
theorem matrix_log_product {ι κ : Type} [Fintype ι] [Fintype κ]
    [DecidableEq ι] [DecidableEq κ] (p q : ι → ℝ) (r z : κ → ℝ)
    (hp : ∀ i, 0<p i) (hq : ∀ i, 0<q i) (hr : ∀ j, 0<r j) (hz : ∀ j, 0<z j) :
    matrixLogRatio (productWeights p r) (productWeights q z)=
      matrixLogRatio p q ⊗ₖ 1+1 ⊗ₖ matrixLogRatio r z := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_prefix_local` (proof elided · prova elidida)

```lean
theorem likelihood_prefix_local (b : SummableAmplitude) (t : ℝ) (N : ℕ) :
    likelihoodPrefix b t N=towerPi thirdThermalReference
      (matrixLogRatio (towerW thirdThermalReference N) (towerW (amplitudeProfile b t) N)) := …
```

**theorem** `ChatgptAudit.Cocycle030.matrix_half_log_filter` (proof elided · prova elidida)

```lean
theorem matrix_half_log_filter {ι : Type} [Fintype ι] [DecidableEq ι]
    (p q : ι → ℝ) (hp : ∀ i, 0<p i) (hq : ∀ i, 0<q i) :
    NormedSpace.exp ((1/2 : ℂ) • matrixLogRatio p q)=relativeFilter p q := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_prefix_filter` (proof elided · prova elidida)

```lean
theorem likelihood_prefix_filter (b : SummableAmplitude) (t : ℝ) (N : ℕ) :
    NormedSpace.exp ((1/2 : ℂ) • likelihoodPrefix b t N)=
      towerPi thirdThermalReference
        (relativeFilter (towerW thirdThermalReference N) (towerW (amplitudeProfile b t) N)) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_filter_vector` (proof elided · prova elidida)

```lean
theorem likelihood_filter_vector (b : SummableAmplitude) (t : ℝ) :
    likelihoodFilter b t (hOmega thirdThermalReference)=amplitudeVector b t := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_filter_state` (proof elided · prova elidida)

```lean
theorem likelihood_filter_state (b : SummableAmplitude) (t : ℝ)
    (A : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference) :
    amplitudeState b t A=omegaState thirdThermalReference
      (likelihoodFilter b t*A*likelihoodFilter b t) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_exponential_normalized` (proof elided · prova elidida)

```lean
theorem likelihood_exponential_normalized (b : SummableAmplitude) (t : ℝ) :
    omegaState thirdThermalReference (NormedSpace.exp (likelihoodGenerator b t))=1 := …
```

### `TGLExt.LikelihoodStateCovariance` · v330 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LikelihoodStateCovariance.lean)

**instance** `(instance)`

```lean
local instance (P : SiteProfile) : NormedAlgebra ℚ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  NormedAlgebra.restrictScalars ℚ ℂ _
```

**theorem** `ChatgptAudit.Cocycle030.matrix_cocycle_log` (proof elided · prova elidida)

```lean
theorem matrix_cocycle_log {ι : Type} [Fintype ι] [DecidableEq ι]
    (p q : ι → ℝ) (hp : ∀ i, 0<p i) (hq : ∀ i, 0<q i) (s : ℝ) :
    cocycle (rhoD q) (rhoD p) s=NormedSpace.exp (((s : ℂ)*Complex.I) • matrixLogRatio p q) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_prefix_is_finite_cocycle` (proof elided · prova elidida)

```lean
theorem likelihood_prefix_is_finite_cocycle (b : SummableAmplitude) (t s : ℝ) (N : ℕ) :
    likelihoodPrefixCocycle b t s N=towerPi thirdThermalReference
      (cocycle (rhoD (towerW (amplitudeProfile b t) N)) (rhoD (towerW thirdThermalReference N)) s) := …
```

**theorem** `ChatgptAudit.Cocycle030.finite_cocycle_intertwines` (proof elided · prova elidida)

```lean
theorem finite_cocycle_intertwines {ι : Type} [Fintype ι] [DecidableEq ι]
    (q p a : Matrix ι ι ℂ) (s : ℝ) :
    cocycle q p s*sigma p s a*star (cocycle q p s)=sigma q s a := …
```

**theorem** `ChatgptAudit.Cocycle030.flow_level_is_sigma` (proof elided · prova elidida)

```lean
theorem flow_level_is_sigma (P : SiteProfile) (s : ℝ) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    flowLevel P s N a=sigma (rhoD (towerW P N)) s a := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_prefix_local_covariance` (proof elided · prova elidida)

```lean
theorem likelihood_prefix_local_covariance (b : SummableAmplitude) (t s : ℝ)
    {L N : ℕ} (h : L≤N) (a : Matrix (chainIdx L) (chainIdx L) ℂ) :
    likelihoodPrefixCocycle b t s N*
      modularConjugation thirdThermalReference s (towerPi thirdThermalReference a)*
        star (likelihoodPrefixCocycle b t s N)=
      towerPi thirdThermalReference (flowLevel (amplitudeProfile b t) s L a) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_local_covariance` (proof elided · prova elidida)

```lean
theorem likelihood_local_covariance (b : SummableAmplitude) (t s : ℝ)
    (L : ℕ) (a : Matrix (chainIdx L) (chainIdx L) ℂ) :
    likelihoodCocycle b t s*
      modularConjugation thirdThermalReference s (towerPi thirdThermalReference a)*
        star (likelihoodCocycle b t s)=
      towerPi thirdThermalReference (flowLevel (amplitudeProfile b t) s L a) := …
```

**theorem** `ChatgptAudit.Cocycle030.conjugations_eq_on_factor` (proof elided · prova elidida)

```lean
theorem conjugations_eq_on_factor (P : SiteProfile)
    (U Ui V Vi : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hUUi : U*Ui=1) (hUiU : Ui*U=1)
    (hVVi : V*Vi=1) (hViV : Vi*V=1)
    (hloc : ∀ (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ),
      U*towerPi P a*Ui=V*towerPi P a*Vi)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) (hx : x∈theFactorObject P) :
    U*x*Ui=V*x*Vi := …
```

**theorem** `ChatgptAudit.Cocycle030.isometry_conjugation_mul` (proof elided · prova elidida)

```lean
theorem isometry_conjugation_mul (P : SiteProfile)
    (e : TowerHilbert P ≃ₗᵢ[ℂ] TowerHilbert P)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    e.conjStarAlgEquiv A=e.toContinuousLinearEquiv.toContinuousLinearMap*A*
      e.symm.toContinuousLinearEquiv.toContinuousLinearMap := …
```

**theorem** `ChatgptAudit.Cocycle030.conjugations_eq_on_factor_unitary` (proof elided · prova elidida)

```lean
theorem conjugations_eq_on_factor_unitary (P : SiteProfile)
    (e f : TowerHilbert P ≃ₗᵢ[ℂ] TowerHilbert P)
    (u : TowerHilbert P →L[ℂ] TowerHilbert P) (hu : u∈unitary _)
    (hloc : ∀ (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ),
      u*e.conjStarAlgEquiv (towerPi P a)*star u=f.conjStarAlgEquiv (towerPi P a))
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A∈theFactorObject P) :
    u*e.conjStarAlgEquiv A*star u=f.conjStarAlgEquiv A := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_global_covariance` (proof elided · prova elidida)

```lean
theorem likelihood_global_covariance (b : SummableAmplitude) (t s : ℝ)
    (A : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference)
    (hA : A∈theFactorObject thirdThermalReference) :
    likelihoodCocycle b t s*modularConjugation thirdThermalReference s A*
      star (likelihoodCocycle b t s)=
    profileFlowConjugation thirdThermalReference (amplitudeProfile b t)
      (amplitude_profile_affinity_positive b t) s A := …
```

### `TGLExt.LocalFilterLorentzAction` · v330 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LocalFilterLorentzAction.lean)

**def** `ChatgptAudit.Cone039.localDiagonalLog`

```lean
def localDiagonalLog (ell0 ell1 : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  Matrix.diagonal ![(ell0 : ℂ), (ell1 : ℂ)]
```

**def** `ChatgptAudit.Cone039.normalizedLocalFilter`

```lean
def normalizedLocalFilter (ell0 ell1 : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  Matrix.diagonal ![(Real.exp ((ell0-ell1)/4) : ℂ),
    (Real.exp (-((ell0-ell1)/4)) : ℂ)]
```

**theorem** `ChatgptAudit.Cone039.local_diagonal_log_existing` (proof elided · prova elidida)

```lean
theorem local_diagonal_log_existing (p q : ℝ) :
    localDiagonalLog (Real.log q-Real.log p)
      (Real.log (1-q)-Real.log (1-p)) = matrixLogRatio (siteW p) (siteW q) := …
```

**theorem** `ChatgptAudit.Cone039.complex_half_real_exp` (proof elided · prova elidida)

```lean
theorem complex_half_real_exp (ell : ℝ) :
    NormedSpace.exp ((1/2 : ℂ)*(ell : ℂ)) = (Real.exp (ell/2) : ℂ) := …
```

**theorem** `ChatgptAudit.Cone039.local_diagonal_half_exp` (proof elided · prova elidida)

```lean
theorem local_diagonal_half_exp (ell0 ell1 : ℝ) :
    NormedSpace.exp ((1/2 : ℂ) • localDiagonalLog ell0 ell1) =
      Matrix.diagonal ![(Real.exp (ell0/2) : ℂ), (Real.exp (ell1/2) : ℂ)] := …
```

**theorem** `ChatgptAudit.Cone039.normalized_local_filter_as_exponential` (proof elided · prova elidida)

```lean
theorem normalized_local_filter_as_exponential (ell0 ell1 : ℝ) :
    normalizedLocalFilter ell0 ell1 =
      (Real.exp (-(ell0+ell1)/4) : ℂ) •
        NormedSpace.exp ((1/2 : ℂ) • localDiagonalLog ell0 ell1) := …
```

**theorem** `ChatgptAudit.Cone039.normalized_local_filter_from_relative` (proof elided · prova elidida)

> The diagonal filter is the determinant normalization of the existing
>     likelihood filter, not a replacement state preparation.

```lean
theorem normalized_local_filter_from_relative (p q : ℝ)
    (hp0 : 0<p) (hp1 : p<1) (hq0 : 0<q) (hq1 : q<1) :
    normalizedLocalFilter (Real.log q-Real.log p)
      (Real.log (1-q)-Real.log (1-p)) =
      (Real.exp (-((Real.log q-Real.log p)+
        (Real.log (1-q)-Real.log (1-p)))/4) : ℂ) •
          relativeFilter (siteW p) (siteW q) := …
```

**theorem** `ChatgptAudit.Cone039.pair_diagonal_congruence` (proof elided · prova elidida)

```lean
theorem pair_diagonal_congruence (a b : ℂ) (X : Matrix (Fin 2) (Fin 2) ℂ) :
    Matrix.diagonal ![a,b] * X * (Matrix.diagonal ![a,b])ᴴ =
      !![(a*star a)*X 0 0, (a*star b)*X 0 1;
        (b*star a)*X 1 0, (b*star b)*X 1 1] := …
```

**theorem** `ChatgptAudit.Cone039.local_filter_exponential_products` (proof elided · prova elidida)

```lean
theorem local_filter_exponential_products (ell0 ell1 : ℝ) :
    (Real.exp ((ell0-ell1)/4) : ℂ)*(Real.exp ((ell0-ell1)/4) : ℂ) =
        (Real.exp ((ell0-ell1)/2) : ℂ) ∧
    (Real.exp (-((ell0-ell1)/4)) : ℂ)*(Real.exp (-((ell0-ell1)/4)) : ℂ) =
        (Real.exp (-((ell0-ell1)/2)) : ℂ) ∧
    (Real.exp ((ell0-ell1)/4) : ℂ)*(Real.exp (-((ell0-ell1)/4)) : ℂ) = 1 := …
```

**theorem** `ChatgptAudit.Cone039.normalized_local_filter_selfadjoint` (proof elided · prova elidida)

```lean
theorem normalized_local_filter_selfadjoint (ell0 ell1 : ℝ) :
    (normalizedLocalFilter ell0 ell1)ᴴ = normalizedLocalFilter ell0 ell1 := …
```

**theorem** `ChatgptAudit.Cone039.normalized_local_filter_det` (proof elided · prova elidida)

```lean
theorem normalized_local_filter_det (ell0 ell1 : ℝ) :
    (normalizedLocalFilter ell0 ell1).det = 1 := …
```

**theorem** `ChatgptAudit.Cone039.normalized_local_filter_preserves_det` (proof elided · prova elidida)

```lean
theorem normalized_local_filter_preserves_det (ell0 ell1 : ℝ)
    (X : Matrix (Fin 2) (Fin 2) ℂ) :
    (normalizedLocalFilter ell0 ell1 * X * (normalizedLocalFilter ell0 ell1)ᴴ).det =
      X.det := …
```

**theorem** `ChatgptAudit.Cone039.normalized_local_filter_boost` (proof elided · prova elidida)

> A congruence on local Hermitian matrices, with rapidity (ell0-ell1)/2.
>     It is not an identification with a unitary modular action on Hilbert vectors.

```lean
theorem normalized_local_filter_boost (ell0 ell1 t x y z : ℝ) :
    normalizedLocalFilter ell0 ell1 * hermitianMatrix t x y z *
        (normalizedLocalFilter ell0 ell1)ᴴ =
      hermitianMatrix
        (Real.cosh ((ell0-ell1)/2)*t+Real.sinh ((ell0-ell1)/2)*z) x y
        (Real.sinh ((ell0-ell1)/2)*t+Real.cosh ((ell0-ell1)/2)*z) := …
```

**theorem** `ChatgptAudit.Cone039.normalized_local_filter_identity` (proof elided · prova elidida)

```lean
theorem normalized_local_filter_identity (ell0 ell1 : ℝ) :
    normalizedLocalFilter ell0 ell1 * 1 * (normalizedLocalFilter ell0 ell1)ᴴ =
      Matrix.diagonal ![(Real.exp ((ell0-ell1)/2) : ℂ),
        (Real.exp (-((ell0-ell1)/2)) : ℂ)] := …
```

**theorem** `ChatgptAudit.Cone039.normalized_local_filter_not_unital` (proof elided · prova elidida)

```lean
theorem normalized_local_filter_not_unital (ell0 ell1 : ℝ)
    (hchi : (ell0-ell1)/2≠0) :
    normalizedLocalFilter ell0 ell1 * 1 * (normalizedLocalFilter ell0 ell1)ᴴ ≠ 1 := …
```

**def** `ChatgptAudit.Cone039.localPhase`

> The phase uses the same diagonal logarithm, before removing any scalar part.

```lean
def localPhase (ell0 ell1 theta : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  Matrix.diagonal ![Complex.exp (((theta*ell0 : ℝ) : ℂ)*Complex.I),
    Complex.exp (((theta*ell1 : ℝ) : ℂ)*Complex.I)]
```

**theorem** `ChatgptAudit.Cone039.complex_phase_real_exp` (proof elided · prova elidida)

```lean
theorem complex_phase_real_exp (theta ell : ℝ) :
    NormedSpace.exp (((theta : ℂ)*Complex.I)*(ell : ℂ)) =
      Complex.exp (((theta*ell : ℝ) : ℂ)*Complex.I) := …
```

**theorem** `ChatgptAudit.Cone039.local_phase_as_exponential` (proof elided · prova elidida)

```lean
theorem local_phase_as_exponential (ell0 ell1 theta : ℝ) :
    localPhase ell0 ell1 theta =
      NormedSpace.exp (((theta : ℂ)*Complex.I) • localDiagonalLog ell0 ell1) := …
```

**theorem** `ChatgptAudit.Cone039.local_phase_existing` (proof elided · prova elidida)

```lean
theorem local_phase_existing (p q theta : ℝ) :
    localPhase (Real.log q-Real.log p) (Real.log (1-q)-Real.log (1-p)) theta =
      NormedSpace.exp (((theta : ℂ)*Complex.I) •
        matrixLogRatio (siteW p) (siteW q)) := …
```

**theorem** `ChatgptAudit.Cone039.complex_phase_product` (proof elided · prova elidida)

```lean
theorem complex_phase_product (a b : ℝ) :
    Complex.exp ((a : ℂ)*Complex.I)*star (Complex.exp ((b : ℂ)*Complex.I)) =
      Complex.exp (((a-b : ℝ) : ℂ)*Complex.I) := …
```

**theorem** `ChatgptAudit.Cone039.local_phase_rotation` (proof elided · prova elidida)

> Conjugation U X U* rotates (x,y) by minus theta*(ell0-ell1).
>     The opposite conjugation has the opposite angle.

```lean
theorem local_phase_rotation (ell0 ell1 theta t x y z : ℝ) :
    localPhase ell0 ell1 theta * hermitianMatrix t x y z *
        (localPhase ell0 ell1 theta)ᴴ =
      hermitianMatrix t
        (Real.cos (theta*(ell0-ell1))*x+Real.sin (theta*(ell0-ell1))*y)
        (Real.cos (theta*(ell0-ell1))*y-Real.sin (theta*(ell0-ell1))*x) z := …
```

**theorem** `ChatgptAudit.Cone039.local_phase_mul_adjoint` (proof elided · prova elidida)

```lean
theorem local_phase_mul_adjoint (ell0 ell1 theta : ℝ) :
    localPhase ell0 ell1 theta * (localPhase ell0 ell1 theta)ᴴ = 1 := …
```

### `TGLExt.ModularDomainCommutation` · v330 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularDomainCommutation.lean)

**theorem** `ChatgptAudit.Commutation032.bounded_selfadjoint_inner` (proof elided · prova elidida)

```lean
theorem bounded_selfadjoint_inner (P : SiteProfile)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P) (hB : IsSelfAdjoint B)
    (x y : TowerHilbert P) :
    inner ℂ (B x) y=inner ℂ x (B y) := …
```

**theorem** `ChatgptAudit.Commutation032.modular_fixed_commutes_with_flow` (proof elided · prova elidida)

```lean
theorem modular_fixed_commutes_with_flow (P : SiteProfile)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hfixed : ∀ s : ℝ, modularConjugation P s B=B)
    (s : ℝ) (x : TowerHilbert P) :
    modularFlow P s (B x)=B (modularFlow P s x) := …
```

**theorem** `ChatgptAudit.Commutation032.flow_commuting_modular_fixed` (proof elided · prova elidida)

```lean
theorem flow_commuting_modular_fixed (P : SiteProfile)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hcomm : ∀ (s : ℝ) (x : TowerHilbert P),
      modularFlow P s (B x)=B (modularFlow P s x))
    (s : ℝ) : modularConjugation P s B=B := …
```

**theorem** `ChatgptAudit.Commutation032.commuting_operator_delta_eigen_graph` (proof elided · prova elidida)

```lean
theorem commuting_operator_delta_eigen_graph (P : SiteProfile)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hcomm : ∀ (s : ℝ) (x : TowerHilbert P),
      modularFlow P s (B x)=B (modularFlow P s x))
    (N : ℕ) (i j : chainIdx N) :
    (B (localEigenvector P N i j),
      (localEigenvalue P N i j : ℂ) • B (localEigenvector P N i j))∈
        (towerDeltaClosed P).graph := …
```

**theorem** `ChatgptAudit.Commutation032.commuting_operator_delta_graph` (proof elided · prova elidida)

```lean
theorem commuting_operator_delta_graph (P : SiteProfile)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P) (hB : IsSelfAdjoint B)
    (hcomm : ∀ (s : ℝ) (x : TowerHilbert P),
      modularFlow P s (B x)=B (modularFlow P s x))
    (x : (towerDeltaClosed P).domain) :
    (B (x : TowerHilbert P),B (towerDeltaClosed P x))∈(towerDeltaClosed P).graph := …
```

**theorem** `ChatgptAudit.Commutation032.commuting_operator_preserves_delta_domain` (proof elided · prova elidida)

```lean
theorem commuting_operator_preserves_delta_domain (P : SiteProfile)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P) (hB : IsSelfAdjoint B)
    (hcomm : ∀ (s : ℝ) (x : TowerHilbert P),
      modularFlow P s (B x)=B (modularFlow P s x))
    (x : TowerHilbert P) (hx : x∈(towerDeltaClosed P).domain) :
    B x∈(towerDeltaClosed P).domain := …
```

**theorem** `ChatgptAudit.Commutation032.commuting_operator_delta_apply` (proof elided · prova elidida)

```lean
theorem commuting_operator_delta_apply (P : SiteProfile)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P) (hB : IsSelfAdjoint B)
    (hcomm : ∀ (s : ℝ) (x : TowerHilbert P),
      modularFlow P s (B x)=B (modularFlow P s x))
    (x : (towerDeltaClosed P).domain) :
    towerDeltaClosed P
      ⟨B (x : TowerHilbert P),
        commuting_operator_preserves_delta_domain P B hB hcomm (x : TowerHilbert P) x.property⟩=
      B (towerDeltaClosed P x) := …
```

**theorem** `ChatgptAudit.Commutation032.modular_fixed_delta_graph` (proof elided · prova elidida)

```lean
theorem modular_fixed_delta_graph (P : SiteProfile)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P) (hB : IsSelfAdjoint B)
    (hfixed : ∀ s : ℝ, modularConjugation P s B=B)
    (x : (towerDeltaClosed P).domain) :
    (B (x : TowerHilbert P),B (towerDeltaClosed P x))∈(towerDeltaClosed P).graph := …
```

### `TGLExt.ModularEigenRecognition` · v330 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularEigenRecognition.lean)

**theorem** `ChatgptAudit.Commutation032.matrix_inner_test_ext` (proof elided · prova elidida)

```lean
theorem matrix_inner_test_ext {m n E : Type} [Fintype m] [Fintype n]
    [DecidableEq m] [DecidableEq n] [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (f g : Matrix m n ℂ →ₗ[ℂ] E) (y x : E)
    (h : ∀ i j, inner ℂ (f (Matrix.single i j 1)) y=
      inner ℂ (g (Matrix.single i j 1)) x)
    (a : Matrix m n ℂ) :
    inner ℂ (f a) y=inner ℂ (g a) x := …
```

**def** `ChatgptAudit.Commutation032.localDeltaInput`

```lean
def localDeltaInput (P : SiteProfile) (N : ℕ) :
    Matrix (chainIdx N) (chainIdx N) ℂ →ₗ[ℂ] modularSquareDomain P :=
  (levelEmbedding P N).codRestrict (modularSquareDomain P)
    (fun a => levelSpace_mem_squareDomain (P := P) (N := N) ⟨a,rfl⟩)
```

**theorem** `ChatgptAudit.Commutation032.local_delta_input_coe` (proof elided · prova elidida)

```lean
theorem local_delta_input_coe (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    (localDeltaInput P N a : TowerHilbert P)=levelEmbedding P N a := …
```

**theorem** `ChatgptAudit.Commutation032.local_delta_input_single` (proof elided · prova elidida)

```lean
theorem local_delta_input_single (P : SiteProfile) (N : ℕ) (i j : chainIdx N) :
    towerDeltaClosed P (localDeltaInput P N (Matrix.single i j 1))=
      (localEigenvalue P N i j : ℂ) • localEigenvector P N i j := …
```

**theorem** `ChatgptAudit.Commutation032.weak_delta_of_eigen_tests` (proof elided · prova elidida)

```lean
theorem weak_delta_of_eigen_tests {P : SiteProfile} {x y : TowerHilbert P}
    (h : ∀ (N : ℕ) (i j : chainIdx N),
      inner ℂ (localEigenvector P N i j) y=
        inner ℂ ((localEigenvalue P N i j : ℂ) • localEigenvector P N i j) x) :
    WeakDeltaPair P x y := …
```

**theorem** `ChatgptAudit.Commutation032.delta_graph_of_eigen_tests` (proof elided · prova elidida)

```lean
theorem delta_graph_of_eigen_tests {P : SiteProfile} {x y : TowerHilbert P}
    (h : ∀ (N : ℕ) (i j : chainIdx N),
      inner ℂ (localEigenvector P N i j) y=
        inner ℂ ((localEigenvalue P N i j : ℂ) • localEigenvector P N i j) x) :
    (x,y)∈(towerDeltaClosed P).graph := …
```

**theorem** `ChatgptAudit.Commutation032.modular_phase_star_neg` (proof elided · prova elidida)

```lean
theorem modular_phase_star_neg (s r : ℝ) :
    star (modularPhase (-s) r)=modularPhase s r := …
```

**theorem** `ChatgptAudit.Commutation032.flow_eigen_inner_frequencies` (proof elided · prova elidida)

```lean
theorem flow_eigen_inner_frequencies (P : SiteProfile) (r : ℝ) (x : TowerHilbert P)
    (hx : ∀ s : ℝ, modularFlow P s x=modularPhase s r • x)
    (N : ℕ) (i j : chainIdx N) (s : ℝ) :
    modularPhase s r*inner ℂ (localEigenvector P N i j) x=
      modularPhase s (Real.log (localEigenvalue P N i j))*
        inner ℂ (localEigenvector P N i j) x := …
```

**theorem** `ChatgptAudit.Commutation032.flow_eigen_coefficient` (proof elided · prova elidida)

```lean
theorem flow_eigen_coefficient (P : SiteProfile) (r : ℝ) (x : TowerHilbert P)
    (hx : ∀ s : ℝ, modularFlow P s x=modularPhase s r • x)
    (N : ℕ) (i j : chainIdx N) :
    inner ℂ (localEigenvector P N i j) x=0 ∨ r=Real.log (localEigenvalue P N i j) := …
```

**theorem** `ChatgptAudit.Commutation032.flow_eigen_implies_delta_graph` (proof elided · prova elidida)

```lean
theorem flow_eigen_implies_delta_graph (P : SiteProfile) (r : ℝ) (x : TowerHilbert P)
    (hx : ∀ s : ℝ, modularFlow P s x=modularPhase s r • x) :
    (x,(Real.exp r : ℂ) • x)∈(towerDeltaClosed P).graph := …
```

### `TGLExt.NonintegrablePotential` · v330 · 23 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/NonintegrablePotential.lean)

**def** `ChatgptAudit.Completion042.mixedPotential`

> A smooth potential whose induced null response has no conserved completion
> near the specified point in the fixed flat geometry.

```lean
def mixedPotential (x : Coordinate4) : ℝ := (x 0)^2*x 1
```

**def** `ChatgptAudit.Completion042.mixedCovector`

```lean
def mixedCovector (x : Coordinate4) : Coordinate4 := ![2*x 0*x 1,(x 0)^2,0,0]
```

**def** `ChatgptAudit.Completion042.mixedPoint`

```lean
def mixedPoint : Coordinate4 := ![1,1,0,0]
```

**theorem** `ChatgptAudit.Completion042.mixed_potential_smooth` (proof elided · prova elidida)

```lean
theorem mixed_potential_smooth : ContDiffOn ℝ ∞ mixedPotential univ := …
```

**theorem** `ChatgptAudit.Completion042.mixed_covector_smooth` (proof elided · prova elidida)

```lean
theorem mixed_covector_smooth : SmoothVectorOn univ mixedCovector := …
```

**theorem** `ChatgptAudit.Completion042.mixed_potential_covector` (proof elided · prova elidida)

```lean
theorem mixed_potential_covector : potentialCovector mixedPotential=mixedCovector := …
```

**theorem** `ChatgptAudit.Completion042.mixed_covector_closed` (proof elided · prova elidida)

```lean
theorem mixed_covector_closed : ClosedCovectorOn univ mixedCovector := …
```

**theorem** `ChatgptAudit.Completion042.mixed_covector_partial` (proof elided · prova elidida)

```lean
theorem mixed_covector_partial (x : Coordinate4) (i j : Fin 4) :
    coordinatePartial (fun y => mixedCovector y j) x i=
      if j=0 then
        2*x 1*(if i=0 then 1 else 0)+2*x 0*(if i=1 then 1 else 0)
      else if j=1 then 2*x 0*(if i=0 then 1 else 0)
      else 0 := …
```

**theorem** `ChatgptAudit.Completion042.mixed_covector_divergence` (proof elided · prova elidida)

```lean
theorem mixed_covector_divergence (x : Coordinate4) :
    covectorDivergence flatMetric flatConnection mixedCovector x=2*x 1 := …
```

**theorem** `ChatgptAudit.Completion042.mixed_force_formula` (proof elided · prova elidida)

```lean
theorem mixed_force_formula (c : ℝ) (x : Coordinate4) :
    flatForce mixedCovector c x=![4*c*x 0*(x 1)^2,2*c*(x 0)^2*x 1,0,0] := …
```

**theorem** `ChatgptAudit.Completion042.mixed_force_partial_one_zero` (proof elided · prova elidida)

```lean
theorem mixed_force_partial_one_zero (c : ℝ) (x : Coordinate4) :
    coordinatePartial (fun y => flatForce mixedCovector c y 0) x 1=8*c*x 0*x 1 := …
```

**theorem** `ChatgptAudit.Completion042.mixed_force_partial_zero_one` (proof elided · prova elidida)

```lean
theorem mixed_force_partial_zero_one (c : ℝ) (x : Coordinate4) :
    coordinatePartial (fun y => flatForce mixedCovector c y 1) x 0=4*c*x 0*x 1 := …
```

**theorem** `ChatgptAudit.Completion042.mixed_force_curl` (proof elided · prova elidida)

> This is the (1,0) antisymmetric partial difference. The (0,1)
> component has the opposite sign and the same nonvanishing obstruction.

```lean
theorem mixed_force_curl (c : ℝ) (x : Coordinate4) :
    coordinatePartial (fun y => flatForce mixedCovector c y 0) x 1-
      coordinatePartial (fun y => flatForce mixedCovector c y 1) x 0=
        4*c*x 0*x 1 := …
```

**theorem** `ChatgptAudit.Completion042.mixed_force_not_closed` (proof elided · prova elidida)

```lean
theorem mixed_force_not_closed (U : Set Coordinate4) (hpoint : mixedPoint∈U)
    (c : ℝ) (hc : c≠0) : ¬ClosedCovectorOn U (flatForce mixedCovector c) := …
```

**theorem** `ChatgptAudit.Completion042.mixed_no_conserved_null_response` (proof elided · prova elidida)

> No smooth symmetric conserved tensor realizes this response on every null
> direction in any open neighborhood of mixedPoint. The conclusion allows all
> variable trace completions; the background metric remains fixed.

```lean
theorem mixed_no_conserved_null_response (U : Set Coordinate4) (hU : IsOpen U)
    (hpoint : mixedPoint∈U) (c : ℝ) (hc : c≠0) :
    ¬∃ T : TensorField4,
      SmoothMatrixOn U T ∧
      (∀ x∈U, (T x)ᵀ=T x) ∧
      (∀ x∈U, ∀ d, tensorQuad eta4 d=0 →
        tensorQuad (T x) d=c*(covectorRead (mixedCovector x) d)^2) ∧
      (∀ x∈U, ∀ j, tensorFieldDivergence flatMetric flatConnection T x j=0) := …
```

**def** `ChatgptAudit.Completion042.growingTraceCorrection`

> A variable trace repairs the older growing-potential control without changing
> its null response. This does not assert any entropy-area equality.

```lean
def growingTraceCorrection (c : ℝ) (x : Coordinate4) : ℝ := -c*growingPotential x
```

**theorem** `ChatgptAudit.Completion042.growing_trace_correction_smooth` (proof elided · prova elidida)

```lean
theorem growing_trace_correction_smooth (c : ℝ) :
    ContDiffOn ℝ ∞ (growingTraceCorrection c) univ := …
```

**theorem** `ChatgptAudit.Completion042.growing_flat_divergence` (proof elided · prova elidida)

```lean
theorem growing_flat_divergence (x : Coordinate4) :
    covectorDivergence flatMetric flatConnection growingTimeCovector x=1 := …
```

**theorem** `ChatgptAudit.Completion042.growing_flat_force` (proof elided · prova elidida)

```lean
theorem growing_flat_force (c : ℝ) (x : Coordinate4) (j : Fin 4) :
    flatForce growingTimeCovector c x j=c*x 0*timeCovector j := …
```

**theorem** `ChatgptAudit.Completion042.growing_trace_gradient` (proof elided · prova elidida)

```lean
theorem growing_trace_gradient (c : ℝ) (x : Coordinate4) (j : Fin 4) :
    coordinatePartial (growingTraceCorrection c) x j=
      -flatForce growingTimeCovector c x j := …
```

**theorem** `ChatgptAudit.Completion042.growing_trace_completed_conserved` (proof elided · prova elidida)

```lean
theorem growing_trace_completed_conserved (c : ℝ) :
    ∀ x∈(univ : Set Coordinate4), ∀ j,
      tensorFieldDivergence flatMetric flatConnection
        (traceCompletedStress growingTimeCovector c (growingTraceCorrection c)) x j=0 := …
```

**theorem** `ChatgptAudit.Completion042.growing_trace_completed_null_response` (proof elided · prova elidida)

```lean
theorem growing_trace_completed_null_response (c : ℝ) (x d : Coordinate4)
    (hd : tensorQuad eta4 d=0) :
    tensorQuad (traceCompletedStress growingTimeCovector c (growingTraceCorrection c) x) d=
      c*(covectorRead (growingTimeCovector x) d)^2 := …
```

**theorem** `ChatgptAudit.Completion042.growing_uncompleted_not_conserved` (proof elided · prova elidida)

> The uncompleted tensor fails conservation for nonzero coupling, while the
> previous theorem constructs a completion with exactly the same null response.

```lean
theorem growing_uncompleted_not_conserved (c : ℝ) (hc : c≠0) :
    tensorFieldDivergence flatMetric flatConnection
      (flatCovectorStress growingTimeCovector c) timeCovector 0≠0 := …
```

### `TGLExt.NullStressCompletion` · v330 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/NullStressCompletion.lean)

**def** `ChatgptAudit.Completion042.flatMetric`

> The fixed Minkowski metric, with signature +---.

```lean
def flatMetric : TensorField4 := fun _ => eta4
```

**def** `ChatgptAudit.Completion042.flatConnection`

> The connection in the same inertial coordinates.

```lean
def flatConnection : ConnectionField4 := fun _ _ => 0
```

**def** `ChatgptAudit.Completion042.flatCovectorStress`

> The previously constructed scalar stress, on the fixed flat background.

```lean
def flatCovectorStress (w : CovectorField4) (coupling : ℝ) : TensorField4 :=
  covectorStressField flatMetric flatMetric w coupling
```

**def** `ChatgptAudit.Completion042.traceCompletedStress`

> A variable metric multiple is invisible to every null quadratic reading.

```lean
def traceCompletedStress (w : CovectorField4) (coupling : ℝ)
    (f : Coordinate4 → ℝ) : TensorField4 :=
  fun x => flatCovectorStress w coupling x + f x • eta4
```

**def** `ChatgptAudit.Completion042.traceCompletion`

> The coefficient is extracted from the actual candidate tensor.

```lean
def traceCompletion (w : CovectorField4) (coupling : ℝ)
    (T : TensorField4) (x : Coordinate4) : ℝ :=
  (T x - flatCovectorStress w coupling x) 0 0
```

**theorem** `ChatgptAudit.Completion042.flat_metric_smooth` (proof elided · prova elidida)

```lean
theorem flat_metric_smooth (U : Set Coordinate4) : SmoothMatrixOn U flatMetric := …
```

**theorem** `ChatgptAudit.Completion042.flat_metric_inverse` (proof elided · prova elidida)

```lean
theorem flat_metric_inverse (x : Coordinate4) : flatMetric x * flatMetric x = 1 := …
```

**theorem** `ChatgptAudit.Completion042.flat_metric_compatible` (proof elided · prova elidida)

```lean
theorem flat_metric_compatible (x : Coordinate4) :
    ∀ i, covariantTensorJet (flatMetric x) (tensorFieldJet flatMetric x)
      (flatConnection x) i = 0 := …
```

**theorem** `ChatgptAudit.Completion042.flat_covector_derivative` (proof elided · prova elidida)

```lean
theorem flat_covector_derivative (w : CovectorField4) (x : Coordinate4)
    (i j : Fin 4) :
    covectorDerivative flatConnection w x i j =
      coordinatePartial (fun y => w y j) x i := …
```

**theorem** `ChatgptAudit.Completion042.flat_stress_smooth` (proof elided · prova elidida)

```lean
theorem flat_stress_smooth (U : Set Coordinate4) (w : CovectorField4) (coupling : ℝ)
    (hw : SmoothVectorOn U w) : SmoothMatrixOn U (flatCovectorStress w coupling) := …
```

**theorem** `ChatgptAudit.Completion042.flat_stress_symmetric` (proof elided · prova elidida)

```lean
theorem flat_stress_symmetric (w : CovectorField4) (coupling : ℝ) (x : Coordinate4) :
    (flatCovectorStress w coupling x)ᵀ = flatCovectorStress w coupling x := …
```

**theorem** `ChatgptAudit.Completion042.flat_stress_null` (proof elided · prova elidida)

```lean
theorem flat_stress_null (w : CovectorField4) (coupling : ℝ) (x d : Coordinate4)
    (hd : tensorQuad eta4 d = 0) :
    tensorQuad (flatCovectorStress w coupling x) d =
      coupling * (covectorRead (w x) d)^2 := …
```

**theorem** `ChatgptAudit.Completion042.trace_completed_smooth` (proof elided · prova elidida)

```lean
theorem trace_completed_smooth (U : Set Coordinate4) (w : CovectorField4)
    (coupling : ℝ) (f : Coordinate4 → ℝ) (hw : SmoothVectorOn U w)
    (hf : ContDiffOn ℝ ∞ f U) :
    SmoothMatrixOn U (traceCompletedStress w coupling f) := …
```

**theorem** `ChatgptAudit.Completion042.trace_completed_symmetric` (proof elided · prova elidida)

```lean
theorem trace_completed_symmetric (w : CovectorField4) (coupling : ℝ)
    (f : Coordinate4 → ℝ) (x : Coordinate4) :
    (traceCompletedStress w coupling f x)ᵀ = traceCompletedStress w coupling f x := …
```

**theorem** `ChatgptAudit.Completion042.trace_completed_null` (proof elided · prova elidida)

```lean
theorem trace_completed_null (w : CovectorField4) (coupling : ℝ)
    (f : Coordinate4 → ℝ) (x d : Coordinate4) (hd : tensorQuad eta4 d = 0) :
    tensorQuad (traceCompletedStress w coupling f x) d =
      coupling * (covectorRead (w x) d)^2 := …
```

**theorem** `ChatgptAudit.Completion042.null_stress_classification` (proof elided · prova elidida)

> Algebraic classification; conservation is not assumed for either tensor.

```lean
theorem null_stress_classification (w : CovectorField4) (coupling : ℝ)
    (T : TensorField4) (x : Coordinate4) (hs : (T x)ᵀ = T x)
    (hn : ∀ d, tensorQuad eta4 d = 0 →
      tensorQuad (T x) d = coupling * (covectorRead (w x) d)^2) :
    T x = traceCompletedStress w coupling (traceCompletion w coupling T) x := …
```

**theorem** `ChatgptAudit.Completion042.trace_completion_smooth` (proof elided · prova elidida)

```lean
theorem trace_completion_smooth (U : Set Coordinate4) (w : CovectorField4)
    (coupling : ℝ) (T : TensorField4) (hw : SmoothVectorOn U w)
    (hT : SmoothMatrixOn U T) :
    ContDiffOn ℝ ∞ (traceCompletion w coupling T) U := …
```

**theorem** `ChatgptAudit.Completion042.flat_stress_divergence` (proof elided · prova elidida)

> Closedness of w, without imposing the wave equation.

```lean
theorem flat_stress_divergence (U : Set Coordinate4) (hU : IsOpen U)
    (w : CovectorField4) (coupling : ℝ) (hw : SmoothVectorOn U w)
    (hclosed : ClosedCovectorOn U w) (x : Coordinate4) (hx : x ∈ U) (j : Fin 4) :
    tensorFieldDivergence flatMetric flatConnection (flatCovectorStress w coupling) x j =
      coupling * (covectorDivergence flatMetric flatConnection w x * w x j) := …
```

**theorem** `ChatgptAudit.Completion042.trace_completed_divergence` (proof elided · prova elidida)

> The free trace contributes its actual gradient to conservation.

```lean
theorem trace_completed_divergence (U : Set Coordinate4) (hU : IsOpen U)
    (w : CovectorField4) (coupling : ℝ) (f : Coordinate4 → ℝ)
    (hw : SmoothVectorOn U w) (hclosed : ClosedCovectorOn U w)
    (hf : ContDiffOn ℝ ∞ f U) (x : Coordinate4) (hx : x ∈ U) (j : Fin 4) :
    tensorFieldDivergence flatMetric flatConnection (traceCompletedStress w coupling f) x j =
      coupling * (covectorDivergence flatMetric flatConnection w x * w x j) +
        coordinatePartial f x j := …
```

### `TGLExt.OpticalAreaFreedom` · v330 · 32 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OpticalAreaFreedom.lean)

**def** `ChatgptAudit.Optical036.geometricJacobiField`

> Transverse Jacobi fields along the existing central null geodesic.

```lean
def geometricJacobiField (a c : ℝ) (i : Fin 2) (t : ℝ) : Coordinate4 :=
  jacobiOscillator (if i=0 then a else c) t • transverseScreenVector i
```

**def** `ChatgptAudit.Optical036.geometricJacobiVelocity`

```lean
def geometricJacobiVelocity (a c : ℝ) (i : Fin 2) (t : ℝ) : Coordinate4 :=
  jacobiOscillatorVelocity (if i=0 then a else c) t • transverseScreenVector i
```

**def** `ChatgptAudit.Optical036.geometricJacobiColumns`

```lean
def geometricJacobiColumns (a c t : ℝ) : ScreenVectors :=
  fun r i => geometricJacobiField a c i t r
```

**def** `ChatgptAudit.Optical036.geometricJacobiPositiveGram`

> The positive metric of the spacelike Jacobi screen; the ambient signature is +---.

```lean
def geometricJacobiPositiveGram (a c t : ℝ) : ScreenMatrix :=
  -screenGram (frameMetricField (waveSolder a c) (centralNullCurve t))
    (geometricJacobiColumns a c t)
```

**def** `ChatgptAudit.Optical036.geometricJacobiArea`

> This is the existing geometric area functional, evaluated on Jacobi screen fields.

```lean
def geometricJacobiArea (a c t : ℝ) : ℝ :=
  inducedArea (frameMetricField (waveSolder a c)) centralNullCurve
    (geometricJacobiColumns a c) t
```

**theorem** `ChatgptAudit.Optical036.curvature_action_smul_first` (proof elided · prova elidida)

```lean
theorem curvature_action_smul_first (Gamma : ConnectionField4)
    (x u v w : Coordinate4) (q : ℝ) :
    curvatureAction Gamma x (q • u) v w = q • curvatureAction Gamma x u v w := …
```

**theorem** `ChatgptAudit.Optical036.transverse_basis_parallel` (proof elided · prova elidida)

> The constant screen basis is parallel along the central curve.

```lean
theorem transverse_basis_parallel (a c t : ℝ) (i : Fin 2) :
    HasDerivAt (fun _ : ℝ => transverseScreenVector i)
      (-((connectionAlong
        (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
        (centralNullCurve t) centralNullDirection).mulVec (transverseScreenVector i))) t := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_field_derivative` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_field_derivative (a c : ℝ) (i : Fin 2) (t : ℝ) :
    HasDerivAt (geometricJacobiField a c i) (geometricJacobiVelocity a c i t) t := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_velocity_derivative` (proof elided · prova elidida)

> Since the connection vanishes along the central curve, these are the covariant
> Jacobi equations in a parallel screen, with R(W,d)d on the right.

```lean
theorem geometric_jacobi_velocity_derivative (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (i : Fin 2) (t : ℝ) :
    HasDerivAt (geometricJacobiVelocity a c i)
      (-curvatureAction (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
        (centralNullCurve t) (geometricJacobiField a c i t)
        centralNullDirection centralNullDirection) t := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_field_zero` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_field_zero (a c : ℝ) (i : Fin 2) :
    geometricJacobiField a c i 0 = transverseScreenVector i := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_velocity_zero` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_velocity_zero (a c : ℝ) (i : Fin 2) :
    geometricJacobiVelocity a c i 0 = 0 := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_field_null_orthogonal` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_field_null_orthogonal (a c t : ℝ) (i : Fin 2) :
    tensorPair (frameMetricField (waveSolder a c) (centralNullCurve t))
      centralNullDirection (geometricJacobiField a c i t) = 0 := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_gram` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_gram (a c t : ℝ) :
    screenGram (frameMetricField (waveSolder a c) (centralNullCurve t))
      (geometricJacobiColumns a c t) =
        !![-(jacobiOscillator a t)^2,0;0,-(jacobiOscillator c t)^2] := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_positive_gram` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_positive_gram (a c t : ℝ) :
    geometricJacobiPositiveGram a c t =
      !![(jacobiOscillator a t)^2,0;0,(jacobiOscillator c t)^2] := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_gram_det` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_gram_det (a c t : ℝ) :
    (screenGram (frameMetricField (waveSolder a c) (centralNullCurve t))
      (geometricJacobiColumns a c t)).det = (opticalJacobiArea a c t)^2 := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_area_abs` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_area_abs (a c t : ℝ) :
    geometricJacobiArea a c t = |opticalJacobiArea a c t| := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_area_zero` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_area_zero (a c : ℝ) :
    geometricJacobiArea a c 0 = 1 := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_area_agrees_near_zero` (proof elided · prova elidida)

> Equality is local, before the initial Jacobi screen degenerates.

```lean
theorem geometric_jacobi_area_agrees_near_zero (a c : ℝ) (ha : 0≤a) (hc : 0≤c) :
    geometricJacobiArea a c =ᶠ[𝓝 0] opticalJacobiArea a c := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_screen_nondegenerate_near_zero` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_screen_nondegenerate_near_zero (a c : ℝ)
    (ha : 0≤a) (hc : 0≤c) :
    ∀ᶠ t in 𝓝 0,
      0 < (screenGram (frameMetricField (waveSolder a c) (centralNullCurve t))
        (geometricJacobiColumns a c t)).det ∧ 0 < geometricJacobiArea a c t := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_area_iterated_eq` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_area_iterated_eq (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (n : ℕ) :
    iteratedDeriv n (geometricJacobiArea a c) 0 =
      iteratedDeriv n (opticalJacobiArea a c) 0 := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_area_initial_first` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_area_initial_first (a c : ℝ) (ha : 0≤a) (hc : 0≤c) :
    iteratedDeriv 1 (geometricJacobiArea a c) 0 = 0 := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_area_initial_second` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_area_initial_second (a c : ℝ) (ha : 0≤a) (hc : 0≤c) :
    iteratedDeriv 2 (geometricJacobiArea a c) 0 = -(a+c) := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_area_initial_third` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_area_initial_third (a c : ℝ) (ha : 0≤a) (hc : 0≤c) :
    iteratedDeriv 3 (geometricJacobiArea a c) 0 = 0 := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_area_initial_fourth` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_area_initial_fourth (a c : ℝ) (ha : 0≤a) (hc : 0≤c) :
    iteratedDeriv 4 (geometricJacobiArea a c) 0 = a^2+6*a*c+c^2 := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_area_second_eq_ricci` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_area_second_eq_ricci (a c : ℝ) (ha : 0≤a) (hc : 0≤c) :
    iteratedDeriv 2 (geometricJacobiArea a c) 0 =
      -tensorQuad (coordinateRicci
        (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) 0)
        centralNullDirection := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_area_fourth_from_tidal` (proof elided · prova elidida)

> The fourth area jet includes the trace-free tidal response, beyond Ricci focusing.

```lean
theorem geometric_jacobi_area_fourth_from_tidal (a c : ℝ) (ha : 0≤a) (hc : 0≤c) :
    iteratedDeriv 4 (geometricJacobiArea a c) 0 =
      2*(Matrix.trace (opticalTidalMatrix a c 0))^2 -
        2*opticalTidalTraceFreeNormSq a c 0 := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_area_rs_second` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_area_rs_second (r s : ℝ) (hs : |s|<r/2) :
    iteratedDeriv 2 (geometricJacobiArea (r/2+s) (r/2-s)) 0 = -r := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_area_rs_fourth` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_area_rs_fourth (r s : ℝ) (hs : |s|<r/2) :
    iteratedDeriv 4 (geometricJacobiArea (r/2+s) (r/2-s)) 0 = 2*r^2-4*s^2 := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_area_rs_quartic_coefficient` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_area_rs_quartic_coefficient (r s : ℝ) (hs : |s|<r/2) :
    iteratedDeriv 4 (geometricJacobiArea (r/2+s) (r/2-s)) 0 / 24 =
      r^2/12-s^2/6 := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_area_same_second_distinct_fourth` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_area_same_second_distinct_fourth (r s u : ℝ)
    (hs : |s|<r/2) (hu : |u|<r/2) (hne : s^2≠u^2) :
    iteratedDeriv 2 (geometricJacobiArea (r/2+s) (r/2-s)) 0 =
      iteratedDeriv 2 (geometricJacobiArea (r/2+u) (r/2-u)) 0 ∧
    iteratedDeriv 4 (geometricJacobiArea (r/2+s) (r/2-s)) 0 ≠
      iteratedDeriv 4 (geometricJacobiArea (r/2+u) (r/2-u)) 0 := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_area_not_eventually_eq` (proof elided · prova elidida)

> The actual geometric area germs differ, even when their quadratic coefficients agree.

```lean
theorem geometric_jacobi_area_not_eventually_eq (r s u : ℝ)
    (hs : |s|<r/2) (hu : |u|<r/2) (hne : s^2≠u^2) :
    ¬geometricJacobiArea (r/2+s) (r/2-s) =ᶠ[𝓝 0]
      geometricJacobiArea (r/2+u) (r/2-u) := …
```

**theorem** `ChatgptAudit.Optical036.geometric_jacobi_area_nonunique` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_area_nonunique (r s u : ℝ)
    (hs : |s|<r/2) (hu : |u|<r/2) (hne : s^2≠u^2) :
    geometricJacobiArea (r/2+s) (r/2-s) ≠
      geometricJacobiArea (r/2+u) (r/2-u) := …
```

### `TGLExt.OpticalConstructedHeat` · v330 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OpticalConstructedHeat.lean)

**theorem** `ChatgptAudit.Optical043.past_integral_original_germ` (proof elided · prova elidida)

> The integral of any admissible extension agrees with the original integrand
> on a sufficiently small past interval, not necessarily globally.

```lean
theorem past_integral_original_germ (f : ℝ → ℝ) (E : PastContinuousExtension f) :
    pastIntegral E =ᶠ[𝓝[<] (0:ℝ)] (fun t => ∫ s in (0:ℝ)..t, f s) := …
```

**theorem** `ChatgptAudit.Optical043.optical_screen_heat_flux` (proof elided · prova elidida)

> The actual constructed flux, with no entropy or matching hypothesis.

```lean
theorem optical_screen_heat_flux (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (rate mass t : ℝ) :
    screenHeatFlux (opticalEquilibriumScreen a c ha hc) (waveMatter a c mass) rate t =
      opticalHeatFlux a c rate mass t := …
```

**def** `ChatgptAudit.Optical043.opticalScreenHeat`

> This is constructedHeat of the explicit geometric screen, not heat defined
> from an area or Clausius identity.

```lean
def opticalScreenHeat (a c : ℝ) (ha : 0≤a) (hc : 0≤c) (rate mass : ℝ) : ℝ → ℝ :=
  constructedHeat (opticalEquilibriumScreen a c ha hc) (waveMatter a c mass) rate
    isOpen_univ (frame_metric_smooth univ (waveSolder a c) (wave_solder_smooth a c))
    (fun i j => (wave_matter_smooth a c mass i j).differentiableOn (by simp))
```

**theorem** `ChatgptAudit.Optical043.optical_screen_heat_germ` (proof elided · prova elidida)

```lean
theorem optical_screen_heat_germ (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (rate mass : ℝ) :
    opticalScreenHeat a c ha hc rate mass =ᶠ[𝓝[<] (0:ℝ)] opticalHeat a c rate mass := …
```

**theorem** `ChatgptAudit.Optical043.optical_screen_heat_zero` (proof elided · prova elidida)

```lean
theorem optical_screen_heat_zero (a c : ℝ) (ha : 0≤a) (hc : 0≤c) (rate mass : ℝ) :
    opticalScreenHeat a c ha hc rate mass 0=0 := …
```

**theorem** `ChatgptAudit.Optical043.optical_screen_heat_quadratic_limit` (proof elided · prova elidida)

```lean
theorem optical_screen_heat_quadratic_limit (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (rate mass : ℝ) :
    Tendsto (fun t => opticalScreenHeat a c ha hc rate mass t/t^2)
      (𝓝[<] 0) (𝓝 (-rate*mass/2)) := …
```

**def** `ChatgptAudit.Optical043.opticalScreenClausiusDefect`

> The existing horizon balance primitive evaluated on the explicit screen.

```lean
def opticalScreenClausiusDefect (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (rate mass eta : ℝ) : ℝ → ℝ :=
  horizonBalancePrimitive rate eta
    (inducedArea (frameMetricField (waveSolder a c))
      (opticalEquilibriumScreen a c ha hc).curve
      (opticalEquilibriumScreen a c ha hc).screen.vectors)
    (opticalScreenHeat a c ha hc rate mass)
```

**theorem** `ChatgptAudit.Optical043.optical_screen_clausius_germ` (proof elided · prova elidida)

```lean
theorem optical_screen_clausius_germ (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (rate mass eta : ℝ) :
    opticalScreenClausiusDefect a c ha hc rate mass eta =ᶠ[𝓝[<] (0:ℝ)]
      opticalClausiusDefect a c rate mass eta := …
```

**theorem** `ChatgptAudit.Optical043.optical_screen_clausius_quadratic_limit` (proof elided · prova elidida)

> The full coefficient before imposing any entropy-area or matter-curvature matching.

```lean
theorem optical_screen_clausius_quadratic_limit (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (rate mass eta : ℝ) :
    Tendsto (fun t => opticalScreenClausiusDefect a c ha hc rate mass eta t/t^2)
      (𝓝[<] 0) (𝓝 (rate*(eta*(a+c)-2*Real.pi*mass)/(4*Real.pi))) := …
```

**theorem** `ChatgptAudit.Optical043.optical_screen_quadratic_balance_iff` (proof elided · prova elidida)

> The geometric construction does not erase the independent matching condition.

```lean
theorem optical_screen_quadratic_balance_iff (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (rate mass eta : ℝ) (hrate : rate≠0) :
    Tendsto (fun t => opticalScreenClausiusDefect a c ha hc rate mass eta t/t^2)
      (𝓝[<] 0) (𝓝 0) ↔ eta*(a+c)=2*Real.pi*mass := …
```

**theorem** `ChatgptAudit.Optical043.optical_screen_clausius_quartic_limit` (proof elided · prova elidida)

```lean
theorem optical_screen_clausius_quartic_limit (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (rate mass eta : ℝ) (hmatch : eta*(a+c)=2*Real.pi*mass) :
    Tendsto (fun t => opticalScreenClausiusDefect a c ha hc rate mass eta t/t^4)
      (𝓝[<] 0) (𝓝 (rate*eta*(a^2+c^2)/(24*Real.pi))) := …
```

**theorem** `ChatgptAudit.Optical043.optical_screen_clausius_eventually_positive` (proof elided · prova elidida)

```lean
theorem optical_screen_clausius_eventually_positive (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (rate mass eta : ℝ) (hrate : 0<rate) (heta : 0<eta)
    (hcurvature : 0<a+c) (hmatch : eta*(a+c)=2*Real.pi*mass) :
    ∀ᶠ t in 𝓝[<] (0:ℝ), 0<opticalScreenClausiusDefect a c ha hc rate mass eta t := …
```

**theorem** `ChatgptAudit.Optical043.optical_screen_clausius_not_eventually_zero` (proof elided · prova elidida)

```lean
theorem optical_screen_clausius_not_eventually_zero (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (rate mass eta : ℝ) (hrate : 0<rate) (heta : 0<eta)
    (hcurvature : 0<a+c) (hmatch : eta*(a+c)=2*Real.pi*mass) :
    ¬ ∀ᶠ t in 𝓝[<] (0:ℝ), opticalScreenClausiusDefect a c ha hc rate mass eta t=0 := …
```

**theorem** `ChatgptAudit.Optical043.flat_screen_not_quadratically_balanced` (proof elided · prova elidida)

> Geometry exists in this flat control, while nonzero matter forbids quadratic balance.

```lean
theorem flat_screen_not_quadratically_balanced (rate mass eta : ℝ)
    (hrate : rate≠0) (hmass : mass≠0) :
    ¬ Tendsto (fun t => opticalScreenClausiusDefect 0 0 (by norm_num) (by norm_num)
      rate mass eta t/t^2) (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Optical043.optical_equilibrium_flat_area` (proof elided · prova elidida)

```lean
theorem optical_equilibrium_flat_area (t : ℝ) :
    inducedArea (frameMetricField (waveSolder 0 0))
      (opticalEquilibriumScreen 0 0 (by norm_num) (by norm_num)).curve
      (opticalEquilibriumScreen 0 0 (by norm_num) (by norm_num)).screen.vectors t=1 := …
```

### `TGLExt.OpticalEquilibriumScreen` · v330 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OpticalEquilibriumScreen.lean)

**def** `ChatgptAudit.Optical043.opticalJacobiFrame`

> Columns are the central null direction, its negatively paired null partner,
> and the two actual Jacobi screen fields.

```lean
def opticalJacobiFrame (a c t : ℝ) : Tensor4 :=
  !![1/2,-1,0,0;
     0,0,jacobiOscillator a t,0;
     0,0,0,jacobiOscillator c t;
     1/2,1,0,0]
```

**def** `ChatgptAudit.Optical043.opticalJacobiFrameInverse`

> An inverse on the domain where the two Jacobi factors do not vanish.

```lean
def opticalJacobiFrameInverse (a c t : ℝ) : Tensor4 :=
  !![1,0,0,1;
     -1/2,0,0,1/2;
     0,1/jacobiOscillator a t,0,0;
     0,0,1/jacobiOscillator c t,0]
```

**theorem** `ChatgptAudit.Optical043.optical_frame_first_column` (proof elided · prova elidida)

```lean
theorem optical_frame_first_column (a c t : ℝ) :
    ∀ r, opticalJacobiFrame a c t r 0=centralNullDirection r := …
```

**theorem** `ChatgptAudit.Optical043.optical_frame_columns` (proof elided · prova elidida)

```lean
theorem optical_frame_columns (a c t : ℝ) :
    screenColumns (opticalJacobiFrame a c t)=geometricJacobiColumns a c t := …
```

**theorem** `ChatgptAudit.Optical043.optical_frame_right_inverse` (proof elided · prova elidida)

```lean
theorem optical_frame_right_inverse (a c t : ℝ)
    (ha : jacobiOscillator a t≠0) (hc : jacobiOscillator c t≠0) :
    opticalJacobiFrame a c t*opticalJacobiFrameInverse a c t=1 := …
```

**theorem** `ChatgptAudit.Optical043.optical_frame_gram` (proof elided · prova elidida)

```lean
theorem optical_frame_gram (a c t : ℝ) :
    (opticalJacobiFrame a c t)ᵀ*
      frameMetricField (waveSolder a c) (centralNullCurve t)*opticalJacobiFrame a c t=
      nullScreenGram (screenGram (frameMetricField (waveSolder a c) (centralNullCurve t))
        (geometricJacobiColumns a c t)) := …
```

**theorem** `ChatgptAudit.Optical043.optical_frame_preserves_null_pairing` (proof elided · prova elidida)

```lean
theorem optical_frame_preserves_null_pairing (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (t : ℝ) (ht : centralNullCurve t∈opticalCongruenceDomain a c) :
    ((opticalJacobiFrame a c t)ᵀ*
      frameMetricField (waveSolder a c) (centralNullCurve t)*
      covariantVectorGradient
        (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
        (opticalNullVelocity a c) (centralNullCurve t)*
      opticalJacobiFrame a c t) 0 1=0 := …
```

**def** `ChatgptAudit.Optical043.opticalScreenCertificate`

> This is a certificate for the specified columns, not an abstract choice of screen.

```lean
def opticalScreenCertificate (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (t : ℝ) (ht : centralNullCurve t∈opticalCongruenceDomain a c) :
    NullScreenAt (frameMetricField (waveSolder a c) (centralNullCurve t))
      (covariantVectorGradient
        (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
        (opticalNullVelocity a c) (centralNullCurve t))
      (opticalNullVelocity a c (centralNullCurve t)) (geometricJacobiColumns a c t) := …
```

**theorem** `ChatgptAudit.Optical043.optical_screen_transport` (proof elided · prova elidida)

> The first-order screen transport is established for the actual Jacobi fields,
> using the covariant gradient of the neighborhood congruence.

```lean
theorem optical_screen_transport (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (t : ℝ) (ht : centralNullCurve t∈opticalCongruenceDomain a c) :
    HasMatrixDerivAt (geometricJacobiColumns a c)
      ((covariantVectorGradient
          (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
          (opticalNullVelocity a c) (centralNullCurve t)-
        connectionAlong (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
          (centralNullCurve t) (opticalNullVelocity a c (centralNullCurve t)))*
        geometricJacobiColumns a c t) t := …
```

**def** `ChatgptAudit.Optical043.opticalGeometricScreen`

> The curve and screen columns are the functions already constructed in stage036.

```lean
def opticalGeometricScreen (a c : ℝ) (ha : 0≤a) (hc : 0≤c) :
    GeometricScreenAlong (frameMetricField (waveSolder a c))
      (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
      (opticalNullVelocity a c) centralNullCurve where …
```

**theorem** `ChatgptAudit.Optical043.optical_geometric_screen_initial_gram` (proof elided · prova elidida)

```lean
theorem optical_geometric_screen_initial_gram (a c : ℝ) (ha : 0≤a) (hc : 0≤c) :
    screenGram (frameMetricField (waveSolder a c) 0)
      ((opticalGeometricScreen a c ha hc).vectors 0)= -1 := …
```

**theorem** `ChatgptAudit.Optical043.optical_geometric_area_rate` (proof elided · prova elidida)

> The area rate follows from the existing geometric transport theorem.
> No heat, entropy, matter coupling, or Clausius condition is used.

```lean
theorem optical_geometric_area_rate (a c : ℝ) (ha : 0≤a) (hc : 0≤c) :
    ∀ᶠ t in 𝓝[<] (0:ℝ),
      HasDerivAt
        (inducedArea (frameMetricField (waveSolder a c)) centralNullCurve
          (geometricJacobiColumns a c))
        (vectorExpansion
          (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
          (opticalNullVelocity a c) (centralNullCurve t)*
          inducedArea (frameMetricField (waveSolder a c)) centralNullCurve
            (geometricJacobiColumns a c) t) t := …
```

**def** `ChatgptAudit.Optical043.opticalEquilibriumScreen`

> An actual equilibrium screen for the specified plane-wave geometry.
> The constructor has no state, matter, entropy, heat, or matching parameter.

```lean
def opticalEquilibriumScreen (a c : ℝ) (ha : 0≤a) (hc : 0≤c) :
    EquilibriumScreenData univ (frameMetricField (waveSolder a c))
      (frameLeviCivita (waveSolder a c) (waveInverseSolder a c))
      0 centralNullDirection where …
```

**theorem** `ChatgptAudit.Optical043.optical_equilibrium_curve` (proof elided · prova elidida)

```lean
theorem optical_equilibrium_curve (a c : ℝ) (ha : 0≤a) (hc : 0≤c) :
    (opticalEquilibriumScreen a c ha hc).curve=centralNullCurve := …
```

**theorem** `ChatgptAudit.Optical043.optical_equilibrium_columns` (proof elided · prova elidida)

```lean
theorem optical_equilibrium_columns (a c : ℝ) (ha : 0≤a) (hc : 0≤c) :
    (opticalEquilibriumScreen a c ha hc).screen.vectors=geometricJacobiColumns a c := …
```

**theorem** `ChatgptAudit.Optical043.optical_equilibrium_velocity_central` (proof elided · prova elidida)

```lean
theorem optical_equilibrium_velocity_central (a c : ℝ) (ha : 0≤a) (hc : 0≤c) (t : ℝ) :
    (opticalEquilibriumScreen a c ha hc).velocity
      ((opticalEquilibriumScreen a c ha hc).curve t)=centralNullDirection := …
```

**theorem** `ChatgptAudit.Optical043.optical_equilibrium_area` (proof elided · prova elidida)

```lean
theorem optical_equilibrium_area (a c : ℝ) (ha : 0≤a) (hc : 0≤c) (t : ℝ) :
    inducedArea (frameMetricField (waveSolder a c))
      (opticalEquilibriumScreen a c ha hc).curve
      (opticalEquilibriumScreen a c ha hc).screen.vectors t=geometricJacobiArea a c t := …
```

### `TGLExt.OpticalHeatClausius` · v330 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OpticalHeatClausius.lean)

**def** `ChatgptAudit.Heat041.opticalClausiusDefect`

> Finite heat-area residual for the explicit Jacobi-screen flux integral.

```lean
def opticalClausiusDefect (a c rate mass eta t : ℝ) : ℝ :=
  opticalHeat a c rate mass t -
    (rate/(2*Real.pi))*eta*(geometricJacobiArea a c t-1)
```

**theorem** `ChatgptAudit.Heat041.optical_clausius_quartic_limit` (proof elided · prova elidida)

> Quadratic matter-curvature matching is an explicit input, not derived here.

```lean
theorem optical_clausius_quartic_limit (a c rate mass eta : ℝ)
    (ha : 0≤a) (hc : 0≤c) (hmatch : eta*(a+c)=2*Real.pi*mass) :
    Tendsto (fun t : ℝ => opticalClausiusDefect a c rate mass eta t/t^4)
      (𝓝[≠] 0) (𝓝 (rate*eta*(a^2+c^2)/(24*Real.pi))) := …
```

**theorem** `ChatgptAudit.Heat041.optical_clausius_quadratic_zero` (proof elided · prova elidida)

> The fourth-order defect does not spoil the already established quadratic balance.

```lean
theorem optical_clausius_quadratic_zero (a c rate mass eta : ℝ)
    (ha : 0≤a) (hc : 0≤c) (hmatch : eta*(a+c)=2*Real.pi*mass) :
    Tendsto (fun t : ℝ => opticalClausiusDefect a c rate mass eta t/t^2)
      (𝓝[≠] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Heat041.optical_clausius_coefficient_positive` (proof elided · prova elidida)

```lean
theorem optical_clausius_coefficient_positive (a c rate eta : ℝ)
    (hrate : 0<rate) (heta : 0<eta)
    (hcurvature : 0<a+c) :
    0<rate*eta*(a^2+c^2)/(24*Real.pi) := …
```

**theorem** `ChatgptAudit.Heat041.optical_clausius_not_eventually_exact` (proof elided · prova elidida)

> Exact finite Clausius equality fails locally; this is not a no-go for its infinitesimal form.

```lean
theorem optical_clausius_not_eventually_exact (a c rate mass eta : ℝ)
    (ha : 0≤a) (hc : 0≤c) (hrate : 0<rate) (heta : 0<eta)
    (hcurvature : 0<a+c) (hmatch : eta*(a+c)=2*Real.pi*mass) :
    ¬ ∀ᶠ t in 𝓝[≠] (0:ℝ),
      opticalHeat a c rate mass t =
        (rate/(2*Real.pi))*eta*(geometricJacobiArea a c t-1) := …
```

**theorem** `ChatgptAudit.Heat041.optical_clausius_eventually_positive` (proof elided · prova elidida)

```lean
theorem optical_clausius_eventually_positive (a c rate mass eta : ℝ)
    (ha : 0≤a) (hc : 0≤c) (hrate : 0<rate) (heta : 0<eta)
    (hcurvature : 0<a+c) (hmatch : eta*(a+c)=2*Real.pi*mass) :
    ∀ᶠ t in 𝓝[≠] (0:ℝ), 0<opticalClausiusDefect a c rate mass eta t := …
```

**theorem** `ChatgptAudit.Heat041.optical_clausius_rs_quartic_limit` (proof elided · prova elidida)

```lean
theorem optical_clausius_rs_quartic_limit (r s rate mass eta : ℝ)
    (hs : |s|<r/2) (hmatch : eta*r=2*Real.pi*mass) :
    Tendsto (fun t : ℝ =>
      opticalClausiusDefect (r/2+s) (r/2-s) rate mass eta t/t^4)
      (𝓝[≠] 0) (𝓝 ((rate*eta/(2*Real.pi))*(r^2/24+s^2/6))) := …
```

**theorem** `ChatgptAudit.Heat041.isotropic_unit_control` (proof elided · prova elidida)

```lean
theorem isotropic_unit_control :
    Tendsto (fun t : ℝ => opticalClausiusDefect 1 1 1 1 Real.pi t/t^4)
      (𝓝[≠] 0) (𝓝 (1/12:ℝ)) := …
```

**theorem** `ChatgptAudit.Heat041.flat_zero_control` (proof elided · prova elidida)

```lean
theorem flat_zero_control (rate eta t : ℝ) :
    opticalClausiusDefect 0 0 rate 0 eta t = 0 := …
```

**theorem** `ChatgptAudit.Heat041.flat_matching_forces_zero_mass` (proof elided · prova elidida)

```lean
theorem flat_matching_forces_zero_mass (eta mass : ℝ)
    (hmatch : eta*((0:ℝ)+0)=2*Real.pi*mass) : mass=0 := …
```

### `TGLExt.OpticalHeatFlow` · v330 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OpticalHeatFlow.lean)

**theorem** `ChatgptAudit.Heat041.primitive_quartic_limit` (proof elided · prova elidida)

> A fourth-order primitive limit from an actual derivative, on both sides of zero.

```lean
theorem primitive_quartic_limit (flux primitive : ℝ → ℝ) (coefficient : ℝ)
    (hderiv : ∀ᶠ t in 𝓝[≠] (0:ℝ), HasDerivAt primitive (flux t) t)
    (hcontinuous : ContinuousAt primitive 0) (hzero : primitive 0 = 0)
    (hflux : Tendsto (fun t => flux t / t^3) (𝓝[≠] 0) (𝓝 coefficient)) :
    Tendsto (fun t => primitive t / t^4) (𝓝[≠] 0) (𝓝 (coefficient / 4)) := …
```

**theorem** `ChatgptAudit.Heat041.geometric_area_continuous` (proof elided · prova elidida)

```lean
theorem geometric_area_continuous (a c : ℝ) : Continuous (geometricJacobiArea a c) := …
```

**def** `ChatgptAudit.Heat041.opticalHeatFlux`

> Flux evaluated on the actual Jacobi screen. This does not construct EquilibriumScreenData.

```lean
def opticalHeatFlux (a c rate mass t : ℝ) : ℝ :=
  -rate*t*mass*geometricJacobiArea a c t
```

**theorem** `ChatgptAudit.Heat041.optical_heat_flux_geometric` (proof elided · prova elidida)

```lean
theorem optical_heat_flux_geometric (a c rate mass t : ℝ) :
    opticalHeatFlux a c rate mass t =
      -rate*t*tensorQuad (waveMatter a c mass (centralNullCurve t)) centralNullDirection *
        inducedArea (frameMetricField (waveSolder a c)) centralNullCurve
          (geometricJacobiColumns a c) t := …
```

**theorem** `ChatgptAudit.Heat041.optical_heat_flux_continuous` (proof elided · prova elidida)

```lean
theorem optical_heat_flux_continuous (a c rate mass : ℝ) :
    Continuous (opticalHeatFlux a c rate mass) := …
```

**def** `ChatgptAudit.Heat041.opticalHeat`

```lean
def opticalHeat (a c rate mass t : ℝ) : ℝ :=
  ∫ u in (0:ℝ)..t, opticalHeatFlux a c rate mass u
```

**theorem** `ChatgptAudit.Heat041.optical_heat_derivative` (proof elided · prova elidida)

```lean
theorem optical_heat_derivative (a c rate mass t : ℝ) :
    HasDerivAt (opticalHeat a c rate mass) (opticalHeatFlux a c rate mass t) t := …
```

**theorem** `ChatgptAudit.Heat041.optical_heat_continuous` (proof elided · prova elidida)

```lean
theorem optical_heat_continuous (a c rate mass : ℝ) :
    Continuous (opticalHeat a c rate mass) := …
```

**theorem** `ChatgptAudit.Heat041.optical_heat_zero` (proof elided · prova elidida)

```lean
theorem optical_heat_zero (a c rate mass : ℝ) : opticalHeat a c rate mass 0 = 0 := …
```

**theorem** `ChatgptAudit.Heat041.geometric_area_quadratic_limit` (proof elided · prova elidida)

```lean
theorem geometric_area_quadratic_limit (a c : ℝ) (ha : 0≤a) (hc : 0≤c) :
    Tendsto (fun t : ℝ => (geometricJacobiArea a c t-1)/t^2)
      (𝓝[≠] 0) (𝓝 (-(a+c)/2)) := …
```

**theorem** `ChatgptAudit.Heat041.optical_corrected_heat_derivative` (proof elided · prova elidida)

```lean
theorem optical_corrected_heat_derivative (a c rate mass t : ℝ) :
    HasDerivAt (fun u => opticalHeat a c rate mass u+rate*mass*u^2/2)
      (-rate*mass*t*(geometricJacobiArea a c t-1)) t := …
```

**theorem** `ChatgptAudit.Heat041.optical_corrected_flux_cubic_limit` (proof elided · prova elidida)

```lean
theorem optical_corrected_flux_cubic_limit (a c rate mass : ℝ)
    (ha : 0≤a) (hc : 0≤c) :
    Tendsto (fun t : ℝ => (-rate*mass*t*(geometricJacobiArea a c t-1))/t^3)
      (𝓝[≠] 0) (𝓝 (rate*mass*(a+c)/2)) := …
```

**theorem** `ChatgptAudit.Heat041.optical_heat_quartic_limit` (proof elided · prova elidida)

> Effective fourth-order coefficient of the integral, without prescribing heat by Clausius.

```lean
theorem optical_heat_quartic_limit (a c rate mass : ℝ) (ha : 0≤a) (hc : 0≤c) :
    Tendsto (fun t : ℝ => (opticalHeat a c rate mass t+rate*mass*t^2/2)/t^4)
      (𝓝[≠] 0) (𝓝 (rate*mass*(a+c)/8)) := …
```

**theorem** `ChatgptAudit.Heat041.optical_heat_zero_mass` (proof elided · prova elidida)

```lean
theorem optical_heat_zero_mass (a c rate t : ℝ) :
    opticalHeat a c rate 0 t = 0 := …
```

