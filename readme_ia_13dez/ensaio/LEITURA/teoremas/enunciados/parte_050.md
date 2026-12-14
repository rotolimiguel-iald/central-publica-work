<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 50 of 138 · parte 50 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_049.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_051.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.FLRWFieldEquations` · v357 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FLRWFieldEquations.lean)

> Order 012 B2: components and conservation for the same metric construction.

**theorem** `ChatgptAudit.FLRW.flrw_einstein_tensor` (proof elided · prova elidida)

```lean
theorem flrw_einstein_tensor (U : Set Coordinate4) (hU : IsOpen U) (a : ℝ → ℝ)
    (ha : ∀ y∈U, ContDiffAt ℝ ∞ a (y 0)) (hpos : ∀ y∈U, 0 < a (y 0))
    (x : Coordinate4) (hx : x∈U) :
    geometricEinsteinTensor (flrwMetric a) (metricInverse (flrwMetric a))
      (leviCivitaField (flrwMetric a) (metricInverse (flrwMetric a))) x =
      Matrix.diagonal ![3*(flrwHubble a (x 0))^2,
        -(2*a (x 0)*deriv (deriv a) (x 0)+(deriv a (x 0))^2),
        -(2*a (x 0)*deriv (deriv a) (x 0)+(deriv a (x 0))^2),
        -(2*a (x 0)*deriv (deriv a) (x 0)+(deriv a (x 0))^2)] := …
```

**theorem** `ChatgptAudit.FLRW.flrw_einstein_00` (proof elided · prova elidida)

```lean
theorem flrw_einstein_00 (U : Set Coordinate4) (hU : IsOpen U) (a : ℝ → ℝ)
    (ha : ∀ y∈U, ContDiffAt ℝ ∞ a (y 0)) (hpos : ∀ y∈U, 0 < a (y 0))
    (x : Coordinate4) (hx : x∈U) :
    geometricEinsteinTensor (flrwMetric a) (metricInverse (flrwMetric a))
      (leviCivitaField (flrwMetric a) (metricInverse (flrwMetric a))) x 0 0 =
      3*(flrwHubble a (x 0))^2 := …
```

**theorem** `ChatgptAudit.FLRW.flrw_einstein_spatial` (proof elided · prova elidida)

```lean
theorem flrw_einstein_spatial (U : Set Coordinate4) (hU : IsOpen U) (a : ℝ → ℝ)
    (ha : ∀ y∈U, ContDiffAt ℝ ∞ a (y 0)) (hpos : ∀ y∈U, 0 < a (y 0))
    (x : Coordinate4) (hx : x∈U) (i : Fin 4) (hi : i ≠ 0) :
    geometricEinsteinTensor (flrwMetric a) (metricInverse (flrwMetric a))
      (leviCivitaField (flrwMetric a) (metricInverse (flrwMetric a))) x i i =
      -(2*a (x 0)*deriv (deriv a) (x 0)+(deriv a (x 0))^2) := …
```

**theorem** `ChatgptAudit.FLRW.flrw_null_ricci` (proof elided · prova elidida)

```lean
theorem flrw_null_ricci (U : Set Coordinate4) (hU : IsOpen U) (a : ℝ → ℝ)
    (ha : ∀ y∈U, ContDiffAt ℝ ∞ a (y 0)) (hpos : ∀ y∈U, 0 < a (y 0))
    (x : Coordinate4) (hx : x∈U) (k : SpacetimeVector)
    (hk : tensorQuad (flrwMetric a x) k = 0) :
    tensorQuad (coordinateRicci
      (leviCivitaField (flrwMetric a) (metricInverse (flrwMetric a))) x) k =
      2*((flrwHubble a (x 0))^2-deriv (deriv a) (x 0)/a (x 0))*(k 0)^2 := …
```

**def** `ChatgptAudit.FLRW.flrwStress`

```lean
def flrwStress (a rho pressure : ℝ → ℝ) : TensorField4 := fun x =>
  Matrix.diagonal ![rho (x 0), pressure (x 0)*(a (x 0))^2,
    pressure (x 0)*(a (x 0))^2, pressure (x 0)*(a (x 0))^2]
```

**theorem** `ChatgptAudit.FLRW.flrw_stress_symmetric` (proof elided · prova elidida)

```lean
theorem flrw_stress_symmetric (a rho pressure : ℝ → ℝ) (x : Coordinate4) :
    (flrwStress a rho pressure x)ᵀ = flrwStress a rho pressure x := …
```

**theorem** `ChatgptAudit.FLRW.flrw_stress_differentiable` (proof elided · prova elidida)

```lean
theorem flrw_stress_differentiable (U : Set Coordinate4) (a rho pressure : ℝ → ℝ)
    (ha : ∀ x∈U, DifferentiableAt ℝ a (x 0))
    (hr : ∀ x∈U, DifferentiableAt ℝ rho (x 0))
    (hp : ∀ x∈U, DifferentiableAt ℝ pressure (x 0)) :
    ∀ i j, DifferentiableOn ℝ (fun x => flrwStress a rho pressure x i j) U := …
```

**theorem** `ChatgptAudit.FLRW.flrw_stress_jet` (proof elided · prova elidida)

```lean
theorem flrw_stress_jet (a rho pressure : ℝ → ℝ) (x : Coordinate4)
    (ha : DifferentiableAt ℝ a (x 0)) (hr : DifferentiableAt ℝ rho (x 0))
    (hp : DifferentiableAt ℝ pressure (x 0)) (i : Fin 4) :
    tensorFieldJet (flrwStress a rho pressure) x i = if i = 0 then
      Matrix.diagonal ![deriv rho (x 0),
        deriv pressure (x 0)*(a (x 0))^2 + pressure (x 0)*(2*a (x 0)*deriv a (x 0)),
        deriv pressure (x 0)*(a (x 0))^2 + pressure (x 0)*(2*a (x 0)*deriv a (x 0)),
        deriv pressure (x 0)*(a (x 0))^2 + pressure (x 0)*(2*a (x 0)*deriv a (x 0))]
      else 0 := …
```

**theorem** `ChatgptAudit.FLRW.flrw_stress_divergence` (proof elided · prova elidida)

```lean
theorem flrw_stress_divergence (a rho pressure : ℝ → ℝ) (x : Coordinate4)
    (hz : a (x 0) ≠ 0) (ha : DifferentiableAt ℝ a (x 0))
    (hr : DifferentiableAt ℝ rho (x 0)) (hp : DifferentiableAt ℝ pressure (x 0)) :
    tensorFieldDivergence (metricInverse (flrwMetric a))
      (leviCivitaField (flrwMetric a) (metricInverse (flrwMetric a)))
      (flrwStress a rho pressure) x =
      ![deriv rho (x 0)+3*flrwHubble a (x 0)*(rho (x 0)+pressure (x 0)),0,0,0] := …
```

**theorem** `ChatgptAudit.FLRW.flrw_continuity` (proof elided · prova elidida)

```lean
theorem flrw_continuity (a rho pressure : ℝ → ℝ) (x : Coordinate4)
    (hz : a (x 0) ≠ 0) (ha : DifferentiableAt ℝ a (x 0))
    (hr : DifferentiableAt ℝ rho (x 0)) (hp : DifferentiableAt ℝ pressure (x 0))
    (hdiv : tensorFieldDivergence (metricInverse (flrwMetric a))
      (leviCivitaField (flrwMetric a) (metricInverse (flrwMetric a)))
      (flrwStress a rho pressure) x 0 = 0) :
    deriv rho (x 0)+3*flrwHubble a (x 0)*(rho (x 0)+pressure (x 0)) = 0 := …
```

**theorem** `ChatgptAudit.FLRW.flrw_friedmann_first` (proof elided · prova elidida)

> The 00 component of the existing metric equation; its constant stays explicit.

```lean
theorem flrw_friedmann_first (U : Set Coordinate4) (hU : IsOpen U)
    (a rho pressure : ℝ → ℝ) (ha : ∀ y∈U, ContDiffAt ℝ ∞ a (y 0))
    (hpos : ∀ y∈U, 0 < a (y 0)) (x : Coordinate4) (hx : x∈U)
    (coupling cosmological : ℝ)
    (hE : geometricEinsteinTensor (flrwMetric a) (metricInverse (flrwMetric a))
      (leviCivitaField (flrwMetric a) (metricInverse (flrwMetric a))) x +
      cosmological • flrwMetric a x = coupling • flrwStress a rho pressure x) :
    (flrwHubble a (x 0))^2 = coupling/3*rho (x 0)-cosmological/3 := …
```

**theorem** `ChatgptAudit.FLRW.flrw_acceleration` (proof elided · prova elidida)

```lean
theorem flrw_acceleration (U : Set Coordinate4) (hU : IsOpen U)
    (a rho pressure : ℝ → ℝ) (ha : ∀ y∈U, ContDiffAt ℝ ∞ a (y 0))
    (hpos : ∀ y∈U, 0 < a (y 0)) (x : Coordinate4) (hx : x∈U)
    (coupling cosmological : ℝ)
    (hE : geometricEinsteinTensor (flrwMetric a) (metricInverse (flrwMetric a))
      (leviCivitaField (flrwMetric a) (metricInverse (flrwMetric a))) x +
      cosmological • flrwMetric a x = coupling • flrwStress a rho pressure x) :
    deriv (deriv a) (x 0)/a (x 0) =
      -coupling/6*(rho (x 0)+3*pressure (x 0))-cosmological/3 := …
```

**theorem** `ChatgptAudit.FLRW.flrw_friedmann_second` (proof elided · prova elidida)

```lean
theorem flrw_friedmann_second (U : Set Coordinate4) (hU : IsOpen U)
    (a rho pressure : ℝ → ℝ) (ha : ∀ y∈U, ContDiffAt ℝ ∞ a (y 0))
    (hpos : ∀ y∈U, 0 < a (y 0)) (x : Coordinate4) (hx : x∈U)
    (coupling cosmological : ℝ)
    (hE : geometricEinsteinTensor (flrwMetric a) (metricInverse (flrwMetric a))
      (leviCivitaField (flrwMetric a) (metricInverse (flrwMetric a))) x +
      cosmological • flrwMetric a x = coupling • flrwStress a rho pressure x) :
    deriv (flrwHubble a) (x 0) = -coupling/2*(rho (x 0)+pressure (x 0)) := …
```

**theorem** `ChatgptAudit.FLRW.flrw_friedmann_from_general_metric` (proof elided · prova elidida)

> Instantiates the existing general Einstein theorem, then reads the FLRW equations.
> The null balance and covariant conservation remain explicit hypotheses.

```lean
theorem flrw_friedmann_from_general_metric
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (a rho pressure : ℝ → ℝ) (eta : ℝ)
    (ha : ∀ y∈U, ContDiffAt ℝ ∞ a (y 0)) (hpos : ∀ y∈U, 0 < a (y 0))
    (hr : ∀ y∈U, DifferentiableAt ℝ rho (y 0))
    (hp : ∀ y∈U, DifferentiableAt ℝ pressure (y 0))
    (H_null : ∀ x∈U, ∀ v, tensorQuad (flrwMetric a x) v = 0 →
      tensorQuad (coordinateRicci (leviCivitaField (flrwMetric a) (metricInverse (flrwMetric a))) x-
        (2*Real.pi/eta) • flrwStress a rho pressure x) v = 0)
    (H_conservation : ∀ x∈U, ∀ j, tensorFieldDivergence (metricInverse (flrwMetric a))
      (leviCivitaField (flrwMetric a) (metricInverse (flrwMetric a)))
      (flrwStress a rho pressure) x j = 0) :
    ∃ cosmological : ℝ, ∀ x∈U,
      (flrwHubble a (x 0))^2 = (2*Real.pi/eta)/3*rho (x 0)-cosmological/3 ∧
      deriv (flrwHubble a) (x 0) = -(2*Real.pi/eta)/2*(rho (x 0)+pressure (x 0)) ∧
      deriv rho (x 0)+3*flrwHubble a (x 0)*(rho (x 0)+pressure (x 0)) = 0 := …
