<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 69 of 138 · parte 69 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_068.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_070.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.O16.SelfadjointAbsoluteRoot` · v375 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/SelfadjointAbsoluteRoot.lean)

**def** `ChatgptAudit.UnboundedTransform016.selfadjointAbsoluteRoot`

```lean
def selfadjointAbsoluteRoot (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) : H →ₗ.[ℂ] H :=
  resolventSquareRoot (selfadjointSquareResolvent D hs)
    (selfadjoint_square_resolvent_nonneg D hs) (selfadjoint_square_resolvent_injective D hs)
```

**theorem** `ChatgptAudit.UnboundedTransform016.selfadjoint_absolute_selfadjoint` (proof elided · prova elidida)

```lean
theorem selfadjoint_absolute_selfadjoint (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) :
    IsSelfAdjoint (selfadjointAbsoluteRoot D hs) := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.selfadjoint_absolute_square` (proof elided · prova elidida)

```lean
theorem selfadjoint_absolute_square (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) :
    partialOperatorSquare (selfadjointAbsoluteRoot D hs)=partialOperatorSquare D := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.selfadjoint_absolute_positive` (proof elided · prova elidida)

```lean
theorem selfadjoint_absolute_positive (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D)
    (x : (selfadjointAbsoluteRoot D hs).domain) :
    0 ≤ (inner ℂ (x : H) (selfadjointAbsoluteRoot D hs x)).re := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.selfadjoint_absolute_domain` (proof elided · prova elidida)

```lean
theorem selfadjoint_absolute_domain (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) :
    (selfadjointAbsoluteRoot D hs).domain=D.domain := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.selfadjoint_normalizer_range` (proof elided · prova elidida)

```lean
theorem selfadjoint_normalizer_range (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) :
    (CFC.sqrt (selfadjointSquareResolvent D hs)).range=D.domain := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.selfadjoint_absolute_norm` (proof elided · prova elidida)

```lean
theorem selfadjoint_absolute_norm (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D)
    (x : D.domain) :
    ‖D x‖=‖selfadjointAbsoluteRoot D hs
      (Submodule.inclusion (le_of_eq (selfadjoint_absolute_domain D hs).symm) x)‖ := …
```

### `TGLExt.O16.SelfadjointSquareResolvent` · v375 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/SelfadjointSquareResolvent.lean)

**theorem** `ChatgptAudit.UnboundedTransform016.selfadjoint_formal` (proof elided · prova elidida)

```lean
theorem selfadjoint_formal (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) :
    D.IsFormalAdjoint D := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.selfadjoint_square_positive` (proof elided · prova elidida)

```lean
theorem selfadjoint_square_positive (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D)
    (x : (partialOperatorSquare D).domain) :
    0 ≤ (inner ℂ (x : H) (partialOperatorSquare D x)).re := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.selfadjoint_square_formal` (proof elided · prova elidida)

```lean
theorem selfadjoint_square_formal (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) :
    (partialOperatorSquare D).IsFormalAdjoint (partialOperatorSquare D) := …
```

**def** `ChatgptAudit.UnboundedTransform016.selfadjointSquareResolvent`

> Constructed from the prescribed self-adjoint D, not supplied as an input.

```lean
def selfadjointSquareResolvent (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) : H →L[ℂ] H :=
  partialPositiveResolvent (partialOperatorSquare D) (selfadjoint_square_positive D hs)
    (selfadjoint_one_add_square_onto D hs)
```

**theorem** `ChatgptAudit.UnboundedTransform016.selfadjoint_square_resolvent_nonneg` (proof elided · prova elidida)

```lean
theorem selfadjoint_square_resolvent_nonneg (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) :
    0 ≤ selfadjointSquareResolvent D hs := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.selfadjoint_square_resolvent_le_one` (proof elided · prova elidida)

```lean
theorem selfadjoint_square_resolvent_le_one (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) :
    selfadjointSquareResolvent D hs ≤ 1 := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.selfadjoint_square_resolvent_injective` (proof elided · prova elidida)

```lean
theorem selfadjoint_square_resolvent_injective (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) :
    Function.Injective (selfadjointSquareResolvent D hs) := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.selfadjoint_square_resolvent_equation` (proof elided · prova elidida)

```lean
theorem selfadjoint_square_resolvent_equation (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) (z : H) :
    ∃ u : (partialOperatorSquare D).domain,
      (u : H)=selfadjointSquareResolvent D hs z ∧ (u : H)+partialOperatorSquare D u=z := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.selfadjoint_square_resolvent_graph` (proof elided · prova elidida)

```lean
theorem selfadjoint_square_resolvent_graph (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) :
    resolventGraphOperator (selfadjointSquareResolvent D hs)
      (selfadjoint_square_resolvent_injective D hs) = partialOperatorSquare D := …
```

### `TGLExt.O16.StressTensorDataLocal_v2` · v375 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/StressTensorDataLocal_v2.lean)

> [DERIVED / PROPOSAL] A-1.c. Typed requirements on expectation-valued tensors.
> This does NOT construct operator-valued distributions or prove microcausality.
> Conservation is a distributional requirement, with integrability explicit so
> that the totalized Bochner integral cannot turn a missing integral into zero.
> Metric convention (+---); covariant indices; boosts act with inverse pullback.
> Original types and kernel files are not modified.

**abbrev** `ChatgptAudit.LocalStress.Spacetime`

```lean
abbrev Spacetime := Fin 4 → ℝ
```

**def** `ChatgptAudit.LocalStress.metricSign`

```lean
def metricSign (μ : Fin 4) : ℝ := if μ = 0 then 1 else -1
```

**def** `ChatgptAudit.LocalStress.testDerivative`

```lean
def testDerivative (f : Spacetime → ℝ) (μ : Fin 4) (x : Spacetime) : ℝ :=
  fderiv ℝ f x (Pi.single μ 1)
```

**structure** `ChatgptAudit.LocalStress.StressTensorDataLocal`

```lean
structure StressTensorDataLocal (W : TGLSpecificAQFTWitness) (B : WedgeBoostRep W)
    extends StressTensorData W where
  symmetric : ∀ ψ x, (T ψ x).transpose = T ψ x
  test_integrable : ∀ (ψ : W.H) (ν μ : Fin 4) (f : Spacetime → ℝ),
    ContDiff ℝ (⊤ : ℕ∞) f → HasCompactSupport f →
    Integrable (fun x => metricSign μ * T ψ x μ ν * testDerivative f μ x)
  conserved : ∀ (ψ : W.H) (ν : Fin 4) (f : Spacetime → ℝ),
    ContDiff ℝ (⊤ : ℕ∞) f → HasCompactSupport f →
    (∑ μ : Fin 4, ∫ x : Spacetime,
      metricSign μ * T ψ x μ ν * testDerivative f μ x) = 0
  boost_covariant : ∀ (s : ℝ) (ψ : W.H) (x : Spacetime),
    T (B.V s ψ) x = (boostMat (-s)).transpose *
      T ψ (wedgeBoostMap (-s) x) * boostMat (-s)
```

**theorem** `ChatgptAudit.LocalStress.first_law_inherited` (proof elided · prova elidida)

> The SAME contract on the forgotten tensor; no replacement dynamics.

```lean
theorem first_law_inherited (L : StressTensorDataLocal W B)
    (C : ContratoH3 W R N L.toStressTensorData) {ψ : W.H}
    (hψ : ψ ∈ C.admissible) (x : Spacetime) (c d : ℝ)
    (hθ : C.theta ψ (x + d • nullDir) = 0) :
    windowArea (C.response ψ) x c d =
      8 * Real.pi * C.G * windowCharge L.toStressTensorData ψ x c d := …
```

**theorem** `ChatgptAudit.LocalStress.bekenstein_hawking_inherited` (proof elided · prova elidida)

```lean
theorem bekenstein_hawking_inherited (L : StressTensorDataLocal W B)
    (C : ContratoH3 W R N L.toStressTensorData) {ψ : W.H}
    (hψ : ψ ∈ C.admissible) (x : Spacetime) (c d : ℝ)
    (hθ : C.theta ψ (x + d • nullDir) = 0) :
    windowEntropy L.toStressTensorData ψ x c d =
      windowArea (C.response ψ) x c d / (4 * C.G) := …
```

**theorem** `ChatgptAudit.LocalStress.clausius_inherited` (proof elided · prova elidida)

```lean
theorem clausius_inherited (L : StressTensorDataLocal W B)
    (C : ContratoH3 W R N L.toStressTensorData) (ψ : W.H)
    (x : Spacetime) (c d : ℝ) :
    windowHeat C.H2.kappa L.toStressTensorData ψ x c d =
      C.H2.unruhTemperature * windowEntropy L.toStressTensorData ψ x c d := …
```

**theorem** `ChatgptAudit.LocalStress.einstein_coefficient_inherited` (proof elided · prova elidida)

```lean
theorem einstein_coefficient_inherited (L : StressTensorDataLocal W B)
    (C : ContratoH3 W R N L.toStressTensorData) {ψ : W.H}
    (hψ : ψ ∈ C.admissible) (x : Spacetime) (c d : ℝ)
    (hθ : C.theta ψ (x + d • nullDir) = 0) :
    windowHeat C.H2.kappa L.toStressTensorData ψ x c d =
      C.H2.kappa * windowArea (C.response ψ) x c d / (8 * Real.pi * C.G) := …
```

**theorem** `ChatgptAudit.LocalStress.kappa_cancels_inherited` (proof elided · prova elidida)

```lean
theorem kappa_cancels_inherited (L : StressTensorDataLocal W B)
    (C : ContratoH3 W R N L.toStressTensorData) (ψ : W.H)
    (x : Spacetime) (c d : ℝ) :
    windowHeat C.H2.kappa L.toStressTensorData ψ x c d / C.H2.unruhTemperature =
      windowEntropy L.toStressTensorData ψ x c d := …
```

**theorem** `ChatgptAudit.LocalStress.slope_wall_inherited` (proof elided · prova elidida)

```lean
theorem slope_wall_inherited (L : StressTensorDataLocal W B)
    (C : ContratoH3 W R N L.toStressTensorData) (c : W.H → ℝ)
    (M : Matrix (Fin 4) (Fin 4) ℝ)
    (h : ∀ ψ x, C.response ψ x = (c ψ * x 0) • M) : False := …
```

**theorem** `ChatgptAudit.LocalStress.exponential_wall_inherited` (proof elided · prova elidida)

```lean
theorem exponential_wall_inherited (L : StressTensorDataLocal W B)
    (C : ContratoH3 W R N L.toStressTensorData) (c : W.H → ℝ)
    (M : Matrix (Fin 4) (Fin 4) ℝ)
    (h : ∀ ψ x, C.response ψ x = (Real.exp (c ψ * x 0) - 1) • M) : False := …
```

**theorem** `ChatgptAudit.LocalStress.forged_tensor_rejected` (proof elided · prova elidida)

> b2 fails the symmetry field, even before conservation/locality is considered.

```lean
theorem forged_tensor_rejected {T : StressTensorData W}
    (C : ContratoH3 W R N T) (hsym : ∀ ψ x, (T.T ψ x).transpose = T.T ψ x) :
    ¬ ∃ L : StressTensorDataLocal W B,
      L.toStressTensorData = ForgedStressContract.forgedTensor T := …
