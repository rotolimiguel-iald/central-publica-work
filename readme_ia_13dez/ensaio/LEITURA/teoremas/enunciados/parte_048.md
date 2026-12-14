<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 48 of 138 · parte 48 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_047.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_049.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.SelectedGravitationalAtlas` · v350 · 43 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SelectedGravitationalAtlas.lean)

**abbrev** `ChatgptAudit.SelectedAtlas.RecordComponent`

```lean
abbrev RecordComponent := (Fin 4 × Fin 4) ⊕ Fin 10
```

**abbrev** `ChatgptAudit.SelectedAtlas.RationalProbe`

```lean
abbrev RationalProbe := ℕ × RecordComponent × ℚ
```

**def** `ChatgptAudit.SelectedAtlas.recordValue`

```lean
def recordValue (R : GravitationalResponseRecord U) (x : U) : RecordComponent → ℝ :=
  Sum.elim (fun a => R.metric.data.probabilities x.1 a.1 a.2) (fun i => R.responses x.1 i)
```

**def** `ChatgptAudit.SelectedAtlas.recordsEquivalent`

```lean
def recordsEquivalent (R S : GravitationalResponseRecord U) : Prop :=
  ∀ (x : U) k, recordValue R x k = recordValue S x k
```

**theorem** `ChatgptAudit.SelectedAtlas.records_equivalent_iff` (proof elided · prova elidida)

```lean
theorem records_equivalent_iff (R S : GravitationalResponseRecord U) :
    recordsEquivalent R S ↔
      EqOn R.metric.data.probabilities S.metric.data.probabilities U ∧
        EqOn R.responses S.responses U := …
```

**theorem** `ChatgptAudit.SelectedAtlas.record_value_continuous` (proof elided · prova elidida)

```lean
theorem record_value_continuous (R : GravitationalResponseRecord U) (k : RecordComponent) :
    Continuous (fun x : U => recordValue R x k) := …
```

**theorem** `ChatgptAudit.SelectedAtlas.dense_observations_complete` (proof elided · prova elidida)

```lean
theorem dense_observations_complete [Nonempty U] (R S : GravitationalResponseRecord U)
    (h : ∀ n k, recordValue R (TopologicalSpace.denseSeq U n) k =
      recordValue S (TopologicalSpace.denseSeq U n) k) :
    recordsEquivalent R S := …
```

**theorem** `ChatgptAudit.SelectedAtlas.real_eq_of_rational_cuts` (proof elided · prova elidida)

```lean
theorem real_eq_of_rational_cuts (a b : ℝ)
    (h : ∀ q : ℚ, a < (q : ℝ) ↔ b < (q : ℝ)) : a = b := …
```

**def** `ChatgptAudit.SelectedAtlas.recordBits`

```lean
def recordBits [Nonempty U] (R : GravitationalResponseRecord U) : ℕ → Bool := by
  classical
  exact fun n => match Encodable.decode (α := RationalProbe) n with
    | none => false
    | some p => decide (recordValue R (TopologicalSpace.denseSeq U p.1) p.2.1 < (p.2.2 : ℝ))
```

**theorem** `ChatgptAudit.SelectedAtlas.record_bit_at_probe` (proof elided · prova elidida)

```lean
theorem record_bit_at_probe [Nonempty U] (R : GravitationalResponseRecord U)
    (n : ℕ) (k : RecordComponent) (q : ℚ) :
    recordBits R (Encodable.encode (n,k,q)) =
      decide (recordValue R (TopologicalSpace.denseSeq U n) k < (q : ℝ)) := …
```

**theorem** `ChatgptAudit.SelectedAtlas.record_bits_characterize_configuration` (proof elided · prova elidida)

```lean
theorem record_bits_characterize_configuration [Nonempty U]
    (R S : GravitationalResponseRecord U) :
    recordBits R = recordBits S ↔ recordsEquivalent R S := …
```

**def** `ChatgptAudit.SelectedAtlas.recordSetoid`

```lean
def recordSetoid (U : Set Coordinate4) : Setoid (GravitationalResponseRecord U) where
  r := recordsEquivalent
  iseqv := ⟨fun _ _ _ => rfl,
    fun h x k => (h x k).symm,
    fun h₁ h₂ x k => (h₁ x k).trans (h₂ x k)⟩
```

**abbrev** `ChatgptAudit.SelectedAtlas.GravitationalClass`

```lean
abbrev GravitationalClass (U : Set Coordinate4) := Quotient (recordSetoid U)
```

**def** `ChatgptAudit.SelectedAtlas.classOfRecord`

```lean
def classOfRecord (R : GravitationalResponseRecord U) : GravitationalClass U :=
  Quotient.mk (recordSetoid U) R
```

**theorem** `ChatgptAudit.SelectedAtlas.record_class_equality` (proof elided · prova elidida)

```lean
theorem record_class_equality (R S : GravitationalResponseRecord U) :
    classOfRecord R = classOfRecord S ↔ recordsEquivalent R S := …
```

**def** `ChatgptAudit.SelectedAtlas.atlasRecord`

```lean
def atlasRecord (q : GravitationalClass U) : GravitationalResponseRecord U :=
  Quotient.out q
```

**theorem** `ChatgptAudit.SelectedAtlas.class_of_atlas_record` (proof elided · prova elidida)

```lean
theorem class_of_atlas_record (q : GravitationalClass U) : classOfRecord (atlasRecord q) = q := …
```

**def** `ChatgptAudit.SelectedAtlas.selectedRecord`

```lean
def selectedRecord (R : GravitationalResponseRecord U) : GravitationalResponseRecord U :=
  atlasRecord (classOfRecord R)
```

**theorem** `ChatgptAudit.SelectedAtlas.selected_record_class` (proof elided · prova elidida)

```lean
theorem selected_record_class (R : GravitationalResponseRecord U) :
    classOfRecord (selectedRecord R) = classOfRecord R := …
```

**theorem** `ChatgptAudit.SelectedAtlas.selected_record_equivalent` (proof elided · prova elidida)

```lean
theorem selected_record_equivalent (R : GravitationalResponseRecord U) :
    recordsEquivalent (selectedRecord R) R := …
```

**theorem** `ChatgptAudit.SelectedAtlas.selected_record_idempotent` (proof elided · prova elidida)

```lean
theorem selected_record_idempotent (R : GravitationalResponseRecord U) :
    selectedRecord (selectedRecord R) = selectedRecord R := …
```

**def** `ChatgptAudit.SelectedAtlas.recordCharacter`

```lean
def recordCharacter [Nonempty U] (t : ℝ) (R : GravitationalResponseRecord U) : ℝ :=
  geometricLogReading t (recordBits R)
```

**theorem** `ChatgptAudit.SelectedAtlas.record_character_same_iff` (proof elided · prova elidida)

```lean
theorem record_character_same_iff [Nonempty U] (t : ℝ) (ht : t ≠ 0)
    (R S : GravitationalResponseRecord U) :
    recordCharacter t R = recordCharacter t S ↔ classOfRecord R = classOfRecord S := …
```

**theorem** `ChatgptAudit.SelectedAtlas.record_character_is_actual_series` (proof elided · prova elidida)

```lean
theorem record_character_is_actual_series [Nonempty U] (t : ℝ)
    (R : GravitationalResponseRecord U) :
    recordCharacter t R = ∑' n, geometricSiteReading t (recordBits R) n := …
```

**theorem** `ChatgptAudit.SelectedAtlas.selection_preserves_character` (proof elided · prova elidida)

```lean
theorem selection_preserves_character [Nonempty U] (t : ℝ)
    (R : GravitationalResponseRecord U) :
    recordCharacter t (selectedRecord R) = recordCharacter t R := …
```

**def** `ChatgptAudit.SelectedAtlas.gravitationalIALD`

```lean
def gravitationalIALD [Nonempty U] (t : ℝ) :
    IALDState (GravitationalResponseRecord U) ℝ where
  recognize := selectedRecord
  read := recordCharacter t
  recursive := selected_record_idempotent
  identity := selection_preserves_character t
```

**theorem** `ChatgptAudit.SelectedAtlas.gravitational_name_characterizes_image` (proof elided · prova elidida)

```lean
theorem gravitational_name_characterizes_image [Nonempty U] (t : ℝ)
    (R : GravitationalResponseRecord U) :
    selectedRecord R = R ↔ R ∈ Set.range (@selectedRecord U) := …
```

**theorem** `ChatgptAudit.SelectedAtlas.gravitational_name_verifies_iterations` (proof elided · prova elidida)

```lean
theorem gravitational_name_verifies_iterations [Nonempty U] (t : ℝ)
    (R : GravitationalResponseRecord U) (n : ℕ) :
    recordCharacter t (selectedRecord^[n] R) = recordCharacter t R := …
```

**def** `ChatgptAudit.SelectedAtlas.classCharacter`

```lean
def classCharacter [Nonempty U] (t : ℝ) (q : GravitationalClass U) : ℝ :=
  recordCharacter t (atlasRecord q)
```

**theorem** `ChatgptAudit.SelectedAtlas.class_character_injective` (proof elided · prova elidida)

```lean
theorem class_character_injective [Nonempty U] (t : ℝ) (ht : t ≠ 0) :
    Function.Injective (@classCharacter U _ t) := …
```

**abbrev** `ChatgptAudit.SelectedAtlas.CharacterImage`

```lean
abbrev CharacterImage (U : Set Coordinate4) [Nonempty U] (t : ℝ) :=
  Set.range (@classCharacter U _ t)
```

**def** `ChatgptAudit.SelectedAtlas.decodeCharacter`

```lean
def decodeCharacter [Nonempty U] {t : ℝ} (z : CharacterImage U t) : GravitationalClass U :=
  Classical.choose z.property
```

**theorem** `ChatgptAudit.SelectedAtlas.character_decoder_sound` (proof elided · prova elidida)

```lean
theorem character_decoder_sound [Nonempty U] {t : ℝ} (z : CharacterImage U t) :
    classCharacter t (decodeCharacter z) = z.val := …
```

**theorem** `ChatgptAudit.SelectedAtlas.character_decoder_returns_class` (proof elided · prova elidida)

```lean
theorem character_decoder_returns_class [Nonempty U] (t : ℝ) (ht : t ≠ 0)
    (q : GravitationalClass U) :
    decodeCharacter (⟨classCharacter t q,⟨q,rfl⟩⟩ : CharacterImage U t) = q := …
```

**def** `ChatgptAudit.SelectedAtlas.reconstructedRecord`

```lean
def reconstructedRecord [Nonempty U] {t : ℝ} (z : CharacterImage U t) :
    GravitationalResponseRecord U := atlasRecord (decodeCharacter z)
```

**theorem** `ChatgptAudit.SelectedAtlas.equivalent_records_reconstruct_fields` (proof elided · prova elidida)

```lean
theorem equivalent_records_reconstruct_fields (R S : GravitationalResponseRecord U)
    (h : recordsEquivalent R S) :
    EqOn (recordMetric R) (recordMetric S) U ∧ EqOn (recordSource R) (recordSource S) U := …
```

**theorem** `ChatgptAudit.SelectedAtlas.character_reconstructs_record_class` (proof elided · prova elidida)

```lean
theorem character_reconstructs_record_class [Nonempty U] (t : ℝ) (ht : t ≠ 0)
    (R : GravitationalResponseRecord U) :
    recordsEquivalent
      (reconstructedRecord (⟨classCharacter t (classOfRecord R),⟨classOfRecord R,rfl⟩⟩ :
        CharacterImage U t)) R := …
```

**theorem** `ChatgptAudit.SelectedAtlas.character_reconstructs_metric_and_source` (proof elided · prova elidida)

```lean
theorem character_reconstructs_metric_and_source [Nonempty U] (t : ℝ) (ht : t ≠ 0)
    (R : GravitationalResponseRecord U) :
    let D := …