```

**theorem** `ChatgptAudit.FLRW.flrw_newton_coefficient` (proof elided · prova elidida)

> The Newton coefficient uses the imported area calibration; G is not derived.

```lean
theorem flrw_newton_coefficient (G : ℝ) (hG : 0 < G) :
    (2*Real.pi/(1/(4*G)))/3 = 8*Real.pi*G/3 := …
```

### `TGLExt.FLRWGeometry` · v357 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FLRWGeometry.lean)

> Order 012 B2: flat FLRW in the existing Coordinate4 chart. These are definitions
> and evaluations of the same metric/inverse/Levi-Civita machinery consumed by
> metric_only_einstein_equation. No Ricci or Einstein component is an input field.

**def** `ChatgptAudit.FLRW.flrwMetric`

```lean
def flrwMetric (a : ℝ → ℝ) : TensorField4 := fun x =>
  Matrix.diagonal ![1, -(a (x 0))^2, -(a (x 0))^2, -(a (x 0))^2]
```

**def** `ChatgptAudit.FLRW.flrwInverse`

```lean
def flrwInverse (a : ℝ → ℝ) : TensorField4 := fun x =>
  Matrix.diagonal ![1, -((a (x 0))^2)⁻¹, -((a (x 0))^2)⁻¹, -((a (x 0))^2)⁻¹]
```

**def** `ChatgptAudit.FLRW.flrwHubble`

```lean
def flrwHubble (a : ℝ → ℝ) (t : ℝ) : ℝ := deriv a t / a t
```

**theorem** `ChatgptAudit.FLRW.flrw_metric_lorentz` (proof elided · prova elidida)

```lean
theorem flrw_metric_lorentz (a : ℝ → ℝ) (x : Coordinate4)
    (ha : a (x 0) ≠ 0) : LorentzByCongruence (flrwMetric a x) := …
```

**theorem** `ChatgptAudit.FLRW.flrw_inverse_left` (proof elided · prova elidida)

```lean
theorem flrw_inverse_left (a : ℝ → ℝ) (x : Coordinate4)
    (ha : a (x 0) ≠ 0) : flrwInverse a x * flrwMetric a x = 1 := …
```

**theorem** `ChatgptAudit.FLRW.flrw_inverse_right` (proof elided · prova elidida)

```lean
theorem flrw_inverse_right (a : ℝ → ℝ) (x : Coordinate4)
    (ha : a (x 0) ≠ 0) : flrwMetric a x * flrwInverse a x = 1 := …
```

**theorem** `ChatgptAudit.FLRW.flrw_metric_inverse` (proof elided · prova elidida)

> The explicit diagonal inverse is the canonical matrix inverse on the chart.

```lean
theorem flrw_metric_inverse (a : ℝ → ℝ) (x : Coordinate4)
    (ha : a (x 0) ≠ 0) : metricInverse (flrwMetric a) x = flrwInverse a x := …
