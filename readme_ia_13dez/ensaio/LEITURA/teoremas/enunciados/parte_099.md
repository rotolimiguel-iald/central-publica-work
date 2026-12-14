<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 99 of 138 · parte 99 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_098.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_100.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.F1Fecho394.ScreenPoincareCovarianceR2` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScreenPoincareCovarianceR2.lean)

> Translation covariance and the existing longitudinal boost are realized by
>  the actual transverse cocycle, on the same H1.

**theorem** `F1Fecho.OrbitalScreen.transverseUnitary_U1` (proof elided · prova elidida)

```lean
theorem transverseUnitary_U1 (L : generatedLorentz) (a : Fin 4 → ℝ) (f : H1) :
    transverseUnitary L (U1 a f)=U1 (L.val.val.mulVec a) (transverseUnitary L f) := …
```

**def** `F1Fecho.OrbitalScreen.transversePoincareH1`

```lean
def transversePoincareH1 (a : Fin 4 → ℝ) (L : generatedLorentz) : H1≃ₗᵢ[ℂ]H1 :=
  (transverseUnitary L).trans (U1 a)
```

**theorem** `F1Fecho.OrbitalScreen.transversePoincareH1_mul` (proof elided · prova elidida)

```lean
theorem transversePoincareH1_mul (a b : Fin 4 → ℝ) (L M : generatedLorentz) (f : H1) :
    transversePoincareH1 (a+L.val.val.mulVec b) (L*M) f=
      transversePoincareH1 a L (transversePoincareH1 b M f) := …
```

**theorem** `F1Fecho.OrbitalScreen.screen_boost` (proof elided · prova elidida)

```lean
theorem screen_boost (s : ℝ) (y : MomentumCoordinates) (j : Fin 2) :
    wedgeBoostMap s (screen y j)=screen (coordinateShift s y) j := …
```

**theorem** `F1Fecho.OrbitalScreen.coefficientMatrix_boost` (proof elided · prova elidida)

```lean
theorem coefficientMatrix_boost (s : ℝ) (y : MomentumCoordinates) (hy : y.1≠0) :
    coefficientMatrix (lorentzLinear (theBoost s)) y (coordinateShift s y)=1 := …
```

**theorem** `F1Fecho.OrbitalScreen.inverseChart_coordinateBoost` (proof elided · prova elidida)

```lean
theorem inverseChart_coordinateBoost (s : ℝ) (p : MomentumCoordinates) (hp : p.1≠0) :
    inverseRapidityChart 0 (coordinateBoost 0 s p)=coordinateShift s (inverseRapidityChart 0 p) := …
```

**theorem** `F1Fecho.OrbitalScreen.transportMatrix_boost_ae` (proof elided · prova elidida)

```lean
theorem transportMatrix_boost_ae (s : ℝ) :
    transportMatrix (generatedBoost s)=ᵐ[orbitalMeasure 0] fun _ => 1 := …
```

**theorem** `F1Fecho.OrbitalScreen.transverseUnitary_boost` (proof elided · prova elidida)

```lean
theorem transverseUnitary_boost (s : ℝ) (f : H1) :
    transverseUnitary (generatedBoost s) f=B0 s f := …
```

### `TGLExt.F1Fecho394.ScreenStrongContinuityR6` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScreenStrongContinuityR6.lean)

> Strong continuity of the actual transverse representation.

**instance** `F1Fecho.OrbitalScreen.generatedLorentzFirstCountable`

```lean
instance generatedLorentzFirstCountable : FirstCountableTopology generatedLorentz := by
  letI : FirstCountableTopology TGLExt.LorentzGrp := by
    change @FirstCountableTopology {A : Fin 4 → Fin 4 → ℝ // TGLExt.IsLorentz A}
      (TopologicalSpace.induced Subtype.val Pi.topologicalSpace)
    infer_instance
  exact TopologicalSpace.firstCountableTopology_induced generatedLorentz TGLExt.LorentzGrp
    (fun L : generatedLorentz => L.val)
```

**theorem** `F1Fecho.OrbitalScreen.transverseUnitary_strongly_continuous` (proof elided · prova elidida)

```lean
theorem transverseUnitary_strongly_continuous (f : H1) :
    Continuous (fun L : generatedLorentz => transverseUnitary L f) := …
```

### `TGLExt.F1Fecho394.ScreenTransportContinuityR5` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/ScreenTransportContinuityR5.lean)

> Pointwise continuity of the actual screen cocycle away from its null chart axis.

**theorem** `F1Fecho.OrbitalScreen.transverseMass_continuous` (proof elided · prova elidida)

```lean
@[fun_prop] theorem transverseMass_continuous (m : ℝ) : Continuous (transverseMass m) := …
```

**theorem** `F1Fecho.OrbitalScreen.screen_continuousAt` (proof elided · prova elidida)

```lean
theorem screen_continuousAt (i : Fin 2) (x : MomentumCoordinates) (hx : x.1 ≠ 0) :
    ContinuousAt (fun y => screen y i) x := …
```

**theorem** `F1Fecho.OrbitalScreen.inverseRapidityChart_continuousAt` (proof elided · prova elidida)

```lean
theorem inverseRapidityChart_continuousAt (p : MomentumCoordinates) (hp : p.1 ≠ 0) :
    ContinuousAt (inverseRapidityChart 0) p := …
```

**theorem** `F1Fecho.OrbitalScreen.inverseShell_continuous` (proof elided · prova elidida)

```lean
theorem inverseShell_continuous (p : MomentumCoordinates) :
    Continuous (fun L : generatedLorentz => shellAction (L⁻¹).val p) := …
```

**theorem** `F1Fecho.OrbitalScreen.transportMatrix_continuousAt` (proof elided · prova elidida)

```lean
theorem transportMatrix_continuousAt (L : generatedLorentz) (p : MomentumCoordinates)
    (hq : (shellAction (L⁻¹).val p).1 ≠ 0) :
    ContinuousAt (fun M : generatedLorentz => transportMatrix M p) L := …
```

**theorem** `F1Fecho.OrbitalScreen.transportMatrix_continuousAt_ae` (proof elided · prova elidida)

```lean
theorem transportMatrix_continuousAt_ae (L : generatedLorentz) :
    ∀ᵐ p ∂orbitalMeasure 0, ContinuousAt (fun M : generatedLorentz => transportMatrix M p) L := …
```

### `TGLExt.F1Fecho394.SmoothCompactGraphExtensionR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SmoothCompactGraphExtensionR1.lean)

> Constructive compact smooth extension from a graph. The graph function
> need only be continuous: a time cutoff is one on the compact energy image.

**theorem** `F1Fecho.SmoothGraphExtension.exists_extension` (proof elided · prova elidida)

```lean
theorem exists_extension (h : E→V) (hh : ContDiff ℝ ∞ h)
    (hc : HasCompactSupport h) (e : E→ℝ) (he : Continuous e) :
    ∃ F : ℝ×E→V, ContDiff ℝ ∞ F ∧ HasCompactSupport F ∧
      ∀y,F (e y,y)=h y := …
```

### `TGLExt.F1Fecho394.SmoothLinearMomentumCutoffR3` · v406 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SmoothLinearMomentumCutoffR3.lean)

> Smooth cutoff away from the kernel of an actual continuous linear map.
> The kernel must have measure zero, which is an explicit measure hypothesis;
> no approximation or invariant gauge class is assumed. This generalizes the
> proved origin cutoff by composing its bump with the map.

**def** `F1Fecho.SmoothLinearMomentumCutoff.bump`

```lean
def bump : ContDiffBump (0:Z) := ⟨1,2,by norm_num,by norm_num⟩
```

**def** `F1Fecho.SmoothLinearMomentumCutoff.cut`

```lean
def cut (g : E→V) (n : ℕ) (x : E) : V :=
  (1-(bump : ContDiffBump (0:Z)) (((n:ℝ)+1) • L x)) • g x
```

**theorem** `F1Fecho.SmoothLinearMomentumCutoff.cut_smooth` (proof elided · prova elidida)

```lean
theorem cut_smooth (g : E→V) (hg : ContDiff ℝ ∞ g) (n : ℕ) :
    ContDiff ℝ ∞ (cut L g n) := …
```

**theorem** `F1Fecho.SmoothLinearMomentumCutoff.cut_compact` (proof elided · prova elidida)

```lean
theorem cut_compact (g : E→V) (hg : HasCompactSupport g) (n : ℕ) :
    HasCompactSupport (cut L g n) := …
```

**theorem** `F1Fecho.SmoothLinearMomentumCutoff.cut_near_zero` (proof elided · prova elidida)

```lean
theorem cut_near_zero (g : E→V) (n : ℕ) :
    ∃ε : ℝ,0<ε ∧ ∀x : E,‖L x‖≤ε→cut L g n x=0 := …
```

**theorem** `F1Fecho.SmoothLinearMomentumCutoff.cut_norm_le` (proof elided · prova elidida)

```lean
theorem cut_norm_le (g : E→V) (n : ℕ) (x : E) : ‖cut L g n x‖≤‖g x‖ := …
```

**theorem** `F1Fecho.SmoothLinearMomentumCutoff.cut_eventually_eq` (proof elided · prova elidida)

```lean
theorem cut_eventually_eq (g : E→V) (x : E) (hx : L x≠0) :
    (fun n : ℕ=>cut L g n x)=ᶠ[atTop] fun _=>g x := …
```

**theorem** `F1Fecho.SmoothLinearMomentumCutoff.l2_integral_norm_sq` (proof elided · prova elidida)

```lean
theorem l2_integral_norm_sq (u : Lp V 2 μ) : (∫x,‖u x‖^2 ∂μ)=‖u‖^2 := …
```

**def** `F1Fecho.SmoothLinearMomentumCutoff.cutLp`

```lean
def cutLp (g : E→V) (hg : ContDiff ℝ ∞ g) (hc : HasCompactSupport g) (n : ℕ) :
    Lp V 2 μ := ((cut_smooth L g hg n).continuous.memLp_of_hasCompactSupport
      (cut_compact L g hc n)).toLp (cut L g n)
```

**theorem** `F1Fecho.SmoothLinearMomentumCutoff.cutLp_tendsto` (proof elided · prova elidida)

```lean
theorem cutLp_tendsto (g : E→V) (hg : ContDiff ℝ ∞ g) (hc : HasCompactSupport g)
    (hL : ∀ᵐ x ∂μ,L x≠0) :
    Tendsto (cutLp L μ g hg hc) atTop
      (𝓝 ((hg.continuous.memLp_of_hasCompactSupport hc : MemLp g 2 μ).toLp g)) := …
```

**def** `F1Fecho.SmoothLinearMomentumCutoff.AwaySmoothCompactProfile`

```lean
def AwaySmoothCompactProfile (h : Lp V 2 μ) : Prop :=
  ∃g : E→V,h=ᵐ[μ]g ∧ HasCompactSupport g ∧ ContDiff ℝ ∞ g ∧
    ∃ε : ℝ,0<ε ∧ ∀x : E,‖L x‖≤ε→g x=0
```

**theorem** `F1Fecho.SmoothLinearMomentumCutoff.awaySmoothCompactProfile_dense` (proof elided · prova elidida)

```lean
theorem awaySmoothCompactProfile_dense (hL : ∀ᵐ x ∂μ,L x≠0) :
    Dense {h : Lp V 2 μ | AwaySmoothCompactProfile L μ h} := …
```

