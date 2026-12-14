<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 39 of 138 · parte 39 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_038.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_040.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.HorizonGNSImplementation` · v331 · 37 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/HorizonGNSImplementation.lean)

**theorem** `ChatgptAudit.Covariant053.horizon_ad_add` (proof elided · prova elidida)

```lean
theorem horizon_ad_add (P : SiteProfile) (h : TowerHorizon P)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) :
    adT h (A + B) = adT h A + adT h B := …
```

**theorem** `ChatgptAudit.Covariant053.horizon_ad_smul` (proof elided · prova elidida)

```lean
theorem horizon_ad_smul (P : SiteProfile) (h : TowerHorizon P) (c : ℂ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    adT h (c • A) = c • adT h A := …
```

**theorem** `ChatgptAudit.Covariant053.horizon_ad_one` (proof elided · prova elidida)

```lean
theorem horizon_ad_one (P : SiteProfile) (h : TowerHorizon P) :
    adT h (1 : TowerHilbert P →L[ℂ] TowerHilbert P) = 1 := …
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_inner_factor` (proof elided · prova elidida)

```lean
theorem horizon_gns_inner_factor (P : SiteProfile) (h : TowerHorizon P)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hB : B ∈ theFactorObject P) :
    inner ℂ (adT h A (hOmega P)) (adT h B (hOmega P)) =
      inner ℂ (A (hOmega P)) (B (hOmega P)) := …
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_norm_factor` (proof elided · prova elidida)

```lean
theorem horizon_gns_norm_factor (P : SiteProfile) (h : TowerHorizon P)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P) :
    ‖adT h A (hOmega P)‖ = ‖A (hOmega P)‖ := …
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_dist_factor` (proof elided · prova elidida)

```lean
theorem horizon_gns_dist_factor (P : SiteProfile) (h : TowerHorizon P)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hB : B ∈ theFactorObject P) :
    dist (adT h A (hOmega P)) (adT h B (hOmega P)) =
      dist (A (hOmega P)) (B (hOmega P)) := …
```

**def** `ChatgptAudit.Covariant053.horizonGNSPre`

> The image of a local vector need not be local, so the codomain is the complete Hilbert space.

```lean
def horizonGNSPre (P : SiteProfile) (h : TowerHorizon P) :
    TowerPre P → TowerHilbert P :=
  Quotient.lift
    (fun x : TowerPt => adT h (towerPi P x.2) (hOmega P))
    (by
      rintro x y ⟨K, hx, hy, heq⟩
      have he : towerPi P x.2 = towerPi P y.2 := by
        calc
          towerPi P x.2 = towerPi P (tPush hx x.2) := (towerPi_compat hx x.2).symm
          _ = towerPi P (tPush hy y.2) := congrArg (fun a => towerPi P a) heq
          _ = towerPi P y.2 := towerPi_compat hy y.2
      rw [he])
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_pre_tof` (proof elided · prova elidida)

```lean
theorem horizon_gns_pre_tof (P : SiteProfile) (h : TowerHorizon P)
    (N : ℕ) (A : Matrix (chainIdx N) (chainIdx N) ℂ) :
    horizonGNSPre P h (tof P N A) = adT h (towerPi P A) (hOmega P) := …
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_pre_add` (proof elided · prova elidida)

```lean
theorem horizon_gns_pre_add (P : SiteProfile) (h : TowerHorizon P)
    (x y : TowerPre P) :
    horizonGNSPre P h (x + y) = horizonGNSPre P h x + horizonGNSPre P h y := …
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_pre_smul` (proof elided · prova elidida)

```lean
theorem horizon_gns_pre_smul (P : SiteProfile) (h : TowerHorizon P)
    (c : ℂ) (x : TowerPre P) :
    horizonGNSPre P h (c • x) = c • horizonGNSPre P h x := …
```

**def** `ChatgptAudit.Covariant053.horizonGNSPreLinear`

```lean
def horizonGNSPreLinear (P : SiteProfile) (h : TowerHorizon P) :
    TowerPre P →ₗ[ℂ] TowerHilbert P where
  toFun := horizonGNSPre P h
  map_add' := horizon_gns_pre_add P h
  map_smul' := horizon_gns_pre_smul P h
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_pre_norm` (proof elided · prova elidida)

```lean
theorem horizon_gns_pre_norm (P : SiteProfile) (h : TowerHorizon P) (x : TowerPre P) :
    ‖horizonGNSPre P h x‖ = ‖x‖ := …
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_pre_isometry` (proof elided · prova elidida)

```lean
theorem horizon_gns_pre_isometry (P : SiteProfile) (h : TowerHorizon P) :
    Isometry (horizonGNSPre P h) := …
```

**def** `ChatgptAudit.Covariant053.horizonGNSMap`

```lean
def horizonGNSMap (P : SiteProfile) (h : TowerHorizon P) :
    TowerHilbert P → TowerHilbert P :=
  Completion.extension (horizonGNSPre P h)
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_map_continuous` (proof elided · prova elidida)

```lean
theorem horizon_gns_map_continuous (P : SiteProfile) (h : TowerHorizon P) :
    Continuous (horizonGNSMap P h) := …
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_map_coe` (proof elided · prova elidida)

```lean
theorem horizon_gns_map_coe (P : SiteProfile) (h : TowerHorizon P) (x : TowerPre P) :
    horizonGNSMap P h (x : TowerHilbert P) = horizonGNSPre P h x := …
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_map_add` (proof elided · prova elidida)

```lean
theorem horizon_gns_map_add (P : SiteProfile) (h : TowerHorizon P)
    (x y : TowerHilbert P) :
    horizonGNSMap P h (x + y) = horizonGNSMap P h x + horizonGNSMap P h y := …
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_map_smul` (proof elided · prova elidida)

```lean
theorem horizon_gns_map_smul (P : SiteProfile) (h : TowerHorizon P)
    (c : ℂ) (x : TowerHilbert P) :
    horizonGNSMap P h (c • x) = c • horizonGNSMap P h x := …
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_map_norm` (proof elided · prova elidida)

```lean
theorem horizon_gns_map_norm (P : SiteProfile) (h : TowerHorizon P) (x : TowerHilbert P) :
    ‖horizonGNSMap P h x‖ = ‖x‖ := …
```

**def** `ChatgptAudit.Covariant053.horizonGNSIsometry`

```lean
def horizonGNSIsometry (P : SiteProfile) (h : TowerHorizon P) :
    TowerHilbert P →ₗᵢ[ℂ] TowerHilbert P where
  toLinearMap :=
    { toFun := horizonGNSMap P h
      map_add' := horizon_gns_map_add P h
      map_smul' := horizon_gns_map_smul P h }
  norm_map' := horizon_gns_map_norm P h
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_map_apply_factor` (proof elided · prova elidida)

> Norm preservation of the state automorphism passes the local formula to every factor element.

```lean
theorem horizon_gns_map_apply_factor (P : SiteProfile) (h : TowerHorizon P)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P) :
    horizonGNSMap P h (A (hOmega P)) = adT h A (hOmega P) := …
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_map_inverse` (proof elided · prova elidida)

```lean
theorem horizon_gns_map_inverse (P : SiteProfile) (h : TowerHorizon P)
    (x : TowerHilbert P) :
    horizonGNSMap P h.inv (horizonGNSMap P h x) = x := …
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_map_right_inverse` (proof elided · prova elidida)

```lean
theorem horizon_gns_map_right_inverse (P : SiteProfile) (h : TowerHorizon P)
    (x : TowerHilbert P) :
    horizonGNSMap P h (horizonGNSMap P h.inv x) = x := …
```

**def** `ChatgptAudit.Covariant053.horizonGNSUnitary`

```lean
def horizonGNSUnitary (P : SiteProfile) (h : TowerHorizon P) :
    TowerHilbert P ≃ₗᵢ[ℂ] TowerHilbert P :=
  { horizonGNSIsometry P h with
    invFun := horizonGNSMap P h.inv
    left_inv := horizon_gns_map_inverse P h
    right_inv := horizon_gns_map_right_inverse P h }
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_apply_factor` (proof elided · prova elidida)

```lean
theorem horizon_gns_apply_factor (P : SiteProfile) (h : TowerHorizon P)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P) :
    horizonGNSUnitary P h (A (hOmega P)) = adT h A (hOmega P) := …
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_symm_apply` (proof elided · prova elidida)

```lean
theorem horizon_gns_symm_apply (P : SiteProfile) (h : TowerHorizon P)
    (x : TowerHilbert P) :
    (horizonGNSUnitary P h).symm x = horizonGNSUnitary P h.inv x := …
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_omega` (proof elided · prova elidida)

```lean
theorem horizon_gns_omega (P : SiteProfile) (h : TowerHorizon P) :
    horizonGNSUnitary P h (hOmega P) = hOmega P := …
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_inner` (proof elided · prova elidida)

```lean
theorem horizon_gns_inner (P : SiteProfile) (h : TowerHorizon P)
    (x y : TowerHilbert P) :
    inner ℂ (horizonGNSUnitary P h x) (horizonGNSUnitary P h y) = inner ℂ x y := …
```

**def** `ChatgptAudit.Covariant053.realStateGenerators`

```lean
def realStateGenerators (P : SiteProfile) : Set (TowerHilbert P) :=
  {v | ∃ A : TowerHilbert P →L[ℂ] TowerHilbert P,
    A ∈ theFactorObject P ∧ IsSelfAdjoint A ∧ v = A (hOmega P)}
```

**def** `ChatgptAudit.Covariant053.realStateSubspace`

> The one shared real state subspace; no finite-level or abstract replacement is used.

```lean
def realStateSubspace (P : SiteProfile) : Submodule ℝ (TowerHilbert P) :=
  (Submodule.span ℝ (realStateGenerators P)).topologicalClosure
```

**theorem** `ChatgptAudit.Covariant053.real_state_generator_mem` (proof elided · prova elidida)

```lean
theorem real_state_generator_mem (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hA : A ∈ theFactorObject P) (hsa : IsSelfAdjoint A) :
    A (hOmega P) ∈ realStateSubspace P := …
```

**theorem** `ChatgptAudit.Covariant053.real_state_subspace_closed` (proof elided · prova elidida)

```lean
theorem real_state_subspace_closed (P : SiteProfile) :
    IsClosed (realStateSubspace P : Set (TowerHilbert P)) := …
```

**instance** `ChatgptAudit.Covariant053.instCompleteSpaceRealStateSubspace`

```lean
instance instCompleteSpaceRealStateSubspace (P : SiteProfile) :
    CompleteSpace (realStateSubspace P) :=
  (real_state_subspace_closed P).completeSpace_coe
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_real_mem` (proof elided · prova elidida)

```lean
theorem horizon_gns_real_mem (P : SiteProfile) (h : TowerHorizon P)
    (x : TowerHilbert P) (hx : x ∈ realStateSubspace P) :
    horizonGNSUnitary P h x ∈ realStateSubspace P := …
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_real_image` (proof elided · prova elidida)

```lean
theorem horizon_gns_real_image (P : SiteProfile) (h : TowerHorizon P) :
    (horizonGNSUnitary P h) '' (realStateSubspace P : Set (TowerHilbert P)) =
      (realStateSubspace P : Set (TowerHilbert P)) := …