```

**theorem** `ChatgptAudit.FLRW.coordinatePartial_time_function` (proof elided · prova elidida)

> The coordinate derivative of a scalar time function in the existing chart.

```lean
theorem coordinatePartial_time_function (f : ℝ → ℝ) (f' : ℝ) (x : Coordinate4)
    (hf : HasDerivAt f f' (x 0)) (i : Fin 4) :
    coordinatePartial (fun y => f (y 0)) x i = if i = 0 then f' else 0 := …
```

**theorem** `ChatgptAudit.FLRW.flrw_metric_smooth` (proof elided · prova elidida)

```lean
theorem flrw_metric_smooth (U : Set Coordinate4) (a : ℝ → ℝ)
    (ha : ∀ x∈U, ContDiffAt ℝ ∞ a (x 0)) : SmoothMatrixOn U (flrwMetric a) := …
```

**theorem** `ChatgptAudit.FLRW.flrw_inverse_smooth` (proof elided · prova elidida)

```lean
theorem flrw_inverse_smooth (U : Set Coordinate4) (a : ℝ → ℝ)
    (ha : ∀ x∈U, ContDiffAt ℝ ∞ a (x 0)) (hpos : ∀ x∈U, 0 < a (x 0)) :
    SmoothMatrixOn U (metricInverse (flrwMetric a)) := …
```

**theorem** `ChatgptAudit.FLRW.flrw_metric_jet` (proof elided · prova elidida)

> The first jet is computed from the scale factor, not postulated.

```lean
theorem flrw_metric_jet (a : ℝ → ℝ) (x : Coordinate4)
    (ha : DifferentiableAt ℝ a (x 0)) (i : Fin 4) :
    tensorFieldJet (flrwMetric a) x i = if i = 0 then
      Matrix.diagonal ![0, -2*a (x 0)*deriv a (x 0),
        -2*a (x 0)*deriv a (x 0), -2*a (x 0)*deriv a (x 0)] else 0 := …
```

**def** `ChatgptAudit.FLRW.flrwConnectionForm`

> Two scalar coefficients determine the evaluated FLRW connection.

```lean
def flrwConnectionForm (b h : ℝ) : ConnectionMatrix4 :=
  ![Matrix.diagonal ![0,h,h,h],
    !![0,b,0,0; h,0,0,0; 0,0,0,0; 0,0,0,0],
    !![0,0,b,0; 0,0,0,0; h,0,0,0; 0,0,0,0],
    !![0,0,0,b; 0,0,0,0; 0,0,0,0; h,0,0,0]]
```

**def** `ChatgptAudit.FLRW.flrwConnection`

```lean
def flrwConnection (a : ℝ → ℝ) : ConnectionField4 := fun x =>
  flrwConnectionForm (a (x 0)*deriv a (x 0)) (flrwHubble a (x 0))
```

**theorem** `ChatgptAudit.FLRW.flrw_connection` (proof elided · prova elidida)

> Evaluation of the existing Levi-Civita construction.

```lean
theorem flrw_connection (a : ℝ → ℝ) (x : Coordinate4)
    (ha : a (x 0) ≠ 0) (hd : DifferentiableAt ℝ a (x 0)) :
    leviCivitaField (flrwMetric a) (metricInverse (flrwMetric a)) x =
      flrwConnection a x := …
```

**theorem** `ChatgptAudit.FLRW.flrw_connection_form_jet` (proof elided · prova elidida)

> Differentiating the evaluated connection still uses the chart's first jet.

```lean
theorem flrw_connection_form_jet (b h : ℝ → ℝ) (db dh : ℝ) (x : Coordinate4)
    (hb : HasDerivAt b db (x 0)) (hh : HasDerivAt h dh (x 0)) (i j : Fin 4) :
    connectionFirstJet (fun y => flrwConnectionForm (b (y 0)) (h (y 0))) x i j =
      if i = 0 then flrwConnectionForm db dh j else 0 := …
```

**theorem** `ChatgptAudit.FLRW.flrw_connection_form_ricci` (proof elided · prova elidida)

> Ricci is evaluated from the curvature definition for these connection jets.

```lean
theorem flrw_connection_form_ricci (Gamma : ConnectionField4) (x : Coordinate4)
    (b h db dh : ℝ) (hG : Gamma x = flrwConnectionForm b h)
    (hJ : connectionFirstJet Gamma x = fun i =>
      if i = 0 then flrwConnectionForm db dh else 0) :
    coordinateRicci Gamma x =
      Matrix.diagonal ![-3*(dh+h^2),db+b*h,db+b*h,db+b*h] := …
```

**theorem** `ChatgptAudit.FLRW.flrw_ricci` (proof elided · prova elidida)

> Ricci of the actual metric-generated connection on an open FLRW chart.

```lean
theorem flrw_ricci (U : Set Coordinate4) (hU : IsOpen U) (a : ℝ → ℝ)
    (ha : ∀ y∈U, ContDiffAt ℝ ∞ a (y 0)) (hpos : ∀ y∈U, 0 < a (y 0))
    (x : Coordinate4) (hx : x∈U) :
    coordinateRicci (leviCivitaField (flrwMetric a) (metricInverse (flrwMetric a))) x =
      Matrix.diagonal ![-3*deriv (deriv a) (x 0)/a (x 0),
        a (x 0)*deriv (deriv a) (x 0)+2*(deriv a (x 0))^2,
        a (x 0)*deriv (deriv a) (x 0)+2*(deriv a (x 0))^2,
        a (x 0)*deriv (deriv a) (x 0)+2*(deriv a (x 0))^2] := …
```

### `TGLExt.SectorFluidClosure` · v357 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SectorFluidClosure.lean)

> # Conserved finite fluid sectors (Order 012, B3)
>
> H_sector_nonexchange is the explicitly supplied non-exchange law. Equation-of-state scalars
> are constant in time. The metric equation and the horizon null balance are
> not fields of SectorFluid. No cosmological integration constant is discarded.
> Consumers: tgl_friedmann_from_sector_closure and the B4 comparison of routes.

**structure** `ChatgptAudit.FLRW.SectorFluid`

```lean
structure SectorFluid (ι : Type*) [Fintype ι] (I : Set ℝ) (H : ℝ → ℝ) where
  rho : ι → ℝ → ℝ
  w : ι → ℝ
  rho_nonneg : ∀ i t, t ∈ I → 0 ≤ rho i t
  H_sector_nonexchange : ∀ i t, t ∈ I → HasDerivAt (rho i) (-3*H t*(1+w i)*rho i t) t
```

**def** `ChatgptAudit.FLRW.SectorFluid.totalRho`

```lean
def totalRho (F : SectorFluid ι I H) (t : ℝ) : ℝ := ∑ i, F.rho i t
```

**def** `ChatgptAudit.FLRW.SectorFluid.totalPressure`

```lean
def totalPressure (F : SectorFluid ι I H) (t : ℝ) : ℝ := ∑ i, F.w i*F.rho i t
```

**def** `ChatgptAudit.FLRW.SectorFluid.enthalpy`

```lean
def enthalpy (F : SectorFluid ι I H) (t : ℝ) : ℝ := ∑ i, (1+F.w i)*F.rho i t
```

**def** `ChatgptAudit.FLRW.SectorFluid.wEff`

```lean
def wEff (F : SectorFluid ι I H) (t : ℝ) : ℝ := F.totalPressure t/F.totalRho t
```

**def** `ChatgptAudit.FLRW.SectorFluid.correctedRho`

```lean
def correctedRho (F : SectorFluid ι I H) (c : TGLCoupling) (i : ι) (t : ℝ) : ℝ :=
  (1+c.beta*(1+F.w i))*F.rho i t
```

**def** `ChatgptAudit.FLRW.SectorFluid.correctedTotalRho`

```lean
def correctedTotalRho (F : SectorFluid ι I H) (c : TGLCoupling) (t : ℝ) : ℝ :=
  ∑ i, F.correctedRho c i t
```

**def** `ChatgptAudit.FLRW.SectorFluid.correctedTotalPressure`

```lean
def correctedTotalPressure (F : SectorFluid ι I H) (c : TGLCoupling) (t : ℝ) : ℝ :=
  ∑ i, F.w i*F.correctedRho c i t
```

**theorem** `ChatgptAudit.FLRW.SectorFluid.enthalpy_eq` (proof elided · prova elidida)

```lean
theorem enthalpy_eq (F : SectorFluid ι I H) (t : ℝ) :
    F.enthalpy t = F.totalRho t+F.totalPressure t := …
```

**theorem** `ChatgptAudit.FLRW.SectorFluid.sector_rescaling_preserves_continuity` (proof elided · prova elidida)

> Constant rescaling of the supplied non-exchange law, with the same w.

```lean
theorem sector_rescaling_preserves_continuity (F : SectorFluid ι I H)
    (c : TGLCoupling) (i : ι) (t : ℝ) (ht : t∈I) :
    HasDerivAt (F.correctedRho c i)
      (-3*H t*(1+F.w i)*F.correctedRho c i t) t := …
```

**theorem** `ChatgptAudit.FLRW.SectorFluid.corrected_closure` (proof elided · prova elidida)

```lean
theorem corrected_closure (F : SectorFluid ι I H) (c : TGLCoupling) (t : ℝ) :
    F.correctedTotalRho c t = F.totalRho t+c.beta*F.enthalpy t := …
```

**theorem** `ChatgptAudit.FLRW.SectorFluid.weighted_continuity` (proof elided · prova elidida)

> A finite linear combination of conserved sectors is conserved.

```lean
theorem weighted_continuity (F : SectorFluid ι I H) (weights : ι → ℝ)
    (t : ℝ) (ht : t∈I) :
    HasDerivAt (fun u => ∑ i, weights i*F.rho i u)
      (-3*H t*((∑ i, weights i*F.rho i t)+(∑ i, F.w i*(weights i*F.rho i t)))) t := …
```

**theorem** `ChatgptAudit.FLRW.SectorFluid.total_continuity` (proof elided · prova elidida)

```lean
theorem total_continuity (F : SectorFluid ι I H) (t : ℝ) (ht : t∈I) :
    deriv F.totalRho t+3*H t*(F.totalRho t+F.totalPressure t) = 0 := …
```

**theorem** `ChatgptAudit.FLRW.SectorFluid.corrected_rho_deriv` (proof elided · prova elidida)

```lean
theorem corrected_rho_deriv (F : SectorFluid ι I H) (c : TGLCoupling)
    (t : ℝ) (ht : t∈I) :
    HasDerivAt (F.correctedTotalRho c)
      (-3*H t*(F.correctedTotalRho c t+F.correctedTotalPressure c t)) t := …
```

**theorem** `ChatgptAudit.FLRW.SectorFluid.corrected_pressure_differentiable` (proof elided · prova elidida)

```lean
theorem corrected_pressure_differentiable (F : SectorFluid ι I H)
    (c : TGLCoupling) (t : ℝ) (ht : t∈I) :
    DifferentiableAt ℝ (F.correctedTotalPressure c) t := …
```

**theorem** `ChatgptAudit.FLRW.SectorFluid.corrected_continuity` (proof elided · prova elidida)

```lean
theorem corrected_continuity (F : SectorFluid ι I H) (c : TGLCoupling)
    (t : ℝ) (ht : t∈I) :
    deriv (F.correctedTotalRho c) t+
      3*H t*(F.correctedTotalRho c t+F.correctedTotalPressure c t) = 0 := …
```

**theorem** `ChatgptAudit.FLRW.SectorFluid.effective_enthalpy` (proof elided · prova elidida)

> Total positivity and nonnegative enthalpy are the exact domain of this reading.

```lean
theorem effective_enthalpy (F : SectorFluid ι I H) (t : ℝ)
    (hr : 0 < F.totalRho t) (he : 0 ≤ F.enthalpy t) :
    F.totalRho t*|1+F.wEff t| = F.enthalpy t := …
```

**theorem** `ChatgptAudit.FLRW.SectorFluid.multiplicative_closure` (proof elided · prova elidida)

```lean
theorem multiplicative_closure (F : SectorFluid ι I H) (c : TGLCoupling)
    (t : ℝ) (hr : 0 < F.totalRho t) (he : 0 ≤ F.enthalpy t) :
    F.correctedTotalRho c t = F.totalRho t*(1+c.beta*|1+F.wEff t|) := …
```

**theorem** `ChatgptAudit.FLRW.SectorFluid.three_sector_closure` (proof elided · prova elidida)

> The original three-sector providers remain the algebraic source of this specialization.

```lean
theorem three_sector_closure (c : TGLCoupling) (rhoR rhoM rhoL : ℝ) :
    (rhoR+rhoM+rhoL)+c.beta*((rhoR+rhoR/3)+(rhoM+0)+(rhoL+(-rhoL))) =
      (1+4*c.beta/3)*rhoR+(1+c.beta)*rhoM+rhoL := …
```

### `TGLExt.SectorFriedmann` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SectorFriedmann.lean)

> # The conserved sector closure reaches the existing FLRW metric (Order 012, B3)
>
> The null balance is an input. Conservation is obtained from H_sector_nonexchange, and the
> Einstein/Friedmann provider of B2 is actually invoked. Its integration constant
> is retained. The zero-constant specialization has H_zero_cosmological on its face.

**theorem** `ChatgptAudit.FLRW.sector_covariant_conservation` (proof elided · prova elidida)

```lean
theorem sector_covariant_conservation (I : Set ℝ) (a : ℝ → ℝ)
    (F : SectorFluid ι I (flrwHubble a)) (c : TGLCoupling)
    (x : Coordinate4) (ht : x 0∈I) (hz : a (x 0) ≠ 0)
    (ha : DifferentiableAt ℝ a (x 0)) :
    tensorFieldDivergence (metricInverse (flrwMetric a))
      (leviCivitaField (flrwMetric a) (metricInverse (flrwMetric a)))
      (flrwStress a (F.correctedTotalRho c) (F.correctedTotalPressure c)) x = 0 := …
```

**theorem** `ChatgptAudit.FLRW.tgl_friedmann_from_sector_closure` (proof elided · prova elidida)

> G is an area calibration; beta is the single datum of B1.

```lean
theorem tgl_friedmann_from_sector_closure
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (I : Set ℝ) (a : ℝ → ℝ) (F : SectorFluid ι I (flrwHubble a))
    (c : TGLCoupling) (G : ℝ) (hG : 0 < G)
    (ha : ∀ x∈U, ContDiffAt ℝ ∞ a (x 0)) (hpos : ∀ x∈U, 0 < a (x 0))
    (hI : ∀ x∈U, x 0∈I)
    (hr : ∀ x∈U, 0 < F.totalRho (x 0))
    (he : ∀ x∈U, 0 ≤ F.enthalpy (x 0))
    (H_null : ∀ x∈U, ∀ v, tensorQuad (flrwMetric a x) v = 0 →
      tensorQuad (coordinateRicci (leviCivitaField (flrwMetric a) (metricInverse (flrwMetric a))) x-
        (2*Real.pi/(1/(4*G))) •
          flrwStress a (F.correctedTotalRho c) (F.correctedTotalPressure c) x) v = 0) :
    ∃ cosmological : ℝ, ∀ x∈U,
      (flrwHubble a (x 0))^2 = (8*Real.pi*G/3)*
        F.totalRho (x 0)*(1+c.beta*|1+F.wEff (x 0)|)-cosmological/3 ∧
      deriv (flrwHubble a) (x 0) = -4*Real.pi*G*
        (F.correctedTotalRho c (x 0)+F.correctedTotalPressure c (x 0)) ∧
      deriv (F.correctedTotalRho c) (x 0)+3*flrwHubble a (x 0)*
        (F.correctedTotalRho c (x 0)+F.correctedTotalPressure c (x 0)) = 0 := …
```

**theorem** `ChatgptAudit.FLRW.tgl_friedmann_zero_cosmological` (proof elided · prova elidida)

> Specialization at an explicitly zero integration constant, using the full
>     metric equation rather than assuming the desired scalar Friedmann law.

```lean
theorem tgl_friedmann_zero_cosmological
    (U : Set Coordinate4) (hU : IsOpen U) (I : Set ℝ) (a : ℝ → ℝ)
    (F : SectorFluid ι I (flrwHubble a)) (c : TGLCoupling) (G cosmological : ℝ)
    (hG : 0 < G) (ha : ∀ y∈U, ContDiffAt ℝ ∞ a (y 0))
    (hpos : ∀ y∈U, 0 < a (y 0)) (x : Coordinate4) (hx : x∈U)
    (hr : 0 < F.totalRho (x 0)) (he : 0 ≤ F.enthalpy (x 0))
    (H_zero_cosmological : cosmological = 0)
    (hE : geometricEinsteinTensor (flrwMetric a) (metricInverse (flrwMetric a))
      (leviCivitaField (flrwMetric a) (metricInverse (flrwMetric a))) x+
      cosmological • flrwMetric a x = (2*Real.pi/(1/(4*G))) •
        flrwStress a (F.correctedTotalRho c) (F.correctedTotalPressure c) x) :
    (flrwHubble a (x 0))^2 = (8*Real.pi*G/3)*
      F.totalRho (x 0)*(1+c.beta*|1+F.wEff (x 0)|) := …
```

### `TGLExt.SectorFriedmannAdditive` · v357 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SectorFriedmannAdditive.lean)

> # Additive sector Friedmann equation with the integration constant retained
>
> The existing metric and conservation providers are consumed. There is no
> assumption that total density is strictly positive or enthalpy nonnegative.
> Sector non-exchange remains part of SectorFluid; the null balance and Newton
> calibration remain inputs. This does not select the thermodynamic route.

**theorem** `ChatgptAudit.FLRW.tgl_friedmann_from_sector_closure_additive` (proof elided · prova elidida)

> The additive equation from the same null-balance provider as B3, with
>     a single existential integration constant over the connected chart.

```lean
theorem tgl_friedmann_from_sector_closure_additive
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (I : Set ℝ) (a : ℝ → ℝ) (F : SectorFluid ι I (flrwHubble a))
    (c : TGLCoupling) (G : ℝ) (hG : 0 < G)
    (ha : ∀ x∈U, ContDiffAt ℝ ∞ a (x 0)) (hpos : ∀ x∈U, 0 < a (x 0))
    (hI : ∀ x∈U, x 0∈I)
    (H_null : ∀ x∈U, ∀ v, tensorQuad (flrwMetric a x) v = 0 →
      tensorQuad (coordinateRicci (leviCivitaField (flrwMetric a) (metricInverse (flrwMetric a))) x-
        (2*Real.pi/(1/(4*G))) •
          flrwStress a (F.correctedTotalRho c) (F.correctedTotalPressure c) x) v = 0) :
    ∃ cosmological : ℝ, ∀ x∈U,
      (flrwHubble a (x 0))^2 = (8*Real.pi*G/3)*
        (∑ i, F.correctedRho c i (x 0))-cosmological/3 := …
```

### `TGLExt.SectorRouteComparison` · v357 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SectorRouteComparison.lean)

> # Total-factor versus sector closure (Order 012, B4)
>
> The nonnegative difference is an enthalpy difference. The difference of Hdot
> has the additional negative factor -4*pi*G. Equality is determined by the
> support of density, including vacuum sectors. No cosmological route is chosen.

**def** `ChatgptAudit.FLRW.SectorFluid.secondMoment`

```lean
def secondMoment (F : SectorFluid ι I H) (t : ℝ) : ℝ :=
  ∑ i, (1+F.w i)^2*F.rho i t
```

**def** `ChatgptAudit.FLRW.SectorFluid.sectorVariance`

```lean
def sectorVariance (F : SectorFluid ι I H) (t : ℝ) : ℝ :=
  F.secondMoment t-(F.enthalpy t)^2/F.totalRho t
```

**def** `ChatgptAudit.FLRW.SectorFluid.fluxFactor`

```lean
def fluxFactor (F : SectorFluid ι I H) (c : TGLCoupling) (t : ℝ) : ℝ :=
  1+c.beta*F.secondMoment t/F.enthalpy t
```

**theorem** `ChatgptAudit.FLRW.SectorFluid.corrected_enthalpy` (proof elided · prova elidida)

```lean
theorem corrected_enthalpy (F : SectorFluid ι I H) (c : TGLCoupling) (t : ℝ) :
    F.correctedTotalRho c t+F.correctedTotalPressure c t =
      F.enthalpy t+c.beta*F.secondMoment t := …
```

**theorem** `ChatgptAudit.FLRW.SectorFluid.centered_variance` (proof elided · prova elidida)

```lean
theorem centered_variance (F : SectorFluid ι I H) (t : ℝ) (hr : F.totalRho t ≠ 0) :
    F.sectorVariance t = ∑ i, F.rho i t*((1+F.w i)-F.enthalpy t/F.totalRho t)^2 := …
```

**theorem** `ChatgptAudit.FLRW.SectorFluid.sector_variance_nonneg` (proof elided · prova elidida)

```lean
theorem sector_variance_nonneg (F : SectorFluid ι I H) (t : ℝ) (ht : t∈I)
    (hr : F.totalRho t ≠ 0) : 0 ≤ F.sectorVariance t := …
```

**theorem** `ChatgptAudit.FLRW.SectorFluid.sector_variance_zero_iff` (proof elided · prova elidida)

> Equality uses the density support; zero enthalpy does not remove a vacuum density.

```lean
theorem sector_variance_zero_iff (F : SectorFluid ι I H) (t : ℝ) (ht : t∈I)
    (hr : F.totalRho t ≠ 0) :
    F.sectorVariance t = 0 ↔ ∃ commonW : ℝ, ∀ i, 0 < F.rho i t → F.w i = commonW := …
```

**theorem** `ChatgptAudit.FLRW.the_two_routes_differ` (proof elided · prova elidida)

> The sign here belongs to the source; Hdot has a negative gravitational prefactor.

```lean
theorem the_two_routes_differ (F : SectorFluid ι I H) (c : TGLCoupling)
    (t : ℝ) (ht : t∈I) (hr : 0 < F.totalRho t) (he : 0 ≤ F.enthalpy t) :
    (F.correctedTotalRho c t+F.correctedTotalPressure c t)-
      entropyFactor c (F.wEff t)*F.enthalpy t = c.beta*F.sectorVariance t ∧
    0 ≤ c.beta*F.sectorVariance t := …
```

**theorem** `ChatgptAudit.FLRW.the_two_routes_equal_iff` (proof elided · prova elidida)

```lean
theorem the_two_routes_equal_iff (F : SectorFluid ι I H) (c : TGLCoupling)
    (t : ℝ) (ht : t∈I) (hr : 0 < F.totalRho t) (he : 0 ≤ F.enthalpy t) :
    F.correctedTotalRho c t+F.correctedTotalPressure c t =
      entropyFactor c (F.wEff t)*F.enthalpy t ↔
      ∃ commonW : ℝ, ∀ i, 0 < F.rho i t → F.w i = commonW := …
```

**theorem** `ChatgptAudit.FLRW.the_two_hubble_rates_differ` (proof elided · prova elidida)

```lean
theorem the_two_hubble_rates_differ (F : SectorFluid ι I H) (c : TGLCoupling)
    (t G : ℝ) (ht : t∈I) (hr : 0 < F.totalRho t) (he : 0 ≤ F.enthalpy t) :
    (-4*Real.pi*G*(F.correctedTotalRho c t+F.correctedTotalPressure c t))-
      (-4*Real.pi*G*entropyFactor c (F.wEff t)*F.enthalpy t) =
      -4*Real.pi*G*c.beta*F.sectorVariance t := …
```

**theorem** `ChatgptAudit.FLRW.the_entropy_factor_that_reproduces_the_sector_closure` (proof elided · prova elidida)

```lean
theorem the_entropy_factor_that_reproduces_the_sector_closure
    (F : SectorFluid ι I H) (c : TGLCoupling) (t : ℝ)
    (he : F.enthalpy t ≠ 0) (factor : ℝ) :
    factor*F.enthalpy t = F.correctedTotalRho c t+F.correctedTotalPressure c t ↔
      factor = F.fluxFactor c t := …
```

**theorem** `ChatgptAudit.FLRW.sector_clausius_matches_closed_rate` (proof elided · prova elidida)

> The factor identity is consumed by the actual Clausius-to-Hdot theorem.

```lean
theorem sector_clausius_matches_closed_rate (F : SectorFluid ι I H)
    (c : TGLCoupling) (t G : ℝ) (he : F.enthalpy t ≠ 0)
    (D : HubbleHorizonInput H t G (F.fluxFactor c t) (F.enthalpy t)) :
    deriv H t = -4*Real.pi*G*
      (F.correctedTotalRho c t+F.correctedTotalPressure c t) := …
```

**theorem** `ChatgptAudit.FLRW.common_w_flux_factor` (proof elided · prova elidida)

```lean
theorem common_w_flux_factor (F : SectorFluid ι I H) (c : TGLCoupling) (t w : ℝ)
    (ht : t∈I) (he : F.enthalpy t ≠ 0)
    (hw : ∀ i, 0 < F.rho i t → F.w i = w) (hn : 0 ≤ 1+w) :
    F.fluxFactor c t = entropyFactor c w := …
```

**theorem** `ChatgptAudit.FLRW.zero_flux_has_no_unique_factor` (proof elided · prova elidida)

> At zero total enthalpy, matching cannot uniquely select a scalar factor.

```lean
theorem zero_flux_has_no_unique_factor (F : SectorFluid ι I H) (c : TGLCoupling)
    (t : ℝ) (he : F.enthalpy t = 0) :
    ¬ ∃! factor : ℝ, factor*F.enthalpy t =
      F.correctedTotalRho c t+F.correctedTotalPressure c t := …
```

**theorem** `ChatgptAudit.FLRW.matter_vacuum_variance` (proof elided · prova elidida)

> Positive matter and vacuum have a positive variance despite only matter carrying flux.
>     This refutes replacing density support by nonzero-enthalpy support.

```lean
theorem matter_vacuum_variance (rhoM rhoL : ℝ) (hm : 0 < rhoM) (hl : 0 < rhoL) :
    rhoM-rhoM^2/(rhoM+rhoL) = rhoM*rhoL/(rhoM+rhoL) ∧
    0 < rhoM-rhoM^2/(rhoM+rhoL) := …
```

**theorem** `ChatgptAudit.FLRW.nonzero_flux_support_does_not_characterize_equality` (proof elided · prova elidida)

> An actual finite family satisfies the proposed nonzero-flux support condition
>     while its density-weighted variance is strictly positive.

```lean
theorem nonzero_flux_support_does_not_characterize_equality
    (rhoM rhoL : ℝ) (hm : 0 < rhoM) (hl : 0 < rhoL) :
    ∃ rho w : Fin 2 → ℝ,
      (∀ i, 0 < rho i) ∧
      (∀ i j, (1+w i)*rho i ≠ 0 → (1+w j)*rho j ≠ 0 → w i = w j) ∧
      0 < (∑ i, (1+w i)^2*rho i)-(∑ i, (1+w i)*rho i)^2/(∑ i, rho i) := …
```

### `TGLExt.TheAngleReachesTheMetric` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheAngleReachesTheMetric.lean)

> # The angular reading of the existing metric equations (Order 012, B5)
>
> These are rewrites only. No angle is inserted in a cosmological runtime.
> The null balance, horizon prescriptions, H_sector_nonexchange / H_singlefluid_continuity and integration constant retain
> their types and status. The angle reads the same beta of B1.

**theorem** `ChatgptAudit.FLRW.coupling_eq_sin_sq` (proof elided · prova elidida)

```lean
theorem coupling_eq_sin_sq (c : TGLCoupling) :
    c.beta = Real.sin (thetaMiguel c.beta)^2 := …
```

**theorem** `ChatgptAudit.FLRW.the_angle_reaches_the_metric` (proof elided · prova elidida)

```lean
theorem the_angle_reaches_the_metric (c : TGLCoupling) (w : ℝ) :
    entropyFactor c w = 1+Real.sin (thetaMiguel c.beta)^2*|1+w| := …
```

**theorem** `ChatgptAudit.FLRW.the_passage` (proof elided · prova elidida)

```lean
theorem the_passage (H : ℝ → ℝ) (t G w enthalpy : ℝ) (c : TGLCoupling)
    (D : HubbleHorizonInput H t G (entropyFactor c w) enthalpy) :
    deriv H t = -4*Real.pi*G*(1+Real.sin (thetaMiguel c.beta)^2*|1+w|)*enthalpy := …
```

**theorem** `ChatgptAudit.FLRW.the_angle_reads_sector_first` (proof elided · prova elidida)

```lean
theorem the_angle_reads_sector_first {ι : Type*} [Fintype ι]
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (I : Set ℝ) (a : ℝ → ℝ) (F : SectorFluid ι I (flrwHubble a))
    (c : TGLCoupling) (G : ℝ) (hG : 0 < G)
    (ha : ∀ x∈U, ContDiffAt ℝ ∞ a (x 0)) (hpos : ∀ x∈U, 0 < a (x 0))
    (hI : ∀ x∈U, x 0∈I) (hr : ∀ x∈U, 0 < F.totalRho (x 0))
    (he : ∀ x∈U, 0 ≤ F.enthalpy (x 0))
    (H_null : ∀ x∈U, ∀ v, tensorQuad (flrwMetric a x) v = 0 →
      tensorQuad (coordinateRicci (leviCivitaField (flrwMetric a) (metricInverse (flrwMetric a))) x-
        (2*Real.pi/(1/(4*G))) •
          flrwStress a (F.correctedTotalRho c) (F.correctedTotalPressure c) x) v = 0) :
    ∃ cosmological : ℝ, ∀ x∈U,
      (flrwHubble a (x 0))^2 = (8*Real.pi*G/3)*F.totalRho (x 0)*
        (1+Real.sin (thetaMiguel c.beta)^2*|1+F.wEff (x 0)|)-cosmological/3 := …
```

### `TGLExt.TheSameBetaReadsFourFaces` · v357 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheSameBetaReadsFourFaces.lean)

> # The fourth reading: a named field equation (Order 012, B1 prime)
>
> The operators and curvature are imported data on a space of sections.
> EOM is an explicit input, not a consequence of the three algebraic readings.
> The linear operator called boxOperator is not constructed from a metric here.
> K_boundary is not identified with towerFlow or a Stone/Tomita generator.
> Xi has its own field and is not defined from, or identified with, beta.
> Consumer proposed: ext_pb_same_beta_four_faces_kernel_proved.

**structure** `TGLExt.ActionCouplingData`

> Real-linear operators on complex-valued sections, with independent curvature
>     coefficient. Linearity is a declared scope restriction, not physical evidence.

```lean
structure ActionCouplingData (X : Type*) where
  boxOperator : (X → ℂ) →ₗ[ℝ] (X → ℂ)
  mass : ℝ
  xi : ℝ
  scalarCurvature : X → ℝ
  K_boundary : (X → ℂ) →ₗ[ℝ] (X → ℂ)
```

**def** `TGLExt.ActionCouplingData.curvatureTerm`

```lean
def curvatureTerm (D : ActionCouplingData X) (psi : X → ℂ) : X → ℂ :=
  fun x => D.scalarCurvature x • psi x
```

**def** `TGLExt.ActionCouplingData.fieldOperator`

```lean
def fieldOperator (D : ActionCouplingData X) (psi : X → ℂ) : X → ℂ :=
  D.boxOperator psi - D.mass ^ 2 • psi - D.xi • D.curvatureTerm psi
```

**def** `TGLExt.ActionCouplingData.modularSource`

```lean
def modularSource (D : ActionCouplingData X) (c : TGLCoupling)
    (psi : X → ℂ) : X → ℂ := c.beta • D.K_boundary psi
```

**def** `TGLExt.ActionCouplingData.EOM`

> INPUT: the field equation; the data structure alone does not supply it.

```lean
def EOM (D : ActionCouplingData X) (c : TGLCoupling) (psi : X → ℂ) : Prop :=
  D.fieldOperator psi = D.modularSource c psi
```

**theorem** `TGLExt.ActionCouplingData.eom_at` (proof elided · prova elidida)

> The same equation evaluated on a section at one point.

```lean
theorem eom_at (D : ActionCouplingData X) (c : TGLCoupling) (psi : X → ℂ)
    (hEOM : D.EOM c psi) (x : X) :
    D.boxOperator psi x - D.mass ^ 2 • psi x -
      (D.xi * D.scalarCurvature x) • psi x = c.beta • D.K_boundary psi x := …
```

**theorem** `TGLExt.ActionCouplingData.modular_source_ignores_xi` (proof elided · prova elidida)

> Xi does not change the modular source. Its separate role is in fieldOperator.

```lean
theorem modular_source_ignores_xi (D : ActionCouplingData X) (c : TGLCoupling)
    (psi : X → ℂ) (xi : ℝ) :
    ({ D with xi := xi } : ActionCouplingData X).modularSource c psi =
      D.modularSource c psi := …
```

**theorem** `TGLExt.ActionCouplingData.modular_coefficient_unique` (proof elided · prova elidida)

> Identifiability requires a nonzero source vector, not merely positive beta.

```lean
theorem modular_coefficient_unique (D : ActionCouplingData X) (c : TGLCoupling)
    (psi : X → ℂ) (hK : D.K_boundary psi ≠ 0) (b : ℝ)
    (h : b • D.K_boundary psi = D.modularSource c psi) : b = c.beta := …
```

**theorem** `TGLExt.ActionCouplingData.eom_rejects_changed_coefficient` (proof elided · prova elidida)

> A changed coefficient cannot satisfy the same EOM on a nonzero source.

```lean
theorem eom_rejects_changed_coefficient (D : ActionCouplingData X) (c : TGLCoupling)
    (psi : X → ℂ) (hEOM : D.EOM c psi) (hK : D.K_boundary psi ≠ 0)
    (b : ℝ) (hb : b ≠ c.beta) :
    D.fieldOperator psi ≠ b • D.K_boundary psi := …
```

**theorem** `TGLExt.ActionCouplingData.eom_rejects_changed_generator` (proof elided · prova elidida)

> A distinct imported generator value cannot be silently substituted.

```lean
theorem eom_rejects_changed_generator (D : ActionCouplingData X) (c : TGLCoupling)
    (psi : X → ℂ) (hEOM : D.EOM c psi)
    (K : (X → ℂ) →ₗ[ℝ] (X → ℂ)) (hK : K psi ≠ D.K_boundary psi) :
    D.fieldOperator psi ≠ c.beta • K psi := …
```

**theorem** `TGLExt.ActionCouplingData.eom_rejects_missing_curvature` (proof elided · prova elidida)

> Omitting the curvature coupling is wrong when its evaluated term is nonzero.

```lean
theorem eom_rejects_missing_curvature (D : ActionCouplingData X) (c : TGLCoupling)
    (psi : X → ℂ) (hEOM : D.EOM c psi)
    (hcurv : D.xi • D.curvatureTerm psi ≠ 0) :
    D.boxOperator psi - D.mass ^ 2 • psi ≠ D.modularSource c psi := …
```

**theorem** `TGLExt.ActionCouplingData.zero_source_hides_coefficient` (proof elided · prova elidida)

> The degenerate source cannot identify a coefficient.

```lean
theorem zero_source_hides_coefficient (D : ActionCouplingData X) (c : TGLCoupling)
    (psi : X → ℂ) (hK : D.K_boundary psi = 0) (b : ℝ) :
    b • D.K_boundary psi = D.modularSource c psi := …
```

**theorem** `TGLExt.the_same_beta_reads_four_faces` (proof elided · prova elidida)

> Exact extension of B1: its full conjunction is supplied by the existing
>     theorem, and the named EOM input exposes the fourth occurrence of c.beta.

```lean
theorem the_same_beta_reads_four_faces {X : Type*}
    (c : TGLCoupling) (D : ActionCouplingData X) (psi : X → ℂ)
    (hEOM : D.EOM c psi) (ρr ρm ρΛ : ℝ) :
    (Complex.normSq ((Smat (thetaMiguel c.beta)).mulVec e1 1) = c.beta
    ∧ (0 < c.alpha ∧ c.alpha < 1
      ∧ c.beta = c.alpha * Real.exp (1 / 2)
      ∧ c.beta = c.alpha * Real.sqrt (Real.exp 1))
    ∧ (c.beta * ((ρr + ρr / 3) + (ρm + 0) + (ρΛ + (-ρΛ)))
        = c.beta * ((4 / 3) * ρr + ρm))
    ∧ ((ρr + ρm + ρΛ) + c.beta * ((4 / 3) * ρr + ρm)
        = (1 + 4 * c.beta / 3) * ρr + (1 + c.beta) * ρm + ρΛ)
    ∧ (∀ t g : ℝ, 0 < t → 0 < g → Real.exp (-(t * c.beta * g)) < 1)
    ∧ (∀ b : ℝ, (∀ t : ℝ, Real.exp (-(t * b)) = Real.exp (-(t * c.beta)))
        → b = c.beta))
    ∧ (D.boxOperator psi - D.mass ^ 2 • psi -
        D.xi • (fun x => D.scalarCurvature x • psi x) =
        c.beta • D.K_boundary psi) := …
```

### `TGLExt.TheSameBetaReadsThreeFaces` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheSameBetaReadsThreeFaces.lean)

> # One coupling in the angular, cost and background readings (Order 012, B1)
>
> The sole scalar datum is beta in (0,1). Alpha is its cost-normalized reading,
> not another input or a numerically derived fine-structure constant. The result
> specializes existing theorems. It is not yet a Friedmann equation or a physical
> selection claim. Consumer: ext_same_beta_reads_three_faces_kernel_proved;
> the background hypothesis of D1 is reached only after B2--B5.

**structure** `TGLExt.TGLCoupling`

> A single coupling datum, with the domain required by all three readings.

```lean
structure TGLCoupling where
  beta : ℝ
  beta_pos : 0 < beta
  beta_lt_one : beta < 1
```

**def** `TGLExt.TGLCoupling.alpha`

> The cost-normalized reading; no independent alpha parameter is introduced.

```lean
def alpha (c : TGLCoupling) : ℝ := c.beta / Real.exp (1 / 2)
```

**theorem** `TGLExt.TGLCoupling.alpha_pos` (proof elided · prova elidida)

```lean
theorem alpha_pos (c : TGLCoupling) : 0 < c.alpha := …
```

**theorem** `TGLExt.TGLCoupling.alpha_lt_one` (proof elided · prova elidida)

```lean
theorem alpha_lt_one (c : TGLCoupling) : c.alpha < 1 := …
```

**theorem** `TGLExt.TGLCoupling.beta_eq_alpha_exp` (proof elided · prova elidida)

```lean
theorem beta_eq_alpha_exp (c : TGLCoupling) :
    c.beta = c.alpha * Real.exp (1 / 2) := …
```

**theorem** `TGLExt.TGLCoupling.beta_eq_alpha_radical` (proof elided · prova elidida)

```lean
theorem beta_eq_alpha_radical (c : TGLCoupling) :
    c.beta = c.alpha * Real.sqrt (Real.exp 1) := …
```

**theorem** `TGLExt.TGLCoupling.reflection_weight` (proof elided · prova elidida)

> The existing reflected amplitude, squared, reads precisely the same beta.

```lean
theorem reflection_weight (c : TGLCoupling) :
    Complex.normSq ((Smat (thetaMiguel c.beta)).mulVec e1 1) = c.beta := …
```

**theorem** `TGLExt.TGLCoupling.reflection_cost` (proof elided · prova elidida)

> The same cost variable appears in the reflected weight without a new axiom.

```lean
theorem reflection_cost (c : TGLCoupling) :
    Complex.normSq ((Smat (thetaMiguel c.beta)).mulVec e1 1) =
      c.alpha * Real.sqrt (Real.exp 1) := …
```

**theorem** `TGLExt.TGLCoupling.reflection_rejects_bare_alpha` (proof elided · prova elidida)

> Negative control: dropping the geometric cost changes the reflected weight.

```lean
theorem reflection_rejects_bare_alpha (c : TGLCoupling) :
    Complex.normSq ((Smat (thetaMiguel c.beta)).mulVec e1 1) ≠ c.alpha := …
```

**theorem** `TGLExt.the_same_beta_reads_three_faces` (proof elided · prova elidida)

> All clauses use the same projection c.beta. The background clauses are
>     algebraic identities, not an imported or assumed Friedmann equation.

```lean
theorem the_same_beta_reads_three_faces (c : TGLCoupling) (ρr ρm ρΛ : ℝ) :
    Complex.normSq ((Smat (thetaMiguel c.beta)).mulVec e1 1) = c.beta
    ∧ (0 < c.alpha ∧ c.alpha < 1
      ∧ c.beta = c.alpha * Real.exp (1 / 2)
      ∧ c.beta = c.alpha * Real.sqrt (Real.exp 1))
    ∧ (c.beta * ((ρr + ρr / 3) + (ρm + 0) + (ρΛ + (-ρΛ)))
        = c.beta * ((4 / 3) * ρr + ρm))
    ∧ ((ρr + ρm + ρΛ) + c.beta * ((4 / 3) * ρr + ρm)
        = (1 + 4 * c.beta / 3) * ρr + (1 + c.beta) * ρm + ρΛ)
    ∧ (∀ t g : ℝ, 0 < t → 0 < g → Real.exp (-(t * c.beta * g)) < 1)
    ∧ (∀ b : ℝ, (∀ t : ℝ, Real.exp (-(t * b)) = Real.exp (-(t * c.beta)))
        → b = c.beta) := …
```

### `TGLExt.ThermodynamicFriedmann` · v357 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ThermodynamicFriedmann.lean)

> # Explicit horizon inputs and the thermodynamic route (Order 012, B4)
>
> Natural units are used. Cai--Kim (2005), eqs. 2.3, 2.12--2.16, supplies the
> apparent-radius and heat-flux prescription; H*r_A is part of that flux.
> The modified differential entropy law is an explicit input. It is not inferred
> from a time-varying quotient A/(4G Phi). These data do not discharge local H3
> or construct a global horizon. Consumers: B4 route comparison and B5 rewrite.

**def** `ChatgptAudit.FLRW.hubbleArea`

```lean
def hubbleArea (H : ℝ → ℝ) (t : ℝ) : ℝ := 4*Real.pi/(H t)^2
```

**def** `ChatgptAudit.FLRW.entropyFactor`

```lean
def entropyFactor (c : TGLCoupling) (w : ℝ) : ℝ := 1+c.beta*|1+w|
```

**theorem** `ChatgptAudit.FLRW.entropy_factor_pos` (proof elided · prova elidida)

```lean
theorem entropy_factor_pos (c : TGLCoupling) (w : ℝ) : 0 < entropyFactor c w := …
```

**theorem** `ChatgptAudit.FLRW.hubble_area_derivative` (proof elided · prova elidida)

```lean
theorem hubble_area_derivative (H : ℝ → ℝ) (t : ℝ)
    (hh : DifferentiableAt ℝ H t) (hz : H t ≠ 0) :
    HasDerivAt (hubbleArea H) (-8*Real.pi*deriv H t/(H t)^3) t := …
```

**structure** `ChatgptAudit.FLRW.HubbleHorizonInput`

> Imported physical prescriptions, with the modified differential law named.
>     The definitions of A, T and r_A are displayed directly in the fields.

```lean
structure HubbleHorizonInput (H : ℝ → ℝ) (t G Phi enthalpy : ℝ) where
  H_pos : 0 < H t
  G_pos : 0 < G
  Phi_pos : 0 < Phi
  H_diff : DifferentiableAt ℝ H t
  entropyRate : ℝ
  heatRate : ℝ
  differential_entropy : entropyRate = deriv (hubbleArea H) t/(4*G*Phi)
  enthalpy_flux : heatRate = hubbleArea H t*enthalpy*H t*(H t)⁻¹
  clausius : heatRate = (H t/(2*Real.pi))*entropyRate
```

**theorem** `ChatgptAudit.FLRW.modified_clausius_coefficient` (proof elided · prova elidida)

> The old coefficient provider is consumed with the modified area differential.

```lean
theorem modified_clausius_coefficient (H dA G Phi : ℝ) (hg : G ≠ 0) :
    (H/(2*Real.pi))*(dA/(4*G*Phi)) = H*(dA/Phi)/(8*Real.pi*G) := …
```

**theorem** `ChatgptAudit.FLRW.tgl_second_friedmann_from_clausius` (proof elided · prova elidida)

```lean
theorem tgl_second_friedmann_from_clausius (H : ℝ → ℝ) (t G Phi enthalpy : ℝ)
    (D : HubbleHorizonInput H t G Phi enthalpy) :
    deriv H t = -4*Real.pi*G*Phi*enthalpy := …
```

**theorem** `ChatgptAudit.FLRW.radius_free_flux_consequence` (proof elided · prova elidida)

> The literal radius-free flux in the errata has an extra H in its consequence.

```lean
theorem radius_free_flux_consequence (H Hdot G Phi enthalpy : ℝ)
    (hh : H ≠ 0) (hg : G ≠ 0) (hp : Phi ≠ 0)
    (h : (4*Real.pi/H^2)*enthalpy*H =
      (H/(2*Real.pi))*((-8*Real.pi*Hdot/H^3)/(4*G*Phi))) :
    Hdot = -4*Real.pi*G*Phi*H*enthalpy := …
```

**theorem** `ChatgptAudit.FLRW.variable_entropy_derivative` (proof elided · prova elidida)

> When Phi varies, the quotient entropy has a second derivative term.

```lean
theorem variable_entropy_derivative (A Phi : ℝ → ℝ) (t G : ℝ)
    (ha : DifferentiableAt ℝ A t) (hp : DifferentiableAt ℝ Phi t)
    (hg : G ≠ 0) (hz : Phi t ≠ 0) :
    HasDerivAt (fun u => A u/(4*G*Phi u))
      (deriv A t/(4*G*Phi t)-A t*deriv Phi t/(4*G*(Phi t)^2)) t := …
```

**theorem** `ChatgptAudit.FLRW.tgl_first_friedmann_from_primitive` (proof elided · prova elidida)

> General integration by a specified primitive of Phi*rho'.

```lean
theorem tgl_first_friedmann_from_primitive (I : Set ℝ) (hI : IsOpen I)
    (hconn : IsPreconnected I) (H rho pressure Phi primitive : ℝ → ℝ) (G : ℝ)
    (hh : ∀ t∈I, DifferentiableAt ℝ H t)
    (hprimitive : ∀ t∈I, HasDerivAt primitive (Phi t*deriv rho t) t)
    (hsecond : ∀ t∈I, deriv H t = -4*Real.pi*G*Phi t*(rho t+pressure t))
    (hcontinuity : ∀ t∈I, deriv rho t = -3*H t*(rho t+pressure t)) :
    ∃ C : ℝ, ∀ t∈I, (H t)^2 = (8*Real.pi*G/3)*primitive t+C := …
```

**theorem** `ChatgptAudit.FLRW.tgl_first_friedmann_constant_w` (proof elided · prova elidida)

```lean
theorem tgl_first_friedmann_constant_w (I : Set ℝ) (hI : IsOpen I)
    (hconn : IsPreconnected I) (H rho : ℝ → ℝ) (c : TGLCoupling) (G w : ℝ)
    (hr : ∀ t∈I, DifferentiableAt ℝ rho t)
    (D : ∀ t∈I, HubbleHorizonInput H t G (entropyFactor c w) (rho t+w*rho t))
    (H_singlefluid_continuity : ∀ t∈I, deriv rho t = -3*H t*(rho t+w*rho t)) :
    ∃ C : ℝ, ∀ t∈I,
      (H t)^2 = (8*Real.pi*G/3)*entropyFactor c w*rho t+C := …
```

**theorem** `ChatgptAudit.FLRW.variable_factor_first_equation_defect` (proof elided · prova elidida)

> This is the term lost by replacing the primitive with Phi(t)*rho(t).

```lean
theorem variable_factor_first_equation_defect (H rho Phi : ℝ → ℝ)
    (t G pressure : ℝ) (hh : DifferentiableAt ℝ H t)
    (hr : DifferentiableAt ℝ rho t) (hp : DifferentiableAt ℝ Phi t)
    (hsecond : deriv H t = -4*Real.pi*G*Phi t*(rho t+pressure))
    (hcontinuity : deriv rho t = -3*H t*(rho t+pressure)) :
    HasDerivAt (fun u => (H u)^2-(8*Real.pi*G/3)*Phi u*rho u)
      (-(8*Real.pi*G/3)*deriv Phi t*rho t) t := …
```

### `TGLExt.V350AntilinearAdjointGraph` · v357 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350AntilinearAdjointGraph.lean)

**def** `TGLV350.Regular.antilinearAdjointRelation`

> All pairs satisfying the complex antilinear adjoint identity.

```lean
def antilinearAdjointRelation : Set (H × H) :=
  {p | ∀ x : D, inner ℂ (S x) p.1 = inner ℂ p.2 (x : H)}
```

**def** `TGLV350.Regular.maximalAntilinearAdjointDomain`

> The maximal representable domain, without a boundedness assumption on S.

```lean
def maximalAntilinearAdjointDomain : Submodule ℂ H where
  carrier := {y | ∃ z, (y,z) ∈ antilinearAdjointRelation D S}
  zero_mem' := ⟨0,by intro x; simp⟩
  add_mem' := by
    rintro y w ⟨z,hz⟩ ⟨v,hv⟩
    refine ⟨z+v,?_⟩
    intro x
    simpa only [inner_add_right,inner_add_left] using congrArg₂ (·+·) (hz x) (hv x)
  smul_mem' := by
    rintro c y ⟨z,hz⟩
    refine ⟨(starRingEnd ℂ c) • z,?_⟩
    intro x
    simpa only [inner_smul_right,inner_smul_left,starRingEnd_apply,star_star] using
      congrArg (fun a : ℂ => c*a) (hz x)
```

**def** `TGLV350.Regular.maximalAntilinearAdjointValue`

```lean
def maximalAntilinearAdjointValue (y : maximalAntilinearAdjointDomain D S) : H :=
  Classical.choose y.property
```

**theorem** `TGLV350.Regular.maximalAntilinearAdjointValue_pairing` (proof elided · prova elidida)

```lean
theorem maximalAntilinearAdjointValue_pairing
    (y : maximalAntilinearAdjointDomain D S) (x : D) :
    inner ℂ (S x) (y : H) = inner ℂ (maximalAntilinearAdjointValue D S y) (x : H) := …
```

**theorem** `TGLV350.Regular.antilinearAdjointRelation_unique` (proof elided · prova elidida)

```lean
theorem antilinearAdjointRelation_unique {y z w : H}
    (hz : (y,z) ∈ antilinearAdjointRelation D S)
    (hw : (y,w) ∈ antilinearAdjointRelation D S) : z=w := …
```

**def** `TGLV350.Regular.maximalAntilinearAdjoint`

> A maximal partial antilinear adjoint, with density used for uniqueness.

```lean
def maximalAntilinearAdjoint : H →ₛₗ.[starRingEnd ℂ] H where
  domain := maximalAntilinearAdjointDomain D S
  toFun := {
    toFun := maximalAntilinearAdjointValue D S
    map_add' := by
      intro y z
      apply hD.eq_of_inner_left ℂ
      intro x hx
      rw [← maximalAntilinearAdjointValue_pairing D S (y+z) ⟨x,hx⟩]
      change inner ℂ (S ⟨x,hx⟩) ((y : H)+(z : H)) = _
      rw [inner_add_right,inner_add_left,
        maximalAntilinearAdjointValue_pairing D S y ⟨x,hx⟩,
        maximalAntilinearAdjointValue_pairing D S z ⟨x,hx⟩]
    map_smul' := by
      intro c y
      apply hD.eq_of_inner_left ℂ
      intro x hx
      rw [← maximalAntilinearAdjointValue_pairing D S (c • y) ⟨x,hx⟩]
      change inner ℂ (S ⟨x,hx⟩) (c • (y : H)) = _
      rw [inner_smul_right,inner_smul_left,
        maximalAntilinearAdjointValue_pairing D S y ⟨x,hx⟩]
      simp only [starRingEnd_apply,star_star]
  }
```

**theorem** `TGLV350.Regular.maximalAntilinearAdjoint_pairing` (proof elided · prova elidida)

```lean
theorem maximalAntilinearAdjoint_pairing
    (y : maximalAntilinearAdjointDomain D S) (x : D) :
    inner ℂ (S x) (y : H) = inner ℂ (maximalAntilinearAdjoint D S hD y) (x : H) := …
```

**theorem** `TGLV350.Regular.maximalAntilinearAdjoint_maximal` (proof elided · prova elidida)

```lean
theorem maximalAntilinearAdjoint_maximal {y z : H}
    (h : (y,z) ∈ antilinearAdjointRelation D S) :
    ∃ hy : y ∈ maximalAntilinearAdjointDomain D S,
      maximalAntilinearAdjoint D S hD ⟨y,hy⟩ = z := …
```

**theorem** `TGLV350.Regular.maximalAntilinearAdjoint_graph_eq` (proof elided · prova elidida)

```lean
theorem maximalAntilinearAdjoint_graph_eq :
    Set.range (fun y : maximalAntilinearAdjointDomain D S =>
      ((y : H),maximalAntilinearAdjoint D S hD y)) = antilinearAdjointRelation D S := …
```

**theorem** `TGLV350.Regular.antilinearAdjointRelation_isClosed` (proof elided · prova elidida)

```lean
theorem antilinearAdjointRelation_isClosed : IsClosed (antilinearAdjointRelation D S) := …
```

**theorem** `TGLV350.Regular.maximalAntilinearAdjoint_isClosed` (proof elided · prova elidida)

```lean
theorem maximalAntilinearAdjoint_isClosed :
    IsClosed (Set.range (fun y : maximalAntilinearAdjointDomain D S =>
      ((y : H),maximalAntilinearAdjoint D S hD y))) := …
```

### `TGLExt.V350AntilinearComposition` · v357 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350AntilinearComposition.lean)

**def** `TGLV350.Regular.antilinearPreimageDomain`

```lean
def antilinearPreimageDomain : Submodule ℂ H where
  carrier := {x | ∃ hx : x ∈ D, S ⟨x,hx⟩ ∈ E}
  zero_mem' := by
    refine ⟨D.zero_mem,?_⟩
    change S 0 ∈ E
    rw [map_zero]
    exact E.zero_mem
  add_mem' := by
    rintro x y ⟨hx,hSx⟩ ⟨hy,hSy⟩
    refine ⟨D.add_mem hx hy,?_⟩
    change S (⟨x,hx⟩+⟨y,hy⟩) ∈ E
    rw [map_add]
    exact E.add_mem hSx hSy
  smul_mem' := by
    rintro c x ⟨hx,hSx⟩
    refine ⟨D.smul_mem c hx,?_⟩
    change S (c • ⟨x,hx⟩) ∈ E
    rw [map_smulₛₗ]
    exact E.smul_mem _ hSx
```

**def** `TGLV350.Regular.antilinearPreimageInput`

```lean
def antilinearPreimageInput : antilinearPreimageDomain D E S →ₗ[ℂ] D :=
  Submodule.inclusion (fun _ hx => hx.choose)
```

**theorem** `TGLV350.Regular.antilinearPreimageInput_coe` (proof elided · prova elidida)

```lean
theorem antilinearPreimageInput_coe (x : antilinearPreimageDomain D E S) :
    (antilinearPreimageInput D E S x : H) = x := …
```

**theorem** `TGLV350.Regular.antilinearPreimageInput_mem` (proof elided · prova elidida)

```lean
theorem antilinearPreimageInput_mem (x : antilinearPreimageDomain D E S) :
    S (antilinearPreimageInput D E S x) ∈ E := …
```

**def** `TGLV350.Regular.antilinearPreimageMap`

```lean
def antilinearPreimageMap : antilinearPreimageDomain D E S →ₛₗ[starRingEnd ℂ] E :=
  (S.comp (antilinearPreimageInput D E S)).codRestrict E (antilinearPreimageInput_mem D E S)
```

**def** `TGLV350.Regular.antilinearComposite`

> Composition on the full preimage domain; both antilinearities cancel.

```lean
def antilinearComposite (A : E →ₛₗ[starRingEnd ℂ] H) : H →ₗ.[ℂ] H where
  domain := antilinearPreimageDomain D E S
  toFun := A.comp (antilinearPreimageMap D E S)
```

### `TGLExt.V350AntiunitaryPositiveConjugation` · v357 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350AntiunitaryPositiveConjugation.lean)

**def** `TGLV350.Regular.hilbertPositiveSqrt`

> Fix the canonical Hilbert-operator CFC instances before specializing H.

```lean
def hilbertPositiveSqrt (T : H →L[ℂ] H) : H →L[ℂ] H := CFC.sqrt T
```

**theorem** `TGLV350.Regular.hilbertComplement_nonneg` (proof elided · prova elidida)

```lean
theorem hilbertComplement_nonneg (T : H →L[ℂ] H) (h : T ≤ 1) : 0 ≤ 1-T := …
```

**def** `TGLV350.Regular.antiunitaryConjugate`

> Complex-linear conjugation by an antiunitary; U need not be involutive.

```lean
def antiunitaryConjugate (T : H →L[ℂ] H) : H →L[ℂ] H :=
  U.toLinearIsometry.toContinuousLinearMap.comp
    (T.comp U.symm.toLinearIsometry.toContinuousLinearMap)
```

**theorem** `TGLV350.Regular.antiunitaryConjugate_apply` (proof elided · prova elidida)

```lean
theorem antiunitaryConjugate_apply (T : H →L[ℂ] H) (x : H) :
    antiunitaryConjugate U T x=U (T (U.symm x)) := …
```

**theorem** `TGLV350.Regular.antiunitaryConjugate_mul` (proof elided · prova elidida)

```lean
theorem antiunitaryConjugate_mul (T V : H →L[ℂ] H) :
    antiunitaryConjugate U (T*V)=antiunitaryConjugate U T * antiunitaryConjugate U V := …
```

**theorem** `TGLV350.Regular.antiunitaryConjugate_nonneg` (proof elided · prova elidida)

```lean
theorem antiunitaryConjugate_nonneg (T : H →L[ℂ] H) (hT : 0 ≤ T) :
    0 ≤ antiunitaryConjugate U T := …
```

**theorem** `TGLV350.Regular.antiunitaryConjugate_sqrt` (proof elided · prova elidida)

```lean
theorem antiunitaryConjugate_sqrt (T : H →L[ℂ] H) (hT : 0 ≤ T) :
    CFC.sqrt (antiunitaryConjugate U T)=antiunitaryConjugate U (CFC.sqrt T) := …
```

### `TGLExt.V350BasePolarStrongLimit` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350BasePolarStrongLimit.lean)

**theorem** `TGLV350.Regular.antiunitaryConjugate_tendsto` (proof elided · prova elidida)

```lean
theorem antiunitaryConjugate_tendsto {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (U : H ≃ₛₗᵢ[starRingEnd ℂ] H)
    {ι : Type*} {l : Filter ι} (T : ι → H →L[ℂ] H) (A : H →L[ℂ] H)
    (hT : ∀ v, Tendsto (fun n => T n v) l (𝓝 (A v))) (v : H) :
    Tendsto (fun n => antiunitaryConjugate U (T n) v) l
      (𝓝 (antiunitaryConjugate U A v)) := …
```

**theorem** `TGLV350.Regular.commute_of_strong_tendsto` (proof elided · prova elidida)

> Only one operator varies; strong convergence suffices to preserve its
> commutation with a fixed bounded operator.

```lean
theorem commute_of_strong_tendsto {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    {ι : Type*} {l : Filter ι} [NeBot l] (T : ι → H →L[ℂ] H) (A B : H →L[ℂ] H)
    (hT : ∀ v, Tendsto (fun n => T n v) l (𝓝 (A v)))
    (hc : ∀ n, Commute (T n) B) : Commute A B := …
```

**theorem** `TGLV350.Regular.base_polar_commutes` (proof elided · prova elidida)

> Every element of the entire base von Neumann algebra is covered in the
> same GNS and with the actual J. This is not the whole crossed-product algebra.

```lean
theorem base_polar_commutes (P : SiteProfile)
    (A : (theFactorObject P).toStarSubalgebra) (B : (regularCoreAlgebra P).toStarSubalgebra) :
    Commute (antiunitaryConjugate (scalarTomitaPolarFactor P)
      (scalarGNSRepresentation P (regularCoreEmbedding P A))) (scalarGNSRepresentation P B) := …
```

### `TGLExt.V350BoundedBaseDualValues` · v357 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350BoundedBaseDualValues.lean)

**theorem** `TGLV350.Regular.exists_boundedDualValue_in_base` (proof elided · prova elidida)

> Bounded dual-integral values are actual positive elements of the original
> base, represented in the same regular core by fibre amplification.

```lean
theorem exists_boundedDualValue_in_base (P : SiteProfile)
    (A : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hm : A ∈ regularCoreAlgebra P) (hA : 0 ≤ A) (c : ℝ) (hc : 0 ≤ c)
    (hbound : ∀ v, dualQuadraticIntegral A v ≤ ENNReal.ofReal (c * ‖v‖ ^ 2)) :
    ∃ D : (theFactorObject P).toStarSubalgebra, 0 ≤ D ∧
      ∀ v, dualQuadraticIntegral A v = ENNReal.ofReal (inner ℂ v (fibre D.val v)).re := …
```

**theorem** `TGLV350.Regular.HasFiniteDualSquare.exists_base_value` (proof elided · prova elidida)

```lean
theorem HasFiniteDualSquare.exists_base_value (P : SiteProfile)
    (A : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (hm : A ∈ regularCoreAlgebra P) (hf : HasFiniteDualSquare A) :
    ∃ D : (theFactorObject P).toStarSubalgebra, 0 ≤ D ∧
      ∀ v, dualQuadraticIntegral (star A * A) v =
        ENNReal.ofReal (inner ℂ v (fibre D.val v)).re := …
```

**theorem** `TGLV350.Regular.boundedBaseDualValue_unique` (proof elided · prova elidida)

```lean
theorem boundedBaseDualValue_unique (P : SiteProfile)
    (A : RegularHilbert (TowerHilbert P) →L[ℂ] RegularHilbert (TowerHilbert P))
    (D E : (theFactorObject P).toStarSubalgebra) (hD : 0 ≤ D) (hE : 0 ≤ E)
    (hd : ∀ v, dualQuadraticIntegral A v = ENNReal.ofReal (inner ℂ v (fibre D.val v)).re)
    (he : ∀ v, dualQuadraticIntegral A v = ENNReal.ofReal (inner ℂ v (fibre E.val v)).re) : D = E := …
```

**theorem** `TGLV350.Regular.finiteBaseValues_strong_approximation` (proof elided · prova elidida)

> Strong density of square-finite inputs with bounded positive values in M.
> The general extended-positive/predual weight interface remains separate.

```lean
theorem finiteBaseValues_strong_approximation (P : SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) :
    (∀ h : ℝ, 0 < h → ∃ D : (theFactorObject P).toStarSubalgebra, 0 ≤ D ∧
      ∀ v, dualQuadraticIntegral
          (star (A.val * regularAverage P h) * (A.val * regularAverage P h)) v =
        ENNReal.ofReal (inner ℂ v (fibre D.val v)).re) ∧
    (∀ h : ℝ, A.val * regularAverage P h ∈ regularCoreAlgebra P) ∧
    (∀ v, Tendsto (fun h : ℝ => (A.val * regularAverage P h) v) (𝓝[>] 0) (𝓝 (A.val v))) := …
```

### `TGLExt.V350BoundedDualValues` · v357 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350BoundedDualValues.lean)

**theorem** `TGLV350.Regular.selfAdjoint_le_of_quadratic_le` (proof elided · prova elidida)

> Order between self-adjoint operators is determined by all quadratic readings.

```lean
theorem selfAdjoint_le_of_quadratic_le (A B : H →L[ℂ] H)
    (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B)
    (h : ∀ v, (inner ℂ v (A v)).re ≤ (inner ℂ v (B v)).re) : A ≤ B := …
```

**theorem** `TGLV350.Regular.selfAdjoint_eq_of_quadratic_eq` (proof elided · prova elidida)

```lean
theorem selfAdjoint_eq_of_quadratic_eq (A B : H →L[ℂ] H)
    (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B)
    (h : ∀ v, (inner ℂ v (A v)).re = (inner ℂ v (B v)).re) : A = B := …
```

**theorem** `TGLV350.Regular.positive_le_scalar_of_quadratic_bound` (proof elided · prova elidida)

```lean
theorem positive_le_scalar_of_quadratic_bound (A : H →L[ℂ] H) (hA : 0 ≤ A)
    (C : ℝ) (h : ∀ v, (inner ℂ v (A v)).re ≤ C * ‖v‖ ^ 2) :
    A ≤ C • (1 : H →L[ℂ] H) := …
```

**theorem** `TGLV350.Regular.normalizedDualCut_le_of_uniform_bound` (proof elided · prova elidida)

```lean
theorem normalizedDualCut_le_of_uniform_bound
    (A : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (C : ℝ) (hC : 0 ≤ C)
    (hbound : ∀ v, dualQuadraticIntegral A v ≤ ENNReal.ofReal (C * ‖v‖ ^ 2))
    (n : ℕ) : normalizedDualCut (n : ℝ) A ≤ C • 1 := …
```

**theorem** `TGLV350.Regular.exists_boundedDualCutLimit` (proof elided · prova elidida)

```lean
theorem exists_boundedDualCutLimit (P : TGLExt.SiteProfile)
    (A : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ] RegularHilbert (TGLExt.TowerHilbert P))
    (hm : A ∈ regularCoreAlgebra P) (hA : 0 ≤ A) (C : ℝ) (hC : 0 ≤ C)
    (hbound : ∀ v, dualQuadraticIntegral A v ≤ ENNReal.ofReal (C * ‖v‖ ^ 2)) :
    ∃ B : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ] RegularHilbert (TGLExt.TowerHilbert P),
      B ∈ regularCoreAlgebra P ∧ 0 ≤ B ∧ B ≤ C • 1 ∧
      (∀ v, Tendsto (fun n : ℕ => normalizedDualCut (n : ℝ) A v) atTop (𝓝 (B v))) ∧
      IsLUB (Set.range (fun n : ℕ => normalizedDualCut (n : ℝ) A)) B := …
```

**theorem** `TGLV350.Regular.quadratic_le_of_operator_le` (proof elided · prova elidida)

```lean
theorem quadratic_le_of_operator_le (A B : H →L[ℂ] H) (h : A ≤ B) (v : H) :
    (inner ℂ v (A v)).re ≤ (inner ℂ v (B v)).re := …
```

**theorem** `TGLV350.Regular.dualQuadraticIntegral_eq_boundedCutLimit` (proof elided · prova elidida)

> The actual dual integral is represented by the bounded cut limit.
> No conversion of an infinite extended value to a real number is used.

```lean
theorem dualQuadraticIntegral_eq_boundedCutLimit
    (A B : RegularHilbert H →L[ℂ] RegularHilbert H) (hA : 0 ≤ A)
    (ht : ∀ v, Tendsto (fun n : ℕ => normalizedDualCut (n : ℝ) A v) atTop (𝓝 (B v)))
    (hL : IsLUB (Set.range (fun n : ℕ => normalizedDualCut (n : ℝ) A)) B)
    (v : RegularHilbert H) :
    dualQuadraticIntegral A v = ENNReal.ofReal (inner ℂ v (B v)).re := …
```

**theorem** `TGLV350.Regular.boundedDualValue_unique` (proof elided · prova elidida)

```lean
theorem boundedDualValue_unique
    (A B D : RegularHilbert H →L[ℂ] RegularHilbert H) (hB : 0 ≤ B) (hD : 0 ≤ D)
    (hrepB : ∀ v, dualQuadraticIntegral A v = ENNReal.ofReal (inner ℂ v (B v)).re)
    (hrepD : ∀ v, dualQuadraticIntegral A v = ENNReal.ofReal (inner ℂ v (D v)).re) :
    B = D := …
```

**theorem** `TGLV350.Regular.boundedDualValue_dual_fixed` (proof elided · prova elidida)

> A bounded representative of the dual integral is fixed by the same dual action.

```lean
theorem boundedDualValue_dual_fixed
    (A B : RegularHilbert H →L[ℂ] RegularHilbert H) (hB : 0 ≤ B)
    (hrep : ∀ v, dualQuadraticIntegral A v = ENNReal.ofReal (inner ℂ v (B v)).re)
    (s : ℝ) : dualAmbient s B = B := …
```

**theorem** `TGLV350.Regular.exists_boundedDualValue_in_fixedCore` (proof elided · prova elidida)

> Every uniformly bounded positive dual form is represented by a unique positive
> bounded operator in F, the fixed algebra of this particular regular core.

```lean
theorem exists_boundedDualValue_in_fixedCore (P : TGLExt.SiteProfile)
    (A : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ] RegularHilbert (TGLExt.TowerHilbert P))
    (hm : A ∈ regularCoreAlgebra P) (hA : 0 ≤ A) (C : ℝ) (hC : 0 ≤ C)
    (hbound : ∀ v, dualQuadraticIntegral A v ≤ ENNReal.ofReal (C * ‖v‖ ^ 2)) :
    ∃ B : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ] RegularHilbert (TGLExt.TowerHilbert P),
      B ∈ dualFixedCore P ∧ 0 ≤ B ∧ B ≤ C • 1 ∧
      (∀ v, dualQuadraticIntegral A v = ENNReal.ofReal (inner ℂ v (B v)).re) := …
```

### `TGLExt.V350BoundedFiniteSquares` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350BoundedFiniteSquares.lean)

**theorem** `TGLV350.Regular.HasFiniteDualSquare.exists_bounded_value` (proof elided · prova elidida)

> A finite square in the already constructed ideal has an actual bounded
> positive value in the same fixed algebra, not only a finite quadratic reading.

```lean
theorem HasFiniteDualSquare.exists_bounded_value (P : TGLExt.SiteProfile)
    (A : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ] RegularHilbert (TGLExt.TowerHilbert P))
    (hm : A ∈ regularCoreAlgebra P) (hfinite : HasFiniteDualSquare A) :
    ∃ B : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ] RegularHilbert (TGLExt.TowerHilbert P),
      B ∈ dualFixedCore P ∧ 0 ≤ B ∧
      (∀ v, dualQuadraticIntegral (star A * A) v = ENNReal.ofReal (inner ℂ v (B v)).re) := …