### `TGLExt.F1Fecho394.SmoothScreenDualTensorR5` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SmoothScreenDualTensorR5.lean)

> The explicit inverse tensor is smooth for smooth profiles vanishing near
> the gauge axis, and retains compact support. No spacetime extension is assumed.

**theorem** `F1Fecho.MaxwellGlobal.transverseMass_contDiffAt` (proof elided · prova elidida)

```lean
theorem transverseMass_contDiffAt (y : MomentumCoordinates) (hy : y.1≠0) :
    ContDiffAt ℝ ∞ (fun p : MomentumCoordinates=>transverseMass 0 p.1) y := …
```

**theorem** `F1Fecho.MaxwellGlobal.screenRatio_smooth` (proof elided · prova elidida)

```lean
theorem screenRatio_smooth (g : MomentumCoordinates→Fin 2→ℂ)
    (hg : ContDiff ℝ ∞ g) (ε : ℝ) (hε : 0<ε)
    (hv : ∀y : MomentumCoordinates, ‖y.1‖≤ε → g y=0) (j : Fin 2) :
    ContDiff ℝ ∞ (fun y=>g y j/(transverseMass 0 y.1 : ℂ)) := …
```

**theorem** `F1Fecho.MaxwellGlobal.screenDualProfile_smooth` (proof elided · prova elidida)

```lean
theorem screenDualProfile_smooth (g : MomentumCoordinates→Fin 2→ℂ)
    (hg : ContDiff ℝ ∞ g) (ε : ℝ) (hε : 0<ε)
    (hv : ∀y : MomentumCoordinates, ‖y.1‖≤ε → g y=0) :
    ContDiff ℝ ∞ (fun y μ ν=>screenDualTensor y.1 (g y) μ ν) := …
```

**theorem** `F1Fecho.MaxwellGlobal.screenDualProfile_compact` (proof elided · prova elidida)

```lean
theorem screenDualProfile_compact (g : MomentumCoordinates→Fin 2→ℂ)
    (hc : HasCompactSupport g) :
    HasCompactSupport (fun y μ ν=>screenDualTensor y.1 (g y) μ ν) := …
```

### `TGLExt.F1Fecho394.SpacelikeAxisRotationR2` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SpacelikeAxisRotationR2.lean)

> A spacelike vector can be sent into the right wedge by an actual spatial
> orthogonal map. This may include parity; no proper-rotation claim is made.

**theorem** `F1Fecho.SpacelikeGeometry.spatial_axis_norm` (proof elided · prova elidida)

```lean
theorem spatial_axis_norm (r:ℝ) : ‖spatialChart (![0,0],r)‖=|r| := …
```

**theorem** `F1Fecho.SpacelikeGeometry.spatial_axis_rotation` (proof elided · prova elidida)

```lean
theorem spatial_axis_rotation (z:V) :
    ∃Q:Spatial≃ₗᵢ[ℝ]Spatial,
      spatialSpacetime Q z=![z 0,‖spacetimeSpatial z‖,0,0] := …
```

**theorem** `F1Fecho.SpacelikeGeometry.spacelike_spatial_norm` (proof elided · prova elidida)

```lean
theorem spacelike_spatial_norm (z:V) (hz:minkowskiSq z<0) :
    |z 0|<‖spacetimeSpatial z‖ := …
```

**theorem** `F1Fecho.SpacelikeGeometry.spacelike_rotates_into_rightWedge` (proof elided · prova elidida)

```lean
theorem spacelike_rotates_into_rightWedge (z:V) (hz:minkowskiSq z<0) :
    ∃Q:Spatial≃ₗᵢ[ℝ]Spatial,spatialSpacetime Q z∈rightWedge := …
```

### `TGLExt.F1Fecho394.SpacelikeOpenClosureR5` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SpacelikeOpenClosureR5.lean)

> Strict spacelike separation extends to the closure of one region when
> the other remains open. It does not assert strict separation of both closures.
> The proof perturbs the second point in both time directions.

**abbrev** `F1Fecho.SpacelikeGeometry.V`

```lean
abbrev V := Fin 4→ℝ
```

**def** `F1Fecho.SpacelikeGeometry.timeUnit`

```lean
def timeUnit : V := ![1,0,0,0]
```

**theorem** `F1Fecho.SpacelikeGeometry.continuous_minkowskiSq` (proof elided · prova elidida)

```lean
theorem continuous_minkowskiSq : Continuous minkowskiSq := …
```

**theorem** `F1Fecho.SpacelikeGeometry.weak_spacelike_closure_left` (proof elided · prova elidida)

```lean
theorem weak_spacelike_closure_left (A B:Set V) (h:SpacelikeSep A B)
    {x:V} (hx:x∈closure A) {y:V} (hy:y∈B) : minkowskiSq (x-y)≤0 := …
```

**theorem** `F1Fecho.SpacelikeGeometry.spacelike_closure_left_of_open` (proof elided · prova elidida)

```lean
theorem spacelike_closure_left_of_open (A B:Set V) (h:SpacelikeSep A B)
    (hB:IsOpen B) : SpacelikeSep (closure A) B := …
```

### `TGLExt.F1Fecho394.SpacelikePairNeighborhoodR2` · v406 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SpacelikePairNeighborhoodR2.lean)

> Open neighborhoods, not only points, fit into the opposite wedges supplied
> by the spacelike-pair construction. This is the local geometric input for
> partitioning compact physical test supports.

**def** `F1Fecho.SpacelikeGeometry.frameMap`

```lean
def frameMap (L : generatedLorentz) (m : V) (z : V) : V := lorentzLinear L.val (z-m)
```

**def** `F1Fecho.SpacelikeGeometry.frameRightRegion`

```lean
def frameRightRegion (L : generatedLorentz) (m : V) : Set V :=
  frameMap L m ⁻¹' rightWedge
```

**def** `F1Fecho.SpacelikeGeometry.frameLeftRegion`

```lean
def frameLeftRegion (L : generatedLorentz) (m : V) : Set V :=
  frameMap L m ⁻¹' leftWedge
```

**theorem** `F1Fecho.SpacelikeGeometry.frameMap_continuous` (proof elided · prova elidida)

```lean
theorem frameMap_continuous (L : generatedLorentz) (m : V) : Continuous (frameMap L m) := …
```

**theorem** `F1Fecho.SpacelikeGeometry.frameRightRegion_open` (proof elided · prova elidida)

```lean
theorem frameRightRegion_open (L : generatedLorentz) (m : V) : IsOpen (frameRightRegion L m) := …
```

**theorem** `F1Fecho.SpacelikeGeometry.frameLeftRegion_open` (proof elided · prova elidida)

```lean
theorem frameLeftRegion_open (L : generatedLorentz) (m : V) : IsOpen (frameLeftRegion L m) := …
```

**theorem** `F1Fecho.SpacelikeGeometry.spacelike_pair_opposite_neighborhoods` (proof elided · prova elidida)

```lean
theorem spacelike_pair_opposite_neighborhoods (x y : V) (hxy : minkowskiSq (x-y)<0) :
    ∃ L : generatedLorentz, ∃ m : V, ∃ r s : ℝ,
      0<r ∧ 0<s ∧ Metric.ball x r ⊆ frameRightRegion L m ∧
        Metric.ball y s ⊆ frameLeftRegion L m := …
```

### `TGLExt.F1Fecho394.SpacelikePairWedgesR2` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SpacelikePairWedgesR2.lean)

> Pointwise spacelike separation admits a common spatial change of frame
> and a midpoint translation into opposite wedges. Arbitrary sets are not
> claimed to fit in a single pair of wedges.

**def** `F1Fecho.SpacelikeGeometry.leftWedge`

```lean
def leftWedge : Set V := {z | |z 0| < -z 1}
```

**theorem** `F1Fecho.SpacelikeGeometry.half_rightWedge` (proof elided · prova elidida)

```lean
theorem half_rightWedge (z:V) (hz:z∈rightWedge) : (1/2:ℝ) • z∈rightWedge := …
```

**theorem** `F1Fecho.SpacelikeGeometry.neg_rightWedge` (proof elided · prova elidida)

```lean
theorem neg_rightWedge (z:V) (hz:z∈rightWedge) : -z∈leftWedge := …
```

**theorem** `F1Fecho.SpacelikeGeometry.spacelike_pair_opposite_wedges` (proof elided · prova elidida)

```lean
theorem spacelike_pair_opposite_wedges (x y:V) (hxy:minkowskiSq (x-y)<0) :
    ∃L:generatedLorentz,∃m:V,
      lorentzLinear L.val (x-m)∈rightWedge ∧
      lorentzLinear L.val (y-m)∈leftWedge := …
```

### `TGLExt.F1Fecho394.SpacetimeLorentzFourierR3` · v406 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SpacetimeLorentzFourierR3.lean)

> The already constructed Lorentz matrices act on the actual Euclidean
> coordinate model used by Schwartz tensors. Haar volume and the positive
> angular Fourier pairing are transported explicitly. No net covariance is
> inferred from this scalar change-of-variables lemma.

**def** `F1Fecho.SpacetimeLorentz.coordinateEquiv`

```lean
def coordinateEquiv : Spacetime ≃ₗ[ℝ] (Fin 4→ℝ) := WithLp.linearEquiv 2 ℝ _
```

**def** `F1Fecho.SpacetimeLorentz.lorentzEquiv`

```lean
def lorentzEquiv (L:LorentzGrp) : (Fin 4→ℝ) ≃ₗ[ℝ] (Fin 4→ℝ) where
  toFun := L.val.mulVec
  map_add' := Matrix.mulVec_add L.val
  map_smul' c x := by simp [Matrix.mulVec_smul]
  invFun := lorentzLinear L⁻¹
  left_inv x := by
    change L⁻¹.val.mulVec (L.val.mulVec x)=x
    rw [Matrix.mulVec_mulVec,←lorentzGrp_mul_val,inv_mul_cancel,lorentzGrp_one_val,Matrix.one_mulVec]
  right_inv x := by
    change L.val.mulVec (L⁻¹.val.mulVec x)=x
    rw [Matrix.mulVec_mulVec,←lorentzGrp_mul_val,mul_inv_cancel,lorentzGrp_one_val,Matrix.one_mulVec]
```

**def** `F1Fecho.SpacetimeLorentz.action`

```lean
def action (L:LorentzGrp) : Spacetime ≃L[ℝ] Spacetime :=
  ((coordinateEquiv.trans (lorentzEquiv L)).trans coordinateEquiv.symm).toContinuousLinearEquiv
```

**theorem** `F1Fecho.SpacetimeLorentz.action_apply` (proof elided · prova elidida)

```lean
theorem action_apply (L:LorentzGrp) (x:Spacetime) :
    (fun i=>action L x i)=L.val.mulVec (fun i=>x i) := …
```

**theorem** `F1Fecho.SpacetimeLorentz.action_det` (proof elided · prova elidida)

```lean
theorem action_det (L:LorentzGrp) :
    LinearMap.det (action L).toLinearMap=L.val.det := …
```

**theorem** `F1Fecho.SpacetimeLorentz.action_measurePreserving` (proof elided · prova elidida)

```lean
theorem action_measurePreserving (L:LorentzGrp) :
    MeasurePreserving (action L) volume volume := …
```

**theorem** `F1Fecho.SpacetimeLorentz.pairing_action` (proof elided · prova elidida)