```

**def** `ChatgptAudit.Covariant053.horizonGNSRealUnitary`

> The same implementer restricted to the real closed state subspace.

```lean
def horizonGNSRealUnitary (P : SiteProfile) (h : TowerHorizon P) :
    realStateSubspace P ≃ₗᵢ[ℝ] realStateSubspace P where
  toFun x := ⟨horizonGNSUnitary P h x, horizon_gns_real_mem P h x x.property⟩
  invFun x := ⟨horizonGNSUnitary P h.inv x, horizon_gns_real_mem P h.inv x x.property⟩
  left_inv x := by
    apply Subtype.ext
    exact horizon_gns_map_inverse P h x
  right_inv x := by
    apply Subtype.ext
    exact horizon_gns_map_right_inverse P h x
  map_add' x y := by
    apply Subtype.ext
    exact map_add (horizonGNSUnitary P h) (x : TowerHilbert P) (y : TowerHilbert P)
  map_smul' a x := by
    apply Subtype.ext
    exact ((horizonGNSUnitary P h).toLinearEquiv.toLinearMap.restrictScalars ℝ).map_smul a x
  norm_map' x := (horizonGNSUnitary P h).norm_map x
```

**theorem** `ChatgptAudit.Covariant053.horizon_gns_real_apply` (proof elided · prova elidida)

```lean
theorem horizon_gns_real_apply (P : SiteProfile) (h : TowerHorizon P)
    (x : realStateSubspace P) :
    (horizonGNSRealUnitary P h x : TowerHilbert P) =
      horizonGNSUnitary P h (x : TowerHilbert P) := …
```

### `TGLExt.HorizontalAreaSelection` · v331 · 28 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/HorizontalAreaSelection.lean)

**abbrev** `ChatgptAudit.Orbit052.OrbitPlane`

```lean
abbrev OrbitPlane := Fin 2 → ℝ
```

**def** `ChatgptAudit.Orbit052.orbitBasisX`

```lean
def orbitBasisX : OrbitPlane := ![1, 0]
```

**def** `ChatgptAudit.Orbit052.orbitBasisY`

```lean
def orbitBasisY : OrbitPlane := ![0, 1]
```

**def** `ChatgptAudit.Orbit052.orbitQuarterTurn`

```lean
def orbitQuarterTurn : OrbitPlane →ₗ[ℝ] OrbitPlane where
  toFun v := ![-v 1, v 0]
  map_add' u v := by
    ext i
    fin_cases i
    · simp
      ring
    · simp
  map_smul' c v := by
    ext i
    fin_cases i <;> simp
```

**def** `ChatgptAudit.Orbit052.orbitDotForm`

```lean
def orbitDotForm : OrbitPlane →ₗ[ℝ] OrbitPlane →ₗ[ℝ] ℝ where
  toFun u :=
    { toFun := fun v => u 0 * v 0 + u 1 * v 1
      map_add' := by
        intro v w
        change u 0 * (v 0 + w 0) + u 1 * (v 1 + w 1) =
          (u 0 * v 0 + u 1 * v 1) + (u 0 * w 0 + u 1 * w 1)
        ring
      map_smul' := by
        intro c v
        change u 0 * (c * v 0) + u 1 * (c * v 1) =
          c * (u 0 * v 0 + u 1 * v 1)
        ring }
  map_add' := by
    intro u v
    apply LinearMap.ext
    intro w
    change (u 0 + v 0) * w 0 + (u 1 + v 1) * w 1 =
      (u 0 * w 0 + u 1 * w 1) + (v 0 * w 0 + v 1 * w 1)
    ring
  map_smul' := by
    intro c u
    apply LinearMap.ext
    intro v
    change (c * u 0) * v 0 + (c * u 1) * v 1 =
      c * (u 0 * v 0 + u 1 * v 1)
    ring
```

**def** `ChatgptAudit.Orbit052.orbitSymplectic`

> Alternating form in the generator coordinates of one unitary orbit.

```lean
def orbitSymplectic (r : ℝ) (u v : OrbitPlane) : ℝ :=
  r * (u 0 * v 1 - u 1 * v 0)
```

**def** `ChatgptAudit.Orbit052.orbitOrientedTurn`

```lean
def orbitOrientedTurn (r : ℝ) : OrbitPlane →ₗ[ℝ] OrbitPlane :=
  Real.sign r • orbitQuarterTurn
```

**def** `ChatgptAudit.Orbit052.orbitCalibratedForm`

> The chosen symplectic calibration, distinct from trace-one normalization.

```lean
def orbitCalibratedForm (r : ℝ) : OrbitPlane →ₗ[ℝ] OrbitPlane →ₗ[ℝ] ℝ :=
  |r| • orbitDotForm
```

**theorem** `ChatgptAudit.Orbit052.orbit_basis_decomposition` (proof elided · prova elidida)

```lean
theorem orbit_basis_decomposition (u : OrbitPlane) :
    u = u 0 • orbitBasisX + u 1 • orbitBasisY := …
```

**theorem** `ChatgptAudit.Orbit052.orbit_quarter_basis_x` (proof elided · prova elidida)

```lean
theorem orbit_quarter_basis_x : orbitQuarterTurn orbitBasisX = orbitBasisY := …
```

**theorem** `ChatgptAudit.Orbit052.orbit_quarter_basis_y` (proof elided · prova elidida)

```lean
theorem orbit_quarter_basis_y : orbitQuarterTurn orbitBasisY = -orbitBasisX := …
```

**theorem** `ChatgptAudit.Orbit052.orbit_quarter_square` (proof elided · prova elidida)

```lean
theorem orbit_quarter_square (u : OrbitPlane) :
    orbitQuarterTurn (orbitQuarterTurn u) = -u := …
```

**theorem** `ChatgptAudit.Orbit052.orbit_dot_apply` (proof elided · prova elidida)

```lean
theorem orbit_dot_apply (u v : OrbitPlane) :
    orbitDotForm u v = u 0 * v 0 + u 1 * v 1 := …
```

**theorem** `ChatgptAudit.Orbit052.orbit_bilinear_expansion` (proof elided · prova elidida)

```lean
theorem orbit_bilinear_expansion
    (b : OrbitPlane →ₗ[ℝ] OrbitPlane →ₗ[ℝ] ℝ) (u v : OrbitPlane) :
    b u v =
      u 0 * v 0 * b orbitBasisX orbitBasisX +
      u 0 * v 1 * b orbitBasisX orbitBasisY +
      u 1 * v 0 * b orbitBasisY orbitBasisX +
      u 1 * v 1 * b orbitBasisY orbitBasisY := …
```

**theorem** `ChatgptAudit.Orbit052.orbit_quarter_invariant_form` (proof elided · prova elidida)

> A real symmetric form invariant under this actual quarter turn is isotropic.

```lean
theorem orbit_quarter_invariant_form
    (b : OrbitPlane →ₗ[ℝ] OrbitPlane →ₗ[ℝ] ℝ)
    (hsym : FormSymmetric b)
    (hinv : ∀ u v, b (orbitQuarterTurn u) (orbitQuarterTurn v) = b u v) :
    b = b orbitBasisX orbitBasisX • orbitDotForm := …
```

**theorem** `ChatgptAudit.Orbit052.orbit_trace_one_selection` (proof elided · prova elidida)

```lean
theorem orbit_trace_one_selection
    (b : OrbitPlane →ₗ[ℝ] OrbitPlane →ₗ[ℝ] ℝ)
    (hsym : FormSymmetric b)
    (hinv : ∀ u v, b (orbitQuarterTurn u) (orbitQuarterTurn v) = b u v)
    (htrace : b orbitBasisX orbitBasisX + b orbitBasisY orbitBasisY = 1) :
    b = (1 / 2 : ℝ) • orbitDotForm := …
```

**theorem** `ChatgptAudit.Orbit052.orbit_scalar_gram` (proof elided · prova elidida)

```lean
theorem orbit_scalar_gram (c : ℝ) :
    formGram (c • orbitDotForm) orbitBasisX orbitBasisY = !![c, 0; 0, c] := …
```

**theorem** `ChatgptAudit.Orbit052.orbit_scalar_area` (proof elided · prova elidida)

```lean
theorem orbit_scalar_area (c : ℝ) (hc : 0 ≤ c) :
    formArea (c • orbitDotForm) orbitBasisX orbitBasisY = c := …
```

**theorem** `ChatgptAudit.Orbit052.orbit_trace_one_area` (proof elided · prova elidida)

```lean
theorem orbit_trace_one_area
    (b : OrbitPlane →ₗ[ℝ] OrbitPlane →ₗ[ℝ] ℝ)
    (hsym : FormSymmetric b)
    (hinv : ∀ u v, b (orbitQuarterTurn u) (orbitQuarterTurn v) = b u v)
    (htrace : b orbitBasisX orbitBasisX + b orbitBasisY orbitBasisY = 1) :
    formArea b orbitBasisX orbitBasisY = 1 / 2 := …
```

**theorem** `ChatgptAudit.Orbit052.orbit_selected_trace_in_orthonormal_pair` (proof elided · prova elidida)

> The diagonal sum for unit vectors; in particular for every orthonormal basis.

```lean
theorem orbit_selected_trace_in_orthonormal_pair (c : ℝ) (u v : OrbitPlane)
    (hu : orbitDotForm u u = 1) (hv : orbitDotForm v v = 1) :
    (c • orbitDotForm) u u + (c • orbitDotForm) v v = 2 * c := …
```

**theorem** `ChatgptAudit.Orbit052.orbit_sign_times_self` (proof elided · prova elidida)

```lean
theorem orbit_sign_times_self (r : ℝ) : Real.sign r * r = |r| := …
```

**theorem** `ChatgptAudit.Orbit052.orbit_calibration_identity` (proof elided · prova elidida)

```lean
theorem orbit_calibration_identity (r : ℝ) (u v : OrbitPlane) :
    orbitSymplectic r u (orbitOrientedTurn r v) = orbitCalibratedForm r u v := …
```

**theorem** `ChatgptAudit.Orbit052.orbit_oriented_square` (proof elided · prova elidida)

```lean
theorem orbit_oriented_square (r : ℝ) (hr : r ≠ 0) (u : OrbitPlane) :
    orbitOrientedTurn r (orbitOrientedTurn r u) = -u := …
```

**theorem** `ChatgptAudit.Orbit052.orbit_calibration_compatibility` (proof elided · prova elidida)

> With g(u,v)=Omega(u,Qv), compatibility has the negative sign on g(u,Qv).

```lean
theorem orbit_calibration_compatibility (r : ℝ) (hr : r ≠ 0) (u v : OrbitPlane) :
    orbitSymplectic r u v = -orbitCalibratedForm r u (orbitOrientedTurn r v) := …