```

**theorem** `TGLV350.Regular.regularAverage_bounded_value` (proof elided · prova elidida)

> Scalar identity values follow from the Fourier computation with its fixed
> Haar normalization; the scalar coefficient is not chosen by the representative.

```lean
theorem regularAverage_bounded_value (P : TGLExt.SiteProfile) (h : ℝ) (hh : 0 < h) :
    let B : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ] RegularHilbert (TGLExt.TowerHilbert P) := …
```

**theorem** `TGLV350.Regular.boundedFiniteSquares_strong_approximation` (proof elided · prova elidida)

> Every core operator is strongly approximated by square-finite inputs whose
> values are bounded operators of F. This theorem does not identify F with the base
> or assert the scalar canonical trace or the full operator-valued-weight interface.

```lean
theorem boundedFiniteSquares_strong_approximation (P : TGLExt.SiteProfile)
    (A : (regularCoreAlgebra P).toStarSubalgebra) :
    (∀ h : ℝ, 0 < h → ∃ B : RegularHilbert (TGLExt.TowerHilbert P) →L[ℂ]
        RegularHilbert (TGLExt.TowerHilbert P),
      B ∈ dualFixedCore P ∧ 0 ≤ B ∧
      (∀ v, dualQuadraticIntegral
          (star (A.val * regularAverage P h) * (A.val * regularAverage P h)) v =
        ENNReal.ofReal (inner ℂ v (B v)).re)) ∧
    (∀ h : ℝ, A.val * regularAverage P h ∈ regularCoreAlgebra P) ∧
    (∀ v, Tendsto (fun h : ℝ => (A.val * regularAverage P h) v) (𝓝[>] 0) (𝓝 (A.val v))) := …
