<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 44 of 138 · parte 44 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_043.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_045.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.GeneralAngularTensorCodec` · v350 · 44 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeneralAngularTensorCodec.lean)

**def** `ChatgptAudit.AngularTensorCodec.encodeAngle`

> A real component is mapped to an angle in the open first quadrant.

```lean
def encodeAngle (x : ℝ) : ℝ := (Real.arctan x + Real.pi / 2) / 2
```

**def** `ChatgptAudit.AngularTensorCodec.encodeScalar`

> The stored scalar is a probability, not the real component itself.

```lean
def encodeScalar (x : ℝ) : ℝ := Real.sin (encodeAngle x) ^ 2
```

**def** `ChatgptAudit.AngularTensorCodec.decodeScalar`

> Decoding explicitly consumes the canonical selection angle.

```lean
def decodeScalar (p : ℝ) : ℝ := Real.tan (2 * selectionAngle p - Real.pi / 2)
```

**theorem** `ChatgptAudit.AngularTensorCodec.encode_angle_interior` (proof elided · prova elidida)

```lean
theorem encode_angle_interior (x : ℝ) :
    0 < encodeAngle x ∧ encodeAngle x < Real.pi / 2 := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.encode_scalar_interior` (proof elided · prova elidida)

```lean
theorem encode_scalar_interior (x : ℝ) :
    0 < encodeScalar x ∧ encodeScalar x < 1 := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.selection_angle_on_encoded_scalar` (proof elided · prova elidida)

```lean
theorem selection_angle_on_encoded_scalar (x : ℝ) :
    selectionAngle (encodeScalar x) = encodeAngle x := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.decode_encode_scalar` (proof elided · prova elidida)

```lean
theorem decode_encode_scalar (x : ℝ) : decodeScalar (encodeScalar x) = x := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.selection_angle_interior` (proof elided · prova elidida)

```lean
theorem selection_angle_interior {p : ℝ} (h0 : 0 < p) (h1 : p < 1) :
    0 < selectionAngle p ∧ selectionAngle p < Real.pi / 2 := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.decoded_argument_interior` (proof elided · prova elidida)

```lean
theorem decoded_argument_interior {p : ℝ} (h0 : 0 < p) (h1 : p < 1) :
    -(Real.pi / 2) < 2 * selectionAngle p - Real.pi / 2 ∧
    2 * selectionAngle p - Real.pi / 2 < Real.pi / 2 := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.encode_angle_on_decoded_scalar` (proof elided · prova elidida)

```lean
theorem encode_angle_on_decoded_scalar {p : ℝ} (h0 : 0 < p) (h1 : p < 1) :
    encodeAngle (decodeScalar p) = selectionAngle p := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.encode_decode_scalar` (proof elided · prova elidida)

```lean
theorem encode_decode_scalar {p : ℝ} (h0 : 0 < p) (h1 : p < 1) :
    encodeScalar (decodeScalar p) = p := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.encode_scalar_injective` (proof elided · prova elidida)

```lean
theorem encode_scalar_injective : Function.Injective encodeScalar := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.decode_scalar_injective_on` (proof elided · prova elidida)

```lean
theorem decode_scalar_injective_on : Set.InjOn decodeScalar (Set.Ioo 0 1) := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.encode_angle_smooth` (proof elided · prova elidida)

```lean
theorem encode_angle_smooth : ContDiff ℝ ∞ encodeAngle := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.encode_scalar_smooth` (proof elided · prova elidida)

```lean
theorem encode_scalar_smooth : ContDiff ℝ ∞ encodeScalar := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.selection_angle_smooth_at` (proof elided · prova elidida)

```lean
theorem selection_angle_smooth_at {p : ℝ} (h0 : 0 < p) (h1 : p < 1) :
    ContDiffAt ℝ ∞ selectionAngle p := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.decode_scalar_smooth_at` (proof elided · prova elidida)

```lean
theorem decode_scalar_smooth_at {p : ℝ} (h0 : 0 < p) (h1 : p < 1) :
    ContDiffAt ℝ ∞ decodeScalar p := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.decode_scalar_smooth` (proof elided · prova elidida)

```lean
theorem decode_scalar_smooth : ContDiffOn ℝ ∞ decodeScalar (Set.Ioo 0 1) := …
```

**def** `ChatgptAudit.AngularTensorCodec.encodeMatrix`

> Entrywise encoding applies to arbitrary real matrix sizes.

```lean
def encodeMatrix {m n : Type} (A : Matrix m n ℝ) : Matrix m n ℝ :=
  fun i j => encodeScalar (A i j)
```

**def** `ChatgptAudit.AngularTensorCodec.decodeMatrix`

```lean
def decodeMatrix {m n : Type} (P : Matrix m n ℝ) : Matrix m n ℝ :=
  fun i j => decodeScalar (P i j)
```

**theorem** `ChatgptAudit.AngularTensorCodec.decode_encode_matrix` (proof elided · prova elidida)

```lean
theorem decode_encode_matrix {m n : Type} (A : Matrix m n ℝ) :
    decodeMatrix (encodeMatrix A) = A := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.encode_decode_matrix` (proof elided · prova elidida)

```lean
theorem encode_decode_matrix {m n : Type} (P : Matrix m n ℝ)
    (hP : ∀ i j, 0 < P i j ∧ P i j < 1) :
    encodeMatrix (decodeMatrix P) = P := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.encode_matrix_interior` (proof elided · prova elidida)

```lean
theorem encode_matrix_interior {m n : Type} (A : Matrix m n ℝ) :
    ∀ i j, 0 < encodeMatrix A i j ∧ encodeMatrix A i j < 1 := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.encode_matrix_injective` (proof elided · prova elidida)

```lean
theorem encode_matrix_injective {m n : Type} :
    Function.Injective (@encodeMatrix m n) := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.encode_matrix_symmetric_iff` (proof elided · prova elidida)

```lean
theorem encode_matrix_symmetric_iff {n : Type} (A : Matrix n n ℝ) :
    (encodeMatrix A)ᵀ = encodeMatrix A ↔ Aᵀ = A := …
```

**def** `ChatgptAudit.AngularTensorCodec.encodeTensorField`

> Fields are encoded in the fixed coordinate chart used by the geometric kernel.

```lean
def encodeTensorField (g : TensorField4) : TensorField4 :=
  fun x => encodeMatrix (g x)
```

**def** `ChatgptAudit.AngularTensorCodec.decodeTensorField`

```lean
def decodeTensorField (P : TensorField4) : TensorField4 :=
  fun x => decodeMatrix (P x)
```

**theorem** `ChatgptAudit.AngularTensorCodec.decode_encode_tensor_field` (proof elided · prova elidida)

```lean
theorem decode_encode_tensor_field (g : TensorField4) :
    decodeTensorField (encodeTensorField g) = g := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.encode_decode_tensor_field_on` (proof elided · prova elidida)

```lean
theorem encode_decode_tensor_field_on (U : Set Coordinate4) (P : TensorField4)
    (hP : ∀ x ∈ U, ∀ i j, 0 < P x i j ∧ P x i j < 1) :
    Set.EqOn (encodeTensorField (decodeTensorField P)) P U := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.encode_tensor_field_interior` (proof elided · prova elidida)

```lean
theorem encode_tensor_field_interior (g : TensorField4) :
    ∀ x i j, 0 < encodeTensorField g x i j ∧ encodeTensorField g x i j < 1 := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.encode_tensor_field_injective` (proof elided · prova elidida)

```lean
theorem encode_tensor_field_injective : Function.Injective encodeTensorField := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.encode_tensor_field_smooth` (proof elided · prova elidida)

```lean
theorem encode_tensor_field_smooth (U : Set Coordinate4) (g : TensorField4)
    (hg : SmoothMatrixOn U g) : SmoothMatrixOn U (encodeTensorField g) := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.decode_tensor_field_smooth` (proof elided · prova elidida)

```lean
theorem decode_tensor_field_smooth (U : Set Coordinate4) (P : TensorField4)
    (hP : SmoothMatrixOn U P)
    (hI : ∀ x ∈ U, ∀ i j, 0 < P x i j ∧ P x i j < 1) :
    SmoothMatrixOn U (decodeTensorField P) := …
```

**structure** `ChatgptAudit.AngularTensorCodec.ProbabilityFieldRecord`

> Only probabilities and their analytic certificates are stored.

```lean
structure ProbabilityFieldRecord (U : Set Coordinate4) where
  probabilities : TensorField4
  interior : ∀ x ∈ U, ∀ i j,
    0 < probabilities x i j ∧ probabilities x i j < 1
  smooth : SmoothMatrixOn U probabilities
```

**def** `ChatgptAudit.AngularTensorCodec.decodeRecord`

```lean
def decodeRecord {U : Set Coordinate4} (R : ProbabilityFieldRecord U) : TensorField4 :=
  decodeTensorField R.probabilities
```

**theorem** `ChatgptAudit.AngularTensorCodec.decoded_record_smooth` (proof elided · prova elidida)

```lean
theorem decoded_record_smooth {U : Set Coordinate4} (R : ProbabilityFieldRecord U) :
    SmoothMatrixOn U (decodeRecord R) := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.decoded_record_reencodes` (proof elided · prova elidida)

```lean
theorem decoded_record_reencodes {U : Set Coordinate4} (R : ProbabilityFieldRecord U) :
    Set.EqOn (encodeTensorField (decodeRecord R)) R.probabilities U := …
```

**def** `ChatgptAudit.AngularTensorCodec.encodeFieldRecord`

> This constructor certifies representability of a GIVEN field, not a measurement law.

```lean
def encodeFieldRecord (U : Set Coordinate4) (g : TensorField4)
    (hg : SmoothMatrixOn U g) : ProbabilityFieldRecord U where
  probabilities := encodeTensorField g
  interior := fun x _ i j => encode_tensor_field_interior g x i j
  smooth := encode_tensor_field_smooth U g hg
```

**theorem** `ChatgptAudit.AngularTensorCodec.decode_encoded_record` (proof elided · prova elidida)

```lean
theorem decode_encoded_record (U : Set Coordinate4) (g : TensorField4)
    (hg : SmoothMatrixOn U g) : decodeRecord (encodeFieldRecord U g hg) = g := …
```

**structure** `ChatgptAudit.AngularTensorCodec.LorentzProbabilityRecord`

> Signature is an explicit certificate about decoded probabilities. No metric is stored.

```lean
structure LorentzProbabilityRecord (U : Set Coordinate4) where
  data : ProbabilityFieldRecord U
  lorentz : ∀ x ∈ U, LorentzByCongruence (decodeRecord data x)
```

**def** `ChatgptAudit.AngularTensorCodec.encodeLorentzRecord`

```lean
def encodeLorentzRecord (U : Set Coordinate4) (g : TensorField4)
    (hg : SmoothMatrixOn U g) (hL : ∀ x ∈ U, LorentzByCongruence (g x)) :
    LorentzProbabilityRecord U where
  data := encodeFieldRecord U g hg
  lorentz := by
    intro x hx
    rw [decode_encoded_record]
    exact hL x hx
