<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 94 of 138 · parte 94 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_093.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_095.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.F1Fecho394.GaussianResolventAverageR6` · v406 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GaussianResolventAverageR6.lean)

> The real Gaussian average is the spectral regularizer of the actual
> resolvent group. Equality is proved on the dense damped range, then on H.
> This is an operator theorem, not a new assumption about the weight GNS.

**instance** `(instance)`

```lean
local instance : Module ℝ (H→L[ℂ]H) := Module.restrictScalars ℝ ℂ _
```

**def** `F1Fecho.GaussianResolventAverage.average`

```lean
def average (c:ℝ) : H→L[ℂ]H := StrongUnitaryAverage.average
  (fun t=>resolventImaginaryPower R hR h1 hi hj (c*t))
  (fun x=>(resolventImaginaryPower_strongly_continuous R hR h1 hi hj x).comp
    (continuous_const.mul continuous_id)) gaussianWeight gaussianWeight_integrable
```

**theorem** `F1Fecho.GaussianResolventAverage.average_apply` (proof elided · prova elidida)

```lean
theorem average_apply (c:ℝ) (x:H) : average R hR h1 hi hj c x=
    ∫t:ℝ,gaussianWeight t • resolventImaginaryPower R hR h1 hi hj (c*t) x := …
```

**theorem** `F1Fecho.GaussianResolventAverage.weighted_phase_operator` (proof elided · prova elidida)

```lean
theorem weighted_phase_operator (c:ℝ) (hc:c≠0) :
    (∫t:ℝ,(gaussianWeight t:ℂ) • resolventPhaseOperator R (c*t))=
      spectral R (c^2/4) * resolventDampingOperator R := …
```

**theorem** `F1Fecho.GaussianResolventAverage.average_damping` (proof elided · prova elidida)

```lean
theorem average_damping (c:ℝ) (hc:c≠0) (x:H) :
    average R hR h1 hi hj c (resolventDampingOperator R x)=
      spectral R (c^2/4) (resolventDampingOperator R x) := …
```

**theorem** `F1Fecho.GaussianResolventAverage.average_eq_spectral` (proof elided · prova elidida)

```lean
theorem average_eq_spectral (c:ℝ) (hc:c≠0) :
    average R hR h1 hi hj c=spectral R (c^2/4) := …
```

**theorem** `F1Fecho.GaussianResolventAverage.average_root_domain` (proof elided · prova elidida)

```lean
theorem average_root_domain (c:ℝ) (hc:c≠0) (x:H) :
    ∃y,(average R hR h1 hi hj c x,y)∈(resolventSquareRoot R hR hi).graph := …
```

**def** `F1Fecho.GaussianResolventAverage.scale`

```lean
def scale (n:ℕ):ℝ:=1/((n:ℝ)+1)
```

**theorem** `F1Fecho.GaussianResolventAverage.scale_ne_zero` (proof elided · prova elidida)

```lean
theorem scale_ne_zero (n:ℕ) : scale n≠0 := …
```

**theorem** `F1Fecho.GaussianResolventAverage.average_tendsto` (proof elided · prova elidida)

```lean
theorem average_tendsto (x:H) :
    Tendsto (fun n:ℕ=>average R hR h1 hi hj (scale n) x) atTop (𝓝 x) := …
```

### `TGLExt.F1Fecho394.GaussianResolventRegularizerR4` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GaussianResolventRegularizerR4.lean)

> Concrete Gaussian averaging of the resolvent modular group, including
> its range in the positive root domain. The GNS graph is not an input here.

**instance** `(instance)`

```lean
local instance : Module ℝ (H→L[ℂ]H) := Module.restrictScalars ℝ ℂ _
```

**def** `F1Fecho.GaussianResolventRegularizer.spectral`

```lean
def spectral (R:H→L[ℂ]H) (b:ℝ) : H→L[ℂ]H := cfc (gaussianSymbol b) R
```

**theorem** `F1Fecho.GaussianResolventRegularizer.spectral_factor` (proof elided · prova elidida)

```lean
theorem spectral_factor (R:H→L[ℂ]H) (hR:0≤R) (h1:R≤1) (b:ℝ) (hb:0<b) :
    spectral R b=R*cfc (gaussianRangeFactor b) R := …
```

**theorem** `F1Fecho.GaussianResolventRegularizer.spectral_root_domain` (proof elided · prova elidida)

```lean
theorem spectral_root_domain (R:H→L[ℂ]H) (hR:0≤R) (h1:R≤1)
    (hi:Function.Injective R) (b:ℝ) (hb:0<b) (x:H) :
    ∃y,(spectral R b x,y)∈(resolventSquareRoot R hR hi).graph := …
```

**theorem** `F1Fecho.GaussianResolventRegularizer.gaussian_phase_integral` (proof elided · prova elidida)

```lean
theorem gaussian_phase_integral (c x:ℝ) :
    (∫t:ℝ,(gaussianWeight t:ℂ)*resolventPhaseFunction (c*t) x)=
      (resolventDamping x:ℂ)*(gaussianSymbol (c^2/4) x:ℂ) := …
```

### `TGLExt.F1Fecho394.GaussianResolventSymbolR2` · v406 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GaussianResolventSymbolR2.lean)

> Continuous Gaussian spectral multipliers on the compact resolvent
> coordinate; their range factors through R, with endpoint zero proved.

**def** `F1Fecho.GaussianLogScalar.gaussianSymbol`

```lean
def gaussianSymbol (b:ℝ) : ℝ→ℝ := compactify (fun l=>Real.exp (-b*l^2))
```

**def** `F1Fecho.GaussianLogScalar.gaussianRangeFactor`

```lean
def gaussianRangeFactor (b:ℝ) : ℝ→ℝ :=
  compactify (fun l=>Real.exp (-b*l^2)+Real.exp (-b*l^2+l))
```

**theorem** `F1Fecho.GaussianLogScalar.gaussianSymbol_continuous` (proof elided · prova elidida)

```lean
theorem gaussianSymbol_continuous (b:ℝ) (hb:0<b) : Continuous (gaussianSymbol b) := …
```

**theorem** `F1Fecho.GaussianLogScalar.gaussianRangeFactor_continuous` (proof elided · prova elidida)

```lean
theorem gaussianRangeFactor_continuous (b:ℝ) (hb:0<b) : Continuous (gaussianRangeFactor b) := …
```

**theorem** `F1Fecho.GaussianLogScalar.gaussianSymbol_nonneg` (proof elided · prova elidida)

```lean
theorem gaussianSymbol_nonneg (b x:ℝ) : 0≤gaussianSymbol b x := …
```

**theorem** `F1Fecho.GaussianLogScalar.gaussianSymbol_le_one` (proof elided · prova elidida)

```lean
theorem gaussianSymbol_le_one (b:ℝ) (hb:0≤b) (x:ℝ) : gaussianSymbol b x≤1 := …
```

**theorem** `F1Fecho.GaussianLogScalar.gaussianSymbol_factors` (proof elided · prova elidida)

```lean
theorem gaussianSymbol_factors (b x:ℝ) (hx:x∈Set.Icc (0:ℝ) 1) :
    gaussianSymbol b x=x*gaussianRangeFactor b x := …