```

### `TGLExt.V350BoundedInjectivePolar` · v357 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350BoundedInjectivePolar.lean)

**def** `TGLV350.Regular.boundedMapModulus`

```lean
def boundedMapModulus (C : H →L[ℂ] K) : H →L[ℂ] H := CFC.sqrt (C.adjoint.comp C)
```

**theorem** `TGLV350.Regular.boundedMapGram_nonneg` (proof elided · prova elidida)

```lean
theorem boundedMapGram_nonneg (C : H →L[ℂ] K) : 0 ≤ C.adjoint.comp C := …
```

**theorem** `TGLV350.Regular.boundedMapModulus_norm` (proof elided · prova elidida)

```lean
theorem boundedMapModulus_norm (C : H →L[ℂ] K) (x : H) :
    ‖boundedMapModulus C x‖ = ‖C x‖ := …
```

**theorem** `TGLV350.Regular.boundedMapModulus_injective` (proof elided · prova elidida)

```lean
theorem boundedMapModulus_injective (C : H →L[ℂ] K) (hi : Function.Injective C) :
    Function.Injective (boundedMapModulus C) := …
```

**theorem** `TGLV350.Regular.boundedMapModulus_denseRange` (proof elided · prova elidida)

```lean
theorem boundedMapModulus_denseRange (C : H →L[ℂ] K) (hi : Function.Injective C) :
    DenseRange (boundedMapModulus C) := …