```lean
theorem pairing_action (L:LorentzGrp) (x p:Spacetime) :
    orbitPairing (fun i=>action L x i) (fun i=>action L p i)=
      orbitPairing (fun i=>x i) (fun i=>p i) := …
```

**theorem** `F1Fecho.SpacetimeLorentz.pairing_transfer` (proof elided · prova elidida)

```lean
theorem pairing_transfer (L:LorentzGrp) (x p:Spacetime) :
    orbitPairing (fun i=>action L x i) (fun i=>p i)=
      orbitPairing (fun i=>x i) (fun i=>(action L).symm p i) := …
```

**theorem** `F1Fecho.SpacetimeLorentz.angular_inverse_integral` (proof elided · prova elidida)

```lean
theorem angular_inverse_integral (f:Spacetime→E) (p:Spacetime) :
    (𝓕⁻ f) ((2*Real.pi)⁻¹ • metricFlip p)=
      ∫x:Spacetime,Complex.exp ((orbitPairing (fun i=>x i) (fun i=>p i):ℂ)*Complex.I) • f x := …
```

**theorem** `F1Fecho.SpacetimeLorentz.angular_inverse_lorentz` (proof elided · prova elidida)

```lean
theorem angular_inverse_lorentz (L:LorentzGrp) (f:Spacetime→E) (p:Spacetime) :
    (𝓕⁻ (f∘(action L).symm)) ((2*Real.pi)⁻¹ • metricFlip p)=
      (𝓕⁻ f) ((2*Real.pi)⁻¹ • metricFlip ((action L).symm p)) := …
```

### `TGLExt.F1Fecho394.SpacetimeMomentumSplitR2` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SpacetimeMomentumSplitR2.lean)

> Explicit coordinate equivalence: (p0,p1,p2,p3) to (p0,((p2,p3),p1)).
> This is a coordinate change, not a physical Lorentz transformation.

**def** `F1Fecho.MaxwellGlobal.splitMomentumLinear`

```lean
def splitMomentumLinear : Spacetime ≃ₗ[ℝ] ℝ×MomentumCoordinates where
  toFun p := (p 0,(![p 2,p 3],p 1))
  invFun z := WithLp.toLp 2 ![z.1,z.2.2,z.2.1 0,z.2.1 1]
  left_inv p := by
    apply PiLp.ext
    intro i
    fin_cases i <;> rfl
  right_inv z := by
    apply Prod.ext
    · rfl
    · apply Prod.ext
      · ext i
        fin_cases i <;> rfl
      · rfl
  map_add' p q := by
    apply Prod.ext
    · rfl
    · apply Prod.ext
      · ext i
        fin_cases i <;> rfl
      · rfl
  map_smul' a p := by
    apply Prod.ext
    · rfl
    · apply Prod.ext
      · ext i
        fin_cases i <;> rfl
      · rfl
```

**def** `F1Fecho.MaxwellGlobal.splitMomentum`

```lean
def splitMomentum : Spacetime ≃L[ℝ] ℝ×MomentumCoordinates :=
  splitMomentumLinear.toContinuousLinearEquiv
```

**theorem** `F1Fecho.MaxwellGlobal.splitMomentum_shell` (proof elided · prova elidida)

```lean
theorem splitMomentum_shell (y : MomentumCoordinates) :
    splitMomentum (shellEmbedding y)=(shellEnergy y,y) := …
```

### `TGLExt.F1Fecho394.SpectralUnitaryTransportR1` · v406 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SpectralUnitaryTransportR1.lean)

> Imaginary powers commute with unitary transport between different Hilbert spaces.

**def** `F1Fecho.SpectralTransport.transported`

```lean
def transported : E →L[ℂ] E := V.conjStarAlgEquiv R
```

**lemma** `F1Fecho.SpectralTransport.transported_apply` (proof elided · prova elidida)

```lean
lemma transported_apply (x : E) : transported V R x=V (R (V.symm x)) := …
```

**lemma** `F1Fecho.SpectralTransport.nonneg` (proof elided · prova elidida)

```lean
lemma nonneg (h0 : 0 ≤ R) : 0 ≤ transported V R := …
```

**lemma** `F1Fecho.SpectralTransport.le_one` (proof elided · prova elidida)

```lean
lemma le_one (h1 : R ≤ 1) : transported V R ≤ 1 := …
```

**lemma** `F1Fecho.SpectralTransport.injective` (proof elided · prova elidida)

```lean
lemma injective (hi : Function.Injective R) : Function.Injective (transported V R) := …
```

**lemma** `F1Fecho.SpectralTransport.complement_injective` (proof elided · prova elidida)

```lean
lemma complement_injective (hj : Function.Injective (1-R : H→L[ℂ]H)) :
    Function.Injective (1-transported V R : E→L[ℂ]E) := …
```

**lemma** `F1Fecho.SpectralTransport.damping` (proof elided · prova elidida)

```lean
lemma damping (x : H) :
    V (resolventDampingOperator R x)=resolventDampingOperator (transported V R) (V x) := …
```

**lemma** `F1Fecho.SpectralTransport.phase` (proof elided · prova elidida)

```lean
lemma phase (h0 : 0 ≤ R) (t : ℝ) (x : H) :
    V (resolventPhaseOperator R t x)=resolventPhaseOperator (transported V R) t (V x) := …
```

**theorem** `F1Fecho.SpectralTransport.imaginaryPower` (proof elided · prova elidida)

```lean
theorem imaginaryPower (h0 : 0 ≤ R) (h1 : R ≤ 1) (hi : Function.Injective R)
    (hj : Function.Injective (1-R : H→L[ℂ]H)) (t : ℝ) (x : H) :
    V (resolventImaginaryPower R h0 h1 hi hj t x)=
      resolventImaginaryPower (transported V R) (nonneg V R h0) (le_one V R h1)
        (injective V R hi) (complement_injective V R hj) t (V x) := …
```

### `TGLExt.F1Fecho394.StrongUnitaryAverageR1` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/StrongUnitaryAverageR1.lean)

> Bounded operators obtained by strong, real-kernel unitary averaging.
> No operator-norm measurability of the unitary group is required.

**def** `F1Fecho.StrongUnitaryAverage.averageLinear`

```lean
def averageLinear : H→ₗ[ℂ]H where
  toFun x:=∫t:ℝ,w t • U t x
  map_add' x y:=by
    simp only [map_add,smul_add]
    exact integral_add
      (ClosedGraphRegularization.weighted_orbit_integrable U hc w hw x)
      (ClosedGraphRegularization.weighted_orbit_integrable U hc w hw y)
  map_smul' c x:=by
    simp only [map_smul,smul_comm (w _) c]
    exact integral_smul c (fun t:ℝ=>w t • U t x)
```

**theorem** `F1Fecho.StrongUnitaryAverage.average_bound` (proof elided · prova elidida)

```lean
theorem average_bound (x:H) : ‖averageLinear U hc w hw x‖≤(∫t:ℝ,‖w t‖)*‖x‖ := …
```

**def** `F1Fecho.StrongUnitaryAverage.average`

```lean
def average : H→L[ℂ]H := (averageLinear U hc w hw).mkContinuous (∫t:ℝ,‖w t‖)
  (average_bound U hc w hw)
```

**theorem** `F1Fecho.StrongUnitaryAverage.average_apply` (proof elided · prova elidida)

```lean
theorem average_apply (x:H) : average U hc w hw x=∫t:ℝ,w t • U t x := …
```

### `TGLExt.F1Fecho394.UnitaryAntiunitaryTransportR2` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/UnitaryAntiunitaryTransportR2.lean)

> Transport of an involutive antiunitary between arbitrary Hilbert spaces.

**def** `F1Fecho.UnitaryAntiunitaryTransport.conjugate`

```lean
def conjugate (U:H≃ₗᵢ[ℂ]E) (J:H≃ₛₗᵢ[starRingEnd ℂ]H) : E≃ₛₗᵢ[starRingEnd ℂ]E :=
  U.symm.trans (J.trans U)
```

**theorem** `F1Fecho.UnitaryAntiunitaryTransport.on_unitary` (proof elided · prova elidida)

```lean
theorem on_unitary (U:H≃ₗᵢ[ℂ]E) (J:H≃ₛₗᵢ[starRingEnd ℂ]H) (x:H) :
    conjugate U J (U x)=U (J x) := …
```

**theorem** `F1Fecho.UnitaryAntiunitaryTransport.involutive` (proof elided · prova elidida)

```lean
theorem involutive (U:H≃ₗᵢ[ℂ]E) (J:H≃ₛₗᵢ[starRingEnd ℂ]H)
    (hJ:Function.Involutive J) : Function.Involutive (conjugate U J) := …
```

### `TGLExt.F1Fecho394.UnitaryRootGraphTransportR1` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/UnitaryRootGraphTransportR1.lean)

> Unitary transport of the actual unbounded positive root, including its domain.

**theorem** `F1Fecho.UnitaryRootGraphTransport.sqrt_operator` (proof elided · prova elidida)

```lean
theorem sqrt_operator (hR : 0 ≤ R) :
    V.conjStarAlgEquiv (CFC.sqrt R) = CFC.sqrt (transported V R) := …
```

**theorem** `F1Fecho.UnitaryRootGraphTransport.sqrt_apply` (proof elided · prova elidida)

```lean
theorem sqrt_apply (hR : 0 ≤ R) (x : H) :
    V (CFC.sqrt R x) = CFC.sqrt (transported V R) (V x) := …
```

**theorem** `F1Fecho.UnitaryRootGraphTransport.complement_sqrt_apply` (proof elided · prova elidida)

```lean
theorem complement_sqrt_apply (h1 : R ≤ 1) (x : H) :
    V (CFC.sqrt (1-R) x) = CFC.sqrt (1-transported V R) (V x) := …
```

**theorem** `F1Fecho.UnitaryRootGraphTransport.root_graph_iff` (proof elided · prova elidida)

```lean
theorem root_graph_iff (hR : 0 ≤ R) (h1 : R ≤ 1) (hi : Function.Injective R)
    (x y : H) :
    (V x,V y) ∈ (resolventSquareRoot (transported V R)
      (nonneg V R hR) (injective V R hi)).graph ↔
    (x,y) ∈ (resolventSquareRoot R hR hi).graph := …
```

### `TGLExt.F1Fecho394.VectorWedgeImaginaryPowersR4` · v406 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/VectorWedgeImaginaryPowersR4.lean)

> CFC imaginary powers of the actual vector-valued one-particle multiplier.
> This is the reusable spectral-coordinate step; it is not yet second quantized.

**def** `F1Fecho.VectorWedgePowers.weight`

```lean
def weight (c x : ℝ) : ℝ := spectralWeightA c x ^ 2
```

**lemma** `F1Fecho.VectorWedgePowers.weight_continuous` (proof elided · prova elidida)

```lean
lemma weight_continuous (c : ℝ) : Continuous (weight c) := …
```

**lemma** `F1Fecho.VectorWedgePowers.weight_nonneg` (proof elided · prova elidida)

```lean
lemma weight_nonneg (c x : ℝ) : 0 ≤ weight c x := …
```

**lemma** `F1Fecho.VectorWedgePowers.weight_le_one` (proof elided · prova elidida)

```lean
lemma weight_le_one (c x : ℝ) : weight c x ≤ 1 := …
```

**def** `F1Fecho.VectorWedgePowers.R`