```

**theorem** `ChatgptAudit.AngularTensorCodec.lorentz_record_decodes_smooth_metric` (proof elided · prova elidida)

```lean
theorem lorentz_record_decodes_smooth_metric {U : Set Coordinate4}
    (R : LorentzProbabilityRecord U) :
    SmoothMatrixOn U (decodeRecord R.data) ∧
      ∀ x ∈ U, LorentzByCongruence (decodeRecord R.data x) := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.every_smooth_lorentz_field_is_representable` (proof elided · prova elidida)

> Surjectivity onto all smooth Lorentz fields in this chart is representational only.

```lean
theorem every_smooth_lorentz_field_is_representable
    (U : Set Coordinate4) (g : TensorField4) (hg : SmoothMatrixOn U g)
    (hL : ∀ x ∈ U, LorentzByCongruence (g x)) :
    ∃ R : LorentzProbabilityRecord U, decodeRecord R.data = g := …
```

**theorem** `ChatgptAudit.AngularTensorCodec.same_probabilities_same_decoded_field` (proof elided · prova elidida)

```lean
theorem same_probabilities_same_decoded_field {U : Set Coordinate4}
    (R S : ProbabilityFieldRecord U) (h : Set.EqOn R.probabilities S.probabilities U) :
    Set.EqOn (decodeRecord R) (decodeRecord S) U := …
```

### `TGLExt.GeneralLinearizedGauge` · v350 · 27 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeneralLinearizedGauge.lean)

**abbrev** `ChatgptAudit.GeneralLinearized.Spacetime`

```lean
abbrev Spacetime := Fin 4 → ℝ
```

**abbrev** `ChatgptAudit.GeneralLinearized.TensorField`

```lean
abbrev TensorField := Fin 4 → Fin 4 → Spacetime → ℝ
```

**abbrev** `ChatgptAudit.GeneralLinearized.CovectorField`

```lean
abbrev CovectorField := Fin 4 → Spacetime → ℝ
```

**theorem** `ChatgptAudit.GeneralLinearized.pd_is_coordinate_partial` (proof elided · prova elidida)

```lean
theorem pd_is_coordinate_partial (f : Spacetime → ℝ) (i : Fin 4) (x : Spacetime) :
    pd i f x = coordinatePartial f x i := …
```

**theorem** `ChatgptAudit.GeneralLinearized.smooth_pd` (proof elided · prova elidida)

```lean
theorem smooth_pd (f : Spacetime → ℝ) (hf : ContDiff ℝ ∞ f) (i : Fin 4) :
    ContDiff ℝ ∞ (pd i f) := …
```

**theorem** `ChatgptAudit.GeneralLinearized.pd_add_smooth` (proof elided · prova elidida)

```lean
theorem pd_add_smooth (f g : Spacetime → ℝ)
    (hf : ContDiff ℝ ∞ f) (hg : ContDiff ℝ ∞ g) (i : Fin 4) :
    pd i (fun x => f x + g x) = fun x => pd i f x + pd i g x := …
```

**theorem** `ChatgptAudit.GeneralLinearized.pd_mul_const_smooth` (proof elided · prova elidida)

```lean
theorem pd_mul_const_smooth (f : Spacetime → ℝ)
    (hf : ContDiff ℝ ∞ f) (c : ℝ) (i : Fin 4) :
    pd i (fun x => c * f x) = fun x => c * pd i f x := …
```

**theorem** `ChatgptAudit.GeneralLinearized.pd_sum_smooth` (proof elided · prova elidida)

```lean
theorem pd_sum_smooth (F : Fin 4 → Spacetime → ℝ)
    (hF : ∀ a, ContDiff ℝ ∞ (F a)) (i : Fin 4) :
    pd i (fun x => ∑ a, F a x) = fun x => ∑ a, pd i (F a) x := …
```

**theorem** `ChatgptAudit.GeneralLinearized.pd_commute_smooth` (proof elided · prova elidida)

```lean
theorem pd_commute_smooth (f : Spacetime → ℝ) (hf : ContDiff ℝ ∞ f)
    (i j : Fin 4) :
    pd i (pd j f) = pd j (pd i f) := …
```

**theorem** `ChatgptAudit.GeneralLinearized.pd_pd_add_smooth` (proof elided · prova elidida)

```lean
theorem pd_pd_add_smooth (f g : Spacetime → ℝ)
    (hf : ContDiff ℝ ∞ f) (hg : ContDiff ℝ ∞ g) (i j : Fin 4) :
    pd i (pd j (fun x => f x + g x)) =
      fun x => pd i (pd j f) x + pd i (pd j g) x := …
```

**theorem** `ChatgptAudit.GeneralLinearized.pd_pd_mul_const_smooth` (proof elided · prova elidida)

```lean
theorem pd_pd_mul_const_smooth (f : Spacetime → ℝ)
    (hf : ContDiff ℝ ∞ f) (c : ℝ) (i j : Fin 4) :
    pd i (pd j (fun x => c * f x)) = fun x => c * pd i (pd j f) x := …
```

**theorem** `ChatgptAudit.GeneralLinearized.pd_pd_sum_smooth` (proof elided · prova elidida)

```lean
theorem pd_pd_sum_smooth (F : Fin 4 → Spacetime → ℝ)
    (hF : ∀ a, ContDiff ℝ ∞ (F a)) (i j : Fin 4) :
    pd i (pd j (fun x => ∑ a, F a x)) =
      fun x => ∑ a, pd i (pd j (F a)) x := …
```

**def** `ChatgptAudit.GeneralLinearized.gaugeField`

```lean
def gaugeField (ξ : CovectorField) : TensorField :=
  fun μ ν x => pd μ (ξ ν) x + pd ν (ξ μ) x
```

**theorem** `ChatgptAudit.GeneralLinearized.gauge_field_smooth` (proof elided · prova elidida)

```lean
theorem gauge_field_smooth (ξ : CovectorField)
    (hξ : ∀ a, ContDiff ℝ ∞ (ξ a)) (μ ν : Fin 4) :
    ContDiff ℝ ∞ (gaugeField ξ μ ν) := …
```

**theorem** `ChatgptAudit.GeneralLinearized.gauge_field_symmetric` (proof elided · prova elidida)

```lean
theorem gauge_field_symmetric (ξ : CovectorField) (μ ν : Fin 4) :
    gaugeField ξ μ ν = gaugeField ξ ν μ := …
```

**theorem** `ChatgptAudit.GeneralLinearized.linRicci_as_sum` (proof elided · prova elidida)

```lean
theorem linRicci_as_sum (h : TensorField)
    (hh : ∀ μ ν, ContDiff ℝ ∞ (h μ ν)) (μ ν : Fin 4) (x : Spacetime) :
    linRicci h μ ν x =
      (∑ a : Fin 4, etaDiag a *
        (pd a (pd μ (h a ν)) x + pd a (pd ν (h a μ)) x
          - pd a (pd a (h μ ν)) x - pd μ (pd ν (h a a)) x)) / 2 := …
```

**theorem** `ChatgptAudit.GeneralLinearized.pd_triple_cycle_smooth` (proof elided · prova elidida)

```lean
theorem pd_triple_cycle_smooth (f : Spacetime → ℝ) (hf : ContDiff ℝ ∞ f)
    (a b c : Fin 4) :
    pd a (pd b (pd c f)) = pd b (pd c (pd a f)) := …
```

**theorem** `ChatgptAudit.GeneralLinearized.gauge_second_derivative` (proof elided · prova elidida)

```lean
theorem gauge_second_derivative (ξ : CovectorField)
    (hξ : ∀ a, ContDiff ℝ ∞ (ξ a)) (i j μ ν : Fin 4) (x : Spacetime) :
    pd i (pd j (gaugeField ξ μ ν)) x =
      pd i (pd j (pd μ (ξ ν))) x + pd i (pd j (pd ν (ξ μ))) x := …
```

**theorem** `ChatgptAudit.GeneralLinearized.linRicci_pure_gauge_zero` (proof elided · prova elidida)

```lean
theorem linRicci_pure_gauge_zero (ξ : CovectorField)
    (hξ : ∀ a, ContDiff ℝ ∞ (ξ a)) (μ ν : Fin 4) (x : Spacetime) :
    linRicci (gaugeField ξ) μ ν x = 0 := …
```

**theorem** `ChatgptAudit.GeneralLinearized.linRicci_add_smooth` (proof elided · prova elidida)

```lean
theorem linRicci_add_smooth (h k : TensorField)
    (hh : ∀ μ ν, ContDiff ℝ ∞ (h μ ν))
    (hk : ∀ μ ν, ContDiff ℝ ∞ (k μ ν)) (μ ν : Fin 4) (x : Spacetime) :
    linRicci (fun a b y => h a b y + k a b y) μ ν x =
      linRicci h μ ν x + linRicci k μ ν x := …
```

**def** `ChatgptAudit.GeneralLinearized.gaugeShift`

```lean
def gaugeShift (h : TensorField) (ξ : CovectorField) : TensorField :=
  fun μ ν x => h μ ν x + gaugeField ξ μ ν x
```

**theorem** `ChatgptAudit.GeneralLinearized.general_smooth_gauge_invariance` (proof elided · prova elidida)

```lean
theorem general_smooth_gauge_invariance (h : TensorField) (ξ : CovectorField)
    (hh : ∀ μ ν, ContDiff ℝ ∞ (h μ ν))
    (hξ : ∀ a, ContDiff ℝ ∞ (ξ a)) (μ ν : Fin 4) (x : Spacetime) :
    linRicci (gaugeShift h ξ) μ ν x = linRicci h μ ν x := …
```

**def** `ChatgptAudit.GeneralLinearized.linScalar`

```lean
def linScalar (h : TensorField) (x : Spacetime) : ℝ :=
  ∑ a : Fin 4, etaDiag a * linRicci h a a x
```

**def** `ChatgptAudit.GeneralLinearized.linEinstein`

```lean
def linEinstein (h : TensorField) (μ ν : Fin 4) (x : Spacetime) : ℝ :=
  linRicci h μ ν x - (if μ = ν then etaDiag μ else 0) * linScalar h x / 2
```

**theorem** `ChatgptAudit.GeneralLinearized.general_smooth_scalar_gauge_invariance` (proof elided · prova elidida)

```lean
theorem general_smooth_scalar_gauge_invariance (h : TensorField) (ξ : CovectorField)
    (hh : ∀ μ ν, ContDiff ℝ ∞ (h μ ν))
    (hξ : ∀ a, ContDiff ℝ ∞ (ξ a)) (x : Spacetime) :
    linScalar (gaugeShift h ξ) x = linScalar h x := …
