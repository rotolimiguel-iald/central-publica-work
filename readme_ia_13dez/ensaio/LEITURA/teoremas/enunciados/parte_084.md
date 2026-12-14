<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 84 of 138 · parte 84 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_083.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_085.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.F1Fecho394.SymmetricClosureR1` · v393 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/SymmetricClosureR1.lean)

> Adjoint and closure identities for densely defined symmetric operators.
> The final criterion proves essential self-adjointness from actual deficiency
> spaces, rather than assuming a self-adjoint extension.

**theorem** `F1Fecho.DeficiencyCriterion.submodule_adjoint_closure` (proof elided · prova elidida)

```lean
theorem submodule_adjoint_closure (L : Submodule ℂ (H × H)) :
    L.topologicalClosure.adjoint = L.adjoint := …
```

**theorem** `F1Fecho.DeficiencyCriterion.adjoint_closure` (proof elided · prova elidida)

```lean
theorem adjoint_closure (A : H →ₗ.[ℂ] H) (hd : Dense (A.domain : Set H))
    (hc : A.IsClosable) : A.closure.adjoint=A.adjoint := …
```

**theorem** `F1Fecho.DeficiencyCriterion.symmetric_closable` (proof elided · prova elidida)

```lean
theorem symmetric_closable (A : H →ₗ.[ℂ] H) (hd : Dense (A.domain : Set H))
    (hs : A.IsFormalAdjoint A) : A.IsClosable := …
```

**theorem** `F1Fecho.DeficiencyCriterion.closure_le_adjoint` (proof elided · prova elidida)

```lean
theorem closure_le_adjoint (A : H →ₗ.[ℂ] H) (hd : Dense (A.domain : Set H))
    (hs : A.IsFormalAdjoint A) : A.closure ≤ A.adjoint := …
```

**theorem** `F1Fecho.DeficiencyCriterion.closure_formal_selfadjoint` (proof elided · prova elidida)

```lean
theorem closure_formal_selfadjoint (A : H →ₗ.[ℂ] H) (hd : Dense (A.domain : Set H))
    (hs : A.IsFormalAdjoint A) : A.closure.IsFormalAdjoint A.closure := …
```

**theorem** `F1Fecho.DeficiencyCriterion.essentialSelfAdjoint_of_no_deficiency` (proof elided · prova elidida)

```lean
theorem essentialSelfAdjoint_of_no_deficiency (A : H →ₗ.[ℂ] H)
    (hd : Dense (A.domain : Set H)) (hs : A.IsFormalAdjoint A)
    (hplus : ∀ x : H, (x,Complex.I • x) ∈ A.adjoint.graph → x=0)
    (hminus : ∀ x : H, (x,-Complex.I • x) ∈ A.adjoint.graph → x=0) :
    IsSelfAdjoint A.closure := …
```

### `TGLExt.F1Fecho394.TensorContractionPropertiesR3` · v393 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/TensorContractionPropertiesR3.lean)

**theorem** `F1Fecho.TensorContraction.inner_contraction` (proof elided · prova elidida)

```lean
theorem inner_contraction (J : E ≃ₗᵢ⋆[ℂ] E)
    (z : Completion (E ⊗[ℂ] G)) (x : E) (y : G) :
    inner ℂ (y : Completion G) (contraction J z x) =
      inner ℂ ((J x ⊗ₜ[ℂ] y : E ⊗[ℂ] G) : Completion (E ⊗[ℂ] G)) z := …
```

**theorem** `F1Fecho.TensorContraction.contraction_eq_zero` (proof elided · prova elidida)

```lean
theorem contraction_eq_zero (J : E ≃ₗᵢ⋆[ℂ] E) (z : Completion (E ⊗[ℂ] G))
    (hzero : contraction J z = 0) : z = 0 := …
```

**theorem** `F1Fecho.TensorContraction.contraction_injective` (proof elided · prova elidida)

```lean
theorem contraction_injective (J : E ≃ₗᵢ⋆[ℂ] E) : Function.Injective (contraction (G := G) J) := …
```

**def** `F1Fecho.TensorContraction.conjugate`

```lean
def conjugate (J : E ≃ₗᵢ⋆[ℂ] E) (u : E ≃ₗᵢ[ℂ] E) : E ≃ₗᵢ[ℂ] E :=
  (J.trans u).trans J.symm
```

**theorem** `F1Fecho.TensorContraction.J_conjugate` (proof elided · prova elidida)

```lean
@[simp] theorem J_conjugate (J : E ≃ₗᵢ⋆[ℂ] E) (u : E ≃ₗᵢ[ℂ] E) (x : E) :
    J (conjugate J u x) = u (J x) := …
```

**def** `F1Fecho.TensorContraction.tensorAction`

```lean
def tensorAction (u : E ≃ₗᵢ[ℂ] E) (v : G ≃ₗᵢ[ℂ] G) :
    Completion (E ⊗[ℂ] G) ≃ₗᵢ[ℂ] Completion (E ⊗[ℂ] G) :=
  completionEquiv (TensorProduct.congrIsometry u v)
```

**theorem** `F1Fecho.TensorContraction.contraction_covariance` (proof elided · prova elidida)

```lean
theorem contraction_covariance (J : E ≃ₗᵢ⋆[ℂ] E)
    (u : E ≃ₗᵢ[ℂ] E) (v : G ≃ₗᵢ[ℂ] G)
    (z : Completion (E ⊗[ℂ] G)) (x : E) :
    contraction J (tensorAction u v z) (conjugate J u x) =
      completionEquiv v (contraction J z x) := …
```

**theorem** `F1Fecho.TensorContraction.contraction_intertwines` (proof elided · prova elidida)

```lean
theorem contraction_intertwines (J : E ≃ₗᵢ⋆[ℂ] E)
    (u : E ≃ₗᵢ[ℂ] E) (v : G ≃ₗᵢ[ℂ] G)
    (z : Completion (E ⊗[ℂ] G)) (hz : tensorAction u v z = z) (x : E) :
    contraction J z (conjugate J u x) = completionEquiv v (contraction J z x) := …
```

**def** `F1Fecho.TensorContraction.reduced`

```lean
def reduced (J : E ≃ₗᵢ⋆[ℂ] E) (z : Completion (E ⊗[ℂ] G)) : E →L[ℂ] E :=
  (contraction J z).adjoint.comp (contraction J z)
```

**theorem** `F1Fecho.TensorContraction.reduced_compact` (proof elided · prova elidida)

```lean
theorem reduced_compact (J : E ≃ₗᵢ⋆[ℂ] E) (z : Completion (E ⊗[ℂ] G)) :
    IsCompactOperator (reduced J z) := …
```

**theorem** `F1Fecho.TensorContraction.reduced_symmetric` (proof elided · prova elidida)

```lean
theorem reduced_symmetric (J : E ≃ₗᵢ⋆[ℂ] E) (z : Completion (E ⊗[ℂ] G)) :
    (reduced J z).IsSymmetric := …
```

**theorem** `F1Fecho.TensorContraction.reduced_commutes` (proof elided · prova elidida)

```lean
theorem reduced_commutes (J : E ≃ₗᵢ⋆[ℂ] E)
    (u : E ≃ₗᵢ[ℂ] E) (v : G ≃ₗᵢ[ℂ] G)
    (z : Completion (E ⊗[ℂ] G)) (hz : tensorAction u v z = z) :
    Commute (reduced J z) (conjugate J u).toContinuousLinearEquiv.toContinuousLinearMap := …
```

**theorem** `F1Fecho.TensorContraction.eq_zero_of_reduced_eq_zero` (proof elided · prova elidida)

```lean
theorem eq_zero_of_reduced_eq_zero (J : E ≃ₗᵢ⋆[ℂ] E)
    (z : Completion (E ⊗[ℂ] G)) (hz : reduced J z = 0) : z = 0 := …
```

### `TGLExt.F1Fecho394.TensorContractionR5` · v393 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/TensorContractionR5.lean)

> A tensor defines a compact operator after conjugating its first slot.
> The tensor is completed, while the second factor need not be complete.

**def** `F1Fecho.TensorContraction.evalJ`

```lean
def evalJ (J : E ≃ₗᵢ⋆[ℂ] E) (a : E) : E →ₗ[ℂ] ℂ where
  toFun x := inner ℂ (J x) a
  map_add' x y := by simp [inner_add_left]
  map_smul' c x := by simp [J.map_smulₛₗ,inner_smul_left]
