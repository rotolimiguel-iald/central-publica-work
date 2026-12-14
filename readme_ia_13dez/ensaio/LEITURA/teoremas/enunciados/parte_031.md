<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 31 of 138 · parte 31 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_030.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_032.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.TowerEntropyScaling` · v320 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TowerEntropyScaling.lean)

**def** `ChatgptAudit.towerEntropy`

```lean
def towerEntropy (P : SiteProfile) (N : ℕ) : ℝ := finiteEntropy (towerW P N)
```

**def** `ChatgptAudit.countArea`

```lean
def countArea (areaUnit : ℝ) (N : ℕ) : ℝ := areaUnit*((N:ℝ)+1)
```

**theorem** `ChatgptAudit.tower_entropy_zero` (proof elided · prova elidida)

```lean
theorem tower_entropy_zero (P : SiteProfile) :
    towerEntropy P 0=Real.binEntropy (P.w 0) := …
```

**theorem** `ChatgptAudit.tower_entropy_succ` (proof elided · prova elidida)

```lean
theorem tower_entropy_succ (P : SiteProfile) (N : ℕ) :
    towerEntropy P (N+1)=towerEntropy P N+Real.binEntropy (P.w (N+1)) := …
```

**theorem** `ChatgptAudit.tower_entropy_sum` (proof elided · prova elidida)

```lean
theorem tower_entropy_sum (P : SiteProfile) (N : ℕ) :
    towerEntropy P N=∑ n∈Finset.range (N+1), Real.binEntropy (P.w n) := …
```

**theorem** `ChatgptAudit.tower_entropy_uniform` (proof elided · prova elidida)

```lean
theorem tower_entropy_uniform (P : SiteProfile) (p : ℝ) (hp : ∀ n, P.w n=p) (N : ℕ) :
    towerEntropy P N=((N:ℝ)+1)*Real.binEntropy p := …
```

**theorem** `ChatgptAudit.tower_entropy_positive` (proof elided · prova elidida)

```lean
theorem tower_entropy_positive (P : SiteProfile) (N : ℕ) : 0<towerEntropy P N := …
```

**theorem** `ChatgptAudit.tower_entropy_modular_expectation` (proof elided · prova elidida)

```lean
theorem tower_entropy_modular_expectation (P : SiteProfile) (N : ℕ) :
    (towerEntropy P N : ℂ)=tState P N (diagonalModularGenerator (towerW P N)) := …
```

**theorem** `ChatgptAudit.tower_product_information_zero` (proof elided · prova elidida)

```lean
theorem tower_product_information_zero (P : SiteProfile) (N : ℕ) :
    diagonalMutualInformation (productWeights (towerW P N) (siteW (P.w (N+1))))=0 := …
```

**theorem** `ChatgptAudit.entropy_normalized_volume` (proof elided · prova elidida)

```lean
theorem entropy_normalized_volume (P : SiteProfile) (p : ℝ) (hp : ∀ n, P.w n=p) (N : ℕ) :
    towerEntropy P N=Real.binEntropy p*
      (omegaState P (normalizedVolumeObject P (Finset.range (N+1)))).re := …
```

**theorem** `ChatgptAudit.tower_entropy_density` (proof elided · prova elidida)

```lean
theorem tower_entropy_density (P : SiteProfile) (p : ℝ) (hp : ∀ n, P.w n=p) (N : ℕ) :
    towerEntropy P N/((N:ℝ)+1)=Real.binEntropy p := …
```

**theorem** `ChatgptAudit.tower_entropy_density_limit` (proof elided · prova elidida)

```lean
theorem tower_entropy_density_limit (P : SiteProfile) (p : ℝ) (hp : ∀ n, P.w n=p) :
    Tendsto (fun N : ℕ => towerEntropy P N/((N:ℝ)+1)) atTop (𝓝 (Real.binEntropy p)) := …
```

**theorem** `ChatgptAudit.no_sublinear_area_entropy` (proof elided · prova elidida)

```lean
theorem no_sublinear_area_entropy (P : SiteProfile) (p : ℝ) (hp : ∀ n, P.w n=p)
    (area : ℕ → ℝ) (eta : ℝ)
    (harea : Tendsto (fun N : ℕ => area N/((N:ℝ)+1)) atTop (𝓝 0)) :
    ¬ (∀ N, towerEntropy P N=eta*area N) := …
```

**theorem** `ChatgptAudit.entropy_as_chosen_count_area` (proof elided · prova elidida)

```lean
theorem entropy_as_chosen_count_area (P : SiteProfile) (p : ℝ) (hp : ∀ n, P.w n=p)
    (areaUnit : ℝ) (ha : areaUnit≠0) (N : ℕ) :
    towerEntropy P N=(Real.binEntropy p/areaUnit)*countArea areaUnit N := …
```

### `TGLExt.TowerExpectation` · v320 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TowerExpectation.lean)

**theorem** `ChatgptAudit.levelEmbedding_injective` (proof elided · prova elidida)

```lean
theorem levelEmbedding_injective (P : SiteProfile) (N : ℕ) :
    Function.Injective (levelEmbedding P N) := …
```

**def** `ChatgptAudit.levelDecode`

```lean
def levelDecode (P : SiteProfile) (N : ℕ) :
    levelSpace P N ≃ₗ[ℂ] Matrix (chainIdx N) (chainIdx N) ℂ :=
  (LinearEquiv.ofInjective (levelEmbedding P N) (levelEmbedding_injective P N)).symm
```

**theorem** `ChatgptAudit.levelDecode_embedding` (proof elided · prova elidida)

```lean
theorem levelDecode_embedding (N : ℕ) (v : levelSpace P N) :
    levelEmbedding P N (levelDecode P N v) = (v : TowerHilbert P) := …
```

**def** `ChatgptAudit.expectationMatrix`

```lean
def expectationMatrix (P : SiteProfile) (N : ℕ)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) : Matrix (chainIdx N) (chainIdx N) ℂ :=
  levelDecode P N ⟨levelProject P N (x (hOmega P)), levelProject_mem N _⟩
```

**def** `ChatgptAudit.towerExpectation`

```lean
def towerExpectation (P : SiteProfile) (N : ℕ)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) : TowerHilbert P →L[ℂ] TowerHilbert P :=
  towerPi P (expectationMatrix P N x)
```

**theorem** `ChatgptAudit.expectation_omega` (proof elided · prova elidida)

```lean
theorem expectation_omega (N : ℕ) (x : TowerHilbert P →L[ℂ] TowerHilbert P) :
    towerExpectation P N x (hOmega P) = levelProject P N (x (hOmega P)) := …
```

**theorem** `ChatgptAudit.expectation_into` (proof elided · prova elidida)

```lean
theorem expectation_into (N : ℕ) (x : TowerHilbert P →L[ℂ] TowerHilbert P) :
    ∃ a : Matrix (chainIdx N) (chainIdx N) ℂ, towerExpectation P N x = towerPi P a := …
```

**theorem** `ChatgptAudit.expectation_mem_factor` (proof elided · prova elidida)

```lean
theorem expectation_mem_factor (N : ℕ) (x : TowerHilbert P →L[ℂ] TowerHilbert P) :
    towerExpectation P N x ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.factor_eq_of_omega` (proof elided · prova elidida)

```lean
theorem factor_eq_of_omega {x y : TowerHilbert P →L[ℂ] TowerHilbert P}
    (hx : x ∈ theFactorObject P) (hy : y ∈ theFactorObject P)
    (h : x (hOmega P) = y (hOmega P)) : x = y := …
