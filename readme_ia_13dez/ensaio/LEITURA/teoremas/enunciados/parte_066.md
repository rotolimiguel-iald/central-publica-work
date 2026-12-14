<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 66 of 138 · parte 66 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_065.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_067.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.O16.OrbitTranslationFaithfulness_v2` · v375 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/OrbitTranslationFaithfulness_v2.lean)

**def** `ChatgptAudit.WignerOrbit016.phase`

```lean
def phase (x : ℝ) : ℂ := Complex.exp ((x : ℂ) * Complex.I)
```

**theorem** `ChatgptAudit.WignerOrbit016.phase_positive_ray_faithful` (proof elided · prova elidida)

```lean
theorem phase_positive_ray_faithful (c : ℝ)
    (h : ∀ r : ℝ, 0 < r → phase (r*c) = 1) : c = 0 := …
```

**theorem** `ChatgptAudit.WignerOrbit016.phase_difference` (proof elided · prova elidida)

```lean
theorem phase_difference {x y : ℝ} (hx : phase x = 1) (hy : phase y = 1) :
    phase (x-y) = 1 := …
```

**def** `ChatgptAudit.WignerOrbit016.orbitPairing`

> Explicit (+---) pairing; no identification with a reserved physical witness.

```lean
def orbitPairing (a p : Fin 4 → ℝ) : ℝ :=
  a 0*p 0-a 1*p 1-a 2*p 2-a 3*p 3
```

**def** `ChatgptAudit.WignerOrbit016.futureMassShell`

```lean
def futureMassShell (m : ℝ) : Set (Fin 4 → ℝ) :=
  {p | 0 < p 0 ∧ p 0^2 = p 1^2+p 2^2+p 3^2+m^2}
```

**def** `ChatgptAudit.WignerOrbit016.axisMomentum`

```lean
def axisMomentum (energy q : ℝ) (j : Fin 3) : Fin 4 → ℝ :=
  ![energy, if j=0 then q else 0, if j=1 then q else 0, if j=2 then q else 0]
```

**theorem** `ChatgptAudit.WignerOrbit016.pairing_axis` (proof elided · prova elidida)

```lean
theorem pairing_axis (a : Fin 4 → ℝ) (energy q : ℝ) (j : Fin 3) :
    orbitPairing a (axisMomentum energy q j) = a 0*energy-a j.succ*q := …
```

**theorem** `ChatgptAudit.WignerOrbit016.axis_in_shell` (proof elided · prova elidida)

```lean
theorem axis_in_shell (m energy q : ℝ) (j : Fin 3)
    (he : 0 < energy) (heq : energy^2=q^2+m^2) :
    axisMomentum energy q j ∈ futureMassShell m := …
```

**theorem** `ChatgptAudit.WignerOrbit016.null_orbit_faithful` (proof elided · prova elidida)

```lean
theorem null_orbit_faithful (a : Fin 4 → ℝ)
    (h : ∀ p ∈ futureMassShell 0, phase (orbitPairing a p)=1) : a=0 := …
```

**theorem** `ChatgptAudit.WignerOrbit016.massive_orbit_faithful` (proof elided · prova elidida)

```lean
theorem massive_orbit_faithful (m : ℝ) (hm : 0<m) (a : Fin 4 → ℝ)
    (h : ∀ p ∈ futureMassShell m, phase (orbitPairing a p)=1) : a=0 := …
```

**theorem** `ChatgptAudit.WignerOrbit016.doubled_null_character_faithful` (proof elided · prova elidida)

> Both helicities have the same scalar translation character on the null orbit.
> This only discharges pointwise faithfulness, not the helicity boost representation.

```lean
theorem doubled_null_character_faithful (a : Fin 4 → ℝ)
    (h : ∀ p ∈ futureMassShell 0,
      (phase (orbitPairing a p), phase (orbitPairing a p)) = (1,1)) : a=0 := …
```

### `TGLExt.O16.OrbitalBoostContinuity_v2` · v375 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/OrbitalBoostContinuity_v2.lean)

**def** `ChatgptAudit.WignerRapidityMeasure016.productShiftMap`

```lean
def productShiftMap (s : ℝ) : C(MomentumCoordinates, MomentumCoordinates) :=
  ⟨coordinateShift (-s), by unfold coordinateShift; fun_prop⟩
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.productShiftMap_continuous` (proof elided · prova elidida)

```lean
theorem productShiftMap_continuous : Continuous productShiftMap := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.productRapidityShift_strongly_continuous` (proof elided · prova elidida)

```lean
theorem productRapidityShift_strongly_continuous (f : Lp E 2 momentumMeasure) :
    Continuous (fun s : ℝ => productRapidityShift s f) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalScalarBoost_strongly_continuous` (proof elided · prova elidida)

```lean
theorem orbitalScalarBoost_strongly_continuous (m : ℝ) (f : Lp E 2 (orbitalMeasure m)) :
    Continuous (fun s : ℝ => orbitalScalarBoost m s f) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalScalarBoost_invariant_zero` (proof elided · prova elidida)

> One-particle states invariant under every wedge boost vanish. A Fock vacuum
> therefore cannot be silently supplied as a normalized one-particle vector.

```lean
theorem orbitalScalarBoost_invariant_zero (m : ℝ) (f : Lp E 2 (orbitalMeasure m))
    (h : ∀ s, orbitalScalarBoost m s f = f) : f = 0 := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalScalarBoost_no_normalized_vacuum` (proof elided · prova elidida)

```lean
theorem orbitalScalarBoost_no_normalized_vacuum (m : ℝ) :
    ¬ ∃ f : Lp E 2 (orbitalMeasure m), ‖f‖ = 1 ∧ ∀ s, orbitalScalarBoost m s f = f := …
