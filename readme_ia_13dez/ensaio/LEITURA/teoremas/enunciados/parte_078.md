<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 78 of 138 · parte 78 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_077.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_079.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.F1Fecho394.BicommutantTwoVectorR2` · v393 · 23 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/BicommutantTwoVectorR2.lean)

> Two-vector approximation by a unital star algebra. This proves the
> finite amplification argument, without assuming a bicommutant density theorem.

**abbrev** `F1Fecho.BicommutantTwoVector.H2`

```lean
abbrev H2 := WithLp 2 (H × H)
```

**def** `F1Fecho.BicommutantTwoVector.coord`

```lean
def coord : H2 (H := H) ≃L[ℂ] H × H := WithLp.prodContinuousLinearEquiv 2 ℂ H H
```

**def** `F1Fecho.BicommutantTwoVector.diagonal`

```lean
def diagonal (b : H →L[ℂ] H) : H2 (H := H) →L[ℂ] H2 (H := H) :=
  coord.symm.toContinuousLinearMap.comp ((b.prodMap b).comp coord.toContinuousLinearMap)
```

**theorem** `F1Fecho.BicommutantTwoVector.diagonal_apply` (proof elided · prova elidida)

```lean
theorem diagonal_apply (b : H →L[ℂ] H) (w : H2 (H := H)) :
    coord (diagonal b w) = (b (coord w).1,b (coord w).2) := …
```

**theorem** `F1Fecho.BicommutantTwoVector.diagonal_mul` (proof elided · prova elidida)

```lean
theorem diagonal_mul (a b : H →L[ℂ] H) (w : H2 (H := H)) :
    diagonal (a*b) w = diagonal a (diagonal b w) := …
```

**theorem** `F1Fecho.BicommutantTwoVector.diagonal_star_pairing` (proof elided · prova elidida)

```lean
theorem diagonal_star_pairing (b : H →L[ℂ] H) (v w : H2 (H := H)) :
    inner ℂ (diagonal b v) w = inner ℂ v (diagonal (star b) w) := …
```

**def** `F1Fecho.BicommutantTwoVector.orbitMap`

```lean
def orbitMap (A : StarSubalgebra ℂ (H →L[ℂ] H)) (w : H2 (H := H)) : A →ₗ[ℂ] H2 (H := H) where
  toFun b := diagonal b w
  map_add' := by intro b c; apply coord.injective; simp [diagonal_apply,map_add]
  map_smul' := by intro c b; apply coord.injective; simp [diagonal_apply,map_smul]
```

**def** `F1Fecho.BicommutantTwoVector.orbitSpace`

```lean
def orbitSpace (A : StarSubalgebra ℂ (H →L[ℂ] H)) (w : H2 (H := H)) : Submodule ℂ (H2 (H := H)) :=
  (orbitMap A w).range.topologicalClosure
```

**instance** `F1Fecho.BicommutantTwoVector.orbitSpace_complete`

```lean
instance orbitSpace_complete (A : StarSubalgebra ℂ (H →L[ℂ] H)) (w : H2 (H := H)) :
    CompleteSpace (orbitSpace A w) := ((orbitMap A w).range.isClosed_topologicalClosure).completeSpace_coe
```

**theorem** `F1Fecho.BicommutantTwoVector.orbit_invariant` (proof elided · prova elidida)

```lean
theorem orbit_invariant (A : StarSubalgebra ℂ (H →L[ℂ] H)) (w : H2 (H := H))
    (b : H →L[ℂ] H) (hb : b ∈ A) (v : H2 (H := H)) (hv : v ∈ orbitSpace A w) :
    diagonal b v ∈ orbitSpace A w := …
```

**theorem** `F1Fecho.BicommutantTwoVector.projection_commutes` (proof elided · prova elidida)

```lean
theorem projection_commutes (A : StarSubalgebra ℂ (H →L[ℂ] H)) (w : H2 (H := H))
    (b : H →L[ℂ] H) (hb : b ∈ A) (v : H2 (H := H)) :
    (orbitSpace A w).starProjection (diagonal b v) = diagonal b ((orbitSpace A w).starProjection v) := …
```

**def** `F1Fecho.BicommutantTwoVector.take`

```lean
def take (i : Fin 2) : H2 (H := H) →L[ℂ] H :=
  (if i=0 then ContinuousLinearMap.fst ℂ H H else ContinuousLinearMap.snd ℂ H H).comp coord.toContinuousLinearMap
```

**def** `F1Fecho.BicommutantTwoVector.put`

```lean
def put (i : Fin 2) : H →L[ℂ] H2 (H := H) :=
  coord.symm.toContinuousLinearMap.comp
    (if i=0 then ContinuousLinearMap.inl ℂ H H else ContinuousLinearMap.inr ℂ H H)
```

**theorem** `F1Fecho.BicommutantTwoVector.take_diagonal` (proof elided · prova elidida)

```lean
theorem take_diagonal (i : Fin 2) (b : H →L[ℂ] H) (v : H2 (H := H)) :
    take i (diagonal b v) = b (take i v) := …
```

**theorem** `F1Fecho.BicommutantTwoVector.diagonal_put` (proof elided · prova elidida)

```lean
theorem diagonal_put (i : Fin 2) (b : H →L[ℂ] H) (v : H) :
    diagonal b (put i v) = put i (b v) := …
```

**theorem** `F1Fecho.BicommutantTwoVector.put_take_decomposition` (proof elided · prova elidida)

```lean
theorem put_take_decomposition (v : H2 (H := H)) :
    put 0 (take 0 v) + put 1 (take 1 v) = v := …
```

**theorem** `F1Fecho.BicommutantTwoVector.take_ext` (proof elided · prova elidida)

```lean
theorem take_ext {v w : H2 (H := H)} (h : ∀ i : Fin 2, take i v = take i w) : v=w := …
```

**def** `F1Fecho.BicommutantTwoVector.block`

```lean
def block (P : H2 (H := H) →L[ℂ] H2 (H := H)) (i j : Fin 2) : H →L[ℂ] H :=
  (take i).comp (P.comp (put j))
```

**theorem** `F1Fecho.BicommutantTwoVector.block_commutes` (proof elided · prova elidida)

```lean
theorem block_commutes (A : StarSubalgebra ℂ (H →L[ℂ] H)) (w : H2 (H := H))
    (i j : Fin 2) (b : H →L[ℂ] H) (hb : b ∈ A) :
    block (orbitSpace A w).starProjection i j * b = b * block (orbitSpace A w).starProjection i j := …
```

**theorem** `F1Fecho.BicommutantTwoVector.bicommutant_projection_commutes` (proof elided · prova elidida)

```lean
theorem bicommutant_projection_commutes (A : StarSubalgebra ℂ (H →L[ℂ] H))
    (a : H →L[ℂ] H)
    (ha : ∀ b : H →L[ℂ] H, (∀ c ∈ A, b*c=c*b) → a*b=b*a)
    (w v : H2 (H := H)) :
    (orbitSpace A w).starProjection (diagonal a v) = diagonal a ((orbitSpace A w).starProjection v) := …
```

**theorem** `F1Fecho.BicommutantTwoVector.vector_mem_orbit` (proof elided · prova elidida)

```lean
theorem vector_mem_orbit (A : StarSubalgebra ℂ (H →L[ℂ] H)) (w : H2 (H := H)) : w ∈ orbitSpace A w := …
```

**theorem** `F1Fecho.BicommutantTwoVector.diagonal_bicommutant_mem_orbit` (proof elided · prova elidida)

```lean
theorem diagonal_bicommutant_mem_orbit (A : StarSubalgebra ℂ (H →L[ℂ] H))
    (a : H →L[ℂ] H)
    (ha : ∀ b : H →L[ℂ] H, (∀ c ∈ A, b*c=c*b) → a*b=b*a)
    (w : H2 (H := H)) : diagonal a w ∈ orbitSpace A w := …
```

**theorem** `F1Fecho.BicommutantTwoVector.two_vector_density` (proof elided · prova elidida)

```lean
theorem two_vector_density (A : StarSubalgebra ℂ (H →L[ℂ] H))
    (a : H →L[ℂ] H)
    (ha : ∀ b : H →L[ℂ] H, (∀ c ∈ A, b*c=c*b) → a*b=b*a)
    (x y : H) : (a x,a y) ∈ closure {p : H × H | ∃ b ∈ A, p=(b x,b y)} := …
```

### `TGLExt.F1Fecho394.BosonicFock` · v393 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/BosonicFock.lean)

> Concrete bosonic Hilbert space, vacuum and second-quantized unitary functor
> on the canonical v392 H1. The n-particle sectors are closed spans of diagonal
> tensor powers. This file supplies the kinematic objects and proves their laws;
> it does not assert the remaining Weyl, modular, spectral or Maxwell fields of
> TGLExt.ImportedSQ.FockCertificate.

**abbrev** `F1Rede.BosonicFock.Sectors`

```lean
abbrev Sectors (n : ℕ) : Type := Sector n
```

**abbrev** `F1Rede.BosonicFock.F`

```lean
abbrev F := SumSpace Sectors
```

**def** `F1Rede.BosonicFock.vacuum`

```lean
def vacuum : F := sectorEmbedding (E := Sectors) 0 vacuumSector
```

**def** `F1Rede.BosonicFock.gamma`

```lean
def gamma (u : H1 ≃ₗᵢ[ℂ] H1) : F ≃ₗᵢ[ℂ] F :=
  diagonal (E := Sectors) (gammaSector u)
```

**def** `F1Rede.BosonicFock.oneParticle`

```lean
def oneParticle : H1 →ₗᵢ[ℂ] F :=
  (sectorEmbedding (E := Sectors) 1).comp oneParticleEmbedding
```

**theorem** `F1Rede.BosonicFock.vacuum_norm` (proof elided · prova elidida)

```lean
theorem vacuum_norm : ‖vacuum‖ = 1 := …
```

**theorem** `F1Rede.BosonicFock.gamma_refl` (proof elided · prova elidida)

```lean
theorem gamma_refl : gamma (.refl ℂ H1) = .refl ℂ F := …
```

**theorem** `F1Rede.BosonicFock.gamma_trans` (proof elided · prova elidida)

```lean
theorem gamma_trans (u v : H1 ≃ₗᵢ[ℂ] H1) :
    gamma (u.trans v) = (gamma u).trans (gamma v) := …
```

**theorem** `F1Rede.BosonicFock.gamma_vacuum` (proof elided · prova elidida)

```lean
theorem gamma_vacuum (u : H1 ≃ₗᵢ[ℂ] H1) : gamma u vacuum = vacuum := …
```

**theorem** `F1Rede.BosonicFock.gamma_oneParticle` (proof elided · prova elidida)

```lean
theorem gamma_oneParticle (u : H1 ≃ₗᵢ[ℂ] H1) (x : H1) :
    gamma u (oneParticle x) = oneParticle (u x) := …
```

**theorem** `F1Rede.BosonicFock.oneParticle_isometric` (proof elided · prova elidida)

```lean
theorem oneParticle_isometric (x : H1) : ‖oneParticle x‖ = ‖x‖ := …
```

**theorem** `F1Rede.BosonicFock.vacuum_orthogonal_oneParticle` (proof elided · prova elidida)

```lean
theorem vacuum_orthogonal_oneParticle (x : H1) : ⟪vacuum, oneParticle x⟫_ℂ = 0 := …
```

**theorem** `F1Rede.BosonicFock.infinite_dimensional` (proof elided · prova elidida)

```lean
theorem infinite_dimensional : ¬ FiniteDimensional ℂ F := …
```

### `TGLExt.F1Fecho394.BosonicFockContinuity` · v393 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/BosonicFockContinuity.lean)

> The constructed second quantization preserves strong continuity, for an
> arbitrary topological parameter space. The real-time and spacetime fields of
> the existing FockCertificate are thereby provided without postulating sector
> continuity. This is not a construction of the remaining fields of that record.

**theorem** `F1Rede.BosonicFock.gamma_strong` (proof elided · prova elidida)

```lean
theorem gamma_strong {A : Type*} [TopologicalSpace A]
    (u : A → H1 ≃ₗᵢ[ℂ] H1)
    (hu : ∀ x : H1, Continuous (fun a => u a x)) (f : F) :
    Continuous (fun a => gamma (u a) f) := …