```

**theorem** `ChatgptAudit.expectation_fixes` (proof elided · prova elidida)

```lean
theorem expectation_fixes (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerExpectation P N (towerPi P a) = towerPi P a := …
```

**theorem** `ChatgptAudit.expectation_idempotent` (proof elided · prova elidida)

```lean
theorem expectation_idempotent (N : ℕ) (x : TowerHilbert P →L[ℂ] TowerHilbert P) :
    towerExpectation P N (towerExpectation P N x) = towerExpectation P N x := …
```

**theorem** `ChatgptAudit.omega_mem_level` (proof elided · prova elidida)

```lean
theorem omega_mem_level (N : ℕ) : hOmega P ∈ levelSpace P N := …
```

**theorem** `ChatgptAudit.expectation_preserves_state` (proof elided · prova elidida)

```lean
theorem expectation_preserves_state (N : ℕ) (x : TowerHilbert P →L[ℂ] TowerHilbert P) :
    omegaState P (towerExpectation P N x) = omegaState P x := …
```

**theorem** `ChatgptAudit.expectation_add` (proof elided · prova elidida)

```lean
theorem expectation_add (N : ℕ) (x y : TowerHilbert P →L[ℂ] TowerHilbert P) :
    towerExpectation P N (x+y) = towerExpectation P N x + towerExpectation P N y := …
```

**theorem** `ChatgptAudit.expectation_smul` (proof elided · prova elidida)

```lean
theorem expectation_smul (N : ℕ) (c : ℂ) (x : TowerHilbert P →L[ℂ] TowerHilbert P) :
    towerExpectation P N (c • x) = c • towerExpectation P N x := …
```

**def** `ChatgptAudit.expectationLinear`

```lean
def expectationLinear (P : SiteProfile) (N : ℕ) :
    (TowerHilbert P →L[ℂ] TowerHilbert P) →ₗ[ℂ] (TowerHilbert P →L[ℂ] TowerHilbert P) where
  toFun := towerExpectation P N
  map_add' := expectation_add N
  map_smul' := expectation_smul N
```

### `TGLExt.TowerGibbsPerturbation` · v320 · 26 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TowerGibbsPerturbation.lean)

**def** `ChatgptAudit.Thermal024.gibbsFilter`

```lean
def gibbsFilter (p : ι → ℝ) (s : ℝ) : Matrix ι ι ℂ :=
  Matrix.diagonal (fun i => (Real.sqrt (gibbsWeights p s i/p i) : ℂ))
```

**def** `ChatgptAudit.Thermal024.gibbsFilterInverse`

```lean
def gibbsFilterInverse (p : ι → ℝ) (s : ℝ) : Matrix ι ι ℂ :=
  Matrix.diagonal (fun i => ((Real.sqrt (gibbsWeights p s i/p i) : ℂ))⁻¹)
```

**theorem** `ChatgptAudit.Thermal024.gibbs_filter_positive` (proof elided · prova elidida)

```lean
theorem gibbs_filter_positive (p : ι → ℝ) (hp : ∀ i, 0<p i) (s : ℝ) :
    (gibbsFilter p s).PosDef := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_filter_self_adjoint` (proof elided · prova elidida)

```lean
theorem gibbs_filter_self_adjoint (p : ι → ℝ) (s : ℝ) : (gibbsFilter p s)ᴴ=gibbsFilter p s := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_filter_inverse` (proof elided · prova elidida)

```lean
theorem gibbs_filter_inverse (p : ι → ℝ) (hp : ∀ i, 0<p i) (s : ℝ) :
    gibbsFilter p s*gibbsFilterInverse p s=1 := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_filter_weighted_square` (proof elided · prova elidida)

```lean
theorem gibbs_filter_weighted_square (p : ι → ℝ) (hp : ∀ i, 0<p i) (s : ℝ) (i : ι) :
    p i*(Real.sqrt (gibbsWeights p s i/p i))^2=gibbsWeights p s i := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_filter_local_state` (proof elided · prova elidida)

```lean
theorem gibbs_filter_local_state (p : ι → ℝ) (hp : ∀ i, 0<p i) (s : ℝ) (a : Matrix ι ι ℂ) :
    (∑ i, (p i:ℂ)*((gibbsFilter p s)ᴴ*a*gibbsFilter p s) i i)=
      ∑ i, (gibbsWeights p s i:ℂ)*a i i := …
```

**def** `ChatgptAudit.Thermal024.towerGibbsVector`

```lean
def towerGibbsVector (P : SiteProfile) (N : ℕ) (s : ℝ) : TowerHilbert P :=
  towerPi P (gibbsFilter (towerW P N) s) (hOmega P)
```

**def** `ChatgptAudit.Thermal024.towerGibbsState`

```lean
def towerGibbsState (P : SiteProfile) (N : ℕ) (s : ℝ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) : ℂ :=
  inner ℂ (towerGibbsVector P N s) (A (towerGibbsVector P N s))
```

**theorem** `ChatgptAudit.Thermal024.tower_gibbs_sandwich` (proof elided · prova elidida)

```lean
theorem tower_gibbs_sandwich (P : SiteProfile) (N : ℕ) (s : ℝ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    towerGibbsState P N s A=
      omegaState P (star (towerPi P (gibbsFilter (towerW P N) s))*A*
        towerPi P (gibbsFilter (towerW P N) s)) := …
```

**theorem** `ChatgptAudit.Thermal024.tower_gibbs_local_state` (proof elided · prova elidida)

```lean
theorem tower_gibbs_local_state (P : SiteProfile) (N : ℕ) (s : ℝ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerGibbsState P N s (towerPi P a)=∑ i, (gibbsWeights (towerW P N) s i:ℂ)*a i i := …
```

**theorem** `ChatgptAudit.Thermal024.tower_gibbs_state_one` (proof elided · prova elidida)

```lean
theorem tower_gibbs_state_one (P : SiteProfile) (N : ℕ) (s : ℝ) :
    towerGibbsState P N s 1=1 := …
```

**theorem** `ChatgptAudit.Thermal024.tower_gibbs_vector_norm` (proof elided · prova elidida)

```lean
theorem tower_gibbs_vector_norm (P : SiteProfile) (N : ℕ) (s : ℝ) :
    ‖towerGibbsVector P N s‖=1 := …
```

**theorem** `ChatgptAudit.Thermal024.tower_gibbs_square_value` (proof elided · prova elidida)

```lean
theorem tower_gibbs_square_value (P : SiteProfile) (N : ℕ) (s : ℝ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    towerGibbsState P N s (star A*A)=
      inner ℂ (A (towerGibbsVector P N s)) (A (towerGibbsVector P N s)) := …
```

**theorem** `ChatgptAudit.Thermal024.tower_gibbs_state_positive` (proof elided · prova elidida)

```lean
theorem tower_gibbs_state_positive (P : SiteProfile) (N : ℕ) (s : ℝ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    0 ≤ (towerGibbsState P N s (star A*A)).re := …
```

**theorem** `ChatgptAudit.Thermal024.tower_gibbs_vector_separating` (proof elided · prova elidida)

```lean
theorem tower_gibbs_vector_separating (P : SiteProfile) (N : ℕ) (s : ℝ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A∈theFactorObject P)
    (hz : A (towerGibbsVector P N s)=0) : A=0 := …
```

**theorem** `ChatgptAudit.Thermal024.tower_gibbs_state_faithful` (proof elided · prova elidida)

```lean
theorem tower_gibbs_state_faithful (P : SiteProfile) (N : ℕ) (s : ℝ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A∈theFactorObject P)
    (hz : towerGibbsState P N s (star A*A)=0) : A=0 := …
```

**theorem** `ChatgptAudit.Thermal024.tower_gibbs_state_seqWOT` (proof elided · prova elidida)

```lean
theorem tower_gibbs_state_seqWOT (P : SiteProfile) (N : ℕ) (s : ℝ) :
    SeqWOTContinuous (theFactorObject P) (towerGibbsState P N s) := …
```

**theorem** `ChatgptAudit.Thermal024.tower_gibbs_inclusion_coherent` (proof elided · prova elidida)

```lean
theorem tower_gibbs_inclusion_coherent (P : SiteProfile) (N : ℕ) (s : ℝ)
    {L M : ℕ} (hLM : L≤M) (a : Matrix (chainIdx L) (chainIdx L) ℂ) :
    towerGibbsState P N s (towerPi P (tPush hLM a))=towerGibbsState P N s (towerPi P a) := …
```

**theorem** `ChatgptAudit.Thermal024.tower_gibbs_local_generator` (proof elided · prova elidida)

```lean
theorem tower_gibbs_local_generator (P : SiteProfile) (N : ℕ) (s : ℝ) :
    towerGibbsState P N s (towerPi P (diagonalModularGenerator (towerW P N)))=
      (gibbsMean (towerW P N) s:ℂ) := …
```

**theorem** `ChatgptAudit.Thermal024.gibbs_filter_zero` (proof elided · prova elidida)

```lean
theorem gibbs_filter_zero (p : ι → ℝ) (hp : ∀ i, 0<p i) (hs : ∑ i, p i=1) :
    gibbsFilter p 0=1 := …
```

**theorem** `ChatgptAudit.Thermal024.tower_gibbs_state_zero` (proof elided · prova elidida)

```lean
theorem tower_gibbs_state_zero (P : SiteProfile) (N : ℕ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    towerGibbsState P N 0 A=omegaState P A := …
```

**theorem** `ChatgptAudit.Thermal024.tower_gibbs_local_projection` (proof elided · prova elidida)

```lean
theorem tower_gibbs_local_projection (P : SiteProfile) (N : ℕ) (s : ℝ) (i : chainIdx N) :
    towerGibbsState P N s (towerPi P (Matrix.diagonal (Pi.single i (1:ℂ))))=
      (gibbsWeights (towerW P N) s i:ℂ) := …
```

**theorem** `ChatgptAudit.Thermal024.tower_gibbs_state_add` (proof elided · prova elidida)

```lean
theorem tower_gibbs_state_add (P : SiteProfile) (N : ℕ) (s : ℝ)
    (A B : TowerHilbert P →L[ℂ] TowerHilbert P) :
    towerGibbsState P N s (A+B)=towerGibbsState P N s A+towerGibbsState P N s B := …
```

**theorem** `ChatgptAudit.Thermal024.tower_gibbs_state_smul` (proof elided · prova elidida)

```lean
theorem tower_gibbs_state_smul (P : SiteProfile) (N : ℕ) (s : ℝ)
    (c : ℂ) (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    towerGibbsState P N s (c • A)=c*towerGibbsState P N s A := …
```

**theorem** `ChatgptAudit.Thermal024.tower_gibbs_state_square_nonnegative` (proof elided · prova elidida)

```lean
theorem tower_gibbs_state_square_nonnegative (P : SiteProfile) (N : ℕ) (s : ℝ)
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    0 ≤ towerGibbsState P N s (star A*A) := …
```

### `TGLExt.TowerTailRigidity` · v320 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TowerTailRigidity.lean)

**theorem** `ChatgptAudit.expectation_commutes_local` (proof elided · prova elidida)

```lean
theorem expectation_commutes_local (N : ℕ)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) (hx : x ∈ theFactorObject P)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (hc : towerPi P a * x = x * towerPi P a) :
    towerPi P a * towerExpectation P N x = towerExpectation P N x * towerPi P a := …
```

**theorem** `ChatgptAudit.expectation_central_scalar` (proof elided · prova elidida)

```lean
theorem expectation_central_scalar (N : ℕ)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) (hx : x ∈ theFactorObject P)
    (hc : ∀ a : Matrix (chainIdx N) (chainIdx N) ℂ, towerPi P a * x = x * towerPi P a) :
    ∃ c : ℂ, towerExpectation P N x = c • (1 : TowerHilbert P →L[ℂ] TowerHilbert P) := …
```

**theorem** `ChatgptAudit.omega_scalar` (proof elided · prova elidida)

```lean
theorem omega_scalar (c : ℂ) :
    omegaState P (c • (1 : TowerHilbert P →L[ℂ] TowerHilbert P)) = c := …
```

**theorem** `ChatgptAudit.commutes_all_levels_scalar` (proof elided · prova elidida)

```lean
theorem commutes_all_levels_scalar
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) (hx : x ∈ theFactorObject P)
    (hc : ∀ N (a : Matrix (chainIdx N) (chainIdx N) ℂ), towerPi P a * x = x * towerPi P a) :
    x = omegaState P x • (1 : TowerHilbert P →L[ℂ] TowerHilbert P) := …
```

**def** `ChatgptAudit.prefixCommutingTail`

> Interface de cauda: inclusão no comutante de cada prefixo.

```lean
def prefixCommutingTail (P : SiteProfile) (N : ℕ) : Set (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  {x | x ∈ theFactorObject P ∧ ∀ a : Matrix (chainIdx N) (chainIdx N) ℂ, towerPi P a * x = x * towerPi P a}
```

**theorem** `ChatgptAudit.tail_intersection_scalar` (proof elided · prova elidida)

```lean
theorem tail_intersection_scalar (x : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hx : ∀ N, x ∈ prefixCommutingTail P N) :
    x = omegaState P x • (1 : TowerHilbert P →L[ℂ] TowerHilbert P) := …
```

### `TGLExt.TowerThermalOverlap` · v320 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TowerThermalOverlap.lean)

**theorem** `ChatgptAudit.Thermal025.tower_gibbs_omega_overlap` (proof elided · prova elidida)

```lean
theorem tower_gibbs_omega_overlap (P : SiteProfile) (N : ℕ) (s : ℝ) :
    inner ℂ (hOmega P) (towerGibbsVector P N s)=(gibbsAffinity (towerW P N) s:ℂ) := …
```

**theorem** `ChatgptAudit.Thermal025.tower_gibbs_affinity_uniform` (proof elided · prova elidida)

```lean
theorem tower_gibbs_affinity_uniform (P : SiteProfile) (q : ℝ) (hP : ∀ n, P.w n=q) (s : ℝ) (N : ℕ) :
    gibbsAffinity (towerW P N) s=(gibbsAffinity (siteW q) s)^(N+1) := …
```

**theorem** `ChatgptAudit.Thermal025.tower_gibbs_uniform_overlap` (proof elided · prova elidida)

```lean
theorem tower_gibbs_uniform_overlap (P : SiteProfile) (q : ℝ) (hP : ∀ n, P.w n=q) (s : ℝ) (N : ℕ) :
    inner ℂ (hOmega P) (towerGibbsVector P N s)=(((gibbsAffinity (siteW q) s)^(N+1):ℝ):ℂ) := …
```

**theorem** `ChatgptAudit.Thermal025.tower_step_diagonal` (proof elided · prova elidida)

```lean
theorem tower_step_diagonal {N : ℕ} (f : chainIdx N → ℂ) :
    towerStep (Matrix.diagonal f)=Matrix.diagonal (fun x : chainIdx (N+1) => f x.1) := …
```

**theorem** `ChatgptAudit.Thermal025.tower_local_vectors_inner` (proof elided · prova elidida)

```lean
theorem tower_local_vectors_inner (P : SiteProfile) {L N : ℕ} (hLN : L≤N)
    (a : Matrix (chainIdx L) (chainIdx L) ℂ) (b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    inner ℂ (towerPi P a (hOmega P)) (towerPi P b (hOmega P))=
      tInner P N (tPush hLN a) b := …
```

**theorem** `ChatgptAudit.Thermal025.tower_gibbs_successive_overlap` (proof elided · prova elidida)

```lean
theorem tower_gibbs_successive_overlap (P : SiteProfile) (N : ℕ) (s : ℝ) :
    inner ℂ (towerGibbsVector P N s) (towerGibbsVector P (N+1) s)=
      (gibbsAffinity (siteW (P.w (N+1))) s:ℂ) := …
```

**theorem** `ChatgptAudit.Thermal025.tower_gibbs_successive_distance` (proof elided · prova elidida)

```lean
theorem tower_gibbs_successive_distance (P : SiteProfile) (N : ℕ) (s : ℝ) :
    ‖towerGibbsVector P N s-towerGibbsVector P (N+1) s‖^2=
      2-2*gibbsAffinity (siteW (P.w (N+1))) s := …
```

**theorem** `ChatgptAudit.Thermal025.nontracial_site_affinity_lt_one` (proof elided · prova elidida)

```lean
theorem nontracial_site_affinity_lt_one (P : SiteProfile) (q : ℝ) (hP : ∀ n, P.w n=q)
    (s : ℝ) (hS : s≠0) (hq : q≠1/2) : gibbsAffinity (siteW q) s<1 := …
```

**theorem** `ChatgptAudit.Thermal025.thermal_uniform_overlap_tends_zero` (proof elided · prova elidida)

```lean
theorem thermal_uniform_overlap_tends_zero (P : SiteProfile) (q : ℝ) (hP : ∀ n, P.w n=q)
    (s : ℝ) (hS : s≠0) (hq : q≠1/2) :
    Tendsto (fun N : ℕ => (inner ℂ (hOmega P) (towerGibbsVector P N s)).re) atTop (𝓝 0) := …
```

**theorem** `ChatgptAudit.Thermal025.thermal_vectors_no_norm_limit` (proof elided · prova elidida)

```lean
theorem thermal_vectors_no_norm_limit (P : SiteProfile) (q : ℝ) (hP : ∀ n, P.w n=q)
    (s : ℝ) (hS : s≠0) (hq : q≠1/2) (v : TowerHilbert P) :
    ¬Tendsto (fun N : ℕ => towerGibbsVector P N s) atTop (𝓝 v) := …
```

**theorem** `ChatgptAudit.Thermal025.thermal_vectors_not_cauchy` (proof elided · prova elidida)

```lean
theorem thermal_vectors_not_cauchy (P : SiteProfile) (q : ℝ) (hP : ∀ n, P.w n=q)
    (s : ℝ) (hS : s≠0) (hq : q≠1/2) :
    ¬CauchySeq (fun N : ℕ => towerGibbsVector P N s) := …
```

### `TGLExt.TowerThermalProfile` · v320 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TowerThermalProfile.lean)

**def** `ChatgptAudit.Thermal025.thermalProfile`

```lean
def thermalProfile (P : SiteProfile) (s : ℝ) : SiteProfile where
  w n := gibbsWeights (siteW (P.w n)) s 0
  pos n := gibbs_weights_positive _ (siteW_pos (P.pos n) (P.lt_one n)) s 0
  lt_one n := by
    have hs := gibbs_weights_normalized (siteW (P.w n)) (siteW_pos (P.pos n) (P.lt_one n)) s
    rw [Fin.sum_univ_two] at hs
    have h1 := gibbs_weights_positive _ (siteW_pos (P.pos n) (P.lt_one n)) s 1
    linarith
```

**theorem** `ChatgptAudit.Thermal025.thermal_profile_site` (proof elided · prova elidida)

```lean
theorem thermal_profile_site (P : SiteProfile) (s : ℝ) (n : ℕ) :
    siteW ((thermalProfile P s).w n)=gibbsWeights (siteW (P.w n)) s := …
```

**theorem** `ChatgptAudit.Thermal025.thermal_profile_zero` (proof elided · prova elidida)

```lean
theorem thermal_profile_zero (P : SiteProfile) (n : ℕ) :
    (thermalProfile P 0).w n=P.w n := …
```

**theorem** `ChatgptAudit.Thermal025.thermal_profile_tower_weights` (proof elided · prova elidida)

```lean
theorem thermal_profile_tower_weights (P : SiteProfile) (s : ℝ) (N : ℕ) :
    towerW (thermalProfile P s) N=gibbsWeights (towerW P N) s := …
```

**theorem** `ChatgptAudit.Thermal025.thermal_global_local_state` (proof elided · prova elidida)

```lean
theorem thermal_global_local_state (P : SiteProfile) (s : ℝ) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    omegaState (thermalProfile P s) (towerPi (thermalProfile P s) a)=
      towerGibbsState P N s (towerPi P a) := …
```

**theorem** `ChatgptAudit.Thermal025.thermal_tower_marginal` (proof elided · prova elidida)

```lean
theorem thermal_tower_marginal (P : SiteProfile) (s : ℝ) {L N : ℕ} (hLN : L≤N)
    (a : Matrix (chainIdx L) (chainIdx L) ℂ) :
    towerGibbsState P N s (towerPi P a)=towerGibbsState P L s (towerPi P a) := …
```

**theorem** `ChatgptAudit.Thermal025.thermal_tower_marginal_weights` (proof elided · prova elidida)

```lean
theorem thermal_tower_marginal_weights (P : SiteProfile) (s : ℝ) {L N : ℕ} (hLN : L≤N)
    (i : chainIdx L) :
    towerGibbsState P N s (towerPi P (Matrix.diagonal (Pi.single i (1:ℂ))))=
      (gibbsWeights (towerW P L) s i:ℂ) := …
```

**theorem** `ChatgptAudit.Thermal025.thermal_global_state_faithful` (proof elided · prova elidida)

```lean
theorem thermal_global_state_faithful (P : SiteProfile) (s : ℝ)
    (A : TowerHilbert (thermalProfile P s) →L[ℂ] TowerHilbert (thermalProfile P s))
    (hA : A∈theFactorObject (thermalProfile P s))
    (hz : omegaState (thermalProfile P s) (star A*A)=0) : A=0 := …
```

**theorem** `ChatgptAudit.Thermal025.thermal_profile_uniform` (proof elided · prova elidida)

```lean
theorem thermal_profile_uniform (P : SiteProfile) (q : ℝ) (hP : ∀ n, P.w n=q) (s : ℝ) (n : ℕ) :
    (thermalProfile P s).w n=gibbsWeights (siteW q) s 0 := …
```

**theorem** `ChatgptAudit.Thermal025.thermal_tower_entropy_uniform` (proof elided · prova elidida)

```lean
theorem thermal_tower_entropy_uniform (P : SiteProfile) (q : ℝ) (hP : ∀ n, P.w n=q) (s : ℝ) (N : ℕ) :
    finiteEntropy (gibbsWeights (towerW P N) s)=
      ((N:ℝ)+1)*finiteEntropy (gibbsWeights (siteW q) s) := …
```

### `TGLExt.TracialCentralizerExpectation` · v320 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TracialCentralizerExpectation.lean)

**theorem** `ChatgptAudit.omega_product_inner` (proof elided · prova elidida)

```lean
theorem omega_product_inner (x y : TowerHilbert P →L[ℂ] TowerHilbert P) :
    omegaState P (x*y) = inner ℂ (star x (hOmega P)) (y (hOmega P)) := …
```

**theorem** `ChatgptAudit.centralizer_from_expectations` (proof elided · prova elidida)

```lean
theorem centralizer_from_expectations (x : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hx : x ∈ theFactorObject P)
    (hc : ∀ N, towerExpectation P N x ∈ omegaCentralizer P) : x ∈ omegaCentralizer P := …
```

**theorem** `ChatgptAudit.half_profile_weights` (proof elided · prova elidida)

```lean
theorem half_profile_weights (hp : ∀ n, P.w n = 1/2) (N : ℕ)
    (i j : chainIdx N) : towerW P N i = towerW P N j := …
```

**theorem** `ChatgptAudit.half_profile_local_centralizer` (proof elided · prova elidida)

```lean
theorem half_profile_local_centralizer (hp : ∀ n, P.w n = 1/2) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) : towerPi P a ∈ omegaCentralizer P := …
```

**theorem** `ChatgptAudit.half_profile_centralizer_is_factor` (proof elided · prova elidida)

```lean
theorem half_profile_centralizer_is_factor (hp : ∀ n, P.w n = 1/2)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) :
    x ∈ omegaCentralizer P ↔ x ∈ theFactorObject P := …
```

**def** `ChatgptAudit.tracialExpectationInput`

```lean
def tracialExpectationInput (P : SiteProfile) (hp : ∀ n, P.w n = 1/2) : ExpectationInput P where
  E := id
  into := fun x hx => (half_profile_centralizer_is_factor hp x).mpr hx
  fixes := fun _ _ => rfl
  ortho := by
    intro a ha b hb
    simp only [id_eq,sub_self,mul_zero]
    simp [omegaState]
```

**theorem** `ChatgptAudit.tracial_expectation_is_identity` (proof elided · prova elidida)

```lean
theorem tracial_expectation_is_identity (hp : ∀ n, P.w n = 1/2)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) : (tracialExpectationInput P hp).E x = x := …
```

### `TGLExt.TransportedScreenControls` · v320 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TransportedScreenControls.lean)

**theorem** `ChatgptAudit.Screen014.zero_generator_frames_constant` (proof elided · prova elidida)

```lean
theorem zero_generator_frames_constant (V : VectorField4) (x : Coordinate4) (F : Tensor4)
    (P : LocalFrameFlow univ V (fun _ => 0) x F)
    (t : ℝ) (ht : t∈Ioo (-P.radius) P.radius) : P.frame t=F := …
```

**theorem** `ChatgptAudit.Screen014.flat_frame_flow_control` (proof elided · prova elidida)

```lean
theorem flat_frame_flow_control :
    ∃ P : LocalFrameFlow univ (fun _ => horizonControlDirection) (fun _ => 0)
      0 ChatgptAudit.flatNullFrame,
      ∀ t∈Ioo (-P.radius) P.radius, screenColumns (P.frame t)=flatScreenVectors := …
```

**def** `ChatgptAudit.Screen014.expandingFactor`

```lean
def expandingFactor (x : Coordinate4) : ℝ := Real.exp (-2*x 0)
```

**def** `ChatgptAudit.Screen014.expandingNullVelocity`

```lean
def expandingNullVelocity (x : Coordinate4) : Coordinate4 := expandingFactor x • horizonControlDirection
```

**def** `ChatgptAudit.Screen014.expandingGradientMatrix`

```lean
def expandingGradientMatrix : Tensor4 := !![-1,1,0,0; -1,1,0,0; 0,0,1,0; 0,0,0,1]
```

**theorem** `ChatgptAudit.Screen014.expanding_factor_partial` (proof elided · prova elidida)

```lean
theorem expanding_factor_partial (x : Coordinate4) (i : Fin 4) :
    coordinatePartial expandingFactor x i=
      -2*expandingFactor x*(Pi.single i (1:ℝ) : Coordinate4) 0 := …
```

**theorem** `ChatgptAudit.Screen014.expanding_velocity_partial` (proof elided · prova elidida)

```lean
theorem expanding_velocity_partial (x : Coordinate4) (i : Fin 4) :
    vectorPartial expandingNullVelocity x i=
      (-2*expandingFactor x*(Pi.single i (1:ℝ) : Coordinate4) 0) • horizonControlDirection := …
```

**theorem** `ChatgptAudit.Screen014.expanding_velocity_gradient` (proof elided · prova elidida)

```lean
theorem expanding_velocity_gradient (x : Coordinate4) :
    covariantVectorGradient controlConformalConnection expandingNullVelocity x=
      expandingFactor x • expandingGradientMatrix := …
```

**theorem** `ChatgptAudit.Screen014.expanding_velocity_null` (proof elided · prova elidida)

```lean
theorem expanding_velocity_null (x : Coordinate4) :
    tensorQuad (controlConformalMetric x) (expandingNullVelocity x)=0 := …
```

**theorem** `ChatgptAudit.Screen014.expanding_velocity_geodesic` (proof elided · prova elidida)

```lean
theorem expanding_velocity_geodesic (x : Coordinate4) :
    vectorAcceleration controlConformalConnection expandingNullVelocity x=0 := …
```

**theorem** `ChatgptAudit.Screen014.expanding_velocity_expansion` (proof elided · prova elidida)

```lean
theorem expanding_velocity_expansion (x : Coordinate4) :
    vectorExpansion controlConformalConnection expandingNullVelocity x=2*expandingFactor x := …
```

**theorem** `ChatgptAudit.Screen014.expanding_velocity_smooth` (proof elided · prova elidida)

```lean
theorem expanding_velocity_smooth : SmoothVectorOn univ expandingNullVelocity := …
```

**theorem** `ChatgptAudit.Screen014.expanding_metric_smooth` (proof elided · prova elidida)

```lean
theorem expanding_metric_smooth : SmoothMatrixOn univ controlConformalMetric := …
```

**theorem** `ChatgptAudit.Screen014.expanding_connection_smooth` (proof elided · prova elidida)

```lean
theorem expanding_connection_smooth : SmoothConnectionOn univ controlConformalConnection := …
```

**theorem** `ChatgptAudit.Screen014.expanding_metric_symmetric` (proof elided · prova elidida)

```lean
theorem expanding_metric_symmetric (x : Coordinate4) :
    (controlConformalMetric x)ᵀ=controlConformalMetric x := …
```

**theorem** `ChatgptAudit.Screen014.expanding_metric_inverse` (proof elided · prova elidida)

```lean
theorem expanding_metric_inverse (x : Coordinate4) :
    controlConformalInverse x*controlConformalMetric x=1 := …
```

**theorem** `ChatgptAudit.Screen014.expanding_connection_compatible` (proof elided · prova elidida)

```lean
theorem expanding_connection_compatible :
    MetricCompatibleOn univ controlConformalMetric controlConformalConnection := …
```

**def** `ChatgptAudit.Screen014.expandingInitialFrame`

```lean
def expandingInitialFrame :
    Screen013.NormalizedNullFrame (controlConformalMetric 0) (expandingNullVelocity 0) := by
  have hg0 : controlConformalMetric 0=eta4 := by
    simp [controlConformalMetric,controlConformalFactor]
  have hv0 : expandingNullVelocity 0=horizonControlDirection := by
    simp [expandingNullVelocity,expandingFactor]
  rw [hg0,hv0]
  refine {
    frame := ChatgptAudit.flatNullFrame
    inverse := flatNullInverse
    right_inverse := flat_null_inverse
    gram := flat_null_gram
    first_column := ?_ }
  intro a
  fin_cases a <;> rfl
```

**theorem** `ChatgptAudit.Screen014.expanding_screen_nonconstant` (proof elided · prova elidida)

```lean
theorem expanding_screen_nonconstant :
    ∃ curve : ℝ → Coordinate4, curve 0=0 ∧
      ∃ S : GeometricScreenAlong controlConformalMetric controlConformalConnection expandingNullVelocity curve,
        inducedArea controlConformalMetric curve S.vectors 0=1 ∧
        HasDerivAt (inducedArea controlConformalMetric curve S.vectors) 2 0 ∧
        ¬ (∀ᶠ t in 𝓝 (0:ℝ), inducedArea controlConformalMetric curve S.vectors t=1) := …
```

**theorem** `ChatgptAudit.Screen014.expanding_background_curvature` (proof elided · prova elidida)

```lean
theorem expanding_background_curvature :
    coordinateCurvature controlConformalConnection (0:Coordinate4) 1 2 1 2=1 := …
```

### `TGLExt.TransportedScreenExistence` · v320 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TransportedScreenExistence.lean)

**def** `ChatgptAudit.Screen014.frameWithVelocity`

```lean
def frameWithVelocity (v : Coordinate4) (F : Tensor4) : Tensor4 :=
  fun a => ![v a,F a 1,F a 2,F a 3]
```

**theorem** `ChatgptAudit.Screen014.velocity_frame_first` (proof elided · prova elidida)

```lean
theorem velocity_frame_first (v : Coordinate4) (F : Tensor4) :
    ∀ a, frameWithVelocity v F a 0=v a := …
```

**theorem** `ChatgptAudit.Screen014.velocity_frame_screen` (proof elided · prova elidida)

```lean
theorem velocity_frame_screen (v : Coordinate4) (F : Tensor4) :
    screenColumns (frameWithVelocity v F)=screenColumns F := …
```

**theorem** `ChatgptAudit.Screen014.screen_gram_symmetric` (proof elided · prova elidida)

```lean
theorem screen_gram_symmetric (g : Tensor4) (hg : gᵀ=g) (S : ScreenVectors) :
    (screenGram g S)ᵀ=screenGram g S := …
```

**theorem** `ChatgptAudit.Screen014.screen_gram_continuous_components` (proof elided · prova elidida)

```lean
theorem screen_gram_continuous_components (g : ℝ → Tensor4) (S : ℝ → ScreenVectors) (t : ℝ)
    (hg : ∀ a b, ContinuousAt (fun s => g s a b) t)
    (hS : ∀ a i, ContinuousAt (fun s => S s a i) t) :
    ∀ i j, ContinuousAt (fun s => screenGram (g s) (S s) i j) t := …
```

**theorem** `ChatgptAudit.Screen014.normalized_initial_pair` (proof elided · prova elidida)

```lean
theorem normalized_initial_pair (g : Tensor4) (v : Coordinate4)
    (F : Screen013.NormalizedNullFrame g v) (j : Fin 4) :
    tensorPair g v (fun a => F.frame a j)=(nullScreenGram (-1)) 0 j := …
```

**theorem** `ChatgptAudit.Screen014.flow_raw_gram_row` (proof elided · prova elidida)

```lean
theorem flow_raw_gram_row (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (V : VectorField4)
    (hm : MetricCompatibleOn U g Gamma) (hgs : ∀ y∈U, (g y)ᵀ=g y)
    (hg : SmoothMatrixOn U g) (hV : SmoothVectorOn U V)
    (hn : ∀ y∈U, tensorQuad (g y) (V y)=0)
    (hgeo : Set.EqOn (vectorAcceleration Gamma V) (fun _ => 0) U)
    (x : Coordinate4) (F : Screen013.NormalizedNullFrame (g x) (V x))
    (P : LocalFrameFlow U V (transportGenerator Gamma V) x F.frame)
    (t : ℝ) (ht : t∈Ioo (-P.radius) P.radius) :
    ∀ j, ((frameWithVelocity (V (P.curve t)) (P.frame t))ᵀ*g (P.curve t)*
      frameWithVelocity (V (P.curve t)) (P.frame t)) 0 j=(nullScreenGram (-1)) 0 j := …
```

**def** `ChatgptAudit.Screen014.flowScreenCertificate`

```lean
def flowScreenCertificate (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (V : VectorField4)
    (hm : MetricCompatibleOn U g Gamma) (hgs : ∀ y∈U, (g y)ᵀ=g y)
    (hg : SmoothMatrixOn U g) (hV : SmoothVectorOn U V)
    (hn : ∀ y∈U, tensorQuad (g y) (V y)=0)
    (hgeo : Set.EqOn (vectorAcceleration Gamma V) (fun _ => 0) U)
    (x : Coordinate4) (F : Screen013.NormalizedNullFrame (g x) (V x))
    (P : LocalFrameFlow U V (transportGenerator Gamma V) x F.frame)
    (t : ℝ) (ht : t∈Ioo (-P.radius) P.radius)
    (hnegative : screenGram (g (P.curve t)) (screenColumns (P.frame t)) 0 0 < 0)
    (hdet : 0 < (screenGram (g (P.curve t)) (screenColumns (P.frame t))).det) :
    NullScreenAt (g (P.curve t)) (covariantVectorGradient Gamma V (P.curve t))
      (V (P.curve t)) (screenColumns (P.frame t)) := …
```

**theorem** `ChatgptAudit.Screen014.flow_screen_positive_near_zero` (proof elided · prova elidida)

```lean
theorem flow_screen_positive_near_zero (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (V : VectorField4)
    (hg : SmoothMatrixOn U g) (x : Coordinate4) (hx : x∈U)
    (F : Screen013.NormalizedNullFrame (g x) (V x))
    (P : LocalFrameFlow U V (transportGenerator Gamma V) x F.frame) :
    ∀ᶠ t in 𝓝 (0:ℝ),
      screenGram (g (P.curve t)) (screenColumns (P.frame t)) 0 0 < 0 ∧
      0 < (screenGram (g (P.curve t)) (screenColumns (P.frame t))).det := …
```

**def** `ChatgptAudit.Screen014.geometricScreenFromFlow`

```lean
def geometricScreenFromFlow (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (V : VectorField4)
    (hm : MetricCompatibleOn U g Gamma) (hgs : ∀ y∈U, (g y)ᵀ=g y)
    (hg : SmoothMatrixOn U g) (hV : SmoothVectorOn U V)
    (hn : ∀ y∈U, tensorQuad (g y) (V y)=0)
    (hgeo : Set.EqOn (vectorAcceleration Gamma V) (fun _ => 0) U)
    (x : Coordinate4) (hx : x∈U) (F : Screen013.NormalizedNullFrame (g x) (V x))
    (P : LocalFrameFlow U V (transportGenerator Gamma V) x F.frame) :
    GeometricScreenAlong g Gamma V P.curve := …
```

**theorem** `ChatgptAudit.Screen014.flow_screen_area_derivative_zero` (proof elided · prova elidida)

```lean
theorem flow_screen_area_derivative_zero (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (V : VectorField4)
    (hm : MetricCompatibleOn U g Gamma) (hgs : ∀ y∈U, (g y)ᵀ=g y)
    (hg : SmoothMatrixOn U g) (hV : SmoothVectorOn U V)
    (hn : ∀ y∈U, tensorQuad (g y) (V y)=0)
    (hgeo : Set.EqOn (vectorAcceleration Gamma V) (fun _ => 0) U)
    (x : Coordinate4) (_hx : x∈U) (F : Screen013.NormalizedNullFrame (g x) (V x))
    (P : LocalFrameFlow U V (transportGenerator Gamma V) x F.frame) :
    HasDerivAt (inducedArea g P.curve (fun t => screenColumns (P.frame t)))
      (vectorExpansion Gamma V x) 0 := …
```

**theorem** `ChatgptAudit.Screen014.geometric_screen_area_rate` (proof elided · prova elidida)

```lean
theorem geometric_screen_area_rate (U : Set Coordinate4) (hU : IsOpen U)
    (g : TensorField4) (Gamma : ConnectionField4) (V : VectorField4)
    (hg : SmoothMatrixOn U g) (hm : MetricCompatibleOn U g Gamma)
    (hgeo : Set.EqOn (vectorAcceleration Gamma V) (fun _ => 0) U)
    (curve : ℝ → Coordinate4) (S : GeometricScreenAlong g Gamma V curve)
    (hmem : ∀ᶠ t in 𝓝[<] (0:ℝ), curve t∈U) :
    ∀ᶠ t in 𝓝[<] (0:ℝ), HasDerivAt (inducedArea g curve S.vectors)
      (vectorExpansion Gamma V (curve t)*inducedArea g curve S.vectors t) t := …
```

**theorem** `ChatgptAudit.Screen014.local_levi_civita_transported_screen` (proof elided · prova elidida)

```lean
theorem local_levi_civita_transported_screen (U : Set Coordinate4) (hU : IsOpen U)
    (E D : TensorField4) (V : VectorField4)
    (hED : ∀ y∈U, E y*D y=1) (hDE : ∀ y∈U, D y*E y=1)
    (hE : SmoothMatrixOn U E) (hD : SmoothMatrixOn U D) (hV : SmoothVectorOn U V)
    (hn : ∀ y∈U, tensorQuad (frameMetricField E y) (V y)=0)
    (hgeo : Set.EqOn (vectorAcceleration (frameLeviCivita E D) V) (fun _ => 0) U)
    (x : Coordinate4) (hx : x∈U) (hv : V x≠0) :
    ∃ curve : ℝ → Coordinate4, curve 0=x ∧ HasDerivAt curve (V x) 0 ∧
      ∃ S : GeometricScreenAlong (frameMetricField E) (frameLeviCivita E D) V curve,
        screenGram (frameMetricField E x) (S.vectors 0)=-1 ∧
        ∀ᶠ t in 𝓝[<] (0:ℝ), HasDerivAt (inducedArea (frameMetricField E) curve S.vectors)
          (vectorExpansion (frameLeviCivita E D) V (curve t)*
            inducedArea (frameMetricField E) curve S.vectors t) t := …
```

### `TGLExt.TransverseInitialData` · v320 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TransverseInitialData.lean)

**def** `ChatgptAudit.Flow018.transverseProjection`

```lean
def transverseProjection (v : Coordinate4) (ell : Coordinate4 →L[ℝ] ℝ) :
    Coordinate4 →L[ℝ] Coordinate4 :=
  ContinuousLinearMap.id ℝ Coordinate4-ell.smulRight v
```

**def** `ChatgptAudit.Flow018.initialPosition`

```lean
def initialPosition (p v : Coordinate4) (ell : Coordinate4 →L[ℝ] ℝ) (z : Coordinate4) :
    Coordinate4 := p+transverseProjection v ell z
```

**theorem** `ChatgptAudit.Flow018.exists_normalized_covector` (proof elided · prova elidida)

```lean
theorem exists_normalized_covector (v : Coordinate4) (hv : v≠0) :
    ∃ ell : Coordinate4 →L[ℝ] ℝ, ell v=1 := …
```

**theorem** `ChatgptAudit.Flow018.transverse_projection_decomposition` (proof elided · prova elidida)

```lean
theorem transverse_projection_decomposition (v : Coordinate4) (ell : Coordinate4 →L[ℝ] ℝ)
    (z : Coordinate4) : transverseProjection v ell z+ell z • v=z := …
```

**theorem** `ChatgptAudit.Flow018.transverse_projection_velocity` (proof elided · prova elidida)

```lean
theorem transverse_projection_velocity (v : Coordinate4) (ell : Coordinate4 →L[ℝ] ℝ)
    (hell : ell v=1) : transverseProjection v ell v=0 := …
```

**theorem** `ChatgptAudit.Flow018.initial_position_in_section` (proof elided · prova elidida)

```lean
theorem initial_position_in_section (p v : Coordinate4) (ell : Coordinate4 →L[ℝ] ℝ)
    (hell : ell v=1) (z : Coordinate4) : ell (initialPosition p v ell z-p)=0 := …
```

**theorem** `ChatgptAudit.Flow018.initial_position_shift` (proof elided · prova elidida)

```lean
theorem initial_position_shift (p v : Coordinate4) (ell : Coordinate4 →L[ℝ] ℝ)
    (hell : ell v=1) (z : Coordinate4) (s : ℝ) :
    initialPosition p v ell (z+s • v)=initialPosition p v ell z := …
```

**theorem** `ChatgptAudit.Flow018.initial_time_shift` (proof elided · prova elidida)

```lean
theorem initial_time_shift (v : Coordinate4) (ell : Coordinate4 →L[ℝ] ℝ)
    (hell : ell v=1) (z : Coordinate4) (s : ℝ) : ell (z+s • v)=ell z+s := …
```

**theorem** `ChatgptAudit.Flow018.initial_position_smooth` (proof elided · prova elidida)

```lean
theorem initial_position_smooth (p v : Coordinate4) (ell : Coordinate4 →L[ℝ] ℝ) :
    ContDiff ℝ ∞ (initialPosition p v ell) := …
```

**def** `ChatgptAudit.Flow018.transportedNullSeed`

```lean
def transportedNullSeed (A B : TensorField4) (p v : Coordinate4) (x : Coordinate4) : Coordinate4 :=
  (B x).mulVec ((A p).mulVec v)
```

**theorem** `ChatgptAudit.Flow018.transported_seed_initial` (proof elided · prova elidida)

```lean
theorem transported_seed_initial (A B : TensorField4) (p v : Coordinate4)
    (hBA : B p*A p=1) : transportedNullSeed A B p v p=v := …
```

**theorem** `ChatgptAudit.Flow018.transported_seed_null` (proof elided · prova elidida)

```lean
theorem transported_seed_null (A B : TensorField4) (p v x : Coordinate4)
    (hAB : A x*B x=1) (hn : tensorQuad (frameMetricField A p) v=0) :
    tensorQuad (frameMetricField A x) (transportedNullSeed A B p v x)=0 := …
```

**theorem** `ChatgptAudit.Flow018.transported_seed_nonzero` (proof elided · prova elidida)

```lean
theorem transported_seed_nonzero (A B : TensorField4) (p v x : Coordinate4)
    (hBA : B p*A p=1) (hAB : A x*B x=1) (hv : v≠0) :
    transportedNullSeed A B p v x≠0 := …
```

**theorem** `ChatgptAudit.Flow018.transported_seed_smooth` (proof elided · prova elidida)

```lean
theorem transported_seed_smooth (U : Set Coordinate4) (A B : TensorField4)
    (hB : SmoothMatrixOn U B) (p v : Coordinate4) :
    ContDiffOn ℝ ∞ (transportedNullSeed A B p v) U := …
```

### `TGLExt.TwoLevelSchrodinger` · v320 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TwoLevelSchrodinger.lean)

**def** `ChatgptAudit.Unitary022.flowVelocity`

```lean
def flowVelocity (a b frequency t : ℝ) : PairMatrix :=
  (-frequency*Real.sin (frequency*t):ℂ) • 1+
    (-Complex.I*(frequency*Real.cos (frequency*t):ℂ)) • axisHamiltonian a b
```

**theorem** `ChatgptAudit.Unitary022.frequency_cos_derivative` (proof elided · prova elidida)

```lean
theorem frequency_cos_derivative (frequency t : ℝ) :
    HasDerivAt (fun s => Real.cos (frequency*s)) (-frequency*Real.sin (frequency*t)) t := …
```

**theorem** `ChatgptAudit.Unitary022.frequency_sin_derivative` (proof elided · prova elidida)

```lean
theorem frequency_sin_derivative (frequency t : ℝ) :
    HasDerivAt (fun s => Real.sin (frequency*s)) (frequency*Real.cos (frequency*t)) t := …
```

**theorem** `ChatgptAudit.Unitary022.pair_flow_derivative` (proof elided · prova elidida)

```lean
theorem pair_flow_derivative (a b frequency t : ℝ) (i j : Fin 2) :
    HasDerivAt (fun s => pairFlow a b frequency s i j) (flowVelocity a b frequency t i j) t := …
```

**theorem** `ChatgptAudit.Unitary022.velocity_is_schrodinger` (proof elided · prova elidida)

```lean
theorem velocity_is_schrodinger (a b frequency t : ℝ) (h : a^2+b^2=1) :
    flowVelocity a b frequency t=
      (-Complex.I) • (pairHamiltonian a b frequency*pairFlow a b frequency t) := …
```

**theorem** `ChatgptAudit.Unitary022.pair_flow_schrodinger` (proof elided · prova elidida)

```lean
theorem pair_flow_schrodinger (a b frequency t : ℝ) (h : a^2+b^2=1) (i j : Fin 2) :
    HasDerivAt (fun s => pairFlow a b frequency s i j)
      (((-Complex.I) • (pairHamiltonian a b frequency*pairFlow a b frequency t)) i j) t := …
```

**def** `ChatgptAudit.Unitary022.initialPair`

```lean
def initialPair (u v : ℝ) : Fin 2 → ℂ := ![(u:ℂ),(v:ℂ)]
```

**def** `ChatgptAudit.Unitary022.evolvedPair`

```lean
def evolvedPair (a b frequency u v t : ℝ) : Fin 2 → ℂ :=
  pairFlow a b frequency t *ᵥ initialPair u v
```

**theorem** `ChatgptAudit.Unitary022.evolved_pair_zero` (proof elided · prova elidida)

```lean
theorem evolved_pair_zero (a b frequency u v : ℝ) :
    evolvedPair a b frequency u v 0=initialPair u v := …
```

**theorem** `ChatgptAudit.Unitary022.evolved_pair_first` (proof elided · prova elidida)

```lean
theorem evolved_pair_first (a b frequency u v t : ℝ) :
    evolvedPair a b frequency u v t 0=
      (u*Real.cos (frequency*t):ℂ)-Complex.I*((a*u+b*v)*Real.sin (frequency*t):ℂ) := …
```

**theorem** `ChatgptAudit.Unitary022.evolved_pair_second` (proof elided · prova elidida)

```lean
theorem evolved_pair_second (a b frequency u v t : ℝ) :
    evolvedPair a b frequency u v t 1=
      (v*Real.cos (frequency*t):ℂ)-Complex.I*((b*u-a*v)*Real.sin (frequency*t):ℂ) := …
```

### `TGLExt.UniformQuadraticResponse` · v320 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/UniformQuadraticResponse.lean)

**def** `ChatgptAudit.Response028.amplitudeResponse`

```lean
def amplitudeResponse (b : SummableAmplitude) (frequency : ℝ) : ℝ :=
  -Real.log 2*amplitudeMass b*frequency^2
```

**theorem** `ChatgptAudit.Response028.regular_parameter_ratio` (proof elided · prova elidida)

```lean
theorem regular_parameter_ratio (frequency t : ℝ) (ht : t≠0) :
    regularParameter (frequency*t)/t^2=frequency^2/(1+(frequency*t)^2) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_relative_scaled_bound` (proof elided · prova elidida)

```lean
theorem amplitude_relative_scaled_bound (b : SummableAmplitude) (frequency t : ℝ) :
    0 ≤ amplitudeRelativeEntropy b (frequency*t)/t^2 ∧
      amplitudeRelativeEntropy b (frequency*t)/t^2≤
        (9/2)*frequency^4*t^2*amplitudeSquareMass b := …
```

**theorem** `ChatgptAudit.Response028.amplitude_prefix_relative_scaled_bound` (proof elided · prova elidida)

```lean
theorem amplitude_prefix_relative_scaled_bound (b : SummableAmplitude) (frequency t : ℝ) (N : ℕ) :
    0 ≤ prefixRelativeEntropy thirdThermalReference (amplitudeProfile b (frequency*t)) N/t^2 ∧
      prefixRelativeEntropy thirdThermalReference (amplitudeProfile b (frequency*t)) N/t^2≤
        (9/2)*frequency^4*t^2*amplitudeSquareMass b := …
```

**theorem** `ChatgptAudit.Response028.regular_parameter_ratio_along` (proof elided · prova elidida)

```lean
theorem regular_parameter_ratio_along (frequency : ℝ) (time : α → ℝ)
    (ht : Tendsto time l (𝓝 0)) (hne : ∀ᶠ x in l, time x≠0) :
    Tendsto (fun x => regularParameter (frequency*time x)/(time x)^2) l (𝓝 (frequency^2)) := …
```

**theorem** `ChatgptAudit.Response028.quadratic_error_bound_tendsto` (proof elided · prova elidida)

```lean
theorem quadratic_error_bound_tendsto (b : SummableAmplitude) (frequency : ℝ) (time : α → ℝ)
    (ht : Tendsto time l (𝓝 0)) :
    Tendsto (fun x => (9/2)*frequency^4*(time x)^2*amplitudeSquareMass b) l (𝓝 0) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_relative_quadratic_along` (proof elided · prova elidida)

```lean
theorem amplitude_relative_quadratic_along (b : SummableAmplitude) (frequency : ℝ) (time : α → ℝ)
    (ht : Tendsto time l (𝓝 0)) :
    Tendsto (fun x => amplitudeRelativeEntropy b (frequency*time x)/(time x)^2) l (𝓝 0) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_prefix_relative_quadratic_along` (proof elided · prova elidida)

```lean
theorem amplitude_prefix_relative_quadratic_along (b : SummableAmplitude) (frequency : ℝ)
    (cutoff : α → ℕ) (time : α → ℝ) (ht : Tendsto time l (𝓝 0)) :
    Tendsto (fun x => prefixRelativeEntropy thirdThermalReference
      (amplitudeProfile b (frequency*time x)) (cutoff x)/(time x)^2) l (𝓝 0) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_modular_quadratic_along` (proof elided · prova elidida)

```lean
theorem amplitude_modular_quadratic_along (b : SummableAmplitude) (frequency : ℝ) (time : α → ℝ)
    (ht : Tendsto time l (𝓝 0)) (hne : ∀ᶠ x in l, time x≠0) :
    Tendsto (fun x => amplitudeModularIncrement b (frequency*time x)/(time x)^2) l
      (𝓝 (amplitudeResponse b frequency)) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_entropy_quadratic_along` (proof elided · prova elidida)

```lean
theorem amplitude_entropy_quadratic_along (b : SummableAmplitude) (frequency : ℝ) (time : α → ℝ)
    (ht : Tendsto time l (𝓝 0)) (hne : ∀ᶠ x in l, time x≠0) :
    Tendsto (fun x => amplitudeEntropyIncrement b (frequency*time x)/(time x)^2) l
      (𝓝 (amplitudeResponse b frequency)) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_prefix_modular_joint` (proof elided · prova elidida)

```lean
theorem amplitude_prefix_modular_joint (b : SummableAmplitude) (frequency : ℝ)
    (cutoff : α → ℕ) (time : α → ℝ) (hN : Tendsto cutoff l atTop)
    (ht : Tendsto time l (𝓝 0)) (hne : ∀ᶠ x in l, time x≠0) :
    Tendsto (fun x => prefixModularIncrement thirdThermalReference
      (amplitudeProfile b (frequency*time x)) (cutoff x)/(time x)^2) l
      (𝓝 (amplitudeResponse b frequency)) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_prefix_entropy_joint` (proof elided · prova elidida)

```lean
theorem amplitude_prefix_entropy_joint (b : SummableAmplitude) (frequency : ℝ)
    (cutoff : α → ℕ) (time : α → ℝ) (hN : Tendsto cutoff l atTop)
    (ht : Tendsto time l (𝓝 0)) (hne : ∀ᶠ x in l, time x≠0) :
    Tendsto (fun x => prefixEntropyIncrement thirdThermalReference
      (amplitudeProfile b (frequency*time x)) (cutoff x)/(time x)^2) l
      (𝓝 (amplitudeResponse b frequency)) := …
```

**theorem** `ChatgptAudit.Response028.past_time_nonzero` (proof elided · prova elidida)

```lean
theorem past_time_nonzero : ∀ᶠ t : ℝ in 𝓝[<] 0, t≠0 := …
```

**theorem** `ChatgptAudit.Response028.amplitude_modular_quadratic_limit` (proof elided · prova elidida)

```lean
theorem amplitude_modular_quadratic_limit (b : SummableAmplitude) (frequency : ℝ) :
    Tendsto (fun t => amplitudeModularIncrement b (frequency*t)/t^2) (𝓝[<] 0)
      (𝓝 (amplitudeResponse b frequency)) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_relative_quadratic_limit` (proof elided · prova elidida)

```lean
theorem amplitude_relative_quadratic_limit (b : SummableAmplitude) (frequency : ℝ) :
    Tendsto (fun t => amplitudeRelativeEntropy b (frequency*t)/t^2) (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Response028.amplitude_entropy_quadratic_limit` (proof elided · prova elidida)

```lean
theorem amplitude_entropy_quadratic_limit (b : SummableAmplitude) (frequency : ℝ) :
    Tendsto (fun t => amplitudeEntropyIncrement b (frequency*t)/t^2) (𝓝[<] 0)
      (𝓝 (amplitudeResponse b frequency)) := …
```

### `TGLExt.UnitaryClausiusBridge` · v320 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/UnitaryClausiusBridge.lean)

**theorem** `ChatgptAudit.Unitary022.unitary_matching_gives_clausius` (proof elided · prova elidida)

```lean
theorem unitary_matching_gives_clausius (a b frequency u v : ℝ)
    (hs : u^2+v^2=1) (hu : 0<u) (hv : 0<v) (rate eta : ℝ) (area heat : ℝ → ℝ)
    (hheat : Tendsto (fun t => microscopicHeatError (unitaryStateCurve a b frequency u v hs)
      rate heat t/t^2) (𝓝[<] 0) (𝓝 0))
    (harea : Tendsto (fun t => microscopicAreaError (unitaryStateCurve a b frequency u v hs)
      eta area t/t^2) (𝓝[<] 0) (𝓝 0)) :
    Tendsto (fun t => horizonBalancePrimitive rate eta area heat t/t^2) (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Unitary022.unitary_heat_matching_requires_matter` (proof elided · prova elidida)

```lean
theorem unitary_heat_matching_requires_matter
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x direction : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x direction) (T : TensorField4)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ i j, DifferentiableOn ℝ (fun y => T y i j) U)
    (a b frequency u v rate : ℝ) (hs : u^2+v^2=1) (hu : 0<u) (hv : 0<v) (hrate : rate≠0)
    (hheat : Tendsto (fun t => microscopicHeatError (unitaryStateCurve a b frequency u v hs)
      rate (constructedHeat P T rate hU hg hT) t/t^2) (𝓝[<] 0) (𝓝 0)) :
    tensorQuad (T x) direction= -unitaryResponse a b frequency u v/Real.pi := …
```

**theorem** `ChatgptAudit.Unitary022.positive_response_blocks_nonnegative_heat_matching` (proof elided · prova elidida)

```lean
theorem positive_response_blocks_nonnegative_heat_matching
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x direction : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x direction) (T : TensorField4)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ i j, DifferentiableOn ℝ (fun y => T y i j) U)
    (a b frequency u v rate : ℝ) (hs : u^2+v^2=1) (hu : 0<u) (hv : 0<v) (hrate : rate≠0)
    (hL : 0<unitaryResponse a b frequency u v) (hTnull : 0≤tensorQuad (T x) direction) :
    ¬Tendsto (fun t => microscopicHeatError (unitaryStateCurve a b frequency u v hs)
      rate (constructedHeat P T rate hU hg hT) t/t^2) (𝓝[<] 0) (𝓝 0) := …
```

**structure** `ChatgptAudit.Unitary022.UnitaryScreenMatching`

```lean
structure UnitaryScreenMatching
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x direction : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x direction) (T : TensorField4) (rate eta : ℝ)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ i j, DifferentiableOn ℝ (fun y => T y i j) U) where
  axis_a : ℝ
  axis_b : ℝ
  frequency : ℝ
  initial_u : ℝ
  initial_v : ℝ
  axis_normalized : axis_a^2+axis_b^2=1
  initial_normalized : initial_u^2+initial_v^2=1
  positive_u : 0 < initial_u
  positive_v : 0 < initial_v
  heat_matching : Tendsto (fun t => microscopicHeatError
    (unitaryStateCurve axis_a axis_b frequency initial_u initial_v initial_normalized) rate
    (constructedHeat P T rate hU hg hT) t/t^2) (𝓝[<] 0) (𝓝 0)
  area_matching : Tendsto (fun t => microscopicAreaError
    (unitaryStateCurve axis_a axis_b frequency initial_u initial_v initial_normalized) eta
    (inducedArea g P.curve P.screen.vectors) t/t^2) (𝓝[<] 0) (𝓝 0)
```

**theorem** `ChatgptAudit.Unitary022.unitary_screen_matching_produces_clausius` (proof elided · prova elidida)

```lean
theorem unitary_screen_matching_produces_clausius
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x direction : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x direction) (T : TensorField4) (rate eta : ℝ)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ i j, DifferentiableOn ℝ (fun y => T y i j) U)
    (M : UnitaryScreenMatching P T rate eta hU hg hT) :
    Tendsto (fun t => horizonBalancePrimitive rate eta (inducedArea g P.curve P.screen.vectors)
      (constructedHeat P T rate hU hg hT) t/t^2) (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Unitary022.einstein_from_unitary_microscopic_matching` (proof elided · prova elidida)

```lean
theorem einstein_from_unitary_microscopic_matching
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (A B T : TensorField4) (rate eta : ℝ) (hrate : rate≠0) (heta : eta≠0)
    (hAB : ∀ x∈U, A x*B x=1) (hBA : ∀ x∈U, B x*A x=1)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B)
    (hT : ∀ i j, DifferentiableOn ℝ (fun y => T y i j) U)
    (hsT : ∀ x∈U, (T x)ᵀ=T x)
    (hdT : ∀ x∈U, ∀ j, tensorFieldDivergence (inverseFrameMetricField B)
      (frameLeviCivita A B) T x j=0)
    (hmatch : ∀ x (hx : x∈U) direction (hv : direction≠0)
      (hn : tensorQuad (frameMetricField A x) direction=0),
      Nonempty (UnitaryScreenMatching
        (localEquilibriumScreen U hU A B hAB hBA hA hB x direction hx hv hn)
        T rate eta hU (frame_metric_smooth U A hA) hT)) :
    ∃ cosmological : ℝ, ∀ x∈U,
      frameEinsteinTensor A B x+cosmological • frameMetricField A x=(2*Real.pi/eta) • T x := …
```

### `TGLExt.UnitaryEntropyResponse` · v320 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/UnitaryEntropyResponse.lean)

**def** `ChatgptAudit.Unitary022.unitaryResponse`

```lean
def unitaryResponse (a b frequency u v : ℝ) : ℝ :=
  frequency^2*transferCoefficient a b u v*Real.log (v^2/u^2)
```

**theorem** `ChatgptAudit.Unitary022.unitary_modular_increment` (proof elided · prova elidida)

```lean
theorem unitary_modular_increment (a b frequency u v t : ℝ) (hu : 0<u) (hv : 0<v) :
    modularIncrement (baseWeights u v) (pairWeights a b frequency u v t)=
      transferCoefficient a b u v*Real.sin (frequency*t)^2*Real.log (v^2/u^2) := …
```

**theorem** `ChatgptAudit.Unitary022.unitary_modular_quadratic_limit` (proof elided · prova elidida)

```lean
theorem unitary_modular_quadratic_limit (a b frequency u v : ℝ) (hu : 0<u) (hv : 0<v) :
    Tendsto (fun t => modularIncrement (baseWeights u v) (pairWeights a b frequency u v t)/t^2)
      (𝓝[<] (0:ℝ)) (𝓝 (unitaryResponse a b frequency u v)) := …
```

**theorem** `ChatgptAudit.Unitary022.unitary_entropy_quadratic_limit` (proof elided · prova elidida)

```lean
theorem unitary_entropy_quadratic_limit (a b frequency u v : ℝ)
    (hs : u^2+v^2=1) (hu : 0<u) (hv : 0<v) :
    Tendsto (fun t => (finiteEntropy (pairWeights a b frequency u v t)-finiteEntropy (baseWeights u v))/t^2)
      (𝓝[<] (0:ℝ)) (𝓝 (unitaryResponse a b frequency u v)) := …
```

**theorem** `ChatgptAudit.Unitary022.unitary_marginal_modular_trace` (proof elided · prova elidida)

```lean
theorem unitary_marginal_modular_trace (a b frequency u v t : ℝ) (h : a^2+b^2=1) :
    (modularIncrement (baseWeights u v) (pairWeights a b frequency u v t):ℂ)=
      Matrix.trace ((partialTraceRight (correlatedDensity (evolvedPair a b frequency u v t))-
        Matrix.diagonal (fun i => (baseWeights u v i:ℂ)))*diagonalModularGenerator (baseWeights u v)) := …
```

**theorem** `ChatgptAudit.Unitary022.unitary_heat_error_limit` (proof elided · prova elidida)

```lean
theorem unitary_heat_error_limit (a b frequency u v rate : ℝ)
    (hs : u^2+v^2=1) (hu : 0<u) (hv : 0<v) (heat : ℝ → ℝ) (coefficient : ℝ)
    (hq : Tendsto (fun t => heat t/t^2) (𝓝[<] (0:ℝ)) (𝓝 coefficient)) :
    Tendsto (fun t => microscopicHeatError (unitaryStateCurve a b frequency u v hs) rate heat t/t^2)
      (𝓝[<] (0:ℝ)) (𝓝 (coefficient-rate/(2*Real.pi)*unitaryResponse a b frequency u v)) := …
```

### `TGLExt.UnitaryMarginalDynamics` · v320 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/UnitaryMarginalDynamics.lean)

**def** `ChatgptAudit.Unitary022.pairTangent`

```lean
def pairTangent (a b frequency u v t : ℝ) : Fin 2 → ℝ :=
  ![2*frequency*transferCoefficient a b u v*Real.sin (frequency*t)*Real.cos (frequency*t),
    -(2*frequency*transferCoefficient a b u v*Real.sin (frequency*t)*Real.cos (frequency*t))]
```

**theorem** `ChatgptAudit.Unitary022.pair_weights_derivative` (proof elided · prova elidida)

```lean
theorem pair_weights_derivative (a b frequency u v t : ℝ) (i : Fin 2) :
    HasDerivAt (fun s => pairWeights a b frequency u v s i) (pairTangent a b frequency u v t i) t := …
```

**theorem** `ChatgptAudit.Unitary022.pair_weights_at_zero` (proof elided · prova elidida)

```lean
theorem pair_weights_at_zero (a b frequency u v : ℝ) :
    pairWeights a b frequency u v 0=baseWeights u v := …
```

**theorem** `ChatgptAudit.Unitary022.pair_tangent_at_zero` (proof elided · prova elidida)

```lean
theorem pair_tangent_at_zero (a b frequency u v : ℝ) :
    pairTangent a b frequency u v 0=0 := …
```

**def** `ChatgptAudit.Unitary022.unitaryStateCurve`

```lean
def unitaryStateCurve (a b frequency u v : ℝ) (hs : u^2+v^2=1) :
    DiagonalStateCurve (baseWeights u v) where
  weights := pairWeights a b frequency u v
  tangent := pairTangent a b frequency u v
  at_zero := fun i => congrFun (pair_weights_at_zero a b frequency u v) i
  trace_one := fun t => pair_weights_normalized a b frequency u v t hs
  derivative_zero := fun i => pair_weights_derivative a b frequency u v 0 i
  derivative_past := by
    filter_upwards [] with t
    exact pair_weights_derivative a b frequency u v t
  tangent_continuous := by
    intro i
    fin_cases i <;> dsimp [pairTangent] <;> fun_prop
```

**theorem** `ChatgptAudit.Unitary022.base_weights_positive` (proof elided · prova elidida)

```lean
theorem base_weights_positive (u v : ℝ) (hu : 0<u) (hv : 0<v) :
    ∀ i, 0<baseWeights u v i := …
```

**theorem** `ChatgptAudit.Unitary022.unitary_weights_positive_near` (proof elided · prova elidida)

```lean
theorem unitary_weights_positive_near (a b frequency u v : ℝ)
    (hs : u^2+v^2=1) (hu : 0<u) (hv : 0<v) :
    ∀ᶠ t in 𝓝 (0:ℝ), ∀ i, 0<pairWeights a b frequency u v t i := …
```

**theorem** `ChatgptAudit.Unitary022.unitary_relative_entropy_quadratic_zero` (proof elided · prova elidida)

```lean
theorem unitary_relative_entropy_quadratic_zero (a b frequency u v : ℝ)
    (hs : u^2+v^2=1) (hu : 0<u) (hv : 0<v) :
    Tendsto (fun t => diagonalRelativeEntropy (pairWeights a b frequency u v t) (baseWeights u v)/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Unitary022.frequency_sin_slope` (proof elided · prova elidida)

```lean
theorem frequency_sin_slope (frequency : ℝ) :
    Tendsto (fun t => Real.sin (frequency*t)/t) (𝓝[<] (0:ℝ)) (𝓝 frequency) := …
```

**theorem** `ChatgptAudit.Unitary022.frequency_sin_square_limit` (proof elided · prova elidida)

```lean
theorem frequency_sin_square_limit (frequency : ℝ) :
    Tendsto (fun t => Real.sin (frequency*t)^2/t^2) (𝓝[<] (0:ℝ)) (𝓝 (frequency^2)) := …
```

**theorem** `ChatgptAudit.Unitary022.unitary_first_weight_response` (proof elided · prova elidida)

```lean
theorem unitary_first_weight_response (a b frequency u v : ℝ) :
    Tendsto (fun t => (pairWeights a b frequency u v t 0-u^2)/t^2)
      (𝓝[<] (0:ℝ)) (𝓝 (frequency^2*transferCoefficient a b u v)) := …
```

### `TGLExt.UnitaryPartialTransport` · v320 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/UnitaryPartialTransport.lean)

**def** `ChatgptAudit.Transport027.unitaryPartialDomain`

```lean
def unitaryPartialDomain (e : E ≃ₗᵢ[ℂ] F) (T : E →ₗ.[ℂ] E) : Submodule ℂ F :=
  T.domain.comap e.symm.toLinearEquiv.toLinearMap
```

**def** `ChatgptAudit.Transport027.unitaryPartialInput`

```lean
def unitaryPartialInput (e : E ≃ₗᵢ[ℂ] F) (T : E →ₗ.[ℂ] E) :
    unitaryPartialDomain e T →ₗ[ℂ] T.domain where
  toFun x := ⟨e.symm (x : F),x.property⟩
  map_add' x y := Subtype.ext (e.symm.map_add (x : F) (y : F))
  map_smul' c x := Subtype.ext (e.symm.map_smul c (x : F))
```

**def** `ChatgptAudit.Transport027.unitaryPartial`

```lean
def unitaryPartial (e : E ≃ₗᵢ[ℂ] F) (T : E →ₗ.[ℂ] E) : F →ₗ.[ℂ] F where
  domain := unitaryPartialDomain e T
  toFun := e.toLinearEquiv.toLinearMap.comp (T.toFun.comp (unitaryPartialInput e T))
```

**theorem** `ChatgptAudit.Transport027.unitary_partial_domain_iff` (proof elided · prova elidida)

```lean
theorem unitary_partial_domain_iff (e : E ≃ₗᵢ[ℂ] F) (T : E →ₗ.[ℂ] E) (x : F) :
    x∈(unitaryPartial e T).domain ↔ e.symm x∈T.domain := …
```

**theorem** `ChatgptAudit.Transport027.unitary_partial_apply` (proof elided · prova elidida)

```lean
theorem unitary_partial_apply (e : E ≃ₗᵢ[ℂ] F) (T : E →ₗ.[ℂ] E)
    (x : (unitaryPartial e T).domain) :
    unitaryPartial e T x=e (T (unitaryPartialInput e T x)) := …
```

**theorem** `ChatgptAudit.Transport027.unitary_partial_input_coe` (proof elided · prova elidida)

```lean
theorem unitary_partial_input_coe (e : E ≃ₗᵢ[ℂ] F) (T : E →ₗ.[ℂ] E)
    (x : (unitaryPartial e T).domain) :
    (unitaryPartialInput e T x : E)=e.symm (x : F) := …
```

**def** `ChatgptAudit.Transport027.unitaryPartialLift`

```lean
def unitaryPartialLift (e : E ≃ₗᵢ[ℂ] F) (T : E →ₗ.[ℂ] E) (x : T.domain) :
    (unitaryPartial e T).domain :=
  ⟨e (x : E),by
    change e.symm (e (x : E))∈T.domain
    rw [e.symm_apply_apply]
    exact x.property⟩
```

**theorem** `ChatgptAudit.Transport027.unitary_partial_lift_coe` (proof elided · prova elidida)

```lean
theorem unitary_partial_lift_coe (e : E ≃ₗᵢ[ℂ] F) (T : E →ₗ.[ℂ] E) (x : T.domain) :
    (unitaryPartialLift e T x : F)=e (x : E) := …
```

**theorem** `ChatgptAudit.Transport027.unitary_partial_input_lift` (proof elided · prova elidida)

```lean
theorem unitary_partial_input_lift (e : E ≃ₗᵢ[ℂ] F) (T : E →ₗ.[ℂ] E) (x : T.domain) :
    unitaryPartialInput e T (unitaryPartialLift e T x)=x := …
```

**theorem** `ChatgptAudit.Transport027.unitary_partial_lift_apply` (proof elided · prova elidida)

```lean
theorem unitary_partial_lift_apply (e : E ≃ₗᵢ[ℂ] F) (T : E →ₗ.[ℂ] E) (x : T.domain) :
    unitaryPartial e T (unitaryPartialLift e T x)=e (T x) := …
```

**theorem** `ChatgptAudit.Transport027.unitary_partial_graph_iff` (proof elided · prova elidida)

```lean
theorem unitary_partial_graph_iff (e : E ≃ₗᵢ[ℂ] F) (T : E →ₗ.[ℂ] E) (x y : F) :
    (x,y)∈(unitaryPartial e T).graph ↔ (e.symm x,e.symm y)∈T.graph := …
```

**theorem** `ChatgptAudit.Transport027.unitary_partial_domain_dense` (proof elided · prova elidida)

```lean
theorem unitary_partial_domain_dense (e : E ≃ₗᵢ[ℂ] F) (T : E →ₗ.[ℂ] E)
    (hD : Dense (T.domain : Set E)) : Dense ((unitaryPartial e T).domain : Set F) := …
```

**theorem** `ChatgptAudit.Transport027.unitary_partial_closed` (proof elided · prova elidida)

```lean
theorem unitary_partial_closed (e : E ≃ₗᵢ[ℂ] F) (T : E →ₗ.[ℂ] E)
    (hT : T.IsClosed) : (unitaryPartial e T).IsClosed := …
```

**theorem** `ChatgptAudit.Transport027.unitary_partial_formal_adjoint` (proof elided · prova elidida)

```lean
theorem unitary_partial_formal_adjoint (e : E ≃ₗᵢ[ℂ] F) (T R : E →ₗ.[ℂ] E)
    (hTR : T.IsFormalAdjoint R) :
    (unitaryPartial e T).IsFormalAdjoint (unitaryPartial e R) := …
```

**theorem** `ChatgptAudit.Transport027.selfadjoint_weak_graph` (proof elided · prova elidida)

```lean
theorem selfadjoint_weak_graph [CompleteSpace E] (T : E →ₗ.[ℂ] E) (hD : Dense (T.domain : Set E))
    (hT : IsSelfAdjoint T) (x y : E)
    (hxy : ∀ z : T.domain, inner ℂ y (z : E)=inner ℂ x (T z)) : (x,y)∈T.graph := …
```

**theorem** `ChatgptAudit.Transport027.unitary_partial_selfadjoint` (proof elided · prova elidida)

```lean
theorem unitary_partial_selfadjoint [CompleteSpace E] [CompleteSpace F] (e : E ≃ₗᵢ[ℂ] F) (T : E →ₗ.[ℂ] E)
    (hD : Dense (T.domain : Set E)) (hT : IsSelfAdjoint T) :
    IsSelfAdjoint (unitaryPartial e T) := …
```

**theorem** `ChatgptAudit.Transport027.unitary_partial_positive` (proof elided · prova elidida)

```lean
theorem unitary_partial_positive (e : E ≃ₗᵢ[ℂ] F) (T : E →ₗ.[ℂ] E)
    (hT : ∀ z : T.domain, 0≤(inner ℂ (z : E) (T z)).re)
    (x : (unitaryPartial e T).domain) :
    0≤(inner ℂ (x : F) (unitaryPartial e T x)).re := …
```

### `TGLExt.UnitaryResponseControls` · v320 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/UnitaryResponseControls.lean)

**theorem** `ChatgptAudit.Unitary022.transfer_coefficient_expanded` (proof elided · prova elidida)

```lean
theorem transfer_coefficient_expanded (a b u v : ℝ) (h : a^2+b^2=1) :
    transferCoefficient a b u v=b^2*(v^2-u^2)+2*a*b*u*v := …
```

**theorem** `ChatgptAudit.Unitary022.control_initial_normalized` (proof elided · prova elidida)

```lean
theorem control_initial_normalized : ((3:ℝ)/5)^2+((4:ℝ)/5)^2=1 := …
```

**theorem** `ChatgptAudit.Unitary022.positive_axis_normalized` (proof elided · prova elidida)

```lean
theorem positive_axis_normalized : (0:ℝ)^2+1^2=1 := …
```

**theorem** `ChatgptAudit.Unitary022.negative_axis_normalized` (proof elided · prova elidida)

```lean
theorem negative_axis_normalized : ((-3:ℝ)/5)^2+((4:ℝ)/5)^2=1 := …
```

**theorem** `ChatgptAudit.Unitary022.positive_control_transfer` (proof elided · prova elidida)

```lean
theorem positive_control_transfer : transferCoefficient 0 1 (3/5) (4/5)=7/25 := …
```

**theorem** `ChatgptAudit.Unitary022.negative_control_transfer` (proof elided · prova elidida)

```lean
theorem negative_control_transfer : transferCoefficient (-3/5) (4/5) (3/5) (4/5)= -176/625 := …
```

**theorem** `ChatgptAudit.Unitary022.control_log_positive` (proof elided · prova elidida)

```lean
theorem control_log_positive : 0<Real.log ((16:ℝ)/9) := …
```

**theorem** `ChatgptAudit.Unitary022.positive_control_response` (proof elided · prova elidida)

```lean
theorem positive_control_response :
    unitaryResponse 0 1 1 (3/5) (4/5)=7/25*Real.log (16/9) := …
```

**theorem** `ChatgptAudit.Unitary022.negative_control_response` (proof elided · prova elidida)

```lean
theorem negative_control_response :
    unitaryResponse (-3/5) (4/5) 1 (3/5) (4/5)= -176/625*Real.log (16/9) := …
```

**theorem** `ChatgptAudit.Unitary022.positive_control_response_strict` (proof elided · prova elidida)

```lean
theorem positive_control_response_strict : 0<unitaryResponse 0 1 1 (3/5) (4/5) := …
```

**theorem** `ChatgptAudit.Unitary022.negative_control_response_strict` (proof elided · prova elidida)

```lean
theorem negative_control_response_strict : unitaryResponse (-3/5) (4/5) 1 (3/5) (4/5)<0 := …
```

**theorem** `ChatgptAudit.Unitary022.positive_control_entropy_limit` (proof elided · prova elidida)

```lean
theorem positive_control_entropy_limit :
    Tendsto (fun t => (finiteEntropy (pairWeights 0 1 1 (3/5) (4/5) t)-
      finiteEntropy (baseWeights (3/5) (4/5)))/t^2) (𝓝[<] (0:ℝ)) (𝓝 (7/25*Real.log (16/9))) := …
```

**theorem** `ChatgptAudit.Unitary022.negative_control_entropy_limit` (proof elided · prova elidida)

```lean
theorem negative_control_entropy_limit :
    Tendsto (fun t => (finiteEntropy (pairWeights (-3/5) (4/5) 1 (3/5) (4/5) t)-
      finiteEntropy (baseWeights (3/5) (4/5)))/t^2) (𝓝[<] (0:ℝ)) (𝓝 (-176/625*Real.log (16/9))) := …
```

**theorem** `ChatgptAudit.Unitary022.negative_control_required_matter_positive` (proof elided · prova elidida)

```lean
theorem negative_control_required_matter_positive :
    0< -unitaryResponse (-3/5) (4/5) 1 (3/5) (4/5)/Real.pi := …
```

**theorem** `ChatgptAudit.Unitary022.diagonal_axis_stationary` (proof elided · prova elidida)

```lean
theorem diagonal_axis_stationary (frequency u v t : ℝ) :
    pairWeights 1 0 frequency u v t=baseWeights u v := …
```

**theorem** `ChatgptAudit.Unitary022.tracial_reference_response_zero` (proof elided · prova elidida)

```lean
theorem tracial_reference_response_zero (a b frequency u : ℝ) (hu : 0<u) :
    unitaryResponse a b frequency u u=0 := …
```

**def** `ChatgptAudit.Unitary022.flatUnitaryVacuumMatching`

```lean
def flatUnitaryVacuumMatching : UnitaryScreenMatching flatConstructedScreen (fun _ => 0)
    1 (2*Real.pi) isOpen_univ (frame_metric_smooth univ flatSolder flat_solder_smooth)
    (fun _ _ => differentiableOn_const _) where …
```

**theorem** `ChatgptAudit.Unitary022.flat_incompatible_matter_has_no_unitary_matching` (proof elided · prova elidida)

```lean
theorem flat_incompatible_matter_has_no_unitary_matching :
    ¬Nonempty (UnitaryScreenMatching flatConstructedScreen controlMatter 1 (2*Real.pi)
      isOpen_univ (frame_metric_smooth univ flatSolder flat_solder_smooth) control_matter_differentiable) := …
```

### `TGLExt.VariationalFlow` · v320 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/VariationalFlow.lean)

**abbrev** `ChatgptAudit.Flow016.VariationalState`

```lean
abbrev VariationalState (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] :=
  E × (E →L[ℝ] E)
```

**def** `ChatgptAudit.Flow016.variationalDomain`

```lean
def variationalDomain (Q : Set E) : Set (VariationalState E) := {z | z.1∈Q}
```

**def** `ChatgptAudit.Flow016.variationalField`

```lean
def variationalField (f : E → E) (z : VariationalState E) : VariationalState E :=
  (f z.1,(fderiv ℝ f z.1).comp z.2)
```

**theorem** `ChatgptAudit.Flow016.variational_domain_open` (proof elided · prova elidida)

```lean
theorem variational_domain_open (Q : Set E) (hQ : IsOpen Q) :
    IsOpen (variationalDomain Q) := …
```

**theorem** `ChatgptAudit.Flow016.variational_field_smooth` (proof elided · prova elidida)

```lean
theorem variational_field_smooth (Q : Set E) (hQ : IsOpen Q)
    (f : E → E) (hf : ContDiffOn ℝ ∞ f Q) :
    ContDiffOn ℝ ∞ (variationalField f) (variationalDomain Q) := …
```

**def** `ChatgptAudit.Flow016.variationalLocalFlow`

```lean
def variationalLocalFlow (Q : Set E) (hQ : IsOpen Q)
    (f : E → E) (hf : ContDiffOn ℝ ∞ f Q) (p : E) (hp : p∈Q) :
    LipschitzLocalFlow (variationalField f) (variationalDomain Q) (p,ContinuousLinearMap.id ℝ E) :=
  lipschitzLocalFlow (variationalDomain Q) (variational_domain_open Q hQ)
    (variationalField f) (p,ContinuousLinearMap.id ℝ E) hp
    ((((variational_field_smooth Q hQ f hf) (p,ContinuousLinearMap.id ℝ E) hp).contDiffAt
      ((variational_domain_open Q hQ).mem_nhds hp)).of_le (by simp))
```

**def** `ChatgptAudit.Flow016.flowSolution`

```lean
def flowSolution {f : E → E} {Q : Set E} {p : E}
    (F : LipschitzLocalFlow (variationalField f) (variationalDomain Q) (p,ContinuousLinearMap.id ℝ E))
    (q : E) (t : ℝ) : E :=
  (F.flow ((q,ContinuousLinearMap.id ℝ E),t)).1
```

**def** `ChatgptAudit.Flow016.flowVariation`

```lean
def flowVariation {f : E → E} {Q : Set E} {p : E}
    (F : LipschitzLocalFlow (variationalField f) (variationalDomain Q) (p,ContinuousLinearMap.id ℝ E))
    (q : E) (t : ℝ) : E →L[ℝ] E :=
  (F.flow ((q,ContinuousLinearMap.id ℝ E),t)).2
```

**theorem** `ChatgptAudit.Flow016.diagonal_initial_mem` (proof elided · prova elidida)

```lean
theorem diagonal_initial_mem (p q : E) (radius : ℝ) (hq : q∈Metric.ball p radius) :
    (q,ContinuousLinearMap.id ℝ E)∈Metric.ball (p,ContinuousLinearMap.id ℝ E) radius := …
```

**theorem** `ChatgptAudit.Flow016.flow_solution_initial` (proof elided · prova elidida)

```lean
theorem flow_solution_initial (q : E) (hq : q∈Metric.ball p F.radius) :
    flowSolution F q 0=q := …
```

**theorem** `ChatgptAudit.Flow016.flow_variation_initial` (proof elided · prova elidida)

```lean
theorem flow_variation_initial (q : E) (hq : q∈Metric.ball p F.radius) :
    flowVariation F q 0=ContinuousLinearMap.id ℝ E := …
```

**theorem** `ChatgptAudit.Flow016.flow_solution_derivative` (proof elided · prova elidida)

```lean
theorem flow_solution_derivative (q : E) (hq : q∈Metric.ball p F.radius)
    (t : ℝ) (ht : t∈Ioo (-F.radius) F.radius) :
    HasDerivAt (flowSolution F q) (f (flowSolution F q t)) t := …
```

**theorem** `ChatgptAudit.Flow016.flow_variation_derivative` (proof elided · prova elidida)

```lean
theorem flow_variation_derivative (q : E) (hq : q∈Metric.ball p F.radius)
    (t : ℝ) (ht : t∈Ioo (-F.radius) F.radius) :
    HasDerivAt (flowVariation F q)
      ((fderiv ℝ f (flowSolution F q t)).comp (flowVariation F q t)) t := …
```

**theorem** `ChatgptAudit.Flow016.flow_variation_apply_derivative` (proof elided · prova elidida)

```lean
theorem flow_variation_apply_derivative (q h : E) (hq : q∈Metric.ball p F.radius)
    (t : ℝ) (ht : t∈Ioo (-F.radius) F.radius) :
    HasDerivAt (fun s => flowVariation F q s h)
      (fderiv ℝ f (flowSolution F q t) (flowVariation F q t h)) t := …
```

**theorem** `ChatgptAudit.Flow016.flow_solution_stays` (proof elided · prova elidida)

```lean
theorem flow_solution_stays (q : E) (hq : q∈Metric.ball p F.radius)
    (t : ℝ) (ht : t∈Ioo (-F.radius) F.radius) : flowSolution F q t∈Q := …
```

**theorem** `ChatgptAudit.Flow016.flow_solution_distance_bound` (proof elided · prova elidida)

```lean
theorem flow_solution_distance_bound (q r : E)
    (hq : q∈Metric.ball p F.radius) (hr : r∈Metric.ball p F.radius)
    (t : ℝ) (ht : t∈Ioo (-F.radius) F.radius) :
    ‖flowSolution F q t-flowSolution F r t‖ ≤ F.constant*‖q-r‖ := …
```

**theorem** `ChatgptAudit.Flow016.solution_and_variation_continuous` (proof elided · prova elidida)

```lean
theorem solution_and_variation_continuous (q : E) (hq : q∈Metric.ball p F.radius)
    (t : ℝ) (ht : t∈Ioo (-F.radius) F.radius) :
    ContinuousAt (fun z : E × ℝ => (flowSolution F z.1 z.2,flowVariation F z.1 z.2)) (q,t) := …
```