```

### `TGLExt.O16.OrbitalBoostCovariance_v2` · v375 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/OrbitalBoostCovariance_v2.lean)

**theorem** `ChatgptAudit.WignerRapidityMeasure016.shellMomentum_chart` (proof elided · prova elidida)

```lean
theorem shellMomentum_chart (m : ℝ) (y : MomentumCoordinates)
    (h : 0 < transverseMass m y.1) :
    shellMomentum m (rapidityChart m y) =
      ![transverseMass m y.1 * Real.cosh y.2,
        transverseMass m y.1 * Real.sinh y.2, y.1 0, y.1 1] := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.shellMomentum_chart_shift` (proof elided · prova elidida)

> Exact identification with the existing kernel matrix, not a homonymous boost.

```lean
theorem shellMomentum_chart_shift (m s : ℝ) (y : MomentumCoordinates)
    (h : 0 < transverseMass m y.1) :
    shellMomentum m (rapidityChart m (coordinateShift s y)) =
      wedgeBoostMap s (shellMomentum m (rapidityChart m y)) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitPairing_boost_inverse` (proof elided · prova elidida)

```lean
theorem orbitPairing_boost_inverse (s : ℝ) (a p : Fin 4 → ℝ) :
    orbitPairing a (wedgeBoostMap (-s) p) = orbitPairing (wedgeBoostMap s a) p := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalPhase_boost_ae` (proof elided · prova elidida)

```lean
theorem orbitalPhase_boost_ae (m s : ℝ) (a : Fin 4 → ℝ) :
    (fun y => orbitalPhase m a (coordinateBoost m (-s) y)) =ᵐ[orbitalMeasure m]
      orbitalPhase m (wedgeBoostMap s a) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalScalarBoost_translations` (proof elided · prova elidida)

```lean
theorem orbitalScalarBoost_translations (m s : ℝ) (a : Fin 4 → ℝ)
    (f : Lp E 2 (orbitalMeasure m)) :
    orbitalScalarBoost m s (orbitalTranslation m a f) =
      orbitalTranslation m (wedgeBoostMap s a) (orbitalScalarBoost m s f) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalScalarBoost_zero` (proof elided · prova elidida)

```lean
theorem orbitalScalarBoost_zero (m : ℝ) (f : Lp E 2 (orbitalMeasure m)) :
    orbitalScalarBoost m 0 f = f := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalScalarBoost_inverse` (proof elided · prova elidida)

```lean
theorem orbitalScalarBoost_inverse (m s : ℝ) (f : Lp E 2 (orbitalMeasure m)) :
    orbitalScalarBoost m s (orbitalScalarBoost m (-s) f) = f := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalScalarBoost_conjugates_translations` (proof elided · prova elidida)

```lean
theorem orbitalScalarBoost_conjugates_translations (m s : ℝ) (a : Fin 4 → ℝ)
    (f : Lp E 2 (orbitalMeasure m)) :
    orbitalScalarBoost m s (orbitalTranslation m a (orbitalScalarBoost m (-s) f)) =
      orbitalTranslation m (wedgeBoostMap s a) f := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalScalarBoost_null_dilation` (proof elided · prova elidida)

> Null-ray dilation follows from the same boostMat eigen-direction as the contract.

```lean
theorem orbitalScalarBoost_null_dilation (m s r : ℝ)
    (f : Lp E 2 (orbitalMeasure m)) :
    orbitalScalarBoost m s (orbitalTranslation m (r • nullDir)
      (orbitalScalarBoost m (-s) f)) =
        orbitalTranslation m ((r * Real.exp s) • nullDir) f := …
```

### `TGLExt.O16.OrbitalBoostTransport` · v375 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/OrbitalBoostTransport.lean)

**theorem** `ChatgptAudit.WignerRapidityMeasure016.coordinateShift_measurePreserving` (proof elided · prova elidida)

```lean
theorem coordinateShift_measurePreserving (s : ℝ) :
    MeasurePreserving (coordinateShift s) momentumMeasure momentumMeasure := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.coordinateBoost_measurable` (proof elided · prova elidida)

```lean
theorem coordinateBoost_measurable (m s : ℝ) : Measurable (coordinateBoost m s) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.coordinateBoost_measurePreserving` (proof elided · prova elidida)

```lean
theorem coordinateBoost_measurePreserving (m s : ℝ) :
    MeasurePreserving (coordinateBoost m s) (orbitalMeasure m) (orbitalMeasure m) := …
```

**def** `ChatgptAudit.WignerRapidityMeasure016.productRapidityShift`

```lean
def productRapidityShift (s : ℝ) :
    Lp E 2 momentumMeasure →ₗᵢ[ℂ] Lp E 2 momentumMeasure :=
  Lp.compMeasurePreservingₗᵢ ℂ (coordinateShift (-s)) (coordinateShift_measurePreserving (-s))
```

**def** `ChatgptAudit.WignerRapidityMeasure016.orbitalScalarBoost`

```lean
def orbitalScalarBoost (m s : ℝ) :
    Lp E 2 (orbitalMeasure m) →ₗᵢ[ℂ] Lp E 2 (orbitalMeasure m) :=
  Lp.compMeasurePreservingₗᵢ ℂ (coordinateBoost m (-s)) (coordinateBoost_measurePreserving m (-s))
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.productRapidityShift_ae` (proof elided · prova elidida)

```lean
theorem productRapidityShift_ae (s : ℝ) (f : Lp E 2 momentumMeasure) :
    productRapidityShift s f =ᵐ[momentumMeasure] fun y => f (coordinateShift (-s) y) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalScalarBoost_ae` (proof elided · prova elidida)

```lean
theorem orbitalScalarBoost_ae (m s : ℝ) (f : Lp E 2 (orbitalMeasure m)) :
    orbitalScalarBoost m s f =ᵐ[orbitalMeasure m] fun y => f (coordinateBoost m (-s) y) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalScalarBoost_intertwines` (proof elided · prova elidida)

> Actual equality of L2 operators, derived from the coordinate boost and measure.

```lean
theorem orbitalScalarBoost_intertwines (m s : ℝ) (f : Lp E 2 (orbitalMeasure m)) :
    orbitalL2Pullback m (orbitalScalarBoost m s f) =
      productRapidityShift s (orbitalL2Pullback m f) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.productRapidityShift_add` (proof elided · prova elidida)

```lean
theorem productRapidityShift_add (s t : ℝ) (f : Lp E 2 momentumMeasure) :
    productRapidityShift (s+t) f = productRapidityShift s (productRapidityShift t f) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalScalarBoost_add` (proof elided · prova elidida)

```lean
theorem orbitalScalarBoost_add (m s t : ℝ) (f : Lp E 2 (orbitalMeasure m)) :
    orbitalScalarBoost m (s+t) f = orbitalScalarBoost m s (orbitalScalarBoost m t f) := …