```

**def** `TGLV350.Regular.boundedInjectivePolar`

> Injectivity and dense range yield a unitary polar factor even when C
> has no bounded inverse. It is not the modular antiunitary J.

```lean
def boundedInjectivePolar (C : H →L[ℂ] K) (hi : Function.Injective C)
    (hd : DenseRange C) : H ≃ₗᵢ[ℂ] K :=
  denseLinearEquiv C.toLinearMap (boundedMapModulus C).toLinearMap
    (boundedMapModulus_denseRange C hi) (fun x => (boundedMapModulus_norm C x).symm) hd
```

**theorem** `TGLV350.Regular.boundedInjectivePolar_modulus` (proof elided · prova elidida)

```lean
theorem boundedInjectivePolar_modulus (C : H →L[ℂ] K) (hi : Function.Injective C)
    (hd : DenseRange C) (x : H) :
    boundedInjectivePolar C hi hd (boundedMapModulus C x) = C x := …
```

**theorem** `TGLV350.Regular.boundedMapGram_commutes_of_intertwines` (proof elided · prova elidida)

```lean
theorem boundedMapGram_commutes_of_intertwines (C : H →L[ℂ] K)
    (A : H →L[ℂ] H) (B : K →L[ℂ] K)
    (h : C.comp A = B.comp C) (hs : C.comp (star A) = (star B).comp C) :
    Commute (C.adjoint.comp C) A := …