```

**theorem** `ChatgptAudit.GeneralLinearized.general_smooth_einstein_gauge_invariance` (proof elided · prova elidida)

```lean
theorem general_smooth_einstein_gauge_invariance (h : TensorField) (ξ : CovectorField)
    (hh : ∀ μ ν, ContDiff ℝ ∞ (h μ ν))
    (hξ : ∀ a, ContDiff ℝ ∞ (ξ a)) (μ ν : Fin 4) (x : Spacetime) :
    linEinstein (gaugeShift h ξ) μ ν x = linEinstein h μ ν x := …
```

**theorem** `ChatgptAudit.GeneralLinearized.general_smooth_gauge_preserves_vacuum` (proof elided · prova elidida)

```lean
theorem general_smooth_gauge_preserves_vacuum (h : TensorField) (ξ : CovectorField)
    (hh : ∀ μ ν, ContDiff ℝ ∞ (h μ ν))
    (hξ : ∀ a, ContDiff ℝ ∞ (ξ a)) :
    (∀ μ ν x, linRicci (gaugeShift h ξ) μ ν x = 0) ↔
      (∀ μ ν x, linRicci h μ ν x = 0) := …
```

### `TGLExt.GeneralMetricClausius` · v350 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeneralMetricClausius.lean)

**def** `ChatgptAudit.GeneralClausius.MetricScreenFamily`

```lean
def MetricScreenFamily (U : Set Coordinate4) (g : TensorField4) :=
  ∀ p, p ∈ U → ∀ v, v ≠ 0 → tensorQuad (g p) v = 0 →
    EquilibriumScreenData U g (leviCivitaField g (metricInverse g)) p v
```

**def** `ChatgptAudit.GeneralClausius.MetricScreenClausius`

```lean
def MetricScreenClausius
    {U : Set Coordinate4} {g : TensorField4} {p v : Coordinate4}
    (P : EquilibriumScreenData U g (leviCivitaField g (metricInverse g)) p v)
    (T : TensorField4) (rate eta : ℝ) (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ i j, DifferentiableOn ℝ (fun x => T x i j) U) : Prop :=
  Tendsto (fun t => horizonBalancePrimitive rate eta
    (inducedArea g P.curve P.screen.vectors) (constructedHeat P T rate hU hg hT) t / t^2)
    (𝓝[<] 0) (𝓝 0)
```

**theorem** `ChatgptAudit.GeneralClausius.metric_screen_clausius_iff_null_balance` (proof elided · prova elidida)

```lean
theorem metric_screen_clausius_iff_null_balance
    (U : Set Coordinate4) (hU : IsOpen U) (g T : TensorField4)
    (hLor : ∀ x∈U, LorentzByCongruence (g x)) (hg : SmoothMatrixOn U g)
    (hT : ∀ i j, DifferentiableOn ℝ (fun x => T x i j) U)
    (p v : Coordinate4) (hp : p∈U)
    (P : EquilibriumScreenData U g (leviCivitaField g (metricInverse g)) p v)
    (rate eta : ℝ) (hrate : rate ≠ 0) (heta : eta ≠ 0) :
    MetricScreenClausius P T rate eta hU hg hT ↔
      tensorQuad (coordinateRicci (leviCivitaField g (metricInverse g)) p) v =
        (2*Real.pi/eta) * tensorQuad (T p) v := …
```

**theorem** `ChatgptAudit.GeneralClausius.metric_screen_clausius_independent_of_screen` (proof elided · prova elidida)

```lean
theorem metric_screen_clausius_independent_of_screen
    (U : Set Coordinate4) (hU : IsOpen U) (g T : TensorField4)
    (hLor : ∀ x∈U, LorentzByCongruence (g x)) (hg : SmoothMatrixOn U g)
    (hT : ∀ i j, DifferentiableOn ℝ (fun x => T x i j) U)
    (p v : Coordinate4) (hp : p∈U)
    (P Q : EquilibriumScreenData U g (leviCivitaField g (metricInverse g)) p v)
    (rate eta : ℝ) (hrate : rate ≠ 0) (heta : eta ≠ 0) :
    MetricScreenClausius P T rate eta hU hg hT ↔
      MetricScreenClausius Q T rate eta hU hg hT := …
```

**theorem** `ChatgptAudit.GeneralClausius.metric_einstein_from_screen_clausius` (proof elided · prova elidida)

```lean
theorem metric_einstein_from_screen_clausius
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (g T : TensorField4) (hLor : ∀ x∈U, LorentzByCongruence (g x))
    (hg : SmoothMatrixOn U g)
    (hT : ∀ i j, DifferentiableOn ℝ (fun x => T x i j) U)
    (hsT : ∀ x∈U, (T x)ᵀ = T x)
    (hdT : ∀ x∈U, ∀ j, tensorFieldDivergence (metricInverse g)
      (leviCivitaField g (metricInverse g)) T x j = 0)
    (screens : MetricScreenFamily U g)
    (rate eta : ℝ) (hrate : rate ≠ 0) (heta : eta ≠ 0)
    (hclausius : ∀ p (hp : p∈U) v (hv : v ≠ 0) (hn : tensorQuad (g p) v = 0),
      MetricScreenClausius (screens p hp v hv hn) T rate eta hU hg hT) :
    ∃ cosmological : ℝ, ∀ x∈U,
      geometricEinsteinTensor g (metricInverse g) (leviCivitaField g (metricInverse g)) x +
      cosmological • g x = (2*Real.pi/eta) • T x := …
```

**theorem** `ChatgptAudit.GeneralClausius.metric_unitary_matching_produces_clausius` (proof elided · prova elidida)

```lean
theorem metric_unitary_matching_produces_clausius
    {U : Set Coordinate4} {g : TensorField4} {p v : Coordinate4}
    (P : EquilibriumScreenData U g (leviCivitaField g (metricInverse g)) p v)
    (T : TensorField4) (rate eta : ℝ) (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ i j, DifferentiableOn ℝ (fun x => T x i j) U)
    (M : UnitaryScreenMatching P T rate eta hU hg hT) :
    MetricScreenClausius P T rate eta hU hg hT := …
```

**theorem** `ChatgptAudit.GeneralClausius.metric_einstein_from_unitary_matching` (proof elided · prova elidida)

```lean
theorem metric_einstein_from_unitary_matching
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (g T : TensorField4) (hLor : ∀ x∈U, LorentzByCongruence (g x))
    (hg : SmoothMatrixOn U g)
    (hT : ∀ i j, DifferentiableOn ℝ (fun x => T x i j) U)
    (hsT : ∀ x∈U, (T x)ᵀ = T x)
    (hdT : ∀ x∈U, ∀ j, tensorFieldDivergence (metricInverse g)
      (leviCivitaField g (metricInverse g)) T x j = 0)
    (screens : MetricScreenFamily U g)
    (rate eta : ℝ) (hrate : rate ≠ 0) (heta : eta ≠ 0)
    (hmatch : ∀ p (hp : p∈U) v (hv : v ≠ 0) (hn : tensorQuad (g p) v = 0),
      Nonempty (UnitaryScreenMatching (screens p hp v hv hn) T rate eta hU hg hT)) :
    ∃ cosmological : ℝ, ∀ x∈U,
      geometricEinsteinTensor g (metricInverse g) (leviCivitaField g (metricInverse g)) x +
      cosmological • g x = (2*Real.pi/eta) • T x := …
```

**def** `ChatgptAudit.GeneralClausius.pureTimeTensor`

> A nonzero source cannot be matched by a zero Einstein tensor through a scalar multiple of eta.

```lean
def pureTimeTensor : Tensor4 :=
  !![1,0,0,0; 0,0,0,0; 0,0,0,0; 0,0,0,0]
```

**theorem** `ChatgptAudit.GeneralClausius.nonzero_pure_time_source_has_no_scalar_metric_balance` (proof elided · prova elidida)

```lean
theorem nonzero_pure_time_source_has_no_scalar_metric_balance (coupling : ℝ)
    (hc : coupling ≠ 0) :
    ¬ ∃ cosmological : ℝ,
      (0 : Tensor4) + cosmological • eta4 = coupling • pureTimeTensor := …
```

### `TGLExt.GeneralMetricEinstein` · v350 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeneralMetricEinstein.lean)

**def** `ChatgptAudit.GeneralMetric.metricTraceScalar`

```lean
def metricTraceScalar (gInv A : TensorField4) (x : Coordinate4) : ℝ :=
  Matrix.trace (gInv x * A x) / 4
```

**theorem** `ChatgptAudit.GeneralMetric.metric_inverse_unique` (proof elided · prova elidida)

```lean
theorem metric_inverse_unique (g leftInv rightInv : Tensor4)
    (hl : leftInv * g = 1) (hr : g * rightInv = 1) :
    leftInv = rightInv := …
```

**theorem** `ChatgptAudit.GeneralMetric.trace_recovers_metric_multiple` (proof elided · prova elidida)

```lean
theorem trace_recovers_metric_multiple (g gInv : Tensor4) (c : ℝ)
    (hl : gInv * g = 1) : Matrix.trace (gInv * (c • g)) / 4 = c := …
```

**theorem** `ChatgptAudit.GeneralMetric.null_tensor_eq_metric_trace` (proof elided · prova elidida)

```lean
theorem null_tensor_eq_metric_trace (g gInv A : Tensor4)
    (hl : gInv * g = 1) (hg : LorentzByCongruence g) (hs : Aᵀ = A)
    (hn : ∀ v, tensorQuad g v = 0 → tensorQuad A v = 0) :
    A = (Matrix.trace (gInv * A) / 4) • g := …
```

**theorem** `ChatgptAudit.GeneralMetric.metric_trace_scalar_differentiable` (proof elided · prova elidida)

```lean
theorem metric_trace_scalar_differentiable
    (U : Set Coordinate4) (gInv A : TensorField4)
    (hgi : ∀ i j, DifferentiableOn ℝ (fun x => gInv x i j) U)
    (hA : ∀ i j, DifferentiableOn ℝ (fun x => A x i j) U) :
    DifferentiableOn ℝ (metricTraceScalar gInv A) U := …
```

**theorem** `ChatgptAudit.GeneralMetric.metric_conserved_null_tensor` (proof elided · prova elidida)

```lean
theorem metric_conserved_null_tensor
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (g gInv A : TensorField4)
    (hgs : ∀ x∈U, (g x)ᵀ = g x)
    (hl : ∀ x∈U, gInv x * g x = 1) (hr : ∀ x∈U, g x * gInv x = 1)
    (hLor : ∀ x∈U, LorentzByCongruence (g x))
    (hg : ∀ i j, DifferentiableOn ℝ (fun x => g x i j) U)
    (hgi : ∀ i j, DifferentiableOn ℝ (fun x => gInv x i j) U)
    (hA : ∀ i j, DifferentiableOn ℝ (fun x => A x i j) U)
    (hs : ∀ x∈U, (A x)ᵀ = A x)
    (hn : ∀ x∈U, ∀ v, tensorQuad (g x) v = 0 → tensorQuad (A x) v = 0)
    (hd : ∀ x∈U, ∀ j,
      tensorFieldDivergence gInv (leviCivitaField g gInv) A x j = 0) :
    ∃ c : ℝ, ∀ x∈U, A x = c • g x := …