```

**theorem** `ChatgptAudit.Orbit052.orbit_calibrated_symmetric` (proof elided · prova elidida)

```lean
theorem orbit_calibrated_symmetric (r : ℝ) : FormSymmetric (orbitCalibratedForm r) := …
```

**theorem** `ChatgptAudit.Orbit052.orbit_calibrated_positive` (proof elided · prova elidida)

```lean
theorem orbit_calibrated_positive (r : ℝ) (hr : r ≠ 0) :
    FormPositive (orbitCalibratedForm r) := …
```

**theorem** `ChatgptAudit.Orbit052.orbit_calibrated_area` (proof elided · prova elidida)

```lean
theorem orbit_calibrated_area (r : ℝ) :
    formArea (orbitCalibratedForm r) orbitBasisX orbitBasisY = |r| := …
```

**theorem** `ChatgptAudit.Orbit052.orbit_zero_calibration` (proof elided · prova elidida)

```lean
theorem orbit_zero_calibration :
    orbitCalibratedForm 0 = 0 ∧ orbitOrientedTurn 0 = 0 := …
```

### `TGLExt.LocalHorizontalPauli` · v331 · 34 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LocalHorizontalPauli.lean)

**def** `ChatgptAudit.Orbit052.pauliHorizontal`

> Real generators in the first-site Pauli plane, inside the existing tower.

```lean
def pauliHorizontal (P : SiteProfile) (v : Fin 2 → ℝ) :
    TowerHilbert P →L[ℂ] TowerHilbert P :=
  (v 0 : ℂ) • sitePauliX P 0 + (v 1 : ℂ) • sitePauliY P 0
```

**theorem** `ChatgptAudit.Orbit052.pauli_horizontal_add` (proof elided · prova elidida)

```lean
theorem pauli_horizontal_add (P : SiteProfile) (u v : Fin 2 → ℝ) :
    pauliHorizontal P (u + v) = pauliHorizontal P u + pauliHorizontal P v := …
```

**theorem** `ChatgptAudit.Orbit052.pauli_horizontal_smul` (proof elided · prova elidida)

```lean
theorem pauli_horizontal_smul (P : SiteProfile) (a : ℝ) (v : Fin 2 → ℝ) :
    pauliHorizontal P (a • v) = (a : ℂ) • pauliHorizontal P v := …
```

**theorem** `ChatgptAudit.Orbit052.pauli_horizontal_basis_x` (proof elided · prova elidida)

```lean
theorem pauli_horizontal_basis_x (P : SiteProfile) :
    pauliHorizontal P ![1, 0] = sitePauliX P 0 := …
```

**theorem** `ChatgptAudit.Orbit052.pauli_horizontal_basis_y` (proof elided · prova elidida)

```lean
theorem pauli_horizontal_basis_y (P : SiteProfile) :
    pauliHorizontal P ![0, 1] = sitePauliY P 0 := …
```

**theorem** `ChatgptAudit.Orbit052.pauli_horizontal_mem_factor` (proof elided · prova elidida)

```lean
theorem pauli_horizontal_mem_factor (P : SiteProfile) (v : Fin 2 → ℝ) :
    pauliHorizontal P v ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.Orbit052.pauli_horizontal_selfadjoint` (proof elided · prova elidida)

```lean
theorem pauli_horizontal_selfadjoint (P : SiteProfile) (v : Fin 2 → ℝ) :
    IsSelfAdjoint (pauliHorizontal P v) := …
```

**theorem** `ChatgptAudit.Orbit052.pauli_horizontal_state` (proof elided · prova elidida)

```lean
theorem pauli_horizontal_state (P : SiteProfile) (v : Fin 2 → ℝ) :
    omegaState P (pauliHorizontal P v) = 0 := …
```

**theorem** `ChatgptAudit.Orbit052.aperiodic_expectation_local` (proof elided · prova elidida)

> The already constructed expectation agrees with local pinching by orthogonality.

```lean
theorem aperiodic_expectation_local (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    (aperiodicExpectationInput P).E (towerPi P a) =
      towerPi P (specExpect (towerW P N) a) := …
```

**theorem** `ChatgptAudit.Orbit052.aperiodic_pauli_x_zero` (proof elided · prova elidida)

> Pinching is the restriction of the constructed aperiodic expectation.

```lean
theorem aperiodic_pauli_x_zero (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) :
    (aperiodicExpectationInput P).E (sitePauliX P 0) = 0 := …
```

**theorem** `ChatgptAudit.Orbit052.aperiodic_pauli_y_zero` (proof elided · prova elidida)

```lean
theorem aperiodic_pauli_y_zero (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) :
    (aperiodicExpectationInput P).E (sitePauliY P 0) = 0 := …
```

**theorem** `ChatgptAudit.Orbit052.pauli_horizontal_expectation` (proof elided · prova elidida)

```lean
theorem pauli_horizontal_expectation (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2)
    (v : Fin 2 → ℝ) :
    (aperiodicExpectationInput P).E (pauliHorizontal P v) = 0 := …
```

**theorem** `ChatgptAudit.Orbit052.pauli_horizontal_pairing` (proof elided · prova elidida)

> The full complex pairing retains its alternating imaginary component.

```lean
theorem pauli_horizontal_pairing (P : SiteProfile) (u v : Fin 2 → ℝ) :
    omegaState P (star (pauliHorizontal P u) * pauliHorizontal P v) =
      ((u 0 * v 0 + u 1 * v 1 : ℝ) : ℂ) +
        Complex.I * (((2 * P.w 0 - 1) * (u 0 * v 1 - u 1 * v 0) : ℝ) : ℂ) := …
```

**theorem** `ChatgptAudit.Orbit052.pauli_horizontal_re_pairing` (proof elided · prova elidida)

```lean
theorem pauli_horizontal_re_pairing (P : SiteProfile) (u v : Fin 2 → ℝ) :
    (omegaState P (star (pauliHorizontal P u) * pauliHorizontal P v)).re =
      u 0 * v 0 + u 1 * v 1 := …
```

**theorem** `ChatgptAudit.Orbit052.pauli_horizontal_im_pairing` (proof elided · prova elidida)

```lean
theorem pauli_horizontal_im_pairing (P : SiteProfile) (u v : Fin 2 → ℝ) :
    (omegaState P (star (pauliHorizontal P u) * pauliHorizontal P v)).im =
      (2 * P.w 0 - 1) * (u 0 * v 1 - u 1 * v 0) := …
```

**theorem** `ChatgptAudit.Orbit052.pauli_horizontal_gns_norm_sq` (proof elided · prova elidida)

```lean
theorem pauli_horizontal_gns_norm_sq (P : SiteProfile) (v : Fin 2 → ℝ) :
    ‖pauliHorizontal P v (hOmega P)‖ ^ 2 = (v 0)^2 + (v 1)^2 := …
```

**theorem** `ChatgptAudit.Orbit052.pauli_x_gns_norm` (proof elided · prova elidida)

```lean
theorem pauli_x_gns_norm (P : SiteProfile) :
    ‖sitePauliX P 0 (hOmega P)‖ = 1 := …
```

**theorem** `ChatgptAudit.Orbit052.pauli_y_gns_norm` (proof elided · prova elidida)

```lean
theorem pauli_y_gns_norm (P : SiteProfile) :
    ‖sitePauliY P 0 (hOmega P)‖ = 1 := …
```

**theorem** `ChatgptAudit.Orbit052.pauli_xy_gns_pairing` (proof elided · prova elidida)

```lean
theorem pauli_xy_gns_pairing (P : SiteProfile) :
    inner ℂ (sitePauliX P 0 (hOmega P)) (sitePauliY P 0 (hOmega P)) =
      Complex.I * ((2 * P.w 0 - 1 : ℝ) : ℂ) := …
```

**def** `ChatgptAudit.Orbit052.horizontalReading`

> The real reading of an existing035 unitary state curve.

```lean
def horizontalReading (P : SiteProfile) (v : Fin 2 → ℝ)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P) (t : ℝ) : ℝ :=
  (orbitExpectation P (pauliHorizontal P v) 0 B t 0).re
```

**theorem** `ChatgptAudit.Orbit052.horizontal_x_commutator` (proof elided · prova elidida)

```lean
theorem horizontal_x_commutator (P : SiteProfile) (v : Fin 2 → ℝ) :
    Complex.I * omegaState P
      (sitePauliX P 0 * pauliHorizontal P v - pauliHorizontal P v * sitePauliX P 0) =
      ((-2 * (2 * P.w 0 - 1) * v 1 : ℝ) : ℂ) := …
```

**theorem** `ChatgptAudit.Orbit052.horizontal_y_commutator` (proof elided · prova elidida)

```lean
theorem horizontal_y_commutator (P : SiteProfile) (v : Fin 2 → ℝ) :
    Complex.I * omegaState P
      (sitePauliY P 0 * pauliHorizontal P v - pauliHorizontal P v * sitePauliY P 0) =
      ((2 * (2 * P.w 0 - 1) * v 0 : ℝ) : ℂ) := …
```

**theorem** `ChatgptAudit.Orbit052.horizontal_x_reading_derivative` (proof elided · prova elidida)

```lean
theorem horizontal_x_reading_derivative (P : SiteProfile) (v : Fin 2 → ℝ) :
    HasDerivAt (horizontalReading P v (sitePauliX P 0))
      (-2 * (2 * P.w 0 - 1) * v 1) 0 := …
```

**theorem** `ChatgptAudit.Orbit052.horizontal_y_reading_derivative` (proof elided · prova elidida)

```lean
theorem horizontal_y_reading_derivative (P : SiteProfile) (v : Fin 2 → ℝ) :
    HasDerivAt (horizontalReading P v (sitePauliY P 0))
      (2 * (2 * P.w 0 - 1) * v 0) 0 := …
```

**def** `ChatgptAudit.Orbit052.horizontalResponse`

> Both components are actual derivatives, not an assigned response matrix.

```lean
def horizontalResponse (P : SiteProfile) (v : Fin 2 → ℝ) : Fin 2 → ℝ :=
  ![deriv (horizontalReading P v (sitePauliX P 0)) 0,
    deriv (horizontalReading P v (sitePauliY P 0)) 0]
```

**theorem** `ChatgptAudit.Orbit052.horizontal_response_formula` (proof elided · prova elidida)

```lean
theorem horizontal_response_formula (P : SiteProfile) (v : Fin 2 → ℝ) :
    horizontalResponse P v =
      ![-2 * (2 * P.w 0 - 1) * v 1, 2 * (2 * P.w 0 - 1) * v 0] := …
```

**def** `ChatgptAudit.Orbit052.horizontalResponseMatrix`

```lean
def horizontalResponseMatrix (P : SiteProfile) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![horizontalResponse P ![1, 0] 0, horizontalResponse P ![0, 1] 0;
     horizontalResponse P ![1, 0] 1, horizontalResponse P ![0, 1] 1]
```

**theorem** `ChatgptAudit.Orbit052.horizontal_response_matrix` (proof elided · prova elidida)

```lean
theorem horizontal_response_matrix (P : SiteProfile) :
    horizontalResponseMatrix P =
      !![0, -2 * (2 * P.w 0 - 1); 2 * (2 * P.w 0 - 1), 0] := …