```

**def** `F1Fecho.TensorContraction.raw`

```lean
def raw (J : E ≃ₗᵢ⋆[ℂ] E) : E ⊗[ℂ] G →ₗ[ℂ] E →ₗ[ℂ] G :=
  TensorProduct.lift
  { toFun := fun a =>
      { toFun := fun b => (evalJ J a).smulRight b
        map_add' := by intro x y; ext z; simp
        map_smul' := by intro c x; ext z; simp [smul_smul,mul_comm] }
    map_add' := by intro x y; ext b z; simp [evalJ, inner_add_right, add_smul]
    map_smul' := by intro c x; ext b z; simp [evalJ, inner_smul_right, mul_smul] }
```

**theorem** `F1Fecho.TensorContraction.raw_tmul` (proof elided · prova elidida)

```lean
@[simp] theorem raw_tmul (J : E ≃ₗᵢ⋆[ℂ] E) (a : E) (b : G) (x : E) :
    raw J (a ⊗ₜ[ℂ] b) x = inner ℂ (J x) a • b := …
```

**theorem** `F1Fecho.TensorContraction.norm_raw_le` (proof elided · prova elidida)

```lean
theorem norm_raw_le (J : E ≃ₗᵢ⋆[ℂ] E) (z : E ⊗[ℂ] G) (x : E) :
    ‖raw J z x‖ ≤ ‖z‖ * ‖x‖ := …
```

**def** `F1Fecho.TensorContraction.algebraic`

```lean
def algebraic (J : E ≃ₗᵢ⋆[ℂ] E) (z : E ⊗[ℂ] G) : E →L[ℂ] G :=
  (raw J z).mkContinuous ‖z‖ (norm_raw_le J z)
```

**theorem** `F1Fecho.TensorContraction.algebraic_apply` (proof elided · prova elidida)

```lean
@[simp] theorem algebraic_apply (J : E ≃ₗᵢ⋆[ℂ] E) (z : E ⊗[ℂ] G) (x : E) :
    algebraic J z x = raw J z x := …
```

**def** `F1Fecho.TensorContraction.algebraicLinear`

```lean
def algebraicLinear (J : E ≃ₗᵢ⋆[ℂ] E) : E ⊗[ℂ] G →L[ℂ] (E →L[ℂ] G) :=
  ({ toFun := algebraic J
     map_add' := by intro x y; ext a; simp
     map_smul' := by intro c x; ext a; simp } : E ⊗[ℂ] G →ₗ[ℂ] (E →L[ℂ] G)).mkContinuous 1
     (by intro z; simpa using (algebraic J z).opNorm_le_bound (norm_nonneg z) (norm_raw_le J z))
```

**def** `F1Fecho.TensorContraction.algebraicCompleted`

```lean
def algebraicCompleted (J : E ≃ₗᵢ⋆[ℂ] E) : E ⊗[ℂ] G →L[ℂ] (E →L[ℂ] Completion G) :=
  (ContinuousLinearMap.compL ℂ E G (Completion G) Completion.toComplL).comp
    (algebraicLinear J)
```

**def** `F1Fecho.TensorContraction.contraction`

```lean
def contraction (J : E ≃ₗᵢ⋆[ℂ] E) : Completion (E ⊗[ℂ] G) →L[ℂ] (E →L[ℂ] Completion G) :=
  (algebraicCompleted J).extend Completion.toComplL
```

**theorem** `F1Fecho.TensorContraction.contraction_coe` (proof elided · prova elidida)

```lean
@[simp] theorem contraction_coe (J : E ≃ₗᵢ⋆[ℂ] E) (z : E ⊗[ℂ] G) :
    contraction J (z : Completion (E ⊗[ℂ] G)) = algebraicCompleted J z := …
```

**theorem** `F1Fecho.TensorContraction.contraction_tmul` (proof elided · prova elidida)

```lean
@[simp] theorem contraction_tmul (J : E ≃ₗᵢ⋆[ℂ] E) (a : E) (b : G) (x : E) :
    contraction J ((a ⊗ₜ[ℂ] b : E ⊗[ℂ] G) : Completion (E ⊗[ℂ] G)) x =
      inner ℂ (J x) a • (b : Completion G) := …
```

**theorem** `F1Fecho.TensorContraction.contraction_compact` (proof elided · prova elidida)

```lean
theorem contraction_compact (J : E ≃ₗᵢ⋆[ℂ] E) (z : Completion (E ⊗[ℂ] G)) :
    IsCompactOperator (contraction J z) := …
```

### `TGLExt.F1Fecho394.TensorL2EquivalenceR3` · v393 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/TensorL2EquivalenceR3.lean)

> A constructed unitary from the completed scalar L2 tensor product to vector L2.
> The scalar/vector product is first proved Gram preserving. Surjectivity follows
> from the actual density of simple functions, not from an assumed tensor model.

**abbrev** `F1Fecho.TensorL2.Scalar`

```lean
abbrev Scalar := Lp ℂ 2 μ
```

**abbrev** `F1Fecho.TensorL2.Vector`

```lean
abbrev Vector := Lp E 2 μ
```

**abbrev** `F1Fecho.TensorL2.Completed`

```lean
abbrev Completed := Completion (Scalar μ ⊗[ℂ] E)
```

**def** `F1Fecho.TensorL2.pure`

```lean
def pure (p : Scalar μ × E) : Completed (E:=E) μ := (p.1 ⊗ₜ[ℂ] p.2 : Scalar μ ⊗[ℂ] E)
```

**def** `F1Fecho.TensorL2.pointwise`

```lean
def pointwise (p : Scalar μ × E) : Vector (E:=E) μ :=
  (ContinuousLinearMap.toSpanSingleton ℂ p.2).compLp p.1
```

**lemma** `F1Fecho.TensorL2.pointwise_ae` (proof elided · prova elidida)

```lean
lemma pointwise_ae (p : Scalar μ × E) : pointwise μ p =ᵐ[μ] fun x => p.1 x • p.2 := …
```

**theorem** `F1Fecho.TensorL2.gram` (proof elided · prova elidida)

```lean
theorem gram : GramExtension.GramEqual (𝕜:=ℂ) (pure (E:=E) μ) (pointwise μ) := …
```

**theorem** `F1Fecho.TensorL2.pure_total` (proof elided · prova elidida)

```lean
theorem pure_total : GramExtension.Total (𝕜:=ℂ) (pure (E:=E) μ) := …
```

**lemma** `F1Fecho.TensorL2.pointwise_indicator` (proof elided · prova elidida)

```lean
lemma pointwise_indicator (c : E) {s : Set X} (hs : MeasurableSet s) (hμs : μ s≠∞) :
    pointwise μ (indicatorConstLp 2 hs hμs (1:ℂ),c)=indicatorConstLp 2 hs hμs c := …
```

**theorem** `F1Fecho.TensorL2.pointwise_total` (proof elided · prova elidida)

```lean
theorem pointwise_total : GramExtension.Total (𝕜:=ℂ) (pointwise (E:=E) μ) := …
```

**def** `F1Fecho.TensorL2.unitary`

```lean
def unitary : Completed (E:=E) μ ≃ₗᵢ[ℂ] Vector (E:=E) μ :=
  GramExtension.equivalence (pure μ) (pointwise μ) (gram μ) (pure_total μ) (pointwise_total μ)
```

**theorem** `F1Fecho.TensorL2.unitary_pure` (proof elided · prova elidida)

```lean
theorem unitary_pure (f : Scalar μ) (e : E) : unitary μ (pure μ (f,e))=pointwise μ (f,e) := …
```

### `TGLExt.F1Fecho394.TensorL2ProductR3` · v393 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/TensorL2ProductR3.lean)

> Two vector-valued L2 factors represented on the product measure, on the
> same completed Hilbert tensor product. No spectral or modular statement is
> asserted here.

**theorem** `F1Fecho.TensorL2Product.tensor_separable` (proof elided · prova elidida)

```lean
theorem tensor_separable [SeparableSpace E] [SeparableSpace F] : SeparableSpace (CT E F) := …
```

**def** `F1Fecho.TensorL2Product.innerUnitary`

```lean
def innerUnitary : CT E (Lp F 2 ν)≃ₗᵢ[ℂ]Lp (CT E F) 2 ν :=
  (comm (E:=E) (F:=Lp F 2 ν)).trans
    ((VectorTensorL2.unitary ν).trans (L2UnitaryMap.unitary ν comm))
```

**theorem** `F1Fecho.TensorL2Product.innerUnitary_ae` (proof elided · prova elidida)

```lean
theorem innerUnitary_ae (x:E) (g:Lp F 2 ν) :
    innerUnitary ν (CompletedTensor.pure (x,g)) =ᵐ[ν] fun y=>CompletedTensor.pure (x,g y) := …
```

**def** `F1Fecho.TensorL2Product.nestedUnitary`

> The intermediate nested representation requires no separability or S-finiteness.

```lean
def nestedUnitary : CT (Lp E 2 μ) (Lp F 2 ν)≃ₗᵢ[ℂ]Lp (Lp (CT E F) 2 ν) 2 μ :=
  (VectorTensorL2.unitary μ).trans (L2UnitaryMap.unitary μ (innerUnitary ν))
```

**theorem** `F1Fecho.TensorL2Product.nestedUnitary_ae` (proof elided · prova elidida)

```lean
theorem nestedUnitary_ae (f:Lp E 2 μ) (g:Lp F 2 ν) :
    ∀ᵐ x ∂μ, nestedUnitary μ ν (CompletedTensor.pure (f,g)) x =ᵐ[ν] fun y=>CompletedTensor.pure (f x,g y) := …
```

**def** `F1Fecho.TensorL2Product.unitary`

> The order is ν.prod μ, matching the existing Fubini convention.

```lean
def unitary : CT (Lp E 2 μ) (Lp F 2 ν)≃ₗᵢ[ℂ]Lp (CT E F) 2 (ν.prod μ) := by
  letI : SeparableSpace (CT E F) := tensor_separable
  letI : InnerProductSpace ℝ (CT E F) := InnerProductSpace.complexToReal
  exact (nestedUnitary μ ν).trans (F1Rede.fubiniL2Equiv (𝕜:=ℂ)).symm
```

**theorem** `F1Fecho.TensorL2Product.unitary_sections` (proof elided · prova elidida)

```lean
theorem unitary_sections (f:Lp E 2 μ) (g:Lp F 2 ν) :
    ∀ᵐ x ∂μ, (fun y=>unitary μ ν (CompletedTensor.pure (f,g)) (y,x)) =ᵐ[ν]
      fun y=>CompletedTensor.pure (f x,g y) := …
```

**theorem** `F1Fecho.TensorL2Product.unitary_ae` (proof elided · prova elidida)

```lean
theorem unitary_ae (f:Lp E 2 μ) (g:Lp F 2 ν) :
    unitary μ ν (CompletedTensor.pure (f,g)) =ᵐ[ν.prod μ]
      fun p=>CompletedTensor.pure (f p.2,g p.1) := …
```

### `TGLExt.F1Fecho394.TensorNoFixedR2` · v393 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/TensorNoFixedR2.lean)

> A unitary representation without common projective eigenvectors has no
> invariant vector in its tensor product with any unitary family.

**theorem** `F1Fecho.TensorNoFixed.conjugate_no_eigen` (proof elided · prova elidida)

```lean
theorem conjugate_no_eigen (J : E ≃ₗᵢ⋆[ℂ] E) (u : ℝ → E ≃ₗᵢ[ℂ] E)
    (hno : ∀ x : E, (∀ s : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧ u s x = c • x) → x = 0)
    (x : E) (hx : ∀ s : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧ conjugate J (u s) x = c • x) : x = 0 := …
```

**theorem** `F1Fecho.TensorNoFixed.tensor_fixed_eq_zero` (proof elided · prova elidida)

```lean
theorem tensor_fixed_eq_zero (J : E ≃ₗᵢ⋆[ℂ] E) (u : ℝ → E ≃ₗᵢ[ℂ] E)
    (h0 : u 0 = LinearIsometryEquiv.refl ℂ E)
    (hadd : ∀ s t, u (s+t) = (u t).trans (u s))
    (hno : ∀ x : E, (∀ s : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧ u s x = c • x) → x = 0)
    (v : ℝ → G ≃ₗᵢ[ℂ] G) (z : Completion (E ⊗[ℂ] G))
    (hz : ∀ s, tensorAction (u s) (v s) z = z) : z = 0 := …
```

### `TGLExt.F1Fecho394.TensorResolventScalarsR4` · v393 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/TensorResolventScalarsR4.lean)

> Scalar identity for the actual second-quantized resolvent; no false
> second-quantized square-sum normalization is used.

**def** `F1Fecho.TensorCoordinates.realProduct`

```lean
def realProduct (w:ℝ→ℝ) : (n:ℕ)→(data n).Index→ℝ
  | 0 => w
  | n+1 => fun p=>w p.2*realProduct w n p.1
```

**lemma** `F1Fecho.TensorCoordinates.realProduct_pos` (proof elided · prova elidida)

```lean
lemma realProduct_pos (w:ℝ→ℝ) (hw:∀x,0<w x) (n:ℕ) (p:(data n).Index) :
    0<realProduct w n p := …
```

**lemma** `F1Fecho.TensorCoordinates.productWeight_ofReal` (proof elided · prova elidida)

```lean
lemma productWeight_ofReal (w:ℝ→ℝ) (n:ℕ) (p:(data n).Index) :
    productWeight (fun x=>(w x:ℂ)) n p=(realProduct w n p:ℂ) := …
```

**lemma** `F1Fecho.TensorCoordinates.product_ratio` (proof elided · prova elidida)

```lean
lemma product_ratio (c:ℝ) (n:ℕ) (p:(data n).Index) :
    realProduct (spectralWeightB c) n p=Real.exp (-c*rapiditySum n p)*
      realProduct (spectralWeightA c) n p := …
```

**def** `F1Fecho.TensorCoordinates.sumEnergy`

```lean
def sumEnergy (c:ℝ) (n:ℕ) (p:(data n).Index) : ℝ := -2*c*rapiditySum n p
```

**lemma** `F1Fecho.TensorCoordinates.sumEnergy_measurable` (proof elided · prova elidida)

```lean
lemma sumEnergy_measurable (c:ℝ) (n:ℕ) : Measurable (sumEnergy c n) := …
```

**def** `F1Fecho.TensorCoordinates.tensorR`

```lean
def tensorR (c:ℝ) (n:ℕ) : Space n→L[ℂ]Space n :=
  ScalarL2Spectral.R (data n).measure (sumEnergy c n) (sumEnergy_measurable c n)
```

**lemma** `F1Fecho.TensorCoordinates.tensorR_ae` (proof elided · prova elidida)

```lean
lemma tensorR_ae (c:ℝ) (n:ℕ) (x:Space n) :
    tensorR c n x=ᵐ[(data n).measure] fun p=>(Real.sigmoid (-sumEnergy c n p):ℂ)•x p := …
```

**lemma** `F1Fecho.TensorCoordinates.scalar_resolvent_identity` (proof elided · prova elidida)

```lean
lemma scalar_resolvent_identity (c:ℝ) (n:ℕ) (p:(data n).Index) :
    (productWeight (weightA c) n p*productWeight (weightA c) n p+
      productWeight (weightB c) n p*productWeight (weightB c) n p)*
      (Real.sigmoid (-sumEnergy c n p):ℂ)=
      productWeight (weightA c) n p*productWeight (weightA c) n p := …
```

**lemma** `F1Fecho.TensorCoordinates.scalar_coefficient_nonzero` (proof elided · prova elidida)

```lean
lemma scalar_coefficient_nonzero (c:ℝ) (n:ℕ) (p:(data n).Index) :
    productWeight (weightA c) n p*productWeight (weightA c) n p+
      productWeight (weightB c) n p*productWeight (weightB c) n p≠0 := …
```

### `TGLExt.F1Fecho394.UnitaryCoefficientsUniformR2` · v393 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/UnitaryCoefficientsUniformR2.lean)

**theorem** `F1Fecho.UnitaryCoefficientsUniform.left` (proof elided · prova elidida)

```lean
theorem left (U : X→H≃ₗᵢ[ℂ]H) (v : H) (u : ℕ→H) (x : H)
    (hu : Tendsto u atTop (𝓝 x)) :
    TendstoUniformlyOn (fun n t => inner ℂ (u n) (U t v))
      (fun t => inner ℂ x (U t v)) atTop univ := …
```

**theorem** `F1Fecho.UnitaryCoefficientsUniform.right` (proof elided · prova elidida)

```lean
theorem right (U : X→H≃ₗᵢ[ℂ]H) (v : H) (u : ℕ→H) (x : H)
    (hu : Tendsto u atTop (𝓝 x)) :
    TendstoUniformlyOn (fun n t => inner ℂ v (U t (u n)))
      (fun t => inner ℂ v (U t x)) atTop univ := …
```

### `TGLExt.F1Fecho394.UnitaryNoFiniteInvariantR1` · v393 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/UnitaryNoFiniteInvariantR1.lean)

> A genuine unitary representation supplies the adjoint, commutation and
> norm hypotheses of the finite-invariant obstruction. No continuity premise
> is needed for this intermediate theorem.

**theorem** `F1Fecho.UnitaryNoFiniteInvariant.inverse_eq` (proof elided · prova elidida)

```lean
theorem inverse_eq (u : ℝ → H ≃ₗᵢ[ℂ] H)
    (h0 : u 0 = LinearIsometryEquiv.refl ℂ H)
    (hadd : ∀ s t, u (s+t) = (u t).trans (u s)) (s : ℝ) :
    (u s).symm = u (-s) := …
```

**theorem** `F1Fecho.UnitaryNoFiniteInvariant.operators_commute` (proof elided · prova elidida)

```lean
theorem operators_commute (u : ℝ → H ≃ₗᵢ[ℂ] H)
    (hadd : ∀ s t, u (s+t) = (u t).trans (u s)) (s t : ℝ) :
    Commute (u s : H →L[ℂ] H) (u t : H →L[ℂ] H) := …
```

**theorem** `F1Fecho.UnitaryNoFiniteInvariant.compact_symmetric_commutant_eq_zero` (proof elided · prova elidida)

```lean
theorem compact_symmetric_commutant_eq_zero (u : ℝ → H ≃ₗᵢ[ℂ] H)
    (h0 : u 0 = LinearIsometryEquiv.refl ℂ H)
    (hadd : ∀ s t, u (s+t) = (u t).trans (u s))
    (hno : ∀ x : H, (∀ s : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧ u s x = c • x) → x = 0)
    (B : H →L[ℂ] H) (hB : IsCompactOperator B) (hs : B.IsSymmetric)
    (hBA : ∀ s, Commute B (u s : H →L[ℂ] H)) : B = 0 := …
```

### `TGLExt.F1Fecho394.VectorSquare` · v393 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/VectorSquare.lean)

**theorem** `F1Rede.Wedge.T_apply_ae` (proof elided · prova elidida)

```lean
theorem T_apply_ae (c : ℝ) (f : (T (H := H) c).domain) :
    T c f =ᵐ[volume] fun x => (Real.exp (-c*x) : ℂ) • (f : VH H) x := …
```

**theorem** `F1Rede.Wedge.T_domain` (proof elided · prova elidida)

```lean
theorem T_domain (c : ℝ) (f : VH H) : f ∈ (T c).domain ↔
    MemLp (fun x => (Real.exp (-c*x) : ℂ) • f x) 2 (volume : Measure ℝ) := …
```

**theorem** `F1Rede.Wedge.half_norm_le` (proof elided · prova elidida)

```lean
theorem half_norm_le (c x : ℝ) (z : H) : ‖(Real.exp (-c*x) : ℂ) • z‖ ≤
    ‖z‖ + ‖(Real.exp (-(2*c)*x) : ℂ) • z‖ := …
```

**theorem** `F1Rede.Wedge.T_double_domain_le` (proof elided · prova elidida)

```lean
theorem T_double_domain_le (c : ℝ) : (T (H := H) (2*c)).domain ≤ (T c).domain := …
```

**theorem** `F1Rede.Wedge.T_double_graph_iff` (proof elided · prova elidida)

```lean
theorem T_double_graph_iff (c : ℝ) (f g : VH H) : (f,g) ∈ (T (2*c)).graph ↔
    ∃ h : VH H, (f,h) ∈ (T c).graph ∧ (h,g) ∈ (T c).graph := …
```

### `TGLExt.F1Fecho394.VectorTensorL2R4` · v393 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/VectorTensorL2R4.lean)

> Vector-valued L2 tensor transport, assembled from the scalar L2 unitary and
> completed tensor associativity. The Hilbert tensor norm and sectors are unchanged.

**def** `F1Fecho.VectorTensorL2.unitary`

```lean
def unitary : CT (Lp E 2 μ) F≃ₗᵢ[ℂ]Lp (CT E F) 2 μ :=
  (congr (TensorL2.unitary (E:=E) μ).symm (.refl ℂ F)).trans
    (collapseLeft.trans (assoc.trans (completeRight.trans (TensorL2.unitary μ))))
```

**theorem** `F1Fecho.VectorTensorL2.separated` (proof elided · prova elidida)

```lean
theorem separated (a : Lp ℂ 2 μ) (x:E) (y:F) :
    unitary μ (CompletedTensor.pure (TensorL2.pointwise μ (a,x),y))=
      TensorL2.pointwise μ (a,CompletedTensor.pure (x,y)) := …
```

**def** `F1Fecho.VectorTensorL2.attach`

```lean
def attach (y:F) : E→L[ℂ]CT E F :=
  Completion.toComplL.comp ((bilinear (E:=E) (F:=F)).flip y)
```

**lemma** `F1Fecho.VectorTensorL2.attach_apply` (proof elided · prova elidida)

```lean
lemma attach_apply (x:E) (y:F) : attach y x=CompletedTensor.pure (x,y) := …
```

**theorem** `F1Fecho.VectorTensorL2.separated_attach` (proof elided · prova elidida)

```lean
theorem separated_attach (a : Lp ℂ 2 μ) (x:E) (y:F) :
    (attach y).compLp (TensorL2.pointwise μ (a,x))=TensorL2.pointwise μ (a,CompletedTensor.pure (x,y)) := …
```

**theorem** `F1Fecho.VectorTensorL2.pure_apply` (proof elided · prova elidida)

```lean
theorem pure_apply (f:Lp E 2 μ) (y:F) :
    unitary μ (CompletedTensor.pure (f,y))=(attach y).compLp f := …
```

**theorem** `F1Fecho.VectorTensorL2.pure_ae` (proof elided · prova elidida)

```lean
theorem pure_ae (f:Lp E 2 μ) (y:F) : unitary μ (CompletedTensor.pure (f,y)) =ᵐ[μ]
    fun x => CompletedTensor.pure (f x,y) := …
```

### `TGLExt.F1Fecho394.VectorWedge` · v393 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/VectorWedge.lean)

**abbrev** `F1Rede.Wedge.VH`

```lean
abbrev VH (H : Type) [NormedAddCommGroup H] := Lp H 2 (volume : Measure ℝ)
```

**def** `F1Rede.Wedge.A`

```lean
def A (c : ℝ) : VH H →L[ℂ] VH H :=
  realScalarMultiplier (spectralWeightA c) (spectral_weightA_continuous c)
    (fun x => (spectral_weightA_pos c x).le) (spectral_weightA_le_one c)
```

**def** `F1Rede.Wedge.B`

```lean
def B (c : ℝ) : VH H →L[ℂ] VH H :=
  realScalarMultiplier (spectralWeightB c) (spectral_weightB_continuous c)
    (fun x => (spectral_weightB_pos c x).le) (spectral_weightB_le_one c)
```

**theorem** `F1Rede.Wedge.A_ae` (proof elided · prova elidida)

```lean
theorem A_ae (c : ℝ) (f : VH H) : A c f =ᵐ[volume] fun x => (spectralWeightA c x : ℂ) • f x := …
```

**theorem** `F1Rede.Wedge.B_ae` (proof elided · prova elidida)

```lean
theorem B_ae (c : ℝ) (f : VH H) : B c f =ᵐ[volume] fun x => (spectralWeightB c x : ℂ) • f x := …
```

**theorem** `F1Rede.Wedge.scalar_selfadjoint` (proof elided · prova elidida)

```lean
theorem scalar_selfadjoint (w : ℝ → ℝ) (hw : Continuous w) (h0 : ∀ x, 0 ≤ w x)
    (h1 : ∀ x, w x ≤ 1) : IsSelfAdjoint (realScalarMultiplier (H := H) w hw h0 h1) := …
```

**theorem** `F1Rede.Wedge.A_selfadjoint` (proof elided · prova elidida)

```lean
theorem A_selfadjoint (c : ℝ) : IsSelfAdjoint (A (H := H) c) := …
```

**theorem** `F1Rede.Wedge.B_selfadjoint` (proof elided · prova elidida)

```lean
theorem B_selfadjoint (c : ℝ) : IsSelfAdjoint (B (H := H) c) := …
```

**theorem** `F1Rede.Wedge.A_injective` (proof elided · prova elidida)

```lean
theorem A_injective (c : ℝ) : Function.Injective (A (H := H) c) := …
```

**theorem** `F1Rede.Wedge.AB_commute` (proof elided · prova elidida)

```lean
theorem AB_commute (c : ℝ) : A (H := H) c * B c = B c * A c := …
```

**theorem** `F1Rede.Wedge.AB_square_sum` (proof elided · prova elidida)

```lean
theorem AB_square_sum (c : ℝ) : A (H := H) c * A c + B c * B c = 1 := …
```

**theorem** `F1Rede.Wedge.AB_positive` (proof elided · prova elidida)

```lean
theorem AB_positive (c : ℝ) (f : VH H) : 0 ≤ (inner ℂ (A c f) (B c f)).re := …
```

**def** `F1Rede.Wedge.T`

```lean
def T (c : ℝ) : VH H →ₗ.[ℂ] VH H := boundedGraphOperator (A (H := H) c) (B (H := H) c) (A_injective (H := H) c)
```

**theorem** `F1Rede.Wedge.T_dense` (proof elided · prova elidida)

```lean
theorem T_dense (c : ℝ) : Dense ((T (H := H) c).domain : Set (VH H)) := …
```

**theorem** `F1Rede.Wedge.T_selfadjoint` (proof elided · prova elidida)

```lean
theorem T_selfadjoint (c : ℝ) : IsSelfAdjoint (T (H := H) c) := …
```

**theorem** `F1Rede.Wedge.T_positive` (proof elided · prova elidida)

```lean
theorem T_positive (c : ℝ) (f : (T (H := H) c).domain) :
    0 ≤ (inner ℂ (f : VH H) (T c f)).re := …
```

**theorem** `F1Rede.Wedge.T_graph` (proof elided · prova elidida)

```lean
theorem T_graph (c : ℝ) (f g : VH H) :
    (f,g) ∈ (T c).graph ↔ g =ᵐ[volume] fun x => (Real.exp (-c*x) : ℂ) • f x := …
```

### `TGLExt.F1Fecho394.WedgeAnalyticR2` · v393 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WedgeAnalyticR2.lean)

> Analytic tools for totality of exponential vectors over a real cyclic subspace.
> The tensor bilinear map and completed tensor powers are reused without modification.

**theorem** `F1Fecho.WedgeExponential.ofReal_smul_H1` (proof elided · prova elidida)

```lean
theorem ofReal_smul_H1 (t : ℝ) (x : H1) : (t : ℂ) • x = t • x := …
```

**def** `F1Fecho.WedgeExponential.realSeries`

```lean
def realSeries (a : ℕ → ℂ) : FormalMultilinearSeries ℝ ℝ ℂ :=
  fun n => ContinuousMultilinearMap.mkPiRing ℝ (Fin n) (a n)
```

**theorem** `F1Fecho.WedgeExponential.realSeries_coeff` (proof elided · prova elidida)

```lean
theorem realSeries_coeff (a : ℕ → ℂ) (n : ℕ) : (realSeries a).coeff n = a n := …
```

**theorem** `F1Fecho.WedgeExponential.coefficients_zero_on_real_subspace` (proof elided · prova elidida)

```lean
theorem coefficients_zero_on_real_subspace (K : Submodule ℝ H1) (v : F)
    (hv : ∀ x ∈ K, inner ℂ v (exponential x) = 0) (x : H1) (hx : x ∈ K) (n : ℕ) :
    coefficient v x n = 0 := …
```

**theorem** `F1Fecho.WedgeExponential.pure_inner_zero_on_real_subspace` (proof elided · prova elidida)

```lean
theorem pure_inner_zero_on_real_subspace (K : Submodule ℝ H1) (v : F)
    (hv : ∀ x ∈ K, inner ℂ v (exponential x) = 0) (x : H1) (hx : x ∈ K) (n : ℕ) :
    inner ℂ (v n) (pureTensor n x) = 0 := …
```

**theorem** `F1Fecho.WedgeExponential.analytic_pureAlgebraic` (proof elided · prova elidida)

```lean
theorem analytic_pureAlgebraic (n : ℕ) (x : H1) :
    AnalyticAt ℂ (fun y : H1 => pureAlgebraic y n) x := …
```

**theorem** `F1Fecho.WedgeExponential.analytic_pureCompleted` (proof elided · prova elidida)

```lean
theorem analytic_pureCompleted (n : ℕ) (x : H1) :
    AnalyticAt ℂ (pureCompleted n) x := …
```

**theorem** `F1Fecho.WedgeExponential.zeros_on_real_frequent` (proof elided · prova elidida)

```lean
theorem zeros_on_real_frequent (f : ℂ → ℂ) (hf : ∀ t : ℝ, f t = 0) :
    ∃ᶠ z in 𝓝[≠] (0 : ℂ), f z = 0 := …
```

**theorem** `F1Fecho.WedgeExponential.analytic_zero_from_real` (proof elided · prova elidida)

```lean
theorem analytic_zero_from_real (f : ℂ → ℂ) (hf : AnalyticOnNhd ℂ f Set.univ)
    (hr : ∀ t : ℝ, f t = 0) : ∀ z : ℂ, f z = 0 := …
```

### `TGLExt.F1Fecho394.WedgeCyclicR3` · v393 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WedgeCyclicR3.lean)

> Araki cyclicity and separation on the already constructed canonical Fock space.
> The field convention is W(f)=D(i f). No cyclicity/separation of the algebra is
> assumed. Standardness is an input for general K and has an existing concrete
> inhabitant KWR. This file does not identify the algebra-vacuum Tomita operator.

**def** `F1Fecho.WedgeCyclic.vacuumOrbit`

```lean
def vacuumOrbit (K : Submodule ℝ H1) : Set F :=
  (fun a : F →L[ℂ] F => a vacuum) '' (R K : Set (F →L[ℂ] F))
```

**theorem** `F1Fecho.WedgeCyclic.orthogonal_vacuumOrbit_zero` (proof elided · prova elidida)

```lean
theorem orthogonal_vacuumOrbit_zero (K : StandardSubspace H1) (v : F)
    (hv : ∀ a ∈ R K.toClosedSubmodule.toSubmodule, inner ℂ v (a vacuum) = 0) :
    v = 0 := …
```

**theorem** `F1Fecho.WedgeCyclic.vacuum_cyclic` (proof elided · prova elidida)

```lean
theorem vacuum_cyclic (K : StandardSubspace H1) :
    Dense ((Submodule.span ℂ (vacuumOrbit K.toClosedSubmodule.toSubmodule) : Submodule ℂ F) : Set F) := …
```

**theorem** `F1Fecho.WedgeCyclic.vacuum_separating` (proof elided · prova elidida)

```lean
theorem vacuum_separating (K : StandardSubspace H1)
    (a : F →L[ℂ] F) (ha : a ∈ R K.toClosedSubmodule.toSubmodule)
    (h0 : a vacuum = 0) : a = 0 := …
```

**theorem** `F1Fecho.WedgeCyclic.canonical_wedge_cyclic` (proof elided · prova elidida)

```lean
theorem canonical_wedge_cyclic :
    Dense ((Submodule.span ℂ
      (vacuumOrbit F1Rede.CanonicalWedge.spectralOutput.KWR.toClosedSubmodule.toSubmodule) :
      Submodule ℂ F) : Set F) := …
```

**theorem** `F1Fecho.WedgeCyclic.canonical_wedge_separating` (proof elided · prova elidida)

```lean
theorem canonical_wedge_separating (a : F →L[ℂ] F)
    (ha : a ∈ R F1Rede.CanonicalWedge.spectralOutput.KWR.toClosedSubmodule.toSubmodule)
    (h0 : a vacuum = 0) : a = 0 := …
```

### `TGLExt.F1Fecho394.WedgeNonabelianR4` · v393 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WedgeNonabelianR4.lean)

> Noncommuting concrete Weyl operators in the canonical standard wedge.
> The symplectic pairing is normalized by a real rescaling inside KWR; no
> nonabelian-algebra premise is imported.

**theorem** `F1Fecho.WedgeNonabelian.W_ne_zero` (proof elided · prova elidida)

```lean
theorem W_ne_zero (f : H1) : FieldWeyl.W f ≠ 0 := …
```

**theorem** `F1Fecho.WedgeNonabelian.phase_half_pi` (proof elided · prova elidida)

```lean
theorem phase_half_pi (f g : H1) (h : (inner ℂ f g).im = Real.pi / 2) :
    phase f g = -Complex.I ∧ phase g f = Complex.I := …
```

**theorem** `F1Fecho.WedgeNonabelian.normalized_pair` (proof elided · prova elidida)

```lean
theorem normalized_pair : ∃ f ∈ KWR.toClosedSubmodule,
    ∃ g ∈ KWR.toClosedSubmodule, (inner ℂ f g).im = Real.pi/2 := …
```

**theorem** `F1Fecho.WedgeNonabelian.wedge_nonabelian` (proof elided · prova elidida)

```lean
theorem wedge_nonabelian : ∃ a ∈ FieldWeyl.R KWR.toClosedSubmodule.toSubmodule,
    ∃ b ∈ FieldWeyl.R KWR.toClosedSubmodule.toSubmodule, a*b ≠ b*a := …
```

### `TGLExt.F1Fecho394.WedgeNonisotropicR5` · v393 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WedgeNonisotropicR5.lean)

> The canonical half-modular multiplier has no fixed vector, since its
> multiplier equals one only at a Lebesgue-null singleton. Consequently its
> standard wedge is not symplectically isotropic.

**theorem** `F1Fecho.WedgeNonisotropic.TW_fixed_zero` (proof elided · prova elidida)

```lean
theorem TW_fixed_zero (f : TW.domain) (hf : TW f = (f : H1)) : (f : H1) = 0 := …
```

**theorem** `F1Fecho.WedgeNonisotropic.KWR_inter_JKWR_zero` (proof elided · prova elidida)

```lean
theorem KWR_inter_JKWR_zero (f : H1) (hf : f ∈ KWR.toClosedSubmodule)
    (hj : Jcandidate f ∈ KWR.toClosedSubmodule) : f = 0 := …
```

**theorem** `F1Fecho.WedgeNonisotropic.KWR_not_isotropic` (proof elided · prova elidida)

```lean
theorem KWR_not_isotropic : ∃ f ∈ KWR.toClosedSubmodule,
    ∃ g ∈ KWR.toClosedSubmodule, (inner ℂ f g).im ≠ 0 := …
```

### `TGLExt.F1Fecho394.WedgeOneParticleStripR2` · v393 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WedgeOneParticleStripR2.lean)

> Standard-wedge vectors already satisfy the genuine half-modular domain
> condition and TW f=Jf. Hence the two boundaries of their analytic correlation
> are related by the Tomita exchange, using the real boost and its inverse.

**def** `F1Fecho.WedgeOneParticleStrip.toDomain`

```lean
def toDomain (f : KWR.toClosedSubmodule) : TW.domain :=
  ⟨f,((KWR_mem f).mp f.property).choose⟩
```

**theorem** `F1Fecho.WedgeOneParticleStrip.half_fixed` (proof elided · prova elidida)

```lean
theorem half_fixed (f : KWR.toClosedSubmodule) : TW (toDomain f)=Jcandidate f := …
```

**theorem** `F1Fecho.WedgeOneParticleStrip.boost_symm` (proof elided · prova elidida)

```lean
theorem boost_symm (s : ℝ) (f : H1) : (B0 s).symm f=B0 (-s) f := …
```

**theorem** `F1Fecho.WedgeOneParticleStrip.wedge_strip` (proof elided · prova elidida)

```lean
theorem wedge_strip (f g : KWR.toClosedSubmodule) :
    DiffContOnCl ℂ (coefficient f g) {z : ℂ | 0<z.im ∧ z.im<1} ∧
    (∃ C : ℝ, ∀ z : ℂ, 0≤z.im → z.im≤1 → ‖coefficient f g z‖≤C) ∧
    (∀ t : ℝ, coefficient f g t=inner ℂ (f:H1) (B0 (2*Real.pi*t) g)) ∧
    (∀ t : ℝ, coefficient f g ((t:ℂ)+Complex.I)=
      inner ℂ (g:H1) (B0 (-(2*Real.pi*t)) f)) := …
```

### `TGLExt.F1Fecho394.WedgePairTomitaR2` · v393 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WedgePairTomitaR2.lean)

> The closed Tomita operator of the actual Weyl algebra/vacuum pair.
> No cyclicity, separation or closability is an input: these are derived for
> every standard K on the same canonical one-particle/Fock realization.
> Identification of its polar factors with Gamma(J),Gamma(Delta) is separate.

**def** `F1Fecho.WedgePairTomita.algebra`

```lean
def algebra (K : StandardSubspace H1) : StarSubalgebra ℂ (F →L[ℂ] F) :=
  (FieldWeyl.R K.toClosedSubmodule.toSubmodule).toStarSubalgebra
```

**theorem** `F1Fecho.WedgePairTomita.orbit_dense` (proof elided · prova elidida)

```lean
theorem orbit_dense (K : StandardSubspace H1) :
    Dense ((fun a : F →L[ℂ] F => a vacuum) '' (algebra K : Set (F →L[ℂ] F))) := …
```

**theorem** `F1Fecho.WedgePairTomita.algebras_commute` (proof elided · prova elidida)

```lean
theorem algebras_commute (K : StandardSubspace H1) :
    ∀ a ∈ algebra K, ∀ b ∈ algebra K.symplComp, Commute a b := …
```

**theorem** `F1Fecho.WedgePairTomita.graph_functional` (proof elided · prova elidida)

```lean
theorem graph_functional (K : StandardSubspace H1) (x y z : F)
    (hy : (x,y) ∈ closure (PairTomita.graph (algebra K) vacuum))
    (hz : (x,z) ∈ closure (PairTomita.graph (algebra K) vacuum)) : y=z := …
```

**def** `F1Fecho.WedgePairTomita.domain`

```lean
def domain (K : StandardSubspace H1) : Submodule ℂ F :=
  PairTomita.closedDomain (algebra K) vacuum
```

**def** `F1Fecho.WedgePairTomita.S`

```lean
def S (K : StandardSubspace H1) : domain K →ₛₗ[starRingEnd ℂ] F :=
  PairTomita.closedTomita (graph_functional K)
```

**theorem** `F1Fecho.WedgePairTomita.graph_eq` (proof elided · prova elidida)

```lean
theorem graph_eq (K : StandardSubspace H1) :
    Set.range (fun x : domain K => ((x : F),S K x)) =
      closure (ORDEM016.D6.pairTomitaGraph (algebra K) vacuum) := …
```

**theorem** `F1Fecho.WedgePairTomita.S_closed` (proof elided · prova elidida)

```lean
theorem S_closed (K : StandardSubspace H1) :
    IsClosed (Set.range (fun x : domain K => ((x : F),S K x))) := …
```

**theorem** `F1Fecho.WedgePairTomita.domain_dense` (proof elided · prova elidida)

```lean
theorem domain_dense (K : StandardSubspace H1) : Dense (domain K : Set F) := …
```

**theorem** `F1Fecho.WedgePairTomita.S_maps_domain` (proof elided · prova elidida)

```lean
theorem S_maps_domain (K : StandardSubspace H1) (x : domain K) : S K x ∈ domain K := …
```

**theorem** `F1Fecho.WedgePairTomita.S_involutive` (proof elided · prova elidida)

```lean
theorem S_involutive (K : StandardSubspace H1) (x : domain K) :
    S K ⟨S K x,S_maps_domain K x⟩ = x := …
```

**theorem** `F1Fecho.WedgePairTomita.algebra_vector_domain` (proof elided · prova elidida)

```lean
theorem algebra_vector_domain (K : StandardSubspace H1) (a : F →L[ℂ] F)
    (ha : a ∈ algebra K) : a vacuum ∈ domain K := …
```

**theorem** `F1Fecho.WedgePairTomita.S_algebra_vector` (proof elided · prova elidida)

```lean
theorem S_algebra_vector (K : StandardSubspace H1) (a : F →L[ℂ] F)
    (ha : a ∈ algebra K) :
    S K ⟨a vacuum,algebra_vector_domain K a ha⟩ = (star a) vacuum := …
```

**theorem** `F1Fecho.WedgePairTomita.S_Weyl_vector` (proof elided · prova elidida)

```lean
theorem S_Weyl_vector (K : StandardSubspace H1) (f : H1)
    (hf : f ∈ K.toClosedSubmodule) :
    S K ⟨FieldWeyl.W f vacuum,algebra_vector_domain K (FieldWeyl.W f)
      (FieldWeyl.W_mem_R _ f hf)⟩ = FieldWeyl.W (-f) vacuum := …
```

**def** `F1Fecho.WedgePairTomita.canonicalS`

```lean
def canonicalS := S F1Rede.CanonicalWedge.spectralOutput.KWR
```

**theorem** `F1Fecho.WedgePairTomita.canonicalS_closed` (proof elided · prova elidida)

```lean
theorem canonicalS_closed : IsClosed (Set.range
    (fun x : domain F1Rede.CanonicalWedge.spectralOutput.KWR => ((x : F),canonicalS x))) := …
```

### `TGLExt.F1Fecho394.WeylAntiunitaryR4` · v393 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WeylAntiunitaryR4.lean)

> Antiunitary covariance of the concrete displacement, derived on the total
> exponential family. This is algebraic covariance, not a modular identification.

**theorem** `F1Fecho.WeylAntiunitary.amplitude_anti` (proof elided · prova elidida)

```lean
theorem amplitude_anti (f g : H1) : amplitude (j f) (j g) = star (amplitude f g) := …
```

**def** `F1Fecho.WeylAntiunitary.conjugateDisplacement`

```lean
def conjugateDisplacement (f : H1) : F →L[ℂ] F where
  toFun x := gammaJ j hj (ConcreteWeyl.W f (gammaJ j hj x))
  map_add' x y := by simp only [map_add]
  map_smul' c x := by
    simp only [map_smulₛₗ, map_smul, starRingEnd_apply, star_star, RingHom.id_apply]
  cont := (gammaJ j hj).continuous.comp ((ConcreteWeyl.W f).continuous.comp (gammaJ j hj).continuous)
```

**theorem** `F1Fecho.WeylAntiunitary.conjugate_displacement` (proof elided · prova elidida)

```lean
theorem conjugate_displacement (f : H1) :
    conjugateDisplacement j hj f = ConcreteWeyl.W (j f) := …
```

**theorem** `F1Fecho.WeylAntiunitary.displacement_intertwining` (proof elided · prova elidida)

```lean
theorem displacement_intertwining (f : H1) (v : F) :
    gammaJ j hj (ConcreteWeyl.W f v) = ConcreteWeyl.W (j f) (gammaJ j hj v) := …
```

**theorem** `F1Fecho.WeylAntiunitary.field_intertwining` (proof elided · prova elidida)

```lean
theorem field_intertwining (f : H1) (v : F) :
    gammaJ j hj (FieldWeyl.W f v) = FieldWeyl.W (-j f) (gammaJ j hj v) := …
```

### `TGLExt.F1Fecho394.WeylCoefficientsR4` · v393 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WeylCoefficientsR4.lean)

> Displacement convention: D(f)e(g)=a(f,g)e(g+f), where
> a(f,g)=exp(-inner(f,f)/2-inner(f,g)). The exponential-vector normalization
> is inner(e(g),e(h))=exp(inner(g,h)). This is not an operator construction;
> it proves the scalar Gram and cocycle identities consumed by that construction.

**def** `F1Fecho.WeylCoefficients.amplitude`

```lean
def amplitude (f g : H) : ℂ :=
  Complex.exp (-inner ℂ f f / 2 - inner ℂ f g)
```

**def** `F1Fecho.WeylCoefficients.phase`

```lean
def phase (f g : H) : ℂ :=
  Complex.exp (-Complex.I * (inner ℂ f g).im)
```

**theorem** `F1Fecho.WeylCoefficients.amplitude_ne_zero` (proof elided · prova elidida)

```lean
theorem amplitude_ne_zero (f g : H) : amplitude f g ≠ 0 := …
```

**theorem** `F1Fecho.WeylCoefficients.amplitude_zero_left` (proof elided · prova elidida)

```lean
theorem amplitude_zero_left (g : H) : amplitude (0:H) g = 1 := …
```

**theorem** `F1Fecho.WeylCoefficients.amplitude_norm_form` (proof elided · prova elidida)

```lean
theorem amplitude_norm_form (f g : H) :
    amplitude f g = Complex.exp (-((‖f‖ : ℂ)^2)/2 - inner ℂ f g) := …
```

**theorem** `F1Fecho.WeylCoefficients.gram_identity` (proof elided · prova elidida)

```lean
theorem gram_identity (f g h : H) :
    star (amplitude f g) * amplitude f h * Complex.exp (inner ℂ (g+f) (h+f)) =
      Complex.exp (inner ℂ g h) := …
```

**theorem** `F1Fecho.WeylCoefficients.imag_difference` (proof elided · prova elidida)

```lean
theorem imag_difference (z : ℂ) :
    -Complex.I * z.im = (star z - z)/2 := …
```

**theorem** `F1Fecho.WeylCoefficients.composition_identity` (proof elided · prova elidida)

```lean
theorem composition_identity (f g h : H) :
    amplitude g h * amplitude f (h+g) = phase f g * amplitude (f+g) h := …
```

**theorem** `F1Fecho.WeylCoefficients.phase_self_neg` (proof elided · prova elidida)

```lean
theorem phase_self_neg (f : H) : phase f (-f) = 1 := …
```

**theorem** `F1Fecho.WeylCoefficients.inverse_identity` (proof elided · prova elidida)

```lean
theorem inverse_identity (f g : H) :
    amplitude f g * amplitude (-f) (g+f) = 1 := …
```

**theorem** `F1Fecho.WeylCoefficients.amplitude_isometry` (proof elided · prova elidida)

```lean
theorem amplitude_isometry (u : H ≃ₗᵢ[ℂ] H) (f g : H) :
    amplitude (u f) (u g) = amplitude f g := …
```

**theorem** `F1Fecho.WeylCoefficients.phase_orthogonal` (proof elided · prova elidida)

```lean
theorem phase_orthogonal (f g : H) (h : (inner ℂ f g).im = 0) :
    phase f g = 1 := …
```

### `TGLExt.F1Fecho394.WeylCovarianceR1` · v393 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WeylCovarianceR1.lean)

> Functorial covariance of the constructed displacement operators. The action
> on the total exponential family is explicit; covariance is derived from it.

**theorem** `F1Fecho.WeylConstruction.inverse_on_family` (proof elided · prova elidida)

```lean
theorem inverse_on_family (u : H ≃ₗᵢ[ℂ] H) (V : F ≃ₗᵢ[ℂ] F)
    (hV : ∀ g, V (v g) = v (u g)) (g : H) : V.symm (v g) = v (u.symm g) := …
```

**theorem** `F1Fecho.WeylConstruction.W_covariance` (proof elided · prova elidida)

```lean
theorem W_covariance (u : H ≃ₗᵢ[ℂ] H) (V : F ≃ₗᵢ[ℂ] F)
    (hV : ∀ g, V (v g) = v (u g)) (f : H) :
    V.conjStarAlgEquiv (W v hkernel htotal f) = W v hkernel htotal (u f) := …
```

### `TGLExt.F1Fecho394.WeylExponentialGraphCoreR4` · v393 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WeylExponentialGraphCoreR4.lean)

> The Weyl exponential pairs form an actual graph core of canonicalLift.
> This proves approximation in both coordinates. It does not by itself prove
> maximality or equality with the closed Tomita graph of the von Neumann algebra.

**abbrev** `F1Fecho.WeylExponentialCore.K`

```lean
abbrev K := KWR.toClosedSubmodule.toSubmodule
```

**theorem** `F1Fecho.WeylExponentialCore.J_real` (proof elided · prova elidida)

```lean
theorem J_real (t : ℝ) (x : H1) : Jcandidate (t•x) = t•Jcandidate x := …
```

**theorem** `F1Fecho.WeylExponentialCore.K_domain` (proof elided · prova elidida)

```lean
theorem K_domain (x : H1) (hx : x ∈ K) : x ∈ TW.domain := …
```

**theorem** `F1Fecho.WeylExponentialCore.TW_K` (proof elided · prova elidida)

```lean
theorem TW_K (x : H1) (hx : x ∈ K) : TW ⟨x,K_domain x hx⟩ = Jcandidate x := …
```

**def** `F1Fecho.WeylExponentialCore.realCore`

```lean
def realCore : Submodule ℂ (F × F) := pairCore K Jcandidate
```

**theorem** `F1Fecho.WeylExponentialCore.realCore_le_core` (proof elided · prova elidida)

```lean
theorem realCore_le_core : realCore ≤ coreGraph TW := …
```

**theorem** `F1Fecho.WeylExponentialCore.core_le_realClosure` (proof elided · prova elidida)

```lean
theorem core_le_realClosure : coreGraph TW ≤ realCore.topologicalClosure := …
```

**theorem** `F1Fecho.WeylExponentialCore.realCore_closure_eq` (proof elided · prova elidida)

```lean
theorem realCore_closure_eq : realCore.topologicalClosure = closedGraph TW := …
```

**def** `F1Fecho.WeylExponentialCore.weylCore`

```lean
def weylCore : Submodule ℂ (F × F) :=
  Submodule.span ℂ (Set.range (fun k : K =>
    (exponential (Complex.I•(k:H1)),exponential (Complex.I•Jcandidate k))))
```

**theorem** `F1Fecho.WeylExponentialCore.weylCore_le_core` (proof elided · prova elidida)

```lean
theorem weylCore_le_core : weylCore ≤ coreGraph TW := …
```

**theorem** `F1Fecho.WeylExponentialCore.realCore_le_weylClosure` (proof elided · prova elidida)

```lean
theorem realCore_le_weylClosure : realCore ≤ weylCore.topologicalClosure := …
```

**theorem** `F1Fecho.WeylExponentialCore.weylCore_closure_eq` (proof elided · prova elidida)

```lean
theorem weylCore_closure_eq : weylCore.topologicalClosure = closedGraph TW := …
```

**theorem** `F1Fecho.WeylExponentialCore.weyl_graph_core_sequence` (proof elided · prova elidida)

> Simultaneous approximation of input and output by Weyl exponential pairs.

```lean
theorem weyl_graph_core_sequence (x : canonicalLift.domain) :
    ∃ u : ℕ → F × F, (∀ n, u n ∈ weylCore) ∧
      Tendsto u atTop (𝓝 ((x:F),canonicalLift x)) := …
```

### `TGLExt.F1Fecho394.WeylFiniteAlgebraR4` · v393 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WeylFiniteAlgebraR4.lean)

> The complex span of the actual field Weyl operators is a unital star
> algebra. Its vacuum graph is contained in the constructed exponential Tomita
> graph. All operators act on the same concrete bosonic Fock space.

**def** `F1Fecho.WeylFiniteAlgebra.finiteSpan`

```lean
def finiteSpan : Submodule ℂ (F →L[ℂ] F) :=
  Submodule.span ℂ (F1Fecho.WeylNet.generators FieldWeyl.W K)
```

**theorem** `F1Fecho.WeylFiniteAlgebra.generator_mem` (proof elided · prova elidida)

```lean
theorem generator_mem (k : H1) (hk : k ∈ K) : FieldWeyl.W k ∈ finiteSpan := …
```

**theorem** `F1Fecho.WeylFiniteAlgebra.one_mem` (proof elided · prova elidida)

```lean
theorem one_mem : (1 : F →L[ℂ] F) ∈ finiteSpan := …
```

**theorem** `F1Fecho.WeylFiniteAlgebra.generator_mul_mem` (proof elided · prova elidida)

```lean
theorem generator_mul_mem (k : H1) (hk : k ∈ K)
    (b : F →L[ℂ] F) (hb : b ∈ finiteSpan) : FieldWeyl.W k * b ∈ finiteSpan := …
```

**theorem** `F1Fecho.WeylFiniteAlgebra.mul_mem` (proof elided · prova elidida)

```lean
theorem mul_mem (a b : F →L[ℂ] F) (ha : a ∈ finiteSpan) (hb : b ∈ finiteSpan) :
    a*b ∈ finiteSpan := …
```

**theorem** `F1Fecho.WeylFiniteAlgebra.star_mem` (proof elided · prova elidida)

```lean
theorem star_mem (a : F →L[ℂ] F) (ha : a ∈ finiteSpan) : star a ∈ finiteSpan := …
```

**def** `F1Fecho.WeylFiniteAlgebra.finiteAlgebra`

```lean
def finiteAlgebra : StarSubalgebra ℂ (F →L[ℂ] F) where
  toSubalgebra := finiteSpan.toSubalgebra one_mem mul_mem
  star_mem' := fun ha => star_mem _ ha
```

**theorem** `F1Fecho.WeylFiniteAlgebra.finite_mem_R` (proof elided · prova elidida)

```lean
theorem finite_mem_R (a : F →L[ℂ] F) (ha : a ∈ finiteAlgebra) : a ∈ FieldWeyl.R K := …
```

**theorem** `F1Fecho.WeylFiniteAlgebra.R_bicommutant_finite` (proof elided · prova elidida)

```lean
theorem R_bicommutant_finite (a : F →L[ℂ] F) (ha : a ∈ FieldWeyl.R K) :
    ∀ b : F →L[ℂ] F, (∀ c ∈ finiteAlgebra, b*c=c*b) → a*b=b*a := …
```

**theorem** `F1Fecho.WeylFiniteAlgebra.generator_graph` (proof elided · prova elidida)

```lean
theorem generator_graph (k : H1) (hk : k ∈ K) :
    (FieldWeyl.W k vacuum,(star (FieldWeyl.W k)) vacuum) ∈
      Set.range (fun x : canonicalLift.domain => ((x:F),Sexp x)) := …
```

**theorem** `F1Fecho.WeylFiniteAlgebra.finite_algebra_graph` (proof elided · prova elidida)

```lean
theorem finite_algebra_graph (a : F →L[ℂ] F) (ha : a ∈ finiteAlgebra) :
    (a vacuum,(star a) vacuum) ∈
      Set.range (fun x : canonicalLift.domain => ((x:F),Sexp x)) := …
```

**theorem** `F1Fecho.WeylFiniteAlgebra.R_two_vector_density` (proof elided · prova elidida)

```lean
theorem R_two_vector_density (a : F →L[ℂ] F) (ha : a ∈ FieldWeyl.R K) (x y : F) :
    (a x,a y) ∈ closure {p : F × F | ∃ b ∈ finiteAlgebra, p=(b x,b y)} := …
```

### `TGLExt.F1Fecho394.WeylFlowWiringR4` · v393 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WeylFlowWiringR4.lean)

> The existing concrete boost on bosonic Fock restricts to an automorphism of the
> generated wedge algebra when the named Weyl covariance input is supplied.
> The restricted group and its implementation are constructed here. This does
> not prove that this group is the vacuum modular group: that requires the
> remaining Tomita/KMS realization. No concrete Weyl family or LightNetData
> inhabitant is claimed here.

**def** `F1Fecho.WeylFlow.restrictAutomorphism`

```lean
def restrictAutomorphism (M : VonNeumannAlgebra E)
    (e : (E →L[ℂ] E) ≃⋆ₐ[ℂ] (E →L[ℂ] E))
    (he : ∀ x, x ∈ M ↔ e x ∈ M) : M.toStarSubalgebra ≃⋆ₐ[ℂ] M.toStarSubalgebra where
  toFun x := ⟨e x, (he x).mp x.property⟩
  invFun x := ⟨e.symm x, (he (e.symm x)).mpr (by simpa using x.property)⟩
  left_inv x := Subtype.ext (e.symm_apply_apply x)
  right_inv x := Subtype.ext (e.apply_symm_apply x)
  map_mul' x y := Subtype.ext (map_mul e x.val y.val)
  map_add' x y := Subtype.ext (map_add e x.val y.val)
  map_smul' r x := Subtype.ext (map_smul e r x.val)
  map_star' x := Subtype.ext (map_star e x.val)
```

**theorem** `F1Fecho.WeylFlow.restrictAutomorphism_apply` (proof elided · prova elidida)

```lean
theorem restrictAutomorphism_apply (M : VonNeumannAlgebra E)
    (e : (E →L[ℂ] E) ≃⋆ₐ[ℂ] (E →L[ℂ] E))
    (he : ∀ x, x ∈ M ↔ e x ∈ M) (x : M.toStarSubalgebra) :
    ((restrictAutomorphism M e he) x).val = e x := …
```

**def** `F1Fecho.WeylFlow.boostAd`

```lean
def boostAd (t : ℝ) : (F →L[ℂ] F) ≃⋆ₐ[ℂ] (F →L[ℂ] F) :=
  (gamma (B0 (-(2 * Real.pi * t)))).conjStarAlgEquiv
```

**theorem** `F1Fecho.WeylFlow.boostAd_zero` (proof elided · prova elidida)

```lean
theorem boostAd_zero : boostAd 0 = StarAlgEquiv.refl := …
```

**theorem** `F1Fecho.WeylFlow.boostAd_add` (proof elided · prova elidida)

```lean
theorem boostAd_add (s t : ℝ) : boostAd (s+t) = (boostAd s).trans (boostAd t) := …
```

**theorem** `F1Fecho.WeylFlow.boostAd_preserves_wedge` (proof elided · prova elidida)

```lean
theorem boostAd_preserves_wedge (t : ℝ) (x : F →L[ℂ] F) :
    x ∈ R W (L.K rightWedge) ↔ boostAd t x ∈ R W (L.K rightWedge) := …
```

**def** `F1Fecho.WeylFlow.wedgeFlow`

```lean
def wedgeFlow (t : ℝ) : (R W (L.K rightWedge)).toStarSubalgebra ≃⋆ₐ[ℂ]
    (R W (L.K rightWedge)).toStarSubalgebra :=
  restrictAutomorphism (R W (L.K rightWedge)) (boostAd t)
    (boostAd_preserves_wedge W hstar hcov L t)
```

**theorem** `F1Fecho.WeylFlow.wedgeFlow_is_Ad` (proof elided · prova elidida)

```lean
theorem wedgeFlow_is_Ad (t : ℝ) (x : (R W (L.K rightWedge)).toStarSubalgebra) :
    ((wedgeFlow W hstar hcov L t) x).val =
      (gamma (B0 (-(2*Real.pi*t)))).conjStarAlgEquiv x.val := …
```

**theorem** `F1Fecho.WeylFlow.wedgeFlow_zero` (proof elided · prova elidida)

```lean
theorem wedgeFlow_zero : wedgeFlow W hstar hcov L 0 = StarAlgEquiv.refl := …
```

**theorem** `F1Fecho.WeylFlow.wedgeFlow_add` (proof elided · prova elidida)

```lean
theorem wedgeFlow_add (s t : ℝ) : wedgeFlow W hstar hcov L (s+t) =
    (wedgeFlow W hstar hcov L s).trans (wedgeFlow W hstar hcov L t) := …
```

### `TGLExt.F1Fecho394.WeylNetWiringR1` · v393 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WeylNetWiringR1.lean)

> Generator-to-net wiring using existing commutants. The generator family W and
> its star/locality/covariance laws remain explicit inputs. This file does not
> construct the concrete Fock Weyl operators, a cyclic/separating vacuum, Tomita
> data, a physical stress tensor or H3. It does not assert an inhabitant for that
> physical realization. A noncommuting generator pair gives a nonabelian algebra.
> The von Neumann algebra uses mathlib's double-commutant definition.

**theorem** `F1Fecho.WeylNet.starCommutant_coe_of_star_closed` (proof elided · prova elidida)

```lean
theorem starCommutant_coe_of_star_closed (S : Set (F →L[ℂ] F))
    (hs : ∀ x ∈ S, star x ∈ S) :
    (starCommutantAlgebra S : Set (F →L[ℂ] F)) = commutantSet S := …
```

**def** `F1Fecho.WeylNet.generatedAlgebra`

```lean
def generatedAlgebra (S : Set (F →L[ℂ] F)) : VonNeumannAlgebra F :=
  (starCommutantAlgebra S).commutant
```

**theorem** `F1Fecho.WeylNet.generatedAlgebra_coe` (proof elided · prova elidida)

```lean
theorem generatedAlgebra_coe (S : Set (F →L[ℂ] F))
    (hs : ∀ x ∈ S, star x ∈ S) :
    (generatedAlgebra S : Set (F →L[ℂ] F)) = commutantSet (commutantSet S) := …
```

**theorem** `F1Fecho.WeylNet.generators_mem` (proof elided · prova elidida)

```lean
theorem generators_mem (S : Set (F →L[ℂ] F))
    (hs : ∀ x ∈ S, star x ∈ S) :
    S ⊆ (generatedAlgebra S : Set (F →L[ℂ] F)) := …
```

**theorem** `F1Fecho.WeylNet.generatedAlgebra_mono` (proof elided · prova elidida)

```lean
theorem generatedAlgebra_mono (S T : Set (F →L[ℂ] F))
    (hs : ∀ x ∈ S, star x ∈ S) (ht : ∀ x ∈ T, star x ∈ T) (h : S ⊆ T) :
    (generatedAlgebra S : Set (F →L[ℂ] F)) ⊆ generatedAlgebra T := …
```

**theorem** `F1Fecho.WeylNet.generatedAlgebra_local` (proof elided · prova elidida)

```lean
theorem generatedAlgebra_local (S T : Set (F →L[ℂ] F))
    (hs : ∀ x ∈ S, star x ∈ S) (ht : ∀ x ∈ T, star x ∈ T)
    (h : ∀ x ∈ S, ∀ y ∈ T, Commute x y) :
    ∀ x ∈ generatedAlgebra S, ∀ y ∈ generatedAlgebra T, Commute x y := …
```

**theorem** `F1Fecho.WeylNet.doubleCommutant_transport` (proof elided · prova elidida)

```lean
theorem doubleCommutant_transport
    (e : (F →L[ℂ] F) ≃⋆ₐ[ℂ] (F →L[ℂ] F)) (S : Set (F →L[ℂ] F)) :
    e '' commutantSet (commutantSet S) =
      commutantSet (commutantSet (e '' S)) := …
```

**theorem** `F1Fecho.WeylNet.generatedAlgebra_cov` (proof elided · prova elidida)

```lean
theorem generatedAlgebra_cov (S T : Set (F →L[ℂ] F))
    (hs : ∀ x ∈ S, star x ∈ S) (ht : ∀ x ∈ T, star x ∈ T)
    (e : (F →L[ℂ] F) ≃⋆ₐ[ℂ] (F →L[ℂ] F)) (he : e '' S = T)
    (x : F →L[ℂ] F) : x ∈ generatedAlgebra S ↔ e x ∈ generatedAlgebra T := …
```

**theorem** `F1Fecho.WeylNet.generatedAlgebra_nonabelian` (proof elided · prova elidida)

```lean
theorem generatedAlgebra_nonabelian (S : Set (F →L[ℂ] F))
    (hs : ∀ x ∈ S, star x ∈ S)
    (h : ∃ a ∈ S, ∃ b ∈ S, a * b ≠ b * a) :
    ∃ a ∈ generatedAlgebra S, ∃ b ∈ generatedAlgebra S, a * b ≠ b * a := …
```

**def** `F1Fecho.WeylNet.generators`

```lean
def generators (W : H → (F →L[ℂ] F)) (K : Submodule ℝ H) : Set (F →L[ℂ] F) :=
  W '' (K : Set H)
```

**theorem** `F1Fecho.WeylNet.generators_star_closed` (proof elided · prova elidida)

```lean
theorem generators_star_closed (W : H → (F →L[ℂ] F))
    (hstar : ∀ f, star (W f) = W (-f)) (K : Submodule ℝ H) :
    ∀ x ∈ generators W K, star x ∈ generators W K := …
```

**def** `F1Fecho.WeylNet.R`

```lean
def R (W : H → (F →L[ℂ] F)) (K : Submodule ℝ H) : VonNeumannAlgebra F :=
  generatedAlgebra (generators W K)
```

**theorem** `F1Fecho.WeylNet.R_mono` (proof elided · prova elidida)

```lean
theorem R_mono (W : H → (F →L[ℂ] F)) (hstar : ∀ f, star (W f) = W (-f))
    (K K' : Submodule ℝ H) (h : K ≤ K') :
    (R W K : Set (F →L[ℂ] F)) ⊆ R W K' := …
```

**theorem** `F1Fecho.WeylNet.R_local` (proof elided · prova elidida)

```lean
theorem R_local (W : H → (F →L[ℂ] F)) (hstar : ∀ f, star (W f) = W (-f))
    (hlocal : ∀ f g, (inner ℂ f g).im = 0 → Commute (W f) (W g))
    (K K' : Submodule ℝ H)
    (h : ∀ f ∈ K, ∀ g ∈ K', (inner ℂ f g).im = 0) :
    ∀ x ∈ R W K, ∀ y ∈ R W K', Commute x y := …
```

**theorem** `F1Fecho.WeylNet.R_cov` (proof elided · prova elidida)

```lean
theorem R_cov (W : H → (F →L[ℂ] F)) (hstar : ∀ f, star (W f) = W (-f))
    (u : H ≃ₗᵢ[ℂ] H) (e : (F →L[ℂ] F) ≃⋆ₐ[ℂ] (F →L[ℂ] F))
    (hcov : ∀ f, e (W f) = W (u f))
    (K K' : Submodule ℝ H) (hK : ∀ f, f ∈ K ↔ u f ∈ K')
    (x : F →L[ℂ] F) : x ∈ R W K ↔ e x ∈ R W K' := …
```

### `TGLExt.F1Fecho394.WeylOperatorsGenericR2` · v393 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WeylOperatorsGenericR2.lean)

> Weyl displacement constructed by Gram extension. A total exponential family
> is the explicit input here; the following concrete module will supply it on the
> already constructed Fock. No operator, CCR or inverse is assumed.

**def** `F1Fecho.WeylConstruction.displaced`

```lean
def displaced (f g : H) : F := amplitude f g • v (g+f)
```

**theorem** `F1Fecho.WeylConstruction.displaced_gram` (proof elided · prova elidida)

```lean
theorem displaced_gram (f : H) : GramEqual (𝕜 := ℂ) v (displaced v f) := …
```

**theorem** `F1Fecho.WeylConstruction.displaced_total` (proof elided · prova elidida)

```lean
theorem displaced_total (f : H) : Total (𝕜 := ℂ) (displaced v f) := …
```

**def** `F1Fecho.WeylConstruction.D`

```lean
def D (f : H) : F ≃ₗᵢ[ℂ] F :=
  equivalence v (displaced v f) (displaced_gram v hkernel f) htotal
    (displaced_total v htotal f)
```

**theorem** `F1Fecho.WeylConstruction.D_apply` (proof elided · prova elidida)

```lean
theorem D_apply (f g : H) : D v hkernel htotal f (v g) = amplitude f g • v (g+f) := …
```

**def** `F1Fecho.WeylConstruction.W`

```lean
def W (f : H) : F →L[ℂ] F := (D v hkernel htotal f).toContinuousLinearEquiv.toContinuousLinearMap
```

**theorem** `F1Fecho.WeylConstruction.W_apply` (proof elided · prova elidida)

```lean
theorem W_apply (f g : H) : W v hkernel htotal f (v g) = amplitude f g • v (g+f) := …
```

**theorem** `F1Fecho.WeylConstruction.clm_ext_total` (proof elided · prova elidida)

```lean
theorem clm_ext_total {A B : F →L[ℂ] F} (h : ∀ g, A (v g) = B (v g)) : A = B := …
```

**theorem** `F1Fecho.WeylConstruction.W_zero` (proof elided · prova elidida)

```lean
theorem W_zero : W v hkernel htotal 0 = 1 := …
```

**theorem** `F1Fecho.WeylConstruction.W_add` (proof elided · prova elidida)

```lean
theorem W_add (f g : H) : W v hkernel htotal f * W v hkernel htotal g =
    phase f g • W v hkernel htotal (f+g) := …
```

**theorem** `F1Fecho.WeylConstruction.W_neg_mul` (proof elided · prova elidida)

```lean
theorem W_neg_mul (f : H) : W v hkernel htotal (-f) * W v hkernel htotal f = 1 := …
```

**theorem** `F1Fecho.WeylConstruction.D_neg` (proof elided · prova elidida)

```lean
theorem D_neg (f : H) : D v hkernel htotal (-f) = (D v hkernel htotal f).symm := …
```

**theorem** `F1Fecho.WeylConstruction.W_star` (proof elided · prova elidida)

```lean
theorem W_star (f : H) : star (W v hkernel htotal f) = W v hkernel htotal (-f) := …
```

**theorem** `F1Fecho.WeylConstruction.W_local` (proof elided · prova elidida)

```lean
theorem W_local (f g : H) (h : (inner ℂ f g).im = 0) :
    Commute (W v hkernel htotal f) (W v hkernel htotal g) := …
```

### `TGLExt.F1Fecho394.WeylSegalDenseDomainR5` · v393 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WeylSegalDenseDomainR5.lean)

> The constructed exponential domain is invariant under every field Weyl
> operator. The actual real derivative there equals i sqrt(2) times Segal.
> This identifies a densely defined generator restriction; maximality and
> essential self-adjointness are not conclusions of this module.

**theorem** `F1Fecho.Creation.Weyl_preserves_domain` (proof elided · prova elidida)

```lean
theorem Weyl_preserves_domain (f : H1) (x : domain) :
    FieldWeyl.W f (x:F) ∈ domain := …
```

**theorem** `F1Fecho.Creation.Weyl_domain_hasDerivAt` (proof elided · prova elidida)

```lean
theorem Weyl_domain_hasDerivAt (f : H1) (x : domain) :
    HasDerivAt (fun t : ℝ => FieldWeyl.W ((t:ℂ) • f) (x:F))
      ((Complex.I * (Real.sqrt 2:ℂ)) • segal f x) 0 := …
```

### `TGLExt.F1Fecho394.WeylSegalGeneratorR3` · v393 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WeylSegalGeneratorR3.lean)

> Generator identity on the same dense exponential domain. The house uses
> W(f)=D(i f), with no 1/sqrt(2) in W. Therefore d W(tf)/dt at zero is
> sqrt(2) i times the symmetric Segal operator, not just i times Segal.
> No essential self-adjointness or spacetime Maxwell realization is assumed.

**theorem** `F1Fecho.Creation.creationVector_smul` (proof elided · prova elidida)

```lean
theorem creationVector_smul (z : ℂ) (f g : H1) :
    creationVector (z • f) g = z • creationVector f g := …
```

**def** `F1Fecho.Creation.amplitudeLine`

```lean
def amplitudeLine (f g : H1) (z : ℂ) : ℂ :=
  Complex.exp (-(z*z)*inner ℂ f f/2 + I*z*inner ℂ f g)
```

**theorem** `F1Fecho.Creation.amplitudeLine_real` (proof elided · prova elidida)

```lean
theorem amplitudeLine_real (f g : H1) (t : ℝ) :
    WeylCoefficients.amplitude (FieldWeyl.rotate ((t:ℂ) • f)) g = amplitudeLine f g t := …
```

**theorem** `F1Fecho.Creation.amplitudeLine_hasDerivAt` (proof elided · prova elidida)

```lean
theorem amplitudeLine_hasDerivAt (f g : H1) :
    HasDerivAt (amplitudeLine f g) (I * inner ℂ f g) 0 := …
```

**theorem** `F1Fecho.Creation.Weyl_exponential_line` (proof elided · prova elidida)

```lean
theorem Weyl_exponential_line (f g : H1) (t : ℝ) :
    FieldWeyl.W ((t:ℂ) • f) (exponential g) =
      amplitudeLine f g t • exponential (g+(t:ℂ) • (I • f)) := …
```

**theorem** `F1Fecho.Creation.Weyl_exponential_hasDerivAt` (proof elided · prova elidida)

```lean
theorem Weyl_exponential_hasDerivAt (f g : H1) :
    HasDerivAt (fun t : ℝ => FieldWeyl.W ((t:ℂ) • f) (exponential g))
      (I • (inner ℂ f g • exponential g + creationVector f g)) 0 := …
```

**theorem** `F1Fecho.Creation.Weyl_exponential_segal` (proof elided · prova elidida)

```lean
theorem Weyl_exponential_segal (f g : H1) :
    HasDerivAt (fun t : ℝ => FieldWeyl.W ((t:ℂ) • f) (exponential g))
      ((I * (Real.sqrt 2:ℂ)) • segal f ⟨exponential g,exponential_mem_domain g⟩) 0 := …
```

### `TGLExt.F1Fecho394.WeylStripFromCoefficientR3` · v393 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WeylStripFromCoefficientR3.lean)

> An actual one-particle strip produces the field-Weyl KMS pair.  This
> generic composition lemma exposes the strip inputs; its concrete consumer
> must provide them by proved one-particle terms. The positive boost parameter
> is the physical KMS flow, opposite to the modular parameter.

**theorem** `F1Fecho.WeylStripFromCoefficient.pair_from_coefficient` (proof elided · prova elidida)

```lean
theorem pair_from_coefficient (u : ℝ → H1 ≃ₗᵢ[ℂ] H1) (f g : H1)
    (C : ℂ → ℂ) (hC : DiffContOnCl ℂ C (kmsStrip 1))
    (hbound : ∃ M : ℝ, ∀ z : ℂ, 0 ≤ z.im → z.im ≤ 1 → ‖C z‖ ≤ M)
    (hlower : ∀ t : ℝ, C t = inner ℂ f (u t g))
    (hupper : ∀ t : ℝ, C ((t:ℂ)+Complex.I) = inner ℂ g (u (-t) f)) :
    KMSFiniteSpan.Pair vacuum (fun t => gamma (u t)) (W f) (W g) := …
```

### `TGLExt.F1Fecho394.WeylVacuumCoefficientR2` · v393 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/WeylVacuumCoefficientR2.lean)

> Actual vacuum matrix coefficient on the canonical Fock space.  The unitary
> is second quantized by the existing construction; no correlation formula is
> assumed.  The field convention is W(f)=D(i f), with no sqrt(2) rescaling.

**theorem** `F1Fecho.WeylVacuumCoefficient.rotate_norm` (proof elided · prova elidida)

```lean
theorem rotate_norm (f : H1) : ‖rotate f‖ = ‖f‖ := …
```

**theorem** `F1Fecho.WeylVacuumCoefficient.rotate_unitary` (proof elided · prova elidida)

```lean
theorem rotate_unitary (u : H1 ≃ₗᵢ[ℂ] H1) (f : H1) :
    u (rotate f) = rotate (u f) := …
```

**theorem** `F1Fecho.WeylVacuumCoefficient.vacuum_two_weyl` (proof elided · prova elidida)

```lean
theorem vacuum_two_weyl (u : H1 ≃ₗᵢ[ℂ] H1) (f g : H1) :
    inner ℂ vacuum (W f (gamma u (W g vacuum))) =
      Complex.exp (-((‖f‖ : ℂ)^2)/2 - ((‖g‖ : ℂ)^2)/2 - inner ℂ f (u g)) := …
```

**theorem** `F1Fecho.WeylVacuumCoefficient.vacuum_two_weyl_identity` (proof elided · prova elidida)

```lean
theorem vacuum_two_weyl_identity (f g : H1) :
    inner ℂ vacuum (W f (W g vacuum)) =
      Complex.exp (-((‖f‖ : ℂ)^2)/2 - ((‖g‖ : ℂ)^2)/2 - inner ℂ f g) := …
```

### `TGLExt.RuleQuadraticResidual` · v393 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RuleQuadraticResidual.lean)

> # The rule as a quadratic residual of the existing reading
>
> The reading Eg, its flow, the inscription type and the Frobenius form are
> reused. No new network or dynamical hypothesis is introduced. For a target A
> fixed before evaluation, residual A X is the squared Frobenius distance from
> Eg X to A, not the distance from the raw state X to A. Its invariance is proved
> from reading_flow; it is not assumed and is not a decreasing progress score.
>
> An inscription is a realizable fixed target. The zero criterion and invariance
> also hold for arbitrary targets, while an impossible target has positive
> residual everywhere. Concrete accepted and rejected controls share the same
> transported density and differ only in the target. The construction is M2;
> its interpretation as a rule is the explicit representation of
> RuleTruthContract. No physical confirmation or global spacetime is asserted.

**theorem** `TGLExt.RuleQuadraticResidual.purityR_nonnegative` (proof elided · prova elidida)

```lean
theorem purityR_nonnegative {n : Type} [Fintype n] [DecidableEq n]
    (X : Matrix n n ℂ) : 0 ≤ purityR X := …
```

**theorem** `TGLExt.RuleQuadraticResidual.purityR_zero_iff` (proof elided · prova elidida)

```lean
theorem purityR_zero_iff {n : Type} [Fintype n] [DecidableEq n]
    (X : Matrix n n ℂ) : purityR X = 0 ↔ X = 0 := …
```

**def** `TGLExt.RuleQuadraticResidual.residual`

```lean
def residual (A X : M2) : ℝ := purityR (Eg X - A)
```

**theorem** `TGLExt.RuleQuadraticResidual.residual_nonnegative` (proof elided · prova elidida)

```lean
theorem residual_nonnegative (A X : M2) : 0 ≤ residual A X := …
```

**theorem** `TGLExt.RuleQuadraticResidual.residual_zero_iff` (proof elided · prova elidida)

```lean
theorem residual_zero_iff (A X : M2) :
    residual A X = 0 ↔ Admissible Eg A X := …
```

**theorem** `TGLExt.RuleQuadraticResidual.residual_positive_iff` (proof elided · prova elidida)

```lean
theorem residual_positive_iff (A X : M2) :
    0 < residual A X ↔ ¬ Admissible Eg A X := …
```

**theorem** `TGLExt.RuleQuadraticResidual.residual_flow` (proof elided · prova elidida)

```lean
theorem residual_flow (A X : M2) (rate omega time : ℝ) :
    residual A (flow rate omega time X) = residual A X := …
```

**theorem** `TGLExt.RuleQuadraticResidual.residual_time_continuous` (proof elided · prova elidida)

```lean
theorem residual_time_continuous (A X : M2) (rate omega : ℝ) :
    Continuous (fun time : ℝ => residual A (flow rate omega time X)) := …
```

**theorem** `TGLExt.RuleQuadraticResidual.residual_time_derivative_zero` (proof elided · prova elidida)

```lean
theorem residual_time_derivative_zero (A X : M2) (rate omega time : ℝ) :
    HasDerivAt (fun s : ℝ => residual A (flow rate omega s X)) 0 time := …
```

**theorem** `TGLExt.RuleQuadraticResidual.inscription_has_zero_residual` (proof elided · prova elidida)

```lean
theorem inscription_has_zero_residual (A : RuleContinuousMotor.Inscription Eg) :
    residual A.val A.val = 0 := …
```

**theorem** `TGLExt.RuleQuadraticResidual.inscription_residual_zero_iff` (proof elided · prova elidida)

```lean
theorem inscription_residual_zero_iff (A X : RuleContinuousMotor.Inscription Eg) :
    residual A.val X.val = 0 ↔ X = A := …
```

**theorem** `TGLExt.RuleQuadraticResidual.impossible_anchor_positive` (proof elided · prova elidida)

```lean
theorem impossible_anchor_positive (A : M2) (ha : Eg A ≠ A) (X : M2) :
    0 < residual A X := …
```

**def** `TGLExt.RuleQuadraticResidual.anchor`

```lean
def anchor : M2 := (1/2 : ℂ) • (1 : M2)
```

**theorem** `TGLExt.RuleQuadraticResidual.anchor_fixed` (proof elided · prova elidida)

```lean
theorem anchor_fixed : Eg anchor = anchor := …
```

**def** `TGLExt.RuleQuadraticResidual.anchorInscription`

```lean
def anchorInscription : RuleContinuousMotor.Inscription Eg := ⟨anchor, anchor_fixed⟩
```

**theorem** `TGLExt.RuleQuadraticResidual.transported_accepted` (proof elided · prova elidida)

```lean
theorem transported_accepted : residual anchor transportedRho = 0 := …
```

**theorem** `TGLExt.RuleQuadraticResidual.changed_anchor_residual` (proof elided · prova elidida)

```lean
theorem changed_anchor_residual : residual projPlus transportedRho = 1/2 := …
```

**theorem** `TGLExt.RuleQuadraticResidual.transported_is_not_anchor` (proof elided · prova elidida)

```lean
theorem transported_is_not_anchor : transportedRho ≠ anchor := …
```

**theorem** `TGLExt.RuleQuadraticResidual.changed_anchor_rejected` (proof elided · prova elidida)

```lean
theorem changed_anchor_rejected (rate omega time : ℝ) :
    ¬ Admissible Eg projPlus (flow rate omega time transportedRho) := …
```

**theorem** `TGLExt.RuleQuadraticResidual.accepted_along_flow` (proof elided · prova elidida)

```lean
theorem accepted_along_flow (rate omega time : ℝ) :
    residual anchor (flow rate omega time transportedRho) = 0 := …
```

**theorem** `TGLExt.RuleQuadraticResidual.inhabited_and_discriminating` (proof elided · prova elidida)

```lean
theorem inhabited_and_discriminating :
    ∃ A X : M2, Eg A = A ∧ residual A X = 0 ∧ X ≠ A ∧
      residual projPlus X = 1/2 := …
```