```

### `TGLExt.F1Fecho394.GeneralCutoffAverageCommutationR1` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralCutoffAverageCommutationR1.lean)

**theorem** `F1Fecho.RegularPositiveFlow.hilbertPositiveSqrt_commutes` (proof elided · prova elidida)

```lean
private theorem hilbertPositiveSqrt_commutes {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (A B : H →L[ℂ] H) (h : Commute A B) :
    Commute (hilbertPositiveSqrt A) B := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularSpectralResolvent_commutes_regular` (proof elided · prova elidida)

> The resolvent and regular group commute in their original realization.

```lean
theorem regularSpectralResolvent_commutes_regular (Q : F1Fecho.RegularCovariantCore.UnitaryFlow H) (t : ℝ) :
    Commute (regularSpectralResolvent Q) (RegularCovariantCore.regularUnitary Q t) := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularInverseCutoffSqrt_commutes_regular` (proof elided · prova elidida)

> The SAME positive square root of the existing cut commutes with the group.

```lean
theorem regularInverseCutoffSqrt_commutes_regular (Q : F1Fecho.RegularCovariantCore.UnitaryFlow H)
    (ε : ℝ) (hε : 0 < ε) (t : ℝ) :
    Commute (hilbertPositiveSqrt (regularInverseGeneratorCutoff Q ε))
      (RegularCovariantCore.regularUnitary Q t) := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularInverseCutoffSqrt_commutes_average` (proof elided · prova elidida)

> Integration preserves this proved commutation for every averaging interval.

```lean
theorem regularInverseCutoffSqrt_commutes_average (Q : F1Fecho.RegularCovariantCore.UnitaryFlow H)
    (ε : ℝ) (hε : 0 < ε) (δ : ℝ) :
    Commute (hilbertPositiveSqrt (regularInverseGeneratorCutoff Q ε))
      (RegularCoreAverage.regularAverage Q δ) := …
```

### `TGLExt.F1Fecho394.GeneralDampedPhaseBalanceR1` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralDampedPhaseBalanceR1.lean)

> Public generic reuse of the three already-proved v351 phase-balance
> lemmas. The concrete GNS consumer must prove the phase intertwining and
> commutation premises; they are not manufactured by this generic theorem.

**theorem** `F1Fecho.ModularCutBalance.damped_phase_scalar_balance` (proof elided · prova elidida)

> Endpoint-safe scalar consumer of the previously proved frequency separation.
> This scalar calculation alone does not assert the original operator balance.

```lean
theorem damped_phase_scalar_balance (r a b : ℝ)
    (hr : r ∈ Set.Icc 0 1) (ha : a ∈ Set.Icc 0 1) (hb : b ∈ Set.Icc 0 1)
    (hphase : ∀ t : ℝ,
      resolventPhaseFunction t r * (resolventDamping a : ℂ) * (resolventDamping b : ℂ) =
      (resolventDamping r : ℂ) * resolventPhaseFunction t a * resolventPhaseFunction (-t) b) :
    (resolventDamping r * resolventDamping a * resolventDamping b) *
      ((1-r)*a*(1-b)-r*(1-a)*b) = 0 := …
```

**theorem** `F1Fecho.ModularCutBalance.damped_phase_commutative_balance` (proof elided · prova elidida)

```lean
theorem damped_phase_commutative_balance {C : Type*} [CommCStarAlgebra C]
    [ContinuousFunctionalCalculus ℂ C IsStarNormal]
    [PartialOrder C] [StarOrderedRing C] (T A B : C)
    (hT : T ∈ Set.Icc 0 1) (hA : A ∈ Set.Icc 0 1) (hB : B ∈ Set.Icc 0 1)
    (hphase : ∀ t : ℝ,
      cfc (fun z : ℂ => resolventPhaseFunction t z.re) T * (A*(1-A)) * (B*(1-B)) =
      (T*(1-T)) * cfc (fun z : ℂ => resolventPhaseFunction t z.re) A *
        cfc (fun z : ℂ => resolventPhaseFunction (-t) z.re) B) :
    ((T*(1-T))*(A*(1-A))*(B*(1-B))) * ((1-T)*A*(1-B)-T*(1-A)*B) = 0 := …
```

**theorem** `F1Fecho.ModularCutBalance.damped_phase_operator_balance` (proof elided · prova elidida)

```lean
theorem damped_phase_operator_balance {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (T A B : H →L[ℂ] H)
    (hT : T ∈ Set.Icc 0 1) (hA : A ∈ Set.Icc 0 1) (hB : B ∈ Set.Icc 0 1)
    (hTA : Commute T A) (hTB : Commute T B) (hAB : Commute A B)
    (hiT : Function.Injective T) (hjT : Function.Injective (1-T : H →L[ℂ] H))
    (hiA : Function.Injective A) (hjA : Function.Injective (1-A : H →L[ℂ] H))
    (hiB : Function.Injective B) (hjB : Function.Injective (1-B : H →L[ℂ] H))
    (hphase : ∀ t : ℝ,
      resolventPhaseOperator T t * resolventDampingOperator A * resolventDampingOperator B =
      resolventDampingOperator T * resolventPhaseOperator A t * resolventPhaseOperator B (-t)) :
    (1-T)*A*(1-B) = T*(1-A)*B := …
```

### `TGLExt.F1Fecho394.GeneralGNSVectorInjectivityR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralGNSVectorInjectivityR1.lean)

> Injectivity of a concrete operator survives the actual dual-orbit GNS representation. This reuses the coordinate proof incorporated in v393 and does not assume injectivity of an abstract representation on vectors.

**theorem** `F1Fecho.RegularScalarGNSRepresentation.representation_vector_injective` (proof elided · prova elidida)

```lean
theorem representation_vector_injective (D : F1Fecho.RegularScalarGNS.Context H)
    (a : D.algebra.toStarSubalgebra) (ha : Function.Injective a.val) :
    Function.Injective (scalarGNSRepresentation D a) := …
```

### `TGLExt.F1Fecho394.GeneralInverseAdditivityR3` · v406 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralInverseAdditivityR3.lean)

> Comparison extends from the existing finite-square ideal by the actual
> regular averages. Additivity of the inverse supremum consumes regulator
> antitonicity explicitly; it is not inferred from an arbitrary supremum.

**theorem** `F1Fecho.RegularInverseWeight.perturbed_comparison_all_squares` (proof elided · prova elidida)

```lean
theorem perturbed_comparison_all_squares
    (b c:(RegularCovariantCore.core B M).toStarSubalgebra)
    (hbe:∀d:ℝ,Commute b.val (RegularCoreAverage.regularAverage B d))
    (hce:∀d:ℝ,Commute c.val (RegularCoreAverage.regularAverage B d))
    (hfinite:∀A:(RegularCovariantCore.core B M).toStarSubalgebra,
      HasFiniteDualSquare A.val →
      dualQuadraticIntegral (star b.val*(star A.val*A.val)*b.val) zeta ≤
        dualQuadraticIntegral (star c.val*(star A.val*A.val)*c.val) zeta)
    (A:(RegularCovariantCore.core B M).toStarSubalgebra) :
    dualQuadraticIntegral (star b.val*(star A.val*A.val)*b.val) zeta ≤
      dualQuadraticIntegral (star c.val*(star A.val*A.val)*c.val) zeta := …
```

**theorem** `F1Fecho.RegularInverseWeight.core_positive_square_source` (proof elided · prova elidida)

```lean
private theorem core_positive_square_source {E:Type} [NormedAddCommGroup E]
    [InnerProductSpace ℂ E] [CompleteSpace E]
    (N:VonNeumannAlgebra E) (X:N.toStarSubalgebra)
    (hX:0≤X.val) : ∃a:N.toStarSubalgebra, star a.val*a.val=X.val := …
```

**theorem** `F1Fecho.RegularInverseWeight.perturbed_comparison_all_positive` (proof elided · prova elidida)

```lean
theorem perturbed_comparison_all_positive
    (b c:(RegularCovariantCore.core B M).toStarSubalgebra)
    (hbe:∀d:ℝ,Commute b.val (RegularCoreAverage.regularAverage B d))
    (hce:∀d:ℝ,Commute c.val (RegularCoreAverage.regularAverage B d))
    (hfinite:∀A:(RegularCovariantCore.core B M).toStarSubalgebra,
      HasFiniteDualSquare A.val →
      dualQuadraticIntegral (star b.val*(star A.val*A.val)*b.val) zeta ≤
        dualQuadraticIntegral (star c.val*(star A.val*A.val)*c.val) zeta)
    (X:(RegularCovariantCore.core B M).toStarSubalgebra) (hX:0≤X.val):
    dualQuadraticIntegral (star b.val*X.val*b.val) zeta ≤
      dualQuadraticIntegral (star c.val*X.val*c.val) zeta := …
```

**theorem** `F1Fecho.RegularInverseWeight.inverseSupremum_add_of_antitone` (proof elided · prova elidida)

```lean
theorem inverseSupremum_add_of_antitone
    (X Y:RegularHilbert H→L[ℂ]RegularHilbert H) (hX:0≤X) (hY:0≤Y)
    (hx:∀e d:PositiveRegulator,e.val≤d.val→cutoffWeight B zeta d.val X≤cutoffWeight B zeta e.val X)
    (hy:∀e d:PositiveRegulator,e.val≤d.val→cutoffWeight B zeta d.val Y≤cutoffWeight B zeta e.val Y):
    inverseSupremum B zeta (X+Y)=inverseSupremum B zeta X+inverseSupremum B zeta Y := …
```

**theorem** `F1Fecho.RegularInverseWeight.cutoff_sequence_mono_of_antitone` (proof elided · prova elidida)

```lean
theorem cutoff_sequence_mono_of_antitone
    (X:RegularHilbert H→L[ℂ]RegularHilbert H)
    (hx:∀e d:PositiveRegulator,e.val≤d.val→cutoffWeight B zeta d.val X≤cutoffWeight B zeta e.val X):
    Monotone (fun n:ℕ=>cutoffWeight B zeta (1/((n:ℝ)+1)) X) := …
```

**theorem** `F1Fecho.RegularInverseWeight.inverseSupremum_preserves_positive_isLUB` (proof elided · prova elidida)

```lean
theorem inverseSupremum_preserves_positive_isLUB
    (A:ι→RegularHilbert H→L[ℂ]RegularHilbert H)
    (S:RegularHilbert H→L[ℂ]RegularHilbert H)
    (hpos:∀i,0≤A i) (hmono:Monotone A) (hS:IsLUB (Set.range A) S) :
    inverseSupremum B zeta S=⨆i,inverseSupremum B zeta (A i) := …
```

**theorem** `F1Fecho.RegularInverseWeight.inverseSupremum_preserves_internal_isLUB` (proof elided · prova elidida)

```lean
theorem inverseSupremum_preserves_internal_isLUB
    (N:VonNeumannAlgebra (RegularHilbert H))
    (A:ι→N.toStarSubalgebra) (S:N.toStarSubalgebra)
    (hpos:∀i,0≤A i) (hmono:Monotone A) (hS:IsLUB (Set.range A) S) :
    inverseSupremum B zeta S.val=⨆i,inverseSupremum B zeta (A i).val := …
```

### `TGLExt.F1Fecho394.GeneralInverseCutoffWeightR3` · v406 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralInverseCutoffWeightR3.lean)

> Actual inverse-generator perturbations of the dual integral, on any
> regular representation. Laws are asserted on the positive cone; this module
> constructs no trace, no total cyclic extension, and no monotone supremum.

**abbrev** `F1Fecho.RegularInverseWeight.cutoff`

```lean
abbrev cutoff (epsilon:ℝ) := RegularPositiveFlow.regularInverseGeneratorCutoff B epsilon
```

**def** `F1Fecho.RegularInverseWeight.cutoffWeight`

```lean
def cutoffWeight (zeta:RegularHilbert H) (epsilon:ℝ)
    (X:RegularHilbert H→L[ℂ]RegularHilbert H) : ℝ≥0∞ :=
  dualQuadraticIntegral (star (hilbertPositiveSqrt (cutoff B epsilon))*X*
    hilbertPositiveSqrt (cutoff B epsilon)) zeta
```

**theorem** `F1Fecho.RegularInverseWeight.cutoffWeight_zero` (proof elided · prova elidida)

```lean
theorem cutoffWeight_zero (zeta:RegularHilbert H) (epsilon:ℝ) :
    cutoffWeight B zeta epsilon 0=0 := …
```

**theorem** `F1Fecho.RegularInverseWeight.cutoffWeight_add` (proof elided · prova elidida)

```lean
theorem cutoffWeight_add (zeta:RegularHilbert H) (epsilon:ℝ)
    (X Y:RegularHilbert H→L[ℂ]RegularHilbert H) (hX:0≤X) (hY:0≤Y) :
    cutoffWeight B zeta epsilon (X+Y)=cutoffWeight B zeta epsilon X+cutoffWeight B zeta epsilon Y := …
```

**theorem** `F1Fecho.RegularInverseWeight.cutoffWeight_scale` (proof elided · prova elidida)

```lean
theorem cutoffWeight_scale (zeta:RegularHilbert H) (epsilon:ℝ) (r:ℝ≥0)
    (X:RegularHilbert H→L[ℂ]RegularHilbert H) :
    cutoffWeight B zeta epsilon ((r:ℝ) • X)=(r:ℝ≥0∞)*cutoffWeight B zeta epsilon X := …
```

**theorem** `F1Fecho.RegularInverseWeight.cutoffWeight_mono` (proof elided · prova elidida)

```lean
theorem cutoffWeight_mono (zeta:RegularHilbert H) (epsilon:ℝ)
    (X Y:RegularHilbert H→L[ℂ]RegularHilbert H) (hXY:X≤Y) :
    cutoffWeight B zeta epsilon X≤cutoffWeight B zeta epsilon Y := …
```

**theorem** `F1Fecho.RegularInverseWeight.cutoffWeight_normal` (proof elided · prova elidida)

```lean
theorem cutoffWeight_normal (zeta:RegularHilbert H) (epsilon:ℝ)
    {i:Type*} [Preorder i] [IsDirectedOrder i] [Nonempty i]
    (A:i→RegularHilbert H→L[ℂ]RegularHilbert H)
    (S:RegularHilbert H→L[ℂ]RegularHilbert H)
    (hpos:∀j,0≤A j) (hmono:Monotone A)
    (hlim:∀v,Tendsto (fun j=>A j v) atTop (𝓝 (S v))) :
    cutoffWeight B zeta epsilon S=⨆j,cutoffWeight B zeta epsilon (A j) := …
```

**theorem** `F1Fecho.RegularInverseWeight.hilbertPositiveSqrt_transport` (proof elided · prova elidida)

```lean
theorem hilbertPositiveSqrt_transport {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (f : (H →L[ℂ] H) ≃⋆ₐ[ℂ] (H →L[ℂ] H))
    (A B : H →L[ℂ] H) (r : ℝ) (hA : 0 ≤ A) (hB : 0 ≤ B)
    (hr : 0 ≤ r) (hf : f A = (r : ℂ) • B) :
    f (hilbertPositiveSqrt A) = (Real.sqrt r : ℂ) • hilbertPositiveSqrt B := …
```

**theorem** `F1Fecho.RegularInverseWeight.cutoffSqrt_dual` (proof elided · prova elidida)

```lean
theorem cutoffSqrt_dual (epsilon:ℝ) (he:0<epsilon) (s:ℝ) :
    dualAmbient s (hilbertPositiveSqrt (cutoff B epsilon))=
      (Real.sqrt (Real.exp s):ℂ) • hilbertPositiveSqrt (cutoff B (epsilon*Real.exp s)) := …
```

**theorem** `F1Fecho.RegularInverseWeight.cutoffWeight_dual` (proof elided · prova elidida)

```lean
theorem cutoffWeight_dual (zeta:RegularHilbert H) (epsilon:ℝ) (he:0<epsilon)
    (s:ℝ) (X:RegularHilbert H→L[ℂ]RegularHilbert H) :
    cutoffWeight B zeta epsilon (dualAmbient s X)=
      ENNReal.ofReal (Real.exp (-s))*cutoffWeight B zeta (epsilon*Real.exp (-s)) X := …
```

### `TGLExt.F1Fecho394.GeneralInverseFiniteApproximationR1` · v406 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralInverseFiniteApproximationR1.lean)

> Traciality reduces to the existing finite star core for the SAME inverse
> supremum. Regular averages decrease both square values; Fatou gives extension.
> The remaining finite-core tracial equality is an explicit obligation, not proved
> by this reduction. The vacuum-fixed hypothesis is consumed in the weight bound.

**theorem** `F1Fecho.RegularInverseWeight.dualSquare_eq_iSup_averages` (proof elided · prova elidida)

> The full dual square value is recovered from the same one-sided regular
> averages. They need not be a monotone sequence: strong Fatou and the actual
> right-contraction bound provide the two inequalities.

```lean
theorem dualSquare_eq_iSup_averages
    (A:(RegularCovariantCore.core B M).toStarSubalgebra) :
    dualQuadraticIntegral (star A.val*A.val) zeta =
      ⨆n:ℕ,dualQuadraticIntegral
        (star (A.val*RegularCoreAverage.regularAverage B (1/((n:ℝ)+1)))*
          (A.val*RegularCoreAverage.regularAverage B (1/((n:ℝ)+1)))) zeta := …
```

**theorem** `F1Fecho.RegularInverseWeight.cutoffWeight_right_average_le` (proof elided · prova elidida)

```lean
theorem cutoffWeight_right_average_le
    (A:(RegularCovariantCore.core B M).toStarSubalgebra) (e:ℝ) (he:0<e) (d:ℝ) :
    cutoffWeight B zeta e (star (A.val*RegularCoreAverage.regularAverage B d)*
      (A.val*RegularCoreAverage.regularAverage B d)) ≤ cutoffWeight B zeta e (star A.val*A.val) := …
```

**theorem** `F1Fecho.RegularInverseWeight.inverseSupremum_right_average_le` (proof elided · prova elidida)

```lean
theorem inverseSupremum_right_average_le
    (A:(RegularCovariantCore.core B M).toStarSubalgebra) (d:ℝ) :
    inverseSupremum B zeta (star (A.val*RegularCoreAverage.regularAverage B d)*
      (A.val*RegularCoreAverage.regularAverage B d)) ≤ inverseSupremum B zeta (star A.val*A.val) := …
```

**theorem** `F1Fecho.RegularInverseWeight.star_norm_le_one` (proof elided · prova elidida)

```lean
private theorem star_norm_le_one {E:Type}
    [NormedAddCommGroup E] [InnerProductSpace ℂ E] [CompleteSpace E]
    (c:E→L[ℂ]E) (hc:‖c‖≤1) : ‖star c‖≤1 := …
```

**theorem** `F1Fecho.RegularInverseWeight.contraction_left_square` (proof elided · prova elidida)

```lean
theorem contraction_left_square {E:Type}
    [NormedAddCommGroup E] [InnerProductSpace ℂ E] [CompleteSpace E]
    (c a:E→L[ℂ]E) (hc:‖c‖≤1) : star (c*a)*(c*a)≤ star a*a := …
```

**theorem** `F1Fecho.RegularInverseWeight.inverseSupremum_sandwich_le` (proof elided · prova elidida)

```lean
theorem inverseSupremum_sandwich_le
    (A:(RegularCovariantCore.core B M).toStarSubalgebra) (d:ℝ) :
    inverseSupremum B zeta (star (RegularFiniteStarCore.regularSandwich B M A d).val*
      (RegularFiniteStarCore.regularSandwich B M A d).val) ≤
        inverseSupremum B zeta (star A.val*A.val) := …
```

**theorem** `F1Fecho.RegularInverseWeight.inverseSupremum_tracial_iff_core` (proof elided · prova elidida)

```lean
theorem inverseSupremum_tracial_iff_core :
    (∀A:(RegularCovariantCore.core B M).toStarSubalgebra,
      inverseSupremum B zeta (star A.val*A.val)=inverseSupremum B zeta (A.val*star A.val)) ↔
    (∀A:(RegularCovariantCore.core B M).toStarSubalgebra,
      A∈RegularFiniteStarCore.finiteDualStarCore B M →
      inverseSupremum B zeta (star A.val*A.val)=inverseSupremum B zeta (A.val*star A.val)) := …
```

**theorem** `F1Fecho.RegularInverseWeight.square_norm_bound` (proof elided · prova elidida)

```lean
private theorem square_norm_bound {E:Type} [NormedAddCommGroup E]
    [InnerProductSpace ℂ E] [CompleteSpace E] (a:E→L[ℂ]E) :
    star a*a ≤ (‖a‖^2:ℝ) • (1:E→L[ℂ]E) := …
```

**theorem** `F1Fecho.RegularInverseWeight.compressed_square_bound` (proof elided · prova elidida)

```lean
private theorem compressed_square_bound {E:Type} [NormedAddCommGroup E]
    [InnerProductSpace ℂ E] [CompleteSpace E] (a e:E→L[ℂ]E) :
    (e*a)*star (e*a) ≤ (‖a‖^2:ℝ) • (e*star e) := …
```

**theorem** `F1Fecho.RegularInverseWeight.core_square_source` (proof elided · prova elidida)

> A positive square in the existing core, using its actual CFC square root.

```lean
private theorem core_square_source {E:Type} [NormedAddCommGroup E]
    [InnerProductSpace ℂ E] [CompleteSpace E]
    (N:VonNeumannAlgebra E) (X:N.toStarSubalgebra)
    (hX:0≤X.val) : ∃a:N.toStarSubalgebra,
      star a.val*a.val=X.val := …
```

**theorem** `F1Fecho.RegularInverseWeight.inverseSupremum_finite_minorants_of_contractions` (proof elided · prova elidida)

```lean
theorem inverseSupremum_finite_minorants_of_contractions
    (htr:∀a:(RegularCovariantCore.core B M).toStarSubalgebra,
      inverseSupremum B zeta (star a.val*a.val)=
        inverseSupremum B zeta (a.val*star a.val))
    (E:ℕ→(RegularCovariantCore.core B M).toStarSubalgebra)
    (hn:∀n,‖(E n).val‖≤1)
    (hf:∀n,inverseSupremum B zeta (star (E n).val*(E n).val)<⊤)
    (ht:∀v,Tendsto (fun n=>(E n).val v) atTop (𝓝 v))
    (X:(RegularCovariantCore.core B M).toStarSubalgebra) (hX:0≤X.val) :
    inverseSupremum B zeta X.val =
      ⨆ (Y:(RegularCovariantCore.core B M).toStarSubalgebra) (_:0≤Y.val)
        (_:Y.val≤X.val) (_:inverseSupremum B zeta Y.val<⊤),
        inverseSupremum B zeta Y.val := …
```

**theorem** `F1Fecho.RegularInverseWeight.inverseSupremum_finite_contractions_of_domain_bound` (proof elided · prova elidida)

```lean
theorem inverseSupremum_finite_contractions_of_domain_bound
    (hbound:∀(a:(core B M).toStarSubalgebra) (d:ℝ), 0<d →
      inverseSupremum B zeta
        (star (a.val*(regularDomainCut B M d).val)*(a.val*(regularDomainCut B M d).val)) ≤
          ENNReal.ofReal d⁻¹*dualQuadraticIntegral (star a.val*a.val) zeta) :
    ∃E:ℕ→(core B M).toStarSubalgebra,
      (∀n,‖(E n).val‖≤1) ∧
      (∀n,inverseSupremum B zeta (star (E n).val*(E n).val)<⊤) ∧
      (∀v,Tendsto (fun n=>(E n).val v) atTop (𝓝 v)) := …
```

**theorem** `F1Fecho.RegularInverseWeight.inverseSupremum_finite_minorants_of_domain_bound` (proof elided · prova elidida)

```lean
theorem inverseSupremum_finite_minorants_of_domain_bound
    (hbound:∀(a:(core B M).toStarSubalgebra) (d:ℝ), 0<d →
      inverseSupremum B zeta
        (star (a.val*(regularDomainCut B M d).val)*(a.val*(regularDomainCut B M d).val)) ≤
          ENNReal.ofReal d⁻¹*dualQuadraticIntegral (star a.val*a.val) zeta)
    (htr:∀a:(core B M).toStarSubalgebra,
      inverseSupremum B zeta (star a.val*a.val)=inverseSupremum B zeta (a.val*star a.val))
    (X:(core B M).toStarSubalgebra) (hX:0≤X.val) :
    inverseSupremum B zeta X.val =
      ⨆ (Y:(core B M).toStarSubalgebra) (_:0≤Y.val) (_:Y.val≤X.val)
        (_:inverseSupremum B zeta Y.val<⊤),inverseSupremum B zeta Y.val := …
```

### `TGLExt.F1Fecho394.GeneralInverseStrongFatouR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralInverseStrongFatouR1.lean)

> Strong lower semicontinuity on squares for the same inverse supremum.
> No adjoint convergence, finite upper bound, or traciality is assumed.

**theorem** `F1Fecho.RegularInverseWeight.inverseSupremum_square_le_of_strong` (proof elided · prova elidida)

```lean
theorem inverseSupremum_square_le_of_strong
    (zeta:RegularHilbert H)
    (A:ℕ→RegularHilbert H→L[ℂ]RegularHilbert H)
    (S:RegularHilbert H→L[ℂ]RegularHilbert H)
    (hlim:∀v,Tendsto (fun n=>A n v) atTop (𝓝 (S v)))
    (C:ℝ≥0∞) (hb:∀n,inverseSupremum B zeta (star (A n)*A n) ≤ C) :
    inverseSupremum B zeta (star S*S) ≤ C := …
```

### `TGLExt.F1Fecho394.GeneralInverseSupremumR3` · v406 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralInverseSupremumR3.lean)

> Supremum over every positive regulator in the same regular representation.
> The dual scaling is exact by reindexing; no regulator-order premise is hidden.
> Additivity and traciality are deliberately not asserted here.

**abbrev** `F1Fecho.RegularInverseWeight.PositiveRegulator`

```lean
abbrev PositiveRegulator := {e:ℝ // 0<e}
```

**def** `F1Fecho.RegularInverseWeight.inverseSupremum`

```lean
def inverseSupremum (zeta:RegularHilbert H)
    (X:RegularHilbert H→L[ℂ]RegularHilbert H) : ℝ≥0∞ :=
  ⨆ e:PositiveRegulator, cutoffWeight B zeta e.val X
```

**theorem** `F1Fecho.RegularInverseWeight.inverseSupremum_zero` (proof elided · prova elidida)

```lean
theorem inverseSupremum_zero (zeta:RegularHilbert H) :
    inverseSupremum B zeta 0=0 := …
```

**theorem** `F1Fecho.RegularInverseWeight.cutoffWeight_le_supremum` (proof elided · prova elidida)

```lean
theorem cutoffWeight_le_supremum (zeta:RegularHilbert H) (e:PositiveRegulator)
    (X:RegularHilbert H→L[ℂ]RegularHilbert H) :
    cutoffWeight B zeta e.val X ≤ inverseSupremum B zeta X := …
```

**theorem** `F1Fecho.RegularInverseWeight.inverseSupremum_scale` (proof elided · prova elidida)

```lean
theorem inverseSupremum_scale (zeta:RegularHilbert H) (r:ℝ≥0)
    (X:RegularHilbert H→L[ℂ]RegularHilbert H) :
    inverseSupremum B zeta ((r:ℝ) • X)=(r:ℝ≥0∞)*inverseSupremum B zeta X := …
```

**theorem** `F1Fecho.RegularInverseWeight.inverseSupremum_mono` (proof elided · prova elidida)

```lean
theorem inverseSupremum_mono (zeta:RegularHilbert H)
    (X Y:RegularHilbert H→L[ℂ]RegularHilbert H) (hXY:X ≤ Y) :
    inverseSupremum B zeta X ≤ inverseSupremum B zeta Y := …
```

**theorem** `F1Fecho.RegularInverseWeight.inverseSupremum_subadditive` (proof elided · prova elidida)

```lean
theorem inverseSupremum_subadditive (zeta:RegularHilbert H)
    (X Y:RegularHilbert H→L[ℂ]RegularHilbert H) (hX:0 ≤ X) (hY:0 ≤ Y) :
    inverseSupremum B zeta (X+Y) ≤ inverseSupremum B zeta X+inverseSupremum B zeta Y := …
```

**theorem** `F1Fecho.RegularInverseWeight.inverseSupremum_normal` (proof elided · prova elidida)

```lean
theorem inverseSupremum_normal (zeta:RegularHilbert H)
    {i:Type*} [Preorder i] [IsDirectedOrder i] [Nonempty i]
    (A:i→RegularHilbert H→L[ℂ]RegularHilbert H)
    (S:RegularHilbert H→L[ℂ]RegularHilbert H)
    (hpos:∀j,0 ≤ A j) (hmono:Monotone A)
    (hlim:∀v,Tendsto (fun j=>A j v) atTop (𝓝 (S v))) :
    inverseSupremum B zeta S=⨆j,inverseSupremum B zeta (A j) := …
```

**theorem** `F1Fecho.RegularInverseWeight.supremum_rescale` (proof elided · prova elidida)

```lean
theorem supremum_rescale (zeta:RegularHilbert H) (r:ℝ) (hr:0<r)
    (X:RegularHilbert H→L[ℂ]RegularHilbert H) :
    (⨆ e:PositiveRegulator,cutoffWeight B zeta (e.val*r) X)=inverseSupremum B zeta X := …
```

**theorem** `F1Fecho.RegularInverseWeight.inverseSupremum_dual` (proof elided · prova elidida)

```lean
theorem inverseSupremum_dual (zeta:RegularHilbert H) (s:ℝ)
    (X:RegularHilbert H→L[ℂ]RegularHilbert H) :
    inverseSupremum B zeta (dualAmbient s X)=
      ENNReal.ofReal (Real.exp (-s))*inverseSupremum B zeta X := …
```

### `TGLExt.F1Fecho394.GeneralPositiveSandwichFaithfulR1` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralPositiveSandwichFaithfulR1.lean)

> Faithful positive sandwich and positive-root membership reused from the
> proofs incorporated in canonical v393. No trace law is inferred.

**theorem** `F1Fecho.RegularInverseWeight.sqrt_mem_core` (proof elided · prova elidida)

```lean
theorem sqrt_mem_core (N:VonNeumannAlgebra H) (X:H→L[ℂ]H)
    (hm:X∈N) (hX:0≤X) : hilbertPositiveSqrt X∈N := …
```

**theorem** `F1Fecho.RegularInverseWeight.sqrt_conjugation_faithful` (proof elided · prova elidida)

```lean
theorem sqrt_conjugation_faithful (R X:H→L[ℂ]H) (hR:0≤R)
    (hi:Function.Injective R)
    (hz:star (hilbertPositiveSqrt R)*X*hilbertPositiveSqrt R=0) : X=0 := …
```

### `TGLExt.F1Fecho394.GeneralRegularAbsorptionR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralRegularAbsorptionR1.lean)

> The existing generic regular representation is conjugate to translation,
> using the already constructed coefficient boost multiplier.

**theorem** `F1Fecho.RegularPositiveFlow.absorption_shift` (proof elided · prova elidida)

```lean
theorem absorption_shift (B : UnitaryFlow H) (t : ℝ) (f : RegularHilbert H) :
    CoefficientBoost.unitary B 1 (shift t f)=
      RegularCovariantCore.regularUnitary B t (CoefficientBoost.unitary B 1 f) := …
```

### `TGLExt.F1Fecho394.GeneralRegularAffiliationR1` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralRegularAffiliationR1.lean)

> Affiliation of the concrete positive generator to the generic regular
> crossed-product algebra, by commutation of its actual resolvent. Reuses v351
> character locality and the constructed group identification.

**theorem** `F1Fecho.RegularPositiveFlow.regularSpectralResolvent_mem` (proof elided · prova elidida)

> The actual bounded resolvent belongs to the actual core.

```lean
theorem regularSpectralResolvent_mem (Q : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H) :
    regularSpectralResolvent Q ∈ RegularCovariantCore.core Q M := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularPositiveGenerator_commutant_graph` (proof elided · prova elidida)

> Affiliation expressed directly as graph commutation for every bounded
> operator in N'. Together with the already proved closedness this is the usual
> commutant criterion; no new affiliated-form object replaces the operator.

```lean
theorem regularPositiveGenerator_commutant_graph (Q : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H)
    (B : RegularHilbert (H) →L[ℂ] RegularHilbert (H))
    (hB : B ∈ (RegularCovariantCore.core Q M).commutant)
    (x y : RegularHilbert (H))
    (hxy : (x,y) ∈ (regularPositiveGenerator Q).graph) :
    (B x,B y) ∈ (regularPositiveGenerator Q).graph := …
```

### `TGLExt.F1Fecho394.GeneralRegularCutoffCFCR1` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralRegularCutoffCFCR1.lean)

> Generalization of the inverse CFC proof incorporated in canonical v393. V351 is the historical source name. The actual graph, flow and cutoff are retained.

**theorem** `F1Fecho.RegularPositiveFlow.regularResolvent_cfc_coordinate` (proof elided · prova elidida)

```lean
theorem regularResolvent_cfc_coordinate (B : F1Fecho.RegularCovariantCore.UnitaryFlow H)
    (f : ℂ → ℂ) (hf : Continuous f) (x : RegularHilbert H) :
    (regularSpectralCoordinates B).symm (cfc f (regularSpectralResolvent B) x) =ᵐ[volume]
      fun ξ => f (Real.sigmoid (2*Real.pi*ξ)) • ((regularSpectralCoordinates B).symm x) ξ := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularInverseGeneratorCutoff_cfc` (proof elided · prova elidida)

> Identify the existing inverse by its already proved graph equation.
> There is no new inverse, generator, or change of representation.

```lean
theorem regularInverseGeneratorCutoff_cfc (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (ε : ℝ) (hε : 0 < ε) :
    regularInverseGeneratorCutoff B ε =
      cfc (inverseCutoffFunction ε) (regularSpectralResolvent B) := …
```

### `TGLExt.F1Fecho394.GeneralRegularDomainCutR1` · v406 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralRegularDomainCutR1.lean)

> Actual bounded domain cutoffs of the generic regular generator, with positivity, product bounds and strong convergence. Reuses the v393 proof, on the same H and flow.

**def** `F1Fecho.RegularPositiveFlow.regularDomainCut`

> A bounded domain cutoff made from the original inverse generator cutoff.

```lean
def regularDomainCut (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H) (δ : ℝ) : (RegularCovariantCore.core B M).toStarSubalgebra :=
  1 - (δ : ℂ) • ⟨regularInverseGeneratorCutoff B δ,regularInverseGeneratorCutoff_mem B M δ⟩
```

**theorem** `F1Fecho.RegularPositiveFlow.hilbert_positive_smul` (proof elided · prova elidida)

```lean
private theorem hilbert_positive_smul {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (A : H →L[ℂ] H) (hA : 0 ≤ A) (r : ℝ) (hr : 0 ≤ r) : 0 ≤ (r : ℂ) • A := …
```

**theorem** `F1Fecho.RegularPositiveFlow.hilbert_contract_norm` (proof elided · prova elidida)

```lean
private theorem hilbert_contract_norm {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (A : H →L[ℂ] H) (hA : 0 ≤ A) (h1 : A ≤ 1) : ‖A‖ ≤ 1 := …
```

**theorem** `F1Fecho.RegularPositiveFlow.hilbert_positive_product` (proof elided · prova elidida)

```lean
private theorem hilbert_positive_product {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (A B : H →L[ℂ] H) (hA : 0 ≤ A) (hB : 0 ≤ B) (hc : Commute A B) :
    0 ≤ A*B := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularDomainCut_bounds` (proof elided · prova elidida)

```lean
theorem regularDomainCut_bounds (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H) (δ : ℝ) (hδ : 0 < δ) :
    0 ≤ (regularDomainCut B M δ).val ∧ (regularDomainCut B M δ).val ≤ 1 := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularDomainCut_commutes` (proof elided · prova elidida)

```lean
theorem regularDomainCut_commutes (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H) (ε δ : ℝ)
    (hε : 0 < ε) (hδ : 0 < δ) :
    Commute (regularInverseGeneratorCutoff B ε) (regularDomainCut B M δ).val := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularDomainCut_inverse_product` (proof elided · prova elidida)

> Resolvent identity with no division by the difference of regulators.

```lean
theorem regularDomainCut_inverse_product (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H) (ε δ : ℝ)
    (hε : 0 < ε) (hδ : 0 < δ) :
    regularInverseGeneratorCutoff B ε * (regularDomainCut B M δ).val =
      regularInverseGeneratorCutoff B δ - (ε : ℂ) •
        (regularInverseGeneratorCutoff B δ * regularInverseGeneratorCutoff B ε) := …
```

**theorem** `F1Fecho.RegularPositiveFlow.hilbert_commuting_contract_product` (proof elided · prova elidida)

```lean
private theorem hilbert_commuting_contract_product {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (B q : H →L[ℂ] H) (hB : 0 ≤ B) (hq : 0 ≤ q) (h1 : q ≤ 1) (hc : Commute B q) :
    B*q*q ≤ B*q := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularDomainCut_product_bound` (proof elided · prova elidida)

> Uniform in epsilon, with a bound depending only on the domain cutoff.

```lean
theorem regularDomainCut_product_bound (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H) (ε δ : ℝ)
    (hε : 0 < ε) (hδ : 0 < δ) :
    regularInverseGeneratorCutoff B ε * (regularDomainCut B M δ).val *
      (regularDomainCut B M δ).val ≤ (δ⁻¹ : ℂ) • 1 := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularDomainCut_tendsto_identity` (proof elided · prova elidida)

> Strong convergence on the SAME Hilbert space. No operator-norm convergence
> or spectral gap is assumed.

```lean
theorem regularDomainCut_tendsto_identity (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H)
    (v : RegularHilbert H) :
    Tendsto (fun n : ℕ => (regularDomainCut B M (1/((n : ℝ)+1))).val v) atTop (𝓝 v) := …
```

### `TGLExt.F1Fecho394.GeneralRegularDualScalingR2` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralRegularDualScalingR2.lean)

> Dual graph scaling for the same generic regular positive generator.
> This proves the actual graph/domain covariance. It is not by itself a trace
> scaling theorem; the inverse-weight construction remains a separate consumer.

**theorem** `F1Fecho.RegularPositiveFlow.regularSpectralCoordinates_dual` (proof elided · prova elidida)

> The same spectral coordinates turn the actual dual action into translation.

```lean
theorem regularSpectralCoordinates_dual (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (s : ℝ)
    (x : RegularHilbert (H)) :
    (regularSpectralCoordinates B).symm (characterMultiplier s x) =
      shift (-s/(2*Real.pi)) ((regularSpectralCoordinates B).symm x) := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularPositiveGenerator_dual_graph` (proof elided · prova elidida)

> Domain and graph covariance: h C_s = exp(s) C_s h. This is the graph form
> of Ad(C_s) h = exp(-s) h, not a claim based only on imaginary powers.

```lean
theorem regularPositiveGenerator_dual_graph (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (s : ℝ)
    (x y : RegularHilbert (H))
    (hxy : (x,y) ∈ (regularPositiveGenerator B).graph) :
    (characterMultiplier s x,(Real.exp s : ℂ) • characterMultiplier s y) ∈
      (regularPositiveGenerator B).graph := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularPositiveGenerator_dual_scaling` (proof elided · prova elidida)

```lean
theorem regularPositiveGenerator_dual_scaling (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (s : ℝ)
    (x y : RegularHilbert (H)) :
    (x,y) ∈ (regularPositiveGenerator B).graph ↔
      (characterMultiplier s x,(Real.exp s : ℂ) • characterMultiplier s y) ∈
        (regularPositiveGenerator B).graph := …
```

### `TGLExt.F1Fecho394.GeneralRegularImaginaryPowersR1` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralRegularImaginaryPowersR1.lean)

> The positive graph generalizing v351 implements the SAME generic regular
> unitary group. The existing sigmoid functional calculus and Fourier shift
> are reused; no imaginary-power identification is assumed.

**theorem** `F1Fecho.RegularPositiveFlow.regularSpectralCoordinates_character` (proof elided · prova elidida)

```lean
theorem regularSpectralCoordinates_character
    (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (t : ℝ)
    (u : RegularHilbert H) :
    regularSpectralCoordinates B (characterMultiplier (2*Real.pi*t) u)=
      RegularCovariantCore.regularUnitary B t (regularSpectralCoordinates B u) := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularPositiveGenerator_imaginaryPower` (proof elided · prova elidida)

> The powers of the already constructed positive graph equal the whole
> regular group. Affiliation and dual scaling are separate obligations.

```lean
theorem regularPositiveGenerator_imaginaryPower (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (t : ℝ)
    (u : RegularHilbert (H)) :
    resolventImaginaryPower (regularSpectralResolvent B)
      (regularSpectralResolvent_nonneg B) (regularSpectralResolvent_le_one B)
      (regularSpectralResolvent_injective B) (regularSpectralResolvent_complement_injective B)
      t u = RegularCovariantCore.regularUnitary B t u := …
```

### `TGLExt.F1Fecho394.GeneralRegularInverseCutoffR1` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralRegularInverseCutoffR1.lean)

> The original v351 inverse-generator cutoff reused on any concrete
> regular flow. The cutoff is the inverse of h+epsilon on the SAME graph,
> and belongs to the SAME generic regular core. No trace is assumed.

**def** `F1Fecho.RegularPositiveFlow.regularInverseGeneratorCutoff`

> B_epsilon=(h+epsilon)^{-1}, obtained from the existing resolvent by the
> dual action. The inverse equation is proved below for epsilon>0.

```lean
def regularInverseGeneratorCutoff (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (ε : ℝ) :
    RegularHilbert (H) →L[ℂ] RegularHilbert (H) :=
  (ε⁻¹ : ℂ) • dualAmbient (Real.log ε) (regularSpectralResolvent B)
```

**theorem** `F1Fecho.RegularPositiveFlow.regularInverseGeneratorCutoff_mem` (proof elided · prova elidida)

```lean
theorem regularInverseGeneratorCutoff_mem (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (M : VonNeumannAlgebra H) (ε : ℝ) :
    regularInverseGeneratorCutoff B ε ∈ RegularCovariantCore.core B M := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularInverseGeneratorCutoff_nonneg` (proof elided · prova elidida)

```lean
theorem regularInverseGeneratorCutoff_nonneg (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (ε : ℝ) (hε : 0 < ε) :
    0 ≤ regularInverseGeneratorCutoff B ε := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularInverseGeneratorCutoff_le` (proof elided · prova elidida)

```lean
theorem regularInverseGeneratorCutoff_le (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (ε : ℝ) (hε : 0 < ε) :
    regularInverseGeneratorCutoff B ε ≤
      (ε⁻¹ : ℂ) • (1 : RegularHilbert (H) →L[ℂ] RegularHilbert (H)) := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularInverseGeneratorCutoff_one` (proof elided · prova elidida)

```lean
theorem regularInverseGeneratorCutoff_one (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) :
    regularInverseGeneratorCutoff B 1 = regularSpectralResolvent B := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularInverseGeneratorCutoff_graph` (proof elided · prova elidida)

> The image belongs to the domain of the same h and solves (h+epsilon)y=x.

```lean
theorem regularInverseGeneratorCutoff_graph (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (ε : ℝ) (hε : 0 < ε)
    (x : RegularHilbert (H)) :
    (regularInverseGeneratorCutoff B ε x,
      x-(ε : ℂ) • regularInverseGeneratorCutoff B ε x) ∈
        (regularPositiveGenerator B).graph := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularInverseGeneratorCutoff_dual` (proof elided · prova elidida)

> The regulator transforms together with the cutoff. Its sign follows
> from the already proved dual action on the generator.

```lean
theorem regularInverseGeneratorCutoff_dual (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (ε : ℝ) (hε : 0 < ε)
    (s : ℝ) :
    dualAmbient s (regularInverseGeneratorCutoff B ε) =
      (Real.exp s : ℂ) • regularInverseGeneratorCutoff B (ε*Real.exp s) := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularInverseGeneratorCutoff_graph_iff` (proof elided · prova elidida)

> Both inverse directions on the actual graph; uniqueness uses positivity,
> without a spectral gap for h itself.

```lean
theorem regularInverseGeneratorCutoff_graph_iff (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (ε : ℝ) (hε : 0 < ε)
    (x y : RegularHilbert (H)) :
    (x,y) ∈ (regularPositiveGenerator B).graph ↔
      regularInverseGeneratorCutoff B ε (y+(ε : ℂ) • x) = x := …
```

### `TGLExt.F1Fecho394.GeneralRegularPositiveGraphR2` · v406 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralRegularPositiveGraphR2.lean)

> Generalization of the existing v351 regular positive generator to the
> actual strongly continuous UnitaryFlow on H. The scalar multiplier, resolvent
> graph and all their positivity results are reused. The positive generator is
> not yet identified with the crossed-product implementer by this module.

**def** `F1Fecho.RegularPositiveFlow.regularSpectralCoordinates`

> From the spectral L² coordinate to the original regular representation.

```lean
def regularSpectralCoordinates (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) :
    RegularHilbert H ≃ₗᵢ[ℂ] RegularHilbert H :=
  (Lp.fourierTransformₗᵢ ℝ H).symm.trans
    (F1Fecho.CoefficientBoost.unitary B 1)
```

**def** `F1Fecho.RegularPositiveFlow.regularSpectralResolvent`

> The candidate (1+h)^{-1}, with the spectral function already in mathlib.

```lean
def regularSpectralResolvent (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) :
    RegularHilbert H →L[ℂ] RegularHilbert H :=
  (regularSpectralCoordinates B).conjStarAlgEquiv
    (realScalarMultiplier (fun x => Real.sigmoid (2*Real.pi*x)) (by fun_prop)
      (fun x => Real.sigmoid_nonneg _) (fun x => Real.sigmoid_le_one _))
```

**theorem** `F1Fecho.RegularPositiveFlow.regularSpectralResolvent_nonneg` (proof elided · prova elidida)

```lean
theorem regularSpectralResolvent_nonneg (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) :
    0 ≤ regularSpectralResolvent B := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularSpectralResolvent_le_one` (proof elided · prova elidida)

```lean
theorem regularSpectralResolvent_le_one (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) :
    regularSpectralResolvent B ≤ 1 := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularSpectralResolvent_injective` (proof elided · prova elidida)

```lean
theorem regularSpectralResolvent_injective (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) :
    Function.Injective (regularSpectralResolvent B) := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularSpectralResolvent_complement_injective` (proof elided · prova elidida)

```lean
theorem regularSpectralResolvent_complement_injective (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) :
    Function.Injective (1-regularSpectralResolvent B :
      RegularHilbert H →L[ℂ] RegularHilbert H) := …
```

**def** `F1Fecho.RegularPositiveFlow.regularPositiveGenerator`

> A positive graph on the same regular Hilbert space. Its imaginary powers,
> affiliation and dual scaling are subsequent obligations, not fields assumed here.

```lean
def regularPositiveGenerator (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) :
    RegularHilbert H →ₗ.[ℂ] RegularHilbert H :=
  resolventGraphOperator (regularSpectralResolvent B) (regularSpectralResolvent_injective B)
```

**theorem** `F1Fecho.RegularPositiveFlow.regularPositiveGenerator_closed` (proof elided · prova elidida)

```lean
theorem regularPositiveGenerator_closed (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) :
    (regularPositiveGenerator B).IsClosed := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularPositiveGenerator_domain_dense` (proof elided · prova elidida)

```lean
theorem regularPositiveGenerator_domain_dense (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) :
    Dense ((regularPositiveGenerator B).domain : Set (RegularHilbert H)) := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularPositiveGenerator_selfadjoint` (proof elided · prova elidida)

```lean
theorem regularPositiveGenerator_selfadjoint (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) :
    IsSelfAdjoint (regularPositiveGenerator B) := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularPositiveGenerator_positive` (proof elided · prova elidida)

```lean
theorem regularPositiveGenerator_positive (B : F1Fecho.RegularCovariantCore.UnitaryFlow H)
    (x : (regularPositiveGenerator B).domain) :
    0 ≤ (inner ℂ (x : RegularHilbert H) (regularPositiveGenerator B x)).re := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularPositiveGenerator_zero_kernel` (proof elided · prova elidida)

```lean
theorem regularPositiveGenerator_zero_kernel (B : F1Fecho.RegularCovariantCore.UnitaryFlow H)
    (x : (regularPositiveGenerator B).domain) (hx : regularPositiveGenerator B x = 0) :
    (x : RegularHilbert H) = 0 := …
```

### `TGLExt.F1Fecho394.GeneralRegularSpectralGraphR2` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralRegularSpectralGraphR2.lean)

> The exact graph of the generic regular positive generator is the same
> exponential multiplication graph in its actual Fourier/boost coordinate.

**theorem** `F1Fecho.RegularPositiveFlow.regularSpectralResolvent_coordinate` (proof elided · prova elidida)

```lean
theorem regularSpectralResolvent_coordinate (B : F1Fecho.RegularCovariantCore.UnitaryFlow H)
    (x : RegularHilbert (H)) :
    (regularSpectralCoordinates B).symm (regularSpectralResolvent B x) =
      realScalarMultiplier (fun ξ => Real.sigmoid (2*Real.pi*ξ)) (by fun_prop)
        (fun ξ => Real.sigmoid_nonneg _) (fun ξ => Real.sigmoid_le_one _)
        ((regularSpectralCoordinates B).symm x) := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularPositiveGenerator_graph_iff` (proof elided · prova elidida)

> Exact graph identification on the existing regular Hilbert space. The
> exponential is unbounded; the condition uses L² representatives almost everywhere.

```lean
theorem regularPositiveGenerator_graph_iff (B : F1Fecho.RegularCovariantCore.UnitaryFlow H)
    (x y : RegularHilbert (H)) :
    (x,y) ∈ (regularPositiveGenerator B).graph ↔
      ∀ᵐ ξ ∂volume, ((regularSpectralCoordinates B).symm y) ξ =
        (Real.exp (-(2*Real.pi*ξ)) : ℂ) •
          ((regularSpectralCoordinates B).symm x) ξ := …
```

### `TGLExt.F1Fecho394.GeneralRegulatorOrderR1` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralRegulatorOrderR1.lean)

> Resolvent identities and order for the same regular generator. Reuse of proofs incorporated in v393, with no trace monotonicity inferred from sandwich order.

**theorem** `F1Fecho.RegularPositiveFlow.hilbert_commuting_positive_product` (proof elided · prova elidida)

```lean
private theorem hilbert_commuting_positive_product {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (A B : H →L[ℂ] H) (hA : 0 ≤ A) (hB : 0 ≤ B) (hc : Commute A B) :
    0 ≤ A*B := …
```

**theorem** `F1Fecho.RegularPositiveFlow.hilbertPositiveSqrt_mul_star` (proof elided · prova elidida)

```lean
private theorem hilbertPositiveSqrt_mul_star {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (A : H →L[ℂ] H) (hA : 0 ≤ A) :
    hilbertPositiveSqrt A * star (hilbertPositiveSqrt A) = A := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularInverseGeneratorCutoff_commutes` (proof elided · prova elidida)

```lean
theorem regularInverseGeneratorCutoff_commutes (B : F1Fecho.RegularCovariantCore.UnitaryFlow H)
    (ε η : ℝ) (hε : 0 < ε) (hη : 0 < η) :
    Commute (regularInverseGeneratorCutoff B ε) (regularInverseGeneratorCutoff B η) := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularInverseGeneratorCutoff_resolvent_identity` (proof elided · prova elidida)

> The inverse identity is obtained on the graph of the same unbounded h.

```lean
theorem regularInverseGeneratorCutoff_resolvent_identity (B : F1Fecho.RegularCovariantCore.UnitaryFlow H)
    (ε η : ℝ) (hε : 0 < ε) (hη : 0 < η) :
    regularInverseGeneratorCutoff B ε - regularInverseGeneratorCutoff B η =
      ((η-ε : ℝ) : ℂ) • (regularInverseGeneratorCutoff B η * regularInverseGeneratorCutoff B ε) := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularInverseGeneratorCutoff_antitone` (proof elided · prova elidida)

> Decreasing a positive regulator increases the actual inverse cutoff.

```lean
theorem regularInverseGeneratorCutoff_antitone (B : F1Fecho.RegularCovariantCore.UnitaryFlow H)
    (ε η : ℝ) (hε : 0 < ε) (hη : 0 < η) (hεη : ε ≤ η) :
    regularInverseGeneratorCutoff B η ≤ regularInverseGeneratorCutoff B ε := …
```

### `TGLExt.F1Fecho394.GeneralRepresentedDoubleCutR2` · v406 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralRepresentedDoubleCutR2.lean)

> Existing v393 cut-balance proof generalized to a representation of the
> same regular core. The base modular balance, injectivities, flip and one
> commutant relation remain explicit; concrete consumers must discharge them.

**instance** `(instance)`

```lean
local instance : NormedSpace ℂ (K →L[ℂ] K) := inferInstance
```

**instance** `(instance)`

```lean
local instance : Module ℂ (K →L[ℂ] K) := ContinuousLinearMap.module
```

**instance** `(instance)`

```lean
local instance : ContinuousFunctionalCalculus ℂ (K →L[ℂ] K) IsStarNormal :=
  IsStarNormal.instContinuousFunctionalCalculus (A := K →L[ℂ] K)
```

**instance** `(instance)`

```lean
local instance : IsometricContinuousFunctionalCalculus ℂ (K →L[ℂ] K) IsStarNormal :=
  IsStarNormal.instIsometricContinuousFunctionalCalculus (A := K →L[ℂ] K)
```

**instance** `(instance)`

```lean
local instance : SMulCommClass ℂ (K →L[ℂ] K) (K →L[ℂ] K) := ⟨by
  intro c a b
  ext1 x
  change c • a (b x) = a (c • b x)
  exact (a.map_smul c (b x)).symm⟩
```

**instance** `(instance)`

```lean
local instance : IsScalarTower ℂ (K →L[ℂ] K) (K →L[ℂ] K) := ⟨by
  intro c a b
  ext1 x
  rfl⟩
```

**def** `F1Fecho.RepresentedDoubleCut.cutElement`

```lean
def cutElement (δ : ℝ) : (F1Fecho.RegularCovariantCore.core Q M).toStarSubalgebra :=
  ⟨F1Fecho.RegularPositiveFlow.regularInverseGeneratorCutoff Q δ,F1Fecho.RegularPositiveFlow.regularInverseGeneratorCutoff_mem Q M δ⟩
```

**theorem** `F1Fecho.RepresentedDoubleCut.balance` (proof elided · prova elidida)

```lean
theorem balance (T : K →L[ℂ] K) (J : K ≃ₛₗᵢ[starRingEnd ℂ] K)
    (hTA : Commute T (π (resolventElement Q M)))
    (hTB : Commute T (antiunitaryConjugate (H := K) J (π (resolventElement Q M))))
    (hiA : Function.Injective (π (resolventElement Q M)))
    (hiB : Function.Injective (antiunitaryConjugate (H := K) J (π (resolventElement Q M))))
    (hbase : (1-T)*π (resolventElement Q M)*
        (1-antiunitaryConjugate (H := K) J (π (resolventElement Q M))) =
      T*(1-π (resolventElement Q M))*antiunitaryConjugate (H := K) J (π (resolventElement Q M)))
    (hflip : antiunitaryConjugate (H := K) J T=1-T)
    (hcross : ∀ a, Commute (antiunitaryConjugate (H := K) J
      (π (resolventElement Q M))) (π a))
    (ε η : ℝ) (hε : 0<ε) (hη : 0<η) :
    let C := …
```

### `TGLExt.F1Fecho394.GeneralRepresentedRegularResolventR4` · v406 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralRepresentedRegularResolventR4.lean)

> CFC and bounded-strong transport for the actual regular generator in any
> representation of its core. Strong continuity and commutation are explicit
> premises, to be discharged by the concrete Fock GNS representation.

**instance** `(instance)`

```lean
local instance : NormedSpace ℂ (K →L[ℂ] K) := inferInstance
```

**instance** `(instance)`

```lean
local instance : Module ℂ (K →L[ℂ] K) := ContinuousLinearMap.module
```

**instance** `(instance)`

```lean
local instance : ContinuousFunctionalCalculus ℂ (K →L[ℂ] K) IsStarNormal :=
  IsStarNormal.instContinuousFunctionalCalculus (A := K →L[ℂ] K)
```

**instance** `(instance)`

```lean
local instance : IsometricContinuousFunctionalCalculus ℂ (K →L[ℂ] K) IsStarNormal :=
  IsStarNormal.instIsometricContinuousFunctionalCalculus (A := K →L[ℂ] K)
```

**instance** `(instance)`

```lean
local instance : SMulCommClass ℂ (K →L[ℂ] K) (K →L[ℂ] K) := ⟨by
  intro c a b
  ext1 x
  change c • a (b x) = a (c • b x)
  exact (a.map_smul c (b x)).symm⟩
```

**instance** `(instance)`

```lean
local instance : IsScalarTower ℂ (K →L[ℂ] K) (K →L[ℂ] K) := ⟨by
  intro c a b
  ext1 x
  rfl⟩
```

**def** `F1Fecho.RepresentedRegularResolvent.groupElement`

```lean
def groupElement (t : ℝ) : (F1Fecho.RegularCovariantCore.core Q M).toStarSubalgebra :=
  ⟨F1Fecho.RegularCovariantCore.regularUnitary Q t,regular_mem Q M t⟩
```

**def** `F1Fecho.RepresentedRegularResolvent.resolventElement`

```lean
def resolventElement : (F1Fecho.RegularCovariantCore.core Q M).toStarSubalgebra :=
  ⟨F1Fecho.RegularPositiveFlow.regularSpectralResolvent Q,
    F1Fecho.RegularPositiveFlow.regularSpectralResolvent_mem Q M⟩
```

**def** `F1Fecho.RepresentedRegularResolvent.windowElement`

```lean
def windowElement (m : ℝ) : (F1Fecho.RegularCovariantCore.core Q M).toStarSubalgebra :=
  (1/2 : ℂ) • 1 + (1/(4*Complex.I) : ℂ) •
    (groupElement Q M (-1/m)-groupElement Q M (1/m))
```

**theorem** `F1Fecho.RepresentedRegularResolvent.windowElement_val` (proof elided · prova elidida)

```lean
theorem windowElement_val (m : ℝ) : (windowElement Q M m).val =
    F1Fecho.RegularPositiveFlow.regularSineWindow Q m := …
```

**theorem** `F1Fecho.RepresentedRegularResolvent.core_closed` (proof elided · prova elidida)

```lean
private theorem core_closed : IsClosed ((F1Fecho.RegularCovariantCore.core Q M).toStarSubalgebra : Set (RegularHilbert H →L[ℂ] RegularHilbert H)) := …
```

**theorem** `F1Fecho.RepresentedRegularResolvent.represented_damped_phase` (proof elided · prova elidida)

```lean
theorem represented_damped_phase (t : ℝ) :
    π (groupElement Q M t) * resolventDampingOperator (H := K) (π (resolventElement Q M)) =
      resolventPhaseOperator (H := K) (π (resolventElement Q M)) t := …
```

**theorem** `F1Fecho.RepresentedRegularResolvent.represented_resolvent_commutes` (proof elided · prova elidida)

```lean
theorem represented_resolvent_commutes
    (hπstrong : ∀ (b : ℕ → (F1Fecho.RegularCovariantCore.core Q M).toStarSubalgebra) (r : (F1Fecho.RegularCovariantCore.core Q M).toStarSubalgebra) (C : ℝ),
      (∀ n, ‖(b n).val‖ ≤ C) →
      (∀ x, Tendsto (fun n => (b n).val x) atTop (𝓝 (r.val x))) →
      ∀ x, Tendsto (fun n => π (b n) x) atTop (𝓝 (π r x)))
    (T : K →L[ℂ] K) (hgroup : ∀ t : ℝ, Commute T (π (groupElement Q M t))) :
    Commute T (π (resolventElement Q M)) := …
```

### `TGLExt.F1Fecho394.GeneralSineResolventApproxR2` · v406 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeneralSineResolventApproxR2.lean)

> Sine-window CFC approximates the actual regular spectral resolvent for any
> strongly continuous unitary flow. Reuses the v393 embedded V351 proof with a
> generic Hilbert space; no right-action identity is asserted by this module.

**def** `F1Fecho.RegularPositiveFlow.sineWindow`

```lean
private def sineWindow (m x : ℝ) : ℝ := (1+Real.sin (2*Real.pi*x/m))/2
```

**theorem** `F1Fecho.RegularPositiveFlow.sineWindow_continuous` (proof elided · prova elidida)

```lean
private theorem sineWindow_continuous (m : ℝ) : Continuous (sineWindow m) := …
```

**theorem** `F1Fecho.RegularPositiveFlow.sineWindow_nonneg` (proof elided · prova elidida)

```lean
private theorem sineWindow_nonneg (m x : ℝ) : 0 ≤ sineWindow m x := …
```

**theorem** `F1Fecho.RegularPositiveFlow.sineWindow_le_one` (proof elided · prova elidida)

```lean
private theorem sineWindow_le_one (m x : ℝ) : sineWindow m x ≤ 1 := …
```

**def** `F1Fecho.RegularPositiveFlow.regularSineWindow`

> An explicit bounded combination of the original regular translations.

```lean
def regularSineWindow (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (m : ℝ) :
    RegularHilbert H →L[ℂ] RegularHilbert H :=
  (1/2 : ℂ) • 1 + (1/(4*Complex.I) : ℂ) •
    (F1Fecho.RegularCovariantCore.regularUnitary B (-1/m) -
      F1Fecho.RegularCovariantCore.regularUnitary B (1/m))
```

**theorem** `F1Fecho.RegularPositiveFlow.sineWindow_character` (proof elided · prova elidida)

```lean
private theorem sineWindow_character (m x : ℝ) :
    (1/2 : ℂ) + (1/(4*Complex.I) : ℂ) *
      (characterPhase (2*Real.pi*(-1/m)) x - characterPhase (2*Real.pi*(1/m)) x) =
      (sineWindow m x : ℂ) := …
```

**theorem** `F1Fecho.RegularPositiveFlow.sineWindow_multiplier` (proof elided · prova elidida)

```lean
private theorem sineWindow_multiplier
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] (m : ℝ) :
    realScalarMultiplier (H := H) (sineWindow m) (sineWindow_continuous m)
      (sineWindow_nonneg m) (sineWindow_le_one m) =
    (1/2 : ℂ) • 1 + (1/(4*Complex.I) : ℂ) •
      (characterMultiplier (2*Real.pi*(-1/m)) - characterMultiplier (2*Real.pi*(1/m))) := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularSineWindow_spectral` (proof elided · prova elidida)

```lean
theorem regularSineWindow_spectral (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (m : ℝ) :
    regularSineWindow B m =
      (regularSpectralCoordinates B).conjStarAlgEquiv
        (realScalarMultiplier (sineWindow m) (sineWindow_continuous m)
          (sineWindow_nonneg m) (sineWindow_le_one m)) := …
```

**def** `F1Fecho.RegularPositiveFlow.regularSineResolvent`

> Spectral approximants, subsequently identified with CFC of the actual
> regular translation combinations. No new logarithm or unbounded operator.

```lean
def regularSineResolvent (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (m : ℝ) :
    RegularHilbert H →L[ℂ] RegularHilbert H :=
  (regularSpectralCoordinates B).conjStarAlgEquiv
    (realScalarMultiplier (fun x => Real.sigmoid (m*Real.sin (2*Real.pi*x/m)))
      (by fun_prop) (fun x => Real.sigmoid_nonneg _) (fun x => Real.sigmoid_le_one _))
```

**theorem** `F1Fecho.RegularPositiveFlow.regularSineResolvent_cfc` (proof elided · prova elidida)

```lean
theorem regularSineResolvent_cfc (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (m : ℝ) :
    regularSineResolvent B m =
      cfc (fun z : ℂ => (Real.sigmoid (m*(2*z.re-1)) : ℂ))
        (regularSineWindow B m) := …
```

**theorem** `F1Fecho.RegularPositiveFlow.sine_rescaled_tendsto` (proof elided · prova elidida)

```lean
theorem sine_rescaled_tendsto (x : ℝ) :
    Tendsto (fun n : ℕ => ((n : ℝ)+1)*Real.sin (x/((n : ℝ)+1))) atTop (𝓝 x) := …
```

**theorem** `F1Fecho.RegularPositiveFlow.scalarMultiplier_sequence_tendsto` (proof elided · prova elidida)

```lean
private theorem scalarMultiplier_sequence_tendsto
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (g : ℕ → ℝ → ℝ) (g0 : ℝ → ℝ) (hg : ∀ n, Continuous (g n)) (hg0 : Continuous g0)
    (hlo : ∀ n x, 0 ≤ g n x) (hhi : ∀ n x, g n x ≤ 1)
    (hlo0 : ∀ x, 0 ≤ g0 x) (hhi0 : ∀ x, g0 x ≤ 1)
    (ht : ∀ x, Tendsto (fun n => g n x) atTop (𝓝 (g0 x))) (u : RegularHilbert H) :
    Tendsto (fun n => realScalarMultiplier (g n) (hg n) (hlo n) (hhi n) u) atTop
      (𝓝 (realScalarMultiplier g0 hg0 hlo0 hhi0 u)) := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularSineResolvent_nonneg` (proof elided · prova elidida)

```lean
theorem regularSineResolvent_nonneg (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (m : ℝ) :
    0 ≤ regularSineResolvent B m := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularSineResolvent_norm_le` (proof elided · prova elidida)

```lean
theorem regularSineResolvent_norm_le (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (m : ℝ) :
    ‖regularSineResolvent B m‖ ≤ 1 := …
```

**theorem** `F1Fecho.RegularPositiveFlow.regularSineResolvent_tendsto` (proof elided · prova elidida)

```lean
theorem regularSineResolvent_tendsto (B : F1Fecho.RegularCovariantCore.UnitaryFlow H) (u : RegularHilbert H) :
    Tendsto (fun n : ℕ => regularSineResolvent B ((n : ℝ)+1) u) atTop
      (𝓝 (regularSpectralResolvent B u)) := …
```

### `TGLExt.F1Fecho394.GenericClosedEquationsCFCR5` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GenericClosedEquationsCFCR5.lean)

> Closed equations and CFC in an ambient closed star subalgebra, established
> before substituting the concrete GNS carrier. All closedness is explicit.

**theorem** `F1Fecho.GenericClosedEquationsCFC.isClosed_of_equations` (proof elided · prova elidida)

```lean
theorem isClosed_of_equations {X Y I N : Type*}
    [TopologicalSpace X] [TopologicalSpace Y] [T2Space Y]
    (P : X → Prop) (f g : I → N → X → Y)
    (he : ∀ x, P x ↔ ∀ i n, f i n x = g i n x)
    (hf : ∀ i n, Continuous (f i n)) (hg : ∀ i n, Continuous (g i n)) :
    IsClosed {x | P x} := …
```

**theorem** `F1Fecho.GenericClosedEquationsCFC.closed_subalgebra_cfc` (proof elided · prova elidida)

```lean
theorem closed_subalgebra_cfc (N : StarSubalgebra ℂ (H →L[ℂ] H))
    (hN : IsClosed (N : Set (H →L[ℂ] H)))
    (B : StarSubalgebra ℂ N) (hB : IsClosed (B : Set N))
    (b : N) (hb : b ∈ B) (f : ℂ → ℂ) :
    ∃ hf : cfc f b.val ∈ N, (⟨cfc f b.val,hf⟩ : N) ∈ B := …
```

**theorem** `F1Fecho.GenericClosedEquationsCFC.continuous_left_mul` (proof elided · prova elidida)

```lean
theorem continuous_left_mul (A : H →L[ℂ] H) :
    Continuous (fun B : H →L[ℂ] H => A*B) := …
```

**theorem** `F1Fecho.GenericClosedEquationsCFC.closed_subalgebra_cfc_of_eq` (proof elided · prova elidida)

```lean
theorem closed_subalgebra_cfc_of_eq (N : StarSubalgebra ℂ (H →L[ℂ] H))
    (hN : IsClosed (N : Set (H →L[ℂ] H)))
    (B : StarSubalgebra ℂ N) (hB : IsClosed (B : Set N))
    (b : N) (hb : b ∈ B) (f : ℂ → ℂ) (c : H →L[ℂ] H)
    (he : c = cfc f b.val) :
    ∃ hc : c ∈ N, (⟨c,hc⟩ : N) ∈ B := …
```

**theorem** `F1Fecho.GenericClosedEquationsCFC.closed_subalgebra_mem_of_eq_cfc` (proof elided · prova elidida)

```lean
theorem closed_subalgebra_mem_of_eq_cfc (N : StarSubalgebra ℂ (H →L[ℂ] H))
    (hN : IsClosed (N : Set (H →L[ℂ] H)))
    (B : StarSubalgebra ℂ N) (hB : IsClosed (B : Set N))
    (b : N) (hb : b ∈ B) (f : ℂ → ℂ) (c : N)
    (he : c.val = cfc f b.val) : c ∈ B := …
```

### `TGLExt.F1Fecho394.GenericCountableCutsR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GenericCountableCutsR1.lean)

> A countable family of bounded intervals detects equality almost everywhere.

**theorem** `F1Fecho.GenericCountableCuts.ae_eq_of_ioc` (proof elided · prova elidida)

```lean
 theorem ae_eq_of_ioc {E : Type*} (f g : ℝ → E)
    (h : ∀ n : ℕ, ∀ᵐ s : ℝ, s ∈ Set.Ioc (-(n : ℝ)) (n : ℝ) → f s = g s) :
    f =ᵐ[volume] g := …
```

### `TGLExt.F1Fecho394.GenericCutRecognitionR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GenericCutRecognitionR1.lean)

> Abstract cut recognition, isolating logical witness handling from the
> large concrete Fock carrier. Recovery remains an explicit premise.

**theorem** `F1Fecho.GenericCutRecognition.forall_embedding_iff_cuts` (proof elided · prova elidida)

```lean
theorem forall_embedding_iff_cuts
    (L : A → Prop) (embedding : Subtype L → H)
    (cut : ℕ → H → E) (action : ℕ → A → E)
    (he : ∀ n (a : Subtype L), cut n (embedding a) = action n a)
    (hr : ∀ a v, (∀ n, cut n v = action n a) → ∃ ha : L a, embedding ⟨a,ha⟩ = v)
    (product : B → A) (read : B → H) :
    (∀ b, ∃ ha : L (product b), embedding ⟨product b,ha⟩ = read b) ↔
      ∀ b n, cut n (read b) = action n (product b) := …
```

### `TGLExt.F1Fecho394.GenericDualSquareFatouR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GenericDualSquareFatouR1.lean)

> Generic lower semicontinuity for the actual dual quadratic integral. No finite value, monotone sequence, or convergence of adjoints is assumed. Reused from the v393 proof.

**theorem** `F1Fecho.QuadraticTraceForms.dualSquare_le_of_strong` (proof elided · prova elidida)

```lean
theorem dualSquare_le_of_strong {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (A : ℕ → RegularHilbert H →L[ℂ] RegularHilbert H)
    (S : RegularHilbert H →L[ℂ] RegularHilbert H) (v : RegularHilbert H)
    (hlim : ∀ w, Tendsto (fun n => A n w) atTop (𝓝 (S w)))
    (C : ℝ≥0∞) (hb : ∀ n, dualQuadraticIntegral (star (A n)*A n) v ≤ C) :
    dualQuadraticIntegral (star S*S) v ≤ C := …
```

### `TGLExt.F1Fecho394.GenericFiniteStarRightR1` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GenericFiniteStarRightR1.lean)

> Right products in the full finite-star domain, proved before specialization.

**def** `F1Fecho.GenericFiniteStarRight.product`

```lean
def product (A : scalarWeightStarCore D) (b : D.algebra.toStarSubalgebra)
    (h : A.val*b ∈ scalarWeightLeftIdeal D) : scalarWeightStarCore D :=
  ⟨A.val*b,h,by
    change HasFiniteScalarSquare D (star (A.val.val*b.val))
    rw [star_mul]
    exact HasFiniteScalarSquare.left_mul D _ _ A.property.2⟩
```

**theorem** `F1Fecho.GenericFiniteStarRight.product_star` (proof elided · prova elidida)

```lean
theorem product_star (A : scalarWeightStarCore D) (b : D.algebra.toStarSubalgebra)
    (h : A.val*b ∈ scalarWeightLeftIdeal D) :
    (star (product D A b h)).val = star b * star A.val := …
```

### `TGLExt.F1Fecho394.GenericGNSOrderR2` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GenericGNSOrderR2.lean)

> Positivity and bounded-strong continuity of the actual Fock weight GNS representation.

**theorem** `F1Fecho.GenericGNSOrder.scalarGNSRepresentation_tendsto_of_uniformly_bounded` (proof elided · prova elidida)

> Transfer bounded strong nets to the actual completed finite-ideal representation.
> This does not claim closability of the involutive graph.

```lean
theorem scalarGNSRepresentation_tendsto_of_uniformly_bounded 
    {ι : Type*} {l : Filter ι}
    (T : ι → D.algebra.toStarSubalgebra)
    (B : D.algebra.toStarSubalgebra) (C : ℝ)
    (hbound : ∀ i, ‖(T i).val‖ ≤ C)
    (hT : ∀ v, Tendsto (fun i => (T i).val v) l (𝓝 (B.val v)))
    (v : (GNSHilbert D)) :
    Tendsto (fun i => scalarGNSRepresentation D (T i) v) l
      (𝓝 (scalarGNSRepresentation D B v)) := …
```

**theorem** `F1Fecho.GenericGNSOrder.scalarGNSRepresentation_nonneg` (proof elided · prova elidida)

```lean
theorem scalarGNSRepresentation_nonneg 
    (B : D.algebra.toStarSubalgebra) (hB : 0 ≤ B) :
    0 ≤ scalarGNSRepresentation D B := …
```

**theorem** `F1Fecho.GenericGNSOrder.scalarGNSRepresentation_monotone` (proof elided · prova elidida)

```lean
theorem scalarGNSRepresentation_monotone  :
    Monotone (scalarGNSRepresentation D) := …
```

### `TGLExt.F1Fecho394.GenericHilbertStarNormOrderR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GenericHilbertStarNormOrderR1.lean)

**theorem** `F1Fecho.GenericHilbertStarNormOrder.star_apply_norm_sq_mono` (proof elided · prova elidida)

```lean
theorem star_apply_norm_sq_mono (B C : H →L[ℂ] H)
    (hbc : B*star B ≤ C*star C) (v : H) : ‖star B v‖^2 ≤ ‖star C v‖^2 := …
```

### `TGLExt.F1Fecho394.GenericModularCutToolsR1` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GenericModularCutToolsR1.lean)

> Generic auxiliary steps from v393: CFC transport through a closed representation and cancellation of the two existing regular cuts. The phase balance and domain equations remain explicit inputs.

**theorem** `F1Fecho.ModularCutBalance.closed_representation_cfc` (proof elided · prova elidida)

```lean
theorem closed_representation_cfc {H K : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] [NormedAddCommGroup K]
    [InnerProductSpace ℂ K] [CompleteSpace K]
    (N : StarSubalgebra ℂ (H →L[ℂ] H)) [IsClosed (N : Set (H →L[ℂ] H))]
    (π : N →⋆ₐ[ℂ] (K →L[ℂ] K)) (a : N) (ha : IsSelfAdjoint a.val)
    (f : ℂ → ℂ) (hf : Continuous f) :
    ∃ hm : cfc f a.val ∈ N, π ⟨cfc f a.val,hm⟩ = cfc f (π a) ∧
      ∀ T : K →L[ℂ] K, Commute T (π a) → Commute T (π ⟨cfc f a.val,hm⟩) := …
```

**theorem** `F1Fecho.ModularCutBalance.cut_balance_after_multiplication` (proof elided · prova elidida)

```lean
theorem cut_balance_after_multiplication {R : Type*} [Ring R]
    (T A B C D p q : R)
    (hbase : (1-T)*A*(1-B) = T*(1-A)*B)
    (hTA : Commute T A) (hTB : Commute T B)
    (hBC : Commute B C) (hBp : Commute B p)
    (hAp : A*p = (1-A)*C) (hBq : B*q = (1-B)*D) :
    (A*B)*((1-T)*C*q) = (A*B)*(T*p*D) := …
```

### `TGLExt.F1Fecho394.GenericPolarGraphTransportR1` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GenericPolarGraphTransportR1.lean)

> Generic graph elimination before substitution of the concrete Fock GNS.
> The root graph equality is a premise here; the concrete caller proves it.

**theorem** `F1Fecho.GenericPolarGraphTransport.root_to_polar_graph` (proof elided · prova elidida)

```lean
theorem root_to_polar_graph (T : H →ₗ.[ℂ] H)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (x y : H) (h : (x,y) ∈ T.graph) :
    (x,J y) ∈ CoefficientTomitaSquare.graph T J := …
```

**theorem** `F1Fecho.GenericPolarGraphTransport.mapped_domain_of_polar_graph` (proof elided · prova elidida)

```lean
theorem mapped_domain_of_polar_graph (V : H ≃ₗᵢ[ℂ] E)
    (T : H →ₗ.[ℂ] H) (U : E →ₗ.[ℂ] E)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H)
    (hroot : ∀ x y, (V x,V y) ∈ U.graph ↔ (x,y) ∈ T.graph)
    (x y : H) (h : (x,y) ∈ CoefficientTomitaSquare.graph T J) :
    V x ∈ U.domain := …
```