```lean
def R (c : ℝ) : VH H →L[ℂ] VH H :=
  realScalarMultiplier (weight c) (weight_continuous c) (weight_nonneg c) (weight_le_one c)
```

**theorem** `F1Fecho.VectorWedgePowers.R_eq` (proof elided · prova elidida)

```lean
theorem R_eq (c : ℝ) : R (H:=H) c = A c * A c := …
```

**theorem** `F1Fecho.VectorWedgePowers.complement_eq` (proof elided · prova elidida)

```lean
theorem complement_eq (c : ℝ) : 1-R (H:=H) c = B c * B c := …
```

**theorem** `F1Fecho.VectorWedgePowers.R_nonneg` (proof elided · prova elidida)

```lean
theorem R_nonneg (c : ℝ) : 0 ≤ R (H:=H) c := …
```

**theorem** `F1Fecho.VectorWedgePowers.R_le_one` (proof elided · prova elidida)

```lean
theorem R_le_one (c : ℝ) : R (H:=H) c ≤ 1 := …
```

**theorem** `F1Fecho.VectorWedgePowers.R_injective` (proof elided · prova elidida)

```lean
theorem R_injective (c : ℝ) : Function.Injective (R (H:=H) c) := …
```

**theorem** `F1Fecho.VectorWedgePowers.complement_injective` (proof elided · prova elidida)

```lean
theorem complement_injective (c : ℝ) : Function.Injective (1-R (H:=H) c : VH H→L[ℂ]VH H) := …
```

**theorem** `F1Fecho.VectorWedgePowers.square_is_resolvent_graph` (proof elided · prova elidida)

```lean
theorem square_is_resolvent_graph (c : ℝ) :
    partialOperatorSquare (T (H:=H) c)=resolventGraphOperator (R (H:=H) c) (R_injective (H:=H) c) := …
```

**theorem** `F1Fecho.VectorWedgePowers.phase_at_weight` (proof elided · prova elidida)

```lean
theorem phase_at_weight (c t x : ℝ) :
    resolventPhaseFunction t (weight c x) =
      (resolventDamping (weight c x) : ℂ) * characterPhase (2*c*t) x := …
```

**theorem** `F1Fecho.VectorWedgePowers.imaginaryPower_eq_character` (proof elided · prova elidida)

```lean
theorem imaginaryPower_eq_character (c t : ℝ) (u : VH H) :
    resolventImaginaryPower (R (H:=H) c) (R_nonneg (H:=H) c) (R_le_one (H:=H) c) (R_injective (H:=H) c)
      (complement_injective (H:=H) c) t u = characterMultiplier (2*c*t) u := …
```

### `TGLExt.F1Fecho394.WedgeLaplaceAnalyticR3` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WedgeLaplaceAnalyticR3.lean)

> Analyticity is derived from the real support and the first Schwartz moment.
> The argument does not assume an analytic continuation of the test's shell data.

**def** `F1Fecho.WedgeLaplace.lowerOpenStrip`

```lean
def lowerOpenStrip : Set ℂ := {z | -Real.pi < z.im ∧ z.im < 0}
```

**def** `F1Fecho.WedgeLaplace.integralDeriv`

```lean
def integralDeriv (m q₂ q₃ : ℝ) (f : 𝓢(Spacetime,ℂ)) (z : ℂ) (x : Spacetime) : ℂ :=
  kernelDeriv m (x 0) (x 1) (q₂*x 2+q₃*x 3) z*f x
```

**theorem** `F1Fecho.WedgeLaplace.integralDeriv_bound` (proof elided · prova elidida)

```lean
theorem integralDeriv_bound (m q₂ q₃ M : ℝ) (f : 𝓢(Spacetime,ℂ)) (z : ℂ)
    (hm : 0 ≤ m) (hf : supportedRight f) (hz : z ∈ lowerClosedStrip)
    (hr : |z.re| ≤ M) (x : Spacetime) :
    ‖integralDeriv m q₂ q₃ f z x‖ ≤ (4* |m| * Real.exp M)*(‖x‖*‖f x‖) := …
```

**theorem** `F1Fecho.WedgeLaplace.scalarLaplace_differentiableAt` (proof elided · prova elidida)

```lean
theorem scalarLaplace_differentiableAt (m q₂ q₃ : ℝ) (f : 𝓢(Spacetime,ℂ)) (z : ℂ)
    (hm : 0 ≤ m) (hf : supportedRight f) (hz : z ∈ lowerOpenStrip) :
    DifferentiableAt ℂ (scalarLaplace m q₂ q₃ f) z := …
```

**theorem** `F1Fecho.WedgeLaplace.scalarLaplace_diffContOnCl` (proof elided · prova elidida)

```lean
theorem scalarLaplace_diffContOnCl (m q₂ q₃ : ℝ) (f : 𝓢(Spacetime,ℂ))
    (hm : 0 ≤ m) (hf : supportedRight f) :
    DiffContOnCl ℂ (scalarLaplace m q₂ q₃ f) lowerOpenStrip := …
```

### `TGLExt.F1Fecho394.WedgeLaplaceBoundaryR3` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WedgeLaplaceBoundaryR3.lean)

> The lower-strip endpoint has the actual conjugate transverse-reflection
> boundary for real scalar tests. The vector Maxwell and L2 graph consumers
> remain separate; the endpoint is not assumed as a contract field.

**theorem** `F1Fecho.WedgeLaplace.longitudinal_lower_pi` (proof elided · prova elidida)

```lean
theorem longitudinal_lower_pi (m t x r : ℝ) :
    longitudinal m t x ((r:ℂ)-Complex.I*Real.pi) = -longitudinal m t x r := …
```

**theorem** `F1Fecho.WedgeLaplace.kernel_lower_pi` (proof elided · prova elidida)

```lean
theorem kernel_lower_pi (m t x v r : ℝ) :
    kernel m t x v ((r:ℂ)-Complex.I*Real.pi)=star (kernel m t x (-v) r) := …
```

**theorem** `F1Fecho.WedgeLaplace.scalarLaplace_lower_pi_real` (proof elided · prova elidida)

```lean
theorem scalarLaplace_lower_pi_real (m q₂ q₃ r : ℝ) (f : 𝓢(Spacetime,ℂ))
    (hf : ∀ x,(f x).im=0) :
    scalarLaplace m q₂ q₃ f ((r:ℂ)-Complex.I*Real.pi) =
      star (scalarLaplace m (-q₂) (-q₃) f r) := …
```

### `TGLExt.F1Fecho394.WedgeLaplaceDerivativeR3` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WedgeLaplaceDerivativeR3.lean)

> Explicit derivative estimates for the actual rapidity Laplace kernel.
> They provide a first-Schwartz-moment dominator for local differentiation.

**def** `F1Fecho.WedgeLaplace.longitudinalDeriv`

```lean
def longitudinalDeriv (m t x : ℝ) (z : ℂ) : ℂ :=
  (m:ℂ)*(((t-x)/2:ℝ)*Complex.exp z-((t+x)/2:ℝ)*Complex.exp (-z))
```

**theorem** `F1Fecho.WedgeLaplace.longitudinal_hasDerivAt` (proof elided · prova elidida)

```lean
theorem longitudinal_hasDerivAt (m t x : ℝ) (z : ℂ) :
    HasDerivAt (longitudinal m t x) (longitudinalDeriv m t x z) z := …
```

**def** `F1Fecho.WedgeLaplace.kernelDeriv`

```lean
def kernelDeriv (m t x v : ℝ) (z : ℂ) : ℂ :=
  Complex.I*longitudinalDeriv m t x z*kernel m t x v z
```

**theorem** `F1Fecho.WedgeLaplace.kernel_hasDerivAt` (proof elided · prova elidida)

```lean
theorem kernel_hasDerivAt (m t x v : ℝ) (z : ℂ) :
    HasDerivAt (kernel m t x v) (kernelDeriv m t x v z) z := …
```

**theorem** `F1Fecho.WedgeLaplace.half_sum_abs_le` (proof elided · prova elidida)

```lean
theorem half_sum_abs_le (t x : ℝ) : |(t+x)/2| ≤ |t|+|x| := …
```

**theorem** `F1Fecho.WedgeLaplace.half_sub_abs_le` (proof elided · prova elidida)

```lean
theorem half_sub_abs_le (t x : ℝ) : |(t-x)/2| ≤ |t|+|x| := …
```

**theorem** `F1Fecho.WedgeLaplace.longitudinalDeriv_bound` (proof elided · prova elidida)

```lean
theorem longitudinalDeriv_bound (m t x M : ℝ) (z : ℂ) (hz : |z.re| ≤ M) :
    ‖longitudinalDeriv m t x z‖ ≤ 2* |m| * (|t|+|x|)*Real.exp M := …
```

**theorem** `F1Fecho.WedgeLaplace.kernelDeriv_bound` (proof elided · prova elidida)

```lean
theorem kernelDeriv_bound (m t x v M r θ : ℝ) (hm : 0 ≤ m) (hw : |t| ≤ x)
    (hθ : 0 ≤ θ) (hπ : θ ≤ Real.pi) (hr : |r| ≤ M) :
    ‖kernelDeriv m t x v ((r:ℂ)-Complex.I*θ)‖ ≤
      2* |m| * (|t|+|x|)*Real.exp M := …
```

### `TGLExt.F1Fecho394.WedgeLaplaceIntegralR3` · v406 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WedgeLaplaceIntegralR3.lean)

> An actual Fourier-Laplace integral of a Schwartz test supported in the
> right wedge. Its uniform bound and continuous closed-strip boundary follow
> from support and dominated convergence, without an assumed analytic vector.

**def** `F1Fecho.WedgeLaplace.lowerClosedStrip`

```lean
def lowerClosedStrip : Set ℂ := {z | -Real.pi ≤ z.im ∧ z.im ≤ 0}
```

**theorem** `F1Fecho.WedgeLaplace.complex_as_lower` (proof elided · prova elidida)

```lean
theorem complex_as_lower (z : ℂ) : z=(z.re:ℂ)-Complex.I*(-z.im) := …
```

**theorem** `F1Fecho.WedgeLaplace.kernel_bound_at` (proof elided · prova elidida)

```lean
theorem kernel_bound_at (m t x v : ℝ) (z : ℂ) (hm : 0 ≤ m)
    (hw : |t| ≤ x) (hz : z ∈ lowerClosedStrip) : ‖kernel m t x v z‖ ≤ 1 := …
```

**def** `F1Fecho.WedgeLaplace.supportedRight`

```lean
def supportedRight (f : 𝓢(Spacetime,ℂ)) : Prop :=
  ∀ x ∈ Function.support (f : Spacetime → ℂ), |x 0| < x 1
```

**def** `F1Fecho.WedgeLaplace.integrand`

```lean
def integrand (m q₂ q₃ : ℝ) (f : 𝓢(Spacetime,ℂ)) (z : ℂ) (x : Spacetime) : ℂ :=
  kernel m (x 0) (x 1) (q₂*x 2+q₃*x 3) z*f x
```

**def** `F1Fecho.WedgeLaplace.scalarLaplace`

```lean
def scalarLaplace (m q₂ q₃ : ℝ) (f : 𝓢(Spacetime,ℂ)) (z : ℂ) : ℂ :=
  ∫ x,integrand m q₂ q₃ f z x
```

**theorem** `F1Fecho.WedgeLaplace.integrand_bound` (proof elided · prova elidida)