```

### `TGLExt.O16.OrbitalBoostUnitary_v2` · v375 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/OrbitalBoostUnitary_v2.lean)

**def** `ChatgptAudit.WignerRapidityMeasure016.orbitalBoostUnitary`

> Packages the existing boost isometry with its proved inverse.

```lean
def orbitalBoostUnitary (m s : ℝ) :
    Lp E 2 (orbitalMeasure m) ≃ₗᵢ[ℂ] Lp E 2 (orbitalMeasure m) :=
  LinearIsometryEquiv.ofLinearIsometry (orbitalScalarBoost m s)
    (orbitalScalarBoost m (-s)).toLinearMap
    (by apply LinearMap.ext; intro f; exact orbitalScalarBoost_inverse m s f)
    (by
      apply LinearMap.ext
      intro f
      change orbitalScalarBoost m (-s) (orbitalScalarBoost m s f) = f
      simpa only [neg_neg] using orbitalScalarBoost_inverse m (-s) f)
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalBoostUnitary_apply` (proof elided · prova elidida)

```lean
theorem orbitalBoostUnitary_apply (m s : ℝ) (f : Lp E 2 (orbitalMeasure m)) :
    orbitalBoostUnitary m s f = orbitalScalarBoost m s f := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalBoostUnitary_symm_apply` (proof elided · prova elidida)

```lean
theorem orbitalBoostUnitary_symm_apply (m s : ℝ) (f : Lp E 2 (orbitalMeasure m)) :
    (orbitalBoostUnitary m s).symm f = orbitalScalarBoost m (-s) f := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalBoostUnitary_zero` (proof elided · prova elidida)

```lean
theorem orbitalBoostUnitary_zero (m : ℝ) :
    orbitalBoostUnitary (E := E) m 0 = LinearIsometryEquiv.refl ℂ _ := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalBoostUnitary_add` (proof elided · prova elidida)

```lean
theorem orbitalBoostUnitary_add (m s t : ℝ) :
    orbitalBoostUnitary (E := E) m (s+t) =
      (orbitalBoostUnitary m t).trans (orbitalBoostUnitary m s) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalBoostUnitary_strongly_continuous` (proof elided · prova elidida)

```lean
theorem orbitalBoostUnitary_strongly_continuous (m : ℝ) (f : Lp E 2 (orbitalMeasure m)) :
    Continuous (fun s => orbitalBoostUnitary m s f) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalBoostUnitary_conj_translations` (proof elided · prova elidida)

> The exact conjugation type used by V_translations, without fabricating
> the other AQFT fields or a normalized one-particle vacuum.

```lean
theorem orbitalBoostUnitary_conj_translations (m s : ℝ) (a : Fin 4 → ℝ) :
    (orbitalBoostUnitary (E := E) m s).conjStarAlgEquiv (orbitalTranslation (E := E) m a) =
      orbitalTranslation (E := E) m (wedgeBoostMap s a) := …
```

### `TGLExt.O16.OrbitalL2Equivalence_v2` · v375 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/OrbitalL2Equivalence_v2.lean)

**theorem** `ChatgptAudit.WignerRapidityMeasure016.inverseRapidityChart_measurePreserving` (proof elided · prova elidida)

```lean
theorem inverseRapidityChart_measurePreserving (m : ℝ) :
    MeasurePreserving (inverseRapidityChart m) (orbitalMeasure m) momentumMeasure := …
```

**def** `ChatgptAudit.WignerRapidityMeasure016.orbitalL2Inverse`

```lean
def orbitalL2Inverse (m : ℝ) :
    Lp E 2 momentumMeasure →ₗᵢ[ℂ] Lp E 2 (orbitalMeasure m) :=
  Lp.compMeasurePreservingₗᵢ ℂ (inverseRapidityChart m) (inverseRapidityChart_measurePreserving m)
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalL2Inverse_ae` (proof elided · prova elidida)

```lean
theorem orbitalL2Inverse_ae (m : ℝ) (f : Lp E 2 momentumMeasure) :
    orbitalL2Inverse m f =ᵐ[orbitalMeasure m] fun y => f (inverseRapidityChart m y) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalL2Pullback_inverse` (proof elided · prova elidida)

```lean
theorem orbitalL2Pullback_inverse (m : ℝ) (f : Lp E 2 momentumMeasure) :
    orbitalL2Pullback m (orbitalL2Inverse m f) = f := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalL2Inverse_pullback` (proof elided · prova elidida)

```lean
theorem orbitalL2Inverse_pullback (m : ℝ) (f : Lp E 2 (orbitalMeasure m)) :
    orbitalL2Inverse m (orbitalL2Pullback m f) = f := …
```

**def** `ChatgptAudit.WignerRapidityMeasure016.orbitalL2Equivalence`

> A two-sided complex linear isometry for the actual weighted orbit coordinates.

```lean
def orbitalL2Equivalence (m : ℝ) :
    Lp E 2 (orbitalMeasure m) ≃ₗᵢ[ℂ] Lp E 2 momentumMeasure :=
  LinearIsometryEquiv.ofLinearIsometry (orbitalL2Pullback m) (orbitalL2Inverse m).toLinearMap
    (by apply LinearMap.ext; intro f; exact orbitalL2Pullback_inverse m f)
    (by apply LinearMap.ext; intro f; exact orbitalL2Inverse_pullback m f)
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalL2Equivalence_apply` (proof elided · prova elidida)

```lean
theorem orbitalL2Equivalence_apply (m : ℝ) (f : Lp E 2 (orbitalMeasure m)) :
    orbitalL2Equivalence m f = orbitalL2Pullback m f := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalL2Equivalence_symm_apply` (proof elided · prova elidida)

```lean
theorem orbitalL2Equivalence_symm_apply (m : ℝ) (f : Lp E 2 momentumMeasure) :
    (orbitalL2Equivalence m).symm f = orbitalL2Inverse m f := …