```

**theorem** `ChatgptAudit.GeneralMetric.metric_conserved_null_balance` (proof elided · prova elidida)

```lean
theorem metric_conserved_null_balance
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (g gInv G T : TensorField4) (coupling : ℝ)
    (hgs : ∀ x∈U, (g x)ᵀ = g x)
    (hl : ∀ x∈U, gInv x * g x = 1) (hr : ∀ x∈U, g x * gInv x = 1)
    (hLor : ∀ x∈U, LorentzByCongruence (g x))
    (hg : ∀ i j, DifferentiableOn ℝ (fun x => g x i j) U)
    (hgi : ∀ i j, DifferentiableOn ℝ (fun x => gInv x i j) U)
    (hG : ∀ i j, DifferentiableOn ℝ (fun x => G x i j) U)
    (hT : ∀ i j, DifferentiableOn ℝ (fun x => T x i j) U)
    (hsG : ∀ x∈U, (G x)ᵀ = G x) (hsT : ∀ x∈U, (T x)ᵀ = T x)
    (hn : ∀ x∈U, ∀ v, tensorQuad (g x) v = 0 →
      tensorQuad (G x - coupling • T x) v = 0)
    (hdG : ∀ x∈U, ∀ j,
      tensorFieldDivergence gInv (leviCivitaField g gInv) G x j = 0)
    (hdT : ∀ x∈U, ∀ j,
      tensorFieldDivergence gInv (leviCivitaField g gInv) T x j = 0) :
    ∃ cosmological : ℝ, ∀ x∈U, G x + cosmological • g x = coupling • T x := …
```

**theorem** `ChatgptAudit.GeneralMetric.metric_einstein_equation_from_ricci_null_balance` (proof elided · prova elidida)

```lean
theorem metric_einstein_equation_from_ricci_null_balance
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (g gInv T : TensorField4) (coupling : ℝ)
    (hgs : ∀ x∈U, (g x)ᵀ = g x)
    (hl : ∀ x∈U, gInv x * g x = 1) (hr : ∀ x∈U, g x * gInv x = 1)
    (hLor : ∀ x∈U, LorentzByCongruence (g x))
    (hg : SmoothMatrixOn U g) (hgi : SmoothMatrixOn U gInv)
    (hT : ∀ i j, DifferentiableOn ℝ (fun x => T x i j) U)
    (hsT : ∀ x∈U, (T x)ᵀ = T x)
    (hn : ∀ x∈U, ∀ v, tensorQuad (g x) v = 0 →
      tensorQuad (coordinateRicci (leviCivitaField g gInv) x - coupling • T x) v = 0)
    (hdT : ∀ x∈U, ∀ j,
      tensorFieldDivergence gInv (leviCivitaField g gInv) T x j = 0) :
    ∃ cosmological : ℝ, ∀ x∈U,
      geometricEinsteinTensor g gInv (leviCivitaField g gInv) x +
      cosmological • g x = coupling • T x := …
```

**def** `ChatgptAudit.GeneralMetric.metricInverse`

```lean
def metricInverse (g : TensorField4) : TensorField4 := fun x => (g x)⁻¹
```

**theorem** `ChatgptAudit.GeneralMetric.lorentz_metric_symmetric` (proof elided · prova elidida)

```lean
theorem lorentz_metric_symmetric (g : Tensor4) (hg : LorentzByCongruence g) :
    gᵀ = g := …
```

**theorem** `ChatgptAudit.GeneralMetric.lorentz_metric_det_negative` (proof elided · prova elidida)

```lean
theorem lorentz_metric_det_negative (g : Tensor4) (hg : LorentzByCongruence g) :
    g.det < 0 := …
```

**theorem** `ChatgptAudit.GeneralMetric.smooth_metric_determinant` (proof elided · prova elidida)

```lean
theorem smooth_metric_determinant (U : Set Coordinate4) (g : TensorField4)
    (hg : SmoothMatrixOn U g) :
    ContDiffOn ℝ ∞ (fun x => (g x).det) U := …
```

**theorem** `ChatgptAudit.GeneralMetric.smooth_metric_adjugate` (proof elided · prova elidida)

```lean
theorem smooth_metric_adjugate (U : Set Coordinate4) (g : TensorField4)
    (hg : SmoothMatrixOn U g) :
    SmoothMatrixOn U (fun x => (g x).adjugate) := …
```

**theorem** `ChatgptAudit.GeneralMetric.constructed_metric_inverse_smooth` (proof elided · prova elidida)

```lean
theorem constructed_metric_inverse_smooth
    (U : Set Coordinate4) (g : TensorField4)
    (hg : SmoothMatrixOn U g) (hLor : ∀ x∈U, LorentzByCongruence (g x)) :
    SmoothMatrixOn U (metricInverse g) := …
```

**theorem** `ChatgptAudit.GeneralMetric.constructed_metric_inverse_left` (proof elided · prova elidida)

```lean
theorem constructed_metric_inverse_left (g : TensorField4) (x : Coordinate4)
    (hg : LorentzByCongruence (g x)) : metricInverse g x * g x = 1 := …
```

**theorem** `ChatgptAudit.GeneralMetric.constructed_metric_inverse_right` (proof elided · prova elidida)

```lean
theorem constructed_metric_inverse_right (g : TensorField4) (x : Coordinate4)
    (hg : LorentzByCongruence (g x)) : g x * metricInverse g x = 1 := …
```

**theorem** `ChatgptAudit.GeneralMetric.metric_only_einstein_equation` (proof elided · prova elidida)

```lean
theorem metric_only_einstein_equation
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (g T : TensorField4) (coupling : ℝ)
    (hLor : ∀ x∈U, LorentzByCongruence (g x)) (hg : SmoothMatrixOn U g)
    (hT : ∀ i j, DifferentiableOn ℝ (fun x => T x i j) U)
    (hsT : ∀ x∈U, (T x)ᵀ = T x)
    (hn : ∀ x∈U, ∀ v, tensorQuad (g x) v = 0 →
      tensorQuad (coordinateRicci (leviCivitaField g (metricInverse g)) x -
        coupling • T x) v = 0)
    (hdT : ∀ x∈U, ∀ j,
      tensorFieldDivergence (metricInverse g)
        (leviCivitaField g (metricInverse g)) T x j = 0) :
    ∃ cosmological : ℝ, ∀ x∈U,
      geometricEinsteinTensor g (metricInverse g) (leviCivitaField g (metricInverse g)) x +
      cosmological • g x = coupling • T x := …
```

### `TGLExt.GeneralSourceEinsteinBridge` · v350 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeneralSourceEinsteinBridge.lean)

**theorem** `ChatgptAudit.GeneralSourceEinstein.general_source_heat_matching` (proof elided · prova elidida)

> Heat is built from the supplied total source, not from a sectorwise conservation assumption.

```lean
theorem general_source_heat_matching
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4}
    {x direction : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x direction) (T : TensorField4) (rate : ℝ)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hTd : ∀ i j, DifferentiableOn ℝ (fun y => T y i j) U)
    (hLor : LorentzByCongruence (g x)) (hTs : (T x)ᵀ = T x)
    (hn : tensorQuad (g x) direction = 0) :
    Tendsto (fun t => microscopicHeatError (calibrationSourceCurve g T x direction) rate
      (constructedHeat P T rate hU hg hTd) t / t^2) (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.GeneralSourceEinstein.general_source_area_matching_iff_ricci` (proof elided · prova elidida)

> The remaining area law is equivalent to null Ricci balance for the supplied T.

```lean
theorem general_source_area_matching_iff_ricci
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4}
    {x direction : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x direction) (T : TensorField4) (eta : ℝ)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (ht : ∀ i j k, Gamma x i k j = Gamma x j k i)
    (hLor : LorentzByCongruence (g x)) (hTs : (T x)ᵀ = T x)
    (hn : tensorQuad (g x) direction = 0) :
    Tendsto (fun t => microscopicAreaError (calibrationSourceCurve g T x direction) eta
      (inducedArea g P.curve P.screen.vectors) t / t^2) (𝓝[<] 0) (𝓝 0) ↔
      eta * tensorQuad (coordinateRicci Gamma x) direction =
        2*Real.pi * tensorQuad (T x) direction := …
```

**theorem** `ChatgptAudit.GeneralSourceEinstein.general_source_einstein_from_area` (proof elided · prova elidida)

> Representation is general; area matching and total conservation remain explicit physical inputs.

```lean
theorem general_source_einstein_from_area
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (g T : TensorField4) (hg : SmoothMatrixOn U g) (hT : SmoothMatrixOn U T)
    (hLor : ∀ x ∈ U, LorentzByCongruence (g x)) (hTs : ∀ x ∈ U, (T x)ᵀ = T x)
    (screens : MetricScreenFamily U g) (eta : ℝ) (heta : eta ≠ 0)
    (hd : ∀ x ∈ U, ∀ j, tensorFieldDivergence (metricInverse g)
      (leviCivitaField g (metricInverse g)) T x j = 0)
    (harea : ∀ x (hx : x ∈ U) direction (hv : direction ≠ 0)
      (hn : tensorQuad (g x) direction = 0),
      Tendsto (fun t => microscopicAreaError (calibrationSourceCurve g T x direction) eta
        (inducedArea g (screens x hx direction hv hn).curve
          (screens x hx direction hv hn).screen.vectors) t / t^2) (𝓝[<] 0) (𝓝 0)) :
    ∃ cosmological : ℝ, ∀ x ∈ U,
      geometricEinsteinTensor g (metricInverse g) (leviCivitaField g (metricInverse g)) x +
        cosmological • g x = (2*Real.pi/eta) • T x := …
```

### `TGLExt.GeneralSourceResponseReconstruction` · v350 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeneralSourceResponseReconstruction.lean)

**def** `ChatgptAudit.FullSourceResponse.calibratedPointResponse`

```lean
def calibratedPointResponse (g gi T : Tensor4) (d : Coordinate4) : ℝ :=
  jointResponse calibrationLabelData
    (fun j => covectorRead (calibrationCovector (traceReverse g gi T) j) d)
```

**def** `ChatgptAudit.FullSourceResponse.normalizedSamples`

```lean
def normalizedSamples (s : ResponseSamples) : ResponseSamples :=
  fun i => s i / (-Real.pi)
```

**def** `ChatgptAudit.FullSourceResponse.decodeSource`

```lean
def decodeSource (g gi : Tensor4) (s : ResponseSamples) : Tensor4 :=
  traceReverse g gi (decodeResponse (normalizedSamples s))