```

**theorem** `ChatgptAudit.Orbit052.horizontal_response_determinant` (proof elided · prova elidida)

```lean
theorem horizontal_response_determinant (P : SiteProfile) :
    (horizontalResponseMatrix P).det = 4 * (2 * P.w 0 - 1)^2 := …
```

**theorem** `ChatgptAudit.Orbit052.horizontal_response_injective` (proof elided · prova elidida)

```lean
theorem horizontal_response_injective (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) :
    Function.Injective (horizontalResponse P) := …
```

**theorem** `ChatgptAudit.Orbit052.horizontal_state_tangent_separates` (proof elided · prova elidida)

> Equality of all global state readings forces equality of these local orbit tangents.

```lean
theorem horizontal_state_tangent_separates (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2)
    (u v : Fin 2 → ℝ)
    (h : ∀ B ∈ theFactorObject P,
      deriv (horizontalReading P u B) 0 = deriv (horizontalReading P v B) 0) :
    u = v := …
```

**theorem** `ChatgptAudit.Orbit052.horizontal_response_tracial` (proof elided · prova elidida)

```lean
theorem horizontal_response_tracial (P : SiteProfile) (hp : P.w 0 = 1 / 2)
    (v : Fin 2 → ℝ) : horizontalResponse P v = 0 := …
```

**theorem** `ChatgptAudit.Orbit052.aperiodic_pauli_x_tracial` (proof elided · prova elidida)

```lean
theorem aperiodic_pauli_x_tracial (P : SiteProfile) (hp : P.w 0 = 1 / 2) :
    (aperiodicExpectationInput P).E (sitePauliX P 0) = sitePauliX P 0 := …
```

**theorem** `ChatgptAudit.Orbit052.aperiodic_pauli_y_tracial` (proof elided · prova elidida)

```lean
theorem aperiodic_pauli_y_tracial (P : SiteProfile) (hp : P.w 0 = 1 / 2) :
    (aperiodicExpectationInput P).E (sitePauliY P 0) = sitePauliY P 0 := …
```

### `TGLExt.LocalPolarizerWitness` · v331 · 41 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LocalPolarizerWitness.lean)

**def** `ChatgptAudit.Covariant053.localPolarizerMatrix`

> The local representative of the real state polarizer.

```lean
def localPolarizerMatrix (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) : Matrix (chainIdx N) (chainIdx N) ℂ :=
  fun i j => Complex.I * (((towerW P N i - towerW P N j) /
    (towerW P N i + towerW P N j) : ℝ) : ℂ) * a i j