```

### `TGLExt.O16.OrbitalMeasureSupport_v2` · v375 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/OrbitalMeasureSupport_v2.lean)

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalWeight_pos_ae` (proof elided · prova elidida)

```lean
theorem orbitalWeight_pos_ae (m : ℝ) :
    ∀ᵐ y ∂momentumMeasure, orbitalWeight m y ≠ 0 := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.momentum_absolutelyContinuous_orbital` (proof elided · prova elidida)

```lean
theorem momentum_absolutelyContinuous_orbital (m : ℝ) :
    momentumMeasure ≪ orbitalMeasure m := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalMeasure_sigmaFinite` (proof elided · prova elidida)

```lean
theorem orbitalMeasure_sigmaFinite (m : ℝ) : SigmaFinite (orbitalMeasure m) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalMeasure_openPos` (proof elided · prova elidida)

```lean
theorem orbitalMeasure_openPos (m : ℝ) : (orbitalMeasure m).IsOpenPosMeasure := …
```

**def** `ChatgptAudit.WignerRapidityMeasure016.shellMomentum`

> Coordinates (q₂,q₃,p₁) with positive-energy root; the vertex is included
> in the coordinate domain but has zero orbital measure in the massless case.

```lean
def shellMomentum (m : ℝ) (y : MomentumCoordinates) : Fin 4 → ℝ :=
  ![energy (transverseMass m y.1) y.2, y.2, y.1 0, y.1 1]
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.shellMomentum_continuous` (proof elided · prova elidida)

```lean
theorem shellMomentum_continuous (m : ℝ) : Continuous (shellMomentum m) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.shellMomentum_covers_shell` (proof elided · prova elidida)

```lean
theorem shellMomentum_covers_shell (m : ℝ) (p : Fin 4 → ℝ)
    (hp : p ∈ futureMassShell m) : ∃ y, shellMomentum m y = p := …
```

**def** `ChatgptAudit.WignerRapidityMeasure016.orbitalPhase`

```lean
def orbitalPhase (m : ℝ) (a : Fin 4 → ℝ) (y : MomentumCoordinates) : ℂ :=
  phase (orbitPairing a (shellMomentum m y))
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalPhase_continuous` (proof elided · prova elidida)

```lean
theorem orbitalPhase_continuous (m : ℝ) (a : Fin 4 → ℝ) :
    Continuous (orbitalPhase m a) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalPhase_norm` (proof elided · prova elidida)

```lean
theorem orbitalPhase_norm (m : ℝ) (a : Fin 4 → ℝ) (y : MomentumCoordinates) :
    ‖orbitalPhase m a y‖ = 1 := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalPhase_ae_to_shell` (proof elided · prova elidida)

```lean
theorem orbitalPhase_ae_to_shell (m : ℝ) (a : Fin 4 → ℝ)
    (h : orbitalPhase m a =ᵐ[orbitalMeasure m] fun _ => 1) :
    ∀ p ∈ futureMassShell m, phase (orbitPairing a p) = 1 := …
```

### `TGLExt.O16.OrbitalPositiveEnergyContract` · v375 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/OrbitalPositiveEnergyContract.lean)

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbital_positive_energy_v31_shape` (proof elided · prova elidida)

> Matches the analytic conclusion of PositiveEnergy, with the actual orbital
> translations and the existing forwardCone/upperHalf. It does not insert a
> one-particle vector into the reserved AQFT witness or fabricate a vacuum.

```lean
theorem orbital_positive_energy_v31_shape (m : ℝ) (a : Fin 4 → ℝ)
    (ha : a ∈ forwardCone) (f : Lp E 2 (orbitalMeasure m)) : ∃ F : ℂ → ℂ,
      DiffContOnCl ℂ F upperHalf ∧
      (∃ M : ℝ, ∀ z : ℂ, 0 ≤ z.im → ‖F z‖ ≤ M) ∧
      (∀ t : ℝ, F t = ⟪f, orbitalTranslation m (t • a) f⟫_ℂ) := …
```

### `TGLExt.O16.OrbitalPositiveEnergy_v3` · v375 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/OrbitalPositiveEnergy_v3.lean)

**theorem** `ChatgptAudit.WignerRapidityMeasure016.future_pairing_nonnegative` (proof elided · prova elidida)

> Future-cone positivity in the already fixed (+---) convention.

```lean
theorem future_pairing_nonnegative (a p : Fin 4 → ℝ)
    (ha0 : 0 ≤ a 0) (hp0 : 0 ≤ p 0)
    (ha : a 1^2+a 2^2+a 3^2 ≤ a 0^2)
    (hp : p 1^2+p 2^2+p 3^2 ≤ p 0^2) : 0 ≤ orbitPairing a p := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.shellMomentum_future` (proof elided · prova elidida)

```lean
theorem shellMomentum_future (m : ℝ) (y : MomentumCoordinates) :
    0 ≤ shellMomentum m y 0 ∧
    (shellMomentum m y 1)^2+(shellMomentum m y 2)^2+(shellMomentum m y 3)^2 ≤
      (shellMomentum m y 0)^2 := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalEnergy_nonnegative` (proof elided · prova elidida)

```lean
theorem orbitalEnergy_nonnegative (m : ℝ) (a : Fin 4 → ℝ)
    (ha0 : 0 ≤ a 0) (ha : a 1^2+a 2^2+a 3^2 ≤ a 0^2)
    (y : MomentumCoordinates) : 0 ≤ orbitPairing a (shellMomentum m y) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalEnergy_measurable` (proof elided · prova elidida)

```lean
theorem orbitalEnergy_measurable (m : ℝ) (a : Fin 4 → ℝ) :
    Measurable (fun y => orbitPairing a (shellMomentum m y)) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalSpectralIntegral_holomorphic` (proof elided · prova elidida)

> The finite measure is explicit input here; the following module will
> specialize it to the density of a genuine L² state.

```lean
theorem orbitalSpectralIntegral_holomorphic (m : ℝ) (a : Fin 4 → ℝ)
    (ha0 : 0 ≤ a 0) (ha : a 1^2+a 2^2+a 3^2 ≤ a 0^2)
    (ν : Measure MomentumCoordinates) [IsFiniteMeasure ν] :
    DifferentiableOn ℂ (spectralIntegral ν (fun y => orbitPairing a (shellMomentum m y)))
      {z : ℂ | 0 < z.im} := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalSpectralIntegral_bound` (proof elided · prova elidida)

```lean
theorem orbitalSpectralIntegral_bound (m : ℝ) (a : Fin 4 → ℝ)
    (ha0 : 0 ≤ a 0) (ha : a 1^2+a 2^2+a 3^2 ≤ a 0^2)
    (ν : Measure MomentumCoordinates) [IsFiniteMeasure ν] (z : ℂ) (hz : 0 ≤ z.im) :
    ‖spectralIntegral ν (fun y => orbitPairing a (shellMomentum m y)) z‖ ≤ ν.real univ := …