```

**theorem** `F1Rede.BosonicFock.gamma_strong_real` (proof elided · prova elidida)

```lean
theorem gamma_strong_real (u : ℝ → H1 ≃ₗᵢ[ℂ] H1)
    (hu : ∀ x : H1, Continuous (fun t => u t x)) (f : F) :
    Continuous (fun t => gamma (u t) f) := …
```

**theorem** `F1Rede.BosonicFock.gamma_strong_spacetime` (proof elided · prova elidida)

```lean
theorem gamma_strong_spacetime (u : (Fin 4 → ℝ) → H1 ≃ₗᵢ[ℂ] H1)
    (hu : ∀ x : H1, Continuous (fun a => u a x)) (f : F) :
    Continuous (fun a => gamma (u a) f) := …
```

**theorem** `F1Rede.BosonicFock.translations_strong` (proof elided · prova elidida)

```lean
theorem translations_strong (f : F) :
    Continuous (fun a : Fin 4 → ℝ => gamma (U1 a) f) := …
```

**theorem** `F1Rede.BosonicFock.boosts_strong` (proof elided · prova elidida)

```lean
theorem boosts_strong (f : F) :
    Continuous (fun s : ℝ => gamma (B0 s) f) := …
```

### `TGLExt.F1Fecho394.BosonicFockGroupActions` · v393 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/BosonicFockGroupActions.lean)

> Concrete translations and the canonical one-parameter wedge boosts on the
> bosonic Hilbert space. Functoriality transports the existing H1 group laws and
> boost/translation covariance. Strong continuity, positive energy, CCR and local
> algebras are separate obligations and are not claimed in this file.

**def** `F1Rede.BosonicFockGroupActions.UF`

```lean
def UF (a : Fin 4 → ℝ) : F ≃ₗᵢ[ℂ] F := gamma (U1 a)
```

**def** `F1Rede.BosonicFockGroupActions.VF`

```lean
def VF (s : ℝ) : F ≃ₗᵢ[ℂ] F := gamma (B0 s)
```

**theorem** `F1Rede.BosonicFockGroupActions.gamma_symm` (proof elided · prova elidida)

```lean
theorem gamma_symm (u : H1 ≃ₗᵢ[ℂ] H1) : gamma u.symm = (gamma u).symm := …
```

**theorem** `F1Rede.BosonicFockGroupActions.UF_zero` (proof elided · prova elidida)

```lean
theorem UF_zero : UF 0 = LinearIsometryEquiv.refl ℂ F := …
```

**theorem** `F1Rede.BosonicFockGroupActions.UF_add` (proof elided · prova elidida)

```lean
theorem UF_add (a b : Fin 4 → ℝ) : UF (a + b) = (UF b).trans (UF a) := …
```

**theorem** `F1Rede.BosonicFockGroupActions.UF_neg` (proof elided · prova elidida)

```lean
theorem UF_neg (a : Fin 4 → ℝ) : UF (-a) = (UF a).symm := …
```

**theorem** `F1Rede.BosonicFockGroupActions.VF_zero` (proof elided · prova elidida)

```lean
theorem VF_zero : VF 0 = LinearIsometryEquiv.refl ℂ F := …
```

**theorem** `F1Rede.BosonicFockGroupActions.VF_add` (proof elided · prova elidida)

```lean
theorem VF_add (s t : ℝ) : VF (s + t) = (VF t).trans (VF s) := …
```

**theorem** `F1Rede.BosonicFockGroupActions.UF_vacuum` (proof elided · prova elidida)

```lean
theorem UF_vacuum (a : Fin 4 → ℝ) : UF a vacuum = vacuum := …
```

**theorem** `F1Rede.BosonicFockGroupActions.VF_vacuum` (proof elided · prova elidida)

```lean
theorem VF_vacuum (s : ℝ) : VF s vacuum = vacuum := …
```

**theorem** `F1Rede.BosonicFockGroupActions.UF_oneParticle` (proof elided · prova elidida)

```lean
theorem UF_oneParticle (a : Fin 4 → ℝ) (x : H1) :
    UF a (oneParticle x) = oneParticle (U1 a x) := …
```

**theorem** `F1Rede.BosonicFockGroupActions.VF_oneParticle` (proof elided · prova elidida)

```lean
theorem VF_oneParticle (s : ℝ) (x : H1) :
    VF s (oneParticle x) = oneParticle (B0 s x) := …
```

**theorem** `F1Rede.BosonicFockGroupActions.VF_conjugates_UF` (proof elided · prova elidida)

```lean
theorem VF_conjugates_UF (s : ℝ) (a : Fin 4 → ℝ) :
    ((VF s).symm.trans (UF a)).trans (VF s) = UF (wedgeBoostMap s a) := …
```

**theorem** `F1Rede.BosonicFockGroupActions.VF_UF_VF_symm` (proof elided · prova elidida)

```lean
theorem VF_UF_VF_symm (s : ℝ) (a : Fin 4 → ℝ) (f : F) :
    VF s (UF a ((VF s).symm f)) = UF (wedgeBoostMap s a) f := …
```

### `TGLExt.F1Fecho394.BosonicGammaJR5` · v393 · 25 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/BosonicGammaJR5.lean)

> Gamma(J) on the very same sectors and direct sum already constructed by
> F1.REDE. No Weyl, modular Tomita or KMS claim is supplied by these identities.

**def** `F1Fecho.Antilinear.algebraicJ`

```lean
def algebraicJ (j : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1) :
    (n : ℕ) → Algebraic n ≃ₛₗᵢ[starRingEnd ℂ] Algebraic n
  | 0 => scalarConj
  | n+1 => tensorAnti j (algebraicJ j n)
```

**theorem** `F1Fecho.Antilinear.algebraicJ_pure` (proof elided · prova elidida)

```lean
theorem algebraicJ_pure (j : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1) (n : ℕ) (x : H1) :
    algebraicJ j n (pureAlgebraic x n) = pureAlgebraic (j x) n := …
```

**theorem** `F1Fecho.Antilinear.algebraicJ_involutive` (proof elided · prova elidida)

```lean
theorem algebraicJ_involutive (j : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1)
    (hj : Function.Involutive j) (n : ℕ) : Function.Involutive (algebraicJ j n) := …
```

**def** `F1Fecho.Antilinear.tensorJ`

```lean
def tensorJ (j : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1) (n : ℕ) :
    TensorHilbert n ≃ₛₗᵢ[starRingEnd ℂ] TensorHilbert n := completionAnti (algebraicJ j n)
```

**theorem** `F1Fecho.Antilinear.tensorJ_coe` (proof elided · prova elidida)

```lean
@[simp] theorem tensorJ_coe (j : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1) (n : ℕ) (x : Algebraic n) :
    tensorJ j n (x : TensorHilbert n) = (algebraicJ j n x : TensorHilbert n) := …
```

**theorem** `F1Fecho.Antilinear.tensorJ_pure` (proof elided · prova elidida)

```lean
theorem tensorJ_pure (j : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1) (n : ℕ) (x : H1) :
    tensorJ j n (pureCompleted n x) = pureCompleted n (j x) := …
```

**theorem** `F1Fecho.Antilinear.tensorJ_mem` (proof elided · prova elidida)

```lean
theorem tensorJ_mem (j : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1) (n : ℕ) {x : TensorHilbert n}
    (hx : x ∈ symmetricSpace n) : tensorJ j n x ∈ symmetricSpace n := …
```

**theorem** `F1Fecho.Antilinear.tensorJ_involutive` (proof elided · prova elidida)

```lean
theorem tensorJ_involutive (j : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1)
    (hj : Function.Involutive j) (n : ℕ) : Function.Involutive (tensorJ j n) := …
```

**def** `F1Fecho.Antilinear.sectorJ`

```lean
def sectorJ (j : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1) (hj : Function.Involutive j)
    (n : ℕ) : Sector n ≃ₛₗᵢ[starRingEnd ℂ] Sector n where
  toFun x := ⟨tensorJ j n x,tensorJ_mem j n x.property⟩
  invFun x := ⟨tensorJ j n x,tensorJ_mem j n x.property⟩
  left_inv x := by apply Subtype.ext; exact tensorJ_involutive j hj n x
  right_inv x := by apply Subtype.ext; exact tensorJ_involutive j hj n x
  map_add' x y := by apply Subtype.ext; exact (tensorJ j n).map_add x y
  map_smul' c x := by apply Subtype.ext; exact (tensorJ j n).map_smulₛₗ c x
  norm_map' x := (tensorJ j n).norm_map x
```

**theorem** `F1Fecho.Antilinear.sectorJ_pure` (proof elided · prova elidida)

```lean
@[simp] theorem sectorJ_pure (j : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1)
    (hj : Function.Involutive j) (n : ℕ) (x : H1) :
    sectorJ j hj n (pureTensor n x) = pureTensor n (j x) := …
```

**theorem** `F1Fecho.Antilinear.sectorJ_involutive` (proof elided · prova elidida)

```lean
theorem sectorJ_involutive (j : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1)
    (hj : Function.Involutive j) (n : ℕ) : Function.Involutive (sectorJ j hj n) := …
```

**def** `F1Fecho.Antilinear.diagonalAntiFun`

```lean
def diagonalAntiFun (j : ∀ n, E n ≃ₛₗᵢ[starRingEnd ℂ] E n) (f : SumSpace E) : SumSpace E :=
  ⟨fun n => j n (f n), Memℓp.mono (lp.memℓp f).norm (fun n => by simp)⟩
```

**theorem** `F1Fecho.Antilinear.diagonalAntiFun_apply` (proof elided · prova elidida)

```lean
@[simp] theorem diagonalAntiFun_apply (j : ∀ n, E n ≃ₛₗᵢ[starRingEnd ℂ] E n)
    (f : SumSpace E) (n : ℕ) : diagonalAntiFun j f n = j n (f n) := …
```

**def** `F1Fecho.Antilinear.diagonalAnti`

```lean
def diagonalAnti (j : ∀ n, E n ≃ₛₗᵢ[starRingEnd ℂ] E n) :
    SumSpace E ≃ₛₗᵢ[starRingEnd ℂ] SumSpace E where
  toFun := diagonalAntiFun j
  invFun := diagonalAntiFun (fun n => (j n).symm)
  left_inv f := by ext n; simp
  right_inv f := by ext n; simp
  map_add' f g := by ext n; simp [diagonalAntiFun]
  map_smul' c f := by ext n; exact (j n).map_smulₛₗ c (f n)
  norm_map' f := by
    rw [lp.norm_eq_tsum_rpow (by norm_num : 0 < (2 : ℝ≥0∞).toReal),
      lp.norm_eq_tsum_rpow (by norm_num : 0 < (2 : ℝ≥0∞).toReal)]
    simp
```

**theorem** `F1Fecho.Antilinear.diagonalAnti_apply` (proof elided · prova elidida)

```lean
@[simp] theorem diagonalAnti_apply (j : ∀ n, E n ≃ₛₗᵢ[starRingEnd ℂ] E n)
    (f : SumSpace E) (n : ℕ) : diagonalAnti j f n = j n (f n) := …
```

**theorem** `F1Fecho.Antilinear.diagonalAnti_single` (proof elided · prova elidida)

```lean
theorem diagonalAnti_single (j : ∀ n, E n ≃ₛₗᵢ[starRingEnd ℂ] E n) (n : ℕ) (x : E n) :
    diagonalAnti j (sectorEmbedding n x) = sectorEmbedding n (j n x) := …
```

**theorem** `F1Fecho.Antilinear.diagonalAnti_involutive` (proof elided · prova elidida)

```lean
theorem diagonalAnti_involutive (j : ∀ n, E n ≃ₛₗᵢ[starRingEnd ℂ] E n)
    (hj : ∀ n, Function.Involutive (j n)) : Function.Involutive (diagonalAnti j) := …