```

**theorem** `ChatgptAudit.FullSourceResponse.calibrated_point_response_all_directions` (proof elided · prova elidida)

```lean
theorem calibrated_point_response_all_directions (g gi T : Tensor4) (d : Coordinate4)
    (hg : gᵀ = g) (hT : Tᵀ = T) :
    calibratedPointResponse g gi T d = -Real.pi * tensorQuad (traceReverse g gi T) d := …
```

**theorem** `ChatgptAudit.FullSourceResponse.normalized_point_response` (proof elided · prova elidida)

```lean
theorem normalized_point_response (g gi T : Tensor4) (d : Coordinate4)
    (hg : gᵀ = g) (hT : Tᵀ = T) :
    calibratedPointResponse g gi T d / (-Real.pi) = tensorQuad (traceReverse g gi T) d := …
```

**theorem** `ChatgptAudit.FullSourceResponse.source_field_response_all_directions` (proof elided · prova elidida)

```lean
theorem source_field_response_all_directions (g T : TensorField4) (x d : Coordinate4)
    (hg : (g x)ᵀ = g x) (hT : (T x)ᵀ = T x) :
    calibrationSourceResponse g T x d =
      -Real.pi * tensorQuad (traceReverse (g x) (metricInverse g x) (T x)) d := …
```

**theorem** `ChatgptAudit.FullSourceResponse.normalized_sample_response` (proof elided · prova elidida)

```lean
theorem normalized_sample_response (q : Coordinate4 → ℝ) :
    normalizedSamples (sampleResponse q) = sampleResponse (fun d => q d / (-Real.pi)) := …
```

**theorem** `ChatgptAudit.FullSourceResponse.ten_responses_reconstruct_source` (proof elided · prova elidida)

```lean
theorem ten_responses_reconstruct_source (g gi T : Tensor4)
    (hi : gi*g = 1) (hg : gᵀ = g) (hT : Tᵀ = T) :
    decodeSource g gi (sampleResponse (calibratedPointResponse g gi T)) = T := …
```

**theorem** `ChatgptAudit.FullSourceResponse.ten_responses_determine_source` (proof elided · prova elidida)

```lean
theorem ten_responses_determine_source (g gi T A : Tensor4)
    (hi : gi*g = 1) (hg : gᵀ = g) (hT : Tᵀ = T) (hA : Aᵀ = A)
    (hs : sampleResponse (calibratedPointResponse g gi T) =
      sampleResponse (calibratedPointResponse g gi A)) :
    T = A := …
```

**theorem** `ChatgptAudit.FullSourceResponse.ten_responses_reconstruct_source_field` (proof elided · prova elidida)

```lean
theorem ten_responses_reconstruct_source_field (g T : TensorField4) (x : Coordinate4)
    (hLor : LorentzByCongruence (g x)) (hT : (T x)ᵀ = T x) :
    decodeSource (g x) (metricInverse g x)
      (sampleResponse (calibrationSourceResponse g T x)) = T x := …
```

**theorem** `ChatgptAudit.FullSourceResponse.ten_responses_determine_source_field` (proof elided · prova elidida)

```lean
theorem ten_responses_determine_source_field (g T A : TensorField4) (x : Coordinate4)
    (hLor : LorentzByCongruence (g x)) (hT : (T x)ᵀ = T x) (hA : (A x)ᵀ = A x)
    (hs : sampleResponse (calibrationSourceResponse g T x) =
      sampleResponse (calibrationSourceResponse g A x)) :
    T x = A x := …
```

**theorem** `ChatgptAudit.FullSourceResponse.decode_source_injective` (proof elided · prova elidida)

```lean
theorem decode_source_injective (g gi : Tensor4) (hi : gi*g = 1) :
    Function.Injective (decodeSource g gi) := …
```

**theorem** `ChatgptAudit.FullSourceResponse.source_response_samples_roundtrip` (proof elided · prova elidida)

```lean
theorem source_response_samples_roundtrip (g gi : Tensor4)
    (hi : gi*g = 1) (hg : gᵀ = g) (s : ResponseSamples) :
    sampleResponse (calibratedPointResponse g gi (decodeSource g gi s)) = s := …
```

### `TGLExt.GeneralSourceUnitaryRealization` · v350 · 24 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeneralSourceUnitaryRealization.lean)

**def** `ChatgptAudit.GeneralSourceUnitary.calibrationLabelData`

```lean
def calibrationLabelData : UnitaryLabelData CalibrationIndex where
  weight := fun _ => 1/8
  weight_pos := calibration_weights_positive
  weight_sum := calibration_weights_normalized
  axisA := calibrationAxisA
  axisB := calibrationAxisB
  initialU := fun _ => 3/5
  initialV := fun _ => 4/5
  axis_normalized := calibration_axes_normalized
  initial_normalized := by intro j; norm_num
  positive_u := by intro j; norm_num
  positive_v := by intro j; norm_num
```

**def** `ChatgptAudit.GeneralSourceUnitary.calibrationSourceCovectors`

```lean
def calibrationSourceCovectors (g T : TensorField4) : CalibrationIndex → CovectorField4 :=
  fun j x => calibrationCovector (traceReverse (g x) (metricInverse g x) (T x)) j
```

**def** `ChatgptAudit.GeneralSourceUnitary.realizedSourceField`

```lean
def realizedSourceField (g T : TensorField4) : TensorField4 :=
  finiteCoherentStressField g (metricInverse g) (calibrationSourceCovectors g T)
    calibrationLabelData.weight calibrationLabelData.axisA calibrationLabelData.axisB
    calibrationLabelData.initialU calibrationLabelData.initialV
```

**def** `ChatgptAudit.GeneralSourceUnitary.calibrationSourceCurve`

```lean
def calibrationSourceCurve (g T : TensorField4) (x d : Coordinate4) :
    DiagonalStateCurve (jointBase calibrationLabelData) :=
  jointCovectorCurve calibrationLabelData (fun j => calibrationSourceCovectors g T j x) d
```

**def** `ChatgptAudit.GeneralSourceUnitary.calibrationSourceResponse`

```lean
def calibrationSourceResponse (g T : TensorField4) (x d : Coordinate4) : ℝ :=
  jointResponse calibrationLabelData
    (fun j => covectorRead (calibrationSourceCovectors g T j x) d)
```

**theorem** `ChatgptAudit.GeneralSourceUnitary.calibration_base_positive` (proof elided · prova elidida)

```lean
theorem calibration_base_positive :
    ∀ k, 0 < jointBase calibrationLabelData k := …
```

**theorem** `ChatgptAudit.GeneralSourceUnitary.calibration_base_normalized` (proof elided · prova elidida)

```lean
theorem calibration_base_normalized :
    (∑ k, jointBase calibrationLabelData k) = 1 := …
```

**theorem** `ChatgptAudit.GeneralSourceUnitary.calibration_source_covectors_smooth` (proof elided · prova elidida)

```lean
theorem calibration_source_covectors_smooth (U : Set Coordinate4) (g T : TensorField4)
    (hg : SmoothMatrixOn U g) (hT : SmoothMatrixOn U T)
    (hLor : ∀ x ∈ U, LorentzByCongruence (g x)) (j : CalibrationIndex) :
    SmoothVectorOn U (calibrationSourceCovectors g T j) := …
```

**theorem** `ChatgptAudit.GeneralSourceUnitary.realized_source_eq` (proof elided · prova elidida)

```lean
theorem realized_source_eq (g T : TensorField4) (x : Coordinate4)
    (hLor : LorentzByCongruence (g x)) (hT : (T x)ᵀ = T x) :
    realizedSourceField g T x = T x := …
```

**theorem** `ChatgptAudit.GeneralSourceUnitary.realized_source_eq_on` (proof elided · prova elidida)

```lean
theorem realized_source_eq_on (U : Set Coordinate4) (g T : TensorField4)
    (hLor : ∀ x ∈ U, LorentzByCongruence (g x)) (hT : ∀ x ∈ U, (T x)ᵀ = T x) :
    EqOn (realizedSourceField g T) T U := …
```

**theorem** `ChatgptAudit.GeneralSourceUnitary.realized_source_symmetric` (proof elided · prova elidida)

```lean
theorem realized_source_symmetric (g T : TensorField4) (x : Coordinate4)
    (hLor : LorentzByCongruence (g x)) :
    (realizedSourceField g T x)ᵀ = realizedSourceField g T x := …
```

**theorem** `ChatgptAudit.GeneralSourceUnitary.realized_source_smooth` (proof elided · prova elidida)

```lean
theorem realized_source_smooth (U : Set Coordinate4) (g T : TensorField4)
    (hg : SmoothMatrixOn U g) (hT : SmoothMatrixOn U T)
    (hLor : ∀ x ∈ U, LorentzByCongruence (g x)) :
    SmoothMatrixOn U (realizedSourceField g T) := …
```

**theorem** `ChatgptAudit.GeneralSourceUnitary.realized_source_divergence_eq` (proof elided · prova elidida)

```lean
theorem realized_source_divergence_eq (U : Set Coordinate4) (hU : IsOpen U)
    (g T : TensorField4) (Gamma : ConnectionField4)
    (hLor : ∀ x ∈ U, LorentzByCongruence (g x)) (hT : ∀ x ∈ U, (T x)ᵀ = T x)
    (x : Coordinate4) (hx : x ∈ U) :
    tensorFieldDivergence (metricInverse g) Gamma (realizedSourceField g T) x =
      tensorFieldDivergence (metricInverse g) Gamma T x := …
```

**theorem** `ChatgptAudit.GeneralSourceUnitary.realized_source_conserved` (proof elided · prova elidida)

```lean
theorem realized_source_conserved (U : Set Coordinate4) (hU : IsOpen U)
    (g T : TensorField4) (Gamma : ConnectionField4)
    (hLor : ∀ x ∈ U, LorentzByCongruence (g x)) (hT : ∀ x ∈ U, (T x)ᵀ = T x)
    (hc : ∀ x ∈ U, ∀ j, tensorFieldDivergence (metricInverse g) Gamma T x j = 0) :
    ∀ x ∈ U, ∀ j, tensorFieldDivergence (metricInverse g) Gamma
      (realizedSourceField g T) x j = 0 := …
```

**theorem** `ChatgptAudit.GeneralSourceUnitary.calibration_source_weights_nonnegative` (proof elided · prova elidida)

```lean
theorem calibration_source_weights_nonnegative (g T : TensorField4) (x d : Coordinate4)
    (t : ℝ) : ∀ k, 0 ≤ (calibrationSourceCurve g T x d).weights t k := …
```

**theorem** `ChatgptAudit.GeneralSourceUnitary.calibration_source_weights_normalized` (proof elided · prova elidida)

```lean
theorem calibration_source_weights_normalized (g T : TensorField4) (x d : Coordinate4)
    (t : ℝ) : ∑ k, (calibrationSourceCurve g T x d).weights t k = 1 := …