```lean
theorem integrand_bound (m q₂ q₃ : ℝ) (f : 𝓢(Spacetime,ℂ)) (z : ℂ)
    (hm : 0 ≤ m) (hf : supportedRight f) (hz : z ∈ lowerClosedStrip) (x : Spacetime) :
    ‖integrand m q₂ q₃ f z x‖ ≤ ‖f x‖ := …
```

**theorem** `F1Fecho.WedgeLaplace.integrand_measurable` (proof elided · prova elidida)

```lean
theorem integrand_measurable (m q₂ q₃ : ℝ) (f : 𝓢(Spacetime,ℂ)) (z : ℂ) :
    AEStronglyMeasurable (integrand m q₂ q₃ f z) volume := …
```

**theorem** `F1Fecho.WedgeLaplace.integrand_integrable` (proof elided · prova elidida)

```lean
theorem integrand_integrable (m q₂ q₃ : ℝ) (f : 𝓢(Spacetime,ℂ)) (z : ℂ)
    (hm : 0 ≤ m) (hf : supportedRight f) (hz : z ∈ lowerClosedStrip) :
    Integrable (integrand m q₂ q₃ f z) := …
```

**theorem** `F1Fecho.WedgeLaplace.scalarLaplace_bound` (proof elided · prova elidida)

```lean
theorem scalarLaplace_bound (m q₂ q₃ : ℝ) (f : 𝓢(Spacetime,ℂ)) (z : ℂ)
    (hm : 0 ≤ m) (hf : supportedRight f) (hz : z ∈ lowerClosedStrip) :
    ‖scalarLaplace m q₂ q₃ f z‖ ≤ ∫ x,‖f x‖ := …
```

**theorem** `F1Fecho.WedgeLaplace.scalarLaplace_continuous_closed` (proof elided · prova elidida)

```lean
theorem scalarLaplace_continuous_closed (m q₂ q₃ : ℝ) (f : 𝓢(Spacetime,ℂ))
    (hm : 0 ≤ m) (hf : supportedRight f) :
    ContinuousOn (scalarLaplace m q₂ q₃ f) lowerClosedStrip := …
```

### `TGLExt.F1Fecho394.WedgeLaplaceKernelR2` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WedgeLaplaceKernelR2.lean)

> A genuine support-sensitive estimate for the positive-angular Fourier
> kernel on the lower rapidity strip. This is only the scalar kernel estimate;
> integrated Schwartz support, its L2 boundary and equality with KWR are separate.

**def** `F1Fecho.WedgeLaplace.longitudinal`

```lean
def longitudinal (m t x : ℝ) (z : ℂ) : ℂ :=
  (m:ℂ)*(((t-x)/2:ℝ)*Complex.exp z+((t+x)/2:ℝ)*Complex.exp (-z))
```

**def** `F1Fecho.WedgeLaplace.kernel`

```lean
def kernel (m t x v : ℝ) (z : ℂ) : ℂ :=
  Complex.exp (Complex.I*(longitudinal m t x z-(v:ℂ)))
```

**theorem** `F1Fecho.WedgeLaplace.longitudinal_real` (proof elided · prova elidida)

```lean
theorem longitudinal_real (m t x r : ℝ) :
    longitudinal m t x r=(m*(t*Real.cosh r-x*Real.sinh r):ℝ) := …
```

**theorem** `F1Fecho.WedgeLaplace.longitudinal_strip_im` (proof elided · prova elidida)

```lean
theorem longitudinal_strip_im (m t x r θ : ℝ) :
    (longitudinal m t x ((r:ℂ)-Complex.I*θ)).im =
      m*Real.sin θ*((x-t)*Real.exp r+(x+t)*Real.exp (-r))/2 := …
```

**theorem** `F1Fecho.WedgeLaplace.kernel_norm_strip` (proof elided · prova elidida)

```lean
theorem kernel_norm_strip (m t x v r θ : ℝ) :
    ‖kernel m t x v ((r:ℂ)-Complex.I*θ)‖ =
      Real.exp (-(m*Real.sin θ*((x-t)*Real.exp r+(x+t)*Real.exp (-r))/2)) := …
```

**theorem** `F1Fecho.WedgeLaplace.kernel_norm_le_one_on_right_wedge` (proof elided · prova elidida)

```lean
theorem kernel_norm_le_one_on_right_wedge (m t x v r θ : ℝ)
    (hm : 0 ≤ m) (hw : |t| ≤ x) (hθ : 0 ≤ θ) (hπ : θ ≤ Real.pi) :
    ‖kernel m t x v ((r:ℂ)-Complex.I*θ)‖ ≤ 1 := …
```

**theorem** `F1Fecho.WedgeLaplace.kernel_norm_lt_one_inside` (proof elided · prova elidida)

```lean
theorem kernel_norm_lt_one_inside (m t x v r θ : ℝ)
    (hm : 0 < m) (hw : |t| < x) (hθ : 0 < θ) (hπ : θ < Real.pi) :
    ‖kernel m t x v ((r:ℂ)-Complex.I*θ)‖ < 1 := …
```

**theorem** `F1Fecho.WedgeLaplace.kernel_entire` (proof elided · prova elidida)

```lean
theorem kernel_entire (m t x v : ℝ) : Differentiable ℂ (kernel m t x v) := …
```

### `TGLExt.F1Fecho394.WedgePhysicalFourierR2` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WedgePhysicalFourierR2.lean)

> The real boundary of the constructed strip integral is the actual
> positive-angular inverse Fourier transform, not an unrelated analytic model.

**def** `F1Fecho.WedgeLaplace.rapidityMomentum`

```lean
def rapidityMomentum (m q₂ q₃ r : ℝ) : Spacetime :=
  WithLp.toLp 2 ![m*Real.cosh r,m*Real.sinh r,q₂,q₃]
```

**theorem** `F1Fecho.WedgeLaplace.kernel_real_pairing` (proof elided · prova elidida)

```lean
theorem kernel_real_pairing (m q₂ q₃ r : ℝ) (x : Spacetime) :
    kernel m (x 0) (x 1) (q₂*x 2+q₃*x 3) r =
      phase (orbitPairing (fun i => x i) (fun i => rapidityMomentum m q₂ q₃ r i)) := …
```

**theorem** `F1Fecho.WedgeLaplace.scalarLaplace_real_fourier` (proof elided · prova elidida)

```lean
theorem scalarLaplace_real_fourier (m q₂ q₃ r : ℝ) (f : 𝓢(Spacetime,ℂ)) :
    scalarLaplace m q₂ q₃ f r =
      (𝓕⁻ f) ((2*Real.pi)⁻¹ • metricFlip (rapidityMomentum m q₂ q₃ r)) := …
```

**theorem** `F1Fecho.WedgeLaplace.rapidityMomentum_eq_shell` (proof elided · prova elidida)

```lean
theorem rapidityMomentum_eq_shell (y : MomentumCoordinates) (hy : y.1 ≠ 0) :
    rapidityMomentum (transverseMass 0 y.1) (y.1 0) (y.1 1) y.2 =
      shellEmbedding (rapidityChart 0 y) := …
```

**theorem** `F1Fecho.WedgeLaplace.scalarLaplace_real_shell` (proof elided · prova elidida)

```lean
theorem scalarLaplace_real_shell (y : MomentumCoordinates) (hy : y.1 ≠ 0)
    (f : 𝓢(Spacetime,ℂ)) :
    scalarLaplace (transverseMass 0 y.1) (y.1 0) (y.1 1) f y.2 =
      (𝓕⁻ f) ((2*Real.pi)⁻¹ • metricFlip (shellEmbedding (rapidityChart 0 y))) := …
```

### `TGLExt.F1Fecho394.WedgeReflectionTranslations` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WedgeReflectionTranslations.lean)

> Translation covariance of the constructed antiunitary, on the unchanged canonical H1.
> The reflection is exactly diag(-1,-1,+1,+1) in the existing (t,x1,x2,x3) coordinates.
> This is one geometric covariance law; no full Poincare net is asserted.

**def** `F1Rede.WedgeReflectionTranslations.wedgeReflection`

```lean
def wedgeReflection (a : Fin 4 → ℝ) : Fin 4 → ℝ := ![-a 0,-a 1,a 2,a 3]
```

**theorem** `F1Rede.WedgeReflectionTranslations.wedgeReflection_involutive` (proof elided · prova elidida)

```lean
theorem wedgeReflection_involutive : Function.Involutive wedgeReflection := …
```

**theorem** `F1Rede.WedgeReflectionTranslations.transverseMass_neg` (proof elided · prova elidida)

```lean
theorem transverseMass_neg (m : ℝ) (q : Transverse) : transverseMass m (-q) = transverseMass m q := …
```

**theorem** `F1Rede.WedgeReflectionTranslations.pairing_reflection` (proof elided · prova elidida)

```lean
theorem pairing_reflection (a : Fin 4 → ℝ) (p : MomentumCoordinates) :
    orbitPairing (wedgeReflection a) (shellMomentum 0 (rapidityChart 0 p)) =
      -orbitPairing a (shellMomentum 0 (rapidityChart 0 (reflectTransverse p))) := …
```

**theorem** `F1Rede.WedgeReflectionTranslations.phase_reflection` (proof elided · prova elidida)

```lean
theorem phase_reflection (a : Fin 4 → ℝ) (p : MomentumCoordinates) :
    star (orbitalPhase 0 a (rapidityChart 0 (reflectTransverse p))) =
      orbitalPhase 0 (wedgeReflection a) (rapidityChart 0 p) := …
```

**theorem** `F1Rede.WedgeReflectionTranslations.toRapidity_U1_ae` (proof elided · prova elidida)

```lean
theorem toRapidity_U1_ae (a : Fin 4 → ℝ) (f : H1) :
    toRapidity (U1 a f) =ᵐ[momentumMeasure]
      fun p => orbitalPhase 0 a (rapidityChart 0 p) • toRapidity f p := …
```

**theorem** `F1Rede.WedgeReflectionTranslations.Jcandidate_translation_intertwines` (proof elided · prova elidida)

> Reflection intertwines translations by the exact geometric action on spacetime.

```lean
theorem Jcandidate_translation_intertwines (a : Fin 4 → ℝ) (f : H1) :
    Jcandidate (U1 a f) = U1 (wedgeReflection a) (Jcandidate f) := …
```

**theorem** `F1Rede.WedgeReflectionTranslations.Jcandidate_conjugates_translations` (proof elided · prova elidida)

> J U1(a) J = U1(jW a) on the canonical one-particle Hilbert space.

```lean
theorem Jcandidate_conjugates_translations (a : Fin 4 → ℝ) (f : H1) :
    Jcandidate (U1 a (Jcandidate f)) = U1 (wedgeReflection a) f := …
```

### `TGLExt.AChaveDaGuarda` · v407 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AChaveDaGuarda.lean)

> Pedra da gerencia c1 (02/11/2026); NOME RATIFICADO pelo operador em 03/11/2026 (verbatim sha16 `73466598d3419fb0`: «concordo com todos os nomes e os ratifico»); entra no kernel na v407; compilada no sandbox da v407 (k407c/final), so no trio.
>
> Supera `OIgualRestauradoCandidata`, cujo `transporte` (o peso cai, a forma fica) nao tem instancia na defasagem
> do kernel: la o traco fica e a coerencia cai. Aqui a chave age na FORMA, fora da diagonal, e a diagonal e o traco
> nao mudam, como a leitura ratificada pelo operador em 02/11 (a perda e de coerencia).
>
> Forma do diario (MEMORIA_DA_LINHAGEM, 19/08/2026, 119_ e 121_): a guarda conserva a diferenca no dominio do
> logaritmo, ln resto + beta D^2 t constante, e o original e devolvido exato pela chave e^{+beta D^2 t}; fluxo
> corrompido com chave legitima falha.
>
> `dephase g (-t)` e inversa algebrica: amplifica, logo nao e canal fisico; e conta de quem conhece o registro.
> Que o custo de um par seja o da lei de Hubble e HIPOTESE nomeada (`hform`). Ler a chave como K e leitura [ONTO].