```

**def** `F1Fecho.Antilinear.gammaJ`

```lean
def gammaJ (j : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1) (hj : Function.Involutive j) :
    F ≃ₛₗᵢ[starRingEnd ℂ] F := diagonalAnti (sectorJ j hj)
```

**theorem** `F1Fecho.Antilinear.gammaJ_involutive` (proof elided · prova elidida)

```lean
theorem gammaJ_involutive (j : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1) (hj : Function.Involutive j) :
    Function.Involutive (gammaJ j hj) := …
```

**theorem** `F1Fecho.Antilinear.gammaJ_vacuum` (proof elided · prova elidida)

```lean
theorem gammaJ_vacuum (j : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1) (hj : Function.Involutive j) :
    gammaJ j hj vacuum = vacuum := …
```

**theorem** `F1Fecho.Antilinear.gammaJ_oneParticle` (proof elided · prova elidida)

```lean
theorem gammaJ_oneParticle (j : H1 ≃ₛₗᵢ[starRingEnd ℂ] H1)
    (hj : Function.Involutive j) (x : H1) :
    gammaJ j hj (oneParticle x) = oneParticle (j x) := …
```

**def** `F1Fecho.Antilinear.canonicalFockJ`

```lean
def canonicalFockJ : F ≃ₛₗᵢ[starRingEnd ℂ] F :=
  gammaJ F1Rede.CanonicalWedge.Jcandidate F1Rede.CanonicalWedge.Jcandidate_involutive
```

**theorem** `F1Fecho.Antilinear.canonicalFockJ_involutive` (proof elided · prova elidida)

```lean
theorem canonicalFockJ_involutive : Function.Involutive canonicalFockJ := …
```

**theorem** `F1Fecho.Antilinear.canonicalFockJ_vacuum` (proof elided · prova elidida)

```lean
theorem canonicalFockJ_vacuum : canonicalFockJ vacuum = vacuum := …
```

**theorem** `F1Fecho.Antilinear.canonicalFockJ_oneParticle` (proof elided · prova elidida)

```lean
theorem canonicalFockJ_oneParticle (x : H1) :
    canonicalFockJ (oneParticle x) = oneParticle (F1Rede.CanonicalWedge.Jcandidate x) := …
```

### `TGLExt.F1Fecho394.BosonicSectorContinuity` · v393 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/BosonicSectorContinuity.lean)

> Strong continuity of concrete bosonic sectors, derived from strong continuity
> on H1. Tensor bilinearity proves continuity on diagonal powers; their linear
> span and closure are handled by a closed subspace of continuous orbits.
> Uniform convergence in that last step follows from the isometry estimate,
> without assuming the desired sector continuity as an extra field.

**def** `F1Rede.BosonicSectorContinuity.continuousOrbitSpace`

```lean
def continuousOrbitSpace (u : A → E ≃ₗᵢ[ℂ] E) : Submodule ℂ E where
  carrier := {x | Continuous (fun t => u t x)}
  zero_mem' := by
    change Continuous (fun t => u t 0)
    simpa only [map_zero] using (continuous_const : Continuous (fun _ : A => (0 : E)))
  add_mem' := by
    intro x y hx hy
    change Continuous (fun t => u t (x+y))
    simp only [map_add]
    exact continuous_add.comp (hx.prodMk hy)
  smul_mem' := by
    intro c x hx
    change Continuous (fun t => u t (c • x))
    simpa only [map_smul] using hx.const_smul c
```

**theorem** `F1Rede.BosonicSectorContinuity.continuousOrbitSpace_closed` (proof elided · prova elidida)

```lean
theorem continuousOrbitSpace_closed (u : A → E ≃ₗᵢ[ℂ] E) :
    IsClosed (continuousOrbitSpace u : Set E) := …
```

**def** `F1Rede.BosonicSectorContinuity.tensorBilinear`

```lean
def tensorBilinear (n : ℕ) : H1 →L[ℂ] Algebraic n →L[ℂ] (H1 ⊗[ℂ] Algebraic n) :=
  (TensorProduct.mk ℂ H1 (Algebraic n)).mkContinuous₂ 1 (by
    intro x y
    simp only [TensorProduct.mk_apply, TensorProduct.norm_tmul, one_mul, le_refl])
```

**theorem** `F1Rede.BosonicSectorContinuity.continuous_pureAlgebraic` (proof elided · prova elidida)

```lean
theorem continuous_pureAlgebraic (f : A → H1) (hf : Continuous f) (n : ℕ) :
    Continuous (fun t => pureAlgebraic (f t) n) := …
```

**theorem** `F1Rede.BosonicSectorContinuity.continuous_pureCompleted` (proof elided · prova elidida)

```lean
theorem continuous_pureCompleted (f : A → H1) (hf : Continuous f) (n : ℕ) :
    Continuous (fun t => pureCompleted n (f t)) := …
```

**theorem** `F1Rede.BosonicSectorContinuity.tensorGamma_strong_on_sector` (proof elided · prova elidida)

```lean
theorem tensorGamma_strong_on_sector (u : A → H1 ≃ₗᵢ[ℂ] H1)
    (hu : ∀ x : H1, Continuous (fun t => u t x)) (n : ℕ) (x : Sector n) :
    Continuous (fun t => tensorGamma (u t) n (x : TensorHilbert n)) := …
```

**theorem** `F1Rede.BosonicSectorContinuity.gammaSector_strong` (proof elided · prova elidida)

> Applies to arbitrary parameter spaces, including real time and R^4
> translations; the only continuity input lives on the original H1.

```lean
theorem gammaSector_strong (u : A → H1 ≃ₗᵢ[ℂ] H1)
    (hu : ∀ x : H1, Continuous (fun t => u t x)) (n : ℕ) (x : Sector n) :
    Continuous (fun t => gammaSector (u t) n x) := …
```

### `TGLExt.F1Fecho394.BosonicSectors` · v393 · 36 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/BosonicSectors.lean)

**structure** `F1Rede.BosonicSectors.PreHilbert`

> Recursively bracketed algebraic tensor powers. We complete each entire
> power and take the closed span of diagonal pure powers as its symmetric sector.
> The permutation-fixed presentation is not identified by a theorem in this file.
> The zero algebraic sector is the scalar field.

```lean
structure PreHilbert where
  carrier : Type
  [instN : NormedAddCommGroup carrier]
  [instI : InnerProductSpace ℂ carrier]
```

**def** `F1Rede.BosonicSectors.powerData`

```lean
def powerData : ℕ → PreHilbert
  | 0 => ⟨ℂ⟩
  | n+1 => ⟨H1 ⊗[ℂ] (powerData n).carrier⟩
```

**abbrev** `F1Rede.BosonicSectors.Algebraic`

```lean
abbrev Algebraic (n : ℕ) := (powerData n).carrier
```

**def** `F1Rede.BosonicSectors.algebraicGamma`

```lean
def algebraicGamma (u : H1 ≃ₗᵢ[ℂ] H1) : (n : ℕ) → Algebraic n ≃ₗᵢ[ℂ] Algebraic n
  | 0 => LinearIsometryEquiv.refl ℂ ℂ
  | n+1 => TensorProduct.congrIsometry u (algebraicGamma u n)
```

**def** `F1Rede.BosonicSectors.pureAlgebraic`

```lean
def pureAlgebraic (x : H1) : (n : ℕ) → Algebraic n
  | 0 => (1 : ℂ)
  | n+1 => x ⊗ₜ[ℂ] pureAlgebraic x n
```

**theorem** `F1Rede.BosonicSectors.algebraicGamma_tmul` (proof elided · prova elidida)

```lean
@[simp] theorem algebraicGamma_tmul (u : H1 ≃ₗᵢ[ℂ] H1) (n : ℕ) (x : H1) (y : Algebraic n) :
    algebraicGamma u (n+1) (x ⊗ₜ[ℂ] y) = u x ⊗ₜ[ℂ] algebraicGamma u n y := …
```

**theorem** `F1Rede.BosonicSectors.pureAlgebraic_norm` (proof elided · prova elidida)

```lean
theorem pureAlgebraic_norm (x : H1) (n : ℕ) :
    ‖pureAlgebraic x n‖ = ‖x‖ ^ n := …
```

**theorem** `F1Rede.BosonicSectors.algebraicGamma_pure` (proof elided · prova elidida)

```lean
theorem algebraicGamma_pure (u : H1 ≃ₗᵢ[ℂ] H1) (n : ℕ) (x : H1) :
    algebraicGamma u n (pureAlgebraic x n) = pureAlgebraic (u x) n := …
```

**theorem** `F1Rede.BosonicSectors.algebraicGamma_refl` (proof elided · prova elidida)

```lean
theorem algebraicGamma_refl (n : ℕ) (x : Algebraic n) :
    algebraicGamma (.refl ℂ H1) n x = x := …
```

**theorem** `F1Rede.BosonicSectors.algebraicGamma_trans` (proof elided · prova elidida)

```lean
theorem algebraicGamma_trans (u v : H1 ≃ₗᵢ[ℂ] H1) (n : ℕ) (x : Algebraic n) :
    algebraicGamma (u.trans v) n x = algebraicGamma v n (algebraicGamma u n x) := …
```

**theorem** `F1Rede.BosonicSectors.algebraicGamma_inverse` (proof elided · prova elidida)

```lean
theorem algebraicGamma_inverse (u : H1 ≃ₗᵢ[ℂ] H1) (n : ℕ) (x : Algebraic n) :
    algebraicGamma u.symm n (algebraicGamma u n x) = x := …
```

**abbrev** `F1Rede.BosonicSectors.TensorHilbert`

```lean
abbrev TensorHilbert (n : ℕ) := Completion (Algebraic n)
```

**def** `F1Rede.BosonicSectors.tensorGamma`

```lean
def tensorGamma (u : H1 ≃ₗᵢ[ℂ] H1) (n : ℕ) : TensorHilbert n ≃ₗᵢ[ℂ] TensorHilbert n :=
  completionEquiv (algebraicGamma u n)
```

**theorem** `F1Rede.BosonicSectors.tensorGamma_coe` (proof elided · prova elidida)

```lean
@[simp] theorem tensorGamma_coe (u : H1 ≃ₗᵢ[ℂ] H1) (n : ℕ) (x : Algebraic n) :
    tensorGamma u n (x : TensorHilbert n) = (algebraicGamma u n x : TensorHilbert n) := …
```

**def** `F1Rede.BosonicSectors.pureCompleted`

```lean
def pureCompleted (n : ℕ) (x : H1) : TensorHilbert n := pureAlgebraic x n
```

**def** `F1Rede.BosonicSectors.algebraicSymmetricSpan`

```lean
def algebraicSymmetricSpan (n : ℕ) : Submodule ℂ (TensorHilbert n) :=
  Submodule.span ℂ (Set.range (pureCompleted n))
```

**def** `F1Rede.BosonicSectors.symmetricSpace`

> Symmetric tensors are constructed as the closed span of diagonal tensor
> powers. No assumed symmetry, density, or unitary action is a field of a contract.

```lean
def symmetricSpace (n : ℕ) : Submodule ℂ (TensorHilbert n) :=
  (algebraicSymmetricSpan n).topologicalClosure
```

**abbrev** `F1Rede.BosonicSectors.Sector`

```lean
abbrev Sector (n : ℕ) := symmetricSpace n
```

**instance** `F1Rede.BosonicSectors.sectorComplete`

```lean
instance sectorComplete (n : ℕ) : CompleteSpace (Sector n) :=
  (algebraicSymmetricSpan n).isClosed_topologicalClosure.completeSpace_coe