```

**theorem** `ChatgptAudit.GeneralSourceUnitary.calibration_source_curve_tangent_zero` (proof elided · prova elidida)

```lean
theorem calibration_source_curve_tangent_zero (g T : TensorField4) (x d : Coordinate4) :
    (calibrationSourceCurve g T x d).tangent 0 = 0 := …
```

**theorem** `ChatgptAudit.GeneralSourceUnitary.calibration_source_entropy_quadratic_limit` (proof elided · prova elidida)

```lean
theorem calibration_source_entropy_quadratic_limit (g T : TensorField4) (x d : Coordinate4) :
    Tendsto (fun t => (finiteEntropy ((calibrationSourceCurve g T x d).weights t) -
      finiteEntropy (jointBase calibrationLabelData)) / t^2)
      (𝓝[<] (0 : ℝ)) (𝓝 (calibrationSourceResponse g T x d)) := …
```

**theorem** `ChatgptAudit.GeneralSourceUnitary.calibration_source_modular_quadratic_limit` (proof elided · prova elidida)

```lean
theorem calibration_source_modular_quadratic_limit (g T : TensorField4) (x d : Coordinate4) :
    Tendsto (fun t => modularIncrement (jointBase calibrationLabelData)
      ((calibrationSourceCurve g T x d).weights t) / t^2)
      (𝓝[<] (0 : ℝ)) (𝓝 (calibrationSourceResponse g T x d)) := …
```

**theorem** `ChatgptAudit.GeneralSourceUnitary.calibration_source_response_null` (proof elided · prova elidida)

```lean
theorem calibration_source_response_null (g T : TensorField4) (x d : Coordinate4)
    (hLor : LorentzByCongruence (g x)) (hT : (T x)ᵀ = T x)
    (hn : tensorQuad (g x) d = 0) :
    calibrationSourceResponse g T x d = -Real.pi * tensorQuad (T x) d := …
```

**theorem** `ChatgptAudit.GeneralSourceUnitary.calibration_source_entropy_null_limit` (proof elided · prova elidida)

```lean
theorem calibration_source_entropy_null_limit (g T : TensorField4) (x d : Coordinate4)
    (hLor : LorentzByCongruence (g x)) (hT : (T x)ᵀ = T x)
    (hn : tensorQuad (g x) d = 0) :
    Tendsto (fun t => (finiteEntropy ((calibrationSourceCurve g T x d).weights t) -
      finiteEntropy (jointBase calibrationLabelData)) / t^2)
      (𝓝[<] (0 : ℝ)) (𝓝 (-Real.pi * tensorQuad (T x) d)) := …
```

**theorem** `ChatgptAudit.GeneralSourceUnitary.calibration_source_modular_null_limit` (proof elided · prova elidida)

```lean
theorem calibration_source_modular_null_limit (g T : TensorField4) (x d : Coordinate4)
    (hLor : LorentzByCongruence (g x)) (hT : (T x)ᵀ = T x)
    (hn : tensorQuad (g x) d = 0) :
    Tendsto (fun t => modularIncrement (jointBase calibrationLabelData)
      ((calibrationSourceCurve g T x d).weights t) / t^2)
      (𝓝[<] (0 : ℝ)) (𝓝 (-Real.pi * tensorQuad (T x) d)) := …
```

**theorem** `ChatgptAudit.GeneralSourceUnitary.calibration_source_block_unitary` (proof elided · prova elidida)

```lean
theorem calibration_source_block_unitary (g T : TensorField4) (x d : Coordinate4) (t : ℝ) :
    let F := …
```

**theorem** `ChatgptAudit.GeneralSourceUnitary.calibration_source_amplitude_weights` (proof elided · prova elidida)

```lean
theorem calibration_source_amplitude_weights (g T : TensorField4)
    (x d : Coordinate4) (t : ℝ) (k : Fin 2 × CalibrationIndex) :
    let A := …
```

### `TGLExt.GibbsSamplingWindow` · v350 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GibbsSamplingWindow.lean)

**def** `ChatgptAudit.GibbsWindow.probeSpeedBudget`

```lean
def probeSpeedBudget (w : J → Coordinate4) : ℝ :=
  1 + ∑ i : Fin 10, ∑ j, |covectorRead (w j) (probeDirections i)|
```

**def** `ChatgptAudit.GibbsWindow.probeTimeRadius`

```lean
def probeTimeRadius (w : J → Coordinate4) : ℝ := 1 / probeSpeedBudget w
```

**theorem** `ChatgptAudit.GibbsWindow.probe_speed_budget_positive` (proof elided · prova elidida)

```lean
theorem probe_speed_budget_positive (w : J → Coordinate4) : 0 < probeSpeedBudget w := …
```

**theorem** `ChatgptAudit.GibbsWindow.probe_time_radius_positive` (proof elided · prova elidida)

```lean
theorem probe_time_radius_positive (w : J → Coordinate4) : 0 < probeTimeRadius w := …
```

**theorem** `ChatgptAudit.GibbsWindow.probe_speed_le_budget` (proof elided · prova elidida)

```lean
theorem probe_speed_le_budget (w : J → Coordinate4) (i : Fin 10) (j : J) :
    |covectorRead (w j) (probeDirections i)| ≤ probeSpeedBudget w := …
```

**theorem** `ChatgptAudit.GibbsWindow.probe_clock_window_of_small_time` (proof elided · prova elidida)

```lean
theorem probe_clock_window_of_small_time (w : J → Coordinate4) {t : ℝ}
    (ht : |t| ≤ probeTimeRadius w) : ProbeClockWindow w t := …
```

**theorem** `ChatgptAudit.GibbsWindow.nonzero_probe_time_exists` (proof elided · prova elidida)

```lean
theorem nonzero_probe_time_exists (w : J → Coordinate4) :
    ∃ t : ℝ, t≠0 ∧ ProbeClockWindow w t := …
```

**theorem** `ChatgptAudit.GibbsWindow.noise_truncation_balance` (proof elided · prova elidida)

```lean
theorem noise_truncation_balance {noise C t : ℝ} (ht : t≠0) (hb : C*t^4=noise) :
    noise/t^2+C*t^2=2*C*t^2 := …
```

**theorem** `ChatgptAudit.GibbsWindow.gibbs_source_error_on_explicit_window` (proof elided · prova elidida)

> Finite source reconstruction has a proved nonempty sampling interval for the Gibbs protocol.

```lean
theorem gibbs_source_error_on_explicit_window (k : J → ℝ) (hk : ∀ j, 0 < k j)
    (w : J → Coordinate4) (g gi : Tensor4) {B G : ℝ} (hB : 0≤B)
    (hg : ∀ i j, |g i j|≤G) (hgi : ∀ i j, |gi i j|≤B) :
    ∃ C : ℝ, 0≤C ∧ ∀ (t noise : ℝ) (observed : ResponseSamples),
      t≠0 → |t|≤probeTimeRadius w → 0≤noise →
      (∀ i, |observed i-gibbsEntropyIncrement k w (probeDirections i) t|≤noise) →
      TensorErrorBound ((1+8*G*B)*(3*(noise/t^2+C*t^2)/(2*Real.pi)))
        (decodeSource g gi (fun i => observed i/t^2))
        (decodeSource g gi (sampleResponse (probeEntropyResponse (fun j => gibbsSlope (k j)) w))) := …
```

### `TGLExt.GravitationalChartGluing` · v350 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GravitationalChartGluing.lean)

**def** `ChatgptAudit.ChartGluing.recordEinstein`

```lean
def recordEinstein {U : Set Coordinate4} (R : GravitationalResponseRecord U) : TensorField4 :=
  geometricEinsteinTensor (recordMetric R) (metricInverse (recordMetric R))
    (leviCivitaField (recordMetric R) (metricInverse (recordMetric R)))