```

### `TGLExt.O16.OrbitalRapidityMeasure_v4` · v375 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/OrbitalRapidityMeasure_v4.lean)

**abbrev** `ChatgptAudit.WignerRapidityMeasure016.Transverse`

```lean
abbrev Transverse := Fin 2 → ℝ
```

**abbrev** `ChatgptAudit.WignerRapidityMeasure016.MomentumCoordinates`

```lean
abbrev MomentumCoordinates := Transverse × ℝ
```

**def** `ChatgptAudit.WignerRapidityMeasure016.transverseMass`

```lean
def transverseMass (m : ℝ) (q : Transverse) : ℝ :=
  Real.sqrt (m^2 + q 0^2 + q 1^2)
```

**def** `ChatgptAudit.WignerRapidityMeasure016.momentumMeasure`

```lean
def momentumMeasure : Measure MomentumCoordinates :=
  (volume : Measure Transverse).prod (volume : Measure ℝ)
```

**def** `ChatgptAudit.WignerRapidityMeasure016.orbitalWeight`

```lean
def orbitalWeight (m : ℝ) (y : MomentumCoordinates) : ℝ≥0∞ :=
  ENNReal.ofReal (1 / energy (transverseMass m y.1) y.2)
```

**def** `ChatgptAudit.WignerRapidityMeasure016.orbitalMeasure`

```lean
def orbitalMeasure (m : ℝ) : Measure MomentumCoordinates :=
  momentumMeasure.withDensity (orbitalWeight m)
```

**def** `ChatgptAudit.WignerRapidityMeasure016.rapidityChart`

```lean
def rapidityChart (m : ℝ) (y : MomentumCoordinates) : MomentumCoordinates :=
  (y.1, longitudinal (transverseMass m y.1) y.2)
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.transverseMass_sq` (proof elided · prova elidida)

```lean
theorem transverseMass_sq (m : ℝ) (q : Transverse) :
    transverseMass m q ^ 2 = m^2+q 0^2+q 1^2 := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.transverseMass_pos_of_mass` (proof elided · prova elidida)

```lean
theorem transverseMass_pos_of_mass (m : ℝ) (hm : 0<m) (q : Transverse) :
    0<transverseMass m q := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.transverseMass_pos_of_ne_zero` (proof elided · prova elidida)

```lean
theorem transverseMass_pos_of_ne_zero (m : ℝ) (q : Transverse) (hq : q≠0) :
    0<transverseMass m q := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.transverseMass_pos_ae` (proof elided · prova elidida)

```lean
theorem transverseMass_pos_ae (m : ℝ) :
    ∀ᵐ q ∂(volume : Measure Transverse), 0<transverseMass m q := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbital_iterated_lintegral` (proof elided · prova elidida)

```lean
theorem orbital_iterated_lintegral (m : ℝ) (g : MomentumCoordinates → ℝ≥0∞) :
    (∫⁻ q : Transverse, ∫⁻ p : ℝ, orbitalWeight m (q,p) * g (q,p)) =
      ∫⁻ q : Transverse, ∫⁻ x : ℝ, g (rapidityChart m (q,x)) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.exceptional_axis_null` (proof elided · prova elidida)

```lean
theorem exceptional_axis_null :
    momentumMeasure (({0} : Set Transverse) ×ˢ (Set.univ : Set ℝ))=0 := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.exceptional_axis_orbital_null` (proof elided · prova elidida)

```lean
theorem exceptional_axis_orbital_null (m : ℝ) :
    orbitalMeasure m (({0} : Set Transverse) ×ˢ (Set.univ : Set ℝ))=0 := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalWeight_measurable` (proof elided · prova elidida)

```lean
theorem orbitalWeight_measurable (m : ℝ) : Measurable (orbitalWeight m) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.rapidityChart_continuous` (proof elided · prova elidida)

```lean
theorem rapidityChart_continuous (m : ℝ) : Continuous (rapidityChart m) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbital_lintegral` (proof elided · prova elidida)

> The actual weighted three-dimensional integral equals its rapidity pullback.

```lean
theorem orbital_lintegral (m : ℝ) (g : MomentumCoordinates → ℝ≥0∞)
    (hg : Measurable g) :
    (∫⁻ p, g p ∂orbitalMeasure m) =
      ∫⁻ x, g (rapidityChart m x) ∂momentumMeasure := …
```

### `TGLExt.O16.OrbitalRapidityTransport_v3` · v375 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/OrbitalRapidityTransport_v3.lean)

**theorem** `ChatgptAudit.WignerRapidityMeasure016.rapidityChart_measurePreserving` (proof elided · prova elidida)

```lean
theorem rapidityChart_measurePreserving (m : ℝ) :
    MeasurePreserving (rapidityChart m) momentumMeasure (orbitalMeasure m) := …