```

**theorem** `F1Rede.BosonicSectors.pureCompleted_mem` (proof elided · prova elidida)

```lean
theorem pureCompleted_mem (n : ℕ) (x : H1) : pureCompleted n x ∈ symmetricSpace n := …
```

**def** `F1Rede.BosonicSectors.pureTensor`

```lean
def pureTensor (n : ℕ) (x : H1) : Sector n := ⟨pureCompleted n x, pureCompleted_mem n x⟩
```

**theorem** `F1Rede.BosonicSectors.pureTensor_norm` (proof elided · prova elidida)

```lean
@[simp] theorem pureTensor_norm (n : ℕ) (x : H1) : ‖pureTensor n x‖ = ‖x‖ ^ n := …
```

**theorem** `F1Rede.BosonicSectors.sector_nontrivial` (proof elided · prova elidida)

```lean
theorem sector_nontrivial (n : ℕ) : Nontrivial (Sector n) := …
```

**theorem** `F1Rede.BosonicSectors.tensorGamma_pure` (proof elided · prova elidida)

```lean
theorem tensorGamma_pure (u : H1 ≃ₗᵢ[ℂ] H1) (n : ℕ) (x : H1) :
    tensorGamma u n (pureCompleted n x) = pureCompleted n (u x) := …
```

**theorem** `F1Rede.BosonicSectors.tensorGamma_mem` (proof elided · prova elidida)

```lean
theorem tensorGamma_mem (u : H1 ≃ₗᵢ[ℂ] H1) (n : ℕ) {x : TensorHilbert n}
    (hx : x ∈ symmetricSpace n) : tensorGamma u n x ∈ symmetricSpace n := …
```

**theorem** `F1Rede.BosonicSectors.tensorGamma_inverse` (proof elided · prova elidida)

```lean
theorem tensorGamma_inverse (u : H1 ≃ₗᵢ[ℂ] H1) (n : ℕ) (x : TensorHilbert n) :
    tensorGamma u.symm n (tensorGamma u n x) = x := …
```

**def** `F1Rede.BosonicSectors.gammaSector`

```lean
def gammaSector (u : H1 ≃ₗᵢ[ℂ] H1) (n : ℕ) : Sector n ≃ₗᵢ[ℂ] Sector n where
  toFun x := ⟨tensorGamma u n x, tensorGamma_mem u n x.property⟩
  invFun x := ⟨tensorGamma u.symm n x, tensorGamma_mem u.symm n x.property⟩
  left_inv x := by apply Subtype.ext; exact tensorGamma_inverse u n x
  right_inv x := by apply Subtype.ext; simpa using tensorGamma_inverse u.symm n (x : TensorHilbert n)
  map_add' x y := by apply Subtype.ext; exact (tensorGamma u n).map_add x y
  map_smul' c x := by apply Subtype.ext; exact (tensorGamma u n).map_smul c x
  norm_map' x := (tensorGamma u n).norm_map x
```

**theorem** `F1Rede.BosonicSectors.gammaSector_pure` (proof elided · prova elidida)

```lean
@[simp] theorem gammaSector_pure (u : H1 ≃ₗᵢ[ℂ] H1) (n : ℕ) (x : H1) :
    gammaSector u n (pureTensor n x) = pureTensor n (u x) := …
```

**theorem** `F1Rede.BosonicSectors.tensorGamma_trans` (proof elided · prova elidida)

```lean
theorem tensorGamma_trans (u v : H1 ≃ₗᵢ[ℂ] H1) (n : ℕ) (x : TensorHilbert n) :
    tensorGamma (u.trans v) n x = tensorGamma v n (tensorGamma u n x) := …
```

**theorem** `F1Rede.BosonicSectors.gammaSector_trans` (proof elided · prova elidida)

```lean
theorem gammaSector_trans (u v : H1 ≃ₗᵢ[ℂ] H1) (n : ℕ) :
    gammaSector (u.trans v) n = (gammaSector u n).trans (gammaSector v n) := …
```

**theorem** `F1Rede.BosonicSectors.gammaSector_refl` (proof elided · prova elidida)

```lean
theorem gammaSector_refl (n : ℕ) : gammaSector (.refl ℂ H1) n = .refl ℂ (Sector n) := …
```

**def** `F1Rede.BosonicSectors.vacuumSector`

```lean
def vacuumSector : Sector 0 := pureTensor 0 (0 : H1)
```

**theorem** `F1Rede.BosonicSectors.vacuumSector_norm` (proof elided · prova elidida)

```lean
@[simp] theorem vacuumSector_norm : ‖vacuumSector‖ = 1 := …
```

**theorem** `F1Rede.BosonicSectors.gammaSector_vacuum` (proof elided · prova elidida)

```lean
@[simp] theorem gammaSector_vacuum (u : H1 ≃ₗᵢ[ℂ] H1) :
    gammaSector u 0 vacuumSector = vacuumSector := …