**def** `TGLExt.AChaveDaGuarda.chave`

> a chave do par `(i, j)`: o inverso do que sobrou da coerencia.

```lean
noncomputable def chave (g : n → n → ℝ) (t : ℝ) (i j : n) : ℝ := Real.exp (t * g i j)
```

**theorem** `TGLExt.AChaveDaGuarda.a_chave_devolve` (proof elided · prova elidida)

> a chave devolve o original: chave vezes resto e o original.

```lean
theorem a_chave_devolve (g : n → n → ℝ) (t : ℝ) (x : Matrix n n ℂ) (i j : n) :
    ((chave g t i j : ℝ) : ℂ) * dephase g t x i j = x i j := …
```

**theorem** `TGLExt.AChaveDaGuarda.a_guarda_conserva_a_diferenca` (proof elided · prova elidida)

> a guarda conserva a diferenca no dominio do logaritmo: ln resto + custo = ln original.

```lean
theorem a_guarda_conserva_a_diferenca (g : n → n → ℝ) (t : ℝ) (x : Matrix n n ℂ) (i j : n)
    (hx : x i j ≠ 0) : Real.log ‖dephase g t x i j‖ + t * g i j = Real.log ‖x i j‖ := …
```

**theorem** `TGLExt.AChaveDaGuarda.sem_a_chave_nao_abre` (proof elided · prova elidida)

> sem a chave nao abre: com custo nao nulo, o resto nao e o original.

```lean
theorem sem_a_chave_nao_abre (g : n → n → ℝ) (t : ℝ) (x : Matrix n n ℂ) (i j : n)
    (hc : t * g i j ≠ 0) (hx : x i j ≠ 0) : dephase g t x i j ≠ x i j := …
```

**theorem** `TGLExt.AChaveDaGuarda.chave_errada_nao_abre` (proof elided · prova elidida)

> chave errada nao abre: outro fator, com resto nao nulo, nao devolve o original.

```lean
theorem chave_errada_nao_abre (g : n → n → ℝ) (t : ℝ) (x : Matrix n n ℂ) (i j : n) (c : ℝ)
    (hc : c ≠ chave g t i j) (hx : x i j ≠ 0) : (c : ℂ) * dephase g t x i j ≠ x i j := …
```

**theorem** `TGLExt.AChaveDaGuarda.fluxo_corrompido_nao_abre` (proof elided · prova elidida)

> fluxo corrompido nao abre: se o resto lido nao e o do fluxo, a chave legitima nao devolve.

```lean
theorem fluxo_corrompido_nao_abre (g : n → n → ℝ) (t : ℝ) (x : Matrix n n ℂ) (i j : n) (y : ℂ)
    (hy : y ≠ dephase g t x i j) : ((chave g t i j : ℝ) : ℂ) * y ≠ x i j := …
```

**theorem** `TGLExt.AChaveDaGuarda.ler_nao_gasta` (proof elided · prova elidida)

> ler nao gasta: a chave age fora da diagonal; a leitura e o total ficam.

```lean
theorem ler_nao_gasta [Fintype n] [DecidableEq n] (g : n → n → ℝ) (hg0 : ∀ i, g i i = 0) (t : ℝ)
    (x : Matrix n n ℂ) :
    diagExpect (dephase g t x) = diagExpect x ∧ (dephase g t x).trace = x.trace := …
```

**theorem** `TGLExt.AChaveDaGuarda.a_lei_usa_a_chave` (proof elided · prova elidida)

> a lei usa a mesma chave: se o custo do par e o da lei, a taxa local e a de fundo vezes a chave.

```lean
theorem a_lei_usa_a_chave (β Hcmb : ℝ) (c : ℝ → ℝ) (N : ℝ) (g : n → n → ℝ) (t : ℝ) (i j : n)
    (hN : N ≠ 0) (hform : t * g i j = β * accumulatedContrast c N) :
    H0localContrast β Hcmb c N = Hcmb * chave g t i j := …
```

### `TGLExt.APonteDoAtrito` · v407 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/APonteDoAtrito.lean)

> Pedra da gerencia c1 (02/11/2026); NOME RATIFICADO pelo operador em 03/11/2026 (verbatim sha16 `73466598d3419fb0`: «concordo com todos os nomes e os ratifico»); entra no kernel na v407; compilada no sandbox da v407 (k407c/final), so no trio.
>
> Pergunta do operador (02/11/2026, verbatim sha16 e36df7f1245c7f16, em work\cunhagens_13out): «Consegue derivar a ponte agora?» — a ponte atrito → temperatura da cadeia dele,
> tensao → atrito → temperatura → magnetismo (registrada em `MassaTensaoPura`, sem aspas: e a sequencia, nao uma frase dele), com a leitura dele, verbatim:
> «[parcela que mantém o balanço fechado a cada observação cíclica]=equilíbrio» e «o Atrito constante gera a viscosidade, que impede o zero absoluto, porque seu efeito é calor e isso
> fractaliza o Um absoluto pelo decaimento de seu expoente».
>
> O que esta pedra faz, por termo, sobre o que o kernel ja tem (nada do dado; nenhum gate se move):
> * A TEMPERATURA DERIVADA `T := 1/P` e `κ/2π` no periodo fiel (`reciprocal_temperature`), e e positiva.
> * O CALOR DA VOLTA e o atrito constante `βg` (`viscosity_is_the_constant_friction`) LIDO como energia, ħ = k_B = 1:
>   isto e a leitura do operador [ONTO], tipada como definicao, nao derivada. A ENTROPIA DA VOLTA e Clausius: `δS = δQ/T`.
> * ★ A PONTE (`o_atrito_lido_na_temperatura`): o que atravessa numa volta do relogio do boost, `e^{−Pβg}`, e `e^{−βg/T}` com
>   `T = 1/P`. TRIVIAL POR DEFINICAO (algebra do expoente), dito: o nome e a leitura, o conteudo e a definicao. As duas pontas
>   que o kernel tinha separadas (o atrito `βg` e a temperatura `κ/2π`) aparecem numa identidade so. «Peso de Boltzmann» e
>   ROTULO [ONTO]: `βg` e uma taxa de decaimento, nao uma energia; a leitura «ħ = k_B = 1» e do operador.
> * A PARCELA POR VOLTA e `1 − e^{−δS}` (`a_parcela_e_um_menos_o_peso`) e nunca excede `δS` (`a_parcela_nao_excede_a_entropia`,
>   que e `parcela_le_beta` em forma de temperatura). Tem a FORMA de Clausius: `δS := δQ/T` e DEFINICAO desta pedra e `δQ := βg`
>   e leitura do operador [ONTO]; nenhum balanco termodinamico e provado aqui.
> * O EQUILIBRIO DAS CONTAS (operador): atravessado + cobrado = 1 em toda volta (`o_balanco_fecha_a_cada_volta`), re-exportacao
>   de `the_charge_is_continuous_both_sides`, que o kernel marca TRIVIAL POR DEFINICAO (ThePsionAndTheViscosity.lean:87-88).
> * A FRACTALIZACAO: depois de `n` voltas resta `(e^{−δS})^n` — o expoente decai linearmente nas voltas
>   (`o_expoente_decai_por_volta`) — e a soma das parcelas de todas as voltas, cada uma a MESMA fracao do que restava,
>   e exatamente 1 (`o_um_se_fractaliza`): o Um e a serie geometrica das suas parcelas.
> * O ZERO ABSOLUTO: no periodo fiel `T = κ/2π > 0` (`o_zero_absoluto_nao_e_lido`); e no limite `T → 0⁺` a parcela
>   quitaria numa volta (`no_zero_absoluto_a_parcela_quitaria`), o que `parcela_nunca_quita` proibe para todo periodo fiel.
>   Esse limite e um CALCULO sobre a funcao generica `T ↦ 1 − e^{−q/T}`, `q > 0` arbitrario, nao sobre o modelo (nao usa `Emprestimo`).
>   Que o ATRITO cause `T …

**def** `TGLExt.APonteDoAtrito.temperatura`

> a temperatura derivada do relogio do boost: `T = 1/P`.

```lean
noncomputable def temperatura (L : Emprestimo) : ℝ := 1 / L.period
```

**theorem** `TGLExt.APonteDoAtrito.temperatura_e_kappa_sobre_dois_pi` (proof elided · prova elidida)

> no periodo fiel, `T = κ/2π` (`reciprocal_temperature`).

```lean
theorem temperatura_e_kappa_sobre_dois_pi (L : Emprestimo) : temperatura L = L.kappa / (2 * Real.pi) := …
```

**theorem** `TGLExt.APonteDoAtrito.o_zero_absoluto_nao_e_lido` (proof elided · prova elidida)

> a temperatura derivada e positiva: o periodo fiel nao le o zero absoluto.

```lean
theorem o_zero_absoluto_nao_e_lido (L : Emprestimo) : 0 < temperatura L := …
```

**def** `TGLExt.APonteDoAtrito.calorDaVolta`

> o calor da volta: o atrito constante `βg` lido como energia (ħ = k_B = 1) — leitura do operador [ONTO].

```lean
noncomputable def calorDaVolta (L : Emprestimo) : ℝ := L.T.c.beta * L.g
```

**def** `TGLExt.APonteDoAtrito.entropiaDaVolta`

> a entropia da volta: `δS := δQ / T`. DEFINICAO com a forma de Clausius, nao teorema termodinamico.

```lean
noncomputable def entropiaDaVolta (L : Emprestimo) : ℝ := calorDaVolta L / temperatura L
```

**theorem** `TGLExt.APonteDoAtrito.entropia_e_calor_vezes_periodo` (proof elided · prova elidida)

> `δS = δQ · P`: a entropia da volta e o calor vezes o periodo.

```lean
theorem entropia_e_calor_vezes_periodo (L : Emprestimo) : entropiaDaVolta L = calorDaVolta L * L.period := …
```

**theorem** `TGLExt.APonteDoAtrito.entropia_e_dois_pi_calor_sobre_kappa` (proof elided · prova elidida)

> `δS = 2π·δQ/κ`: a entropia da volta com a temperatura derivada escrita em `κ`.

```lean
theorem entropia_e_dois_pi_calor_sobre_kappa (L : Emprestimo) :
    entropiaDaVolta L = 2 * Real.pi * calorDaVolta L / L.kappa := …
```

**theorem** `TGLExt.APonteDoAtrito.o_atrito_lido_na_temperatura` (proof elided · prova elidida)

> ★ A PONTE: o que atravessa numa volta, `e^{−Pβg}`, e `e^{−βg/T}` com `T = 1/P`. Trivial por definicao (algebra do
> expoente), dito; «peso de Boltzmann» e rotulo [ONTO].

```lean
theorem o_atrito_lido_na_temperatura (L : Emprestimo) :
    ThePsionAndTheViscosity.transmitted L.T.c.beta L.g L.period = Real.exp (-(calorDaVolta L / temperatura L)) := …