```

**def** `ChatgptAudit.WignerRapidityMeasure016.inverseRapidityChart`

```lean
def inverseRapidityChart (m : ℝ) (y : MomentumCoordinates) : MomentumCoordinates :=
  (y.1, Real.arsinh (y.2 / transverseMass m y.1))
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.inverseRapidityChart_measurable` (proof elided · prova elidida)

```lean
theorem inverseRapidityChart_measurable (m : ℝ) : Measurable (inverseRapidityChart m) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.inverse_chart_of_positive` (proof elided · prova elidida)

```lean
theorem inverse_chart_of_positive (m : ℝ) (y : MomentumCoordinates)
    (h : 0 < transverseMass m y.1) :
    inverseRapidityChart m (rapidityChart m y) = y := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.chart_inverse_of_positive` (proof elided · prova elidida)

```lean
theorem chart_inverse_of_positive (m : ℝ) (y : MomentumCoordinates)
    (h : 0 < transverseMass m y.1) :
    rapidityChart m (inverseRapidityChart m y) = y := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.inverse_chart_ae` (proof elided · prova elidida)

```lean
theorem inverse_chart_ae (m : ℝ) :
    (fun y => inverseRapidityChart m (rapidityChart m y)) =ᵐ[momentumMeasure] id := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.chart_inverse_ae` (proof elided · prova elidida)

```lean
theorem chart_inverse_ae (m : ℝ) :
    (fun y => rapidityChart m (inverseRapidityChart m y)) =ᵐ[orbitalMeasure m] id := …
```

**def** `ChatgptAudit.WignerRapidityMeasure016.orbitalL2Pullback`

> Pullback is a genuine linear isometry of L2 equivalence classes.

```lean
def orbitalL2Pullback (m : ℝ) :
    Lp E 2 (orbitalMeasure m) →ₗᵢ[ℂ] Lp E 2 momentumMeasure :=
  Lp.compMeasurePreservingₗᵢ ℂ (rapidityChart m) (rapidityChart_measurePreserving m)
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalL2Pullback_ae` (proof elided · prova elidida)

```lean
theorem orbitalL2Pullback_ae (m : ℝ) (f : Lp E 2 (orbitalMeasure m)) :
    orbitalL2Pullback m f =ᵐ[momentumMeasure] fun y => f (rapidityChart m y) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalL2Pullback_norm` (proof elided · prova elidida)

```lean
theorem orbitalL2Pullback_norm (m : ℝ) (f : Lp E 2 (orbitalMeasure m)) :
    ‖orbitalL2Pullback m f‖ = ‖f‖ := …
```

**def** `ChatgptAudit.WignerRapidityMeasure016.coordinateBoost`

```lean
def coordinateBoost (m s : ℝ) (y : MomentumCoordinates) : MomentumCoordinates :=
  (y.1, Real.cosh s * y.2 + Real.sinh s * energy (transverseMass m y.1) y.2)
```

**def** `ChatgptAudit.WignerRapidityMeasure016.coordinateShift`

```lean
def coordinateShift (s : ℝ) (y : MomentumCoordinates) : MomentumCoordinates :=
  (y.1, y.2+s)
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.boost_chart_intertwines_of_positive` (proof elided · prova elidida)

```lean
theorem boost_chart_intertwines_of_positive (m s : ℝ) (y : MomentumCoordinates)
    (h : 0 < transverseMass m y.1) :
    coordinateBoost m s (rapidityChart m y) = rapidityChart m (coordinateShift s y) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.boost_chart_intertwines_ae` (proof elided · prova elidida)

```lean
theorem boost_chart_intertwines_ae (m s : ℝ) :
    (fun y => coordinateBoost m s (rapidityChart m y)) =ᵐ[momentumMeasure]
      (fun y => rapidityChart m (coordinateShift s y)) := …
```

### `TGLExt.O16.OrbitalStateAnalytic` · v375 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/OrbitalStateAnalytic.lean)

**def** `ChatgptAudit.WignerRapidityMeasure016.stateDensityMeasure`

```lean
def stateDensityMeasure (μ : Measure X) (f : Lp E 2 μ) : Measure X :=
  μ.withDensity (fun x => ENNReal.ofReal (‖f x‖^2))
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.stateDensityMeasure_finite` (proof elided · prova elidida)

```lean
theorem stateDensityMeasure_finite (μ : Measure X) (f : Lp E 2 μ) :
    IsFiniteMeasure (stateDensityMeasure μ f) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.stateDensity_integral_multiplier` (proof elided · prova elidida)

```lean
theorem stateDensity_integral_multiplier (μ : Measure X) (f : Lp E 2 μ)
    (u : X → ℂ) (hu : Measurable u) (hn : ∀ x, ‖u x‖=1) :
    (∫ x, u x ∂stateDensityMeasure μ f) = ⟪f, unitMultiplier μ u hu hn f⟫_ℂ := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalPhase_real_parameter` (proof elided · prova elidida)

```lean
theorem orbitalPhase_real_parameter (m t : ℝ) (a : Fin 4 → ℝ) (y : MomentumCoordinates) :
    spectralPhase (t : ℂ) (orbitPairing a (shellMomentum m y)) =
      orbitalPhase m (t • a) y := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalStateIntegral_boundary` (proof elided · prova elidida)

```lean
theorem orbitalStateIntegral_boundary (m t : ℝ) (a : Fin 4 → ℝ)
    (f : Lp E 2 (orbitalMeasure m)) :
    spectralIntegral (stateDensityMeasure (orbitalMeasure m) f)
      (fun y => orbitPairing a (shellMomentum m y)) (t : ℂ) =
        ⟪f, orbitalTranslation m (t • a) f⟫_ℂ := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbital_positive_energy_analytic` (proof elided · prova elidida)

> The analytic positive-energy conclusion for the actual orbital translations,
> including the real boundary coefficient of every L² vector.

```lean
theorem orbital_positive_energy_analytic (m : ℝ) (a : Fin 4 → ℝ)
    (ha0 : 0 ≤ a 0) (ha : a 1^2+a 2^2+a 3^2 ≤ a 0^2)
    (f : Lp E 2 (orbitalMeasure m)) : ∃ F : ℂ → ℂ,
      DiffContOnCl ℂ F {z : ℂ | 0 < z.im} ∧
      (∃ M : ℝ, ∀ z : ℂ, 0 ≤ z.im → ‖F z‖ ≤ M) ∧
      (∀ t : ℝ, F t = ⟪f, orbitalTranslation m (t • a) f⟫_ℂ) := …