```

**def** `F1Rede.BosonicSectors.oneParticleEmbedding`

```lean
def oneParticleEmbedding : H1 →ₗᵢ[ℂ] Sector 1 where
  toFun x := pureTensor 1 x
  map_add' x y := by
    apply Subtype.ext
    change (Completion.toComplₗᵢ (𝕜 := ℂ)) ((x+y) ⊗ₜ[ℂ] (1:ℂ)) =
      (Completion.toComplₗᵢ (𝕜 := ℂ)) (x ⊗ₜ[ℂ] (1:ℂ)) +
      (Completion.toComplₗᵢ (𝕜 := ℂ)) (y ⊗ₜ[ℂ] (1:ℂ))
    rw [TensorProduct.add_tmul, map_add]
  map_smul' c x := by
    apply Subtype.ext
    change (Completion.toComplₗᵢ (𝕜 := ℂ)) ((c • x) ⊗ₜ[ℂ] (1:ℂ)) =
      c • (Completion.toComplₗᵢ (𝕜 := ℂ)) (x ⊗ₜ[ℂ] (1:ℂ))
    rw [← TensorProduct.smul_tmul', map_smul]
  norm_map' x := by exact (pureTensor_norm 1 x).trans (pow_one _)
```

**theorem** `F1Rede.BosonicSectors.gammaSector_oneParticle` (proof elided · prova elidida)

```lean
theorem gammaSector_oneParticle (u : H1 ≃ₗᵢ[ℂ] H1) (x : H1) :
    gammaSector u 1 (oneParticleEmbedding x) = oneParticleEmbedding (u x) := …
```

### `TGLExt.F1Fecho394.BosonicTwoParticle` · v393 · 25 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/BosonicTwoParticle.lean)

> Concrete first bosonic sector on the canonical v392 H1. The algebraic tensor
> product is completed, and the two-particle space is the closed fixed subspace
> of the flip. Unitaries act by the completed tensor square, restricted to that
> subspace. This constructs an actual sector, not a FockCertificate, Weyl net,
> Maxwell field, or general second-quantization theorem.

**def** `F1Rede.BosonicTwoParticle.completionEquiv`

```lean
def completionEquiv (u : E ≃ₗᵢ[ℂ] F) : Completion E ≃ₗᵢ[ℂ] Completion F :=
  u.toLinearEquiv.extendOfIsometry
    (Completion.toComplₗᵢ (𝕜 := ℂ) (E := E)).toLinearMap
    (Completion.toComplₗᵢ (𝕜 := ℂ) (E := F)).toLinearMap
    Completion.denseRange_coe Completion.denseRange_coe
    (fun x => by simp)
```

**theorem** `F1Rede.BosonicTwoParticle.completionEquiv_coe` (proof elided · prova elidida)

```lean
@[simp] theorem completionEquiv_coe (u : E ≃ₗᵢ[ℂ] F) (x : E) :
    completionEquiv u (x : Completion E) = (u x : Completion F) := …
```

**abbrev** `F1Rede.BosonicTwoParticle.AlgebraicTwo`

```lean
abbrev AlgebraicTwo := H1 ⊗[ℂ] H1
```

**abbrev** `F1Rede.BosonicTwoParticle.CompletedTwo`

```lean
abbrev CompletedTwo := Completion AlgebraicTwo
```

**def** `F1Rede.BosonicTwoParticle.flip`

```lean
def flip : CompletedTwo ≃ₗᵢ[ℂ] CompletedTwo :=
  completionEquiv (TensorProduct.commIsometry ℂ H1 H1)
```

**theorem** `F1Rede.BosonicTwoParticle.flip_coe` (proof elided · prova elidida)

```lean
@[simp] theorem flip_coe (x : AlgebraicTwo) :
    flip (x : CompletedTwo) = (TensorProduct.comm ℂ H1 H1 x : CompletedTwo) := …
```

**theorem** `F1Rede.BosonicTwoParticle.flip_flip` (proof elided · prova elidida)

```lean
@[simp] theorem flip_flip (x : CompletedTwo) : flip (flip x) = x := …
```

**def** `F1Rede.BosonicTwoParticle.symmetricSector`

```lean
def symmetricSector : Submodule ℂ CompletedTwo where
  carrier := {x | flip x = x}
  zero_mem' := by simp
  add_mem' := by intro x y hx hy; simp only [Set.mem_setOf_eq] at *; simp [hx, hy]
  smul_mem' := by intro c x hx; simp only [Set.mem_setOf_eq] at *; simp [hx]
```

**theorem** `F1Rede.BosonicTwoParticle.mem_symmetricSector` (proof elided · prova elidida)

```lean
@[simp] theorem mem_symmetricSector (x : CompletedTwo) :
    x ∈ symmetricSector ↔ flip x = x := …
```

**theorem** `F1Rede.BosonicTwoParticle.symmetricSector_closed` (proof elided · prova elidida)

```lean
theorem symmetricSector_closed : IsClosed (symmetricSector : Set CompletedTwo) := …
```

**instance** `(instance)`

```lean
instance : CompleteSpace symmetricSector :=
  symmetricSector_closed.completeSpace_coe
```

**def** `F1Rede.BosonicTwoParticle.pair`

```lean
def pair (x : H1) : symmetricSector :=
  ⟨((x ⊗ₜ[ℂ] x : AlgebraicTwo) : CompletedTwo), by simp⟩
```

**theorem** `F1Rede.BosonicTwoParticle.pair_norm` (proof elided · prova elidida)

```lean
@[simp] theorem pair_norm (x : H1) : ‖pair x‖ = ‖x‖ * ‖x‖ := …
```

**theorem** `F1Rede.BosonicTwoParticle.pair_ne_zero` (proof elided · prova elidida)

```lean
theorem pair_ne_zero {x : H1} (hx : x ≠ 0) : pair x ≠ 0 := …
```

**theorem** `F1Rede.BosonicTwoParticle.symmetricSector_nontrivial` (proof elided · prova elidida)

```lean
theorem symmetricSector_nontrivial : Nontrivial symmetricSector := …
```

**def** `F1Rede.BosonicTwoParticle.tensorSquare`

```lean
def tensorSquare (u : H1 ≃ₗᵢ[ℂ] H1) : CompletedTwo ≃ₗᵢ[ℂ] CompletedTwo :=
  completionEquiv (TensorProduct.congrIsometry u u)
```

**theorem** `F1Rede.BosonicTwoParticle.tensorSquare_coe` (proof elided · prova elidida)

```lean
@[simp] theorem tensorSquare_coe (u : H1 ≃ₗᵢ[ℂ] H1) (x : AlgebraicTwo) :
    tensorSquare u (x : CompletedTwo) =
      (TensorProduct.congr u.toLinearEquiv u.toLinearEquiv x : CompletedTwo) := …
```

**theorem** `F1Rede.BosonicTwoParticle.tensorSquare_flip` (proof elided · prova elidida)

```lean
theorem tensorSquare_flip (u : H1 ≃ₗᵢ[ℂ] H1) (x : CompletedTwo) :
    tensorSquare u (flip x) = flip (tensorSquare u x) := …
```

**theorem** `F1Rede.BosonicTwoParticle.tensorSquare_mem` (proof elided · prova elidida)

```lean
theorem tensorSquare_mem (u : H1 ≃ₗᵢ[ℂ] H1) {x : CompletedTwo}
    (hx : x ∈ symmetricSector) : tensorSquare u x ∈ symmetricSector := …
```

**theorem** `F1Rede.BosonicTwoParticle.tensorSquare_inverse` (proof elided · prova elidida)

```lean
theorem tensorSquare_inverse (u : H1 ≃ₗᵢ[ℂ] H1) (x : CompletedTwo) :
    tensorSquare u.symm (tensorSquare u x) = x := …
```

**def** `F1Rede.BosonicTwoParticle.gammaTwo`

```lean
def gammaTwo (u : H1 ≃ₗᵢ[ℂ] H1) : symmetricSector ≃ₗᵢ[ℂ] symmetricSector where
  toFun x := ⟨tensorSquare u x, tensorSquare_mem u x.property⟩
  invFun x := ⟨tensorSquare u.symm x, tensorSquare_mem u.symm x.property⟩
  left_inv x := by apply Subtype.ext; exact tensorSquare_inverse u x
  right_inv x := by apply Subtype.ext; simpa using tensorSquare_inverse u.symm (x : CompletedTwo)
  map_add' x y := by apply Subtype.ext; exact (tensorSquare u).map_add x y
  map_smul' c x := by apply Subtype.ext; exact (tensorSquare u).map_smul c x
  norm_map' x := (tensorSquare u).norm_map x
```

**theorem** `F1Rede.BosonicTwoParticle.gammaTwo_pair` (proof elided · prova elidida)

```lean
@[simp] theorem gammaTwo_pair (u : H1 ≃ₗᵢ[ℂ] H1) (x : H1) :
    gammaTwo u (pair x) = pair (u x) := …
```

**theorem** `F1Rede.BosonicTwoParticle.tensorSquare_trans` (proof elided · prova elidida)

```lean
theorem tensorSquare_trans (u v : H1 ≃ₗᵢ[ℂ] H1) (x : CompletedTwo) :
    tensorSquare (u.trans v) x = tensorSquare v (tensorSquare u x) := …
```

**theorem** `F1Rede.BosonicTwoParticle.gammaTwo_trans` (proof elided · prova elidida)

```lean
theorem gammaTwo_trans (u v : H1 ≃ₗᵢ[ℂ] H1) :
    gammaTwo (u.trans v) = (gammaTwo u).trans (gammaTwo v) := …
```

**theorem** `F1Rede.BosonicTwoParticle.gammaTwo_refl` (proof elided · prova elidida)

```lean
theorem gammaTwo_refl : gammaTwo (.refl ℂ H1) = .refl ℂ symmetricSector := …
```

### `TGLExt.F1Fecho394.BoundedBosonicGammaR2` · v393 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/BoundedBosonicGammaR2.lean)

> Bounded second quantization of contractions on the SAME canonical sectors.
> The algebraic tensor action is extended by continuity, restricted to the
> constructed symmetric sectors, and then summed in the existing Fock space.

**def** `F1Fecho.BoundedGamma.algebraic`

```lean
def algebraic (A : H1 →L[ℂ] H1) : (n : ℕ) → Algebraic n →L[ℂ] Algebraic n
  | 0 => ContinuousLinearMap.id ℂ ℂ
  | n+1 => BoundedTensor.mapCLM A (algebraic A n)
```

**theorem** `F1Fecho.BoundedGamma.algebraic_bound` (proof elided · prova elidida)

```lean
theorem algebraic_bound (A : H1 →L[ℂ] H1) (n : ℕ) (x : Algebraic n) :
    ‖algebraic A n x‖ ≤ ‖A‖^n * ‖x‖ := …
```

**theorem** `F1Fecho.BoundedGamma.algebraic_pure` (proof elided · prova elidida)

```lean
theorem algebraic_pure (A : H1 →L[ℂ] H1) (n : ℕ) (x : H1) :
    algebraic A n (pureAlgebraic x n) = pureAlgebraic (A x) n := …
```

**def** `F1Fecho.BoundedGamma.tensor`

```lean
def tensor (A : H1 →L[ℂ] H1) (n : ℕ) : TensorHilbert n →L[ℂ] TensorHilbert n :=
  ((Completion.toComplL : Algebraic n →L[ℂ] TensorHilbert n).comp (algebraic A n)).extend
    (Completion.toComplL : Algebraic n →L[ℂ] TensorHilbert n)
```

**theorem** `F1Fecho.BoundedGamma.tensor_coe` (proof elided · prova elidida)

```lean
@[simp] theorem tensor_coe (A : H1 →L[ℂ] H1) (n : ℕ) (x : Algebraic n) :
    tensor A n (x : TensorHilbert n) = (algebraic A n x : TensorHilbert n) := …
```

**theorem** `F1Fecho.BoundedGamma.tensor_bound` (proof elided · prova elidida)

```lean
theorem tensor_bound (A : H1 →L[ℂ] H1) (n : ℕ) (x : TensorHilbert n) :
    ‖tensor A n x‖ ≤ ‖A‖^n * ‖x‖ := …
```

**theorem** `F1Fecho.BoundedGamma.tensor_pure` (proof elided · prova elidida)

```lean
theorem tensor_pure (A : H1 →L[ℂ] H1) (n : ℕ) (x : H1) :
    tensor A n (pureCompleted n x) = pureCompleted n (A x) := …
```

**theorem** `F1Fecho.BoundedGamma.tensor_mem` (proof elided · prova elidida)

```lean
theorem tensor_mem (A : H1 →L[ℂ] H1) (n : ℕ) {x : TensorHilbert n}
    (hx : x ∈ symmetricSpace n) : tensor A n x ∈ symmetricSpace n := …
```

**def** `F1Fecho.BoundedGamma.sector`

```lean
def sector (A : H1 →L[ℂ] H1) (n : ℕ) : Sector n →L[ℂ] Sector n :=
  ((tensor A n).comp (symmetricSpace n).subtypeL).codRestrict
    (symmetricSpace n) (fun x => tensor_mem A n x.property)
```

**theorem** `F1Fecho.BoundedGamma.sector_pure` (proof elided · prova elidida)

```lean
@[simp] theorem sector_pure (A : H1 →L[ℂ] H1) (n : ℕ) (x : H1) :
    sector A n (pureTensor n x) = pureTensor n (A x) := …
```

**theorem** `F1Fecho.BoundedGamma.sector_bound` (proof elided · prova elidida)

```lean
theorem sector_bound (A : H1 →L[ℂ] H1) (n : ℕ) (x : Sector n) :
    ‖sector A n x‖ ≤ ‖A‖^n * ‖x‖ := …
```

**theorem** `F1Fecho.BoundedGamma.sector_contraction` (proof elided · prova elidida)

```lean
theorem sector_contraction (A : H1 →L[ℂ] H1) (hA : ‖A‖ ≤ 1) (n : ℕ) (x : Sector n) :
    ‖sector A n x‖ ≤ ‖x‖ := …
```

**def** `F1Fecho.BoundedGamma.gammaFun`

```lean
def gammaFun (A : H1 →L[ℂ] H1) (hA : ‖A‖ ≤ 1) (x : F) : F :=
  ⟨fun n => sector A n (x n), Memℓp.mono (lp.memℓp x).norm
    (fun n => by simpa using sector_contraction A hA n (x n))⟩
```

**def** `F1Fecho.BoundedGamma.gamma`

```lean
def gamma (A : H1 →L[ℂ] H1) (hA : ‖A‖ ≤ 1) : F →L[ℂ] F :=
  ({ toFun := gammaFun A hA
     map_add' x y := by apply lp.ext; funext n; exact (sector A n).map_add (x n) (y n)
     map_smul' c x := by apply lp.ext; funext n; exact (sector A n).map_smul c (x n) } : F →ₗ[ℂ] F).mkContinuous
    1 (fun x => by simpa using (lp.norm_mono (by norm_num : (2:ℝ≥0∞) ≠ 0)
      (fun n => sector_contraction A hA n (x n))))
```

**theorem** `F1Fecho.BoundedGamma.gamma_apply` (proof elided · prova elidida)

```lean
@[simp] theorem gamma_apply (A : H1 →L[ℂ] H1) (hA : ‖A‖ ≤ 1) (x : F) (n : ℕ) :
    gamma A hA x n = sector A n (x n) := …
```

**theorem** `F1Fecho.BoundedGamma.gamma_norm_le` (proof elided · prova elidida)

```lean
theorem gamma_norm_le (A : H1 →L[ℂ] H1) (hA : ‖A‖ ≤ 1) : ‖gamma A hA‖ ≤ 1 := …
```

**theorem** `F1Fecho.BoundedGamma.gamma_exponential` (proof elided · prova elidida)

```lean
theorem gamma_exponential (A : H1 →L[ℂ] H1) (hA : ‖A‖ ≤ 1) (x : H1) :
    gamma A hA (exponential x) = exponential (A x) := …
```

**theorem** `F1Fecho.BoundedGamma.gamma_vacuum` (proof elided · prova elidida)

```lean
theorem gamma_vacuum (A : H1 →L[ℂ] H1) (hA : ‖A‖ ≤ 1) : gamma A hA vacuum = vacuum := …
```

### `TGLExt.F1Fecho394.BoundedGammaPropertiesR2` · v393 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/BoundedGammaPropertiesR2.lean)

> Functorial, adjoint and density properties of the constructed bounded
> second quantization on the unchanged canonical Fock.

**theorem** `F1Fecho.BoundedGamma.gamma_commute` (proof elided · prova elidida)

```lean
theorem gamma_commute (A B : H1 →L[ℂ] H1) (hA : ‖A‖ ≤ 1) (hB : ‖B‖ ≤ 1)
    (hc : A * B = B * A) : gamma A hA * gamma B hB = gamma B hB * gamma A hA := …
```

**theorem** `F1Fecho.BoundedGamma.gamma_selfadjoint` (proof elided · prova elidida)

```lean
theorem gamma_selfadjoint (A : H1 →L[ℂ] H1) (hA : ‖A‖ ≤ 1)
    (hs : IsSelfAdjoint A) : IsSelfAdjoint (gamma A hA) := …
```

**theorem** `F1Fecho.BoundedGamma.gamma_denseRange` (proof elided · prova elidida)

```lean
theorem gamma_denseRange (A : H1 →L[ℂ] H1) (hA : ‖A‖ ≤ 1)
    (hd : DenseRange A) : DenseRange (gamma A hA) := …
```

**theorem** `F1Fecho.BoundedGamma.gamma_injective` (proof elided · prova elidida)

```lean
theorem gamma_injective (A : H1 →L[ℂ] H1) (hA : ‖A‖ ≤ 1)
    (hs : IsSelfAdjoint A) (hd : DenseRange A) : Function.Injective (gamma A hA) := …
```

### `TGLExt.F1Fecho394.BoundedGraphSelfAdjointR4` · v393 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/BoundedGraphSelfAdjointR4.lean)

> A maximality criterion from an actual bounded parametrization of a graph.
> No self-adjoint extension, resolvent estimate, or surjectivity is assumed.
> The proof uses the orthogonal projection of the L2 product graph.

**theorem** `F1Fecho.BoundedGraphSelfAdjoint.clm_pairing` (proof elided · prova elidida)

```lean
private theorem clm_pairing (A : H →L[ℂ] H) (hA : IsSelfAdjoint A) (x y : H) :
    inner ℂ (A x) y = inner ℂ x (A y) := …
```

**theorem** `F1Fecho.BoundedGraphSelfAdjoint.bounded_pair_zero` (proof elided · prova elidida)

```lean
private theorem bounded_pair_zero (A B : H →L[ℂ] H)
    (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B)
    (hAB : A * B = B * A) (hAi : Function.Injective A)
    (u v : H) (h0 : A u + B v = 0) (h1 : A v = B u) : u=0 ∧ v=0 := …
```

**theorem** `F1Fecho.BoundedGraphSelfAdjoint.graph_constraint` (proof elided · prova elidida)

```lean
private theorem graph_constraint (G : H →ₗ.[ℂ] H)
    (hs : G.IsFormalAdjoint G) (A B : H →L[ℂ] H)
    (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B)
    (hgraph : ∀ x : H, (A x,B x) ∈ G.graph)
    (p : H × H) (hp : p ∈ G.graph) : A p.2 = B p.1 := …
```

**theorem** `F1Fecho.BoundedGraphSelfAdjoint.adjoint_constraint` (proof elided · prova elidida)

```lean
private theorem adjoint_constraint (G : H →ₗ.[ℂ] H)
    (hd : Dense (G.domain : Set H)) (A B : H →L[ℂ] H)
    (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B)
    (hgraph : ∀ x : H, (A x,B x) ∈ G.graph)
    (p : H × H) (hp : p ∈ G.adjoint.graph) : A p.2 = B p.1 := …
```

**theorem** `F1Fecho.BoundedGraphSelfAdjoint.adjoint_graph_le_of_bounded_pair` (proof elided · prova elidida)

```lean
theorem adjoint_graph_le_of_bounded_pair (G : H →ₗ.[ℂ] H)
    (hc : G.IsClosed) (hs : G.IsFormalAdjoint G)
    (hd : Dense (G.domain : Set H)) (A B : H →L[ℂ] H)
    (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B)
    (hAB : A * B = B * A) (hAi : Function.Injective A)
    (hgraph : ∀ x : H, (A x,B x) ∈ G.graph) :
    G.adjoint.graph ≤ G.graph := …
```

**theorem** `F1Fecho.BoundedGraphSelfAdjoint.selfAdjoint_of_bounded_pair` (proof elided · prova elidida)

```lean
theorem selfAdjoint_of_bounded_pair (G : H →ₗ.[ℂ] H)
    (hc : G.IsClosed) (hs : G.IsFormalAdjoint G)
    (hd : Dense (G.domain : Set H)) (A B : H →L[ℂ] H)
    (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B)
    (hAB : A * B = B * A) (hAi : Function.Injective A)
    (hgraph : ∀ x : H, (A x,B x) ∈ G.graph) : IsSelfAdjoint G := …
```

### `TGLExt.F1Fecho394.BoundedPairResolventEquationR2` · v393 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/BoundedPairResolventEquationR2.lean)

> A resolvent equation from bounded graph parameters. In particular this
> uses A²+B², without incorrectly imposing A²+B²=1 after second quantization.

**theorem** `F1Fecho.BoundedPairResolvent.domain_relation` (proof elided · prova elidida)

```lean
theorem domain_relation (x:G.domain) : A (G x)=B (x:H) := …
```

**theorem** `F1Fecho.BoundedPairResolvent.equation` (proof elided · prova elidida)

```lean
theorem equation (hAB:A*B=B*A) :
    (A*A+B*B)*selfadjointSquareResolvent G hs=A*A := …
```

### `TGLExt.F1Fecho394.BoundedScalarGrowthR2` · v393 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/BoundedScalarGrowthR2.lean)

> A bounded scalar orbit cannot have a nonzero real exponential growth
> rate. Used to eliminate adjoint deficiency vectors of a unitary generator.

**theorem** `F1Fecho.DeficiencyCriterion.bounded_growth_zero` (proof elided · prova elidida)

```lean
theorem bounded_growth_zero (f : ℝ → ℂ) (a C : ℝ) (ha : a ≠ 0)
    (hd : ∀ t : ℝ, HasDerivAt f ((a:ℂ)*f t) t)
    (hb : ∀ t : ℝ, ‖f t‖ ≤ C) : f 0=0 := …
```

### `TGLExt.F1Fecho394.BoundedTensorMapR2` · v393 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/BoundedTensorMapR2.lean)

> A bounded tensor map on the existing algebraic Hilbert tensor product.
> The operator norm estimate is proved from a finite-dimensional second factor
> and an orthonormal expansion. No tensor continuity premise is assumed.

**theorem** `F1Fecho.BoundedTensor.norm_sum_tmul_sq` (proof elided · prova elidida)

```lean
theorem norm_sum_tmul_sq {I : Type*} [Fintype I]
    (v : I → E) (e : I → F) (he : Orthonormal ℂ e) :
    ‖∑ i, v i ⊗ₜ[ℂ] e i‖^2 = ∑ i, ‖v i‖^2 := …
```

**theorem** `F1Fecho.BoundedTensor.norm_map_first_le` (proof elided · prova elidida)

```lean
theorem norm_map_first_le (A : E →L[ℂ] G) (x : E ⊗[ℂ] F) :
    ‖TensorProduct.map A.toLinearMap (LinearMap.id : F →ₗ[ℂ] F) x‖ ≤ ‖A‖ * ‖x‖ := …
```

**theorem** `F1Fecho.BoundedTensor.norm_map_second_le` (proof elided · prova elidida)

```lean
theorem norm_map_second_le (B : F →L[ℂ] H) (x : E ⊗[ℂ] F) :
    ‖TensorProduct.map (LinearMap.id : E →ₗ[ℂ] E) B.toLinearMap x‖ ≤ ‖B‖ * ‖x‖ := …
```

**theorem** `F1Fecho.BoundedTensor.norm_map_le` (proof elided · prova elidida)

```lean
theorem norm_map_le (A : E →L[ℂ] G) (B : F →L[ℂ] H) (x : E ⊗[ℂ] F) :
    ‖TensorProduct.map A.toLinearMap B.toLinearMap x‖ ≤ (‖A‖ * ‖B‖) * ‖x‖ := …
```

**def** `F1Fecho.BoundedTensor.mapCLM`

```lean
def mapCLM (A : E →L[ℂ] G) (B : F →L[ℂ] H) : E ⊗[ℂ] F →L[ℂ] G ⊗[ℂ] H :=
  (TensorProduct.map A.toLinearMap B.toLinearMap).mkContinuous (‖A‖*‖B‖) (norm_map_le A B)
```

**theorem** `F1Fecho.BoundedTensor.mapCLM_tmul` (proof elided · prova elidida)

```lean
theorem mapCLM_tmul (A : E →L[ℂ] G) (B : F →L[ℂ] H) (x : E) (y : F) :
    mapCLM A B (x ⊗ₜ[ℂ] y) = A x ⊗ₜ[ℂ] B y := …
```

**theorem** `F1Fecho.BoundedTensor.mapCLM_norm_le` (proof elided · prova elidida)

```lean
theorem mapCLM_norm_le (A : E →L[ℂ] G) (B : F →L[ℂ] H) :
    ‖mapCLM A B‖ ≤ ‖A‖*‖B‖ := …
```

### `TGLExt.F1Fecho394.BoundedWeakAnalyticR6` · v393 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/BoundedWeakAnalyticR6.lean)

> A uniformly bounded operator family is weakly analytic if all coefficients
> on a total family are analytic. Closure follows from a uniform coefficient
> estimate, not from a new analyticity premise for arbitrary vectors.

**theorem** `F1Fecho.BoundedWeakAnalytic.coefficient_uniform_left` (proof elided · prova elidida)

```lean
theorem coefficient_uniform_left (B : ℂ → H →L[ℂ] H) (U : Set ℂ)
    (hB : ∀ z ∈ U, ‖B z‖ ≤ 1) (v : H) (u : ℕ → H) (x : H)
    (hu : Tendsto u atTop (𝓝 x)) :
    TendstoUniformlyOn (fun n z => inner ℂ (u n) (B z v))
      (fun z => inner ℂ x (B z v)) atTop U := …
```

**theorem** `F1Fecho.BoundedWeakAnalytic.coefficient_uniform_right` (proof elided · prova elidida)

```lean
theorem coefficient_uniform_right (B : ℂ → H →L[ℂ] H) (U : Set ℂ)
    (hB : ∀ z ∈ U, ‖B z‖ ≤ 1) (v : H) (u : ℕ → H) (x : H)
    (hu : Tendsto u atTop (𝓝 x)) :
    TendstoUniformlyOn (fun n z => inner ℂ v (B z (u n)))
      (fun z => inner ℂ v (B z x)) atTop U := …
```

**theorem** `F1Fecho.BoundedWeakAnalytic.closed_left` (proof elided · prova elidida)

```lean
theorem closed_left (B : ℂ → H →L[ℂ] H) (U : Set ℂ) (hU : IsOpen U)
    (hB : ∀ z ∈ closure U, ‖B z‖ ≤ 1) (y : H) :
    IsClosed {x | DiffContOnCl ℂ (fun z => inner ℂ x (B z y)) U} := …
```

**theorem** `F1Fecho.BoundedWeakAnalytic.closed_right` (proof elided · prova elidida)

```lean
theorem closed_right (B : ℂ → H →L[ℂ] H) (U : Set ℂ) (hU : IsOpen U)
    (hB : ∀ z ∈ closure U, ‖B z‖ ≤ 1) (y : H) :
    IsClosed {x | DiffContOnCl ℂ (fun z => inner ℂ y (B z x)) U} := …
```

**theorem** `F1Fecho.BoundedWeakAnalytic.of_total` (proof elided · prova elidida)

```lean
theorem of_total {I : Type*} (e : I → H)
    (he : (Submodule.span ℂ (range e)).topologicalClosure = ⊤)
    (B : ℂ → H →L[ℂ] H) (U : Set ℂ) (hU : IsOpen U)
    (hB : ∀ z ∈ closure U, ‖B z‖ ≤ 1)
    (ha : ∀ i j, DiffContOnCl ℂ (fun z => inner ℂ (e i) (B z (e j))) U) :
    ∀ x y : H, DiffContOnCl ℂ (fun z => inner ℂ x (B z y)) U := …
```

### `TGLExt.F1Fecho394.CFCIntertwiningR3` · v393 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CFCIntertwiningR3.lean)

> Continuous functional calculus respects bounded intertwiners between
> selfadjoint operators on possibly different Hilbert spaces.

**theorem** `F1Fecho.ContinuousIntertwining.cfc_intertwine` (proof elided · prova elidida)

```lean
theorem cfc_intertwine (A:H→L[ℂ]H) (B:K→L[ℂ]K)
    (hA:IsSelfAdjoint A) (hB:IsSelfAdjoint B) (V:H→L[ℂ]K)
    (hV:V.comp A=B.comp V) (f:ℂ→ℂ) (hf:Continuous f) :
    V.comp (cfc f A)=(cfc f B).comp V := …
```

### `TGLExt.F1Fecho394.CanonicalFockAntiAssemblyR4` · v393 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockAntiAssemblyR4.lean)

> The three antiunitary fields are now paid by the concrete Gamma(Jcandidate).
> The remaining analytic fields stay explicit; this is not an inhabitant of the
> whole FockCertificate, nor a Tomita/KMS identification from kinematics alone.

**structure** `F1Fecho.Antilinear.RemainingAnalyticInput`

```lean
structure RemainingAnalyticInput (L : LightOneParticle) where
  /-- a condição espectral é preservada pela segunda quantização [KNOWN]. -/
  Γ_positive : OneParticlePositiveEnergy →
    ∀ a ∈ forwardCone, ∀ ψ : F, ∃ G : ℂ → ℂ, DiffContOnCl ℂ G upperHalf ∧
      (∃ M : ℝ, ∀ z : ℂ, 0 ≤ z.im → ‖G z‖ ≤ M) ∧ (∀ t : ℝ, G t = ⟪ψ, F1Rede.BosonicFock.gamma (U1 (t • a)) ψ⟫_ℂ)
  /-- sem espectro pontual em uma partícula ⟹ só o vácuo é fixo no Fock [KNOWN; demonstração escrita da
      bancada, DIAMANTE_MODULAR 16/09, por Fubini]. -/
  Γ_no_fixed : ∀ u : ℝ → (H1 ≃ₗᵢ[ℂ] H1),
    u 0 = LinearIsometryEquiv.refl ℂ H1 → (∀ s t, u (s + t) = (u t).trans (u s)) →
    (∀ ξ, Continuous (fun s => u s ξ)) →
    (∀ f : H1, (∀ l : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧ u l f = c • f) → f = 0) →
    ∀ ψ : F, (∀ l : ℝ, F1Rede.BosonicFock.gamma (u l) ψ = ψ) → ψ ∈ (ℂ ∙ F1Rede.BosonicFock.vacuum)
  /-- a álgebra de Weyl de um subespaço real [Araki 1963]. -/
  R : Submodule ℝ H1 → VonNeumannAlgebra F
  R_mono : ∀ K K' : Submodule ℝ H1, K ≤ K' → (R K : Set (F →L[ℂ] F)) ⊆ R K'
  R_local : ∀ K K' : Submodule ℝ H1, (∀ f ∈ K, ∀ g ∈ K', (⟪f, g⟫_ℂ).im = 0) →
    ∀ x ∈ R K, ∀ y ∈ R K', Commute x y
  /-- covariância funtorial: se u leva K em K', Ad F1Rede.BosonicFock.gamma(u) leva R K em R K'. -/
  R_cov : ∀ (u : H1 ≃ₗᵢ[ℂ] H1) (K K' : Submodule ℝ H1), (∀ f, f ∈ K ↔ u f ∈ K') →
    ∀ x : F →L[ℂ] F, x ∈ R K ↔ (F1Rede.BosonicFock.gamma u).conjStarAlgEquiv x ∈ R K'
  /-- Reeh–Schlieder na cunha (K(W) padrão) [Araki 1963; BGL 2002]. -/
  wedge_cyclic : Dense ((Submodule.span ℂ
      ((fun T : F →L[ℂ] F => T F1Rede.BosonicFock.vacuum) '' (R (L.K rightWedge) : Set (F →L[ℂ] F))) : Submodule ℂ F) : Set F)
  wedge_separating : ∀ a ∈ R (L.K rightWedge), (a : F →L[ℂ] F) F1Rede.BosonicFock.vacuum = 0 → a = 0
  wedge_nonabelian : ∃ a ∈ R (L.K rightWedge), ∃ b ∈ R (L.K rightWedge), a * b ≠ b * a
  /-- ★ BISOGNANO–WICHMANN da luz: o boost segundo-quantizado em 2πt satisfaz KMS a β = 1 na cunha
      [Bisognano–Wichmann 1975/76; BGL 2002 + Araki 1963]. -/
  bw_kms : KMSBody (R (L.K rightWedge)) F1Rede.BosonicFock.vacuum (fun t => F1Rede.BosonicFock.gamma (B0 (2 * Real.pi * t))) 1
  /-- a realização analítica de Tomita do par [Tomita–Takesaki]. -/
  tomita : ORDEM016.D6.PairTomitaAnalyticRealizationMeasured
    (R (L.K rightWedge)).toStarSubalgebra F1Rede.BosonicFock.vacuum canonicalFockJ (fun t => F1Rede.BosonicFock.gamma (B0 (-(2 * Real.pi * t))))
  /-- o fluxo modular como automorfismo da cunha (Ad Δ^{it} preserva M) [Tomita–Takesaki]. -/
  flow : ℝ → ((R (L.K rightWedge)).toStarSubalgebra ≃⋆ₐ[ℂ] (R (L.K rightWedge)).toStarSubalgebra)
  flow_zero : flow 0 = StarAlgEquiv.refl
  flow_add : ∀ s t : ℝ, flow (s + t) = (flow s).trans (flow t)
  flow_is_Ad : ∀ (t : ℝ) (a : (R (L.K rightWedge)).toStarSubalgebra),
    ((flow t) a).val = (F1Rede.BosonicFock.gamma (B0 (-(2 * Real.pi * t)))).conjStarAlgEquiv a.val
  /-- o núcleo de Takesaki [Takesaki 1973]. -/
  Core : Type
  [instCR : Ring Core]
  [instCS : StarRing Core]
  [instCA : Algebra ℂ Core]
  embedding : (R (L.K rightWedge)).toStarSubalgebra →⋆ₐ[ℂ] Core
  embedding_injective : Function.Injective embedding
  dualAction : ℝ → (Core ≃⋆ₐ[ℂ] Core)
  dualAction_zero : dualAction 0 = StarAlgEquiv.refl
  dualAction_add : ∀ s t : ℝ, dualAction (s + t) = (dualAction s).trans (dualAction t)
  trace : Core → ENNReal
  trace_zero : trace 0 = 0
  trace_tracial : ∀ x y : Core, trace (x * y) = trace (y * x)
  trace_star : ∀ x : Core, trace (star x) = trace x
  trace_dual_scaling : ∀ (s : ℝ) (x : Core),
    trace ((dualAction s) x) = ENNReal.ofReal (Real.exp (-s)) * trace x
  /-- uma projeção finita não nula do núcleo II_∞, partida em duas metades de traço igual [Connes 1973]. -/
  PF : Core
  PF_sa : star PF = PF
  PF_idem : PF * PF = PF
  PF_ne : PF ≠ 0
  PF_pos : 0 < trace PF
  PF_fin : trace PF < ⊤
  Pp : Core
  Pm : Core
  Pp_sa : star Pp = Pp
  Pp_idem : Pp * Pp = Pp
  Pm_sa : star Pm = Pm
  Pm_idem : Pm * Pm = Pm
  split : Pp + Pm = PF
  orth : Pp * Pm = 0
  t …
```

**def** `F1Fecho.Antilinear.RemainingAnalyticInput.toRemainingFock`

```lean
def RemainingAnalyticInput.toRemainingFock {L : LightOneParticle}
    (A : RemainingAnalyticInput L) : RemainingFockInput L where …
```

**def** `F1Fecho.Antilinear.RemainingAnalyticInput.toCertificate`

```lean
def RemainingAnalyticInput.toCertificate {L : LightOneParticle}
    (A : RemainingAnalyticInput L) : FockCertificate L := A.toRemainingFock.toCertificate
```

**theorem** `F1Fecho.Antilinear.assembled_J_is_concrete` (proof elided · prova elidida)

```lean
theorem assembled_J_is_concrete {L : LightOneParticle} (A : RemainingAnalyticInput L) :
    A.toCertificate.J = canonicalFockJ := …
```

**theorem** `F1Fecho.Antilinear.assembled_J_on_oneParticle` (proof elided · prova elidida)

```lean
theorem assembled_J_on_oneParticle {L : LightOneParticle} (A : RemainingAnalyticInput L)
    (x : H1) : A.toCertificate.J (A.toCertificate.ι x) =
      A.toCertificate.ι (F1Rede.CanonicalWedge.Jcandidate x) := …
```

**theorem** `F1Fecho.Antilinear.assembled_J_involutive` (proof elided · prova elidida)

```lean
theorem assembled_J_involutive {L : LightOneParticle} (A : RemainingAnalyticInput L) :
    Function.Involutive A.toCertificate.J := …
```

**theorem** `F1Fecho.Antilinear.assembled_J_preserves_existing_vacuum` (proof elided · prova elidida)

```lean
theorem assembled_J_preserves_existing_vacuum {L : LightOneParticle}
    (A : RemainingAnalyticInput L) : A.toCertificate.J vacuum = vacuum := …
```

**theorem** `F1Fecho.Antilinear.antiunitary_fragment_inhabited` (proof elided · prova elidida)

> Actual inhabitant of the antiunitary fragment, independent of the remaining
> analytic input record. It acts on exactly F1Rede.BosonicFock.F.

```lean
theorem antiunitary_fragment_inhabited :
    ∃ j : F ≃ₛₗᵢ[starRingEnd ℂ] F,
      Function.Involutive j ∧ j vacuum = vacuum ∧
      (∀ x : H1, j (oneParticle x) = oneParticle (F1Rede.CanonicalWedge.Jcandidate x)) := …
```

### `TGLExt.F1Fecho394.CanonicalFockAssemblyR1` · v393 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockAssemblyR1.lean)

> Concrete wiring, not a claim that the remaining imported fields are inhabited.
> The canonical H1, standard wedge and bosonic Fock are reused without rebuilding.
> Only genuinely remaining Fock fields are inputs. The scalar light-ray net is
> retained as a separately typed construction; no scalar-to-4D identification is
> claimed. Gamma(J) and exponential-vector totality belong to preexisting jobs.
> No new axiom, no physical H3 derivation, no global solution or device equivalence.

**structure** `F1Fecho.NetworkReuse.CanonicalNetInput`

```lean
structure CanonicalNetInput extends LightNetData where
  wedge_glue : toLightNetData.K rightWedge =
    F1Rede.CanonicalWedge.spectralOutput.KWR.toClosedSubmodule.toSubmodule
```

**def** `F1Fecho.NetworkReuse.CanonicalNetInput.toStandardWedge`

```lean
def CanonicalNetInput.toStandardWedge (D : CanonicalNetInput) :
    AuditF13v31.LightNetStandardWedgeDataBGL where
  toLightNetData := D.toLightNetData
  out := F1Rede.CanonicalWedge.spectralOutput
  wedge_glue := D.wedge_glue
```

**theorem** `F1Fecho.NetworkReuse.canonical_wedge_nonzero` (proof elided · prova elidida)

```lean
theorem canonical_wedge_nonzero (D : CanonicalNetInput) :
    ∃ f : H1, f ∈ D.K rightWedge ∧ f ≠ 0 := …
```

**theorem** `F1Fecho.NetworkReuse.zero_wedge_refused` (proof elided · prova elidida)

```lean
theorem zero_wedge_refused (D : CanonicalNetInput) : D.K rightWedge ≠ ⊥ := …
```

**def** `F1Fecho.NetworkReuse.canonicalWedgeInFock`

```lean
def canonicalWedgeInFock : Submodule ℝ F :=
  F1Rede.CanonicalWedge.spectralOutput.KWR.toClosedSubmodule.toSubmodule.map
    (oneParticle.toLinearMap.restrictScalars ℝ)
```

**theorem** `F1Fecho.NetworkReuse.canonicalWedgeInFock_nonzero` (proof elided · prova elidida)

```lean
theorem canonicalWedgeInFock_nonzero :
    ∃ f : F, f ∈ canonicalWedgeInFock ∧ f ≠ 0 := …
```

**theorem** `F1Fecho.NetworkReuse.concrete_kinematics_inhabited` (proof elided · prova elidida)

```lean
theorem concrete_kinematics_inhabited :
    ‖vacuum‖ = 1 ∧ ¬ FiniteDimensional ℂ F := …
```

**theorem** `F1Fecho.NetworkReuse.scalar_halfline_still_nonzero` (proof elided · prova elidida)

```lean
theorem scalar_halfline_still_nonzero (a : ℝ) :
    (F1Rede.LightRay.halfline a).toClosedSubmodule ≠ ⊥ := …
```

**structure** `F1Fecho.NetworkReuse.RemainingFockInput`

> All fields below remain named inputs on the already constructed Fock.
> This record has no asserted inhabitant. Kinematic fields are deliberately absent.

```lean
structure RemainingFockInput (L : LightOneParticle) where
  /-- a condição espectral é preservada pela segunda quantização [KNOWN]. -/
  Γ_positive : OneParticlePositiveEnergy →
    ∀ a ∈ forwardCone, ∀ ψ : F, ∃ G : ℂ → ℂ, DiffContOnCl ℂ G upperHalf ∧
      (∃ M : ℝ, ∀ z : ℂ, 0 ≤ z.im → ‖G z‖ ≤ M) ∧ (∀ t : ℝ, G t = ⟪ψ, F1Rede.BosonicFock.gamma (U1 (t • a)) ψ⟫_ℂ)
  /-- sem espectro pontual em uma partícula ⟹ só o vácuo é fixo no Fock [KNOWN; demonstração escrita da
      bancada, DIAMANTE_MODULAR 16/09, por Fubini]. -/
  Γ_no_fixed : ∀ u : ℝ → (H1 ≃ₗᵢ[ℂ] H1),
    u 0 = LinearIsometryEquiv.refl ℂ H1 → (∀ s t, u (s + t) = (u t).trans (u s)) →
    (∀ ξ, Continuous (fun s => u s ξ)) →
    (∀ f : H1, (∀ l : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧ u l f = c • f) → f = 0) →
    ∀ ψ : F, (∀ l : ℝ, F1Rede.BosonicFock.gamma (u l) ψ = ψ) → ψ ∈ (ℂ ∙ F1Rede.BosonicFock.vacuum)
  /-- a álgebra de Weyl de um subespaço real [Araki 1963]. -/
  R : Submodule ℝ H1 → VonNeumannAlgebra F
  R_mono : ∀ K K' : Submodule ℝ H1, K ≤ K' → (R K : Set (F →L[ℂ] F)) ⊆ R K'
  R_local : ∀ K K' : Submodule ℝ H1, (∀ f ∈ K, ∀ g ∈ K', (⟪f, g⟫_ℂ).im = 0) →
    ∀ x ∈ R K, ∀ y ∈ R K', Commute x y
  /-- covariância funtorial: se u leva K em K', Ad F1Rede.BosonicFock.gamma(u) leva R K em R K'. -/
  R_cov : ∀ (u : H1 ≃ₗᵢ[ℂ] H1) (K K' : Submodule ℝ H1), (∀ f, f ∈ K ↔ u f ∈ K') →
    ∀ x : F →L[ℂ] F, x ∈ R K ↔ (F1Rede.BosonicFock.gamma u).conjStarAlgEquiv x ∈ R K'
  /-- Reeh–Schlieder na cunha (K(W) padrão) [Araki 1963; BGL 2002]. -/
  wedge_cyclic : Dense ((Submodule.span ℂ
      ((fun T : F →L[ℂ] F => T F1Rede.BosonicFock.vacuum) '' (R (L.K rightWedge) : Set (F →L[ℂ] F))) : Submodule ℂ F) : Set F)
  wedge_separating : ∀ a ∈ R (L.K rightWedge), (a : F →L[ℂ] F) F1Rede.BosonicFock.vacuum = 0 → a = 0
  wedge_nonabelian : ∃ a ∈ R (L.K rightWedge), ∃ b ∈ R (L.K rightWedge), a * b ≠ b * a
  /-- ★ BISOGNANO–WICHMANN da luz: o boost segundo-quantizado em 2πt satisfaz KMS a β = 1 na cunha
      [Bisognano–Wichmann 1975/76; BGL 2002 + Araki 1963]. -/
  bw_kms : KMSBody (R (L.K rightWedge)) F1Rede.BosonicFock.vacuum (fun t => F1Rede.BosonicFock.gamma (B0 (2 * Real.pi * t))) 1
  /-- a conjugação modular [Tomita–Takesaki; BGL 2002 — o PCT]. -/
  J : F ≃ₛₗᵢ[starRingEnd ℂ] F
  J_invol : ∀ ξ : F, J (J ξ) = ξ
  J_vac : J F1Rede.BosonicFock.vacuum = F1Rede.BosonicFock.vacuum
  /-- a realização analítica de Tomita do par [Tomita–Takesaki]. -/
  tomita : ORDEM016.D6.PairTomitaAnalyticRealizationMeasured
    (R (L.K rightWedge)).toStarSubalgebra F1Rede.BosonicFock.vacuum J (fun t => F1Rede.BosonicFock.gamma (B0 (-(2 * Real.pi * t))))
  /-- o fluxo modular como automorfismo da cunha (Ad Δ^{it} preserva M) [Tomita–Takesaki]. -/
  flow : ℝ → ((R (L.K rightWedge)).toStarSubalgebra ≃⋆ₐ[ℂ] (R (L.K rightWedge)).toStarSubalgebra)
  flow_zero : flow 0 = StarAlgEquiv.refl
  flow_add : ∀ s t : ℝ, flow (s + t) = (flow s).trans (flow t)
  flow_is_Ad : ∀ (t : ℝ) (a : (R (L.K rightWedge)).toStarSubalgebra),
    ((flow t) a).val = (F1Rede.BosonicFock.gamma (B0 (-(2 * Real.pi * t)))).conjStarAlgEquiv a.val
  /-- o núcleo de Takesaki [Takesaki 1973]. -/
  Core : Type
  [instCR : Ring Core]
  [instCS : StarRing Core]
  [instCA : Algebra ℂ Core]
  embedding : (R (L.K rightWedge)).toStarSubalgebra →⋆ₐ[ℂ] Core
  embedding_injective : Function.Injective embedding
  dualAction : ℝ → (Core ≃⋆ₐ[ℂ] Core)
  dualAction_zero : dualAction 0 = StarAlgEquiv.refl
  dualAction_add : ∀ s t : ℝ, dualAction (s + t) = (dualAction s).trans (dualAction t)
  trace : Core → ENNReal
  trace_zero : trace 0 = 0
  trace_tracial : ∀ x y : Core, trace (x * y) = trace (y * x)
  trace_star : ∀ x : Core, trace (star x) = trace x
  trace_dual_scaling : ∀ (s : ℝ) (x : Core),
    trace ((dualAction s) x) = ENNReal.ofReal (Real.exp (-s)) * trace x
  /-- uma projeção finita não nula do núcleo II_∞, partida em duas metades de traço igual [Connes 1973]. -/
  PF : Core
  PF_sa : star PF = PF
  PF_idem : PF * PF = PF
  PF_ne : PF ≠ 0
  PF_pos : 0 < trace PF
  PF_fin : t …
```

**def** `F1Fecho.NetworkReuse.RemainingFockInput.toCertificate`

```lean
def RemainingFockInput.toCertificate {L : LightOneParticle}
    (A : RemainingFockInput L) : FockCertificate L where …
```

**theorem** `F1Fecho.NetworkReuse.assembled_F_is_concrete` (proof elided · prova elidida)

```lean
theorem assembled_F_is_concrete {L : LightOneParticle} (A : RemainingFockInput L) :
    A.toCertificate.F = F := …
```

**theorem** `F1Fecho.NetworkReuse.assembled_gamma_is_concrete` (proof elided · prova elidida)

```lean
theorem assembled_gamma_is_concrete {L : LightOneParticle} (A : RemainingFockInput L) :
    A.toCertificate.Γ = gamma := …
```

**theorem** `F1Fecho.NetworkReuse.assembled_inclusion_is_concrete` (proof elided · prova elidida)

```lean
theorem assembled_inclusion_is_concrete {L : LightOneParticle} (A : RemainingFockInput L) :
    A.toCertificate.ι = oneParticle := …
```

**theorem** `F1Fecho.NetworkReuse.assembled_boost_is_concrete` (proof elided · prova elidida)

```lean
theorem assembled_boost_is_concrete {L : LightOneParticle} (A : RemainingFockInput L)
    (s : ℝ) (f : F) : (lightBoost A.toCertificate).V s f = gamma (B0 s) f := …
```

**theorem** `F1Fecho.NetworkReuse.assembled_modular_parameter` (proof elided · prova elidida)

```lean
theorem assembled_modular_parameter {L : LightOneParticle} (A : RemainingFockInput L)
    (t : ℝ) : lightDelta A.toCertificate t = gamma (B0 (-(2*Real.pi*t))) := …
```

**theorem** `F1Fecho.NetworkReuse.canonical_contract_from_named_imports` (proof elided · prova elidida)

> Existing H2/H3 consumer instantiated on this concrete kinematic Fock.
> Maxwell and the remaining analytic fields stay explicit hypotheses.

```lean
theorem canonical_contract_from_named_imports (D : CanonicalNetInput)
    (A : RemainingFockInput D.toLightNetData.toLightOneParticle)
    (M : MaxwellCertificate A.toCertificate) (N : KillingNormalization)
    (G : ℝ) (hG : 0 < G) :
    ∃ h2 : ContratoH2v32 (lightNet A.toCertificate) (lightRealization A.toCertificate) N,
      Nonempty (ContratoImportH3v32 (lightNet A.toCertificate) (lightRealization A.toCertificate)
        N (lightBoost A.toCertificate) M.T h2) := …
```

### `TGLExt.F1Fecho394.CanonicalFockBWR2` · v393 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockBWR2.lean)

> Bisognano-Wichmann equality for the actual Weyl/vacuum Tomita graph on
> exactly the already constructed canonical Fock space. The negative modular
> parameter is explicit; the positive KMS convention is a separate theorem.
> No modular-flow equality is assumed as a record field.

**theorem** `F1Fecho.CanonicalFockBW.tensorGamma_zero` (proof elided · prova elidida)

```lean
theorem tensorGamma_zero (u:H1≃ₗᵢ[ℂ]H1) (x:TensorHilbert 0) : tensorGamma u 0 x=x := …
```

**theorem** `F1Fecho.CanonicalFockBW.gamma_zero_component` (proof elided · prova elidida)

```lean
theorem gamma_zero_component (u:H1≃ₗᵢ[ℂ]H1) (x:F) : gamma u x 0=x 0 := …
```

**theorem** `F1Fecho.CanonicalFockBW.actualModularFlow_eq_gamma_apply` (proof elided · prova elidida)

```lean
theorem actualModularFlow_eq_gamma_apply (t:ℝ) (x:F) :
    actualModularFlow t x=gamma (B0 (-(2*Real.pi*t))) x := …
```

**theorem** `F1Fecho.CanonicalFockBW.actualModularFlow_eq_gamma` (proof elided · prova elidida)

```lean
theorem actualModularFlow_eq_gamma :
    actualModularFlow=(fun t=>gamma (B0 (-(2*Real.pi*t)))) := …
```

**theorem** `F1Fecho.CanonicalFockBW.canonical_pair_tomita` (proof elided · prova elidida)

```lean
theorem canonical_pair_tomita :
    PairTomitaAnalyticRealizationMeasured (algebra KWR) vacuum JF
      (fun t=>gamma (B0 (-(2*Real.pi*t)))) := …
```

### `TGLExt.F1Fecho394.CanonicalFockDeltaR4` · v393 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/CanonicalFockDeltaR4.lean)

> The actual S†S operator on canonical Fock is closed and selfadjoint.
> Its bounded graph parameters are GA² and GB²; no false square-sum identity
> for second quantization is used. Imaginary powers remain a separate task.

**def** `F1Fecho.CanonicalFockPolar.GA2`

```lean
def GA2 : F →L[ℂ] F := GA * GA
```

**def** `F1Fecho.CanonicalFockPolar.GB2`

```lean
def GB2 : F →L[ℂ] F := GB * GB
```

**theorem** `F1Fecho.CanonicalFockPolar.GA2_selfadjoint` (proof elided · prova elidida)

```lean
theorem GA2_selfadjoint : IsSelfAdjoint GA2 := …
```

**theorem** `F1Fecho.CanonicalFockPolar.GB2_selfadjoint` (proof elided · prova elidida)

```lean
theorem GB2_selfadjoint : IsSelfAdjoint GB2 := …
```

**theorem** `F1Fecho.CanonicalFockPolar.GAB2_commute` (proof elided · prova elidida)

```lean
theorem GAB2_commute : GA2 * GB2 = GB2 * GA2 := …
```

**theorem** `F1Fecho.CanonicalFockPolar.GA2_injective` (proof elided · prova elidida)

```lean
theorem GA2_injective : Function.Injective GA2 := …
```

**theorem** `F1Fecho.CanonicalFockPolar.delta_graph_parameters` (proof elided · prova elidida)

```lean
theorem delta_graph_parameters (x : F) : (GA2 x,GB2 x) ∈ Delta.graph := …
```

**theorem** `F1Fecho.CanonicalFockPolar.delta_dense` (proof elided · prova elidida)

```lean
theorem delta_dense : Dense (Delta.domain : Set F) := …
```

**theorem** `F1Fecho.CanonicalFockPolar.delta_closed` (proof elided · prova elidida)

```lean
theorem delta_closed : Delta.IsClosed := …
```

**theorem** `F1Fecho.CanonicalFockPolar.delta_selfadjoint` (proof elided · prova elidida)

```lean
theorem delta_selfadjoint : IsSelfAdjoint Delta := …
```

**theorem** `F1Fecho.CanonicalFockPolar.modular_positive_square_root` (proof elided · prova elidida)

> Positive selfadjoint square root, with exact composition domain from the prior module.

```lean
theorem modular_positive_square_root :
    IsSelfAdjoint canonicalLift ∧
    (∀ x : canonicalLift.domain, 0 ≤ (inner ℂ (x:F) (canonicalLift x)).re) ∧
    PartialSquare.square canonicalLift = Delta ∧ IsSelfAdjoint Delta := …
```