```

**theorem** `ChatgptAudit.ChartGluing.record_metric_ne_zero` (proof elided · prova elidida)

```lean
theorem record_metric_ne_zero {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    (x : Coordinate4) (hx : x ∈ U) : recordMetric R x ≠ 0 := …
```

**theorem** `ChatgptAudit.ChartGluing.einstein_scalar_unique` (proof elided · prova elidida)

```lean
theorem einstein_scalar_unique (g E T : Tensor4) (k a b : ℝ) (hg : g ≠ 0)
    (ha : E + a • g = k • T) (hb : E + b • g = k • T) : a = b := …
```

**theorem** `ChatgptAudit.ChartGluing.frame_equation_transport` (proof elided · prova elidida)

```lean
theorem frame_equation_transport (F g E T : Tensor4) (k a : ℝ)
    (h : E + a • g = k • T) :
    frameMetric F E + a • frameMetric F g = k • frameMetric F T := …
```

**def** `ChatgptAudit.ChartGluing.RecordOverlap`

> Tensorial matching at an overlap. The equality for the geometric Einstein tensor
> is an explicit naturality obligation, not inferred from a change of labels.

```lean
def RecordOverlap {ι : Type} (U : ι → Set Coordinate4)
    (R : ∀ i, GravitationalResponseRecord (U i)) (i j : ι) : Prop :=
  ∃ x ∈ U i, ∃ y ∈ U j, ∃ F : Tensor4,
    F.det ≠ 0 ∧
    recordMetric (R j) y = frameMetric F (recordMetric (R i) x) ∧
    recordSource (R j) y = frameMetric F (recordSource (R i) x) ∧
    recordEinstein (R j) y = frameMetric F (recordEinstein (R i) x)
```

**theorem** `ChatgptAudit.ChartGluing.overlap_cosmological_equal` (proof elided · prova elidida)

```lean
theorem overlap_cosmological_equal {ι : Type} (U : ι → Set Coordinate4)
    (R : ∀ i, GravitationalResponseRecord (U i)) (k : ℝ) (a : ι → ℝ)
    (hlocal : ∀ i x, x ∈ U i →
      recordEinstein (R i) x + a i • recordMetric (R i) x = k • recordSource (R i) x)
    (i j : ι) (hij : RecordOverlap U R i j) : a i = a j := …
```

**theorem** `ChatgptAudit.ChartGluing.overlap_chain_cosmological_equal` (proof elided · prova elidida)

```lean
theorem overlap_chain_cosmological_equal {ι : Type} (U : ι → Set Coordinate4)
    (R : ∀ i, GravitationalResponseRecord (U i)) (k : ℝ) (a : ι → ℝ)
    (hlocal : ∀ i x, x ∈ U i →
      recordEinstein (R i) x + a i • recordMetric (R i) x = k • recordSource (R i) x)
    (i j : ι) (hij : Relation.EqvGen (RecordOverlap U R) i j) : a i = a j := …
```

**theorem** `ChatgptAudit.ChartGluing.local_equations_glue` (proof elided · prova elidida)

```lean
theorem local_equations_glue {ι : Type} (U : ι → Set Coordinate4)
    (R : ∀ i, GravitationalResponseRecord (U i)) (k : ℝ) (anchor : ι)
    (hconnected : ∀ i, Relation.EqvGen (RecordOverlap U R) anchor i)
    (hlocal : ∀ i, ∃ a : ℝ, ∀ x ∈ U i,
      recordEinstein (R i) x + a • recordMetric (R i) x = k • recordSource (R i) x) :
    ∃ a : ℝ, ∀ i x, x ∈ U i →
      recordEinstein (R i) x + a • recordMetric (R i) x = k • recordSource (R i) x := …
```

**theorem** `ChatgptAudit.ChartGluing.global_cosmological_unique` (proof elided · prova elidida)

```lean
theorem global_cosmological_unique {ι : Type} (U : ι → Set Coordinate4)
    (R : ∀ i, GravitationalResponseRecord (U i)) (k a b : ℝ)
    (hnonempty : ∃ i, (U i).Nonempty)
    (ha : ∀ i x, x ∈ U i →
      recordEinstein (R i) x + a • recordMetric (R i) x = k • recordSource (R i) x)
    (hb : ∀ i x, x ∈ U i →
      recordEinstein (R i) x + b • recordMetric (R i) x = k • recordSource (R i) x) :
    a = b := …
```

**structure** `ChatgptAudit.ChartGluing.AreaChart`

> Local physical premises applied to the actual 48-outcome preparation.
> It contains no Einstein equation as a field.

```lean
structure AreaChart (eta : ℝ) where
  domain : Set Coordinate4
  open_domain : IsOpen domain
  connected_domain : IsPreconnected domain
  record : GravitationalResponseRecord domain
  screens : MetricScreenFamily domain (recordMetric record)
  conserved : ∀ x ∈ domain, ∀ j,
    tensorFieldDivergence (metricInverse (recordMetric record))
      (leviCivitaField (recordMetric record) (metricInverse (recordMetric record)))
      (recordSource record) x j = 0
  area : ∀ x (hx : x ∈ domain) d (hv : d ≠ 0)
    (hn : tensorQuad (recordMetric record x) d = 0),
    Tendsto (fun t => microscopicAreaError (unifiedPreparation record x d) eta
      (inducedArea (recordMetric record) (screens x hx d hv hn).curve
        (screens x hx d hv hn).screen.vectors) t / t^2) (𝓝[<] (0 : ℝ)) (𝓝 0)
```

**theorem** `ChatgptAudit.ChartGluing.area_chart_einstein` (proof elided · prova elidida)

```lean
theorem area_chart_einstein {eta : ℝ} (C : AreaChart eta) (heta : eta ≠ 0) :
    ∃ a : ℝ, ∀ x ∈ C.domain,
      recordEinstein C.record x + a • recordMetric C.record x =
        (2*Real.pi/eta) • recordSource C.record x := …
```

**theorem** `ChatgptAudit.ChartGluing.area_atlas_global_einstein` (proof elided · prova elidida)

```lean
theorem area_atlas_global_einstein {ι : Type} (eta : ℝ) (heta : eta ≠ 0)
    (C : ι → AreaChart eta) (anchor : ι)
    (hconnected : ∀ i, Relation.EqvGen
      (RecordOverlap (fun i => (C i).domain) (fun i => (C i).record)) anchor i) :
    ∃ a : ℝ, ∀ i x, x ∈ (C i).domain →
      recordEinstein (C i).record x + a • recordMetric (C i).record x =
        (2*Real.pi/eta) • recordSource (C i).record x := …
```

**theorem** `ChatgptAudit.ChartGluing.area_atlas_unique_global_einstein` (proof elided · prova elidida)

```lean
theorem area_atlas_unique_global_einstein {ι : Type} (eta : ℝ) (heta : eta ≠ 0)
    (C : ι → AreaChart eta) (anchor : ι)
    (hnonempty : ∃ i, (C i).domain.Nonempty)
    (hconnected : ∀ i, Relation.EqvGen
      (RecordOverlap (fun i => (C i).domain) (fun i => (C i).record)) anchor i) :
    ∃! a : ℝ, ∀ i x, x ∈ (C i).domain →
      recordEinstein (C i).record x + a • recordMetric (C i).record x =
        (2*Real.pi/eta) • recordSource (C i).record x := …
```

### `TGLExt.GravitationalResponseRecord` · v350 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GravitationalResponseRecord.lean)

**structure** `ChatgptAudit.GravitationalRecord.GravitationalResponseRecord`

> The record stores probabilities and response coefficients, with explicit regularity.
> It does not assert that a physical selection realizes these data.

```lean
structure GravitationalResponseRecord (U : Set Coordinate4) where
  metric : LorentzProbabilityRecord U
  responses : Coordinate4 → ResponseSamples
  smooth_responses : ∀ i, ContDiffOn ℝ ∞ (fun x => responses x i) U
```

**def** `ChatgptAudit.GravitationalRecord.recordMetric`

```lean
def recordMetric {U : Set Coordinate4} (R : GravitationalResponseRecord U) : TensorField4 :=
  decodeRecord R.metric.data
```

**def** `ChatgptAudit.GravitationalRecord.recordSource`

```lean
def recordSource {U : Set Coordinate4} (R : GravitationalResponseRecord U) : TensorField4 :=
  fun x => decodeSource (recordMetric R x) (metricInverse (recordMetric R) x) (R.responses x)
```

**def** `ChatgptAudit.GravitationalRecord.recordPreparation`

```lean
def recordPreparation {U : Set Coordinate4} (R : GravitationalResponseRecord U)
    (x d : Coordinate4) : DiagonalStateCurve (jointBase calibrationLabelData) :=
  calibrationSourceCurve (recordMetric R) (recordSource R) x d
```

**theorem** `ChatgptAudit.GravitationalRecord.record_metric_smooth` (proof elided · prova elidida)

```lean
theorem record_metric_smooth {U : Set Coordinate4} (R : GravitationalResponseRecord U) :
    SmoothMatrixOn U (recordMetric R) := …
```

**theorem** `ChatgptAudit.GravitationalRecord.record_metric_lorentz` (proof elided · prova elidida)

```lean
theorem record_metric_lorentz {U : Set Coordinate4} (R : GravitationalResponseRecord U) :
    ∀ x ∈ U, LorentzByCongruence (recordMetric R x) := …
```

**theorem** `ChatgptAudit.GravitationalRecord.record_metric_symmetric` (proof elided · prova elidida)

```lean
theorem record_metric_symmetric {U : Set Coordinate4} (R : GravitationalResponseRecord U) :
    ∀ x ∈ U, (recordMetric R x)ᵀ=recordMetric R x := …
```

**theorem** `ChatgptAudit.GravitationalRecord.response_tensor_smooth` (proof elided · prova elidida)

```lean
theorem response_tensor_smooth {U : Set Coordinate4} (R : GravitationalResponseRecord U) :
    SmoothMatrixOn U (fun x => decodeResponse (normalizedSamples (R.responses x))) := …
```

**theorem** `ChatgptAudit.GravitationalRecord.record_source_smooth` (proof elided · prova elidida)

```lean
theorem record_source_smooth {U : Set Coordinate4} (R : GravitationalResponseRecord U) :
    SmoothMatrixOn U (recordSource R) := …
```

**theorem** `ChatgptAudit.GravitationalRecord.record_source_symmetric` (proof elided · prova elidida)

```lean
theorem record_source_symmetric {U : Set Coordinate4} (R : GravitationalResponseRecord U) :
    ∀ x ∈ U, (recordSource R x)ᵀ=recordSource R x := …
```

**theorem** `ChatgptAudit.GravitationalRecord.record_metric_recovered_from_labelled_state` (proof elided · prova elidida)

```lean
theorem record_metric_recovered_from_labelled_state {U : Set Coordinate4}
    (R : GravitationalResponseRecord U) :
    decodeTensorField (stateProbabilityField (recordState R.metric.data))=recordMetric R := …
```

**theorem** `ChatgptAudit.GravitationalRecord.record_source_recovered_from_preparation` (proof elided · prova elidida)

```lean
theorem record_source_recovered_from_preparation {U : Set Coordinate4}
    (R : GravitationalResponseRecord U) (x : Coordinate4) (hx : x∈U) :
    decodeSource (recordMetric R x) (metricInverse (recordMetric R) x)
      (sampleResponse (calibrationSourceResponse (recordMetric R) (recordSource R) x)) =
        recordSource R x := …
```

**theorem** `ChatgptAudit.GravitationalRecord.record_preparation_normalized` (proof elided · prova elidida)

```lean
theorem record_preparation_normalized {U : Set Coordinate4}
    (R : GravitationalResponseRecord U) (x d : Coordinate4) (t : ℝ) :
    ∑ k, (recordPreparation R x d).weights t k = 1 := …
```

**theorem** `ChatgptAudit.GravitationalRecord.record_preparation_nonnegative` (proof elided · prova elidida)

```lean
theorem record_preparation_nonnegative {U : Set Coordinate4}
    (R : GravitationalResponseRecord U) (x d : Coordinate4) (t : ℝ) :
    ∀ k, 0 ≤ (recordPreparation R x d).weights t k := …
```

**theorem** `ChatgptAudit.GravitationalRecord.record_preparation_entropy_null` (proof elided · prova elidida)

```lean
theorem record_preparation_entropy_null {U : Set Coordinate4}
    (R : GravitationalResponseRecord U) (x d : Coordinate4) (hx : x∈U)
    (hn : tensorQuad (recordMetric R x) d=0) :
    Tendsto (fun t => (finiteEntropy ((recordPreparation R x d).weights t) -
      finiteEntropy (jointBase calibrationLabelData))/t^2)
      (𝓝[<] (0 : ℝ)) (𝓝 (-Real.pi * tensorQuad (recordSource R x) d)) := …
```

**theorem** `ChatgptAudit.GravitationalRecord.record_declared_responses_recovered` (proof elided · prova elidida)

> The preparation recovers exactly the ten response coefficients stored in this record.

```lean
theorem record_declared_responses_recovered {U : Set Coordinate4}
    (R : GravitationalResponseRecord U) (x : Coordinate4) (hx : x∈U) :
    sampleResponse (calibrationSourceResponse (recordMetric R) (recordSource R) x)=
      R.responses x := …
```

**theorem** `ChatgptAudit.GravitationalRecord.record_einstein_from_area` (proof elided · prova elidida)

> Conditional sufficiency: the area law, total conservation and screens are explicit inputs.

```lean
theorem record_einstein_from_area
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (R : GravitationalResponseRecord U)
    (screens : MetricScreenFamily U (recordMetric R)) (eta : ℝ) (heta : eta ≠ 0)
    (hd : ∀ x ∈ U, ∀ j, tensorFieldDivergence (metricInverse (recordMetric R))
      (leviCivitaField (recordMetric R) (metricInverse (recordMetric R))) (recordSource R) x j=0)
    (harea : ∀ x (hx : x∈U) d (hv : d≠0) (hn : tensorQuad (recordMetric R x) d=0),
      Tendsto (fun t => microscopicAreaError (recordPreparation R x d) eta
        (inducedArea (recordMetric R) (screens x hx d hv hn).curve
          (screens x hx d hv hn).screen.vectors) t/t^2) (𝓝[<] 0) (𝓝 0)) :
    ∃ cosmological : ℝ, ∀ x∈U,
      geometricEinsteinTensor (recordMetric R) (metricInverse (recordMetric R))
        (leviCivitaField (recordMetric R) (metricInverse (recordMetric R))) x +
        cosmological • recordMetric R x = (2*Real.pi/eta) • recordSource R x := …
```

### `TGLExt.JointCoherentGravitation` · v350 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/JointCoherentGravitation.lean)

**def** `ChatgptAudit.JointGravitation.jointMatter`

```lean
def jointMatter (C : UnitaryLabelData ι) (g : TensorField4) (w : ι → CovectorField4) :
    TensorField4 :=
  finiteCoherentStressField g (metricInverse g) w C.weight C.axisA C.axisB C.initialU C.initialV
```

**def** `ChatgptAudit.JointGravitation.jointPreparation`

```lean
def jointPreparation (C : UnitaryLabelData ι) (w : ι → CovectorField4)
    (x direction : Coordinate4) : DiagonalStateCurve (jointBase C) :=
  jointCovectorCurve C (fun j => w j x) direction
```

**theorem** `ChatgptAudit.JointGravitation.joint_matter_smooth` (proof elided · prova elidida)

```lean
theorem joint_matter_smooth (U : Set Coordinate4) (C : UnitaryLabelData ι)
    (g : TensorField4) (w : ι → CovectorField4)
    (hg : SmoothMatrixOn U g) (hLor : ∀ x ∈ U, LorentzByCongruence (g x))
    (hw : ∀ j, SmoothVectorOn U (w j)) : SmoothMatrixOn U (jointMatter C g w) := …
```

**theorem** `ChatgptAudit.JointGravitation.joint_matter_differentiable` (proof elided · prova elidida)

```lean
theorem joint_matter_differentiable (U : Set Coordinate4) (C : UnitaryLabelData ι)
    (g : TensorField4) (w : ι → CovectorField4)
    (hg : SmoothMatrixOn U g) (hLor : ∀ x ∈ U, LorentzByCongruence (g x))
    (hw : ∀ j, SmoothVectorOn U (w j)) :
    ∀ i j, DifferentiableOn ℝ (fun x => jointMatter C g w x i j) U := …
```

**theorem** `ChatgptAudit.JointGravitation.joint_matter_symmetric` (proof elided · prova elidida)

```lean
theorem joint_matter_symmetric (C : UnitaryLabelData ι)
    (g : TensorField4) (w : ι → CovectorField4) (x : Coordinate4)
    (hg : (g x)ᵀ = g x) : (jointMatter C g w x)ᵀ = jointMatter C g w x := …
```

**theorem** `ChatgptAudit.JointGravitation.joint_response_matches_matter` (proof elided · prova elidida)

```lean
theorem joint_response_matches_matter (C : UnitaryLabelData ι)
    (g : TensorField4) (w : ι → CovectorField4) (x direction : Coordinate4)
    (hn : tensorQuad (g x) direction = 0) :
    jointResponse C (fun j => covectorRead (w j x) direction) =
      -Real.pi * tensorQuad (jointMatter C g w x) direction := …
```

**theorem** `ChatgptAudit.JointGravitation.joint_heat_matching` (proof elided · prova elidida)

```lean
theorem joint_heat_matching
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x direction : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x direction)
    (C : UnitaryLabelData ι) (w : ι → CovectorField4) (rate : ℝ)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ i j, DifferentiableOn ℝ (fun y => jointMatter C g w y i j) U)
    (hn : tensorQuad (g x) direction = 0) :
    Tendsto (fun t => microscopicHeatError (jointPreparation C w x direction) rate
      (constructedHeat P (jointMatter C g w) rate hU hg hT) t / t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.JointGravitation.joint_area_error_limit` (proof elided · prova elidida)

```lean
theorem joint_area_error_limit
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x direction : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x direction)
    (C : UnitaryLabelData ι) (w : ι → CovectorField4) (eta : ℝ)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (ht : ∀ i j k, Gamma x i k j = Gamma x j k i) :
    Tendsto (fun t => microscopicAreaError (jointPreparation C w x direction) eta
      (inducedArea g P.curve P.screen.vectors) t / t^2) (𝓝[<] 0)
      (𝓝 (jointResponse C (fun j => covectorRead (w j x) direction) +
        eta * tensorQuad (coordinateRicci Gamma x) direction / 2)) := …