```

**theorem** `ChatgptAudit.Covariant053.local_polarizer_hermitian` (proof elided · prova elidida)

```lean
theorem local_polarizer_hermitian (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (ha : a.IsHermitian) :
    (localPolarizerMatrix P N a).IsHermitian := …
```

**theorem** `ChatgptAudit.Covariant053.local_polarizer_sylvester` (proof elided · prova elidida)

```lean
theorem local_polarizer_sylvester (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    (diagonal fun i => (towerW P N i : ℂ)) * localPolarizerMatrix P N a +
      localPolarizerMatrix P N a * (diagonal fun i => (towerW P N i : ℂ)) =
    Complex.I • ((diagonal fun i => (towerW P N i : ℂ)) * a -
      a * (diagonal fun i => (towerW P N i : ℂ))) := …
```

**theorem** `ChatgptAudit.Covariant053.local_state_star` (proof elided · prova elidida)

```lean
theorem local_state_star (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    star (tState P N a) = tState P N aᴴ := …
```

**theorem** `ChatgptAudit.Covariant053.local_polarizer_pairing` (proof elided · prova elidida)

```lean
theorem local_polarizer_pairing (P : SiteProfile) (N : ℕ)
    (a x : Matrix (chainIdx N) (chainIdx N) ℂ)
    (ha : a.IsHermitian) (hx : x.IsHermitian) :
    (tState P N (x * localPolarizerMatrix P N a)).re = (tState P N (x * a)).im := …
```

**theorem** `ChatgptAudit.Covariant053.tower_local_selfadjoint` (proof elided · prova elidida)

```lean
theorem tower_local_selfadjoint (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (ha : a.IsHermitian) :
    IsSelfAdjoint (towerPi P a) := …
```

**theorem** `ChatgptAudit.Covariant053.state_polarizer_local` (proof elided · prova elidida)

> Equality with the global operator is tested against every self-adjoint factor element.

```lean
theorem state_polarizer_local (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (ha : a.IsHermitian) :
    statePolarizer P (towerPi P a (hOmega P)) =
      towerPi P (localPolarizerMatrix P N a) (hOmega P) := …
```

**theorem** `ChatgptAudit.Covariant053.local_operator_pairing` (proof elided · prova elidida)

```lean
theorem local_operator_pairing (P : SiteProfile) (N : ℕ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    inner ℂ (towerPi P a (hOmega P)) (towerPi P b (hOmega P)) =
      tState P N (aᴴ * b) := …
```

**def** `ChatgptAudit.Covariant053.doubleFlipXMatrix`

> The second test is the raw 00-to-11 flip, with GNS square norm 5/9.

```lean
def doubleFlipXMatrix : Matrix (chainIdx 1) (chainIdx 1) ℂ :=
  Matrix.single (0, 0) (1, 1) 1 + Matrix.single (1, 1) (0, 0) 1
```

**def** `ChatgptAudit.Covariant053.doubleFlipYMatrix`

```lean
def doubleFlipYMatrix : Matrix (chainIdx 1) (chainIdx 1) ℂ :=
  (-Complex.I) • Matrix.single (0, 0) (1, 1) 1 +
    Complex.I • Matrix.single (1, 1) (0, 0) 1
```

**def** `ChatgptAudit.Covariant053.doubleFlipX`

```lean
def doubleFlipX : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference :=
  towerPi thirdThermalReference doubleFlipXMatrix
```

**def** `ChatgptAudit.Covariant053.doubleFlipY`

```lean
def doubleFlipY : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference :=
  towerPi thirdThermalReference doubleFlipYMatrix
```

**theorem** `ChatgptAudit.Covariant053.double_flip_x_hermitian` (proof elided · prova elidida)

```lean
theorem double_flip_x_hermitian : doubleFlipXMatrix.IsHermitian := …
```

**theorem** `ChatgptAudit.Covariant053.double_flip_y_hermitian` (proof elided · prova elidida)

```lean
theorem double_flip_y_hermitian : doubleFlipYMatrix.IsHermitian := …
```

**theorem** `ChatgptAudit.Covariant053.double_flip_x_mem_factor` (proof elided · prova elidida)

```lean
theorem double_flip_x_mem_factor : doubleFlipX ∈ theFactorObject thirdThermalReference := …
```

**theorem** `ChatgptAudit.Covariant053.double_flip_y_mem_factor` (proof elided · prova elidida)

```lean
theorem double_flip_y_mem_factor : doubleFlipY ∈ theFactorObject thirdThermalReference := …
```

**theorem** `ChatgptAudit.Covariant053.double_flip_x_selfadjoint` (proof elided · prova elidida)

```lean
theorem double_flip_x_selfadjoint : IsSelfAdjoint doubleFlipX := …
```

**theorem** `ChatgptAudit.Covariant053.double_flip_y_selfadjoint` (proof elided · prova elidida)

```lean
theorem double_flip_y_selfadjoint : IsSelfAdjoint doubleFlipY := …
```

**theorem** `ChatgptAudit.Covariant053.local_real_smul_action` (proof elided · prova elidida)

```lean
theorem local_real_smul_action (P : SiteProfile) (N : ℕ) (c : ℝ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerPi P ((c : ℂ) • a) (hOmega P) = c • towerPi P a (hOmega P) := …
```

**theorem** `ChatgptAudit.Covariant053.first_pauli_polarizer_x` (proof elided · prova elidida)

```lean
theorem first_pauli_polarizer_x :
    statePolarizer thirdThermalReference (sitePauliX thirdThermalReference 0 (hOmega _)) =
      (1 / 3 : ℝ) • sitePauliY thirdThermalReference 0 (hOmega _) := …
```

**theorem** `ChatgptAudit.Covariant053.first_pauli_polarizer_y` (proof elided · prova elidida)

```lean
theorem first_pauli_polarizer_y :
    statePolarizer thirdThermalReference (sitePauliY thirdThermalReference 0 (hOmega _)) =
      (-1 / 3 : ℝ) • sitePauliX thirdThermalReference 0 (hOmega _) := …
```

**theorem** `ChatgptAudit.Covariant053.double_flip_polarizer_x` (proof elided · prova elidida)

```lean
theorem double_flip_polarizer_x :
    statePolarizer thirdThermalReference (doubleFlipX (hOmega _)) =
      (3 / 5 : ℝ) • doubleFlipY (hOmega _) := …
```

**theorem** `ChatgptAudit.Covariant053.double_flip_polarizer_y` (proof elided · prova elidida)

```lean
theorem double_flip_polarizer_y :
    statePolarizer thirdThermalReference (doubleFlipY (hOmega _)) =
      (-3 / 5 : ℝ) • doubleFlipX (hOmega _) := …
```

**theorem** `ChatgptAudit.Covariant053.double_flip_x_expectation` (proof elided · prova elidida)

```lean
theorem double_flip_x_expectation :
    (aperiodicExpectationInput thirdThermalReference).E doubleFlipX = 0 := …
```

**theorem** `ChatgptAudit.Covariant053.double_flip_y_expectation` (proof elided · prova elidida)

```lean
theorem double_flip_y_expectation :
    (aperiodicExpectationInput thirdThermalReference).E doubleFlipY = 0 := …
```

**theorem** `ChatgptAudit.Covariant053.double_flip_state_products` (proof elided · prova elidida)

```lean
theorem double_flip_state_products :
    omegaState thirdThermalReference (doubleFlipX * doubleFlipX) = (5 / 9 : ℂ) ∧
    omegaState thirdThermalReference (doubleFlipY * doubleFlipY) = (5 / 9 : ℂ) ∧
    omegaState thirdThermalReference (doubleFlipX * doubleFlipY) = -Complex.I / 3 ∧
    omegaState thirdThermalReference (doubleFlipY * doubleFlipX) = Complex.I / 3 := …
```

**theorem** `ChatgptAudit.Covariant053.double_flip_real_gram` (proof elided · prova elidida)

```lean
theorem double_flip_real_gram :
    (inner ℂ (doubleFlipX (hOmega _)) (doubleFlipX (hOmega _))).re = 5 / 9 ∧
    (inner ℂ (doubleFlipY (hOmega _)) (doubleFlipY (hOmega _))).re = 5 / 9 ∧
    (inner ℂ (doubleFlipX (hOmega _)) (doubleFlipY (hOmega _))).re = 0 ∧
    (inner ℂ (doubleFlipY (hOmega _)) (doubleFlipX (hOmega _))).re = 0 := …
```

**theorem** `ChatgptAudit.Covariant053.double_flip_norm_squares` (proof elided · prova elidida)

```lean
theorem double_flip_norm_squares :
    ‖doubleFlipX (hOmega thirdThermalReference)‖ ^ 2 = 5 / 9 ∧
    ‖doubleFlipY (hOmega thirdThermalReference)‖ ^ 2 = 5 / 9 := …
```

**def** `ChatgptAudit.Covariant053.doubleFlipHorizontal`

> Two parameters in actual unitary state curves, with fixed measured observables.

```lean
def doubleFlipHorizontal (u : Fin 2 → ℝ) :
    TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference :=
  (u 0 : ℂ) • doubleFlipX + (u 1 : ℂ) • doubleFlipY
```

**theorem** `ChatgptAudit.Covariant053.double_flip_horizontal_mem_factor` (proof elided · prova elidida)

```lean
theorem double_flip_horizontal_mem_factor (u : Fin 2 → ℝ) :
    doubleFlipHorizontal u ∈ theFactorObject thirdThermalReference := …
```

**theorem** `ChatgptAudit.Covariant053.double_flip_horizontal_selfadjoint` (proof elided · prova elidida)

```lean
theorem double_flip_horizontal_selfadjoint (u : Fin 2 → ℝ) :
    IsSelfAdjoint (doubleFlipHorizontal u) := …
```

**theorem** `ChatgptAudit.Covariant053.double_flip_horizontal_expectation` (proof elided · prova elidida)

```lean
theorem double_flip_horizontal_expectation (u : Fin 2 → ℝ) :
    (aperiodicExpectationInput thirdThermalReference).E (doubleFlipHorizontal u) = 0 := …
```

**def** `ChatgptAudit.Covariant053.doubleFlipReading`

```lean
def doubleFlipReading (u : Fin 2 → ℝ)
    (B : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference)
    (t : ℝ) : ℝ := (orbitExpectation thirdThermalReference (doubleFlipHorizontal u) 0 B t 0).re
```

**theorem** `ChatgptAudit.Covariant053.double_flip_x_commutator` (proof elided · prova elidida)

```lean
theorem double_flip_x_commutator (u : Fin 2 → ℝ) :
    Complex.I * omegaState thirdThermalReference
      (doubleFlipX * doubleFlipHorizontal u - doubleFlipHorizontal u * doubleFlipX) =
      ((2 * u 1 / 3 : ℝ) : ℂ) := …
```

**theorem** `ChatgptAudit.Covariant053.double_flip_y_commutator` (proof elided · prova elidida)

```lean
theorem double_flip_y_commutator (u : Fin 2 → ℝ) :
    Complex.I * omegaState thirdThermalReference
      (doubleFlipY * doubleFlipHorizontal u - doubleFlipHorizontal u * doubleFlipY) =
      ((-2 * u 0 / 3 : ℝ) : ℂ) := …
```

**theorem** `ChatgptAudit.Covariant053.double_flip_x_reading_derivative` (proof elided · prova elidida)

```lean
theorem double_flip_x_reading_derivative (u : Fin 2 → ℝ) :
    HasDerivAt (doubleFlipReading u doubleFlipX) (2 * u 1 / 3) 0 := …
```

**theorem** `ChatgptAudit.Covariant053.double_flip_y_reading_derivative` (proof elided · prova elidida)

```lean
theorem double_flip_y_reading_derivative (u : Fin 2 → ℝ) :
    HasDerivAt (doubleFlipReading u doubleFlipY) (-2 * u 0 / 3) 0 := …
```

**def** `ChatgptAudit.Covariant053.doubleFlipResponse`

```lean
def doubleFlipResponse (u : Fin 2 → ℝ) : Fin 2 → ℝ :=
  ![deriv (doubleFlipReading u doubleFlipX) 0, deriv (doubleFlipReading u doubleFlipY) 0]
```

**theorem** `ChatgptAudit.Covariant053.double_flip_response_formula` (proof elided · prova elidida)

```lean
theorem double_flip_response_formula (u : Fin 2 → ℝ) :
    doubleFlipResponse u = ![2 * u 1 / 3, -2 * u 0 / 3] := …
```

**theorem** `ChatgptAudit.Covariant053.double_flip_response_injective` (proof elided · prova elidida)

```lean
theorem double_flip_response_injective : Function.Injective doubleFlipResponse := …
```

**theorem** `ChatgptAudit.Covariant053.double_flip_effective_directions` (proof elided · prova elidida)

> Zero response in all self-adjoint measurements forces a zero parameter direction.

```lean
theorem double_flip_effective_directions (u v : Fin 2 → ℝ)
    (h : ∀ B ∈ theFactorObject thirdThermalReference, IsSelfAdjoint B →
      deriv (doubleFlipReading u B) 0 = deriv (doubleFlipReading v B) 0) : u = v := …
```

### `TGLExt.ModularCostDerivative` · v331 · 25 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularCostDerivative.lean)

**def** `ChatgptAudit.Cost054.omegaRealContinuous`

> The real expectation is a continuous real-linear functional.

```lean
def omegaRealContinuous (P : SiteProfile) :
    (TowerHilbert P →L[ℂ] TowerHilbert P) →L[ℝ] ℝ :=
  Complex.reCLM.comp ((omegaContinuous P).restrictScalars ℝ)
```

**theorem** `ChatgptAudit.Cost054.omega_real_continuous_apply` (proof elided · prova elidida)

```lean
theorem omega_real_continuous_apply (P : SiteProfile)
    (B : TowerHilbert P →L[ℂ] TowerHilbert P) :
    omegaRealContinuous P B = (omegaState P B).re := …
```

**theorem** `ChatgptAudit.Cost054.bounded_phase_negative_generator` (proof elided · prova elidida)

```lean
theorem bounded_phase_negative_generator (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (t : ℝ) :
    boundedPhase P (-A) t = boundedPhase P A (-t) := …
```

**theorem** `ChatgptAudit.Cost054.negative_phase_derivative` (proof elided · prova elidida)

```lean
theorem negative_phase_derivative (P : SiteProfile)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (t : ℝ) :
    HasDerivAt (fun s : ℝ => boundedPhase P A (-s))
      (-(boundedPhase P A (-t) * (Complex.I • A))) t := …
```

**def** `ChatgptAudit.Cost054.unitaryConjugationVelocity`

> Product-rule velocity; no derivative is taken as a definition of the cost.

```lean
def unitaryConjugationVelocity (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) (t : ℝ) :
    TowerHilbert P →L[ℂ] TowerHilbert P :=
  -(boundedPhase P A (-t) * (Complex.I • A) * B * boundedPhase P A t) +
    boundedPhase P A (-t) * B * boundedPhase P A t * (Complex.I • A)
```

**theorem** `ChatgptAudit.Cost054.unitary_conjugation_has_derivative` (proof elided · prova elidida)

```lean
theorem unitary_conjugation_has_derivative (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : IsSelfAdjoint A) (t : ℝ) :
    HasDerivAt (unitaryConjugation P A B) (unitaryConjugationVelocity P A B t) t := …
```

**def** `ChatgptAudit.Cost054.doubleModularCommutator`

> Minus the double commutator [A,[A,B]].

```lean
def doubleModularCommutator (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) :
    TowerHilbert P →L[ℂ] TowerHilbert P :=
  -(A * A * B) + A * B * A + A * B * A - B * (A * A)
```

**theorem** `ChatgptAudit.Cost054.unitary_velocity_derivative_zero` (proof elided · prova elidida)

```lean
theorem unitary_velocity_derivative_zero (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) :
    HasDerivAt (unitaryConjugationVelocity P A B) (doubleModularCommutator P A B) 0 := …
```

**def** `ChatgptAudit.Cost054.unitaryEnergy`

```lean
def unitaryEnergy (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) (t : ℝ) : ℝ :=
  (omegaState P (unitaryConjugation P A B t)).re
```

**def** `ChatgptAudit.Cost054.unitaryEnergyVelocity`

```lean
def unitaryEnergyVelocity (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) (t : ℝ) : ℝ :=
  (omegaState P (unitaryConjugationVelocity P A B t)).re
```

**theorem** `ChatgptAudit.Cost054.unitary_energy_derivative` (proof elided · prova elidida)

```lean
theorem unitary_energy_derivative (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : IsSelfAdjoint A) (t : ℝ) :
    HasDerivAt (unitaryEnergy P A B) (unitaryEnergyVelocity P A B t) t := …
```

**theorem** `ChatgptAudit.Cost054.unitary_energy_velocity_zero` (proof elided · prova elidida)

```lean
theorem unitary_energy_velocity_zero (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) :
    unitaryEnergyVelocity P A B 0 = (Complex.I * omegaState P (B*A-A*B)).re := …
```

**theorem** `ChatgptAudit.Cost054.unitary_energy_velocity_derivative` (proof elided · prova elidida)

```lean
theorem unitary_energy_velocity_derivative (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) :
    HasDerivAt (unitaryEnergyVelocity P A B)
      (omegaState P (doubleModularCommutator P A B)).re 0 := …
```

**theorem** `ChatgptAudit.Cost054.unitary_energy_second_derivative` (proof elided · prova elidida)

```lean
theorem unitary_energy_second_derivative (P : SiteProfile)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : IsSelfAdjoint A) :
    HasDerivAt (deriv (unitaryEnergy P A B))
      (omegaState P (doubleModularCommutator P A B)).re 0 := …
```

**theorem** `ChatgptAudit.Cost054.quadratic_response_from_velocity` (proof elided · prova elidida)

> Second-order response from actual derivatives, with the factor one half explicit.

```lean
theorem quadratic_response_from_velocity (f v : ℝ → ℝ) (c : ℝ)
    (hf : ∀ t, HasDerivAt f (v t) t) (hv : HasDerivAt v c 0) (hv0 : v 0=0) :
    Tendsto (fun t => (f t-f 0)/t^2) (𝓝[≠] 0) (𝓝 (c/2)) := …
```

**def** `ChatgptAudit.Cost054.localModularMatrix`

```lean
def localModularMatrix (P : SiteProfile) (N : ℕ) :
    Matrix (chainIdx N) (chainIdx N) ℂ :=
  Matrix.diagonal (fun i => ((-Real.log (towerW P N i) : ℝ) : ℂ))
```

**def** `ChatgptAudit.Cost054.localModularObservable`

```lean
def localModularObservable (P : SiteProfile) (N : ℕ) :
    TowerHilbert P →L[ℂ] TowerHilbert P :=
  towerPi P (localModularMatrix P N)
```

**def** `ChatgptAudit.Cost054.finiteModularEnergy`

```lean
def finiteModularEnergy (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) : ℝ → ℝ :=
  unitaryEnergy P (towerPi P a) (localModularObservable P N)
```

**theorem** `ChatgptAudit.Cost054.local_modular_matrix_hermitian` (proof elided · prova elidida)

```lean
theorem local_modular_matrix_hermitian (P : SiteProfile) (N : ℕ) :
    (localModularMatrix P N).IsHermitian := …
```

**theorem** `ChatgptAudit.Cost054.local_modular_commutator_state` (proof elided · prova elidida)

```lean
theorem local_modular_commutator_state (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    omegaState P (localModularObservable P N * towerPi P a -
      towerPi P a * localModularObservable P N)=0 := …
```

**theorem** `ChatgptAudit.Cost054.finite_modular_energy_first_zero` (proof elided · prova elidida)

```lean
theorem finite_modular_energy_first_zero (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (ha : a.IsHermitian) :
    HasDerivAt (finiteModularEnergy P N a) 0 0 := …
```

**theorem** `ChatgptAudit.Cost054.local_modular_double_coefficient` (proof elided · prova elidida)

```lean
theorem local_modular_double_coefficient (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (ha : a.IsHermitian) :
    (omegaState P (doubleModularCommutator P (towerPi P a)
      (localModularObservable P N))).re = 2 * localModularCost P N a := …
```

**theorem** `ChatgptAudit.Cost054.finite_modular_energy_second` (proof elided · prova elidida)

```lean
theorem finite_modular_energy_second (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (ha : a.IsHermitian) :
    HasDerivAt (deriv (finiteModularEnergy P N a)) (2*localModularCost P N a) 0 := …
```

**theorem** `ChatgptAudit.Cost054.finite_modular_energy_quadratic_limit` (proof elided · prova elidida)

```lean
theorem finite_modular_energy_quadratic_limit (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (ha : a.IsHermitian) :
    Tendsto (fun t => (finiteModularEnergy P N a t-finiteModularEnergy P N a 0)/t^2)
      (𝓝[≠] 0) (𝓝 (localModularCost P N a)) := …
```

**theorem** `ChatgptAudit.Cost054.global_cost_is_modular_response` (proof elided · prova elidida)

> The extended global cost equals half the actual local energy second derivative.

```lean
theorem global_cost_is_modular_response (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (ha : a.IsHermitian) :
    towerModularCost P (towerPi P a (hOmega P)) =
      ENNReal.ofReal (deriv (deriv (finiteModularEnergy P N a)) 0/2) := …
```

### `TGLExt.ModularHorizontalRotation` · v331 · 23 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularHorizontalRotation.lean)

**def** `ChatgptAudit.Orbit052.firstSiteModularGap`

```lean
def firstSiteModularGap (P : SiteProfile) : ℝ :=
  Real.log (P.w 0) - Real.log (1 - P.w 0)
```

**def** `ChatgptAudit.Orbit052.modularQuarterTurnTime`

```lean
def modularQuarterTurnTime (P : SiteProfile) : ℝ :=
  -Real.pi / (2 * firstSiteModularGap P)
```

**def** `ChatgptAudit.Orbit052.modularOrientedQuarterTime`

```lean
def modularOrientedQuarterTime (P : SiteProfile) : ℝ :=
  -Real.pi / (2 * |firstSiteModularGap P|)
```

**theorem** `ChatgptAudit.Orbit052.first_site_modular_gap_ne_zero` (proof elided · prova elidida)

```lean
theorem first_site_modular_gap_ne_zero (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) :
    firstSiteModularGap P ≠ 0 := …
```

**theorem** `ChatgptAudit.Orbit052.first_site_modular_gap_pos_iff` (proof elided · prova elidida)

```lean
theorem first_site_modular_gap_pos_iff (P : SiteProfile) :
    0 < firstSiteModularGap P ↔ 0 < 2 * P.w 0 - 1 := …
```

**theorem** `ChatgptAudit.Orbit052.first_site_modular_gap_neg_iff` (proof elided · prova elidida)

```lean
theorem first_site_modular_gap_neg_iff (P : SiteProfile) :
    firstSiteModularGap P < 0 ↔ 2 * P.w 0 - 1 < 0 := …
```

**theorem** `ChatgptAudit.Orbit052.first_site_modular_gap_sign` (proof elided · prova elidida)

```lean
theorem first_site_modular_gap_sign (P : SiteProfile) :
    Real.sign (firstSiteModularGap P) = Real.sign (2 * P.w 0 - 1) := …
```

**theorem** `ChatgptAudit.Orbit052.modular_phase_trigonometric` (proof elided · prova elidida)

```lean
theorem modular_phase_trigonometric (t r : ℝ) :
    modularPhase t r =
      (Real.cos (t * r) : ℂ) + (Real.sin (t * r) : ℂ) * Complex.I := …
```

**theorem** `ChatgptAudit.Orbit052.first_site_flow_x` (proof elided · prova elidida)

```lean
theorem first_site_flow_x (P : SiteProfile) (t : ℝ) :
    flowLevel P t 0 pauliXMatrix =
      (Real.cos (t * firstSiteModularGap P) : ℂ) • pauliXMatrix -
      (Real.sin (t * firstSiteModularGap P) : ℂ) • pauliYMatrix := …
```

**theorem** `ChatgptAudit.Orbit052.first_site_flow_y` (proof elided · prova elidida)

```lean
theorem first_site_flow_y (P : SiteProfile) (t : ℝ) :
    flowLevel P t 0 pauliYMatrix =
      (Real.sin (t * firstSiteModularGap P) : ℂ) • pauliXMatrix +
      (Real.cos (t * firstSiteModularGap P) : ℂ) • pauliYMatrix := …
```

**theorem** `ChatgptAudit.Orbit052.modular_horizon_pauli_x` (proof elided · prova elidida)

```lean
theorem modular_horizon_pauli_x (P : SiteProfile) (t : ℝ) :
    adT (modularHorizon P t) (sitePauliX P 0) =
      (Real.cos (t * firstSiteModularGap P) : ℂ) • sitePauliX P 0 -
      (Real.sin (t * firstSiteModularGap P) : ℂ) • sitePauliY P 0 := …
```

**theorem** `ChatgptAudit.Orbit052.modular_horizon_pauli_y` (proof elided · prova elidida)

```lean
theorem modular_horizon_pauli_y (P : SiteProfile) (t : ℝ) :
    adT (modularHorizon P t) (sitePauliY P 0) =
      (Real.sin (t * firstSiteModularGap P) : ℂ) • sitePauliX P 0 +
      (Real.cos (t * firstSiteModularGap P) : ℂ) • sitePauliY P 0 := …
```

**theorem** `ChatgptAudit.Orbit052.modular_quarter_turn_angle` (proof elided · prova elidida)

```lean
theorem modular_quarter_turn_angle (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) :
    modularQuarterTurnTime P * firstSiteModularGap P = -(Real.pi / 2) := …
```

**theorem** `ChatgptAudit.Orbit052.modular_quarter_horizon_x` (proof elided · prova elidida)

```lean
theorem modular_quarter_horizon_x (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) :
    adT (modularHorizon P (modularQuarterTurnTime P)) (sitePauliX P 0) =
      sitePauliY P 0 := …
```

**theorem** `ChatgptAudit.Orbit052.modular_quarter_horizon_y` (proof elided · prova elidida)

```lean
theorem modular_quarter_horizon_y (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) :
    adT (modularHorizon P (modularQuarterTurnTime P)) (sitePauliY P 0) =
      -sitePauliX P 0 := …
```

**theorem** `ChatgptAudit.Orbit052.modular_oriented_quarter_time_neg` (proof elided · prova elidida)

```lean
theorem modular_oriented_quarter_time_neg (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) :
    modularOrientedQuarterTime P < 0 := …
```

**theorem** `ChatgptAudit.Orbit052.modular_oriented_angle_of_pos` (proof elided · prova elidida)

```lean
theorem modular_oriented_angle_of_pos (P : SiteProfile)
    (h : 0 < firstSiteModularGap P) :
    modularOrientedQuarterTime P * firstSiteModularGap P = -(Real.pi / 2) := …
```

**theorem** `ChatgptAudit.Orbit052.modular_oriented_angle_of_neg` (proof elided · prova elidida)

```lean
theorem modular_oriented_angle_of_neg (P : SiteProfile)
    (h : firstSiteModularGap P < 0) :
    modularOrientedQuarterTime P * firstSiteModularGap P = Real.pi / 2 := …
```

**theorem** `ChatgptAudit.Orbit052.modular_oriented_horizon_x` (proof elided · prova elidida)

```lean
theorem modular_oriented_horizon_x (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) :
    adT (modularHorizon P (modularOrientedQuarterTime P)) (sitePauliX P 0) =
      (Real.sign (2 * P.w 0 - 1) : ℂ) • sitePauliY P 0 := …
```

**theorem** `ChatgptAudit.Orbit052.modular_oriented_horizon_y` (proof elided · prova elidida)

```lean
theorem modular_oriented_horizon_y (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) :
    adT (modularHorizon P (modularOrientedQuarterTime P)) (sitePauliY P 0) =
      (-Real.sign (2 * P.w 0 - 1) : ℂ) • sitePauliX P 0 := …
```

**theorem** `ChatgptAudit.Orbit052.first_site_modular_gap_tracial` (proof elided · prova elidida)

```lean
theorem first_site_modular_gap_tracial (P : SiteProfile) (hp : P.w 0 = 1 / 2) :
    firstSiteModularGap P = 0 := …
```

**theorem** `ChatgptAudit.Orbit052.modular_horizon_pauli_x_tracial` (proof elided · prova elidida)

```lean
theorem modular_horizon_pauli_x_tracial (P : SiteProfile) (hp : P.w 0 = 1 / 2)
    (t : ℝ) :
    adT (modularHorizon P t) (sitePauliX P 0) = sitePauliX P 0 := …
```

**theorem** `ChatgptAudit.Orbit052.modular_horizon_pauli_y_tracial` (proof elided · prova elidida)

```lean
theorem modular_horizon_pauli_y_tracial (P : SiteProfile) (hp : P.w 0 = 1 / 2)
    (t : ℝ) :
    adT (modularHorizon P t) (sitePauliY P 0) = sitePauliY P 0 := …
```

### `TGLExt.MonotoneOperatorLimit` · v331 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MonotoneOperatorLimit.lean)

**def** `ChatgptAudit.Expectation047.operatorQuadratic`

> The scalar quadratic reading of a bounded operator.

```lean
def operatorQuadratic (A : H →L[ℂ] H) (v : H) : ℝ :=
  RCLike.re (inner ℂ v (A v))
```

**theorem** `ChatgptAudit.Expectation047.positive_square_le_norm_smul` (proof elided · prova elidida)

> A positive operator satisfies the quadratic order estimate.

```lean
theorem positive_square_le_norm_smul (D : H →L[ℂ] H) (hD : 0 ≤ D) :
    D * D ≤ ‖D‖ • D := …
```

**theorem** `ChatgptAudit.Expectation047.positive_apply_norm_sq_le` (proof elided · prova elidida)

> The estimate that converts scalar monotone convergence to strong Cauchy convergence.

```lean
theorem positive_apply_norm_sq_le (D : H →L[ℂ] H) (hD : 0 ≤ D) (v : H) :
    ‖D v‖ ^ 2 ≤ ‖D‖ * operatorQuadratic D v := …
```

**theorem** `ChatgptAudit.Expectation047.positive_increment_norm_sq_le` (proof elided · prova elidida)

> Ordered positive increments have their norms controlled by their quadratic readings.

```lean
theorem positive_increment_norm_sq_le (A B : H →L[ℂ] H)
    (hA : 0 ≤ A) (hAB : A ≤ B) (C : ℝ) (hB : ‖B‖ ≤ C) (v : H) :
    ‖(B - A) v‖ ^ 2 ≤ C * (operatorQuadratic B v - operatorQuadratic A v) := …
```

**theorem** `ChatgptAudit.Expectation047.positive_of_strong_limit` (proof elided · prova elidida)

> Positivity survives pointwise strong limits along any nontrivial filter.

```lean
theorem positive_of_strong_limit {ι : Type*} {l : Filter ι} [l.NeBot]
    (A : ι → H →L[ℂ] H) (B : H →L[ℂ] H)
    (hpos : ∀ᶠ i in l, 0 ≤ A i)
    (hlim : ∀ v, Tendsto (fun i => A i v) l (𝓝 (B v))) : 0 ≤ B := …
```

**theorem** `ChatgptAudit.Expectation047.monotone_quadratic_limit` (proof elided · prova elidida)

> The scalar readings form bounded monotone nets.

```lean
theorem monotone_quadratic_limit (A : ι → H →L[ℂ] H)
    (hmono : Monotone A) (C : ℝ) (hbound : ∀ i, ‖A i‖ ≤ C) (v : H) :
    Tendsto (fun i => operatorQuadratic (A i) v) atTop
      (𝓝 (⨆ i, operatorQuadratic (A i) v)) := …
```

**theorem** `ChatgptAudit.Expectation047.monotone_operator_vector_cauchy` (proof elided · prova elidida)

> An arbitrary directed positive bounded net is Cauchy on every Hilbert vector.

```lean
theorem monotone_operator_vector_cauchy (A : ι → H →L[ℂ] H)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A)
    (C : ℝ) (hC : 0 ≤ C) (hbound : ∀ i, ‖A i‖ ≤ C) (v : H) :
    Cauchy (Filter.map (fun i => A i v) atTop) := …
```

**theorem** `ChatgptAudit.Expectation047.monotone_strong_limit_isLUB` (proof elided · prova elidida)

> Any existing strong limit of an increasing net is its least upper bound.

```lean
theorem monotone_strong_limit_isLUB (A : ι → H →L[ℂ] H)
    (hmono : Monotone A) (B : H →L[ℂ] H)
    (hlim : ∀ v, Tendsto (fun i => A i v) atTop (𝓝 (B v))) :
    IsLUB (Set.range A) B := …
```

**theorem** `ChatgptAudit.Expectation047.monotone_operator_limit` (proof elided · prova elidida)

> A positive increasing uniformly bounded net has a constructed strong limit and supremum.

```lean
theorem monotone_operator_limit (A : ι → H →L[ℂ] H)
    (hpos : ∀ i, 0 ≤ A i) (hmono : Monotone A)
    (C : ℝ) (hC : 0 ≤ C) (hbound : ∀ i, ‖A i‖ ≤ C) :
    ∃ B : H →L[ℂ] H, 0 ≤ B ∧ ‖B‖ ≤ C ∧
      (∀ v, Tendsto (fun i => A i v) atTop (𝓝 (B v))) ∧
      IsLUB (Set.range A) B := …
```

### `TGLExt.OperatorBlockRepresentation` · v331 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OperatorBlockRepresentation.lean)

**def** `ChatgptAudit.Expectation047.operatorBlockCLM`

> Finite operator matrices act on the Hilbert direct sum by row times column.

```lean
def operatorBlockCLM (k : ℕ) (M : CStarMatrix (Fin k) (Fin k) (H →L[ℂ] H)) :
    (PiLp 2 (fun _ : Fin k => H)) →L[ℂ] (PiLp 2 (fun _ : Fin k => H)) :=
  (PiLp.continuousLinearEquiv 2 ℂ (fun _ : Fin k => H)).symm.toContinuousLinearMap.comp
    (ContinuousLinearMap.pi (fun i =>
      ∑ j, (M i j).comp (PiLp.proj 2 (fun _ : Fin k => H) j)))
```

**theorem** `ChatgptAudit.Expectation047.operator_block_apply` (proof elided · prova elidida)

```lean
theorem operator_block_apply (k : ℕ)
    (M : CStarMatrix (Fin k) (Fin k) (H →L[ℂ] H))
    (v : PiLp 2 (fun _ : Fin k => H)) (i : Fin k) :
    operatorBlockCLM H k M v i = ∑ j, M i j (v j) := …
```

**def** `ChatgptAudit.Expectation047.operatorBlockEntry`

> Recover one entry of an arbitrary operator on the finite Hilbert direct sum.

```lean
def operatorBlockEntry (k : ℕ)
    (T : (PiLp 2 (fun _ : Fin k => H)) →L[ℂ] (PiLp 2 (fun _ : Fin k => H)))
    (i j : Fin k) : H →L[ℂ] H :=
  (PiLp.proj 2 (fun _ : Fin k => H) i).comp
    (T.comp ((PiLp.continuousLinearEquiv 2 ℂ (fun _ : Fin k => H)).symm.toContinuousLinearMap.comp
      (ContinuousLinearMap.single ℂ (fun _ : Fin k => H) j)))
```

**theorem** `ChatgptAudit.Expectation047.operator_block_entry_apply` (proof elided · prova elidida)

```lean
theorem operator_block_entry_apply (k : ℕ)
    (T : (PiLp 2 (fun _ : Fin k => H)) →L[ℂ] (PiLp 2 (fun _ : Fin k => H)))
    (i j : Fin k) (v : H) :
    operatorBlockEntry H k T i j v = T (PiLp.single 2 j v) i := …
```

**theorem** `ChatgptAudit.Expectation047.operator_block_entry_recover` (proof elided · prova elidida)

```lean
theorem operator_block_entry_recover (k : ℕ)
    (M : CStarMatrix (Fin k) (Fin k) (H →L[ℂ] H)) (i j : Fin k) :
    operatorBlockEntry H k (operatorBlockCLM H k M) i j = M i j := …
```

**theorem** `ChatgptAudit.Expectation047.operator_block_injective` (proof elided · prova elidida)

> No coordinate is lost, including the vacuous zero dimensional case.

```lean
theorem operator_block_injective (k : ℕ) :
    Function.Injective (operatorBlockCLM H k) := …
```

**theorem** `ChatgptAudit.Expectation047.operator_block_sum_single` (proof elided · prova elidida)

```lean
theorem operator_block_sum_single (k : ℕ) (v : PiLp 2 (fun _ : Fin k => H)) :
    ∑ j, PiLp.single 2 j (v j) = v := …
```

**theorem** `ChatgptAudit.Expectation047.operator_block_surjective` (proof elided · prova elidida)

> Every bounded operator on a finite direct sum has a matrix of bounded entries.

```lean
theorem operator_block_surjective (k : ℕ) :
    Function.Surjective (operatorBlockCLM H k) := …
```

**theorem** `ChatgptAudit.Expectation047.operator_block_add` (proof elided · prova elidida)

```lean
theorem operator_block_add (k : ℕ)
    (M N : CStarMatrix (Fin k) (Fin k) (H →L[ℂ] H)) :
    operatorBlockCLM H k (M+N) = operatorBlockCLM H k M+operatorBlockCLM H k N := …
```

**theorem** `ChatgptAudit.Expectation047.operator_block_smul` (proof elided · prova elidida)

```lean
theorem operator_block_smul (k : ℕ) (c : ℂ)
    (M : CStarMatrix (Fin k) (Fin k) (H →L[ℂ] H)) :
    operatorBlockCLM H k (c • M) = c • operatorBlockCLM H k M := …
```

**theorem** `ChatgptAudit.Expectation047.operator_block_mul` (proof elided · prova elidida)

```lean
theorem operator_block_mul (k : ℕ)
    (M N : CStarMatrix (Fin k) (Fin k) (H →L[ℂ] H)) :
    operatorBlockCLM H k (M*N) = operatorBlockCLM H k M*operatorBlockCLM H k N := …
```

**theorem** `ChatgptAudit.Expectation047.operator_block_star` (proof elided · prova elidida)

```lean
theorem operator_block_star (k : ℕ)
    (M : CStarMatrix (Fin k) (Fin k) (H →L[ℂ] H)) :
    operatorBlockCLM H k (star M) = star (operatorBlockCLM H k M) := …
```

**def** `ChatgptAudit.Expectation047.operatorBlockRepresentation`

> A concrete star algebra equivalence, with an explicit entrywise inverse.

```lean
def operatorBlockRepresentation (k : ℕ) :
    CStarMatrix (Fin k) (Fin k) (H →L[ℂ] H) ≃⋆ₐ[ℂ]
      ((PiLp 2 (fun _ : Fin k => H)) →L[ℂ] (PiLp 2 (fun _ : Fin k => H))) where
  toFun := operatorBlockCLM H k
  invFun := fun T => CStarMatrix.ofMatrix (fun i j => operatorBlockEntry H k T i j)
  left_inv := by
    intro M
    apply CStarMatrix.ext
    intro i j
    exact operator_block_entry_recover H k M i j
  right_inv := by
    intro T
    obtain ⟨M, rfl⟩ := operator_block_surjective H k T
    congr 1
    apply CStarMatrix.ext
    intro i j
    exact operator_block_entry_recover H k M i j
  map_add' := operator_block_add H k
  map_mul' := operator_block_mul H k
  map_smul' := operator_block_smul H k
  map_star' := operator_block_star H k
```

**theorem** `ChatgptAudit.Expectation047.operator_block_representation_apply` (proof elided · prova elidida)

```lean
theorem operator_block_representation_apply (k : ℕ)
    (M : CStarMatrix (Fin k) (Fin k) (H →L[ℂ] H))
    (v : PiLp 2 (fun _ : Fin k => H)) (i : Fin k) :
    operatorBlockRepresentation H k M v i = ∑ j, M i j (v j) := …
```

**theorem** `ChatgptAudit.Expectation047.operator_block_nonneg_representation_iff` (proof elided · prova elidida)

```lean
theorem operator_block_nonneg_representation_iff (k : ℕ)
    (M : CStarMatrix (Fin k) (Fin k) (H →L[ℂ] H)) :
    0 ≤ operatorBlockRepresentation H k M ↔ 0 ≤ M := …
```

**theorem** `ChatgptAudit.Expectation047.operator_block_inner` (proof elided · prova elidida)

> The represented quadratic form is exactly the finite block quadratic form.

```lean
theorem operator_block_inner (k : ℕ)
    (M : CStarMatrix (Fin k) (Fin k) (H →L[ℂ] H))
    (v : PiLp 2 (fun _ : Fin k => H)) :
    inner ℂ v (operatorBlockRepresentation H k M v) =
      ∑ i, ∑ j, inner ℂ (v i) (M i j (v j)) := …
```

**theorem** `ChatgptAudit.Expectation047.operator_block_nonneg_iff` (proof elided · prova elidida)

> C-star positivity is equivalent to entrywise Hermiticity and all Hilbert block tests.

```lean
theorem operator_block_nonneg_iff (k : ℕ)
    (M : CStarMatrix (Fin k) (Fin k) (H →L[ℂ] H)) :
    0 ≤ M ↔
      (∀ i j, star (M i j) = M j i) ∧
      ∀ v : Fin k → H, 0 ≤ (∑ i, ∑ j, inner ℂ (v i) (M i j (v j))).re := …
```

### `TGLExt.OpticalBalanceControls` · v331 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OpticalBalanceControls.lean)

**theorem** `ChatgptAudit.Optical051.optical_affine_curvature_primitive` (proof elided · prova elidida)

> An exactly integrated variable-curvature control.

```lean
theorem optical_affine_curvature_primitive (r v t : ℝ) :
    opticalPrimitive (fun s => r + v * s) t = r * t + v * t ^ 2 / 2 := …
```

**theorem** `ChatgptAudit.Optical051.optical_affine_curvature_drift` (proof elided · prova elidida)

```lean
theorem optical_affine_curvature_drift (r v t : ℝ) :
    opticalCurvatureDrift (fun s => r + v * s) t = -v * t ^ 2 / 2 := …
```

**theorem** `ChatgptAudit.Optical051.optical_affine_drift_negative` (proof elided · prova elidida)

```lean
theorem optical_affine_drift_negative (r v t : ℝ) (hv : 0 < v) (ht : t ≠ 0) :
    opticalCurvatureDrift (fun s => r + v * s) t < 0 := …
```

**theorem** `ChatgptAudit.Optical051.optical_affine_drift_positive` (proof elided · prova elidida)

```lean
theorem optical_affine_drift_positive (r v t : ℝ) (hv : v < 0) (ht : t ≠ 0) :
    0 < opticalCurvatureDrift (fun s => r + v * s) t := …
```

**theorem** `ChatgptAudit.Optical051.optical_matrix_constant_balance` (proof elided · prova elidida)

> Riccati data feed the exact balance; optical equations and matching remain hypotheses.

```lean
theorem optical_matrix_constant_balance
    (I : Set ℝ) (ho : IsOpen I) (hI : Convex ℝ I) (h0 : 0 ∈ I)
    (A x z y rxx rxy ryy Q : ℝ → ℝ) (K r : ℝ)
    (hB : ∀ s ∈ I, opticalRiccatiSystem x z y rxx rxy ryy s)
    (hR : ∀ s ∈ I, rxx s + ryy s = r)
    (hA : ∀ s ∈ I, HasDerivAt A (A s * (x s + y s)) s)
    (hzero : x 0 + y 0 = 0)
    (hQ : ∀ s ∈ I, HasDerivAt Q (-K * s * r * A s) s)
    (hQ0 : Q 0 = 0) (t : ℝ) (ht : t ∈ I) :
    Q t - K * (A t - A 0) =
      K * opticalVolterraCorrection A (fun s => opticalScreenNormSq (x s) (z s) (y s)) t := …
```

**theorem** `ChatgptAudit.Optical051.optical_matrix_correction_nonneg` (proof elided · prova elidida)

```lean
theorem optical_matrix_correction_nonneg
    (I : Set ℝ) (hI : Convex ℝ I) (h0 : 0 ∈ I)
    (A x z y : ℝ → ℝ) (hA : ∀ s ∈ I, 0 ≤ A s) (t : ℝ) (ht : t ∈ I) :
    0 ≤ opticalVolterraCorrection A (fun s => opticalScreenNormSq (x s) (z s) (y s)) t := …
```

**theorem** `ChatgptAudit.Optical051.optical_past_entropy_orientation` (proof elided · prova elidida)

> Algebraic orientation for a segment from t to zero, with a nonzero thermal factor.

```lean
theorem optical_past_entropy_orientation (Q A0 At temperature eta correction : ℝ)
    (hT : temperature ≠ 0)
    (hbalance : Q - temperature * eta * (At - A0) = temperature * eta * correction) :
    eta * (A0 - At) = (-Q) / temperature + eta * correction := …
```

**theorem** `ChatgptAudit.Optical051.optical_zero_temperature_control` (proof elided · prova elidida)

> At zero thermal factor, the scalar balance says only that the heat is zero.

```lean
theorem optical_zero_temperature_control (Q A0 At eta correction : ℝ) :
    (Q - (0 : ℝ) * eta * (At - A0) = (0 : ℝ) * eta * correction) ↔ Q = 0 := …
```

**theorem** `ChatgptAudit.Optical051.optical_entropy_correction_nonneg` (proof elided · prova elidida)

```lean
theorem optical_entropy_correction_nonneg (eta correction : ℝ)
    (heta : 0 ≤ eta) (hc : 0 ≤ correction) : 0 ≤ eta * correction := …
```

### `TGLExt.OpticalFiniteBalance` · v331 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OpticalFiniteBalance.lean)

**def** `ChatgptAudit.Optical051.opticalExpansion`

> Expansion of the two existing logarithmic Jacobi rates.

```lean
def opticalExpansion (a c t : ℝ) : ℝ :=
  jacobiLogDerivative a t + jacobiLogDerivative c t
```

**def** `ChatgptAudit.Optical051.opticalDistortionSquared`

> The quadratic optical distortion, defined without any heat or balance term.

```lean
def opticalDistortionSquared (a c t : ℝ) : ℝ :=
  (jacobiLogDerivative a t)^2 + (jacobiLogDerivative c t)^2
```

**def** `ChatgptAudit.Optical051.opticalAccumulatedCorrection`

> A Volterra integral built solely from the geometric Jacobi area and optical rates.

```lean
def opticalAccumulatedCorrection (a c : ℝ) : ℝ → ℝ :=
  opticalVolterraCorrection (geometricJacobiArea a c) (opticalDistortionSquared a c)
```

**theorem** `ChatgptAudit.Optical051.optical_distortion_nonneg` (proof elided · prova elidida)

```lean
theorem optical_distortion_nonneg (a c t : ℝ) : 0 ≤ opticalDistortionSquared a c t := …
```

**theorem** `ChatgptAudit.Optical051.optical_expansion_zero` (proof elided · prova elidida)

```lean
theorem optical_expansion_zero (a c : ℝ) : opticalExpansion a c 0 = 0 := …
```

**theorem** `ChatgptAudit.Optical051.optical_expansion_derivative` (proof elided · prova elidida)

```lean
theorem optical_expansion_derivative (a c : ℝ) (ha : 0≤a) (hc : 0≤c) (t : ℝ)
    (hna : jacobiOscillator a t≠0) (hnc : jacobiOscillator c t≠0) :
    HasDerivAt (opticalExpansion a c)
      (-(a+c)-opticalDistortionSquared a c t) t := …
```

**theorem** `ChatgptAudit.Optical051.optical_distortion_continuousOn` (proof elided · prova elidida)

```lean
theorem optical_distortion_continuousOn (a c : ℝ) (I : Set ℝ)
    (hn : ∀ t∈I, jacobiOscillator a t≠0 ∧ jacobiOscillator c t≠0) :
    ContinuousOn (opticalDistortionSquared a c) I := …
```

**theorem** `ChatgptAudit.Optical051.optical_area_positive` (proof elided · prova elidida)

```lean
theorem optical_area_positive (a c t : ℝ)
    (hna : jacobiOscillator a t≠0) (hnc : jacobiOscillator c t≠0) :
    0 < geometricJacobiArea a c t := …
```

**theorem** `ChatgptAudit.Optical051.optical_area_derivative` (proof elided · prova elidida)

> The area derivative is valid for either sign of the oriented Jacobi product.

```lean
theorem optical_area_derivative (a c t : ℝ)
    (hna : jacobiOscillator a t≠0) (hnc : jacobiOscillator c t≠0) :
    HasDerivAt (geometricJacobiArea a c)
      (geometricJacobiArea a c t * opticalExpansion a c t) t := …
```

**theorem** `ChatgptAudit.Optical051.optical_finite_balance` (proof elided · prova elidida)

> Exact finite identity on a connected interval before any oscillator zero.
> The matter-curvature matching is an explicit hypothesis.

```lean
theorem optical_finite_balance (I : Set ℝ) (ho : IsOpen I)
    (hI : Convex ℝ I) (h0 : (0:ℝ)∈I)
    (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (hn : ∀ t∈I, jacobiOscillator a t≠0 ∧ jacobiOscillator c t≠0)
    (rate mass eta : ℝ) (hmatch : eta*(a+c)=2*Real.pi*mass)
    (t : ℝ) (ht : t∈I) :
    opticalClausiusDefect a c rate mass eta t =
      (rate/(2*Real.pi)*eta)*opticalAccumulatedCorrection a c t := …
```

**theorem** `ChatgptAudit.Optical051.optical_correction_nonneg` (proof elided · prova elidida)

> Both orientations of the nested integral give a nonnegative optical correction.

```lean
theorem optical_correction_nonneg (I : Set ℝ) (hI : Convex ℝ I)
    (h0 : (0:ℝ)∈I) (a c t : ℝ) (ht : t∈I) :
    0 ≤ opticalAccumulatedCorrection a c t := …
```

**theorem** `ChatgptAudit.Optical051.optical_finite_balance_near_zero` (proof elided · prova elidida)

> The finite identity holds on an actual neighbourhood, obtained from nonvanishing.

```lean
theorem optical_finite_balance_near_zero (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (rate mass eta : ℝ) (hmatch : eta*(a+c)=2*Real.pi*mass) :
    opticalClausiusDefect a c rate mass eta =ᶠ[𝓝 (0:ℝ)]
      (fun t => (rate/(2*Real.pi)*eta)*opticalAccumulatedCorrection a c t) := …
```

**theorem** `ChatgptAudit.Optical051.constructed_heat_finite_balance_germ` (proof elided · prova elidida)

> Only the already proved past germ is asserted for constructedHeat043.

```lean
theorem constructed_heat_finite_balance_germ (a c : ℝ) (ha : 0≤a) (hc : 0≤c)
    (rate mass eta : ℝ) (hmatch : eta*(a+c)=2*Real.pi*mass) :
    opticalScreenClausiusDefect a c ha hc rate mass eta =ᶠ[𝓝[<] (0:ℝ)]
      (fun t => (rate/(2*Real.pi)*eta)*opticalAccumulatedCorrection a c t) := …
```

**theorem** `ChatgptAudit.Optical051.optical_correction_quartic_limit` (proof elided · prova elidida)

> The fourth-order coefficient follows from the exact identity and the existing041 limit.

```lean
theorem optical_correction_quartic_limit (a c : ℝ) (ha : 0≤a) (hc : 0≤c) :
    Tendsto (fun t : ℝ => opticalAccumulatedCorrection a c t/t^4)
      (𝓝[≠] (0:ℝ)) (𝓝 ((a^2+c^2)/12)) := …
```