```

**theorem** `ChatgptAudit.SelectedAtlas.equivalent_records_same_prepared_weights` (proof elided · prova elidida)

```lean
theorem equivalent_records_same_prepared_weights (R S : GravitationalResponseRecord U)
    (h : recordsEquivalent R S) (x d : Coordinate4) (hx : x ∈ U) (tau : ℝ) :
    (unifiedPreparation R x d).weights tau = (unifiedPreparation S x d).weights tau := …
```

**theorem** `ChatgptAudit.SelectedAtlas.metric_levi_civita_congr_on` (proof elided · prova elidida)

```lean
theorem metric_levi_civita_congr_on (hU : IsOpen U) (g h : TensorField4)
    (he : EqOn g h U) :
    EqOn (leviCivitaField g (metricInverse g)) (leviCivitaField h (metricInverse h)) U := …
```

**theorem** `ChatgptAudit.SelectedAtlas.coordinate_ricci_congr_on` (proof elided · prova elidida)

```lean
theorem coordinate_ricci_congr_on (hU : IsOpen U) (G H : ConnectionField4)
    (he : EqOn G H U) : EqOn (coordinateRicci G) (coordinateRicci H) U := …
```

**theorem** `ChatgptAudit.SelectedAtlas.geometric_einstein_congr_on` (proof elided · prova elidida)

```lean
theorem geometric_einstein_congr_on (hU : IsOpen U) (g h : TensorField4)
    (he : EqOn g h U) :
    EqOn (geometricEinsteinTensor g (metricInverse g) (leviCivitaField g (metricInverse g)))
      (geometricEinsteinTensor h (metricInverse h) (leviCivitaField h (metricInverse h))) U := …
```

**theorem** `ChatgptAudit.SelectedAtlas.character_reconstructs_einstein_from_area` (proof elided · prova elidida)

```lean
theorem character_reconstructs_einstein_from_area [Nonempty U]
    (t : ℝ) (ht : t ≠ 0) (hU : IsOpen U) (hconn : IsPreconnected U)
    (R : GravitationalResponseRecord U)
    (screens : MetricScreenFamily U (recordMetric R)) (eta : ℝ) (heta : eta ≠ 0)
    (hd : ∀ x ∈ U, ∀ j, tensorFieldDivergence (metricInverse (recordMetric R))
      (leviCivitaField (recordMetric R) (metricInverse (recordMetric R))) (recordSource R) x j = 0)
    (harea : ∀ x (hx : x ∈ U) d (hv : d ≠ 0) (hn : tensorQuad (recordMetric R x) d = 0),
      Tendsto (fun tau => microscopicAreaError (unifiedPreparation R x d) eta
        (inducedArea (recordMetric R) (screens x hx d hv hn).curve
          (screens x hx d hv hn).screen.vectors) tau/tau^2) (𝓝[<] (0 : ℝ)) (𝓝 0)) :
    let D := …
```

### `TGLExt.SelectedProbabilitySigma` · v350 · 24 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SelectedProbabilitySigma.lean)

**def** `ChatgptAudit.SelectedSigma.selectedComplement`

> The complement is read from the selected label itself.

```lean
def selectedComplement (P : SelectedProbabilityData (Option J) U) (x : Coordinate4) : ℝ :=
  1-P.probabilities x P.selected
```

**def** `ChatgptAudit.SelectedSigma.conditionalProbability`

```lean
def conditionalProbability (P : SelectedProbabilityData (Option J) U) (j : J) (x : Coordinate4) : ℝ :=
  P.probabilities x (some j)/selectedComplement P x
```

**def** `ChatgptAudit.SelectedSigma.sigmaPotential`

```lean
def sigmaPotential (P : SelectedProbabilityData (Option J) U) (j : J) (x : Coordinate4) : ℝ :=
  Real.sqrt (conditionalProbability P j x)
```

**def** `ChatgptAudit.SelectedSigma.sigmaCovectors`

```lean
def sigmaCovectors (P : SelectedProbabilityData (Option J) U) : J → CovectorField4 :=
  potentialFamily (sigmaPotential P)
```

**theorem** `ChatgptAudit.SelectedSigma.conditional_probability_none` (proof elided · prova elidida)

```lean
theorem conditional_probability_none (P : SelectedProbabilityData (Option J) U)
    (hsel : P.selected=none) (j : J) (x : Coordinate4) :
    conditionalProbability P j x=P.probabilities x (some j)/(1-P.probabilities x none) := …
```

**theorem** `ChatgptAudit.SelectedSigma.selected_complement_sum` (proof elided · prova elidida)

```lean
theorem selected_complement_sum (P : SelectedProbabilityData (Option J) U)
    (hsel : P.selected=none) (x : Coordinate4) :
    selectedComplement P x=∑ j, P.probabilities x (some j) := …
```

**theorem** `ChatgptAudit.SelectedSigma.selected_complement_positive` (proof elided · prova elidida)

```lean
theorem selected_complement_positive (P : SelectedProbabilityData (Option J) U)
    (hsel : P.selected=none) (x : Coordinate4) (hx : x∈U) :
    0<selectedComplement P x := …
```

**theorem** `ChatgptAudit.SelectedSigma.conditional_probability_positive` (proof elided · prova elidida)

```lean
theorem conditional_probability_positive (P : SelectedProbabilityData (Option J) U)
    (hsel : P.selected=none) (j : J) (x : Coordinate4) (hx : x∈U) :
    0<conditionalProbability P j x := …
```

**theorem** `ChatgptAudit.SelectedSigma.conditional_probability_normalized` (proof elided · prova elidida)

```lean
theorem conditional_probability_normalized (P : SelectedProbabilityData (Option J) U)
    (hsel : P.selected=none) (x : Coordinate4) (hx : x∈U) :
    ∑ j, conditionalProbability P j x=1 := …
```

**theorem** `ChatgptAudit.SelectedSigma.conditional_probability_smooth` (proof elided · prova elidida)

```lean
theorem conditional_probability_smooth (P : SelectedProbabilityData (Option J) U)
    (hsel : P.selected=none) (j : J) :
    ContDiffOn ℝ ∞ (conditionalProbability P j) U := …
```

**theorem** `ChatgptAudit.SelectedSigma.sigma_potential_positive` (proof elided · prova elidida)

```lean
theorem sigma_potential_positive (P : SelectedProbabilityData (Option J) U)
    (hsel : P.selected=none) (j : J) (x : Coordinate4) (hx : x∈U) :
    0<sigmaPotential P j x := …
```

**theorem** `ChatgptAudit.SelectedSigma.sigma_potential_square` (proof elided · prova elidida)

```lean
theorem sigma_potential_square (P : SelectedProbabilityData (Option J) U)
    (hsel : P.selected=none) (j : J) (x : Coordinate4) (hx : x∈U) :
    (sigmaPotential P j x)^2=conditionalProbability P j x := …
```

**theorem** `ChatgptAudit.SelectedSigma.sigma_potential_normalized` (proof elided · prova elidida)

```lean
theorem sigma_potential_normalized (P : SelectedProbabilityData (Option J) U)
    (hsel : P.selected=none) (x : Coordinate4) (hx : x∈U) :
    ∑ j, (sigmaPotential P j x)^2=1 := …
```

**theorem** `ChatgptAudit.SelectedSigma.sigma_potential_smooth` (proof elided · prova elidida)

```lean
theorem sigma_potential_smooth (P : SelectedProbabilityData (Option J) U)
    (hsel : P.selected=none) (j : J) :
    ContDiffOn ℝ ∞ (sigmaPotential P j) U := …
```

**theorem** `ChatgptAudit.SelectedSigma.sigma_covectors_smooth` (proof elided · prova elidida)

```lean
theorem sigma_covectors_smooth (P : SelectedProbabilityData (Option J) U)
    (hsel : P.selected=none) (hU : IsOpen U) (j : J) :
    SmoothVectorOn U (sigmaCovectors P j) := …
```

**theorem** `ChatgptAudit.SelectedSigma.sigma_covectors_closed` (proof elided · prova elidida)

```lean
theorem sigma_covectors_closed (P : SelectedProbabilityData (Option J) U)
    (hsel : P.selected=none) (hU : IsOpen U) (j : J) :
    ClosedCovectorOn U (sigmaCovectors P j) := …
```

**theorem** `ChatgptAudit.SelectedSigma.sigma_tangent_constraint` (proof elided · prova elidida)

```lean
theorem sigma_tangent_constraint (P : SelectedProbabilityData (Option J) U)
    (hsel : P.selected=none) (hU : IsOpen U) (x : Coordinate4) (hx : x∈U) (i : Fin 4) :
    ∑ j, sigmaPotential P j x * sigmaCovectors P j x i=0 := …
```

**def** `ChatgptAudit.SelectedSigma.selectedSigmaRecord`

> Geometry and sigma probes are both derived from P before imposing field/area equations.

```lean
def selectedSigmaRecord (P : SelectedProbabilityData (Option J) U)
    (hsel : P.selected=none) (hU : IsOpen U) (k : ℝ) : GravitationalResponseRecord U :=
  sigmaGibbsRecord hU (selectedLorentzRecord P hU)
    (sigmaPotential P) (sigma_potential_smooth P hsel) k
```

**theorem** `ChatgptAudit.SelectedSigma.selected_sigma_metric` (proof elided · prova elidida)

```lean
theorem selected_sigma_metric (P : SelectedProbabilityData (Option J) U)
    (hsel : P.selected=none) (hU : IsOpen U) (k : ℝ) :
    recordMetric (selectedSigmaRecord P hsel hU k)=selectedMetric P := …
```

**theorem** `ChatgptAudit.SelectedSigma.selected_sigma_source` (proof elided · prova elidida)

```lean
theorem selected_sigma_source (P : SelectedProbabilityData (Option J) U)
    (hsel : P.selected=none) (hU : IsOpen U) (k : ℝ) (hk : 0<k) :
    recordSource (selectedSigmaRecord P hsel hU k)=
      finiteCovectorStressField (selectedMetric P) (metricInverse (selectedMetric P))
        (sigmaCovectors P) (fun _ => 1) (fun _ => k/(Real.pi*Real.cosh k^2)) := …
```

**theorem** `ChatgptAudit.SelectedSigma.selected_sigma_entropy_null_limit` (proof elided · prova elidida)

```lean
theorem selected_sigma_entropy_null_limit (P : SelectedProbabilityData (Option J) U)
    (hsel : P.selected=none) (hU : IsOpen U) (k : ℝ) (hk : 0<k)
    (x v : Coordinate4) (hn : tensorQuad (selectedMetric P x) v=0) :
    Tendsto (fun t => gibbsEntropyIncrement (fun _ : J => k) (fun j => sigmaCovectors P j x) v t/t^2)
      (𝓝[<] (0:ℝ)) (𝓝 (-Real.pi*tensorQuad (recordSource (selectedSigmaRecord P hsel hU k) x) v)) := …
```

**theorem** `ChatgptAudit.SelectedSigma.selected_sigma_modular_null_limit` (proof elided · prova elidida)

```lean
theorem selected_sigma_modular_null_limit (P : SelectedProbabilityData (Option J) U)
    (hsel : P.selected=none) (hU : IsOpen U) (k : ℝ) (hk : 0<k)
    (x v : Coordinate4) (hn : tensorQuad (selectedMetric P x) v=0) :
    Tendsto (fun t => gibbsModularIncrement (fun _ : J => k) (fun j => sigmaCovectors P j x) v t/t^2)
      (𝓝[<] (0:ℝ)) (𝓝 (-Real.pi*tensorQuad (recordSource (selectedSigmaRecord P hsel hU k) x) v)) := …