```

### `TGLExt.O16.OrbitalTranslationOperators_v2` · v375 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/OrbitalTranslationOperators_v2.lean)

**def** `ChatgptAudit.WignerRapidityMeasure016.orbitalTranslation`

> Actual translation operator on the weighted mass-shell L² space.
> The same scalar phase acts on every complex fiber, including ℂ × ℂ.

```lean
def orbitalTranslation (m : ℝ) (a : Fin 4 → ℝ) :
    Lp E 2 (orbitalMeasure m) →L[ℂ] Lp E 2 (orbitalMeasure m) :=
  unitMultiplier (orbitalMeasure m) (orbitalPhase m a)
    (orbitalPhase_continuous m a).measurable (orbitalPhase_norm m a)
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalTranslation_ae` (proof elided · prova elidida)

```lean
theorem orbitalTranslation_ae (m : ℝ) (a : Fin 4 → ℝ)
    (f : Lp E 2 (orbitalMeasure m)) :
    orbitalTranslation m a f =ᵐ[orbitalMeasure m] fun y => orbitalPhase m a y • f y := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalTranslation_norm` (proof elided · prova elidida)

```lean
theorem orbitalTranslation_norm (m : ℝ) (a : Fin 4 → ℝ)
    (f : Lp E 2 (orbitalMeasure m)) : ‖orbitalTranslation m a f‖ = ‖f‖ := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalPhase_add` (proof elided · prova elidida)

```lean
theorem orbitalPhase_add (m : ℝ) (a b : Fin 4 → ℝ) (y : MomentumCoordinates) :
    orbitalPhase m (a+b) y = orbitalPhase m a y * orbitalPhase m b y := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalTranslation_zero` (proof elided · prova elidida)

```lean
theorem orbitalTranslation_zero (m : ℝ) (f : Lp E 2 (orbitalMeasure m)) :
    orbitalTranslation m 0 f = f := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalTranslation_add` (proof elided · prova elidida)

```lean
theorem orbitalTranslation_add (m : ℝ) (a b : Fin 4 → ℝ)
    (f : Lp E 2 (orbitalMeasure m)) :
    orbitalTranslation m (a+b) f = orbitalTranslation m a (orbitalTranslation m b f) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalTranslation_inverse` (proof elided · prova elidida)

```lean
theorem orbitalTranslation_inverse (m : ℝ) (a : Fin 4 → ℝ)
    (f : Lp E 2 (orbitalMeasure m)) :
    orbitalTranslation m (-a) (orbitalTranslation m a f) = f := …
```

**def** `ChatgptAudit.WignerRapidityMeasure016.orbitalTranslationIsometry`

```lean
def orbitalTranslationIsometry (m : ℝ) (a : Fin 4 → ℝ) :
    Lp E 2 (orbitalMeasure m) →ₗᵢ[ℂ] Lp E 2 (orbitalMeasure m) where
  toLinearMap := (orbitalTranslation m a).toLinearMap
  norm_map' := orbitalTranslation_norm m a
```

**def** `ChatgptAudit.WignerRapidityMeasure016.orbitalTranslationEquiv`

```lean
def orbitalTranslationEquiv (m : ℝ) (a : Fin 4 → ℝ) :
    Lp E 2 (orbitalMeasure m) ≃ₗᵢ[ℂ] Lp E 2 (orbitalMeasure m) :=
  LinearIsometryEquiv.ofLinearIsometry (orbitalTranslationIsometry m a)
    (orbitalTranslation m (-a)).toLinearMap
    (by
      apply LinearMap.ext
      intro f
      change orbitalTranslation m a (orbitalTranslation m (-a) f) = f
      simpa only [neg_neg] using orbitalTranslation_inverse m (-a) f)
    (by
      apply LinearMap.ext
      intro f
      change orbitalTranslation m (-a) (orbitalTranslation m a f) = f
      exact orbitalTranslation_inverse m a f)
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalTranslationEquiv_apply` (proof elided · prova elidida)

```lean
theorem orbitalTranslationEquiv_apply (m : ℝ) (a : Fin 4 → ℝ)
    (f : Lp E 2 (orbitalMeasure m)) :
    orbitalTranslationEquiv m a f = orbitalTranslation m a f := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalTranslation_faithful` (proof elided · prova elidida)

> Kernel faithfulness for all nonnegative masses and every nontrivial complex fiber.
> The a.e. multiplier is upgraded by full support and continuity before using the
> already compiled pointwise character theorems.

```lean
theorem orbitalTranslation_faithful [Nontrivial E] (m : ℝ) (hm : 0 ≤ m)
    (a : Fin 4 → ℝ)
    (h : ∀ f : Lp E 2 (orbitalMeasure m), orbitalTranslation m a f = f) : a = 0 := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.orbitalTranslation_injective` (proof elided · prova elidida)

```lean
theorem orbitalTranslation_injective [Nontrivial E] (m : ℝ) (hm : 0 ≤ m) :
    Function.Injective (orbitalTranslation (E := E) m) := …
```

### `TGLExt.O16.PenaltyThreeLocksBridge_v2` · v375 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/PenaltyThreeLocksBridge_v2.lean)

**theorem** `ORDEM016.EquationOfTruth.penalty_eq_kernel_H3L` (proof elided · prova elidida)

> Exact equality of operators; no claim about floating-point runtime operands.

```lean
theorem penalty_eq_kernel_H3L :
    (penalty ![Dc.toContinuousLinearMap,Db.toContinuousLinearMap,Dz.toContinuousLinearMap]).toLinearMap =
      TGL.FiniteThreeLocks.H3L Dc Db Dz := …
```

**theorem** `ORDEM016.EquationOfTruth.reading_eq_kernel_PF` (proof elided · prova elidida)

```lean
theorem reading_eq_kernel_PF :
    reading (penalty ![Dc.toContinuousLinearMap,Db.toContinuousLinearMap,Dz.toContinuousLinearMap]) =
      TGL.FiniteThreeLocks.PF Dc Db Dz := …
```

### `TGLExt.O16.PeriodHeatCalibration_v3` · v375 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/PeriodHeatCalibration_v3.lean)

**theorem** `ChatgptAudit.PolarPeriod016.boost_defect_with_derived_period` (proof elided · prova elidida)

```lean
theorem boost_defect_with_derived_period (a c rate mass eta t period : ℝ)
    (hr : 0 < rate) (hp : 0 < period)
    (h : AngularQuotientFaithful rate period) :
    boostSegmentDefect a c rate mass eta t =
      boostSegmentHeat a c rate (waveMatter a c mass) t -
        ((1/period)*eta)*boostSegmentArea a c t := …