```

**theorem** `ChatgptAudit.JointGravitation.joint_area_matching_iff_ricci` (proof elided · prova elidida)

```lean
theorem joint_area_matching_iff_ricci
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x direction : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x direction)
    (C : UnitaryLabelData ι) (w : ι → CovectorField4) (eta : ℝ)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (ht : ∀ i j k, Gamma x i k j = Gamma x j k i)
    (hn : tensorQuad (g x) direction = 0) :
    Tendsto (fun t => microscopicAreaError (jointPreparation C w x direction) eta
      (inducedArea g P.curve P.screen.vectors) t / t^2) (𝓝[<] 0) (𝓝 0) ↔
      eta * tensorQuad (coordinateRicci Gamma x) direction =
        2*Real.pi * tensorQuad (jointMatter C g w x) direction := …
```

**theorem** `ChatgptAudit.JointGravitation.joint_area_implies_clausius` (proof elided · prova elidida)

```lean
theorem joint_area_implies_clausius
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x direction : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x direction)
    (C : UnitaryLabelData ι) (w : ι → CovectorField4) (rate eta : ℝ)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ i j, DifferentiableOn ℝ (fun y => jointMatter C g w y i j) U)
    (hn : tensorQuad (g x) direction = 0)
    (harea : Tendsto (fun t => microscopicAreaError (jointPreparation C w x direction) eta
      (inducedArea g P.curve P.screen.vectors) t / t^2) (𝓝[<] 0) (𝓝 0)) :
    Tendsto (fun t => horizonBalancePrimitive rate eta (inducedArea g P.curve P.screen.vectors)
      (constructedHeat P (jointMatter C g w) rate hU hg hT) t / t^2) (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.JointGravitation.joint_matter_conserved_of_sectors` (proof elided · prova elidida)

```lean
theorem joint_matter_conserved_of_sectors
    (U : Set Coordinate4) (hU : IsOpen U) (C : UnitaryLabelData ι)
    (g : TensorField4) (w : ι → CovectorField4)
    (hg : SmoothMatrixOn U g) (hLor : ∀ x ∈ U, LorentzByCongruence (g x))
    (hw : ∀ j, SmoothVectorOn U (w j))
    (hsector : ∀ q, ∀ x ∈ U, ∀ j, tensorFieldDivergence (metricInverse g)
      (leviCivitaField g (metricInverse g))
      (covectorStressField g (metricInverse g) (w q)
        (coherentCoupling (C.axisA q) (C.axisB q) (C.initialU q) (C.initialV q))) x j = 0) :
    ∀ x ∈ U, ∀ j, tensorFieldDivergence (metricInverse g)
      (leviCivitaField g (metricInverse g)) (jointMatter C g w) x j = 0 := …
```

**theorem** `ChatgptAudit.JointGravitation.joint_matter_conserved_of_closed_wave` (proof elided · prova elidida)

```lean
theorem joint_matter_conserved_of_closed_wave
    (U : Set Coordinate4) (hU : IsOpen U) (C : UnitaryLabelData ι)
    (g : TensorField4) (w : ι → CovectorField4)
    (hg : SmoothMatrixOn U g) (hLor : ∀ x ∈ U, LorentzByCongruence (g x))
    (hw : ∀ j, SmoothVectorOn U (w j))
    (hclosed : ∀ j, ClosedCovectorOn U (w j))
    (hwave : ∀ j, CovectorWaveOn U (metricInverse g) (leviCivitaField g (metricInverse g)) (w j)) :
    ∀ x ∈ U, ∀ j, tensorFieldDivergence (metricInverse g)
      (leviCivitaField g (metricInverse g)) (jointMatter C g w) x j = 0 := …
```

**theorem** `ChatgptAudit.JointGravitation.joint_einstein_from_area` (proof elided · prova elidida)

```lean
theorem joint_einstein_from_area
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (C : UnitaryLabelData ι) (g : TensorField4) (w : ι → CovectorField4)
    (hg : SmoothMatrixOn U g) (hLor : ∀ x ∈ U, LorentzByCongruence (g x))
    (hw : ∀ j, SmoothVectorOn U (w j))
    (screens : MetricScreenFamily U g) (eta : ℝ) (heta : eta ≠ 0)
    (hd : ∀ x ∈ U, ∀ j, tensorFieldDivergence (metricInverse g)
      (leviCivitaField g (metricInverse g)) (jointMatter C g w) x j = 0)
    (harea : ∀ x (hx : x ∈ U) direction (hv : direction ≠ 0)
      (hn : tensorQuad (g x) direction = 0),
      Tendsto (fun t => microscopicAreaError (jointPreparation C w x direction) eta
        (inducedArea g (screens x hx direction hv hn).curve
          (screens x hx direction hv hn).screen.vectors) t / t^2) (𝓝[<] 0) (𝓝 0)) :
    ∃ cosmological : ℝ, ∀ x ∈ U,
      geometricEinsteinTensor g (metricInverse g) (leviCivitaField g (metricInverse g)) x +
        cosmological • g x = (2*Real.pi/eta) • jointMatter C g w x := …
```

**theorem** `ChatgptAudit.JointGravitation.joint_einstein_from_area_and_closed_wave` (proof elided · prova elidida)

```lean
theorem joint_einstein_from_area_and_closed_wave
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (C : UnitaryLabelData ι) (g : TensorField4) (w : ι → CovectorField4)
    (hg : SmoothMatrixOn U g) (hLor : ∀ x ∈ U, LorentzByCongruence (g x))
    (hw : ∀ j, SmoothVectorOn U (w j))
    (hclosed : ∀ j, ClosedCovectorOn U (w j))
    (hwave : ∀ j, CovectorWaveOn U (metricInverse g) (leviCivitaField g (metricInverse g)) (w j))
    (screens : MetricScreenFamily U g) (eta : ℝ) (heta : eta ≠ 0)
    (harea : ∀ x (hx : x ∈ U) direction (hv : direction ≠ 0)
      (hn : tensorQuad (g x) direction = 0),
      Tendsto (fun t => microscopicAreaError (jointPreparation C w x direction) eta
        (inducedArea g (screens x hx direction hv hn).curve
          (screens x hx direction hv hn).screen.vectors) t / t^2) (𝓝[<] 0) (𝓝 0)) :
    ∃ cosmological : ℝ, ∀ x ∈ U,
      geometricEinsteinTensor g (metricInverse g) (leviCivitaField g (metricInverse g)) x +
        cosmological • g x = (2*Real.pi/eta) • jointMatter C g w x := …
```