```

### `TGLExt.O16.StrictCocycleGauge` · v375 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/StrictCocycleGauge.lean)

**theorem** `ChatgptAudit.CocycleGauge016.strict_cocycle_is_coboundary` (proof elided · prova elidida)

> Pointwise law: no almost-everywhere substitution is hidden here.

```lean
theorem strict_cocycle_is_coboundary {G : Type*} [Group G]
    (C : ℝ → ℝ → G)
    (hc : ∀ s t x : ℝ, C (s+t) x = C s x * C t (x-s)) (s x : ℝ) :
    C s x = C x x * (C (x-s) (x-s))⁻¹ := …
```

**def** `ChatgptAudit.CocycleGauge016.phaseCoboundary`

```lean
def phaseCoboundary (chi : ℝ → ℝ) (s x : ℝ) : ℂ :=
  phase (chi x - chi (x-s))
```

**theorem** `ChatgptAudit.CocycleGauge016.phaseCoboundary_cocycle` (proof elided · prova elidida)

```lean
theorem phaseCoboundary_cocycle (chi : ℝ → ℝ) (s t x : ℝ) :
    phaseCoboundary chi (s+t) x =
      phaseCoboundary chi s x * phaseCoboundary chi t (x-s) := …
```

**theorem** `ChatgptAudit.CocycleGauge016.phaseCoboundary_unit` (proof elided · prova elidida)

```lean
theorem phaseCoboundary_unit (chi : ℝ → ℝ) (s x : ℝ) :
    ‖phaseCoboundary chi s x‖ = 1 := …
```

**theorem** `ChatgptAudit.CocycleGauge016.linear_phaseCoboundary` (proof elided · prova elidida)

```lean
theorem linear_phaseCoboundary (a s x : ℝ) :
    phaseCoboundary (fun y => a*y) s x = phase (a*s) := …
```

**theorem** `ChatgptAudit.CocycleGauge016.gauge_changes_boost_phase` (proof elided · prova elidida)

```lean
theorem gauge_changes_boost_phase :
    phaseCoboundary (fun y => y) Real.pi 0 = -1 := …
```

### `TGLExt.O16.TeleologicalBoundary_v2` · v375 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/TeleologicalBoundary_v2.lean)

**theorem** `ChatgptAudit.Teleological016.tail_tendsto_zero` (proof elided · prova elidida)

```lean
theorem tail_tendsto_zero (f : ℝ → ℝ) : Tendsto (tail f) atTop (𝓝 0) := …
```

**theorem** `ChatgptAudit.Teleological016.moment_bounds_scaled_tail` (proof elided · prova elidida)

```lean
theorem moment_bounds_scaled_tail (f : ℝ → ℝ) (x : ℝ) (hx : 0 ≤ x)
    (hmoment : IntegrableOn (fun u => u*f u) (Ioi x)) :
    ‖x*tail f x‖ ≤ tail (fun u => ‖u*f u‖) x := …
```

**theorem** `ChatgptAudit.Teleological016.scaled_tail_tendsto_zero` (proof elided · prova elidida)

```lean
theorem scaled_tail_tendsto_zero (f : ℝ → ℝ)
    (hmoment : ∀ x, IntegrableOn (fun u => u*f u) (Ioi x)) :
    Tendsto (fun x => x*tail f x) atTop (𝓝 0) := …
```

**theorem** `ChatgptAudit.Teleological016.weighted_tail_tendsto_zero` (proof elided · prova elidida)

```lean
theorem weighted_tail_tendsto_zero (f : ℝ → ℝ)
    (hint : ∀ x, IntegrableOn f (Ioi x))
    (hmoment : ∀ x, IntegrableOn (fun u => u*f u) (Ioi x)) :
    Tendsto (weightedTail f) atTop (𝓝 0) := …
```

**theorem** `ChatgptAudit.Teleological016.same_source_homogeneous` (proof elided · prova elidida)

```lean
theorem same_source_homogeneous (a b theta eta source : ℝ → ℝ)
    (ha : ∀ x, HasDerivAt a (theta x) x)
    (hb : ∀ x, HasDerivAt b (eta x) x)
    (ht : ∀ x, HasDerivAt theta (source x) x)
    (he : ∀ x, HasDerivAt eta (source x) x) :
    ∃ A B : ℝ, ∀ x, a x-b x=A+B*x := …
```

### `TGLExt.O16.TeleologicalContractBridge_v3` · v375 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/TeleologicalContractBridge_v3.lean)

**theorem** `ChatgptAudit.TeleologicalContract016.null_direction_exact` (proof elided · prova elidida)

```lean
theorem null_direction_exact : nullDir=ChatgptAudit.TeleologicalMatrix016.n := …
```

**theorem** `ChatgptAudit.TeleologicalContract016.source_density_exact` (proof elided · prova elidida)

```lean
theorem source_density_exact {W : TGLSpecificAQFTWitness} (T : StressTensorData W) (ψ : W.H) :
    nullEnergy T ψ=ChatgptAudit.TeleologicalMatrix016.sourceDensity (T.T ψ) := …
```

**theorem** `ChatgptAudit.TeleologicalContract016.area_density_exact` (proof elided · prova elidida)

```lean
theorem area_density_exact (G : ℝ) (f : ChatgptAudit.TeleologicalMatrix016.StressSource) :
    areaDensity (ChatgptAudit.TeleologicalMatrix016.response G f)=ChatgptAudit.TeleologicalMatrix016.responseArea G f := …
```

**theorem** `ChatgptAudit.TeleologicalContract016.propagated_geometry_in_contract` (proof elided · prova elidida)

```lean
theorem propagated_geometry_in_contract (G : ℝ) (f : ChatgptAudit.TeleologicalMatrix016.StressSource) (x : Fin 4 → ℝ) :
    (ChatgptAudit.TeleologicalMatrix016.response G f x)ᵀ=ChatgptAudit.TeleologicalMatrix016.response G f x ∧
    (ChatgptAudit.TeleologicalMatrix016.response G f x).mulVec nullDir=0 ∧
    areaDensity (ChatgptAudit.TeleologicalMatrix016.response G f) x=ChatgptAudit.NullRay016.area nullDir (8*Real.pi*G) (ChatgptAudit.TeleologicalMatrix016.sourceDensity f) x := …
```

**theorem** `ChatgptAudit.TeleologicalContract016.local_equations_in_contract` (proof elided · prova elidida)

```lean
theorem local_equations_in_contract {W : TGLSpecificAQFTWitness} (T : StressTensorData W)
    (ψ : W.H) (G : ℝ) (x : Fin 4 → ℝ)
    (hc : Continuous (fun u : ℝ => nullEnergy T ψ (x+u • nullDir)))
    (hi : ∀ l, IntegrableOn (fun u : ℝ => nullEnergy T ψ (x+u • nullDir)) (Ioi l))
    (hm : ∀ l, IntegrableOn (fun u : ℝ => u*nullEnergy T ψ (x+u • nullDir)) (Ioi l)) :
    HasDerivAt (fun u : ℝ => areaDensity (ChatgptAudit.TeleologicalMatrix016.response G (T.T ψ)) (x+u • nullDir))
      (ChatgptAudit.NullRay016.expansion nullDir (8*Real.pi*G) (nullEnergy T ψ) x) 0 ∧
    HasDerivAt (fun u : ℝ => ChatgptAudit.NullRay016.expansion nullDir (8*Real.pi*G) (nullEnergy T ψ)
      (x+u • nullDir)) (-(8*Real.pi*G)*nullEnergy T ψ x) 0 := …
```

### `TGLExt.O16.TeleologicalMatrix_v3` · v375 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/TeleologicalMatrix_v3.lean)

**abbrev** `ChatgptAudit.TeleologicalMatrix016.Spacetime`

```lean
abbrev Spacetime := Fin 4 → ℝ
```

**abbrev** `ChatgptAudit.TeleologicalMatrix016.StressSource`

```lean
abbrev StressSource := Spacetime → Matrix (Fin 4) (Fin 4) ℝ
```

**def** `ChatgptAudit.TeleologicalMatrix016.n`

```lean
def n : Spacetime := ![1,1,0,0]
```

**def** `ChatgptAudit.TeleologicalMatrix016.sourceDensity`

```lean
def sourceDensity (f : StressSource) (x : Spacetime) : ℝ :=
  dotProduct n ((f x).mulVec n)
```

**def** `ChatgptAudit.TeleologicalMatrix016.response`

```lean
def response (G : ℝ) (f : StressSource) (x : Spacetime) : Matrix (Fin 4) (Fin 4) ℝ :=
  screenMetric (area n (8*Real.pi*G) (sourceDensity f) x)
```

**def** `ChatgptAudit.TeleologicalMatrix016.responseArea`

```lean
def responseArea (G : ℝ) (f : StressSource) (x : Spacetime) : ℝ :=
  -((response G f x) 2 2+(response G f x) 3 3)/2
```

**theorem** `ChatgptAudit.TeleologicalMatrix016.sourceDensity_zero` (proof elided · prova elidida)

```lean
theorem sourceDensity_zero : sourceDensity 0=0 := …
```

**theorem** `ChatgptAudit.TeleologicalMatrix016.response_zero` (proof elided · prova elidida)

```lean
theorem response_zero (G : ℝ) : response G 0=0 := …
```

**theorem** `ChatgptAudit.TeleologicalMatrix016.sourceDensity_translation` (proof elided · prova elidida)

```lean
theorem sourceDensity_translation (f : StressSource) (b : Spacetime) :
    sourceDensity (fun x => f (x-b))=fun x => sourceDensity f (x-b) := …
```

**theorem** `ChatgptAudit.TeleologicalMatrix016.response_translation` (proof elided · prova elidida)

```lean
theorem response_translation (G : ℝ) (f : StressSource) (b : Spacetime) :
    response G (fun x => f (x-b))=fun x => response G f (x-b) := …
```

**theorem** `ChatgptAudit.TeleologicalMatrix016.response_fields` (proof elided · prova elidida)

```lean
theorem response_fields (G : ℝ) (f : StressSource) (x : Spacetime) :
    (response G f x)ᵀ=response G f x ∧
    (response G f x).mulVec n=0 ∧
    responseArea G f x=area n (8*Real.pi*G) (sourceDensity f) x := …
```

**theorem** `ChatgptAudit.TeleologicalMatrix016.response_ray_equations` (proof elided · prova elidida)

```lean
theorem response_ray_equations (G : ℝ) (f : StressSource) (x : Spacetime)
    (hc : Continuous (fun u : ℝ => sourceDensity f (x+u • n)))
    (hi : ∀ l, IntegrableOn (fun u : ℝ => sourceDensity f (x+u • n)) (Ioi l))
    (hm : ∀ l, IntegrableOn (fun u : ℝ => u*sourceDensity f (x+u • n)) (Ioi l)) :
    HasDerivAt (fun u : ℝ => responseArea G f (x+u • n))
      (expansion n (8*Real.pi*G) (sourceDensity f) x) 0 ∧
    HasDerivAt (fun u : ℝ => expansion n (8*Real.pi*G) (sourceDensity f) (x+u • n))
      (-(8*Real.pi*G)*sourceDensity f x) 0 := …