```

**theorem** `TGLExt.APonteDoAtrito.a_parcela_e_um_menos_o_peso` (proof elided · prova elidida)

> a parcela por volta e `1 − e^{−δS}`: a FORMA de Clausius, por definicao de `entropiaDaVolta`.

```lean
theorem a_parcela_e_um_menos_o_peso (L : Emprestimo) :
    L.parcelaPorVolta = 1 - Real.exp (-(entropiaDaVolta L)) := …
```

**theorem** `TGLExt.APonteDoAtrito.a_parcela_nao_excede_a_entropia` (proof elided · prova elidida)

> a parcela nunca excede a entropia de Clausius da volta (`parcela_le_beta` em forma de temperatura).

```lean
theorem a_parcela_nao_excede_a_entropia (L : Emprestimo) : L.parcelaPorVolta ≤ entropiaDaVolta L := …
```

**theorem** `TGLExt.APonteDoAtrito.o_balanco_fecha_a_cada_volta` (proof elided · prova elidida)

> o equilibrio das contas (operador): atravessado + cobrado = 1 em toda volta. Re-exportacao de
> `the_charge_is_continuous_both_sides` (trivial por definicao no kernel; o nome e a leitura).

```lean
theorem o_balanco_fecha_a_cada_volta (L : Emprestimo) :
    ThePsionAndTheViscosity.transmitted L.T.c.beta L.g L.period + L.parcelaPorVolta = 1 := …
```

**theorem** `TGLExt.APonteDoAtrito.o_expoente_decai_por_volta` (proof elided · prova elidida)

> depois de `n` voltas resta a `n`-esima potencia do peso: o expoente decai linearmente nas voltas.

```lean
theorem o_expoente_decai_por_volta (L : Emprestimo) (n : ℕ) :
    ThePsionAndTheViscosity.transmitted L.T.c.beta L.g (n * L.period) = (ThePsionAndTheViscosity.transmitted L.T.c.beta L.g L.period) ^ n := …
```

**theorem** `TGLExt.APonteDoAtrito.o_peso_entre_zero_e_um` (proof elided · prova elidida)

> o peso de uma volta fica estritamente entre 0 e 1 (a cobranca nunca se completa, nunca e nula).

```lean
theorem o_peso_entre_zero_e_um (L : Emprestimo) :
    0 < ThePsionAndTheViscosity.transmitted L.T.c.beta L.g L.period ∧ ThePsionAndTheViscosity.transmitted L.T.c.beta L.g L.period < 1 := …
```

**theorem** `TGLExt.APonteDoAtrito.o_um_se_fractaliza` (proof elided · prova elidida)

> ★ o Um se fractaliza: a soma das parcelas de todas as voltas, cada uma a mesma fracao do que restava, e 1.

```lean
theorem o_um_se_fractaliza (L : Emprestimo) :
    ∑' n : ℕ, L.parcelaPorVolta * (ThePsionAndTheViscosity.transmitted L.T.c.beta L.g L.period) ^ n = 1 := …
```

**theorem** `TGLExt.APonteDoAtrito.no_zero_absoluto_a_parcela_quitaria` (proof elided · prova elidida)

> no limite do zero absoluto a parcela quitaria numa volta: `1 − e^{−q/T} → 1` quando `T → 0⁺`, para `q > 0`.
> Calculo sobre a funcao generica em `q`, nao sobre o modelo. O periodo fiel nao chega la (`o_zero_absoluto_nao_e_lido`,
> `parcela_nunca_quita`).

```lean
theorem no_zero_absoluto_a_parcela_quitaria (q : ℝ) (hq : 0 < q) :
    Tendsto (fun T : ℝ => 1 - Real.exp (-(q / T))) (𝓝[>] (0 : ℝ)) (𝓝 1) := …
```

### `TGLExt.KEhATangente` · v407 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/KEhATangente.lean)

> Pedra da gerencia c1 (02/11/2026); NOME RATIFICADO pelo operador em 03/11/2026 (verbatim sha16 `73466598d3419fb0`: «concordo com todos os nomes e os ratifico»); entra no kernel na v407; compilada no sandbox da v407 (k407c/final), so no trio.
>
> Cunhagens do operador (02/11/2026): «K e a tangente; e como se fosse o acorde sendo tocado» e «Decidir e crivar».
>
> O que esta pedra faz, por termo, sobre o que o kernel ja tem:
> * `K θ := tan θ` e a razao projecao/derivada da projecao transversal (`projecao_hasDerivAt`), e `K² = |R|²/|T|²`
>   nas amplitudes de `S(θ)` (`faceWeight`, `reflectionWeight`): a raiz da razao custo/pagamento.
> * O CRIVO e `K = 1`. Em `[0, π/2)` ele deixa passar um unico angulo, `π/4`: o posto (`injOn_tan`, `tan_pi_div_four`).
>   A mesma forma do piso (`the_floor_fixes_the_cut`: `e^{-a} = 1 ↔ a = 0`), sem ligacao de termo com ela.
> * O angulo da selecao justa (peso ½, `selectionAngle`, ja no kernel) passa pelo crivo; o angulo de Miguel
>   (`thetaMiguel`, peso β) nao passa: la `K² = β/(1 − β) < 1`.
> * A massa lida no acorde (a derivada, `massaDerivada`) e a massa lida na projecao dividida por `K`. Em TODA
>   `TransicaoParaAMassa` vale θ = π/4 (teorema `theta_eq_pi_div_four`, derivado do campo `autoconjugado`), logo K = 1
>   sempre: a divisao e por 1, e `no_posto_o_acorde_e_a_projecao` repete `massa_derivada_eq_projecao` (PonteDaMassa.lean:181)
>   na forma de K. O conteudo desta pedra e a FORMA `massa = projecao / K`, nao um fato novo (dito, revisao Sonnet 02/11). Que a massa seja o acorde e nao a escala (o peso,
>   `massaProporcional`) segue DEFINICAO do operador [ONTO]; a pedra da-lhe a forma, nao a deriva.
> * `transicaoLida`: a transicao com o angulo dado pela regra da selecao, `selectionAngle (1/2)`. O numero ½ SEGUE
>   ESCRITO na definicao; `o_angulo_e_lido_do_absoluto` mostra so que esse ½ coincide com o peso da face absoluta
>   (`peso_da_face_absoluta`, por `rw`): COINCIDENCIA DE VALOR, nao ponte, como o kernel ja avisa (PonteDaMassa.lean:245-246,
>   275-276). A hipotese nao some nem muda de lugar; a regra de leitura ja era termo. Coincide com `transicaoDerivada`.
>
> Homonimos: este K (tangente do angulo lido) nao e o K de Hubble, nem o K modular, nem `genK` (TheAngleIsTheProjection.lean:76,
> o gerador 2×2); «posto» aqui e o angulo π/4 da selecao justa, nao o Um POSTO do `echo 1` nem o posto como cargo. Dito para nao
> encadear homonimos; a ponte e leitura.

**def** `TGLExt.KEhATangente.K`

> K: a tangente do angulo lido.

```lean
noncomputable def K (θ : ℝ) : ℝ := Real.tan θ
```

**def** `TGLExt.KEhATangente.crivo`

> o crivo: `K = 1`.

```lean
def crivo (θ : ℝ) : Prop := K θ = 1
```

**theorem** `TGLExt.KEhATangente.K_eq_projecao_div_derivada` (proof elided · prova elidida)

> K e a projecao transversal dividida pela sua derivada.

```lean
theorem K_eq_projecao_div_derivada (θ : ℝ) : K θ = projecaoTransversal θ / Real.cos θ := …
```

**theorem** `TGLExt.KEhATangente.K_sq_eq_custo_div_pagamento` (proof elided · prova elidida)

> `K² = |R|²/|T|²`: o quadrado da tangente e o custo sobre o pagamento, nas amplitudes de `S(θ)`.

```lean
theorem K_sq_eq_custo_div_pagamento (θ : ℝ) : K θ ^ 2 = reflectionWeight θ / faceWeight θ := …
```

**theorem** `TGLExt.KEhATangente.crivo_iff_posto` (proof elided · prova elidida)

> o crivo deixa passar so o posto: em `[0, π/2)`, `K = 1 ↔ θ = π/4`.

```lean
theorem crivo_iff_posto (θ : ℝ) (h0 : 0 ≤ θ) (h1 : θ < Real.pi / 2) : crivo θ ↔ θ = Real.pi / 4 := …
```

**theorem** `TGLExt.KEhATangente.a_selecao_justa_passa` (proof elided · prova elidida)

> a selecao justa (peso ½) passa pelo crivo.

```lean
theorem a_selecao_justa_passa : crivo (selectionAngle (1 / 2)) := …
```

**theorem** `TGLExt.KEhATangente.K_sq_no_angulo_de_miguel` (proof elided · prova elidida)

> no angulo de Miguel, `K² = β/(1 − β)`: a razao custo/pagamento da primeira reflexao.

```lean
theorem K_sq_no_angulo_de_miguel {β : ℝ} (h0 : 0 ≤ β) (h1 : β < 1) :
    K (thetaMiguel β) ^ 2 = β / (1 - β) := …
```

**theorem** `TGLExt.KEhATangente.miguel_nao_passa` (proof elided · prova elidida)

> o angulo de Miguel nao e o posto: com `β < ½`, `K² < 1`.

```lean
theorem miguel_nao_passa {β : ℝ} (h0 : 0 ≤ β) (h1 : β < 1 / 2) : K (thetaMiguel β) ^ 2 < 1 := …
```

**theorem** `TGLExt.KEhATangente.miguel_e_a_mesma_regra_de_leitura` (proof elided · prova elidida)

> Miguel e o posto sao lidos pela MESMA regra: `thetaMiguel β = selectionAngle β`, por definicao.

```lean
theorem miguel_e_a_mesma_regra_de_leitura (β : ℝ) : thetaMiguel β = selectionAngle β := …
```

**theorem** `TGLExt.KEhATangente.miguel_aponta_para_o_posto` (proof elided · prova elidida)

> Miguel aponta para o posto (operador, 02/11: «e angulo de abertura de leitura, reflete o posto, porque aponta
> pra ele»): `K²` no angulo de Miguel vale 1 exatamente no peso do posto, `β = ½`; com `β < ½` nunca o alcanca.

```lean
theorem miguel_aponta_para_o_posto {β : ℝ} (h0 : 0 ≤ β) (h1 : β < 1) :
    K (thetaMiguel β) ^ 2 = 1 ↔ β = 1 / 2 := …
```

**theorem** `TGLExt.KEhATangente.massa_derivada_eq_projecao_div_K` (proof elided · prova elidida)

> a massa lida no acorde (a derivada) e a massa lida na projecao dividida por `K`. Como θ = π/4 em toda transicao
> (`theta_eq_pi_div_four`), K = 1 e a divisao e por 1: a FORMA, nao um fato novo.

```lean
theorem massa_derivada_eq_projecao_div_K (T : TransicaoParaAMassa) :
    T.massaDerivada = T.massaProjecao / K T.theta := …
```

**theorem** `TGLExt.KEhATangente.no_posto_o_acorde_e_a_projecao` (proof elided · prova elidida)

> no posto `K = 1`: o acorde (a derivada) e a projecao sao a mesma massa (repete `massa_derivada_eq_projecao`,
> PonteDaMassa.lean:181, na forma de K).

```lean
theorem no_posto_o_acorde_e_a_projecao (T : TransicaoParaAMassa) :
    T.massaDerivada = T.massaProjecao := …