```

**theorem** `TGLV350.Regular.boundedInjectivePolar_intertwines` (proof elided · prova elidida)

> A *-intertwiner transports its polar unitary. Both A and A* are required.

```lean
theorem boundedInjectivePolar_intertwines (C : H →L[ℂ] K) (hi : Function.Injective C)
    (hd : DenseRange C) (A : H →L[ℂ] H) (B : K →L[ℂ] K)
    (h : C.comp A = B.comp C) (hs : C.comp (star A) = (star B).comp C)
    (x : H) : boundedInjectivePolar C hi hd (A x) = B (boundedInjectivePolar C hi hd x) := …
```

### `TGLExt.V350CharacterLocality` · v357 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350CharacterLocality.lean)

**theorem** `TGLV350.Regular.fourier_eq_character_integral` (proof elided · prova elidida)

> The ordinary Fourier transform uses the same characters as the dual action,
> with the explicit conversion from frequency to angular frequency.

```lean
theorem fourier_eq_character_integral (f : ℝ → H) (ξ : ℝ) :
    (𝓕 f) ξ = ∫ x : ℝ, characterPhase (2*Real.pi*ξ) x • f x := …
```

**theorem** `TGLV350.Regular.fourier_inner_eq_character_pairing` (proof elided · prova elidida)

```lean
theorem fourier_inner_eq_character_pairing (f g : RegularHilbert H) (ξ : ℝ) :
    (𝓕 (fun x : ℝ => inner ℂ (f x) (g x))) ξ =
      inner ℂ f (characterMultiplier (2*Real.pi*ξ) g) := …