```

**theorem** `ChatgptAudit.PolarPeriod016.polar_period_scale` (proof elided · prova elidida)

```lean
theorem polar_period_scale {kappa period c : ℝ} (hk : kappa ≠ 0) (hc : c ≠ 0)
    (h : AngularQuotientFaithful kappa period) :
    AngularQuotientFaithful (c*kappa) (period/c) := …
```

**theorem** `ChatgptAudit.PolarPeriod016.reciprocal_temperature_scale` (proof elided · prova elidida)

```lean
theorem reciprocal_temperature_scale (period c : ℝ) :
    1/(period/c) = c*(1/period) := …
```

**theorem** `ChatgptAudit.PolarPeriod016.kappa_temperature_ratio` (proof elided · prova elidida)

```lean
theorem kappa_temperature_ratio {kappa period : ℝ} (hk : 0 < kappa)
    (hp : 0 < period) (h : AngularQuotientFaithful kappa period) :
    kappa/(1/period) = 2*Real.pi := …
```

**theorem** `ChatgptAudit.PolarPeriod016.temperature_ratio_scale` (proof elided · prova elidida)

```lean
theorem temperature_ratio_scale (kappa temperature c : ℝ) (hc : c ≠ 0) :
    (c*kappa)/(c*temperature) = kappa/temperature := …
```

**theorem** `ChatgptAudit.PolarPeriod016.boost_balance_scale_iff` (proof elided · prova elidida)

```lean
theorem boost_balance_scale_iff (a c rate mass eta scale : ℝ)
    (ha : 0 ≤ a) (hc : 0 ≤ c) (hr : rate ≠ 0) (hs : scale ≠ 0) :
    Tendsto (fun t => boostSegmentDefect a c (scale*rate) mass eta t/t^2)
      (𝓝[<] 0) (𝓝 0) ↔
    Tendsto (fun t => boostSegmentDefect a c rate mass eta t/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

### `TGLExt.O16.PhotonCharacterCocycle` · v375 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/PhotonCharacterCocycle.lean)

**def** `ORDEM016.D1prime.ScreenOrientationMeasured`

```lean
def ScreenOrientationMeasured (g : (Fin 4 → ℝ) →ₗ[ℝ] (Fin 4 → ℝ))
    (x y : MomentumCoordinates) : Prop :=
  screenCoefficient g x y 0 0 * screenCoefficient g x y 1 1 -
    screenCoefficient g x y 0 1 * screenCoefficient g x y 1 0 = 1
```

**theorem** `ORDEM016.D1prime.oriented_screen_entries` (proof elided · prova elidida)

```lean
theorem oriented_screen_entries (g : (Fin 4 → ℝ) →ₗ[ℝ] (Fin 4 → ℝ))
    (x y : MomentumCoordinates) (hx : x.1 ≠ 0) (hy : y.1 ≠ 0)
    (gp : g (shellMomentum 0 (rapidityChart 0 x))=shellMomentum 0 (rapidityChart 0 y))
    (gm : ∀ a b,orbitPairing (g a) (g b)=orbitPairing a b)
    (ho : ScreenOrientationMeasured g x y) :
    screenCoefficient g x y 1 1=screenCoefficient g x y 0 0 ∧
    screenCoefficient g x y 1 0= -screenCoefficient g x y 0 1 ∧
    screenCoefficient g x y 0 0*screenCoefficient g x y 0 0+
      screenCoefficient g x y 0 1*screenCoefficient g x y 0 1=1 := …
```

**def** `ORDEM016.D1prime.screenPhase`

```lean
def screenPhase (g : (Fin 4 → ℝ) →ₗ[ℝ] (Fin 4 → ℝ))
    (x y : MomentumCoordinates) : ℂ :=
  photonPhase (screenCoefficient g x y 0 0) (screenCoefficient g x y 0 1)
```

**theorem** `ORDEM016.D1prime.oriented_screen_phase_unit` (proof elided · prova elidida)

```lean
theorem oriented_screen_phase_unit (g : (Fin 4 → ℝ) →ₗ[ℝ] (Fin 4 → ℝ))
    (x y : MomentumCoordinates) (hx : x.1 ≠ 0) (hy : y.1 ≠ 0)
    (gp : g (shellMomentum 0 (rapidityChart 0 x))=shellMomentum 0 (rapidityChart 0 y))
    (gm : ∀ a b,orbitPairing (g a) (g b)=orbitPairing a b)
    (ho : ScreenOrientationMeasured g x y) : Complex.normSq (screenPhase g x y)=1 := …
```

**theorem** `ORDEM016.D1prime.screen_phase_cocycle` (proof elided · prova elidida)

> The U(1) composition is extracted from the concrete transverse coefficients.
> Orientation remains an explicit obligation for physical Lorentz transports.

```lean
theorem screen_phase_cocycle
    (g h : (Fin 4 → ℝ) →ₗ[ℝ] (Fin 4 → ℝ))
    (x y z : MomentumCoordinates) (hx : x.1 ≠ 0) (hy : y.1 ≠ 0) (hz : z.1 ≠ 0)
    (hp : h (shellMomentum 0 (rapidityChart 0 x))=shellMomentum 0 (rapidityChart 0 y))
    (gp : g (shellMomentum 0 (rapidityChart 0 y))=shellMomentum 0 (rapidityChart 0 z))
    (hm : ∀ a b,orbitPairing (h a) (h b)=orbitPairing a b)
    (ho : ScreenOrientationMeasured h x y) :
    screenPhase (g.comp h) x z=screenPhase g y z*screenPhase h x y := …
```

**theorem** `ORDEM016.D1prime.conjugate_phase_cocycle` (proof elided · prova elidida)

> The opposite helicity obeys the same composition law after conjugation.

```lean
theorem conjugate_phase_cocycle (a b c : ℂ) (h : a=b*c) :
    star a=star b*star c := …
```