```

**def** `TGLExt.KEhATangente.transicaoLida`

> a transicao com o angulo LIDO pela regra da selecao (peso ½), em vez de escrito.

```lean
noncomputable def transicaoLida (c : TGLCoupling) (u : ℝ) (hu : 0 < u) : TransicaoParaAMassa where
  c := c
  E0 := u
  E0_pos := hu
  theta := selectionAngle (1 / 2)
  theta_nonneg := by
    rw [fair_selection_opens_forty_five]
    positivity
  theta_le := by
    rw [fair_selection_opens_forty_five]
    linarith [Real.pi_pos]
  autoconjugado := by
    rw [selection_angle_reflection (by norm_num) (by norm_num)]
    norm_num
```

**theorem** `TGLExt.KEhATangente.o_angulo_e_lido_do_absoluto` (proof elided · prova elidida)

> o angulo da transicao lida, `selectionAngle (1/2)`, coincide com o peso da face absoluta passado pela mesma regra
> (`peso_da_face_absoluta`): o ½ esta escrito na definicao e a igualdade e um `rw`; coincidencia de valor, nao ponte.

```lean
theorem o_angulo_e_lido_do_absoluto {n : Type} [Fintype n] [DecidableEq n] [Nonempty n]
    {Γ : Matrix n n ℂ} (hΓ : Γ.trace = 0) (c : TGLCoupling) (u : ℝ) (hu : 0 < u) :
    (transicaoLida c u hu).theta = selectionAngle ((gibbs (absoluteRho n) ((2 : ℂ)⁻¹ • (1 + Γ))).re) := …
```

**theorem** `TGLExt.KEhATangente.transicao_lida_eq_derivada` (proof elided · prova elidida)

> a transicao lida coincide com a construida: mesmo angulo, mesma massa `β · √2/2 · u`.

```lean
theorem transicao_lida_eq_derivada (c : TGLCoupling) (u : ℝ) (hu : 0 < u) :
    (transicaoLida c u hu).theta = (transicaoDerivada c u hu).theta ∧
    (transicaoLida c u hu).massaDerivada = c.beta * (Real.sqrt 2 / 2) * u := …
```

### `TGLExt.LeituraPreservada` · v407 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LeituraPreservada.lean)

> # Pedra da gerência c1 (02/11/2026), sobre a fala do operador; NOME RATIFICADO pelo operador em 03/11/2026 (verbatim sha16 `73466598d3419fb0`: «concordo com todos os nomes e os ratifico»); entra no kernel na v407; compilada no sandbox da v407 (k407c/final), só no trio.
>
> «nunca se chega inteiro no sentido de 100% mas se chega inteiro no sentido de perfeitamente identificável ao núcleo
> invariável da identidade mesmo que haja alteração na forma, o conteúdo preservado permite reconstruir integralmente a forma»
>
> Fora da diagonal está a forma (a coerência); na diagonal, o registro (a leitura). Dimensão finita. `dephase g (-t)` é a inversa
> algébrica: amplifica, logo não é canal físico; é conta de quem conhece o registro `t`, não processo. Vale para `t` finito.

**theorem** `TGLExt.LeituraPreservada.a_forma_se_reconstroi` (proof elided · prova elidida)

> A forma se reconstrói integralmente: conhecido o registro `t`, a inversa algébrica devolve `x`.

```lean
theorem a_forma_se_reconstroi (g : n → n → ℝ) (t : ℝ) (x : Matrix n n ℂ) :
    dephase g (-t) (dephase g t x) = x := …
```

**theorem** `TGLExt.LeituraPreservada.ha_perda` (proof elided · prova elidida)

> Há perda: fora da diagonal, com taxa positiva, a coerência cai estritamente. Nunca 100%.

```lean
theorem ha_perda (g : n → n → ℝ) (t : ℝ) (x : Matrix n n ℂ) (i j : n)
    (ht : 0 < t) (hg : 0 < g i j) (hx : x i j ≠ 0) :
    ‖dephase g t x i j‖ < ‖x i j‖ := …
```

**theorem** `TGLExt.LeituraPreservada.a_forma_nunca_zera` (proof elided · prova elidida)

> A perda nunca chega a zero: em tempo finito, coerência não nula segue não nula.

```lean
theorem a_forma_nunca_zera (g : n → n → ℝ) (t : ℝ) (x : Matrix n n ℂ) (i j : n) (hx : x i j ≠ 0) :
    dephase g t x i j ≠ 0 := …
```

**theorem** `TGLExt.LeituraPreservada.a_leitura_preservada` (proof elided · prova elidida)

> O fecho: a perda é da forma; a leitura e o total ficam; a forma se reconstrói.

```lean
theorem a_leitura_preservada (g : n → n → ℝ) (hg0 : ∀ i, g i i = 0) (t : ℝ) (ht : 0 < t)
    (x : Matrix n n ℂ) (i j : n) (hg : 0 < g i j) (hx : x i j ≠ 0) :
    ‖dephase g t x i j‖ < ‖x i j‖ ∧
    dephase g t x i j ≠ 0 ∧
    diagExpect (dephase g t x) = diagExpect x ∧
    (dephase g t x).trace = x.trace ∧
    dephase g (-t) (dephase g t x) = x := …
```

### `TGLExt.OGuarda` · v407 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OGuarda.lean)

> Pedra da gerencia c1 (02/11/2026); NOME RATIFICADO pelo operador em 03/11/2026 (verbatim sha16 `73466598d3419fb0`: «concordo com todos os nomes e os ratifico»); entra no kernel na v407; compilada no sandbox da v407 (k407c/final), so no trio.
>
> Fala do operador (02/11/2026): K como leitura que confessa o pagamento, verificacao, guarda da travessia.
> Aqui so o que um guarda precisa cumprir, escrito de modo que possa falhar:
> ler so as bordas; recibo fiel; so carimbar quem atravessa; quem desce paga; o que falta tende a 1 e nao
> chega a 1 antes do limite.
>
> K aqui e o fator de Hubble, homonimo do K modular. Nada disto diz que a natureza realiza K: `E` e dado.
> K sozinho nao confere nada: e numero para toda `E` positiva. A recusa esta na comparacao, ver `AChaveDaGuarda`.
>
> DOIS LIMITES, que nao se confundem. (a) Se `E` tende a `L > 0` (a fronteira silencia): a cobranca PARA, parcial;
> `o_que_falta_tende_a_um`. `w -> -1` sozinho nao basta: a hipotese e `E -> L > 0`. Este NAO e o Tetelestai do kernel.
> (b) Se `E` cresce sem limite (rumo a origem): `1 - 1/K` tende a 1 e fica abaixo de 1 em todo ponto finito;
> `a_cobranca_tende_a_um`, `a_cobranca_nunca_completa`. Esta e a forma de `the_payment_completes_only_in_the_limit`,
> sem ligacao de termo entre as duas pedras. Ler (b) como o Tetelestai e leitura [ONTO].

**def** `TGLExt.OGuarda.K`

> o fator da lei, entre a entrada `a` e a saida `b`.

```lean
def K (β : ℝ) (E : ℝ → ℝ) (a b : ℝ) : ℝ := (E b / E a) ^ ((2 / 3 : ℝ) * β)
```

**def** `TGLExt.OGuarda.falta`

> o que falta pagar de `a` ate o limite `L`.

```lean
def falta (β : ℝ) (E : ℝ → ℝ) (L a : ℝ) : ℝ := (E a / L) ^ ((2 / 3 : ℝ) * β)
```

**theorem** `TGLExt.OGuarda.o_recibo_le_so_as_bordas` (proof elided · prova elidida)

> o recibo so depende das bordas: nada da estrada entra.

```lean
theorem o_recibo_le_so_as_bordas (ha : 0 < E a) (hb : 0 < E b) :
    Real.log (K β E a b) = (2 / 3 : ℝ) * β * (Real.log (E b) - Real.log (E a)) := …
```

**theorem** `TGLExt.OGuarda.o_recibo_e_fiel` (proof elided · prova elidida)

> recibo fiel: com a mesma entrada, recibos iguais so para saidas iguais.

```lean
theorem o_recibo_e_fiel (hβ : β ≠ 0) (ha : 0 < E a) (hb : 0 < E b) (hc : 0 < E c) :
    K β E a b = K β E a c ↔ E b = E c := …
```

**theorem** `TGLExt.OGuarda.so_carimba_quem_atravessa` (proof elided · prova elidida)

> so carimba quem atravessa: K = 1 exatamente quando entrada e saida coincidem.

```lean
theorem so_carimba_quem_atravessa (hβ : β ≠ 0) (ha : 0 < E a) (hb : 0 < E b) :
    K β E a b = 1 ↔ E a = E b := …
```

**theorem** `TGLExt.OGuarda.quem_desce_paga` (proof elided · prova elidida)

> quem desce paga: com custo positivo e `E` maior na saida, K passa de 1.

```lean
theorem quem_desce_paga (hβ : 0 < β) (ha : 0 < E a) (hab : E a < E b) : 1 < K β E a b := …
```

**theorem** `TGLExt.OGuarda.a_conta_fecha` (proof elided · prova elidida)

> a conta fecha: do limite ate `b` e o pago de `a` a `b` vezes o que faltava de `a` ate o limite.

```lean
theorem a_conta_fecha (hL : 0 < L) (ha : 0 < E a) (hb : 0 < E b) :
    (E b / L) ^ ((2 / 3 : ℝ) * β) = K β E a b * falta β E L a := …
```

**theorem** `TGLExt.OGuarda.o_que_falta_tende_a_um` (proof elided · prova elidida)

> se `E` tende a `L`, o que falta pagar tende a 1.

```lean
theorem o_que_falta_tende_a_um {ι : Type*} {l : Filter ι} {u : ι → ℝ} (hL : 0 < L)
    (h : Tendsto (fun i => E (u i)) l (𝓝 L)) :
    Tendsto (fun i => falta β E L (u i)) l (𝓝 1) := …
```

**theorem** `TGLExt.OGuarda.antes_do_limite_sempre_falta` (proof elided · prova elidida)

> antes do limite, sempre falta: com `E a` acima de `L`, o resto passa de 1.

```lean
theorem antes_do_limite_sempre_falta (hβ : 0 < β) (hL : 0 < L) (hE : L < E a) :
    1 < falta β E L a := …
```

**theorem** `TGLExt.OGuarda.a_cobranca_tende_a_um` (proof elided · prova elidida)

> rumo a origem a cobranca tende a 1: `E` sem limite leva `1 - 1/K` a 1.

```lean
theorem a_cobranca_tende_a_um {ι : Type*} {l : Filter ι} {u : ι → ℝ} (hβ : 0 < β) (ha : 0 < E a)
    (h : Tendsto (fun i => E (u i)) l atTop) :
    Tendsto (fun i => 1 - (K β E a (u i))⁻¹) l (𝓝 1) := …
```

**theorem** `TGLExt.OGuarda.a_cobranca_nunca_completa` (proof elided · prova elidida)

> em ponto finito a cobranca nao se completa: `1 - 1/K` fica abaixo de 1.

```lean
theorem a_cobranca_nunca_completa (ha : 0 < E a) (hb : 0 < E b) : 1 - (K β E a b)⁻¹ < 1 := …
```