```

**theorem** `TGLV350.Regular.character_commutation_local_pairing` (proof elided · prova elidida)

> Character commutation forces equality of the pointwise pairings almost
> everywhere, for every pair of L2 vectors. No decomposable-operator theorem or
> separability hypothesis on the fibre Hilbert space is imported.

```lean
theorem character_commutation_local_pairing
    (B : RegularHilbert H →L[ℂ] RegularHilbert H)
    (hB : ∀ s : ℝ, characterMultiplier s * B = B * characterMultiplier s)
    (f g : RegularHilbert H) :
    (fun x : ℝ => inner ℂ ((B.adjoint f) x) (g x)) =ᵐ[volume]
      (fun x : ℝ => inner ℂ (f x) ((B g) x)) := …
```

### `TGLExt.V350ClosedAntilinearResolvent` · v357 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V350ClosedAntilinearResolvent.lean)

**instance** `TGLV350.Regular.realHilbert`

```lean
local instance realHilbert : InnerProductSpace ℝ H := InnerProductSpace.complexToReal
```

**def** `TGLV350.Regular.antilinearL2Graph`

> The graph is real linear in the Hilbert product; no false complex graph
> structure with equal scalars on the two coordinates is imposed.

```lean
def antilinearL2Graph : Submodule ℝ (WithLp 2 (H × H)) where
  carrier := {p | ∃ x : D, ofLp p = ((x : H),S x)}
  zero_mem' := ⟨0,by simp; rfl⟩
  add_mem' := by
    rintro p q ⟨x,hx⟩ ⟨y,hy⟩
    refine ⟨x+y,?_⟩
    change ofLp p + ofLp q = _
    rw [hx,hy,map_add]
    rfl
  smul_mem' := by
    rintro c p ⟨x,hx⟩
    refine ⟨(c : ℂ) • x,?_⟩
    change c • ofLp p = _
    rw [hx,map_smulₛₗ]
    simp
```

**theorem** `TGLV350.Regular.antilinearL2Graph_closed` (proof elided · prova elidida)

```lean
theorem antilinearL2Graph_closed
    (hclosed : IsClosed (Set.range (fun x : D => ((x : H),S x)))) :
    IsClosed (antilinearL2Graph D S : Set (WithLp 2 (H × H))) := …
```

**theorem** `TGLV350.Regular.closedAntilinear_weak_resolvent` (proof elided · prova elidida)

> Projection on the closed real graph solves the weak resolvent equation.
> This produces a vector of D; no density or boundedness of S is assumed.

```lean
theorem closedAntilinear_weak_resolvent
    (hclosed : IsClosed (Set.range (fun x : D => ((x : H),S x)))) (z : H) :
    ∃ x : D, ∀ u : D,
      (inner ℂ (z-(x : H)) (u : H)).re = (inner ℂ (S x) (S u)).re := …
```

**theorem** `TGLV350.Regular.closedAntilinear_complex_resolvent` (proof elided · prova elidida)

> The imaginary part follows by testing the real variational identity at iu.

```lean
theorem closedAntilinear_complex_resolvent
    (hclosed : IsClosed (Set.range (fun x : D => ((x : H),S x)))) (z : H) :
    ∃ x : D, ∀ u : D,
      inner ℂ (S u) (S x) = inner ℂ (z-(x : H)) (u : H) := …
```