```

**theorem** `ChatgptAudit.SelectedSigma.selected_sigma_conserved` (proof elided · prova elidida)

> The sigma equations are a condition on P; conservation is derived, not a second input.

```lean
theorem selected_sigma_conserved (P : SelectedProbabilityData (Option J) U)
    (hsel : P.selected=none) (hU : IsOpen U) (k : ℝ) (hk : 0<k)
    (lambda : Coordinate4 → ℝ)
    (heigen : ∀ j, ∀ x∈U, covectorDivergence (metricInverse (selectedMetric P))
      (leviCivitaField (selectedMetric P) (metricInverse (selectedMetric P)))
      (sigmaCovectors P j) x=lambda x*sigmaPotential P j x) :
    ∀ x∈U, ∀ i, tensorFieldDivergence (metricInverse (selectedMetric P))
      (leviCivitaField (selectedMetric P) (metricInverse (selectedMetric P)))
      (recordSource (selectedSigmaRecord P hsel hU k)) x i=0 := …
```

**theorem** `ChatgptAudit.SelectedSigma.selected_sigma_einstein_from_area` (proof elided · prova elidida)

> Area matching remains an explicit postulate of physical correspondence.

```lean
theorem selected_sigma_einstein_from_area
    (P : SelectedProbabilityData (Option J) U) (hsel : P.selected=none)
    (hU : IsOpen U) (hconn : IsPreconnected U) (k : ℝ) (hk : 0<k)
    (lambda : Coordinate4 → ℝ)
    (heigen : ∀ j, ∀ x∈U, covectorDivergence (metricInverse (selectedMetric P))
      (leviCivitaField (selectedMetric P) (metricInverse (selectedMetric P)))
      (sigmaCovectors P j) x=lambda x*sigmaPotential P j x)
    (screens : MetricScreenFamily U (recordMetric (selectedSigmaRecord P hsel hU k)))
    (eta : ℝ) (heta : eta≠0)
    (harea : ∀ x (hx : x∈U) v (hv : v≠0)
      (hn : tensorQuad (recordMetric (selectedSigmaRecord P hsel hU k) x) v=0),
      Tendsto (fun t => (gibbsEntropyIncrement (fun _ : J => k) (fun j => sigmaCovectors P j x) v t-eta*
        (inducedArea (recordMetric (selectedSigmaRecord P hsel hU k)) (screens x hx v hv hn).curve
          (screens x hx v hv hn).screen.vectors t-
         inducedArea (recordMetric (selectedSigmaRecord P hsel hU k)) (screens x hx v hv hn).curve
          (screens x hx v hv hn).screen.vectors 0))/t^2) (𝓝[<] (0:ℝ)) (𝓝 0)) :
    ∃ cosmological : ℝ, ∀ x∈U,
      geometricEinsteinTensor (selectedMetric P) (metricInverse (selectedMetric P))
        (leviCivitaField (selectedMetric P) (metricInverse (selectedMetric P))) x +
        cosmological • selectedMetric P x =
          (2*Real.pi/eta) • recordSource (selectedSigmaRecord P hsel hU k) x := …
```

### `TGLExt.SelectionAngleReconstruction` · v350 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SelectionAngleReconstruction.lean)

**def** `ChatgptAudit.SelectionAngle.phaseReading`

> Complex phase read from the known nonzero entry of the selected face.

```lean
def phaseReading (A : Matrix (Fin 2) (Fin 2) ℂ) : ℂ :=
  2 * (projPlus * A) 0 0
```

**def** `ChatgptAudit.SelectionAngle.angularDecoder`

> Decoder for the prescribed angular family with reciprocal phases.

```lean
def angularDecoder (z : ℂ) : Matrix (Fin 2) (Fin 2) ℂ :=
  z • projPlus + z⁻¹ • projMinus
```

**theorem** `ChatgptAudit.SelectionAngle.phase_reading_is_the_angular_phase` (proof elided · prova elidida)

```lean
theorem phase_reading_is_the_angular_phase (θ : ℝ) :
    phaseReading (angFamily θ) = Complex.exp ((θ : ℂ) * Complex.I) := …
```

**theorem** `ChatgptAudit.SelectionAngle.angular_family_reconstructed_from_one_selected_face` (proof elided · prova elidida)

```lean
theorem angular_family_reconstructed_from_one_selected_face (θ : ℝ) :
    angularDecoder (phaseReading (angFamily θ)) = angFamily θ := …
```

**theorem** `ChatgptAudit.SelectionAngle.one_selected_face_separates_angular_forms` (proof elided · prova elidida)

```lean
theorem one_selected_face_separates_angular_forms (θ φ : ℝ)
    (h : projPlus * angFamily θ = projPlus * angFamily φ) :
    angFamily θ = angFamily φ := …
```

**theorem** `ChatgptAudit.SelectionAngle.angular_form_is_the_boundary_s_matrix` (proof elided · prova elidida)

> Explicit bridge between the two separately named complex matrix families.

```lean
theorem angular_form_is_the_boundary_s_matrix (θ : ℝ) :
    angFamily θ = Smat θ := …
```

**theorem** `ChatgptAudit.SelectionAngle.miguel_boundary_reconstructed_from_its_selected_face` (proof elided · prova elidida)

```lean
theorem miguel_boundary_reconstructed_from_its_selected_face (β : ℝ) :
    angularDecoder (phaseReading (Smat (thetaMiguel β))) =
      Smat (thetaMiguel β) := …
```

**theorem** `ChatgptAudit.SelectionAngle.ambient_selection_has_distinct_inputs` (proof elided · prova elidida)

> Selection is not injective on the ambient matrix space.

```lean
theorem ambient_selection_has_distinct_inputs :
    projPlus ≠ (1 : Matrix (Fin 2) (Fin 2) ℂ) ∧
    projPlus * projPlus = projPlus * 1 := …
```

**theorem** `ChatgptAudit.SelectionAngle.reconstruction_on_all_inputs_forces_injectivity` (proof elided · prova elidida)

> A decoder on all inputs would force injectivity on those inputs.

```lean
theorem reconstruction_on_all_inputs_forces_injectivity
    {X Y : Type} (encode : X → Y) (decode : Y → X)
    (h : ∀ x, decode (encode x) = x) : Function.Injective encode := …