```

### `TGLExt.O16.TeleologicalNullSolution_v2` · v375 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/TeleologicalNullSolution_v2.lean)

**abbrev** `TGLExt.ContratoQGv31.ProbeResidual.Source`

```lean
abbrev Source := (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ
```

**structure** `TGLExt.ContratoQGv31.ProbeResidual.NullSolution`

```lean
structure NullSolution (W : TGLSpecificAQFTWitness) (T : StressTensorData W) (G : ℝ) (A : Set W.H) where
  a : Source → (Fin 4 → ℝ) → ℝ
  θ : W.H → (Fin 4 → ℝ) → ℝ
  a_zero : ∀ x, a 0 x = 0
  a_cov : ∀ (b : Fin 4 → ℝ) (f : Source) (x : Fin 4 → ℝ), a (fun y => f (y - b)) x = a f (x - b)
  a_deriv : ∀ ψ ∈ A, ∀ x : Fin 4 → ℝ, HasDerivAt (fun l : ℝ => a (T.T ψ) (x + l • nullDir)) (θ ψ x) 0
  θ_deriv : ∀ ψ ∈ A, ∀ x : Fin 4 → ℝ,
    HasDerivAt (fun l : ℝ => θ ψ (x + l • nullDir)) (-(8 * Real.pi * G) * nullEnergy T ψ x) 0
```

**def** `ChatgptAudit.TeleologicalConstruct016.construct_null_solution`

```lean
def construct_null_solution {W : TGLSpecificAQFTWitness}
    (T : StressTensorData W) (G : ℝ) (A : Set W.H)
    (hc : ∀ ψ ∈ A, ∀ x, Continuous (fun u : ℝ => nullEnergy T ψ (x+u • nullDir)))
    (hi : ∀ ψ ∈ A, ∀ x l, IntegrableOn (fun u : ℝ => nullEnergy T ψ (x+u • nullDir)) (Ioi l))
    (hm : ∀ ψ ∈ A, ∀ x l, IntegrableOn (fun u : ℝ => u*nullEnergy T ψ (x+u • nullDir)) (Ioi l)) :
    NullSolution W T G A where …
```

### `TGLExt.O16.TeleologicalShift_v3` · v375 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/TeleologicalShift_v3.lean)

**theorem** `ChatgptAudit.Teleological016.tail_shift` (proof elided · prova elidida)

```lean
theorem tail_shift (f : ℝ → ℝ) (l : ℝ) :
    (∫ u : ℝ in Ioi 0, f (l+u))=tail f l := …
```

**theorem** `ChatgptAudit.Teleological016.weighted_tail_shift` (proof elided · prova elidida)

```lean
theorem weighted_tail_shift (f : ℝ → ℝ) (l : ℝ) :
    (∫ u : ℝ in Ioi 0, u*f (l+u))=weightedTail f l := …
```

### `TGLExt.O16.TeleologicalTail_v3` · v375 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/TeleologicalTail_v3.lean)

**def** `ChatgptAudit.Teleological016.tail`

```lean
def tail (f : ℝ → ℝ) (x : ℝ) : ℝ := ∫ u in Ioi x, f u
```

**def** `ChatgptAudit.Teleological016.weightedTail`

```lean
def weightedTail (f : ℝ → ℝ) (x : ℝ) : ℝ := ∫ u in Ioi x, (u-x)*f u
```

**theorem** `ChatgptAudit.Teleological016.tail_hasDerivAt` (proof elided · prova elidida)

```lean
theorem tail_hasDerivAt (f : ℝ → ℝ) (hf : Continuous f)
    (hint : ∀ x, IntegrableOn f (Ioi x)) (x : ℝ) :
    HasDerivAt (tail f) (-f x) x := …
```

**theorem** `ChatgptAudit.Teleological016.weightedTail_split` (proof elided · prova elidida)

```lean
theorem weightedTail_split (f : ℝ → ℝ)
    (hint : ∀ x, IntegrableOn f (Ioi x))
    (hmoment : ∀ x, IntegrableOn (fun u => u*f u) (Ioi x)) (x : ℝ) :
    weightedTail f x = tail (fun u => u*f u) x - x*tail f x := …
```

**theorem** `ChatgptAudit.Teleological016.weightedTail_hasDerivAt` (proof elided · prova elidida)

```lean
theorem weightedTail_hasDerivAt (f : ℝ → ℝ) (hf : Continuous f)
    (hint : ∀ x, IntegrableOn f (Ioi x))
    (hmoment : ∀ x, IntegrableOn (fun u => u*f u) (Ioi x)) (x : ℝ) :
    HasDerivAt (weightedTail f) (-tail f x) x := …
```

**theorem** `ChatgptAudit.Teleological016.teleological_equations` (proof elided · prova elidida)

```lean
theorem teleological_equations (f : ℝ → ℝ) (hf : Continuous f)
    (hint : ∀ x, IntegrableOn f (Ioi x))
    (hmoment : ∀ x, IntegrableOn (fun u => u*f u) (Ioi x)) (c x : ℝ) :
    HasDerivAt (fun y => -c*weightedTail f y) (c*tail f x) x ∧
    HasDerivAt (fun y => c*tail f y) (-c*f x) x := …
```

### `TGLExt.O16.TeleologicalUniqueness` · v375 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/TeleologicalUniqueness.lean)

**theorem** `ChatgptAudit.Teleological016.vanishing_derivative_unique` (proof elided · prova elidida)

```lean
theorem vanishing_derivative_unique (f g d : ℝ → ℝ)
    (hf : ∀ x, HasDerivAt f (d x) x) (hg : ∀ x, HasDerivAt g (d x) x)
    (lf : Tendsto f atTop (𝓝 0)) (lg : Tendsto g atTop (𝓝 0)) : f=g := …
```

**theorem** `ChatgptAudit.Teleological016.teleological_pair_unique` (proof elided · prova elidida)

```lean
theorem teleological_pair_unique (a b theta eta source : ℝ → ℝ)
    (ha : ∀ x, HasDerivAt a (theta x) x)
    (hb : ∀ x, HasDerivAt b (eta x) x)
    (ht : ∀ x, HasDerivAt theta (source x) x)
    (he : ∀ x, HasDerivAt eta (source x) x)
    (la : Tendsto a atTop (𝓝 0)) (lb : Tendsto b atTop (𝓝 0))
    (lt : Tendsto theta atTop (𝓝 0)) (le : Tendsto eta atTop (𝓝 0)) :
    a=b ∧ theta=eta := …
```

### `TGLExt.O16.TheEquationOfTruth_T20_controles_v3_Integration_v2` · v375 · 30 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/TheEquationOfTruth_T20_controles_v3_Integration_v2.lean)

**def** `ORDEM016.EquationOfTruth.NegativeControls.diagonalFlow`

```lean
def diagonalFlow (a b s : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  NormedSpace.exp ((-s) • diagonal ![a,b])
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.diagonalFlow_eq` (proof elided · prova elidida)

```lean
theorem diagonalFlow_eq (a b s : ℝ) :
    diagonalFlow a b s = diagonal ![Real.exp (-(s*a)),Real.exp (-(s*b))] := …
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.diagonalFlow_mulVec` (proof elided · prova elidida)

```lean
theorem diagonalFlow_mulVec (a b s : ℝ) (x : Fin 2 → ℝ) :
    (diagonalFlow a b s).mulVec x =
      ![Real.exp (-(s*a))*x 0, Real.exp (-(s*b))*x 1] := …
```

**def** `ORDEM016.EquationOfTruth.NegativeControls.oblique`

```lean
def oblique : Matrix (Fin 2) (Fin 2) ℝ := !![1,-1;0,0]
```

**def** `ORDEM016.EquationOfTruth.NegativeControls.splitH`

```lean
def splitH : Matrix (Fin 2) (Fin 2) ℝ := diagonal ![0,1]
```

**def** `ORDEM016.EquationOfTruth.NegativeControls.fixedP`

```lean
def fixedP : Matrix (Fin 2) (Fin 2) ℝ := diagonal ![1,0]
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.C1_1_oblique_algebra` (proof elided · prova elidida)

```lean
theorem C1_1_oblique_algebra :
    oblique*oblique=oblique ∧ splitH*oblique=0 ∧ oblique*splitH ≠ 0 := …
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.C1_1_oblique_flow_fails` (proof elided · prova elidida)

```lean
theorem C1_1_oblique_flow_fails (s : ℝ) (hs : 0 < s) :
    oblique*diagonalFlow 0 1 s ≠ oblique := …
```

**def** `ORDEM016.EquationOfTruth.NegativeControls.nilpotentH`

```lean
def nilpotentH : Matrix (Fin 2) (Fin 2) ℝ := !![0,1;0,0]
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.C1_2_nonsymmetric` (proof elided · prova elidida)

```lean
theorem C1_2_nonsymmetric :
    nilpotentH.transpose ≠ nilpotentH ∧ fixedP.transpose=fixedP ∧ fixedP*nilpotentH ≠ 0 := …
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.C1_2_kernel_selected` (proof elided · prova elidida)

```lean
theorem C1_2_kernel_selected (x : Fin 2 → ℝ) :
    nilpotentH.mulVec x=0 ↔ x 1=0 := …
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.negative_unit_flow` (proof elided · prova elidida)

```lean
theorem negative_unit_flow (s x : ℝ) :
    T (-1 : ℝ →L[ℝ] ℝ) s x = Real.exp s*x := …
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.C1_3a_indefinite_no_limit` (proof elided · prova elidida)

```lean
theorem C1_3a_indefinite_no_limit (x : ℝ) (hx : x ≠ 0) :
    ¬ Tendsto (fun s : ℝ => T (-1 : ℝ →L[ℝ] ℝ) s x) atTop (𝓝 0) := …
```

**def** `ORDEM016.EquationOfTruth.NegativeControls.productReader`

```lean
def productReader (x : Fin 2 → ℝ) : ℝ := x 0*x 1
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.C1_3b_product_conserved` (proof elided · prova elidida)

```lean
theorem C1_3b_product_conserved (s : ℝ) (x : Fin 2 → ℝ) :
    productReader ((diagonalFlow 3 (-3) s).mulVec x)=productReader x := …
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.C1_3b_reader_continuous` (proof elided · prova elidida)

```lean
theorem C1_3b_reader_continuous : Continuous productReader := …
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.C1_3b_reader_not_factor` (proof elided · prova elidida)

```lean
theorem C1_3b_reader_not_factor : productReader (![1,1] : Fin 2 → ℝ) ≠ productReader 0 := …
```

**def** `ORDEM016.EquationOfTruth.NegativeControls.discontinuousReader`

```lean
def discontinuousReader (x : Fin 2 → ℝ) : ℝ := if x 1=0 then 0 else 1
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.C1_4_reader_conserved` (proof elided · prova elidida)

```lean
theorem C1_4_reader_conserved (s : ℝ) (x : Fin 2 → ℝ) :
    discontinuousReader ((diagonalFlow 0 1 s).mulVec x)=discontinuousReader x := …
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.C1_4_reader_not_factor` (proof elided · prova elidida)

```lean
theorem C1_4_reader_not_factor :
    discontinuousReader (fixedP.mulVec (![0,1] : Fin 2 → ℝ)) ≠ discontinuousReader ![0,1] := …
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.C1_5_constant_false_positive` (proof elided · prova elidida)

```lean
theorem C1_5_constant_false_positive :
    ∃ x y : Fin 2 → ℝ, fixedP.mulVec x ≠ fixedP.mulVec y ∧
      (fun _ : Fin 2 → ℝ => (1:ℝ)) x = (fun _ : Fin 2 → ℝ => (1:ℝ)) y := …
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.C1_6_outside_bits` (proof elided · prova elidida)

```lean
theorem C1_6_outside_bits : truthValue 2 0 = -3 ∧ truthValue 2 0 ≠ 0 ∧ truthValue 2 0 ≠ 1 := …
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.C1_7_bad_pruning` (proof elided · prova elidida)

```lean
theorem C1_7_bad_pruning (s x : ℝ) (hs : 0 < s) (hx : x ≠ 0) :
    reading (0 : ℝ →L[ℝ] ℝ) (T (1 : ℝ →L[ℝ] ℝ) s x) ≠ reading (0 : ℝ →L[ℝ] ℝ) x := …
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.C1_8_signed_penalty` (proof elided · prova elidida)

```lean
theorem C1_8_signed_penalty :
    ((ContinuousLinearMap.adjoint (1 : ℝ →L[ℝ] ℝ)*1 -
       ContinuousLinearMap.adjoint (1 : ℝ →L[ℝ] ℝ)*1) : ℝ →L[ℝ] ℝ).ker = ⊤ ∧
    (1 : ℝ →L[ℝ] ℝ).ker ⊓ (1 : ℝ →L[ℝ] ℝ).ker = ⊥ ∧
    (⊤ : Submodule ℝ ℝ) ≠ ⊥ := …
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.C1_9_invalid_qubit` (proof elided · prova elidida)

```lean
theorem C1_9_invalid_qubit : (1/2:ℝ)*(1-1/2)-(3/5)^2 < 0 := …
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.fixedP_idempotent` (proof elided · prova elidida)

```lean
theorem fixedP_idempotent : fixedP*fixedP=fixedP := …
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.fixedP_selects_kernel` (proof elided · prova elidida)

```lean
theorem fixedP_selects_kernel (x : Fin 2 → ℝ) : fixedP.mulVec x=x ↔ x 1=0 := …
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.indefinite_kernel_zero` (proof elided · prova elidida)

```lean
theorem indefinite_kernel_zero (x : Fin 2 → ℝ) :
    (diagonal ![3,-3] : Matrix (Fin 2) (Fin 2) ℝ).mulVec x=0 ↔ x=0 := …
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.negative_unit_kernel` (proof elided · prova elidida)

```lean
theorem negative_unit_kernel : (-1 : ℝ →L[ℝ] ℝ).ker = ⊥ := …
```

**theorem** `ORDEM016.EquationOfTruth.NegativeControls.C1_4_not_continuous` (proof elided · prova elidida)

```lean
theorem C1_4_not_continuous : ¬ Continuous discontinuousReader := …
```

### `TGLExt.O16.TheEquationOfTruth_T20_v3` · v375 · 66 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/TheEquationOfTruth_T20_v3.lean)

> ## (1) O bit da verdade: V(b, b̂) = 1 − (b − b̂)²

**def** `ORDEM016.EquationOfTruth.truthValue`

> A valoracao da atribuicao binaria.

```lean
def truthValue (b bh : ℤ) : ℤ := 1 - (b - bh) ^ 2
```

**theorem** `ORDEM016.EquationOfTruth.truthValue_table` (proof elided · prova elidida)

```lean
theorem truthValue_table :
    truthValue 1 1 = 1 ∧ truthValue 0 0 = 1 ∧ truthValue 1 0 = 0 ∧ truthValue 0 1 = 0 := …
```

**theorem** `ORDEM016.EquationOfTruth.truthBit_eq_one_iff` (proof elided · prova elidida)

```lean
theorem truthBit_eq_one_iff (b bh : ℤ) (hb : b = 0 ∨ b = 1) (hbh : bh = 0 ∨ bh = 1) :
    truthValue b bh = 1 ↔ b = bh := …
```

**theorem** `ORDEM016.EquationOfTruth.truthBit_eq_zero_iff` (proof elided · prova elidida)

```lean
theorem truthBit_eq_zero_iff (b bh : ℤ) (hb : b = 0 ∨ b = 1) (hbh : bh = 0 ∨ bh = 1) :
    truthValue b bh = 0 ↔ b ≠ bh := …
```

**theorem** `ORDEM016.EquationOfTruth.truthBit_bivalent` (proof elided · prova elidida)

> Nos bits, V so assume 0 ou 1 (e bivalente).

```lean
theorem truthBit_bivalent (b bh : ℤ) (hb : b = 0 ∨ b = 1) (hbh : bh = 0 ∨ bh = 1) :
    truthValue b bh = 0 ∨ truthValue b bh = 1 := …
```

**def** `ORDEM016.EquationOfTruth.penalty`

> A penalidade dos vinculos: H = Σ_j D_j† D_j.

```lean
noncomputable def penalty {ι : Type*} [Fintype ι] (D : ι → E →L[𝕜] E) : E →L[𝕜] E :=
  ∑ j, ContinuousLinearMap.adjoint (D j) * D j
```

**theorem** `ORDEM016.EquationOfTruth.re_inner_adjoint_mul_self` (proof elided · prova elidida)

```lean
theorem re_inner_adjoint_mul_self (A : E →L[𝕜] E) (x : E) :
    RCLike.re ⟪x, (ContinuousLinearMap.adjoint A * A) x⟫_𝕜 = ‖A x‖ ^ 2 := …
```

**theorem** `ORDEM016.EquationOfTruth.re_inner_penalty` (proof elided · prova elidida)

> A forma quadratica da penalidade e a soma dos quadrados dos defeitos.

```lean
theorem re_inner_penalty {ι : Type*} [Fintype ι] (D : ι → E →L[𝕜] E) (x : E) :
    RCLike.re ⟪x, penalty D x⟫_𝕜 = ∑ j, ‖D j x‖ ^ 2 := …
```

**theorem** `ORDEM016.EquationOfTruth.ker_penalty` (proof elided · prova elidida)

> A familia e a exclusao conjunta: ker H = ⋂_j ker D_j (uma violacao nao compensa outra).

```lean
theorem ker_penalty {ι : Type*} [Fintype ι] (D : ι → E →L[𝕜] E) :
    (penalty D).ker = ⨅ j, (D j).ker := …
```

**theorem** `ORDEM016.EquationOfTruth.ker_threeLocks` (proof elided · prova elidida)

> A forma com tres operadores, literal: ker (D₁†D₁ + D₂†D₂ + D₃†D₃) = ker D₁ ⊓ ker D₂ ⊓ ker D₃.

```lean
theorem ker_threeLocks (D₁ D₂ D₃ : E →L[𝕜] E) :
    (ContinuousLinearMap.adjoint D₁ * D₁ + ContinuousLinearMap.adjoint D₂ * D₂
        + ContinuousLinearMap.adjoint D₃ * D₃).ker
      = D₁.ker ⊓ D₂.ker ⊓ D₃.ker := …
```

**theorem** `ORDEM016.EquationOfTruth.isSelfAdjoint_penalty` (proof elided · prova elidida)

> A penalidade e auto-adjunta.

```lean
theorem isSelfAdjoint_penalty {ι : Type*} [Fintype ι] (D : ι → E →L[𝕜] E) :
    IsSelfAdjoint (penalty D) := …
```

**theorem** `ORDEM016.EquationOfTruth.selector_nonpos` (proof elided · prova elidida)

> A seletora apofatica A_C = −H e nao-positiva: Re⟪x, A_C x⟫ ≤ 0.

```lean
theorem selector_nonpos {ι : Type*} [Fintype ι] (D : ι → E →L[𝕜] E) (x : E) :
    RCLike.re ⟪x, (-penalty D) x⟫_𝕜 ≤ 0 := …
```

**theorem** `ORDEM016.EquationOfTruth.H_mul_proj` (proof elided · prova elidida)

```lean
theorem H_mul_proj (H : E →L[𝕜] E) [H.ker.HasOrthogonalProjection] :
    H * H.ker.starProjection = 0 := …
```

**theorem** `ORDEM016.EquationOfTruth.proj_mul_H` (proof elided · prova elidida)

```lean
theorem proj_mul_H (H : E →L[𝕜] E) (hH : IsSelfAdjoint H)
    [H.ker.HasOrthogonalProjection] :
    H.ker.starProjection * H = 0 := …
```

**theorem** `ORDEM016.EquationOfTruth.mul_exp_eq_of_mul_eq_zero` (proof elided · prova elidida)

> Algebra pura: se P A = 0 entao P · exp A = P (pela serie).

```lean
theorem mul_exp_eq_of_mul_eq_zero (𝕂 : Type*) [RCLike 𝕂] [NormedAlgebra 𝕂 𝔸] (P A : 𝔸) (h : P * A = 0) :
    P * NormedSpace.exp A = P := …
```

**theorem** `ORDEM016.EquationOfTruth.exp_mul_eq_of_mul_eq_zero` (proof elided · prova elidida)

> Simetrica: se A P = 0 entao exp A · P = P.

```lean
theorem exp_mul_eq_of_mul_eq_zero (𝕂 : Type*) [RCLike 𝕂] [NormedAlgebra 𝕂 𝔸] (P A : 𝔸) (h : A * P = 0) :
    NormedSpace.exp A * P = P := …
```

**def** `ORDEM016.EquationOfTruth.flow`

> O fluxo da seletora, com parametro em 𝕜: flow H u = exp(−u H).

```lean
noncomputable def flow (H : E →L[𝕜] E) (u : 𝕜) : E →L[𝕜] E := NormedSpace.exp ((-u) • H)
```

**def** `ORDEM016.EquationOfTruth.T`

> O semigrupo real: T_s = exp(−s H), s ∈ ℝ lido em 𝕜.

```lean
noncomputable def T (H : E →L[𝕜] E) (s : ℝ) : E →L[𝕜] E := flow H (s : 𝕜)
```

**abbrev** `ORDEM016.EquationOfTruth.reading`

> A leitura: I(x) = P x.

```lean
noncomputable abbrev reading : E →L[𝕜] E := H.ker.starProjection
```

**theorem** `ORDEM016.EquationOfTruth.proj_mul_flow` (proof elided · prova elidida)

```lean
theorem proj_mul_flow (u : 𝕜) : reading H * flow H u = reading H := …
```

**theorem** `ORDEM016.EquationOfTruth.flow_mul_proj` (proof elided · prova elidida)

```lean
theorem flow_mul_proj (u : 𝕜) : flow H u * reading H = reading H := …
```

**theorem** `ORDEM016.EquationOfTruth.proj_mul_T` (proof elided · prova elidida)

> P T_s = P.

```lean
theorem proj_mul_T (s : ℝ) : reading H * T H s = reading H := …
```

**theorem** `ORDEM016.EquationOfTruth.reading_T` (proof elided · prova elidida)

> A conservacao da leitura: I(T_s x) = I(x).

```lean
theorem reading_T (s : ℝ) (x : E) : reading H (T H s x) = reading H x := …
```

**theorem** `ORDEM016.EquationOfTruth.T_fix_of_mem_ker` (proof elided · prova elidida)

> O setor da familia fica parado: z ∈ F ⟹ T_s z = z.

```lean
theorem T_fix_of_mem_ker (s : ℝ) {z : E} (hz : z ∈ H.ker) : T H s z = z := …
```

**theorem** `ORDEM016.EquationOfTruth.T_decomp` (proof elided · prova elidida)

> A decomposicao T_s x = P x + T_s (x − P x): a componente da familia permanece.

```lean
theorem T_decomp (s : ℝ) (x : E) :
    T H s x = reading H x + T H s (x - reading H x) := …
```

**def** `ORDEM016.EquationOfTruth.verdict`

> V_r(y) = 1 se I(y) = I(r), 0 caso contrario (o criterio da secao 1 do texto).

```lean
noncomputable def verdict {X Y : Type*} (I : X → Y) (r y : X) : ℤ := if I y = I r then 1 else 0
```

**theorem** `ORDEM016.EquationOfTruth.verdict_T` (proof elided · prova elidida)

> V_x(T_s x) = 1: a transformacao efetiva e verificada pela leitura da familia.

```lean
theorem verdict_T (H : E →L[𝕜] E) (hH : IsSelfAdjoint H) [H.ker.HasOrthogonalProjection]
    (s : ℝ) (x : E) : verdict (fun y => reading H y) x (T H s x) = 1 := …
```

**theorem** `ORDEM016.EquationOfTruth.verdict_eq_one_iff` (proof elided · prova elidida)

> O veredito binario e o bit da verdade: verdict ∈ {0,1} e vale 1 sse as leituras coincidem.

```lean
theorem verdict_eq_one_iff {X Y : Type*} (I : X → Y) (r y : X) :
    verdict I r y = 1 ↔ I y = I r := …
```

**theorem** `ORDEM016.EquationOfTruth.name_verifies_T` (proof elided · prova elidida)

> Ponte com a folha v336 da arvore (`TGLExt.NameInstrument.Verifies`, read (f x) = read x):
>     a leitura P e um Nome que VERIFICA cada T_s, e (pela folha) toda iterada de T_s.

```lean
theorem name_verifies_T (H : E →L[𝕜] E) (hH : IsSelfAdjoint H) [H.ker.HasOrthogonalProjection]
    (s : ℝ) :
    (⟨fun x => reading H x⟩ : TGLExt.NameInstrument E E).Verifies (fun x => T H s x) := …
```

**theorem** `ORDEM016.EquationOfTruth.name_verifies_T_iterate` (proof elided · prova elidida)

```lean
theorem name_verifies_T_iterate (H : E →L[𝕜] E) (hH : IsSelfAdjoint H)
    [H.ker.HasOrthogonalProjection] (s : ℝ) (n : ℕ) :
    (⟨fun x => reading H x⟩ : TGLExt.NameInstrument E E).Verifies ((fun x => T H s x)^[n]) := …
```

**theorem** `ORDEM016.EquationOfTruth.mem_range_iff_fixed` (proof elided · prova elidida)

```lean
theorem mem_range_iff_fixed (P : M →ₗ[R] M) (hP : IsIdempotentElem P) (z : M) :
    z ∈ LinearMap.range P ↔ P z = z := …
```

**theorem** `ORDEM016.EquationOfTruth.pow_eq_self` (proof elided · prova elidida)

```lean
theorem pow_eq_self (P : M →ₗ[R] M) (hP : IsIdempotentElem P) {n : ℕ} (hn : n ≠ 0) :
    P ^ n = P := …
```

**theorem** `ORDEM016.EquationOfTruth.apply_eq_apply_iff` (proof elided · prova elidida)

```lean
theorem apply_eq_apply_iff (P : M →ₗ[R] M) (x y : M) :
    P x = P y ↔ x - y ∈ LinearMap.ker P := …
```

**theorem** `ORDEM016.EquationOfTruth.starProjection_range_iff_fixed` (proof elided · prova elidida)

> Instanciado na leitura: Im P = Fix P para a projecao ortogonal.

```lean
theorem starProjection_range_iff_fixed {𝕜 E : Type*} [RCLike 𝕜] [NormedAddCommGroup E]
    [InnerProductSpace 𝕜 E] (K : Submodule 𝕜 E) [K.HasOrthogonalProjection] (z : E) :
    z ∈ LinearMap.range (K.starProjection : E →ₗ[𝕜] E) ↔ K.starProjection z = z := …
```

**def** `ORDEM016.EquationOfTruth.FlowTendsToFamily`

> Hipotese NOMEADA: o semigrupo converge (ponto a ponto) para a projecao da familia.

```lean
def FlowTendsToFamily {X : Type*} [TopologicalSpace X] (Tf : ℝ → X → X) (P : X → X) : Prop :=
  ∀ x, Tendsto (fun s => Tf s x) atTop (𝓝 (P x))
```

**theorem** `ORDEM016.EquationOfTruth.conserved_iff_factors` (proof elided · prova elidida)

> Abstrata: com P ∘ T_s = P (s ≥ 0) e o limite nomeado, uma leitura continua e conservada
>     ao longo do semigrupo sse fatora pela familia: l = l ∘ P.

```lean
theorem conserved_iff_factors {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y]
    [T2Space Y] (Tf : ℝ → X → X) (P : X → X) (hPT : ∀ s, 0 ≤ s → ∀ x, P (Tf s x) = P x)
    (hlim : FlowTendsToFamily Tf P) (l : X → Y) (hl : Continuous l) :
    (∀ s, 0 ≤ s → ∀ x, l (Tf s x) = l x) ↔ ∀ x, l x = l (P x) := …
```

**theorem** `ORDEM016.EquationOfTruth.conserved_iff_factors_T` (proof elided · prova elidida)

> Instanciada no semigrupo da seletora.

```lean
theorem conserved_iff_factors_T (H : E →L[𝕜] E) (hH : IsSelfAdjoint H)
    [H.ker.HasOrthogonalProjection]
    (hlim : FlowTendsToFamily (fun s x => T H s x) (fun x => reading H x))
    {Y : Type*} [TopologicalSpace Y] [T2Space Y] (l : E → Y) (hl : Continuous l) :
    (∀ s, 0 ≤ s → ∀ x, l (T H s x) = l x) ↔ ∀ x, l x = l (reading H x) := …
```

**theorem** `ORDEM016.EquationOfTruth.hasDerivAt_reading_flow` (proof elided · prova elidida)

> d/du P(flow u x) = 0 (parametro em 𝕜; para 𝕜 = ℝ e literalmente d/ds).

```lean
theorem hasDerivAt_reading_flow (x : E) (u : 𝕜) :
    HasDerivAt (fun v : 𝕜 => reading H (flow H v x)) 0 u := …
```

**theorem** `ORDEM016.EquationOfTruth.hasDerivAt_reading_T` (proof elided · prova elidida)

> A forma literal em s ∈ ℝ: d/ds P(T_s x) = 0 (qualquer estrutura real em E serve: a funcao
>     e constante por `reading_T`).

```lean
theorem hasDerivAt_reading_T [NormedSpace ℝ E] (x : E) (s : ℝ) :
    HasDerivAt (fun r : ℝ => reading H (T H r x)) 0 s := …
```

**theorem** `ORDEM016.EquationOfTruth.hasDerivAt_flow` (proof elided · prova elidida)

> A dinamica inteira: d/du flow u = (−H) · flow u.

```lean
theorem hasDerivAt_flow (u : 𝕜) :
    HasDerivAt (fun v : 𝕜 => flow H v) ((-H) * flow H u) u := …
```

**theorem** `ORDEM016.EquationOfTruth.hasDerivAt_flow_apply` (proof elided · prova elidida)

> Aplicada a x: d/du flow u x = −H (flow u x).

```lean
theorem hasDerivAt_flow_apply (x : E) (u : 𝕜) :
    HasDerivAt (fun v : 𝕜 => flow H v x) (-(H (flow H u x))) u := …
```

**theorem** `ORDEM016.EquationOfTruth.flow_derivative_ne_zero_at_zero` (proof elided · prova elidida)

> Dinamica nao nula: fora da familia, a derivada em u = 0 e −H x ≠ 0,
>     enquanto a derivada da leitura e 0.

```lean
theorem flow_derivative_ne_zero_at_zero (x : E) (hx : x ∉ H.ker) :
    HasDerivAt (fun v : 𝕜 => flow H v x) (-(H x)) 0 ∧ -(H x) ≠ 0 := …
```

**theorem** `ORDEM016.EquationOfTruth.exp_apply_of_eigen` (proof elided · prova elidida)

> exp age num autovetor como a exponencial escalar do autovalor.

```lean
theorem exp_apply_of_eigen (A : E →L[𝕜] E) (μ : 𝕜) (v : E) (hv : A v = μ • v) :
    NormedSpace.exp A v = NormedSpace.exp μ • v := …
```

**theorem** `ORDEM016.EquationOfTruth.T_apply_eigen` (proof elided · prova elidida)

> No autovetor de autovalor real ev: T_s v = e^{−s·ev} v.

```lean
theorem T_apply_eigen (H : E →L[𝕜] E) (ev : ℝ) (v : E) (hv : H v = (ev : 𝕜) • v) (s : ℝ) :
    T H s v = ((Real.exp (-(s * ev)) : ℝ) : 𝕜) • v := …
```

**theorem** `ORDEM016.EquationOfTruth.flowTendsToFamily_of_finiteDimensional` (proof elided · prova elidida)

> ★ O limite espectral: para H auto-adjunto com forma nao-negativa, em dimensao finita,
>     T_s x → P x quando s → ∞ (os modos zero ficam; os demais decaem como e^{−s·ev}).

```lean
theorem flowTendsToFamily_of_finiteDimensional (H : E →L[𝕜] E) (hH : IsSelfAdjoint H)
    (hpos : ∀ x, 0 ≤ RCLike.re ⟪x, H x⟫_𝕜) :
    FlowTendsToFamily (fun s x => T H s x) (fun x => reading H x) := …
```

**theorem** `ORDEM016.EquationOfTruth.conserved_iff_factors_penalty` (proof elided · prova elidida)

> ★ A reciproca INCONDICIONAL em dimensao finita, para a penalidade dos vinculos:
>     uma leitura continua e conservada ao longo de T_s = exp(−s H_3L) sse l = l ∘ P.

```lean
theorem conserved_iff_factors_penalty {ι : Type*} [Fintype ι] (D : ι → E →L[𝕜] E)
    {Y : Type*} [TopologicalSpace Y] [T2Space Y] (l : E → Y) (hl : Continuous l) :
    (∀ s, 0 ≤ s → ∀ x, l (T (penalty D) s x) = l x) ↔
      ∀ x, l x = l (reading (penalty D) x) := …
```

**def** `ORDEM016.EquationOfTruth.profA`

```lean
noncomputable def profA (χ : ℝ) : ℝ := (cosh (χ / 2))⁻¹
```

**def** `ORDEM016.EquationOfTruth.profQ`

```lean
noncomputable def profQ (χ : ℝ) : ℝ := tanh (χ / 2)
```

**theorem** `ORDEM016.EquationOfTruth.hasDerivAt_profA` (proof elided · prova elidida)

```lean
theorem hasDerivAt_profA (χ : ℝ) :
    HasDerivAt profA (-(1 / 2) * profA χ * profQ χ) χ := …
```

**theorem** `ORDEM016.EquationOfTruth.hasDerivAt_profQ` (proof elided · prova elidida)

```lean
theorem hasDerivAt_profQ (χ : ℝ) :
    HasDerivAt profQ ((1 / 2) * profA χ ^ 2) χ := …
```

**theorem** `ORDEM016.EquationOfTruth.profA_zero` (proof elided · prova elidida)

```lean
theorem profA_zero : profA 0 = 1 := …
```

**theorem** `ORDEM016.EquationOfTruth.profQ_zero` (proof elided · prova elidida)

```lean
theorem profQ_zero : profQ 0 = 0 := …
```

**theorem** `ORDEM016.EquationOfTruth.profA_deriv_zero` (proof elided · prova elidida)

> a'(0) = 0.

```lean
theorem profA_deriv_zero : deriv profA 0 = 0 := …
```

**theorem** `ORDEM016.EquationOfTruth.profQ_deriv_zero` (proof elided · prova elidida)

> q'(0) = 1/2.

```lean
theorem profQ_deriv_zero : deriv profQ 0 = 1 / 2 := …
```

**theorem** `ORDEM016.EquationOfTruth.profA_second_deriv_zero` (proof elided · prova elidida)

> a''(0) = −1/4.

```lean
theorem profA_second_deriv_zero : deriv (deriv profA) 0 = -(1 / 4) := …
```

**theorem** `ORDEM016.EquationOfTruth.reading_zero_of_kernel_bot` (proof elided · prova elidida)

```lean
theorem reading_zero_of_kernel_bot (H : E →L[𝕜] E)
    [H.ker.HasOrthogonalProjection] (hk : H.ker = ⊥) : reading H = 0 := …
```

**theorem** `ORDEM016.EquationOfTruth.verdict_one_of_kernel_bot` (proof elided · prova elidida)

```lean
theorem verdict_one_of_kernel_bot (H : E →L[𝕜] E)
    [H.ker.HasOrthogonalProjection] (hk : H.ker = ⊥) (x y : E) :
    verdict (reading H) x y = 1 := …
```

**theorem** `ORDEM016.EquationOfTruth.operator_zero_of_kernel_top` (proof elided · prova elidida)

```lean
theorem operator_zero_of_kernel_top (H : E →L[𝕜] E)
    (hk : H.ker = ⊤) : H = 0 := …
```

**theorem** `ORDEM016.EquationOfTruth.flow_identity_of_kernel_top` (proof elided · prova elidida)

```lean
theorem flow_identity_of_kernel_top (H : E →L[𝕜] E)
    (hk : H.ker = ⊤) (s : ℝ) : T H s = 1 := …
```

**theorem** `ORDEM016.EquationOfTruth.conserved_iff_factors_of_nonneg` (proof elided · prova elidida)

```lean
theorem conserved_iff_factors_of_nonneg (H : E →L[𝕜] E)
    (hH : IsSelfAdjoint H) (hpos : ∀ x, 0 ≤ RCLike.re ⟪x,H x⟫_𝕜)
    {Y : Type*} [TopologicalSpace Y] [T2Space Y] (l : E → Y) (hl : Continuous l) :
    (∀ s, 0 ≤ s → ∀ x, l (T H s x) = l x) ↔ ∀ x, l x = l (reading H x) := …
```

**theorem** `ORDEM016.EquationOfTruth.distinguishing_reading_iff` (proof elided · prova elidida)

```lean
theorem distinguishing_reading_iff (H : E →L[𝕜] E)
    (hH : IsSelfAdjoint H) (hpos : ∀ x, 0 ≤ RCLike.re ⟪x,H x⟫_𝕜)
    {Y : Type*} [TopologicalSpace Y] [T2Space Y] (l : E → Y) (hl : Continuous l)
    (hc : ∀ s, 0 ≤ s → ∀ x, l (T H s x) = l x)
    (hinj : Set.InjOn l (H.ker : Set E)) (x y : E) :
    l x = l y ↔ reading H x = reading H y := …
```

**theorem** `ORDEM016.EquationOfTruth.distinguishing_verdict_eq` (proof elided · prova elidida)

> Equality of binary comparisons, not equality of numerical distances.

```lean
theorem distinguishing_verdict_eq (H : E →L[𝕜] E)
    (hH : IsSelfAdjoint H) (hpos : ∀ x, 0 ≤ RCLike.re ⟪x,H x⟫_𝕜)
    {Y : Type*} [TopologicalSpace Y] [T2Space Y] (l : E → Y) (hl : Continuous l)
    (hc : ∀ s, 0 ≤ s → ∀ x, l (T H s x) = l x)
    (hinj : Set.InjOn l (H.ker : Set E)) (x y : E) :
    verdict l x y = verdict (reading H) x y := …
```

**theorem** `ORDEM016.EquationOfTruth.T_add` (proof elided · prova elidida)

```lean
theorem T_add (H : E →L[𝕜] E) (s t : ℝ) : T H (s+t) = T H s * T H t := …
```

**theorem** `ORDEM016.EquationOfTruth.iterate_T_eq_nat_time` (proof elided · prova elidida)

```lean
theorem iterate_T_eq_nat_time (H : E →L[𝕜] E) (s : ℝ) (n : ℕ) (x : E) :
    (fun y => T H s y)^[n] x = T H ((n : ℝ)*s) x := …
```

**theorem** `ORDEM016.EquationOfTruth.single_time_conserved_iff_factors` (proof elided · prova elidida)

```lean
theorem single_time_conserved_iff_factors [FiniteDimensional 𝕜 E]
    (H : E →L[𝕜] E) (hH : IsSelfAdjoint H)
    (hpos : ∀ x, 0 ≤ RCLike.re ⟪x,H x⟫_𝕜)
    (s0 : ℝ) (hs0 : 0 < s0)
    {Y : Type*} [TopologicalSpace Y] [T2Space Y] (l : E → Y) (hl : Continuous l) :
    (∀ x, l (T H s0 x) = l x) ↔ ∀ x, l x = l (reading H x) := …
```

**theorem** `ORDEM016.EquationOfTruth.sampling_zero_conserves_every_reader` (proof elided · prova elidida)

```lean
theorem sampling_zero_conserves_every_reader (H : E →L[𝕜] E)
    {Y : Type*} (l : E → Y) (x : E) : l (T H 0 x) = l x := …
```

### `TGLExt.O16.TraceInfinityExtension_v3` · v375 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/TraceInfinityExtension_v3.lean)

**abbrev** `ChatgptAudit.TraceInfinity016.M`

```lean
abbrev M := Matrix (Fin 2) (Fin 2) ℝ
```

**def** `ChatgptAudit.TraceInfinity016.X`

```lean
def X : M := !![1,1;0,1]
```

**def** `ChatgptAudit.TraceInfinity016.P`

```lean
def P : M := !![1,0;0,0]
```

**def** `ChatgptAudit.TraceInfinity016.Positive`

```lean
def Positive (A : M) : Prop :=
  A.transpose = A ∧ ∀ v : Fin 2 → ℝ, 0 ≤ dotProduct v (A.mulVec v)
```

**def** `ChatgptAudit.TraceInfinity016.tau`

```lean
def tau (A : M) : ENNReal := by
  classical
  exact if Positive A then ENNReal.ofReal (Matrix.trace A) else ⊤
```

**theorem** `ChatgptAudit.TraceInfinity016.xp_eq_p` (proof elided · prova elidida)

```lean
theorem xp_eq_p : X * P = P := …
```

**theorem** `ChatgptAudit.TraceInfinity016.px_not_symmetric` (proof elided · prova elidida)

```lean
theorem px_not_symmetric : (P * X).transpose ≠ P * X := …
```

**theorem** `ChatgptAudit.TraceInfinity016.p_positive` (proof elided · prova elidida)

```lean
theorem p_positive : Positive P := …
```

**theorem** `ChatgptAudit.TraceInfinity016.tau_xp` (proof elided · prova elidida)

```lean
theorem tau_xp : tau (X*P) = 1 := …
```

**theorem** `ChatgptAudit.TraceInfinity016.tau_px` (proof elided · prova elidida)

```lean
theorem tau_px : tau (P*X) = ⊤ := …
```

**theorem** `ChatgptAudit.TraceInfinity016.infinity_extension_not_cyclic` (proof elided · prova elidida)

```lean
theorem infinity_extension_not_cyclic : ¬ ∀ A B : M, tau (A*B) = tau (B*A) := …
```

### `TGLExt.O16.TransverseCocycle_v3` · v375 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/TransverseCocycle_v3.lean)

**def** `ChatgptAudit.WignerRapidityMeasure016.screen`

```lean
def screen (y : MomentumCoordinates) (i : Fin 2) : Fin 4 → ℝ :=
  ![screenOne y, screenTwo y] i
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.screen_transverse` (proof elided · prova elidida)

```lean
theorem screen_transverse (y : MomentumCoordinates) (hy : y.1 ≠ 0) (i : Fin 2) :
    orbitPairing (screen y i) (shellMomentum 0 (rapidityChart 0 y)) = 0 := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.pairing_sub_right` (proof elided · prova elidida)

```lean
theorem pairing_sub_right (a b c : Fin 4 → ℝ) :
    orbitPairing a (b-c) = orbitPairing a b - orbitPairing a c := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.pairing_smul_right` (proof elided · prova elidida)

```lean
theorem pairing_smul_right (a b : Fin 4 → ℝ) (r : ℝ) :
    orbitPairing a (r • b) = r * orbitPairing a b := …
```

**def** `ChatgptAudit.WignerRapidityMeasure016.screenCoefficient`

```lean
def screenCoefficient (g : (Fin 4 → ℝ) →ₗ[ℝ] (Fin 4 → ℝ))
    (x y : MomentumCoordinates) (i j : Fin 2) : ℝ :=
  -orbitPairing (screen y i) (g (screen x j))
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.screenCoefficient_comp` (proof elided · prova elidida)

> The null remainder disappears in the next screen reading.  The actual
>     momentum transport and metric preservation are explicit, not inferred
>     from a name or from an abstract fiber isometry.

```lean
theorem screenCoefficient_comp
    (g h : (Fin 4 → ℝ) →ₗ[ℝ] (Fin 4 → ℝ))
    (x y z : MomentumCoordinates) (hx : x.1 ≠ 0) (hy : y.1 ≠ 0) (hz : z.1 ≠ 0)
    (hp : h (shellMomentum 0 (rapidityChart 0 x)) = shellMomentum 0 (rapidityChart 0 y))
    (gp : g (shellMomentum 0 (rapidityChart 0 y)) = shellMomentum 0 (rapidityChart 0 z))
    (hm : ∀ a b, orbitPairing (h a) (h b) = orbitPairing a b) (i j : Fin 2) :
    screenCoefficient (g.comp h) x z i j =
      screenCoefficient g y z i 0 * screenCoefficient h x y 0 j +
      screenCoefficient g y z i 1 * screenCoefficient h x y 1 j := …
```

### `TGLExt.O16.UVScope016_v3` · v375 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/UVScope016_v3.lean)

> A7.d — scope contracts only. The predicates below are NAMED INPUTS.
> This file neither defines a type-III factor analytically nor constructs a
> metric operator or a renormalized quantum theory. The final counterexample
> is propositional bookkeeping, not a physical model.

**structure** `ChatgptAudit.UVScope016.Problem`

```lean
structure Problem where
  Algebra : Type u
  Operator : Type v
  Metric : Type w
  zeroOperator : Operator
  isTypeIII1 : Algebra → Prop
  metricSymmetric : Metric → Prop
  commonDenseDomain : Metric → Prop
  covariance : Metric → Prop
  classicalLimit : Metric → Prop
  finiteBreuerCorner : Prop
  renormalizedAllOrders : Prop
  interactingQME : Prop
  matchesPhysicalPair : Prop
```

**structure** `ChatgptAudit.UVScope016.ZeroEffectiveHamiltonianRoute`

> Route A: zero effective Hamiltonian is supplied, not inferred from type III.

```lean
structure ZeroEffectiveHamiltonianRoute (P : Problem) where
  algebra : P.Algebra
  typeIII1 : P.isTypeIII1 algebra
  effectiveHamiltonian : P.Operator
  effectiveHamiltonian_zero : effectiveHamiltonian = P.zeroOperator
```

**structure** `ChatgptAudit.UVScope016.MetricOperatorRoute`

> Route B: an actual candidate and its domain/covariance data must be supplied.

```lean
structure MetricOperatorRoute (P : Problem) where
  metric : P.Metric
  symmetric : P.metricSymmetric metric
  domain : P.commonDenseDomain metric
  covariant : P.covariance metric
  classical : P.classicalLimit metric
```

**structure** `ChatgptAudit.UVScope016.Completion`

> These obligations are separate from BOTH route packages and corner finiteness.

```lean
structure Completion (P : Problem) : Prop where
  uv : P.renormalizedAllOrders
  qme : P.interactingQME
  physicalPair : P.matchesPhysicalPair
```

**theorem** `ChatgptAudit.UVScope016.completion_requires_uv` (proof elided · prova elidida)

```lean
theorem completion_requires_uv (P : Problem) (h : Completion P) :
    P.renormalizedAllOrders := …
```

**theorem** `ChatgptAudit.UVScope016.completion_requires_qme` (proof elided · prova elidida)

```lean
theorem completion_requires_qme (P : Problem) (h : Completion P) :
    P.interactingQME := …
```

**theorem** `ChatgptAudit.UVScope016.completion_requires_physical_pair` (proof elided · prova elidida)

```lean
theorem completion_requires_physical_pair (P : Problem) (h : Completion P) :
    P.matchesPhysicalPair := …
```

**theorem** `ChatgptAudit.UVScope016.unresolved_uv_blocks_completion` (proof elided · prova elidida)

```lean
theorem unresolved_uv_blocks_completion (P : Problem) (h : ¬ P.renormalizedAllOrders) :
    ¬ Completion P := …
```

**theorem** `ChatgptAudit.UVScope016.unresolved_qme_blocks_completion` (proof elided · prova elidida)

```lean
theorem unresolved_qme_blocks_completion (P : Problem) (h : ¬ P.interactingQME) :
    ¬ Completion P := …
```

**theorem** `ChatgptAudit.UVScope016.unresolved_pair_blocks_completion` (proof elided · prova elidida)

```lean
theorem unresolved_pair_blocks_completion (P : Problem) (h : ¬ P.matchesPhysicalPair) :
    ¬ Completion P := …
```

**theorem** `ChatgptAudit.UVScope016.completion_of_explicit_payments` (proof elided · prova elidida)

```lean
theorem completion_of_explicit_payments (P : Problem)
    (huv : P.renormalizedAllOrders) (hqme : P.interactingQME)
    (hp : P.matchesPhysicalPair) : Completion P := …
```

**def** `ChatgptAudit.UVScope016.missingUV`

```lean
def missingUV : Problem.{u, v, w} where
  Algebra := PUnit.{u+1}
  Operator := PUnit.{v+1}
  Metric := PUnit.{w+1}
  zeroOperator := PUnit.unit
  isTypeIII1 := fun _ => True
  metricSymmetric := fun _ => True
  commonDenseDomain := fun _ => True
  covariance := fun _ => True
  classicalLimit := fun _ => True
  finiteBreuerCorner := True
  renormalizedAllOrders := False
  interactingQME := False
  matchesPhysicalPair := False
```

**def** `ChatgptAudit.UVScope016.formalZeroRoute`

```lean
def formalZeroRoute : ZeroEffectiveHamiltonianRoute missingUV.{u, v, w} where
  algebra := PUnit.unit
  typeIII1 := True.intro
  effectiveHamiltonian := PUnit.unit
  effectiveHamiltonian_zero := rfl
```

**def** `ChatgptAudit.UVScope016.formalMetricRoute`

```lean
def formalMetricRoute : MetricOperatorRoute missingUV.{u, v, w} where
  metric := PUnit.unit
  symmetric := True.intro
  domain := True.intro
  covariant := True.intro
  classical := True.intro
```

**theorem** `ChatgptAudit.UVScope016.formal_routes_do_not_supply_completion` (proof elided · prova elidida)

```lean
theorem formal_routes_do_not_supply_completion :
    Nonempty (ZeroEffectiveHamiltonianRoute missingUV) ∧
    Nonempty (MetricOperatorRoute missingUV) ∧
    missingUV.finiteBreuerCorner ∧ ¬ Completion missingUV := …
```

**theorem** `ChatgptAudit.UVScope016.finite_corner_is_not_a_generic_uv_proof` (proof elided · prova elidida)

```lean
theorem finite_corner_is_not_a_generic_uv_proof :
    ¬ (∀ P : Problem, P.finiteBreuerCorner → P.renormalizedAllOrders) := …
```

**theorem** `ChatgptAudit.UVScope016.zero_route_is_not_a_generic_uv_proof` (proof elided · prova elidida)

```lean
theorem zero_route_is_not_a_generic_uv_proof :
    ¬ (∀ P : Problem, ZeroEffectiveHamiltonianRoute P → P.renormalizedAllOrders) := …
```

**theorem** `ChatgptAudit.UVScope016.metric_route_is_not_a_generic_uv_proof` (proof elided · prova elidida)

```lean
theorem metric_route_is_not_a_generic_uv_proof :
    ¬ (∀ P : Problem, MetricOperatorRoute P → P.renormalizedAllOrders) := …
```

### `TGLExt.O16.UnboundedGraphTransform_v2` · v375 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/UnboundedGraphTransform_v2.lean)

**def** `ChatgptAudit.UnboundedTransform016.ambientKernel`

> Kernel in the ambient Hilbert space, including actual domain membership.

```lean
def ambientKernel (D : H →ₗ.[ℂ] H) : Submodule ℂ H :=
  (LinearMap.ker D.toFun).map D.domain.subtype
```

**theorem** `ChatgptAudit.UnboundedTransform016.ambientKernel_mem` (proof elided · prova elidida)

```lean
theorem ambientKernel_mem (D : H →ₗ.[ℂ] H) (x : H) :
    x ∈ ambientKernel D ↔ ∃ u : D.domain, (u : H)=x ∧ D u=0 := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.graph_ambientKernel` (proof elided · prova elidida)

```lean
theorem graph_ambientKernel (A B : H →L[ℂ] H) (hAi : Function.Injective A)
    (hc : A*B=B*A) (hs : A*A+B*B=1) :
    ambientKernel (boundedGraphOperator A B hAi) = B.ker := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.graph_pair_energy` (proof elided · prova elidida)

```lean
theorem graph_pair_energy (A B : H →L[ℂ] H) (hA : IsSelfAdjoint A)
    (hB : IsSelfAdjoint B) (hs : A*A+B*B=1) (x : H) :
    ‖A x‖^2+‖B x‖^2=‖x‖^2 := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.graph_pair_preserves_orthogonal` (proof elided · prova elidida)

```lean
theorem graph_pair_preserves_orthogonal (A B : H →L[ℂ] H) (hA : IsSelfAdjoint A)
    (hc : A*B=B*A) (x : H) (hx : x ∈ B.kerᗮ) : A x ∈ B.kerᗮ := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.graph_transform_gap` (proof elided · prova elidida)

```lean
theorem graph_transform_gap (A B : H →L[ℂ] H) (hAi : Function.Injective A)
    (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B)
    (hc : A*B=B*A) (hs : A*A+B*B=1) (γ : ℝ) (hγ : 0 ≤ γ)
    (hgap : ∀ u : (boundedGraphOperator A B hAi).domain,
      (u : H) ∈ (ambientKernel (boundedGraphOperator A B hAi))ᗮ →
        γ*‖(u : H)‖ ≤ ‖boundedGraphOperator A B hAi u‖) :
    ∀ x ∈ B.kerᗮ, (γ/Real.sqrt (1+γ^2))*‖x‖ ≤ ‖B x‖ := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.graph_transform_contraction` (proof elided · prova elidida)

```lean
theorem graph_transform_contraction (A B : H →L[ℂ] H) (hA : IsSelfAdjoint A)
    (hB : IsSelfAdjoint B) (hs : A*A+B*B=1) (x : H) : ‖B x‖ ≤ ‖x‖ := …
```

### `TGLExt.O16.UnboundedTransformConstruction_v2` · v375 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/UnboundedTransformConstruction_v2.lean)

**def** `ChatgptAudit.UnboundedTransform016.normalizedInput`

```lean
def normalizedInput (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) : H →ₗ[ℂ] D.domain :=
  (CFC.sqrt (selfadjointSquareResolvent D hs)).toLinearMap.codRestrict D.domain (by
    intro x
    rw [← selfadjoint_normalizer_range D hs]
    exact ⟨x,rfl⟩)
```

**theorem** `ChatgptAudit.UnboundedTransform016.normalizedInput_coe` (proof elided · prova elidida)

```lean
theorem normalizedInput_coe (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) (x : H) :
    (normalizedInput D hs x : H)=CFC.sqrt (selfadjointSquareResolvent D hs) x := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.normalizedInput_image_norm` (proof elided · prova elidida)

```lean
theorem normalizedInput_image_norm (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) (x : H) :
    ‖D (normalizedInput D hs x)‖=‖CFC.sqrt (1-selfadjointSquareResolvent D hs) x‖ := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.normalizedInput_image_bound` (proof elided · prova elidida)

```lean
theorem normalizedInput_image_bound (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) (x : H) :
    ‖D (normalizedInput D hs x)‖ ≤ ‖x‖ := …
```

**def** `ChatgptAudit.UnboundedTransform016.unboundedTransform`

> The actual bounded transform of the given unbounded D.

```lean
def unboundedTransform (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) : H →L[ℂ] H :=
  (D.toFun.comp (normalizedInput D hs)).mkContinuous 1 (by
    intro x
    change ‖D (normalizedInput D hs x)‖ ≤ 1*‖x‖
    rw [one_mul]
    exact normalizedInput_image_bound D hs x)
```

**theorem** `ChatgptAudit.UnboundedTransform016.unboundedTransform_apply` (proof elided · prova elidida)

```lean
theorem unboundedTransform_apply (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) (x : H) :
    unboundedTransform D hs x=D (normalizedInput D hs x) := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.unboundedTransform_norm` (proof elided · prova elidida)

```lean
theorem unboundedTransform_norm (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) (x : H) :
    ‖unboundedTransform D hs x‖=‖CFC.sqrt (1-selfadjointSquareResolvent D hs) x‖ := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.unboundedTransform_contraction` (proof elided · prova elidida)

```lean
theorem unboundedTransform_contraction (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) (x : H) :
    ‖unboundedTransform D hs x‖≤‖x‖ := …
```

### `TGLExt.O16.UnboundedTransformEnergy` · v375 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/UnboundedTransformEnergy.lean)

**theorem** `ChatgptAudit.UnboundedTransform016.unboundedTransform_energy` (proof elided · prova elidida)

```lean
theorem unboundedTransform_energy (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) (x : H) :
    ‖CFC.sqrt (selfadjointSquareResolvent D hs) x‖^2 + ‖unboundedTransform D hs x‖^2=‖x‖^2 := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.unboundedTransform_lift` (proof elided · prova elidida)

```lean
theorem unboundedTransform_lift (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D)
    (u : D.domain) : ∃ x : H,
      CFC.sqrt (selfadjointSquareResolvent D hs) x=(u : H) ∧
      unboundedTransform D hs x=D u := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.unboundedTransform_attainment` (proof elided · prova elidida)

> An attained norm ratio transports through the actual full-domain lift.

```lean
theorem unboundedTransform_attainment (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D)
    (γ : ℝ) (hγ : 0 ≤ γ) (u : D.domain) (hu : ‖D u‖=γ*‖(u : H)‖) :
    ∃ x : H, CFC.sqrt (selfadjointSquareResolvent D hs) x=(u : H) ∧
      unboundedTransform D hs x=D u ∧
      ‖unboundedTransform D hs x‖=(γ/Real.sqrt (1+γ^2))*‖x‖ := …
```

### `TGLExt.O16.UnboundedTransformKernelGap_v3` · v375 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/UnboundedTransformKernelGap_v3.lean)

**theorem** `ChatgptAudit.UnboundedTransform016.sameSquare_ambientKernel` (proof elided · prova elidida)

```lean
theorem sameSquare_ambientKernel (D E Q : H →ₗ.[ℂ] H)
    (hd : IsSelfAdjoint D) (he : IsSelfAdjoint E)
    (hdq : partialOperatorSquare D=Q) (heq : partialOperatorSquare E=Q) :
    ambientKernel D=ambientKernel E := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.unboundedTransform_kernel` (proof elided · prova elidida)

```lean
theorem unboundedTransform_kernel (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) :
    (unboundedTransform D hs).ker=ambientKernel D := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.unboundedTransform_gap` (proof elided · prova elidida)

```lean
theorem unboundedTransform_gap (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D)
    (γ : ℝ) (hγ : 0 ≤ γ)
    (hgap : ∀ u : D.domain, (u : H) ∈ (ambientKernel D)ᗮ → γ*‖(u : H)‖ ≤ ‖D u‖) :
    ∀ x ∈ (unboundedTransform D hs).kerᗮ,
      (γ/Real.sqrt (1+γ^2))*‖x‖ ≤ ‖unboundedTransform D hs x‖ := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.unboundedTransform_pays_contract` (proof elided · prova elidida)

> Existence is now constructed for every given self-adjoint LinearPMap.

```lean
theorem unboundedTransform_pays_contract (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D) :
    BoundedTransformPreservesKernelAndGap D (unboundedTransform D hs) := …
```

### `TGLExt.O16.UnboundedTransformProjectionControl` · v375 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/UnboundedTransformProjectionControl.lean)

**theorem** `ChatgptAudit.UnboundedTransform016.unboundedTransform_strict_contraction` (proof elided · prova elidida)

> Strict on each nonzero vector; no uniform operator-norm gap below one is asserted.

```lean
theorem unboundedTransform_strict_contraction (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D)
    (x : H) (hx : x ≠ 0) : ‖unboundedTransform D hs x‖ < ‖x‖ := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.unboundedTransform_idempotent_only_zero` (proof elided · prova elidida)

```lean
theorem unboundedTransform_idempotent_only_zero (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D)
    (hi : unboundedTransform D hs * unboundedTransform D hs=unboundedTransform D hs) :
    unboundedTransform D hs=0 := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.unboundedTransform_ne_nonzero_idempotent` (proof elided · prova elidida)

> Equal kernels do not identify the transform with a nonzero projection.

```lean
theorem unboundedTransform_ne_nonzero_idempotent (D : H →ₗ.[ℂ] H) (hs : IsSelfAdjoint D)
    (P : H →L[ℂ] H) (hp : P*P=P) (hne : P ≠ 0) : unboundedTransform D hs ≠ P := …
```

### `TGLExt.O16.UnitMultiplierIdentity` · v375 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/UnitMultiplierIdentity.lean)

**def** `ChatgptAudit.UnitMultiplier016.unitWeight`

> The same Holder multiplication construction already used by
> ContinuousModularMultipliers, generalized to a measurable base and a complex fiber.

```lean
def unitWeight (μ : Measure X) (u : X → ℂ) (hu : Measurable u)
    (hn : ∀ x, ‖u x‖ = 1) : Lp ℂ ∞ μ :=
  (memLp_top_of_bound hu.aestronglyMeasurable 1
    (ae_of_all _ fun x => (hn x).le)).toLp u
```

**theorem** `ChatgptAudit.UnitMultiplier016.unitWeight_ae` (proof elided · prova elidida)

```lean
theorem unitWeight_ae (μ : Measure X) (u : X → ℂ) (hu : Measurable u)
    (hn : ∀ x, ‖u x‖ = 1) : unitWeight μ u hu hn =ᵐ[μ] u := …
```

**def** `ChatgptAudit.UnitMultiplier016.unitMultiplier`

```lean
def unitMultiplier (μ : Measure X) (u : X → ℂ) (hu : Measurable u)
    (hn : ∀ x, ‖u x‖ = 1) : Lp E 2 μ →L[ℂ] Lp E 2 μ :=
  (ContinuousLinearMap.lsmul ℂ ℂ).holderL μ ∞ 2 2 (unitWeight μ u hu hn)
```

**theorem** `ChatgptAudit.UnitMultiplier016.unitMultiplier_ae` (proof elided · prova elidida)

```lean
theorem unitMultiplier_ae (μ : Measure X) (u : X → ℂ) (hu : Measurable u)
    (hn : ∀ x, ‖u x‖ = 1) (f : Lp E 2 μ) :
    unitMultiplier μ u hu hn f =ᵐ[μ] fun x => u x • f x := …
```

**theorem** `ChatgptAudit.UnitMultiplier016.unitMultiplier_norm` (proof elided · prova elidida)

```lean
theorem unitMultiplier_norm (μ : Measure X) (u : X → ℂ) (hu : Measurable u)
    (hn : ∀ x, ‖u x‖ = 1) (f : Lp E 2 μ) :
    ‖unitMultiplier μ u hu hn f‖ = ‖f‖ := …
```

**theorem** `ChatgptAudit.UnitMultiplier016.scalar_action_identity_ae` (proof elided · prova elidida)

> Indicators on the countable finite-measure cover detect the multiplier.
> No pointwise conclusion is extracted from a measure-zero set.

```lean
theorem scalar_action_identity_ae [Nontrivial E] (μ : Measure X) [SigmaFinite μ]
    (u : X → ℂ)
    (h : ∀ f : Lp E 2 μ, (fun x => u x • f x) =ᵐ[μ] f) :
    u =ᵐ[μ] fun _ => 1 := …
```

**theorem** `ChatgptAudit.UnitMultiplier016.unitMultiplier_identity_iff` (proof elided · prova elidida)

```lean
theorem unitMultiplier_identity_iff [Nontrivial E] (μ : Measure X) [SigmaFinite μ]
    (u : X → ℂ) (hu : Measurable u) (hn : ∀ x, ‖u x‖ = 1) :
    (∀ f : Lp E 2 μ, unitMultiplier μ u hu hn f = f) ↔
      u =ᵐ[μ] fun _ => 1 := …
```

### `TGLExt.O16.VectorRapiditySpectrum` · v375 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/VectorRapiditySpectrum.lean)

**def** `ChatgptAudit.WignerRapidity016.rapidityShift`

```lean
def rapidityShift (s : ℝ) :
    Lp E 2 (volume : Measure ℝ) →ₗᵢ[ℂ] Lp E 2 (volume : Measure ℝ) :=
  Lp.compMeasurePreservingₗᵢ ℂ (fun x : ℝ => x + -s)
    (measurePreserving_add_right volume (-s))
```

**theorem** `ChatgptAudit.WignerRapidity016.rapidityShift_ae` (proof elided · prova elidida)

```lean
theorem rapidityShift_ae (s : ℝ) (f : Lp E 2 (volume : Measure ℝ)) :
    rapidityShift s f =ᵐ[volume] fun x => f (x + -s) := …
```

**theorem** `ChatgptAudit.WignerRapidity016.rapidityShift_no_eigen` (proof elided · prova elidida)

```lean
theorem rapidityShift_no_eigen (f : Lp E 2 (volume : Measure ℝ)) (h : ∀ s : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧ rapidityShift s f = c • f) : f = 0 := …
```

### `TGLExt.O16.WedgeDraggedFrame_v6` · v375 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/WedgeDraggedFrame_v6.lean)

**def** `ChatgptAudit.WignerGeometry016.wedgeFrame`

> A polynomial regional frame. It does not choose the physical pair W,R.

```lean
def wedgeFrame (x : Fin 4 → ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![x 1, x 0, 0, 0; x 0, x 1, 0, 0; 0, 0, 1, 0; 0, 0, 0, 1]
```

**theorem** `ChatgptAudit.WignerGeometry016.wedgeFrame_smooth` (proof elided · prova elidida)

```lean
theorem wedgeFrame_smooth (i j : Fin 4) :
    ContDiff ℝ (⊤ : ℕ∞) (fun x => wedgeFrame x i j) := …
```

**theorem** `ChatgptAudit.WignerGeometry016.wedgeFrame_det` (proof elided · prova elidida)

```lean
theorem wedgeFrame_det (x : Fin 4 → ℝ) :
    (wedgeFrame x).det = x 1 ^ 2 - x 0 ^ 2 := …
```

**theorem** `ChatgptAudit.WignerGeometry016.wedgeFrame_det_pos` (proof elided · prova elidida)

```lean
theorem wedgeFrame_det_pos (x : Fin 4 → ℝ) (hx : x ∈ rightWedge) :
    0 < (wedgeFrame x).det := …
```

**theorem** `ChatgptAudit.WignerGeometry016.wedgeFrame_det_unit` (proof elided · prova elidida)

```lean
theorem wedgeFrame_det_unit (x : Fin 4 → ℝ) (hx : x ∈ rightWedge) :
    IsUnit (wedgeFrame x).det := …
```

**theorem** `ChatgptAudit.WignerGeometry016.wedgeFrame_dragged` (proof elided · prova elidida)

```lean
theorem wedgeFrame_dragged (s : ℝ) (x : Fin 4 → ℝ) :
    wedgeFrame (wedgeBoostMap s x) = boostMat s * wedgeFrame x := …
```

**theorem** `ChatgptAudit.WignerGeometry016.wedgeFrame_fiducial` (proof elided · prova elidida)

```lean
theorem wedgeFrame_fiducial (k : ℝ) (hk : 0 < k) (x : Fin 4 → ℝ) :
    ∃ c : ℝ, 0 < c ∧ (fun i => wedgeFrame x i 0) = c • killingField k x := …
```

**theorem** `ChatgptAudit.WignerGeometry016.killing_boost_covariant` (proof elided · prova elidida)

```lean
theorem killing_boost_covariant (k s : ℝ) (x : Fin 4 → ℝ) :
    killingField k (wedgeBoostMap s x) = wedgeBoostMap s (killingField k x) := …
```

### `TGLExt.O16.WeightControls_v2` · v375 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/WeightControls_v2.lean)

**theorem** `ORDEM016.Photon.WeightControls.massless_scalar_rejected` (proof elided · prova elidida)

```lean
theorem massless_scalar_rejected (W : TGLSpecificAQFTWitness)
    (hm : W.m=0) (hh : W.helicity=0) : False := …
```

**theorem** `ORDEM016.Photon.WeightControls.photon_plus_weight` (proof elided · prova elidida)

> Admission of these spectral values is not existence of a photon AQFT net.

```lean
theorem photon_plus_weight : (0 : ℝ)<0 ∨ (1 : ℤ)≠0 := …
```

**theorem** `ORDEM016.Photon.WeightControls.photon_minus_weight` (proof elided · prova elidida)

```lean
theorem photon_minus_weight : (0 : ℝ)<0 ∨ (-1 : ℤ)≠0 := …
```

**theorem** `ORDEM016.Photon.WeightControls.massless_requires_nonzero_helicity` (proof elided · prova elidida)

```lean
theorem massless_requires_nonzero_helicity (W : TGLSpecificAQFTWitness) (hm : W.m=0) :
    W.helicity≠0 := …
```

**theorem** `ORDEM016.Photon.WeightControls.disjunction_alone_allows_negative_mass` (proof elided · prova elidida)

> Exact scope diagnostic: the requested disjunction alone does not prohibit
> negative mass in a nonzero-helicity sector. No physical witness is asserted.

```lean
theorem disjunction_alone_allows_negative_mass :
    (0 : ℝ)< -1 ∨ (1 : ℤ)≠0 := …
```