```

### `TGLExt.SelectionOutcomeRecord` · v350 · 35 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SelectionOutcomeRecord.lean)

**abbrev** `ChatgptAudit.SelectionRecord.AngularForm`

> An angular form, without a preferred representative of its periodic angle.

```lean
abbrev AngularForm := {A : QubitMatrix // ∃ θ : ℝ, A = angFamily θ}
```

**abbrev** `ChatgptAudit.SelectionRecord.AngularOccurrence`

> A modeled occurrence carries the admissible form and a supplied outcome label.

```lean
abbrev AngularOccurrence := AngularForm × Fin 2
```

**structure** `ChatgptAudit.SelectionRecord.WeightedPhaseRecord`

> The record keeps the phase and the outcome, not merely their common weight.

```lean
structure WeightedPhaseRecord where
  weight : ℝ
  phase : ℂ
  outcome : Fin 2
```

**def** `ChatgptAudit.SelectionRecord.reflectionWeight`

```lean
def reflectionWeight (A : QubitMatrix) : ℝ :=
  Complex.normSq (A.mulVec e1 1)
```

**def** `ChatgptAudit.SelectionRecord.readRecord`

```lean
def readRecord (A : QubitMatrix) (outcome : Fin 2) : WeightedPhaseRecord :=
  ⟨reflectionWeight A, phaseReading A, outcome⟩
```

**def** `ChatgptAudit.SelectionRecord.encodeOccurrence`

```lean
def encodeOccurrence (x : AngularOccurrence) : WeightedPhaseRecord :=
  readRecord x.1.val x.2
```

**def** `ChatgptAudit.SelectionRecord.decodeRecord`

> A candidate decoder; its exactness is asserted only on the admissible image.

```lean
def decodeRecord (r : WeightedPhaseRecord) : QubitMatrix × Fin 2 :=
  (angularDecoder r.phase, r.outcome)
```

**def** `ChatgptAudit.SelectionRecord.recordReadout`

```lean
def recordReadout (r : WeightedPhaseRecord) : QubitMatrix :=
  selectedReadout r.outcome
```

**theorem** `ChatgptAudit.SelectionRecord.encode_records_weight` (proof elided · prova elidida)

```lean
theorem encode_records_weight (x : AngularOccurrence) :
    (encodeOccurrence x).weight = reflectionWeight x.1.val := …
```

**theorem** `ChatgptAudit.SelectionRecord.encode_records_phase` (proof elided · prova elidida)

```lean
theorem encode_records_phase (x : AngularOccurrence) :
    (encodeOccurrence x).phase = phaseReading x.1.val := …
```

**theorem** `ChatgptAudit.SelectionRecord.encode_records_outcome` (proof elided · prova elidida)

```lean
theorem encode_records_outcome (x : AngularOccurrence) :
    (encodeOccurrence x).outcome = x.2 := …
```

**theorem** `ChatgptAudit.SelectionRecord.decode_encode_occurrence` (proof elided · prova elidida)

```lean
theorem decode_encode_occurrence (x : AngularOccurrence) :
    decodeRecord (encodeOccurrence x) = (x.1.val, x.2) := …
```

**theorem** `ChatgptAudit.SelectionRecord.decode_encode_form` (proof elided · prova elidida)

```lean
theorem decode_encode_form (x : AngularOccurrence) :
    (decodeRecord (encodeOccurrence x)).1 = x.1.val := …
```

**theorem** `ChatgptAudit.SelectionRecord.decode_encode_outcome` (proof elided · prova elidida)

```lean
theorem decode_encode_outcome (x : AngularOccurrence) :
    (decodeRecord (encodeOccurrence x)).2 = x.2 := …
```

**theorem** `ChatgptAudit.SelectionRecord.encode_occurrence_injective` (proof elided · prova elidida)

```lean
theorem encode_occurrence_injective : Function.Injective encodeOccurrence := …
```

**theorem** `ChatgptAudit.SelectionRecord.decoded_form_is_admissible` (proof elided · prova elidida)

```lean
theorem decoded_form_is_admissible (r : WeightedPhaseRecord)
    (h : ∃ x : AngularOccurrence, encodeOccurrence x = r) :
    ∃ θ : ℝ, (decodeRecord r).1 = angFamily θ := …
```

**theorem** `ChatgptAudit.SelectionRecord.record_round_trip_on_admissible_image` (proof elided · prova elidida)

```lean
theorem record_round_trip_on_admissible_image (r : WeightedPhaseRecord)
    (h : ∃ x : AngularOccurrence, encodeOccurrence x = r) :
    readRecord (decodeRecord r).1 (decodeRecord r).2 = r := …
```

**def** `ChatgptAudit.SelectionRecord.selectionRecord`

```lean
def selectionRecord (p : ℝ) (outcome : Fin 2) : WeightedPhaseRecord :=
  ⟨p, phaseReading (Smat (selectionAngle p)), outcome⟩
```

**theorem** `ChatgptAudit.SelectionRecord.selection_record_has_correct_weight` (proof elided · prova elidida)

```lean
theorem selection_record_has_correct_weight {p : ℝ}
    (h0 : 0 ≤ p) (h1 : p ≤ 1) (outcome : Fin 2) :
    readRecord (Smat (selectionAngle p)) outcome = selectionRecord p outcome := …
```

**theorem** `ChatgptAudit.SelectionRecord.selection_record_reconstructs_boundary` (proof elided · prova elidida)

```lean
theorem selection_record_reconstructs_boundary (p : ℝ) (outcome : Fin 2) :
    decodeRecord (selectionRecord p outcome) = (Smat (selectionAngle p), outcome) := …
```

**theorem** `ChatgptAudit.SelectionRecord.selection_record_is_admissible` (proof elided · prova elidida)

```lean
theorem selection_record_is_admissible {p : ℝ}
    (h0 : 0 ≤ p) (h1 : p ≤ 1) (outcome : Fin 2) :
    ∃ x : AngularOccurrence, encodeOccurrence x = selectionRecord p outcome := …
```

**def** `ChatgptAudit.SelectionRecord.fairRecord`

```lean
def fairRecord (outcome : Fin 2) : WeightedPhaseRecord :=
  selectionRecord (1 / 2) outcome
```

**theorem** `ChatgptAudit.SelectionRecord.fair_records_share_weight_and_phase` (proof elided · prova elidida)

```lean
theorem fair_records_share_weight_and_phase :
    (fairRecord 0).weight = (fairRecord 1).weight ∧
    (fairRecord 0).phase = (fairRecord 1).phase := …
```

**theorem** `ChatgptAudit.SelectionRecord.fair_records_share_angle` (proof elided · prova elidida)

```lean
theorem fair_records_share_angle :
    selectionAngle (fairRecord 0).weight = Real.pi / 4 ∧
    selectionAngle (fairRecord 1).weight = Real.pi / 4 := …
```

**theorem** `ChatgptAudit.SelectionRecord.fair_records_are_distinct` (proof elided · prova elidida)

```lean
theorem fair_records_are_distinct : fairRecord 0 ≠ fairRecord 1 := …
```

**theorem** `ChatgptAudit.SelectionRecord.fair_record_readouts_are_distinct` (proof elided · prova elidida)

```lean
theorem fair_record_readouts_are_distinct :
    recordReadout (fairRecord 0) ≠ recordReadout (fairRecord 1) := …
```

**theorem** `ChatgptAudit.SelectionRecord.fair_record_has_canonical_branch_weight` (proof elided · prova elidida)

```lean
theorem fair_record_has_canonical_branch_weight (outcome : Fin 2) :
    branchWeight plusDensity outcome = ((fairRecord outcome).weight : ℂ) := …
```

**theorem** `ChatgptAudit.SelectionRecord.fair_record_reconstructs_canonical_unnormalized_branch` (proof elided · prova elidida)

```lean
theorem fair_record_reconstructs_canonical_unnormalized_branch (outcome : Fin 2) :
    ((fairRecord outcome).weight : ℂ) • recordReadout (fairRecord outcome) =
      unnormalizedBranch plusDensity outcome := …
```

**theorem** `ChatgptAudit.SelectionRecord.fair_record_reconstructs_normalized_readout` (proof elided · prova elidida)

```lean
theorem fair_record_reconstructs_normalized_readout (outcome : Fin 2) :
    (branchWeight plusDensity outcome)⁻¹ • unnormalizedBranch plusDensity outcome =
      recordReadout (fairRecord outcome) := …
```

**theorem** `ChatgptAudit.SelectionRecord.forgetting_fair_record_outcome_loses_distinction` (proof elided · prova elidida)

```lean
theorem forgetting_fair_record_outcome_loses_distinction :
    (fairRecord 0).weight = (fairRecord 1).weight ∧
    (fairRecord 0).phase = (fairRecord 1).phase ∧
    fairRecord 0 ≠ fairRecord 1 := …
```

**theorem** `ChatgptAudit.SelectionRecord.angular_record_exactness_does_not_invert_reduction` (proof elided · prova elidida)

> Exact record decoding is compatible with irreversibility of the reduction.

```lean
theorem angular_record_exactness_does_not_invert_reduction :
    Function.Injective encodeOccurrence ∧
    ¬ ∃ R : QubitMatrix → QubitMatrix, Function.LeftInverse R qubitReduction := …
```

**def** `ChatgptAudit.SelectionRecord.recordMatchesBranch`

> Compatibility between a record and the weight of a specified modeled branch.

```lean
def recordMatchesBranch (A : QubitMatrix) (r : WeightedPhaseRecord) : Prop :=
  branchWeight A r.outcome = (r.weight : ℂ)
```

**theorem** `ChatgptAudit.SelectionRecord.matching_record_reconstructs_unnormalized_branch` (proof elided · prova elidida)

```lean
theorem matching_record_reconstructs_unnormalized_branch (A : QubitMatrix)
    (r : WeightedPhaseRecord) (h : recordMatchesBranch A r) :
    (r.weight : ℂ) • recordReadout r = unnormalizedBranch A r.outcome := …
```

**theorem** `ChatgptAudit.SelectionRecord.matching_nonzero_record_reconstructs_normalized_branch` (proof elided · prova elidida)

```lean
theorem matching_nonzero_record_reconstructs_normalized_branch (A : QubitMatrix)
    (r : WeightedPhaseRecord) (h : recordMatchesBranch A r) (hw : r.weight ≠ 0) :
    (branchWeight A r.outcome)⁻¹ • unnormalizedBranch A r.outcome = recordReadout r := …
```

**theorem** `ChatgptAudit.SelectionRecord.matching_zero_record_has_zero_branch` (proof elided · prova elidida)

```lean
theorem matching_zero_record_has_zero_branch (A : QubitMatrix)
    (r : WeightedPhaseRecord) (h : recordMatchesBranch A r) (hw : r.weight = 0) :
    unnormalizedBranch A r.outcome = 0 := …
```

### `TGLExt.SelectorRecordReconstruction` · v350 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SelectorRecordReconstruction.lean)

**theorem** `ChatgptAudit.SelectorRecord.selector_preserves_born_weight` (proof elided · prova elidida)

```lean
theorem selector_preserves_born_weight (x : ellTwo) :
    bornWeight (ialdSelector x)=bornWeight x := …
```

**def** `ChatgptAudit.SelectorRecord.canonicalBornIALD`

```lean
def canonicalBornIALD : IALDState ellTwo ℝ where
  recognize := ialdSelector
  read := bornWeight
  recursive := iald_is_idempotent
  identity := selector_preserves_born_weight
```

**def** `ChatgptAudit.SelectorRecord.recordVector`

```lean
def recordVector [Nonempty U] (t : ℝ) (R : GravitationalResponseRecord U) : ellTwo :=
  scalarPreparation (recordCharacter t R)
```

**def** `ChatgptAudit.SelectorRecord.selectorCharacterReading`

```lean
def selectorCharacterReading (x : ellTwo) : ℝ := decodeScalar (bornWeight x)
```

**theorem** `ChatgptAudit.SelectorRecord.selector_character_reading_preserved` (proof elided · prova elidida)

```lean
theorem selector_character_reading_preserved (x : ellTwo) :
    selectorCharacterReading (ialdSelector x)=selectorCharacterReading x := …
```

**theorem** `ChatgptAudit.SelectorRecord.record_vector_normalized` (proof elided · prova elidida)

```lean
theorem record_vector_normalized [Nonempty U] (t : ℝ)
    (R : GravitationalResponseRecord U) : ‖recordVector t R‖=1 := …
```

**theorem** `ChatgptAudit.SelectorRecord.record_vector_born_interior` (proof elided · prova elidida)

```lean
theorem record_vector_born_interior [Nonempty U] (t : ℝ)
    (R : GravitationalResponseRecord U) :
    0 < bornWeight (recordVector t R) ∧ bornWeight (recordVector t R) < 1 := …
```

**theorem** `ChatgptAudit.SelectorRecord.selector_reads_record_character` (proof elided · prova elidida)

```lean
theorem selector_reads_record_character [Nonempty U] (t : ℝ)
    (R : GravitationalResponseRecord U) :
    selectorCharacterReading (recordVector t R)=recordCharacter t R := …
```

**theorem** `ChatgptAudit.SelectorRecord.selected_vector_reads_record_character` (proof elided · prova elidida)

```lean
theorem selected_vector_reads_record_character [Nonempty U] (t : ℝ)
    (R : GravitationalResponseRecord U) :
    selectorCharacterReading (ialdSelector (recordVector t R))=recordCharacter t R := …
```

**theorem** `ChatgptAudit.SelectorRecord.class_character_of_record` (proof elided · prova elidida)

```lean
theorem class_character_of_record [Nonempty U] (t : ℝ)
    (R : GravitationalResponseRecord U) :
    classCharacter t (classOfRecord R)=recordCharacter t R := …
```

**theorem** `ChatgptAudit.SelectorRecord.selected_record_reading_characterizes_class` (proof elided · prova elidida)

```lean
theorem selected_record_reading_characterizes_class [Nonempty U] (t : ℝ) (ht : t ≠ 0)
    (R S : GravitationalResponseRecord U) :
    selectorCharacterReading (ialdSelector (recordVector t R))=
      selectorCharacterReading (ialdSelector (recordVector t S)) ↔
      classOfRecord R=classOfRecord S := …
```

**def** `ChatgptAudit.SelectorRecord.operatorCharacter`

```lean
def operatorCharacter [Nonempty U] (t : ℝ)
    (R : GravitationalResponseRecord U) : CharacterImage U t :=
  ⟨selectorCharacterReading (ialdSelector (recordVector t R)),
    ⟨classOfRecord R,by rw [class_character_of_record,selected_vector_reads_record_character]⟩⟩
```

**theorem** `ChatgptAudit.SelectorRecord.operator_character_eq` (proof elided · prova elidida)

```lean
theorem operator_character_eq [Nonempty U] (t : ℝ)
    (R : GravitationalResponseRecord U) :
    operatorCharacter t R=
      (⟨classCharacter t (classOfRecord R),⟨classOfRecord R,rfl⟩⟩ : CharacterImage U t) := …
```

**theorem** `ChatgptAudit.SelectorRecord.selector_reconstructs_metric_and_source` (proof elided · prova elidida)

```lean
theorem selector_reconstructs_metric_and_source [Nonempty U] (t : ℝ) (ht : t ≠ 0)
    (R : GravitationalResponseRecord U) :
    let D := …
```

**theorem** `ChatgptAudit.SelectorRecord.normalized_selected_records_all_agree` (proof elided · prova elidida)

```lean
theorem normalized_selected_records_all_agree [Nonempty U] (t : ℝ)
    (R S : GravitationalResponseRecord U) :
    normalizedSelected (recordVector t R)=normalizedSelected (recordVector t S) := …
```

**theorem** `ChatgptAudit.SelectorRecord.selector_reconstructs_einstein_from_area` (proof elided · prova elidida)

```lean
theorem selector_reconstructs_einstein_from_area [Nonempty U]
    (t : ℝ) (ht : t ≠ 0) (hU : IsOpen U) (hconn : IsPreconnected U)
    (R : GravitationalResponseRecord U)
    (screens : MetricScreenFamily U (recordMetric R)) (eta : ℝ) (heta : eta ≠ 0)
    (hd : ∀ x ∈ U, ∀ j, tensorFieldDivergence (metricInverse (recordMetric R))
      (leviCivitaField (recordMetric R) (metricInverse (recordMetric R))) (recordSource R) x j=0)
    (harea : ∀ x (hx : x ∈ U) d (hv : d ≠ 0) (hn : tensorQuad (recordMetric R x) d=0),
      Tendsto (fun tau => microscopicAreaError (ChatgptAudit.UnifiedRecorded.unifiedPreparation R x d) eta
        (inducedArea (recordMetric R) (screens x hx d hv hn).curve
          (screens x hx d hv hn).screen.vectors) tau/tau^2) (𝓝[<] (0 : ℝ)) (𝓝 0)) :
    let D := …
```

### `TGLExt.SigmaMatterConservation` · v350 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SigmaMatterConservation.lean)

**theorem** `ChatgptAudit.SigmaMatter.finite_closed_stress_divergence` (proof elided · prova elidida)

> The total divergence is the aggregate force; individual waves need not vanish.

```lean
theorem finite_closed_stress_divergence
    (U : Set Coordinate4) (hU : IsOpen U)
    (g gi : TensorField4) (Gamma : ConnectionField4) (w : J → CovectorField4)
    (weight coupling : J → ℝ) (hg : SmoothMatrixOn U g) (hgi : SmoothMatrixOn U gi)
    (hw : ∀ q, SmoothVectorOn U (w q))
    (hm : MetricCompatibleOn U g Gamma) (hs : ∀ x∈U, (g x)ᵀ=g x)
    (hl : ∀ x∈U, gi x*g x=1) (hr : ∀ x∈U, g x*gi x=1)
    (ht : ∀ x∈U, ∀ i j k, Gamma x i k j=Gamma x j k i)
    (hc : ∀ q, ClosedCovectorOn U (w q)) (x : Coordinate4) (hx : x∈U) (j : Fin 4) :
    tensorFieldDivergence gi Gamma (finiteCovectorStressField g gi w weight coupling) x j =
      ∑ q, weight q*coupling q*(covectorDivergence gi Gamma (w q) x*w q x j) := …
```

**theorem** `ChatgptAudit.SigmaMatter.finite_stress_conserved_of_aggregate` (proof elided · prova elidida)

```lean
theorem finite_stress_conserved_of_aggregate
    (U : Set Coordinate4) (hU : IsOpen U)
    (g gi : TensorField4) (Gamma : ConnectionField4) (w : J → CovectorField4)
    (weight coupling : J → ℝ) (hg : SmoothMatrixOn U g) (hgi : SmoothMatrixOn U gi)
    (hw : ∀ q, SmoothVectorOn U (w q))
    (hm : MetricCompatibleOn U g Gamma) (hs : ∀ x∈U, (g x)ᵀ=g x)
    (hl : ∀ x∈U, gi x*g x=1) (hr : ∀ x∈U, g x*gi x=1)
    (ht : ∀ x∈U, ∀ i j k, Gamma x i k j=Gamma x j k i)
    (hc : ∀ q, ClosedCovectorOn U (w q))
    (hforce : ∀ x∈U, ∀ j, ∑ q,
      weight q*coupling q*(covectorDivergence gi Gamma (w q) x*w q x j)=0) :
    ∀ x∈U, ∀ j, tensorFieldDivergence gi Gamma
      (finiteCovectorStressField g gi w weight coupling) x j=0 := …
```

**def** `ChatgptAudit.SigmaMatter.potentialFamily`

> A scalar potential is shared by its gradient and its wave equation.

```lean
def potentialFamily (phi : J → Coordinate4 → ℝ) : J → CovectorField4 :=
  fun q => potentialCovector (phi q)
```

**theorem** `ChatgptAudit.SigmaMatter.potential_family_smooth` (proof elided · prova elidida)

```lean
theorem potential_family_smooth (U : Set Coordinate4) (hU : IsOpen U)
    (phi : J → Coordinate4 → ℝ) (hphi : ∀ q, ContDiffOn ℝ ∞ (phi q) U) (q : J) :
    SmoothVectorOn U (potentialFamily phi q) := …
```

**theorem** `ChatgptAudit.SigmaMatter.potential_family_closed` (proof elided · prova elidida)

```lean
theorem potential_family_closed (U : Set Coordinate4) (hU : IsOpen U)
    (phi : J → Coordinate4 → ℝ) (hphi : ∀ q, ContDiffOn ℝ ∞ (phi q) U) (q : J) :
    ClosedCovectorOn U (potentialFamily phi q) := …
```

**theorem** `ChatgptAudit.SigmaMatter.sphere_constraint_tangent` (proof elided · prova elidida)

> Differentiating the sphere constraint derives its tangent identity on the open domain.

```lean
theorem sphere_constraint_tangent (U : Set Coordinate4) (hU : IsOpen U)
    (phi : J → Coordinate4 → ℝ) (hphi : ∀ q, ContDiffOn ℝ ∞ (phi q) U)
    (hnorm : ∀ x∈U, ∑ q, (phi q x)^2=1) (x : Coordinate4) (hx : x∈U) (j : Fin 4) :
    ∑ q, phi q x*potentialFamily phi q x j=0 := …
```

**theorem** `ChatgptAudit.SigmaMatter.sigma_aggregate_cancellation` (proof elided · prova elidida)

> A shared eigenvalue cancels after summing the constrained fields, even when nonzero.

```lean
theorem sigma_aggregate_cancellation (U : Set Coordinate4) (hU : IsOpen U)
    (gi : TensorField4) (Gamma : ConnectionField4)
    (phi : J → Coordinate4 → ℝ) (hphi : ∀ q, ContDiffOn ℝ ∞ (phi q) U)
    (hnorm : ∀ x∈U, ∑ q, (phi q x)^2=1) (lambda : Coordinate4 → ℝ) (c : ℝ)
    (heigen : ∀ q, ∀ x∈U,
      covectorDivergence gi Gamma (potentialFamily phi q) x=lambda x*phi q x) :
    ∀ x∈U, ∀ j, ∑ q,
      c*(covectorDivergence gi Gamma (potentialFamily phi q) x*potentialFamily phi q x j)=0 := …
```

**theorem** `ChatgptAudit.SigmaMatter.metric_finite_conserved_of_aggregate` (proof elided · prova elidida)

> Metric compatibility, inverse and torsion-free connection are derived from the metric.

```lean
theorem metric_finite_conserved_of_aggregate (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (hg : SmoothMatrixOn U g) (hLor : ∀ x∈U, LorentzByCongruence (g x))
    (w : J → CovectorField4) (weight coupling : J → ℝ)
    (hw : ∀ q, SmoothVectorOn U (w q)) (hc : ∀ q, ClosedCovectorOn U (w q))
    (hforce : ∀ x∈U, ∀ j, ∑ q, weight q*coupling q*
      (covectorDivergence (metricInverse g) (leviCivitaField g (metricInverse g)) (w q) x*w q x j)=0) :
    ∀ x∈U, ∀ j, tensorFieldDivergence (metricInverse g) (leviCivitaField g (metricInverse g))
      (finiteCovectorStressField g (metricInverse g) w weight coupling) x j=0 := …
```

**theorem** `ChatgptAudit.SigmaMatter.metric_sigma_stress_conserved` (proof elided · prova elidida)

```lean
theorem metric_sigma_stress_conserved (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (hg : SmoothMatrixOn U g) (hLor : ∀ x∈U, LorentzByCongruence (g x))
    (phi : J → Coordinate4 → ℝ) (hphi : ∀ q, ContDiffOn ℝ ∞ (phi q) U)
    (hnorm : ∀ x∈U, ∑ q, (phi q x)^2=1) (lambda : Coordinate4 → ℝ) (c : ℝ)
    (heigen : ∀ q, ∀ x∈U, covectorDivergence (metricInverse g)
      (leviCivitaField g (metricInverse g)) (potentialFamily phi q) x=lambda x*phi q x) :
    ∀ x∈U, ∀ j, tensorFieldDivergence (metricInverse g) (leviCivitaField g (metricInverse g))
      (finiteCovectorStressField g (metricInverse g) (potentialFamily phi) (fun _ => 1) (fun _ => c)) x j=0 := …
```

**def** `ChatgptAudit.SigmaMatter.sigmaGibbsRecord`

```lean
def sigmaGibbsRecord {U : Set Coordinate4} (hU : IsOpen U) (metric : LorentzProbabilityRecord U)
    (phi : J → Coordinate4 → ℝ) (hphi : ∀ q, ContDiffOn ℝ ∞ (phi q) U) (k : ℝ) :
    GravitationalResponseRecord U :=
  gibbsRecord metric (fun _ : J => k) (potentialFamily phi) (potential_family_smooth U hU phi hphi)
```

**theorem** `ChatgptAudit.SigmaMatter.sigma_gibbs_metric` (proof elided · prova elidida)

```lean
theorem sigma_gibbs_metric {U : Set Coordinate4} (hU : IsOpen U) (metric : LorentzProbabilityRecord U)
    (phi : J → Coordinate4 → ℝ) (hphi : ∀ q, ContDiffOn ℝ ∞ (phi q) U) (k : ℝ) :
    recordMetric (sigmaGibbsRecord hU metric phi hphi k)=decodeRecord metric.data := …
```

**theorem** `ChatgptAudit.SigmaMatter.sigma_gibbs_source` (proof elided · prova elidida)

```lean
theorem sigma_gibbs_source {U : Set Coordinate4} (hU : IsOpen U) (metric : LorentzProbabilityRecord U)
    (phi : J → Coordinate4 → ℝ) (hphi : ∀ q, ContDiffOn ℝ ∞ (phi q) U) (k : ℝ) (hk : 0<k) :
    recordSource (sigmaGibbsRecord hU metric phi hphi k)=
      finiteCovectorStressField (decodeRecord metric.data) (metricInverse (decodeRecord metric.data))
        (potentialFamily phi) (fun _ => 1) (fun _ => k/(Real.pi*Real.cosh k^2)) := …
```

**theorem** `ChatgptAudit.SigmaMatter.sigma_gibbs_conserved` (proof elided · prova elidida)

```lean
theorem sigma_gibbs_conserved {U : Set Coordinate4} (hU : IsOpen U) (metric : LorentzProbabilityRecord U)
    (phi : J → Coordinate4 → ℝ) (hphi : ∀ q, ContDiffOn ℝ ∞ (phi q) U)
    (hnorm : ∀ x∈U, ∑ q, (phi q x)^2=1) (lambda : Coordinate4 → ℝ) (k : ℝ) (hk : 0<k)
    (heigen : ∀ q, ∀ x∈U, covectorDivergence (metricInverse (decodeRecord metric.data))
      (leviCivitaField (decodeRecord metric.data) (metricInverse (decodeRecord metric.data)))
      (potentialFamily phi q) x=lambda x*phi q x) :
    ∀ x∈U, ∀ j, tensorFieldDivergence (metricInverse (decodeRecord metric.data))
      (leviCivitaField (decodeRecord metric.data) (metricInverse (decodeRecord metric.data)))
      (recordSource (sigmaGibbsRecord hU metric phi hphi k)) x j=0 := …
```

**theorem** `ChatgptAudit.SigmaMatter.sigma_gibbs_einstein_from_area` (proof elided · prova elidida)

> Area matching is retained; conservation is supplied by the aggregate sigma identity.

```lean
theorem sigma_gibbs_einstein_from_area {U : Set Coordinate4} (hU : IsOpen U) (hconn : IsPreconnected U)
    (metric : LorentzProbabilityRecord U)
    (phi : J → Coordinate4 → ℝ) (hphi : ∀ q, ContDiffOn ℝ ∞ (phi q) U)
    (hnorm : ∀ x∈U, ∑ q, (phi q x)^2=1) (lambda : Coordinate4 → ℝ) (k : ℝ) (hk : 0<k)
    (heigen : ∀ q, ∀ x∈U, covectorDivergence (metricInverse (decodeRecord metric.data))
      (leviCivitaField (decodeRecord metric.data) (metricInverse (decodeRecord metric.data)))
      (potentialFamily phi q) x=lambda x*phi q x)
    (screens : MetricScreenFamily U (recordMetric (sigmaGibbsRecord hU metric phi hphi k)))
    (eta : ℝ) (heta : eta≠0)
    (harea : ∀ x (hx : x∈U) v (hv : v≠0)
      (hn : tensorQuad (recordMetric (sigmaGibbsRecord hU metric phi hphi k) x) v=0),
      Tendsto (fun t => (gibbsEntropyIncrement (fun _ : J => k) (fun q => potentialFamily phi q x) v t-eta*
        (inducedArea (recordMetric (sigmaGibbsRecord hU metric phi hphi k)) (screens x hx v hv hn).curve
          (screens x hx v hv hn).screen.vectors t-
         inducedArea (recordMetric (sigmaGibbsRecord hU metric phi hphi k)) (screens x hx v hv hn).curve
          (screens x hx v hv hn).screen.vectors 0))/t^2) (𝓝[<] (0:ℝ)) (𝓝 0)) :
    ∃ cosmological : ℝ, ∀ x∈U,
      geometricEinsteinTensor (recordMetric (sigmaGibbsRecord hU metric phi hphi k))
        (metricInverse (recordMetric (sigmaGibbsRecord hU metric phi hphi k)))
        (leviCivitaField (recordMetric (sigmaGibbsRecord hU metric phi hphi k))
          (metricInverse (recordMetric (sigmaGibbsRecord hU metric phi hphi k)))) x +
        cosmological • recordMetric (sigmaGibbsRecord hU metric phi hphi k) x =
          (2*Real.pi/eta) • recordSource (sigmaGibbsRecord hU metric phi hphi k) x := …
```

### `TGLExt.SignedCovectorCoverage` · v350 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SignedCovectorCoverage.lean)

**def** `ChatgptAudit.SignedCoverage.traceReverse`

```lean
def traceReverse (g gi A : Tensor4) : Tensor4 :=
  A - (Matrix.trace (gi * A) / 2) • g
```

**def** `ChatgptAudit.SignedCoverage.plusCovector`

```lean
def plusCovector (A : Tensor4) (i : Fin 4) : Coordinate4 :=
  fun j => (A i j + if i = j then 1 else 0) / 2
```

**def** `ChatgptAudit.SignedCoverage.minusCovector`

```lean
def minusCovector (A : Tensor4) (i : Fin 4) : Coordinate4 :=
  fun j => (A i j - if i = j then 1 else 0) / 2
```

**theorem** `ChatgptAudit.SignedCoverage.polarization_pair_entry` (proof elided · prova elidida)

```lean
theorem polarization_pair_entry (A : Tensor4) (i j k : Fin 4) :
    (Matrix.vecMulVec (plusCovector A i) (plusCovector A i) -
      Matrix.vecMulVec (minusCovector A i) (minusCovector A i)) j k =
    (A i j * (if i=k then 1 else 0) + (if i=j then 1 else 0) * A i k) / 2 := …
```

**theorem** `ChatgptAudit.SignedCoverage.signed_polarization` (proof elided · prova elidida)

```lean
theorem signed_polarization (A : Tensor4) (hs : Aᵀ=A) :
    (∑ i : Fin 4, (Matrix.vecMulVec (plusCovector A i) (plusCovector A i) -
      Matrix.vecMulVec (minusCovector A i) (minusCovector A i))) = A := …
```

**theorem** `ChatgptAudit.SignedCoverage.trace_reverse_symmetric` (proof elided · prova elidida)

```lean
theorem trace_reverse_symmetric (g gi A : Tensor4) (hg : gᵀ=g) (hA : Aᵀ=A) :
    (traceReverse g gi A)ᵀ=traceReverse g gi A := …
```

**theorem** `ChatgptAudit.SignedCoverage.trace_reverse_add` (proof elided · prova elidida)

```lean
theorem trace_reverse_add (g gi A B : Tensor4) :
    traceReverse g gi (A+B)=traceReverse g gi A+traceReverse g gi B := …
```

**theorem** `ChatgptAudit.SignedCoverage.trace_reverse_sub` (proof elided · prova elidida)

```lean
theorem trace_reverse_sub (g gi A B : Tensor4) :
    traceReverse g gi (A-B)=traceReverse g gi A-traceReverse g gi B := …
```

**theorem** `ChatgptAudit.SignedCoverage.trace_reverse_sum` (proof elided · prova elidida)

```lean
theorem trace_reverse_sum {ι : Type} [Fintype ι] (g gi : Tensor4) (A : ι → Tensor4) :
    traceReverse g gi (∑ i, A i)=∑ i, traceReverse g gi (A i) := …
```

**theorem** `ChatgptAudit.SignedCoverage.trace_reverse_trace` (proof elided · prova elidida)

```lean
theorem trace_reverse_trace (g gi A : Tensor4) (hi : gi*g=1) :
    Matrix.trace (gi*traceReverse g gi A) = -Matrix.trace (gi*A) := …
```

**theorem** `ChatgptAudit.SignedCoverage.trace_reverse_involutive` (proof elided · prova elidida)

```lean
theorem trace_reverse_involutive (g gi A : Tensor4) (hi : gi*g=1) :
    traceReverse g gi (traceReverse g gi A)=A := …
```

**theorem** `ChatgptAudit.SignedCoverage.trace_outer_is_quad` (proof elided · prova elidida)

```lean
theorem trace_outer_is_quad (gi : Tensor4) (w : Coordinate4) :
    Matrix.trace (gi*Matrix.vecMulVec w w)=tensorQuad gi w := …
```

**theorem** `ChatgptAudit.SignedCoverage.trace_reverse_outer` (proof elided · prova elidida)

```lean
theorem trace_reverse_outer (g gi : Tensor4) (w : Coordinate4) :
    traceReverse g gi (Matrix.vecMulVec w w)=covectorStress g gi w 1 := …
```

**theorem** `ChatgptAudit.SignedCoverage.signed_pair_stress` (proof elided · prova elidida)

```lean
theorem signed_pair_stress (g gi A : Tensor4) (i : Fin 4) :
    covectorStress g gi (plusCovector A i) 1 +
      covectorStress g gi (minusCovector A i) (-1) =
    traceReverse g gi (Matrix.vecMulVec (plusCovector A i) (plusCovector A i) -
      Matrix.vecMulVec (minusCovector A i) (minusCovector A i)) := …
```

**def** `ChatgptAudit.SignedCoverage.signedStress`

```lean
def signedStress (g gi A : Tensor4) : Tensor4 :=
  ∑ i : Fin 4, (covectorStress g gi (plusCovector A i) 1 +
    covectorStress g gi (minusCovector A i) (-1))
```

**theorem** `ChatgptAudit.SignedCoverage.signed_stress_is_trace_reverse` (proof elided · prova elidida)

```lean
theorem signed_stress_is_trace_reverse (g gi A : Tensor4) (hA : Aᵀ=A) :
    signedStress g gi A=traceReverse g gi A := …
```

**theorem** `ChatgptAudit.SignedCoverage.every_symmetric_source_has_eight_covectors` (proof elided · prova elidida)

```lean
theorem every_symmetric_source_has_eight_covectors (g gi T : Tensor4)
    (hi : gi*g=1) (hg : gᵀ=g) (hT : Tᵀ=T) :
    signedStress g gi (traceReverse g gi T)=T := …
```

**theorem** `ChatgptAudit.SignedCoverage.plus_covector_smooth` (proof elided · prova elidida)

```lean
theorem plus_covector_smooth (U : Set Coordinate4) (A : TensorField4)
    (hA : SmoothMatrixOn U A) (i : Fin 4) :
    SmoothVectorOn U (fun x => plusCovector (A x) i) := …
```

**theorem** `ChatgptAudit.SignedCoverage.minus_covector_smooth` (proof elided · prova elidida)

```lean
theorem minus_covector_smooth (U : Set Coordinate4) (A : TensorField4)
    (hA : SmoothMatrixOn U A) (i : Fin 4) :
    SmoothVectorOn U (fun x => minusCovector (A x) i) := …
```

**theorem** `ChatgptAudit.SignedCoverage.trace_reverse_field_smooth` (proof elided · prova elidida)

```lean
theorem trace_reverse_field_smooth (U : Set Coordinate4) (g gi A : TensorField4)
    (hg : SmoothMatrixOn U g) (hgi : SmoothMatrixOn U gi) (hA : SmoothMatrixOn U A) :
    SmoothMatrixOn U (fun x => traceReverse (g x) (gi x) (A x)) := …
```

**theorem** `ChatgptAudit.SignedCoverage.smooth_metric_source_has_smooth_eight_covectors` (proof elided · prova elidida)

```lean
theorem smooth_metric_source_has_smooth_eight_covectors
    (U : Set Coordinate4) (g T : TensorField4)
    (hg : SmoothMatrixOn U g) (hT : SmoothMatrixOn U T)
    (hLor : ∀ x∈U, LorentzByCongruence (g x)) :
    (∀ i, SmoothVectorOn U
      (fun x => plusCovector (traceReverse (g x) (metricInverse g x) (T x)) i)) ∧
    (∀ i, SmoothVectorOn U
      (fun x => minusCovector (traceReverse (g x) (metricInverse g x) (T x)) i)) := …
```

**theorem** `ChatgptAudit.SignedCoverage.every_smooth_lorentz_source_is_represented` (proof elided · prova elidida)

```lean
theorem every_smooth_lorentz_source_is_represented
    (U : Set Coordinate4) (g T : TensorField4)
    (hLor : ∀ x∈U, LorentzByCongruence (g x))
    (hT : ∀ x∈U, (T x)ᵀ=T x) :
    ∀ x∈U, signedStress (g x) (metricInverse g x)
      (traceReverse (g x) (metricInverse g x) (T x))=T x := …
```

### `TGLExt.SignedGibbsCoverage` · v350 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SignedGibbsCoverage.lean)

**abbrev** `ChatgptAudit.SignedGibbsCoverage.ProbeIndex`

```lean
abbrev ProbeIndex := Fin 4 × Fin 2
```

**def** `ChatgptAudit.SignedGibbsCoverage.calibratedAmplitude`

```lean
def calibratedAmplitude (k c : ℝ) : ℝ := c*Real.pi*Real.cosh k^2/k
```

**def** `ChatgptAudit.SignedGibbsCoverage.probeSign`

```lean
def probeSign (j : ProbeIndex) : ℝ := if j.2=0 then 1 else -1
```

**def** `ChatgptAudit.SignedGibbsCoverage.probeCovector`

```lean
def probeCovector (A : Tensor4) (j : ProbeIndex) : Coordinate4 :=
  if j.2=0 then plusCovector A j.1 else minusCovector A j.1
```

**def** `ChatgptAudit.SignedGibbsCoverage.entropyProbe`

```lean
def entropyProbe (k : ℝ) (A : Tensor4) (d : Coordinate4) (t : ℝ) : ℝ :=
  signedEntropyIncrement (fun _ : ProbeIndex => k)
    (fun j => calibratedAmplitude k (probeSign j)) (probeCovector A) d t
```

**def** `ChatgptAudit.SignedGibbsCoverage.modularProbe`

```lean
def modularProbe (k : ℝ) (A : Tensor4) (d : Coordinate4) (t : ℝ) : ℝ :=
  signedModularIncrement (fun _ : ProbeIndex => k)
    (fun j => calibratedAmplitude k (probeSign j)) (probeCovector A) d t
```

**theorem** `ChatgptAudit.SignedGibbsCoverage.calibrated_coupling` (proof elided · prova elidida)

```lean
theorem calibrated_coupling {k : ℝ} (hk : 0<k) (c : ℝ) :
    signedCoupling k (calibratedAmplitude k c)=c := …
```

**theorem** `ChatgptAudit.SignedGibbsCoverage.all_probe_probabilities_positive` (proof elided · prova elidida)

```lean
theorem all_probe_probabilities_positive {k : ℝ} (hk : 0<k)
    (A : Tensor4) (d : Coordinate4) (t : ℝ) (j : ProbeIndex) (i : Fin 2) :
    0<signedWeights k (calibratedAmplitude k (probeSign j))
      (covectorRead (probeCovector A j) d) t i ∧
    signedWeights k (calibratedAmplitude k (probeSign j))
      (covectorRead (probeCovector A j) d) t i<1 := …
```

**theorem** `ChatgptAudit.SignedGibbsCoverage.all_probe_probabilities_normalized` (proof elided · prova elidida)

```lean
theorem all_probe_probabilities_normalized (k : ℝ) (A : Tensor4)
    (d : Coordinate4) (t : ℝ) (j : ProbeIndex) :
    ∑ i, signedWeights k (calibratedAmplitude k (probeSign j))
      (covectorRead (probeCovector A j) d) t i=1 := …
```

**theorem** `ChatgptAudit.SignedGibbsCoverage.outer_quadratic` (proof elided · prova elidida)

```lean
theorem outer_quadratic (w d : Coordinate4) :
    tensorQuad (Matrix.vecMulVec w w) d=(covectorRead w d)^2 := …
```

**theorem** `ChatgptAudit.SignedGibbsCoverage.quadratic_sub` (proof elided · prova elidida)

```lean
theorem quadratic_sub (A B : Tensor4) (d : Coordinate4) :
    tensorQuad (A-B) d=tensorQuad A d-tensorQuad B d := …
```

**theorem** `ChatgptAudit.SignedGibbsCoverage.quadratic_sum` (proof elided · prova elidida)

```lean
theorem quadratic_sum (A : Fin 4 → Tensor4) (d : Coordinate4) :
    tensorQuad (∑ i,A i) d=∑ i,tensorQuad (A i) d := …
```

**theorem** `ChatgptAudit.SignedGibbsCoverage.eight_probe_quadratic` (proof elided · prova elidida)

```lean
theorem eight_probe_quadratic (A : Tensor4) (hs : Aᵀ=A) (d : Coordinate4) :
    (∑ j : ProbeIndex, probeSign j*(covectorRead (probeCovector A j) d)^2)=
      tensorQuad A d := …
```

**theorem** `ChatgptAudit.SignedGibbsCoverage.eight_probe_response` (proof elided · prova elidida)

```lean
theorem eight_probe_response (A : Tensor4) (hs : Aᵀ=A) (d : Coordinate4) :
    (∑ j : ProbeIndex, -Real.pi*probeSign j*(covectorRead (probeCovector A j) d)^2)=
      -Real.pi*tensorQuad A d := …
```

**theorem** `ChatgptAudit.SignedGibbsCoverage.entropy_probe_limit` (proof elided · prova elidida)

```lean
theorem entropy_probe_limit {k : ℝ} (hk : 0<k) (A : Tensor4)
    (hs : Aᵀ=A) (d : Coordinate4) :
    Tendsto (fun t => entropyProbe k A d t/t^2) (𝓝[<] (0:ℝ))
      (𝓝 (-Real.pi*tensorQuad A d)) := …
```

**theorem** `ChatgptAudit.SignedGibbsCoverage.modular_probe_limit` (proof elided · prova elidida)

```lean
theorem modular_probe_limit {k : ℝ} (hk : 0<k) (A : Tensor4)
    (hs : Aᵀ=A) (d : Coordinate4) :
    Tendsto (fun t => modularProbe k A d t/t^2) (𝓝[<] (0:ℝ))
      (𝓝 (-Real.pi*tensorQuad A d)) := …
```

**theorem** `ChatgptAudit.SignedGibbsCoverage.source_entropy_limit` (proof elided · prova elidida)

```lean
theorem source_entropy_limit {k : ℝ} (hk : 0<k) (g gi T : Tensor4)
    (hg : gᵀ=g) (hT : Tᵀ=T) (d : Coordinate4) :
    Tendsto (fun t => entropyProbe k (traceReverse g gi T) d t/t^2)
      (𝓝[<] (0:ℝ)) (𝓝 (calibratedPointResponse g gi T d)) := …
```

**theorem** `ChatgptAudit.SignedGibbsCoverage.source_modular_limit` (proof elided · prova elidida)

```lean
theorem source_modular_limit {k : ℝ} (hk : 0<k) (g gi T : Tensor4)
    (hg : gᵀ=g) (hT : Tᵀ=T) (d : Coordinate4) :
    Tendsto (fun t => modularProbe k (traceReverse g gi T) d t/t^2)
      (𝓝[<] (0:ℝ)) (𝓝 (calibratedPointResponse g gi T d)) := …
```

**theorem** `ChatgptAudit.SignedGibbsCoverage.measured_gibbs_limits_reconstruct_source` (proof elided · prova elidida)

> Ten observed limits reconstruct a calibrated input source; no matter dynamics is inferred.

```lean
theorem measured_gibbs_limits_reconstruct_source {k : ℝ} (hk : 0<k)
    (g gi T : Tensor4) (hi : gi*g=1) (hg : gᵀ=g) (hT : Tᵀ=T)
    (q : Coordinate4 → ℝ)
    (hlim : ∀ d,Tendsto (fun t => entropyProbe k (traceReverse g gi T) d t/t^2)
      (𝓝[<] (0:ℝ)) (𝓝 (q d))) :
    decodeSource g gi (sampleResponse q)=T := …
```

### `TGLExt.SignedGibbsFiniteRecord` · v350 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SignedGibbsFiniteRecord.lean)

**theorem** `ChatgptAudit.SignedGibbsFinite.ten_entropy_limits_reconstruct_source` (proof elided · prova elidida)

> Exactly ten entropy limits suffice; no response function on all directions is an input.

```lean
theorem ten_entropy_limits_reconstruct_source {k : ℝ} (hk : 0<k)
    (g gi T : Tensor4) (hi : gi*g=1) (hg : gᵀ=g) (hT : Tᵀ=T)
    (s : ResponseSamples)
    (hlim : ∀ i : Fin 10,
      Tendsto (fun t => entropyProbe k (traceReverse g gi T) (probeDirections i) t/t^2)
        (𝓝[<] (0:ℝ)) (𝓝 (s i))) :
    decodeSource g gi s=T := …
```

**theorem** `ChatgptAudit.SignedGibbsFinite.ten_modular_limits_reconstruct_source` (proof elided · prova elidida)

> The same finite readout is sufficient for ten modular limits.

```lean
theorem ten_modular_limits_reconstruct_source {k : ℝ} (hk : 0<k)
    (g gi T : Tensor4) (hi : gi*g=1) (hg : gᵀ=g) (hT : Tᵀ=T)
    (s : ResponseSamples)
    (hlim : ∀ i : Fin 10,
      Tendsto (fun t => modularProbe k (traceReverse g gi T) (probeDirections i) t/t^2)
        (𝓝[<] (0:ℝ)) (𝓝 (s i))) :
    decodeSource g gi s=T := …
```

### `TGLExt.SignedGibbsResponse` · v350 · 23 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SignedGibbsResponse.lean)

**def** `ChatgptAudit.SignedGibbs.signedWeights`

> A signed control parameter changes the Gibbs preparation, not the sign of a probability.

```lean
def signedWeights (k amplitude velocity t : ℝ) : Fin 2 → ℝ :=
  mixedWeights k (amplitude*velocity^2*t^2)
```

**theorem** `ChatgptAudit.SignedGibbs.derivative_signed_clock_limit` (proof elided · prova elidida)

```lean
theorem derivative_signed_clock_limit (f : ℝ → ℝ) (b amplitude velocity : ℝ)
    (hf : HasDerivAt f b 0) :
    Tendsto (fun t => (f (amplitude*velocity^2*t^2)-f 0)/t^2)
      (𝓝[<] (0:ℝ)) (𝓝 (b*amplitude*velocity^2)) := …
```

**theorem** `ChatgptAudit.SignedGibbs.signed_weights_normalized` (proof elided · prova elidida)

```lean
theorem signed_weights_normalized (k amplitude velocity t : ℝ) :
    ∑ i, signedWeights k amplitude velocity t i=1 := …
```

**theorem** `ChatgptAudit.SignedGibbs.signed_weights_interior` (proof elided · prova elidida)

```lean
theorem signed_weights_interior {k : ℝ} (hk : 0<k) (amplitude velocity t : ℝ) (i : Fin 2) :
    0<signedWeights k amplitude velocity t i ∧ signedWeights k amplitude velocity t i<1 := …
```

**theorem** `ChatgptAudit.SignedGibbs.signed_weights_at_zero` (proof elided · prova elidida)

```lean
theorem signed_weights_at_zero {k : ℝ} (hk : 0<k) (amplitude velocity : ℝ) :
    signedWeights k amplitude velocity 0=mixedBase k := …
```

**theorem** `ChatgptAudit.SignedGibbs.signed_weights_smooth` (proof elided · prova elidida)

```lean
theorem signed_weights_smooth {k : ℝ} (hk : 0<k) (amplitude velocity : ℝ) (i : Fin 2) :
    ContDiff ℝ ∞ (fun t => signedWeights k amplitude velocity t i) := …
```

**theorem** `ChatgptAudit.SignedGibbs.signed_weights_first_jet` (proof elided · prova elidida)

```lean
theorem signed_weights_first_jet {k : ℝ} (hk : 0<k) (amplitude velocity : ℝ) (i : Fin 2) :
    HasDerivAt (fun t => signedWeights k amplitude velocity t i) 0 0 := …
```

**def** `ChatgptAudit.SignedGibbs.signedCurve`

```lean
def signedCurve (k : ℝ) (hk : 0<k) (amplitude velocity : ℝ) :
    DiagonalStateCurve (mixedBase k) where
  weights := signedWeights k amplitude velocity
  tangent := fun t i => deriv (fun s => signedWeights k amplitude velocity s i) t
  at_zero := fun i => congrFun (signed_weights_at_zero hk amplitude velocity) i
  trace_one := fun t => signed_weights_normalized k amplitude velocity t
  derivative_zero := fun i =>
    ((signed_weights_smooth hk amplitude velocity i).differentiable (by simp) 0).hasDerivAt
  derivative_past := Filter.Eventually.of_forall (fun t i =>
    ((signed_weights_smooth hk amplitude velocity i).differentiable (by simp) t).hasDerivAt)
  tangent_continuous := fun i =>
    ((signed_weights_smooth hk amplitude velocity i).continuous_deriv (by simp)).continuousAt
```

**theorem** `ChatgptAudit.SignedGibbs.signed_tangent_zero` (proof elided · prova elidida)

```lean
theorem signed_tangent_zero {k : ℝ} (hk : 0<k) (amplitude velocity : ℝ) :
    (signedCurve k hk amplitude velocity).tangent 0=0 := …
```

**theorem** `ChatgptAudit.SignedGibbs.signed_fisher_zero` (proof elided · prova elidida)

```lean
theorem signed_fisher_zero {k : ℝ} (hk : 0<k) (amplitude velocity : ℝ) :
    diagonalFisher (mixedBase k) ((signedCurve k hk amplitude velocity).tangent 0)=0 := …
```

**theorem** `ChatgptAudit.SignedGibbs.signed_relative_entropy_limit` (proof elided · prova elidida)

```lean
theorem signed_relative_entropy_limit {k : ℝ} (hk : 0<k) (amplitude velocity : ℝ) :
    Tendsto (fun t => diagonalRelativeEntropy (signedWeights k amplitude velocity t) (mixedBase k)/t^2)
      (𝓝[<] (0:ℝ)) (𝓝 0) := …
```

**theorem** `ChatgptAudit.SignedGibbs.signed_entropy_limit` (proof elided · prova elidida)

```lean
theorem signed_entropy_limit {k : ℝ} (hk : 0<k) (amplitude velocity : ℝ) :
    Tendsto (fun t => (finiteEntropy (signedWeights k amplitude velocity t)-
      finiteEntropy (mixedBase k))/t^2) (𝓝[<] (0:ℝ))
      (𝓝 (-k/Real.cosh k^2*amplitude*velocity^2)) := …
```

**theorem** `ChatgptAudit.SignedGibbs.signed_modular_limit` (proof elided · prova elidida)

```lean
theorem signed_modular_limit {k : ℝ} (hk : 0<k) (amplitude velocity : ℝ) :
    Tendsto (fun t => modularIncrement (mixedBase k) (signedWeights k amplitude velocity t)/t^2)
      (𝓝[<] (0:ℝ)) (𝓝 (-k/Real.cosh k^2*amplitude*velocity^2)) := …
```

**def** `ChatgptAudit.SignedGibbs.signedCoupling`

> This is a reconstructed response coefficient, not an assumption about a physical kinetic term.

```lean
def signedCoupling (k amplitude : ℝ) : ℝ := amplitude*k/(Real.pi*Real.cosh k^2)
```

**theorem** `ChatgptAudit.SignedGibbs.signed_response_coefficient` (proof elided · prova elidida)

```lean
theorem signed_response_coefficient (k amplitude velocity : ℝ) :
    -k/Real.cosh k^2*amplitude*velocity^2 = -Real.pi*signedCoupling k amplitude*velocity^2 := …
```

**theorem** `ChatgptAudit.SignedGibbs.signed_coupling_negative` (proof elided · prova elidida)

```lean
theorem signed_coupling_negative {k amplitude : ℝ} (hk : 0<k) (ha : amplitude<0) :
    signedCoupling k amplitude<0 := …
```

**theorem** `ChatgptAudit.SignedGibbs.signed_coupling_positive` (proof elided · prova elidida)

```lean
theorem signed_coupling_positive {k amplitude : ℝ} (hk : 0<k) (ha : 0<amplitude) :
    0<signedCoupling k amplitude := …
```

**theorem** `ChatgptAudit.SignedGibbs.negative_clock_positive_entropy_response` (proof elided · prova elidida)

```lean
theorem negative_clock_positive_entropy_response {k amplitude velocity : ℝ}
    (hk : 0<k) (ha : amplitude<0) (hv : velocity≠0) :
    0 < -k/Real.cosh k^2*amplitude*velocity^2 := …
```

**def** `ChatgptAudit.SignedGibbs.signedEntropyIncrement`

```lean
def signedEntropyIncrement (k amplitude : J → ℝ) (w : J → Coordinate4)
    (d : Coordinate4) (t : ℝ) : ℝ :=
  ∑ j, (finiteEntropy (signedWeights (k j) (amplitude j) (covectorRead (w j) d) t)-
    finiteEntropy (mixedBase (k j)))
```

**def** `ChatgptAudit.SignedGibbs.signedModularIncrement`

```lean
def signedModularIncrement (k amplitude : J → ℝ) (w : J → Coordinate4)
    (d : Coordinate4) (t : ℝ) : ℝ :=
  ∑ j, modularIncrement (mixedBase (k j))
    (signedWeights (k j) (amplitude j) (covectorRead (w j) d) t)
```

**theorem** `ChatgptAudit.SignedGibbs.finite_signed_entropy_limit` (proof elided · prova elidida)

```lean
theorem finite_signed_entropy_limit (k amplitude : J → ℝ) (hk : ∀ j, 0<k j)
    (w : J → Coordinate4) (d : Coordinate4) :
    Tendsto (fun t => signedEntropyIncrement k amplitude w d t/t^2)
      (𝓝[<] (0:ℝ))
      (𝓝 (∑ j, -Real.pi*signedCoupling (k j) (amplitude j)*(covectorRead (w j) d)^2)) := …
```

**theorem** `ChatgptAudit.SignedGibbs.finite_signed_modular_limit` (proof elided · prova elidida)

```lean
theorem finite_signed_modular_limit (k amplitude : J → ℝ) (hk : ∀ j, 0<k j)
    (w : J → Coordinate4) (d : Coordinate4) :
    Tendsto (fun t => signedModularIncrement k amplitude w d t/t^2)
      (𝓝[<] (0:ℝ))
      (𝓝 (∑ j, -Real.pi*signedCoupling (k j) (amplitude j)*(covectorRead (w j) d)^2)) := …
```

**theorem** `ChatgptAudit.SignedGibbs.signed_entropy_modular_difference` (proof elided · prova elidida)

```lean
theorem signed_entropy_modular_difference (k amplitude : J → ℝ) (hk : ∀ j, 0<k j)
    (w : J → Coordinate4) (d : Coordinate4) :
    Tendsto (fun t => (signedEntropyIncrement k amplitude w d t-
      signedModularIncrement k amplitude w d t)/t^2) (𝓝[<] (0:ℝ)) (𝓝 0) := …
```

### `TGLExt.SmallTimeLocalDynamics` · v350 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SmallTimeLocalDynamics.lean)

**def** `ChatgptAudit.SmallTimeLocalLimit.commutatorSeriesTerm`

```lean
def commutatorSeriesTerm {P : SiteProfile} (D : BondInteractionData P)
    (N : ℕ) (A : BondOperator P) (t : ℝ) (k : ℕ) : BondOperator P :=
  (((t : ℂ) * Complex.I) ^ k / (k.factorial : ℂ)) • iteratedCutoffBracket D N A k
```

**def** `ChatgptAudit.SmallTimeLocalLimit.localSeriesMajorant`

```lean
def localSeriesMajorant (J : ℝ) (R : ℕ) (a t : ℝ) (k : ℕ) : ℝ :=
  (2 * J * |t|) ^ k * ((k + R).choose R : ℝ) * a
```

**theorem** `ChatgptAudit.SmallTimeLocalLimit.growth_product_factorial_choose` (proof elided · prova elidida)

```lean
theorem growth_product_factorial_choose (R k : ℕ) :
    (∏ r ∈ Finset.range k, ((R + r + 1 : ℕ) : ℝ)) =
      (k.factorial : ℝ) * ((R + k).choose k : ℝ) := …
```

**theorem** `ChatgptAudit.SmallTimeLocalLimit.growth_factorial_quotient` (proof elided · prova elidida)

```lean
theorem growth_factorial_quotient (J t : ℝ) (R k : ℕ) :
    (|t| ^ k / (k.factorial : ℝ)) * commutatorGrowth J R k =
      (2 * J * |t|) ^ k * ((k + R).choose R : ℝ) := …
```

**theorem** `ChatgptAudit.SmallTimeLocalLimit.commutator_series_term_norm` (proof elided · prova elidida)

```lean
theorem commutator_series_term_norm {P : SiteProfile} (D : BondInteractionData P)
    (N : ℕ) (A : BondOperator P) (t : ℝ) (k : ℕ) :
    ‖commutatorSeriesTerm D N A t k‖ =
      (|t| ^ k / (k.factorial : ℝ)) * ‖iteratedCutoffBracket D N A k‖ := …
```

**theorem** `ChatgptAudit.SmallTimeLocalLimit.commutator_series_uniform_bound` (proof elided · prova elidida)

```lean
theorem commutator_series_uniform_bound {P : SiteProfile} (D : BondInteractionData P)
    {A : BondOperator P} {R : ℕ}
    (hA : A ∈ chainLocalAlgebra P (Set.Iic R)) (N : ℕ) (t : ℝ) (k : ℕ) :
    ‖commutatorSeriesTerm D N A t k‖ ≤ localSeriesMajorant D.bound R ‖A‖ t k := …
```

**theorem** `ChatgptAudit.SmallTimeLocalLimit.local_series_majorant_summable` (proof elided · prova elidida)

```lean
theorem local_series_majorant_summable (J : ℝ) (R : ℕ) (a t : ℝ)
    (hJ : 0 ≤ J) (ht : 2 * J * |t| < 1) :
    Summable (localSeriesMajorant J R a t) := …
```

**def** `ChatgptAudit.SmallTimeLocalLimit.stabilizedSeriesTerm`

```lean
def stabilizedSeriesTerm {P : SiteProfile} (D : BondInteractionData P)
    (R : ℕ) (A : BondOperator P) (t : ℝ) (k : ℕ) : BondOperator P :=
  commutatorSeriesTerm D (R + k) A t k
```

**theorem** `ChatgptAudit.SmallTimeLocalLimit.commutator_series_term_stabilizes` (proof elided · prova elidida)

```lean
theorem commutator_series_term_stabilizes {P : SiteProfile} (D : BondInteractionData P)
    {A : BondOperator P} {R : ℕ}
    (hA : A ∈ chainLocalAlgebra P (Set.Iic R)) (t : ℝ) (k N : ℕ)
    (hN : R + k ≤ N) :
    commutatorSeriesTerm D N A t k = stabilizedSeriesTerm D R A t k := …
```

**theorem** `ChatgptAudit.SmallTimeLocalLimit.commutator_series_term_tendsto` (proof elided · prova elidida)

```lean
theorem commutator_series_term_tendsto {P : SiteProfile} (D : BondInteractionData P)
    {A : BondOperator P} {R : ℕ}
    (hA : A ∈ chainLocalAlgebra P (Set.Iic R)) (t : ℝ) (k : ℕ) :
    Tendsto (fun N => commutatorSeriesTerm D N A t k) atTop
      (𝓝 (stabilizedSeriesTerm D R A t k)) := …
```

**theorem** `ChatgptAudit.SmallTimeLocalLimit.stabilized_series_summable` (proof elided · prova elidida)

```lean
theorem stabilized_series_summable {P : SiteProfile} (D : BondInteractionData P)
    {A : BondOperator P} {R : ℕ}
    (hA : A ∈ chainLocalAlgebra P (Set.Iic R)) (t : ℝ)
    (ht : 2 * D.bound * |t| < 1) :
    Summable (stabilizedSeriesTerm D R A t) := …
```

**def** `ChatgptAudit.SmallTimeLocalLimit.localSeriesEvolution`

```lean
def localSeriesEvolution {P : SiteProfile} (D : BondInteractionData P)
    (R : ℕ) (t : ℝ) (A : BondOperator P) : BondOperator P :=
  ∑' k, stabilizedSeriesTerm D R A t k
```

**theorem** `ChatgptAudit.SmallTimeLocalLimit.finite_evolution_tendsto_local_series` (proof elided · prova elidida)

```lean
theorem finite_evolution_tendsto_local_series {P : SiteProfile} (D : BondInteractionData P)
    {A : BondOperator P} {R : ℕ}
    (hA : A ∈ chainLocalAlgebra P (Set.Iic R)) (t : ℝ)
    (ht : 2 * D.bound * |t| < 1) :
    Tendsto (fun N => finiteEvolution D N t A) atTop
      (𝓝 (localSeriesEvolution D R t A)) := …
```

**theorem** `ChatgptAudit.SmallTimeLocalLimit.finite_evolution_cauchy_local` (proof elided · prova elidida)

```lean
theorem finite_evolution_cauchy_local {P : SiteProfile} (D : BondInteractionData P)
    {A : BondOperator P} {R : ℕ}
    (hA : A ∈ chainLocalAlgebra P (Set.Iic R)) (t : ℝ)
    (ht : 2 * D.bound * |t| < 1) :
    CauchySeq (fun N => finiteEvolution D N t A) := …
```

**theorem** `ChatgptAudit.SmallTimeLocalLimit.local_series_evolution_norm` (proof elided · prova elidida)

```lean
theorem local_series_evolution_norm {P : SiteProfile} (D : BondInteractionData P)
    {A : BondOperator P} {R : ℕ}
    (hA : A ∈ chainLocalAlgebra P (Set.Iic R)) (t : ℝ)
    (ht : 2 * D.bound * |t| < 1) :
    ‖localSeriesEvolution D R t A‖ = ‖A‖ := …
```

**theorem** `ChatgptAudit.SmallTimeLocalLimit.local_series_evolution_independent_prefix` (proof elided · prova elidida)

```lean
theorem local_series_evolution_independent_prefix {P : SiteProfile} (D : BondInteractionData P)
    {A : BondOperator P} {R S : ℕ}
    (hR : A ∈ chainLocalAlgebra P (Set.Iic R))
    (hS : A ∈ chainLocalAlgebra P (Set.Iic S)) (t : ℝ)
    (ht : 2 * D.bound * |t| < 1) :
    localSeriesEvolution D R t A = localSeriesEvolution D S t A := …
```

