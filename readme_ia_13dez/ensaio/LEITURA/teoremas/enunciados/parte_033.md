<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 33 of 138 · parte 33 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_032.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_034.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.DensityStateUniqueness` · v330 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/DensityStateUniqueness.lean)

**theorem** `ChatgptAudit.Density033.factor_density_state_unique` (proof elided · prova elidida)

> A faithful vector state distinguishes all left densities in the factor.

```lean
theorem factor_density_state_unique {P : SiteProfile}
    {H K : TowerHilbert P →L[ℂ] TowerHilbert P}
    (hH : H ∈ theFactorObject P) (hK : K ∈ theFactorObject P)
    (heq : ∀ A ∈ theFactorObject P, omegaState P (H*A)=omegaState P (K*A)) :
    H=K := …
```

**theorem** `ChatgptAudit.Density033.likelihood_density_state_left` (proof elided · prova elidida)

> The prepared state is represented by the left likelihood density.

```lean
theorem likelihood_density_state_left (b : SummableAmplitude) (t : ℝ)
    (A : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference)
    (hA : A ∈ theFactorObject thirdThermalReference) :
    amplitudeState b t A=omegaState thirdThermalReference (likelihoodDensity b t*A) := …
```

**theorem** `ChatgptAudit.Density033.likelihood_density_state_right` (proof elided · prova elidida)

> Centralization also puts the likelihood density on the right.

```lean
theorem likelihood_density_state_right (b : SummableAmplitude) (t : ℝ)
    (A : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference)
    (hA : A ∈ theFactorObject thirdThermalReference) :
    amplitudeState b t A=omegaState thirdThermalReference (A*likelihoodDensity b t) := …
```

**theorem** `ChatgptAudit.Density033.likelihood_density_state_unique` (proof elided · prova elidida)

> No other factor element represents the prepared state by left multiplication.

```lean
theorem likelihood_density_state_unique (b : SummableAmplitude) (t : ℝ)
    (H : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference)
    (hH : H ∈ theFactorObject thirdThermalReference)
    (hstate : ∀ A ∈ theFactorObject thirdThermalReference,
      amplitudeState b t A=omegaState thirdThermalReference (H*A)) :
    H=likelihoodDensity b t := …
```

**theorem** `ChatgptAudit.Density033.reference_state_cocycle_invariant` (proof elided · prova elidida)

> A centralizing likelihood cocycle preserves the reference state on the factor.

```lean
theorem reference_state_cocycle_invariant (b : SummableAmplitude) (t s : ℝ)
    (A : TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference)
    (hA : A ∈ theFactorObject thirdThermalReference) :
    omegaState thirdThermalReference
      (star (likelihoodCocycle b t s)*A*likelihoodCocycle b t s)=
        omegaState thirdThermalReference A := …
```

### `TGLExt.FiniteSiteHorizons` · v330 · 28 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FiniteSiteHorizons.lean)

**def** `ChatgptAudit.Horizons045.finiteSiteUnitary`

> A finite permutation is implemented inside the actual tower factor.

```lean
def finiteSiteUnitary (P : SiteProfile) (N : ℕ) (σ : Equiv.Perm (Fin (N+1))) :
    TowerHilbert P →L[ℂ] TowerHilbert P := towerPi P (finiteSiteMatrix N σ)
```

**theorem** `ChatgptAudit.Horizons045.finite_site_unitary_mem` (proof elided · prova elidida)

```lean
theorem finite_site_unitary_mem (P : SiteProfile) (N : ℕ)
    (σ : Equiv.Perm (Fin (N+1))) :
    finiteSiteUnitary P N σ ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_unitary_left` (proof elided · prova elidida)

```lean
theorem finite_site_unitary_left (P : SiteProfile) (N : ℕ)
    (σ : Equiv.Perm (Fin (N+1))) :
    star (finiteSiteUnitary P N σ) * finiteSiteUnitary P N σ = 1 := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_unitary_right` (proof elided · prova elidida)

```lean
theorem finite_site_unitary_right (P : SiteProfile) (N : ℕ)
    (σ : Equiv.Perm (Fin (N+1))) :
    finiteSiteUnitary P N σ * star (finiteSiteUnitary P N σ) = 1 := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_unitary_one` (proof elided · prova elidida)

```lean
theorem finite_site_unitary_one (P : SiteProfile) (N : ℕ) :
    finiteSiteUnitary P N 1 = 1 := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_unitary_mul` (proof elided · prova elidida)

```lean
theorem finite_site_unitary_mul (P : SiteProfile) (N : ℕ)
    (σ τ : Equiv.Perm (Fin (N+1))) :
    finiteSiteUnitary P N (σ * τ) = finiteSiteUnitary P N σ * finiteSiteUnitary P N τ := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_unitary_inverse` (proof elided · prova elidida)

```lean
theorem finite_site_unitary_inverse (P : SiteProfile) (N : ℕ)
    (σ : Equiv.Perm (Fin (N+1))) :
    finiteSiteUnitary P N σ⁻¹ = star (finiteSiteUnitary P N σ) := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_unitary_centralizer` (proof elided · prova elidida)

```lean
theorem finite_site_unitary_centralizer (P : SiteProfile) (p : ℝ)
    (hp : ∀ n, P.w n = p) (N : ℕ) (σ : Equiv.Perm (Fin (N+1))) :
    finiteSiteUnitary P N σ ∈ omegaCentralizer P := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_unitary_preserves_state` (proof elided · prova elidida)

```lean
theorem finite_site_unitary_preserves_state (P : SiteProfile) (p : ℝ)
    (hp : ∀ n, P.w n = p) (N : ℕ) (σ : Equiv.Perm (Fin (N+1)))
    (A : TowerHilbert P →L[ℂ] TowerHilbert P) (hA : A ∈ theFactorObject P) :
    omegaState P (finiteSiteUnitary P N σ * A * star (finiteSiteUnitary P N σ)) =
      omegaState P A := …
```

**def** `ChatgptAudit.Horizons045.finiteSiteHorizon`

> Stationarity is the proved density invariance, rather than an assumed horizon.

```lean
def finiteSiteHorizon (P : SiteProfile) (p : ℝ) (hp : ∀ n, P.w n = p)
    (N : ℕ) (σ : Equiv.Perm (Fin (N+1))) : TowerHorizon P where
  U := finiteSiteUnitary P N σ
  unitary_left := finite_site_unitary_left P N σ
  unitary_right := finite_site_unitary_right P N σ
  normalizes _ hA := mul_mem (mul_mem (finite_site_unitary_mem P N σ) hA)
    (star_mem (finite_site_unitary_mem P N σ))
  normalizes_inv _ hA := mul_mem (mul_mem
    (star_mem (finite_site_unitary_mem P N σ)) hA) (finite_site_unitary_mem P N σ)
  preserves A hA := finite_site_unitary_preserves_state P p hp N σ A hA
```

**theorem** `ChatgptAudit.Horizons045.finite_site_unitary_site_action` (proof elided · prova elidida)

```lean
theorem finite_site_unitary_site_action (P : SiteProfile) (N : ℕ)
    (σ : Equiv.Perm (Fin (N+1))) (n : Fin (N+1))
    (a : Matrix (Fin 2) (Fin 2) ℂ) :
    finiteSiteUnitary P N σ * siteOperator P n.val a * star (finiteSiteUnitary P N σ) =
      siteOperator P (σ n).val a := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_horizon_site_action` (proof elided · prova elidida)

```lean
theorem finite_site_horizon_site_action (P : SiteProfile) (p : ℝ)
    (hp : ∀ n, P.w n = p) (N : ℕ) (σ : Equiv.Perm (Fin (N+1)))
    (n : Fin (N+1)) (a : Matrix (Fin 2) (Fin 2) ℂ) :
    adT (finiteSiteHorizon P p hp N σ) (siteOperator P n.val a) =
      siteOperator P (σ n).val a := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_unitary_tail_commutes` (proof elided · prova elidida)

```lean
theorem finite_site_unitary_tail_commutes (P : SiteProfile) (N m : ℕ)
    (hm : N < m) (σ : Equiv.Perm (Fin (N+1))) (a : Matrix (Fin 2) (Fin 2) ℂ) :
    finiteSiteUnitary P N σ * siteOperator P m a =
      siteOperator P m a * finiteSiteUnitary P N σ := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_horizon_tail_fixed` (proof elided · prova elidida)

```lean
theorem finite_site_horizon_tail_fixed (P : SiteProfile) (p : ℝ)
    (hp : ∀ n, P.w n = p) (N m : ℕ) (hm : N < m)
    (σ : Equiv.Perm (Fin (N+1))) (a : Matrix (Fin 2) (Fin 2) ℂ) :
    adT (finiteSiteHorizon P p hp N σ) (siteOperator P m a) = siteOperator P m a := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_horizon_swap_left` (proof elided · prova elidida)

```lean
theorem finite_site_horizon_swap_left (P : SiteProfile) (p : ℝ)
    (hp : ∀ n, P.w n = p) (N : ℕ) (i j : Fin (N+1))
    (a : Matrix (Fin 2) (Fin 2) ℂ) :
    adT (finiteSiteHorizon P p hp N (Equiv.swap i j)) (siteOperator P i.val a) =
      siteOperator P j.val a := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_horizon_swap_right` (proof elided · prova elidida)

```lean
theorem finite_site_horizon_swap_right (P : SiteProfile) (p : ℝ)
    (hp : ∀ n, P.w n = p) (N : ℕ) (i j : Fin (N+1))
    (a : Matrix (Fin 2) (Fin 2) ℂ) :
    adT (finiteSiteHorizon P p hp N (Equiv.swap i j)) (siteOperator P j.val a) =
      siteOperator P i.val a := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_horizon_stationary_covariance` (proof elided · prova elidida)

```lean
theorem finite_site_horizon_stationary_covariance (P : SiteProfile) (p : ℝ)
    (hp : ∀ n, P.w n = p) (hne : p ≠ 1/2) (N : ℕ)
    (σ : Equiv.Perm (Fin (N+1))) :
    ∀ A ∈ theFactorObject P,
      adT (finiteSiteHorizon P p hp N σ) ((stationaryExpectationInput P p hp hne).E A) =
        (stationaryExpectationInput P p hp hne).E (adT (finiteSiteHorizon P p hp N σ) A) := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_horizon_tracial_covariance` (proof elided · prova elidida)

```lean
theorem finite_site_horizon_tracial_covariance (P : SiteProfile)
    (hp : ∀ n, P.w n = 1/2) (N : ℕ) (σ : Equiv.Perm (Fin (N+1))) :
    ∀ A ∈ theFactorObject P,
      adT (finiteSiteHorizon P (1/2) hp N σ) ((tracialExpectationInput P hp).E A) =
        (tracialExpectationInput P hp).E (adT (finiteSiteHorizon P (1/2) hp N σ) A) := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_horizon_covariance` (proof elided · prova elidida)

```lean
theorem finite_site_horizon_covariance (P : SiteProfile) (p : ℝ)
    (hp : ∀ n, P.w n = p) (N : ℕ) (σ : Equiv.Perm (Fin (N+1)))
    (I : ExpectationInput P) :
    ∀ A ∈ theFactorObject P,
      adT (finiteSiteHorizon P p hp N σ) (I.E A) =
        I.E (adT (finiteSiteHorizon P p hp N σ) A) := …
```

**theorem** `ChatgptAudit.Horizons045.modular_site_projection_fixed` (proof elided · prova elidida)

> Modular conjugation fixes each local diagonal projection individually.

```lean
theorem modular_site_projection_fixed (P : SiteProfile) (s : ℝ) (n : ℕ) :
    modularConjugation P s (siteOperator P n (Matrix.single 0 0 1)) =
      siteOperator P n (Matrix.single 0 0 1) := …
```

**theorem** `ChatgptAudit.Horizons045.different_site_projections` (proof elided · prova elidida)

```lean
theorem different_site_projections (P : SiteProfile) (n m : ℕ) (hnm : n ≠ m) :
    siteOperator P n (Matrix.single 0 0 1) ≠ siteOperator P m (Matrix.single 0 0 1) := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_horizon_nonmodular` (proof elided · prova elidida)

> A moved site provides an explicit observable separating this action from every modular time.

```lean
theorem finite_site_horizon_nonmodular (P : SiteProfile) (p : ℝ)
    (hp : ∀ n, P.w n = p) (N : ℕ) (σ : Equiv.Perm (Fin (N+1)))
    (n : Fin (N+1)) (hn : σ n ≠ n) (s : ℝ) :
    ∃ A ∈ theFactorObject P,
      adT (finiteSiteHorizon P p hp N σ) A ≠ modularConjugation P s A := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_horizon_ne_modular_horizon` (proof elided · prova elidida)

```lean
theorem finite_site_horizon_ne_modular_horizon (P : SiteProfile) (p : ℝ)
    (hp : ∀ n, P.w n = p) (N : ℕ) (σ : Equiv.Perm (Fin (N+1)))
    (n : Fin (N+1)) (hn : σ n ≠ n) (s : ℝ) :
    finiteSiteHorizon P p hp N σ ≠ modularHorizon P s := …
```

**def** `ChatgptAudit.Horizons045.swapHorizon`

> Natural-site interface: the finite containing prefix is chosen explicitly as max i j.

```lean
def swapHorizon (P : SiteProfile) (p : ℝ) (hp : ∀ n, P.w n = p) (i j : ℕ) :
    TowerHorizon P :=
  finiteSiteHorizon P p hp (max i j)
    (Equiv.swap ⟨i, Nat.lt_succ_of_le (Nat.le_max_left i j)⟩
      ⟨j, Nat.lt_succ_of_le (Nat.le_max_right i j)⟩)
```

**theorem** `ChatgptAudit.Horizons045.swap_horizon_left` (proof elided · prova elidida)

```lean
theorem swap_horizon_left (P : SiteProfile) (p : ℝ)
    (hp : ∀ n, P.w n = p) (i j : ℕ) (a : Matrix (Fin 2) (Fin 2) ℂ) :
    adT (swapHorizon P p hp i j) (siteOperator P i a) = siteOperator P j a := …
```

**theorem** `ChatgptAudit.Horizons045.swap_horizon_right` (proof elided · prova elidida)

```lean
theorem swap_horizon_right (P : SiteProfile) (p : ℝ)
    (hp : ∀ n, P.w n = p) (i j : ℕ) (a : Matrix (Fin 2) (Fin 2) ℂ) :
    adT (swapHorizon P p hp i j) (siteOperator P j a) = siteOperator P i a := …
```

**theorem** `ChatgptAudit.Horizons045.expectation_commutes_with_site_swap` (proof elided · prova elidida)

```lean
theorem expectation_commutes_with_site_swap (P : SiteProfile) (p : ℝ)
    (hp : ∀ n, P.w n = p) (i j : ℕ) (I : ExpectationInput P) :
    ∀ A ∈ theFactorObject P,
      adT (swapHorizon P p hp i j) (I.E A) =
        I.E (adT (swapHorizon P p hp i j) A) := …
```

**theorem** `ChatgptAudit.Horizons045.swap_horizon_nonmodular` (proof elided · prova elidida)

```lean
theorem swap_horizon_nonmodular (P : SiteProfile) (p : ℝ)
    (hp : ∀ n, P.w n = p) (i j : ℕ) (hij : i ≠ j) (s : ℝ) :
    ∃ A ∈ theFactorObject P,
      adT (swapHorizon P p hp i j) A ≠ modularConjugation P s A := …
```

### `TGLExt.FiniteSitePermutations` · v330 · 30 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FiniteSitePermutations.lean)

**def** `ChatgptAudit.Horizons045.chainWord`

> Level N contains exactly N+1 binary sites, in their original order.

```lean
def chainWord : (N : ℕ) → chainIdx N → (Fin (N+1) → Fin 2)
  | 0, x => fun _ => x
  | N+1, x => Fin.snoc (chainWord N x.1) x.2
```

**def** `ChatgptAudit.Horizons045.chainUnword`

```lean
def chainUnword : (N : ℕ) → (Fin (N+1) → Fin 2) → chainIdx N
  | 0, f => f 0
  | N+1, f => (chainUnword N (Fin.init f), f (Fin.last (N+1)))
```

**theorem** `ChatgptAudit.Horizons045.chain_unword_word` (proof elided · prova elidida)

```lean
theorem chain_unword_word (N : ℕ) (x : chainIdx N) :
    chainUnword N (chainWord N x) = x := …
```

**theorem** `ChatgptAudit.Horizons045.chain_word_unword` (proof elided · prova elidida)

```lean
theorem chain_word_unword (N : ℕ) (f : Fin (N+1) → Fin 2) :
    chainWord N (chainUnword N f) = f := …
```

**def** `ChatgptAudit.Horizons045.chainWordEquiv`

```lean
def chainWordEquiv (N : ℕ) : chainIdx N ≃ (Fin (N+1) → Fin 2) where
  toFun := chainWord N
  invFun := chainUnword N
  left_inv := chain_unword_word N
  right_inv := chain_word_unword N
```

**theorem** `ChatgptAudit.Horizons045.chain_word_injective` (proof elided · prova elidida)

```lean
theorem chain_word_injective (N : ℕ) : Function.Injective (chainWord N) := …
```

**def** `ChatgptAudit.Horizons045.siteIndexPermutation`

> The row permutation is contravariant; its permutation matrix acts covariantly.

```lean
def siteIndexPermutation (N : ℕ) (σ : Equiv.Perm (Fin (N+1))) :
    Equiv.Perm (chainIdx N) where
  toFun x := chainUnword N (fun n => chainWord N x (σ n))
  invFun x := chainUnword N (fun n => chainWord N x (σ.symm n))
  left_inv x := by simp only [chain_word_unword, Equiv.apply_symm_apply,
    chain_unword_word]
  right_inv x := by simp only [chain_word_unword, Equiv.symm_apply_apply,
    chain_unword_word]
```

**theorem** `ChatgptAudit.Horizons045.site_index_permutation_word` (proof elided · prova elidida)

```lean
theorem site_index_permutation_word (N : ℕ) (σ : Equiv.Perm (Fin (N+1)))
    (x : chainIdx N) (n : Fin (N+1)) :
    chainWord N (siteIndexPermutation N σ x) n = chainWord N x (σ n) := …
```

**theorem** `ChatgptAudit.Horizons045.site_index_permutation_one` (proof elided · prova elidida)

```lean
theorem site_index_permutation_one (N : ℕ) :
    siteIndexPermutation N 1 = 1 := …
```

**theorem** `ChatgptAudit.Horizons045.site_index_permutation_mul` (proof elided · prova elidida)

```lean
theorem site_index_permutation_mul (N : ℕ) (σ τ : Equiv.Perm (Fin (N+1))) :
    siteIndexPermutation N (σ * τ) =
      siteIndexPermutation N τ * siteIndexPermutation N σ := …
```

**def** `ChatgptAudit.Horizons045.finiteSiteMatrix`

```lean
def finiteSiteMatrix (N : ℕ) (σ : Equiv.Perm (Fin (N+1))) :
    Matrix (chainIdx N) (chainIdx N) ℂ :=
  (siteIndexPermutation N σ).permMatrix ℂ
```

**theorem** `ChatgptAudit.Horizons045.finite_site_matrix_one` (proof elided · prova elidida)

```lean
theorem finite_site_matrix_one (N : ℕ) : finiteSiteMatrix N 1 = 1 := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_matrix_mul` (proof elided · prova elidida)

```lean
theorem finite_site_matrix_mul (N : ℕ) (σ τ : Equiv.Perm (Fin (N+1))) :
    finiteSiteMatrix N (σ * τ) = finiteSiteMatrix N σ * finiteSiteMatrix N τ := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_matrix_unitary_left` (proof elided · prova elidida)

```lean
theorem finite_site_matrix_unitary_left (N : ℕ) (σ : Equiv.Perm (Fin (N+1))) :
    (finiteSiteMatrix N σ)ᴴ * finiteSiteMatrix N σ = 1 := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_matrix_unitary_right` (proof elided · prova elidida)

```lean
theorem finite_site_matrix_unitary_right (N : ℕ) (σ : Equiv.Perm (Fin (N+1))) :
    finiteSiteMatrix N σ * (finiteSiteMatrix N σ)ᴴ = 1 := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_matrix_inverse` (proof elided · prova elidida)

```lean
theorem finite_site_matrix_inverse (N : ℕ) (σ : Equiv.Perm (Fin (N+1))) :
    finiteSiteMatrix N σ⁻¹ = (finiteSiteMatrix N σ)ᴴ := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_matrix_conjugation` (proof elided · prova elidida)

```lean
theorem finite_site_matrix_conjugation (N : ℕ) (σ : Equiv.Perm (Fin (N+1)))
    (A : Matrix (chainIdx N) (chainIdx N) ℂ) (i j : chainIdx N) :
    (finiteSiteMatrix N σ * A * (finiteSiteMatrix N σ)ᴴ) i j =
      A (siteIndexPermutation N σ i) (siteIndexPermutation N σ j) := …
```

**def** `ChatgptAudit.Horizons045.siteTensorMatrix`

> Entries of the literal tensor of all N+1 site matrices.

```lean
def siteTensorMatrix (N : ℕ)
    (A : Fin (N+1) → Matrix (Fin 2) (Fin 2) ℂ) :
    Matrix (chainIdx N) (chainIdx N) ℂ :=
  fun i j => ∏ n, A n (chainWord N i n) (chainWord N j n)
```

**theorem** `ChatgptAudit.Horizons045.site_tensor_matrix_succ` (proof elided · prova elidida)

```lean
theorem site_tensor_matrix_succ (N : ℕ)
    (A : Fin (N+2) → Matrix (Fin 2) (Fin 2) ℂ) :
    siteTensorMatrix (N+1) A =
      siteTensorMatrix N (fun n => A n.castSucc) ⊗ₖ A (Fin.last (N+1)) := …
```

**theorem** `ChatgptAudit.Horizons045.site_tensor_matrix_one` (proof elided · prova elidida)

```lean
theorem site_tensor_matrix_one (N : ℕ) :
    siteTensorMatrix N (fun _ => 1) = 1 := …
```

**def** `ChatgptAudit.Horizons045.singleSiteTensor`

```lean
def singleSiteTensor (N : ℕ) (n : Fin (N+1))
    (a : Matrix (Fin 2) (Fin 2) ℂ) : Matrix (chainIdx N) (chainIdx N) ℂ :=
  siteTensorMatrix N (fun k => if k = n then a else 1)
```

**theorem** `ChatgptAudit.Horizons045.single_site_tensor_last` (proof elided · prova elidida)

```lean
theorem single_site_tensor_last (N : ℕ) (a : Matrix (Fin 2) (Fin 2) ℂ) :
    singleSiteTensor (N+1) (Fin.last (N+1)) a = lastSiteMatrix (N+1) a := …
```

**theorem** `ChatgptAudit.Horizons045.single_site_tensor_castSucc` (proof elided · prova elidida)

```lean
theorem single_site_tensor_castSucc (N : ℕ) (n : Fin (N+1))
    (a : Matrix (Fin 2) (Fin 2) ℂ) :
    singleSiteTensor (N+1) n.castSucc a = towerStep (singleSiteTensor N n a) := …
```

**theorem** `ChatgptAudit.Horizons045.single_site_tensor_pi` (proof elided · prova elidida)

```lean
theorem single_site_tensor_pi (P : SiteProfile) (N : ℕ) (n : Fin (N+1))
    (a : Matrix (Fin 2) (Fin 2) ℂ) :
    towerPi P (singleSiteTensor N n a) = siteOperator P n.val a := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_matrix_tensor_action` (proof elided · prova elidida)

```lean
theorem finite_site_matrix_tensor_action (N : ℕ) (σ : Equiv.Perm (Fin (N+1)))
    (A : Fin (N+1) → Matrix (Fin 2) (Fin 2) ℂ) :
    finiteSiteMatrix N σ * siteTensorMatrix N A * (finiteSiteMatrix N σ)ᴴ =
      siteTensorMatrix N (fun n => A (σ.symm n)) := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_matrix_site_action` (proof elided · prova elidida)

```lean
theorem finite_site_matrix_site_action (N : ℕ) (σ : Equiv.Perm (Fin (N+1)))
    (n : Fin (N+1)) (a : Matrix (Fin 2) (Fin 2) ℂ) :
    finiteSiteMatrix N σ * singleSiteTensor N n a * (finiteSiteMatrix N σ)ᴴ =
      singleSiteTensor N (σ n) a := …
```

**theorem** `ChatgptAudit.Horizons045.tower_weight_word_product` (proof elided · prova elidida)

```lean
theorem tower_weight_word_product (P : SiteProfile) (N : ℕ) (i : chainIdx N) :
    towerW P N i = ∏ n : Fin (N+1), siteW (P.w n.val) (chainWord N i n) := …
```

**theorem** `ChatgptAudit.Horizons045.stationary_weight_permutation` (proof elided · prova elidida)

```lean
theorem stationary_weight_permutation (P : SiteProfile) (p : ℝ)
    (hp : ∀ n, P.w n = p) (N : ℕ) (σ : Equiv.Perm (Fin (N+1)))
    (i : chainIdx N) :
    towerW P N (siteIndexPermutation N σ i) = towerW P N i := …
```

**theorem** `ChatgptAudit.Horizons045.finite_site_matrix_entry` (proof elided · prova elidida)

```lean
theorem finite_site_matrix_entry (N : ℕ) (σ : Equiv.Perm (Fin (N+1)))
    (i j : chainIdx N) :
    finiteSiteMatrix N σ i j = if j = siteIndexPermutation N σ i then 1 else 0 := …
```

**theorem** `ChatgptAudit.Horizons045.stationary_density_commutes` (proof elided · prova elidida)

```lean
theorem stationary_density_commutes (P : SiteProfile) (p : ℝ)
    (hp : ∀ n, P.w n = p) (N : ℕ) (σ : Equiv.Perm (Fin (N+1))) :
    Commute (rhoD (towerW P N)) (finiteSiteMatrix N σ) := …
```

### `TGLExt.FourthOrderMatchingControls` · v330 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FourthOrderMatchingControls.lean)

**def** `ChatgptAudit.Quartic037.quarticMatchedRicci`

> Ricci trace selected by the already established quadratic matching.

```lean
def quarticMatchedRicci (b : SummableAmplitude) (eta : ℝ) : ℝ :=
  2*Real.log 2*amplitudeMass b/eta
```

**def** `ChatgptAudit.Quartic037.entropyQuarticCoefficient`

```lean
def entropyQuarticCoefficient (b : SummableAmplitude) : ℝ :=
  Real.log 2*amplitudeMass b-(9/4)*amplitudeSquareMass b
```

**def** `ChatgptAudit.Quartic037.quarticMatchingCoefficient`

> The fourth-order coefficient, with the same parameter on both sides.

```lean
def quarticMatchingCoefficient (b : SummableAmplitude) (eta s : ℝ) : ℝ :=
  entropyQuarticCoefficient b-
    eta*((quarticMatchedRicci b eta)^2/12-s^2/6)
```

**def** `ChatgptAudit.Quartic037.quarticStateAreaDefect`

```lean
def quarticStateAreaDefect (b : SummableAmplitude) (eta s t : ℝ) : ℝ :=
  amplitudeEntropyIncrement b t-
    eta*(geometricJacobiArea
      (quarticMatchedRicci b eta/2+s) (quarticMatchedRicci b eta/2-s) t-1)
```

**theorem** `ChatgptAudit.Quartic037.quartic_matched_ricci_cancellation` (proof elided · prova elidida)

```lean
theorem quartic_matched_ricci_cancellation (b : SummableAmplitude) (eta : ℝ)
    (heta : eta≠0) :
    eta*quarticMatchedRicci b eta/2=Real.log 2*amplitudeMass b := …
```

**theorem** `ChatgptAudit.Quartic037.quartic_state_area_defect_identity` (proof elided · prova elidida)

```lean
theorem quartic_state_area_defect_identity (b : SummableAmplitude) (eta s : ℝ)
    (heta : eta≠0) (t : ℝ) :
    (amplitudeEntropyIncrement b t+Real.log 2*amplitudeMass b*t^2)/t^4-
      eta*((geometricJacobiArea
        (quarticMatchedRicci b eta/2+s) (quarticMatchedRicci b eta/2-s) t-1+
        quarticMatchedRicci b eta*t^2/2)/t^4)=
      quarticStateAreaDefect b eta s t/t^4 := …
```

**theorem** `ChatgptAudit.Quartic037.quartic_state_area_defect_limit` (proof elided · prova elidida)

> A genuine punctured limit, obtained from the two proved Taylor remainders.

```lean
theorem quartic_state_area_defect_limit (b : SummableAmplitude) (eta s : ℝ)
    (heta : eta≠0) (hs : |s|<quarticMatchedRicci b eta/2) :
    Tendsto (fun t : ℝ => quarticStateAreaDefect b eta s t/t^4)
      (𝓝[≠] 0) (𝓝 (quarticMatchingCoefficient b eta s)) := …
```

**theorem** `ChatgptAudit.Quartic037.quartic_state_area_matching_iff` (proof elided · prova elidida)

```lean
theorem quartic_state_area_matching_iff (b : SummableAmplitude) (eta s : ℝ)
    (heta : eta≠0) (hs : |s|<quarticMatchedRicci b eta/2) :
    Tendsto (fun t : ℝ => quarticStateAreaDefect b eta s t/t^4)
      (𝓝[≠] 0) (𝓝 0) ↔
      entropyQuarticCoefficient b=
        eta*((quarticMatchedRicci b eta)^2/12-s^2/6) := …
```

**theorem** `ChatgptAudit.Quartic037.quartic_log_two_bounds` (proof elided · prova elidida)

```lean
theorem quartic_log_two_bounds : (1/2 : ℝ)≤Real.log 2 ∧ Real.log 2≤1 := …
```

**theorem** `ChatgptAudit.Quartic037.quartic_coefficient_lower_bound_algebra` (proof elided · prova elidida)

> Algebraic obstruction valid for every anisotropy parameter, before geometric
>     admissibility is imposed. The bound concerns fourth-order matching only.

```lean
theorem quartic_coefficient_lower_bound_algebra (ell B B2 eta s : ℝ)
    (hell_lower : 1/2≤ell) (hell_upper : ell≤1)
    (hB : 0≤B) (hBeta : B≤eta) (hB2 : B2≤B/12) (heta : 0<eta) :
    (7/48)*B≤ell*B-(9/4)*B2-
      eta*((2*ell*B/eta)^2/12-s^2/6) := …
```

**theorem** `ChatgptAudit.Quartic037.quartic_matching_coefficient_lower_bound` (proof elided · prova elidida)

```lean
theorem quartic_matching_coefficient_lower_bound (b : SummableAmplitude)
    (eta s : ℝ) (heta : 0<eta) (hsmall : amplitudeMass b≤eta) :
    (7/48)*amplitudeMass b≤quarticMatchingCoefficient b eta s := …
```

**theorem** `ChatgptAudit.Quartic037.quartic_matching_coefficient_positive` (proof elided · prova elidida)

```lean
theorem quartic_matching_coefficient_positive (b : SummableAmplitude)
    (eta s : ℝ) (heta : 0<eta) (hB : 0<amplitudeMass b)
    (hsmall : amplitudeMass b≤eta) :
    0<quarticMatchingCoefficient b eta s := …
```

**theorem** `ChatgptAudit.Quartic037.quartic_state_area_small_amplitude_no_go` (proof elided · prova elidida)

> This excludes an additional quartic matching in the fixed clock; it does not
>     contradict the earlier second-order relation.

```lean
theorem quartic_state_area_small_amplitude_no_go (b : SummableAmplitude)
    (eta s : ℝ) (heta : 0<eta) (hB : 0<amplitudeMass b)
    (hsmall : amplitudeMass b≤eta) (hs : |s|<quarticMatchedRicci b eta/2) :
    ¬Tendsto (fun t : ℝ => quarticStateAreaDefect b eta s t/t^4)
      (𝓝[≠] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Quartic037.quartic_matching_square_criterion` (proof elided · prova elidida)

```lean
theorem quartic_matching_square_criterion (C eta r s : ℝ) (heta : eta≠0) :
    C=eta*(r^2/12-s^2/6) ↔ s^2=r^2/2-6*C/eta := …
```

**theorem** `ChatgptAudit.Quartic037.quartic_optical_coefficient_admissible_bounds` (proof elided · prova elidida)

```lean
theorem quartic_optical_coefficient_admissible_bounds (eta r s : ℝ)
    (heta : 0<eta) (hs : |s|<r/2) :
    eta*r^2/24<eta*(r^2/12-s^2/6) ∧
      eta*(r^2/12-s^2/6)≤eta*r^2/12 := …
```

### `TGLExt.GlobalFilterLocalReduction` · v330 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GlobalFilterLocalReduction.lean)

**theorem** `ChatgptAudit.Cone039.weighted_slice_kronecker` (proof elided · prova elidida)

> The weighted partial trace of a tensor product, with no commutativity assumption.

```lean
theorem weighted_slice_kronecker (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (c : Matrix (Fin 2) (Fin 2) ℂ) :
    weightedStepSlice P N (a ⊗ₖ c) =
      (∑ i : Fin 2, (siteW (P.w (N+1)) i : ℂ) * c i i) • a := …
```

**theorem** `ChatgptAudit.Cone039.site_relative_filter_square_normalized` (proof elided · prova elidida)

> Each added site has exactly unit weighted filter square.

```lean
theorem site_relative_filter_square_normalized (P Q : SiteProfile) (n : ℕ) :
    (∑ i : Fin 2, (siteW (P.w n) i : ℂ) *
      (relativeFilter (siteW (P.w n)) (siteW (Q.w n)) *
        relativeFilter (siteW (P.w n)) (siteW (Q.w n))) i i) = 1 := …
```

**theorem** `ChatgptAudit.Cone039.weighted_slice_relative_filter_step` (proof elided · prova elidida)

> An added product-state site disappears from the filtered sandwich under its weighted trace.

```lean
theorem weighted_slice_relative_filter_step (P Q : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    weightedStepSlice P N
      (relativeFilter (towerW P (N+1)) (towerW Q (N+1)) *
        towerStep a *
        relativeFilter (towerW P (N+1)) (towerW Q (N+1))) =
      relativeFilter (towerW P N) (towerW Q N) * a *
        relativeFilter (towerW P N) (towerW Q N) := …
```

**theorem** `ChatgptAudit.Cone039.finite_filter_local_reduction` (proof elided · prova elidida)

> Exact finite-prefix reduction for an arbitrary, possibly non-Hermitian, local matrix.

```lean
theorem finite_filter_local_reduction (P Q : SiteProfile) (N : ℕ)
    (X : Matrix (Fin 2) (Fin 2) ℂ) :
    towerExpectation P 0
      (towerPi P (N := N)
        (relativeFilter (towerW P N) (towerW Q N) *
          tPush (Nat.zero_le N) X *
          relativeFilter (towerW P N) (towerW Q N))) =
      towerPi P (N := 0)
        (relativeFilter (towerW P 0) (towerW Q 0) * X *
          relativeFilter (towerW P 0) (towerW Q 0)) := …
```

**theorem** `ChatgptAudit.Cone039.finite_filter_operator_local_reduction` (proof elided · prova elidida)

> The same finite reduction stated directly for products of represented operators.

```lean
theorem finite_filter_operator_local_reduction (P Q : SiteProfile) (N : ℕ)
    (X : Matrix (Fin 2) (Fin 2) ℂ) :
    towerExpectation P 0
      (towerPi P (N := N) (relativeFilter (towerW P N) (towerW Q N)) *
        towerPi P (N := 0) X *
        towerPi P (N := N) (relativeFilter (towerW P N) (towerW Q N))) =
      towerPi P (N := 0)
        (relativeFilter (towerW P 0) (towerW Q 0) * X *
          relativeFilter (towerW P 0) (towerW Q 0)) := …
```

**def** `ChatgptAudit.Cone039.localStateFilter`

> The state-normalized local filter, with exactly the weights of the global likelihood family.

```lean
def localStateFilter (b : SummableAmplitude) (t : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  relativeFilter (towerW thirdThermalReference 0) (towerW (amplitudeProfile b t) 0)
```

**theorem** `ChatgptAudit.Cone039.local_state_filter_weights` (proof elided · prova elidida)

```lean
theorem local_state_filter_weights (b : SummableAmplitude) (t : ℝ) :
    localStateFilter b t =
      relativeFilter (siteW (1/3)) (siteW (1/3 - b.value 0 * regularParameter t)) := …
```

**theorem** `ChatgptAudit.Cone039.global_filter_local_reduction` (proof elided · prova elidida)

> Reduction of the actual norm-limit likelihood filter to the entire local matrix algebra.

```lean
theorem global_filter_local_reduction (b : SummableAmplitude) (t : ℝ)
    (X : Matrix (Fin 2) (Fin 2) ℂ) :
    towerExpectation thirdThermalReference 0
      (likelihoodFilter b t * towerPi thirdThermalReference (N := 0) X * likelihoodFilter b t) =
      towerPi thirdThermalReference (N := 0) (localStateFilter b t * X * localStateFilter b t) := …
```

**theorem** `ChatgptAudit.Cone039.global_filter_local_matrix` (proof elided · prova elidida)

> Decoding the conditional expectation gives a literal equality of two-by-two matrices.

```lean
theorem global_filter_local_matrix (b : SummableAmplitude) (t : ℝ)
    (X : Matrix (Fin 2) (Fin 2) ℂ) :
    expectationMatrix thirdThermalReference 0
      (likelihoodFilter b t * towerPi thirdThermalReference (N := 0) X * likelihoodFilter b t) =
      localStateFilter b t * X * localStateFilter b t := …
```

**theorem** `ChatgptAudit.Cone039.global_filter_local_compression` (proof elided · prova elidida)

> On the local GNS subspace, compression of the filtered operator is this represented matrix.

```lean
theorem global_filter_local_compression (b : SummableAmplitude) (t : ℝ)
    (X : Matrix (Fin 2) (Fin 2) ℂ) {v : TowerHilbert thirdThermalReference}
    (hv : v ∈ levelSpace thirdThermalReference 0) :
    levelProject thirdThermalReference 0
      ((likelihoodFilter b t * towerPi thirdThermalReference (N := 0) X * likelihoodFilter b t) v) =
      towerPi thirdThermalReference (N := 0) (localStateFilter b t * X * localStateFilter b t) v := …
```

**theorem** `ChatgptAudit.Cone039.global_filter_local_boost` (proof elided · prova elidida)

> The boost of the local Hermitian block comes from the actual global filter,
>     after the explicit determinant-normalizing scalar is applied to its conditional expectation.

```lean
theorem global_filter_local_boost (b : SummableAmplitude) (t tau x y z : ℝ) :
    let q := …
```

### `TGLExt.HermitianConeRigidity` · v330 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/HermitianConeRigidity.lean)

**def** `ChatgptAudit.Cone039.hermitianQuadratic`

> A real quadratic reading of the four coordinates of a local matrix.
>     The ten coefficients are unrestricted until the cone condition is imposed.

```lean
def hermitianQuadratic (a b c d e f g h i j : ℝ)
    (A : Matrix (Fin 2) (Fin 2) ℂ) : ℝ :=
  ChatgptAudit.symmetricForm4 a b c d e f g h i j
    (matrixCoordinates A 0) (matrixCoordinates A 1)
    (matrixCoordinates A 2) (matrixCoordinates A 3)
```

**theorem** `ChatgptAudit.Cone039.hermitian_quadratic_coordinates` (proof elided · prova elidida)

```lean
theorem hermitian_quadratic_coordinates (a b c d e f g h i j t x y z : ℝ) :
    hermitianQuadratic a b c d e f g h i j (hermitianMatrix t x y z) =
      ChatgptAudit.symmetricForm4 a b c d e f g h i j t x y z := …
```

**theorem** `ChatgptAudit.Cone039.hermitian_quadratic_identity` (proof elided · prova elidida)

```lean
theorem hermitian_quadratic_identity (a b c d e f g h i j : ℝ) :
    hermitianQuadratic a b c d e f g h i j 1 = a := …
```

**theorem** `ChatgptAudit.Cone039.rank_one_vanishing_coefficients` (proof elided · prova elidida)

> Nine evaluations on positive outer products fix the nine coefficient ratios.
>     This uses only the local matrix cone, without a spacetime metric hypothesis.

```lean
theorem rank_one_vanishing_coefficients (a b c d e f g h i j : ℝ)
    (hq : ∀ v : Fin 2 → ℂ,
      hermitianQuadratic a b c d e f g h i j (rankOneMatrix v) = 0) :
    b = -a ∧ c = -a ∧ d = -a ∧
      e = 0 ∧ f = 0 ∧ g = 0 ∧ h = 0 ∧ i = 0 ∧ j = 0 := …
```

**theorem** `ChatgptAudit.Cone039.rank_one_quadratic_rigidity` (proof elided · prova elidida)

> Vanishing on the local positive outer-product cone selects the determinant
>     quadratic form up to its coefficient at the identity.

```lean
theorem rank_one_quadratic_rigidity (a b c d e f g h i j : ℝ)
    (hq : ∀ v : Fin 2 → ℂ,
      hermitianQuadratic a b c d e f g h i j (rankOneMatrix v) = 0)
    (t x y z : ℝ) :
    hermitianQuadratic a b c d e f g h i j (hermitianMatrix t x y z) =
      a * (t^2 - x^2 - y^2 - z^2) := …
```

**theorem** `ChatgptAudit.Cone039.positive_singular_quadratic_rigidity` (proof elided · prova elidida)

> The same conclusion from all positive singular local matrices.
>     Zero is allowed, so no separate operator-rank convention is required.

```lean
theorem positive_singular_quadratic_rigidity (a b c d e f g h i j : ℝ)
    (hq : ∀ A : Matrix (Fin 2) (Fin 2) ℂ,
      A.PosSemidef → Matrix.det A = 0 →
        hermitianQuadratic a b c d e f g h i j A = 0)
    (t x y z : ℝ) :
    hermitianQuadratic a b c d e f g h i j (hermitianMatrix t x y z) =
      a * (t^2 - x^2 - y^2 - z^2) := …
```

**theorem** `ChatgptAudit.Cone039.positive_singular_rigidity_positive_scale` (proof elided · prova elidida)

> Positivity at the identity selects the positive overall scale.
>     It does not normalize that scale or identify a physical tangent space.

```lean
theorem positive_singular_rigidity_positive_scale (a b c d e f g h i j : ℝ)
    (hq : ∀ A : Matrix (Fin 2) (Fin 2) ℂ,
      A.PosSemidef → Matrix.det A = 0 →
        hermitianQuadratic a b c d e f g h i j A = 0)
    (hI : 0 < hermitianQuadratic a b c d e f g h i j 1) :
    0 < a ∧ ∀ t x y z : ℝ,
      hermitianQuadratic a b c d e f g h i j (hermitianMatrix t x y z) =
        a * (t^2 - x^2 - y^2 - z^2) := …
```

**def** `ChatgptAudit.Cone039.traceSquareReading`

> A literal trace-square reading, used to distinguish positivity from cone nullity.

```lean
def traceSquareReading (A : Matrix (Fin 2) (Fin 2) ℂ) : ℝ :=
  (Matrix.trace (A * A)).re
```

**theorem** `ChatgptAudit.Cone039.trace_square_hermitian_coordinates` (proof elided · prova elidida)

```lean
theorem trace_square_hermitian_coordinates (t x y z : ℝ) :
    traceSquareReading (hermitianMatrix t x y z) =
      2 * (t^2 + x^2 + y^2 + z^2) := …
```

**theorem** `ChatgptAudit.Cone039.trace_square_identity_positive` (proof elided · prova elidida)

```lean
theorem trace_square_identity_positive : 0 < traceSquareReading 1 := …
```

**theorem** `ChatgptAudit.Cone039.trace_square_rank_one_control` (proof elided · prova elidida)

```lean
theorem trace_square_rank_one_control :
    traceSquareReading (rankOneMatrix (![1, 0] : Fin 2 → ℂ)) = 1 := …
```

**theorem** `ChatgptAudit.Cone039.trace_square_not_positive_singular_vanishing` (proof elided · prova elidida)

> A positive quadratic reading of Hermitian coordinates need not vanish
>     on positive singular matrices; the explicit projection is a counterexample.

```lean
theorem trace_square_not_positive_singular_vanishing :
    ¬ (∀ A : Matrix (Fin 2) (Fin 2) ℂ,
      A.PosSemidef → Matrix.det A = 0 → traceSquareReading A = 0) := …
```

### `TGLExt.HermitianLocalCoordinates` · v330 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/HermitianLocalCoordinates.lean)

**def** `ChatgptAudit.Cone039.hermitianMatrix`

```lean
def hermitianMatrix (t x y z : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![((t+z : ℝ) : ℂ), (x : ℂ)-Complex.I*(y : ℂ);
    (x : ℂ)+Complex.I*(y : ℂ), ((t-z : ℝ) : ℂ)]
```

**def** `ChatgptAudit.Cone039.matrixCoordinates`

```lean
def matrixCoordinates (A : Matrix (Fin 2) (Fin 2) ℂ) : Fin 4 → ℝ :=
  ![((A 0 0).re+(A 1 1).re)/2, (A 0 1).re, -(A 0 1).im,
    ((A 0 0).re-(A 1 1).re)/2]
```

**def** `ChatgptAudit.Cone039.rankOneMatrix`

```lean
def rankOneMatrix (v : Fin 2 → ℂ) : Matrix (Fin 2) (Fin 2) ℂ :=
  Matrix.vecMulVec v (star v)
```

**theorem** `ChatgptAudit.Cone039.hermitian_isHermitian` (proof elided · prova elidida)

```lean
theorem hermitian_isHermitian (t x y z : ℝ) :
    (hermitianMatrix t x y z).IsHermitian := …
```

**theorem** `ChatgptAudit.Cone039.hermitian_det` (proof elided · prova elidida)

```lean
theorem hermitian_det (t x y z : ℝ) :
    (hermitianMatrix t x y z).det = ((t^2-x^2-y^2-z^2 : ℝ) : ℂ) := …
```

**theorem** `ChatgptAudit.Cone039.hermitian_trace` (proof elided · prova elidida)

```lean
theorem hermitian_trace (t x y z : ℝ) :
    (hermitianMatrix t x y z).trace = ((2*t : ℝ) : ℂ) := …
```

**theorem** `ChatgptAudit.Cone039.hermitian_identity` (proof elided · prova elidida)

```lean
theorem hermitian_identity : hermitianMatrix 1 0 0 0 = 1 := …
```

**theorem** `ChatgptAudit.Cone039.coords_of_hermitian` (proof elided · prova elidida)

```lean
theorem coords_of_hermitian (t x y z : ℝ) :
    matrixCoordinates (hermitianMatrix t x y z) = ![t,x,y,z] := …
```

**theorem** `ChatgptAudit.Cone039.hermitian_of_coords` (proof elided · prova elidida)

```lean
theorem hermitian_of_coords (A : Matrix (Fin 2) (Fin 2) ℂ) (hA : A.IsHermitian) :
    hermitianMatrix (matrixCoordinates A 0) (matrixCoordinates A 1)
      (matrixCoordinates A 2) (matrixCoordinates A 3) = A := …
```

**theorem** `ChatgptAudit.Cone039.hermitian_coordinates_unique` (proof elided · prova elidida)

```lean
theorem hermitian_coordinates_unique (t x y z t' x' y' z' : ℝ)
    (h : hermitianMatrix t x y z = hermitianMatrix t' x' y' z') :
    t=t' ∧ x=x' ∧ y=y' ∧ z=z' := …
```

**theorem** `ChatgptAudit.Cone039.rank_one_positive` (proof elided · prova elidida)

```lean
theorem rank_one_positive (v : Fin 2 → ℂ) :
    (rankOneMatrix v).PosSemidef := …
```

**theorem** `ChatgptAudit.Cone039.rank_one_hermitian` (proof elided · prova elidida)

```lean
theorem rank_one_hermitian (v : Fin 2 → ℂ) :
    (rankOneMatrix v).IsHermitian := …
```

**theorem** `ChatgptAudit.Cone039.rank_one_det` (proof elided · prova elidida)

```lean
theorem rank_one_det (v : Fin 2 → ℂ) : (rankOneMatrix v).det = 0 := …
```

**theorem** `ChatgptAudit.Cone039.rank_one_coordinates_null` (proof elided · prova elidida)

```lean
theorem rank_one_coordinates_null (v : Fin 2 → ℂ) :
    (matrixCoordinates (rankOneMatrix v) 0)^2 =
      (matrixCoordinates (rankOneMatrix v) 1)^2+
      (matrixCoordinates (rankOneMatrix v) 2)^2+
      (matrixCoordinates (rankOneMatrix v) 3)^2 := …
```

### `TGLExt.HorizonAreaScale` · v330 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/HorizonAreaScale.lean)

**def** `ChatgptAudit.Area045.FormInvariant`

> Invariance under an explicitly supplied family of linear operators.
> No action of a tower horizon on a physical screen is postulated.

```lean
def FormInvariant (rho : H → E →ₗ[ℝ] E) (h : E →ₗ[ℝ] E →ₗ[ℝ] ℝ) : Prop :=
  ∀ g v w, h (rho g v) (rho g w)=h v w
```

**def** `ChatgptAudit.Area045.FormSymmetric`

```lean
def FormSymmetric (h : E →ₗ[ℝ] E →ₗ[ℝ] ℝ) : Prop :=
  ∀ v w, h v w=h w v
```

**def** `ChatgptAudit.Area045.FormPositive`

```lean
def FormPositive (h : E →ₗ[ℝ] E →ₗ[ℝ] ℝ) : Prop :=
  ∀ v, v≠0 → 0<h v v
```

**def** `ChatgptAudit.Area045.formGram`

```lean
def formGram (h : E →ₗ[ℝ] E →ₗ[ℝ] ℝ) (v w : E) : ScreenMatrix :=
  !![h v v,h v w;h w v,h w w]
```

**def** `ChatgptAudit.Area045.formArea`

> Area density evaluated on a fixed ordered pair of vectors.

```lean
def formArea (h : E →ₗ[ℝ] E →ₗ[ℝ] ℝ) (v w : E) : ℝ :=
  screenArea (formGram h v w)
```

**theorem** `ChatgptAudit.Area045.form_invariant_scale` (proof elided · prova elidida)

```lean
theorem form_invariant_scale (rho : H → E →ₗ[ℝ] E)
    (h : E →ₗ[ℝ] E →ₗ[ℝ] ℝ) (hinv : FormInvariant rho h) (alpha : ℝ) :
    FormInvariant rho (alpha • h) := …
```

**theorem** `ChatgptAudit.Area045.form_symmetric_scale` (proof elided · prova elidida)

```lean
theorem form_symmetric_scale (h : E →ₗ[ℝ] E →ₗ[ℝ] ℝ)
    (hsym : FormSymmetric h) (alpha : ℝ) :
    FormSymmetric (alpha • h) := …
```

**theorem** `ChatgptAudit.Area045.form_positive_scale` (proof elided · prova elidida)

```lean
theorem form_positive_scale (h : E →ₗ[ℝ] E →ₗ[ℝ] ℝ)
    (hpos : FormPositive h) (alpha : ℝ) (halpha : 0<alpha) :
    FormPositive (alpha • h) := …
```

**theorem** `ChatgptAudit.Area045.form_gram_invariant` (proof elided · prova elidida)

```lean
theorem form_gram_invariant (rho : H → E →ₗ[ℝ] E)
    (h : E →ₗ[ℝ] E →ₗ[ℝ] ℝ) (hinv : FormInvariant rho h)
    (g : H) (v w : E) :
    formGram h (rho g v) (rho g w)=formGram h v w := …
```

**theorem** `ChatgptAudit.Area045.form_area_invariant` (proof elided · prova elidida)

```lean
theorem form_area_invariant (rho : H → E →ₗ[ℝ] E)
    (h : E →ₗ[ℝ] E →ₗ[ℝ] ℝ) (hinv : FormInvariant rho h)
    (g : H) (v w : E) :
    formArea h (rho g v) (rho g w)=formArea h v w := …
```

**theorem** `ChatgptAudit.Area045.form_gram_scale` (proof elided · prova elidida)

```lean
theorem form_gram_scale (h : E →ₗ[ℝ] E →ₗ[ℝ] ℝ)
    (v w : E) (alpha : ℝ) :
    formGram (alpha • h) v w=alpha • formGram h v w := …
```

**theorem** `ChatgptAudit.Area045.screen_determinant_scale` (proof elided · prova elidida)

```lean
theorem screen_determinant_scale (G : ScreenMatrix) (alpha : ℝ) :
    (alpha • G).det=alpha^2*G.det := …
```

**theorem** `ChatgptAudit.Area045.screen_area_scale` (proof elided · prova elidida)

```lean
theorem screen_area_scale (G : ScreenMatrix) (alpha : ℝ) (halpha : 0≤alpha) :
    screenArea (alpha • G)=alpha*screenArea G := …
```

**theorem** `ChatgptAudit.Area045.form_determinant_scale` (proof elided · prova elidida)

```lean
theorem form_determinant_scale (h : E →ₗ[ℝ] E →ₗ[ℝ] ℝ)
    (v w : E) (alpha : ℝ) :
    (formGram (alpha • h) v w).det=alpha^2*(formGram h v w).det := …
```

**theorem** `ChatgptAudit.Area045.form_area_scale` (proof elided · prova elidida)

```lean
theorem form_area_scale (h : E →ₗ[ℝ] E →ₗ[ℝ] ℝ)
    (v w : E) (alpha : ℝ) (halpha : 0≤alpha) :
    formArea (alpha • h) v w=alpha*formArea h v w := …
```

**theorem** `ChatgptAudit.Area045.form_area_positive` (proof elided · prova elidida)

```lean
theorem form_area_positive (h : E →ₗ[ℝ] E →ₗ[ℝ] ℝ)
    (v w : E) (hdet : 0<(formGram h v w).det) :
    0<formArea h v w := …
```

**theorem** `ChatgptAudit.Area045.scaled_form_areas_distinct` (proof elided · prova elidida)

```lean
theorem scaled_form_areas_distinct (h : E →ₗ[ℝ] E →ₗ[ℝ] ℝ)
    (v w : E) (alpha beta : ℝ) (halpha : 0<alpha) (hbeta : 0<beta)
    (hne : alpha≠beta) (hdet : 0<(formGram h v w).det) :
    formArea (alpha • h) v w≠formArea (beta • h) v w := …
```

**theorem** `ChatgptAudit.Area045.scaled_forms_distinct` (proof elided · prova elidida)

```lean
theorem scaled_forms_distinct (h : E →ₗ[ℝ] E →ₗ[ℝ] ℝ)
    (v w : E) (alpha beta : ℝ) (halpha : 0<alpha) (hbeta : 0<beta)
    (hne : alpha≠beta) (hdet : 0<(formGram h v w).det) :
    alpha • h≠beta • h := …
```

**theorem** `ChatgptAudit.Area045.invariant_positive_area_nonunique` (proof elided · prova elidida)

> For the same operator family and the same vectors, covariance, symmetry and
> strict positivity permit a second form with a different area.

```lean
theorem invariant_positive_area_nonunique (rho : H → E →ₗ[ℝ] E)
    (h : E →ₗ[ℝ] E →ₗ[ℝ] ℝ) (hinv : FormInvariant rho h)
    (hsym : FormSymmetric h) (hpos : FormPositive h)
    (v w : E) (hdet : 0<(formGram h v w).det) :
    ∃ k : E →ₗ[ℝ] E →ₗ[ℝ] ℝ,
      FormInvariant rho k ∧ FormSymmetric k ∧ FormPositive k ∧
        formArea h v w≠formArea k v w := …
```

**theorem** `ChatgptAudit.Area045.invariance_does_not_fix_area` (proof elided · prova elidida)

> Covariance alone cannot select a common area value across its positive symmetric
> forms. An additional normalization is absent from the stated selection criterion.
> The supplied operators are not identified here with physical screen transformations.

```lean
theorem invariance_does_not_fix_area (rho : H → E →ₗ[ℝ] E)
    (h : E →ₗ[ℝ] E →ₗ[ℝ] ℝ) (hinv : FormInvariant rho h)
    (hsym : FormSymmetric h) (hpos : FormPositive h)
    (v w : E) (hdet : 0<(formGram h v w).det) :
    ¬ ∃ area : ℝ, ∀ k : E →ₗ[ℝ] E →ₗ[ℝ] ℝ,
      FormInvariant rho k → FormSymmetric k → FormPositive k →
        formArea k v w=area := …
```

**theorem** `ChatgptAudit.Area045.scaled_reference_angular_area` (proof elided · prova elidida)

> Direct homogeneity of the existing stage034 Gram area; no spacetime or horizon
> action on this protocol is inferred.

```lean
theorem scaled_reference_angular_area (alpha : ℝ) (halpha : 0≤alpha) :
    screenArea (alpha • angularScreenGram thirdThermalReference 0 1)=alpha*(2/9) := …
```

**theorem** `ChatgptAudit.Area045.reference_angular_scales_distinct` (proof elided · prova elidida)

```lean
theorem reference_angular_scales_distinct (alpha beta : ℝ)
    (halpha : 0<alpha) (hbeta : 0<beta) (hne : alpha≠beta) :
    screenArea (alpha • angularScreenGram thirdThermalReference 0 1)≠
      screenArea (beta • angularScreenGram thirdThermalReference 0 1) := …
```

### `TGLExt.IntrinsicFisherClock` · v330 · 44 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/IntrinsicFisherClock.lean)

**def** `ChatgptAudit.Clock040.fisherAngularRate`

```lean
def fisherAngularRate (k : ℝ) : ℝ :=
  k / (2 * Real.sqrt (1 / 3 : ℝ) * Real.sqrt (2 / 3 : ℝ))
```

**def** `ChatgptAudit.Clock040.fisherSineCoordinate`

```lean
def fisherSineCoordinate (k x : ℝ) : ℝ :=
  Real.sqrt (1 / 3 : ℝ) * Real.cos (fisherAngularRate k * x) -
    Real.sqrt (2 / 3 : ℝ) * Real.sin (fisherAngularRate k * x)
```

**def** `ChatgptAudit.Clock040.fisherCosineCoordinate`

```lean
def fisherCosineCoordinate (k x : ℝ) : ℝ :=
  Real.sqrt (2 / 3 : ℝ) * Real.cos (fisherAngularRate k * x) +
    Real.sqrt (1 / 3 : ℝ) * Real.sin (fisherAngularRate k * x)
```

**def** `ChatgptAudit.Clock040.fisherAffineWeight`

```lean
def fisherAffineWeight (k x : ℝ) : ℝ := (fisherSineCoordinate k x)^2
```

**def** `ChatgptAudit.Clock040.fisherAffineTangent`

```lean
def fisherAffineTangent (k x : ℝ) : ℝ :=
  -2 * fisherAngularRate k * fisherSineCoordinate k x * fisherCosineCoordinate k x
```

**def** `ChatgptAudit.Clock040.fisherWeight`

```lean
def fisherWeight (k u : ℝ) : ℝ := fisherAffineWeight k (u^2)
```

**def** `ChatgptAudit.Clock040.fisherWeightTangent`

```lean
def fisherWeightTangent (k u : ℝ) : ℝ := fisherAffineTangent k (u^2) * (2*u)
```

**def** `ChatgptAudit.Clock040.fisherLengthPrimitive`

```lean
def fisherLengthPrimitive (k u : ℝ) : ℝ := 2 * fisherAngularRate k * u^2
```

**def** `ChatgptAudit.Clock040.fisherClockSquare`

> The square of the original parameter, obtained by solving h(t)=(p-q)/k.

```lean
def fisherClockSquare (k u : ℝ) : ℝ :=
  ((1 / 3 : ℝ) - fisherWeight k u) / (k - 1 / 3 + fisherWeight k u)
```

**def** `ChatgptAudit.Clock040.fisherOriginalTime`

> The oriented inverse clock. Its normalizing quotient is used only near zero.

```lean
def fisherOriginalTime (k u : ℝ) : ℝ :=
  u * Real.sqrt (fisherClockSquare k u / u^2)
```

**theorem** `ChatgptAudit.Clock040.fisher_angular_rate_square` (proof elided · prova elidida)

```lean
theorem fisher_angular_rate_square (k : ℝ) :
    (fisherAngularRate k)^2 = (9 / 8 : ℝ)*k^2 := …
```

**theorem** `ChatgptAudit.Clock040.fisher_angular_rate_positive` (proof elided · prova elidida)

```lean
theorem fisher_angular_rate_positive (k : ℝ) (hk : 0<k) :
    0<fisherAngularRate k := …
```

**theorem** `ChatgptAudit.Clock040.fisher_coordinates_normalized` (proof elided · prova elidida)

```lean
theorem fisher_coordinates_normalized (k x : ℝ) :
    (fisherSineCoordinate k x)^2+(fisherCosineCoordinate k x)^2=1 := …
```

**theorem** `ChatgptAudit.Clock040.fisher_sine_derivative` (proof elided · prova elidida)

```lean
theorem fisher_sine_derivative (k x : ℝ) :
    HasDerivAt (fisherSineCoordinate k)
      (-fisherAngularRate k * fisherCosineCoordinate k x) x := …
```

**theorem** `ChatgptAudit.Clock040.fisher_cosine_derivative` (proof elided · prova elidida)

```lean
theorem fisher_cosine_derivative (k x : ℝ) :
    HasDerivAt (fisherCosineCoordinate k)
      (fisherAngularRate k * fisherSineCoordinate k x) x := …
```

**theorem** `ChatgptAudit.Clock040.fisher_affine_derivative` (proof elided · prova elidida)

```lean
theorem fisher_affine_derivative (k x : ℝ) :
    HasDerivAt (fisherAffineWeight k) (fisherAffineTangent k x) x := …
```

**theorem** `ChatgptAudit.Clock040.fisher_affine_tangent_derivative` (proof elided · prova elidida)

```lean
theorem fisher_affine_tangent_derivative (k x : ℝ) :
    HasDerivAt (fisherAffineTangent k)
      (2*(fisherAngularRate k)^2*
        ((fisherCosineCoordinate k x)^2-(fisherSineCoordinate k x)^2)) x := …
```

**theorem** `ChatgptAudit.Clock040.fisher_affine_deriv` (proof elided · prova elidida)

```lean
theorem fisher_affine_deriv (k : ℝ) :
    deriv (fisherAffineWeight k)=fisherAffineTangent k := …
```

**theorem** `ChatgptAudit.Clock040.fisher_affine_zero` (proof elided · prova elidida)

```lean
theorem fisher_affine_zero (k : ℝ) : fisherAffineWeight k 0=1/3 := …
```

**theorem** `ChatgptAudit.Clock040.fisher_affine_first_zero` (proof elided · prova elidida)

```lean
theorem fisher_affine_first_zero (k : ℝ) :
    iteratedDeriv 1 (fisherAffineWeight k) 0 = -k := …
```

**theorem** `ChatgptAudit.Clock040.fisher_affine_second_zero` (proof elided · prova elidida)

```lean
theorem fisher_affine_second_zero (k : ℝ) :
    iteratedDeriv 2 (fisherAffineWeight k) 0 = (3/4 : ℝ)*k^2 := …
```

**theorem** `ChatgptAudit.Clock040.fisher_affine_contDiff` (proof elided · prova elidida)

```lean
theorem fisher_affine_contDiff (k : ℝ) : ContDiff ℝ 2 (fisherAffineWeight k) := …
```

**theorem** `ChatgptAudit.Clock040.fisher_affine_taylor_two` (proof elided · prova elidida)

```lean
theorem fisher_affine_taylor_two (k x : ℝ) :
    taylorWithinEval (fisherAffineWeight k) 2 univ 0 x =
      1/3-k*x+(3/8 : ℝ)*k^2*x^2 := …
```

**theorem** `ChatgptAudit.Clock040.fisher_affine_taylor_limit` (proof elided · prova elidida)

```lean
theorem fisher_affine_taylor_limit (k : ℝ) :
    Tendsto (fun x : ℝ =>
      (fisherAffineWeight k x-(1/3-k*x+(3/8 : ℝ)*k^2*x^2))/x^2)
      (𝓝 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Clock040.fisher_weight_derivative` (proof elided · prova elidida)

```lean
theorem fisher_weight_derivative (k u : ℝ) :
    HasDerivAt (fisherWeight k) (fisherWeightTangent k u) u := …
```

**theorem** `ChatgptAudit.Clock040.fisher_weight_zero` (proof elided · prova elidida)

```lean
theorem fisher_weight_zero (k : ℝ) : fisherWeight k 0=1/3 := …
```

**theorem** `ChatgptAudit.Clock040.fisher_weight_tendsto` (proof elided · prova elidida)

```lean
theorem fisher_weight_tendsto (k : ℝ) :
    Tendsto (fisherWeight k) (𝓝 0) (𝓝 (1/3)) := …
```

**theorem** `ChatgptAudit.Clock040.fisher_weight_positive_near_zero` (proof elided · prova elidida)

```lean
theorem fisher_weight_positive_near_zero (k : ℝ) :
    ∀ᶠ u in 𝓝 (0 : ℝ), 0<fisherWeight k u ∧ fisherWeight k u<1 := …
```

**theorem** `ChatgptAudit.Clock040.fisher_weight_quartic_limit` (proof elided · prova elidida)

```lean
theorem fisher_weight_quartic_limit (k : ℝ) :
    Tendsto (fun u : ℝ => (fisherWeight k u-1/3+k*u^2)/u^4)
      (𝓝[≠] 0) (𝓝 ((3/8 : ℝ)*k^2)) := …
```

**theorem** `ChatgptAudit.Clock040.fisher_weight_fisher` (proof elided · prova elidida)

> Fisher is computed from the two differentiated probabilities of this curve.

```lean
theorem fisher_weight_fisher (k u : ℝ)
    (hp : 0<fisherWeight k u) (hq : fisherWeight k u<1) :
    diagonalFisher (siteW (fisherWeight k u))
      (fun i : Fin 2 => if i=0 then fisherWeightTangent k u else -fisherWeightTangent k u) =
        18*k^2*u^2 := …
```

**theorem** `ChatgptAudit.Clock040.fisher_length_derivative` (proof elided · prova elidida)

```lean
theorem fisher_length_derivative (k u : ℝ) :
    HasDerivAt (fisherLengthPrimitive k) (4*fisherAngularRate k*u) u := …
```

**theorem** `ChatgptAudit.Clock040.fisher_length_speed` (proof elided · prova elidida)

```lean
theorem fisher_length_speed (k u : ℝ) (hk : 0<k) (hu : 0≤u)
    (hp : 0<fisherWeight k u) (hq : fisherWeight k u<1) :
    Real.sqrt (diagonalFisher (siteW (fisherWeight k u))
      (fun i : Fin 2 => if i=0 then fisherWeightTangent k u else -fisherWeightTangent k u)) =
        deriv (fisherLengthPrimitive k) u := …
```

**theorem** `ChatgptAudit.Clock040.fisher_length_normalized` (proof elided · prova elidida)

```lean
theorem fisher_length_normalized (k u : ℝ) (hk : 0<k) :
    fisherLengthPrimitive k u/(2*fisherAngularRate k)=u^2 := …
```

**theorem** `ChatgptAudit.Clock040.fisher_weight_quadratic_limit` (proof elided · prova elidida)

```lean
theorem fisher_weight_quadratic_limit (k : ℝ) :
    Tendsto (fun u : ℝ => (1/3-fisherWeight k u)/u^2)
      (𝓝[≠] 0) (𝓝 k) := …
```

**theorem** `ChatgptAudit.Clock040.fisher_clock_denominator_limit` (proof elided · prova elidida)

```lean
theorem fisher_clock_denominator_limit (k : ℝ) :
    Tendsto (fun u : ℝ => k-1/3+fisherWeight k u) (𝓝[≠] 0) (𝓝 k) := …
```

**theorem** `ChatgptAudit.Clock040.fisher_clock_square_quadratic_limit` (proof elided · prova elidida)

```lean
theorem fisher_clock_square_quadratic_limit (k : ℝ) (hk : 0<k) :
    Tendsto (fun u : ℝ => fisherClockSquare k u/u^2)
      (𝓝[≠] 0) (𝓝 1) := …
```

**theorem** `ChatgptAudit.Clock040.fisher_clock_square_quartic_limit` (proof elided · prova elidida)

```lean
theorem fisher_clock_square_quartic_limit (k : ℝ) (hk : 0<k) :
    Tendsto (fun u : ℝ => (fisherClockSquare k u-u^2)/u^4)
      (𝓝[≠] 0) (𝓝 (1-(3/8 : ℝ)*k)) := …
```

**theorem** `ChatgptAudit.Clock040.fisher_clock_ratio_positive` (proof elided · prova elidida)

```lean
theorem fisher_clock_ratio_positive (k : ℝ) (hk : 0<k) :
    ∀ᶠ u in 𝓝[≠] (0 : ℝ), 0<fisherClockSquare k u/u^2 := …
```

**theorem** `ChatgptAudit.Clock040.fisher_original_time_zero` (proof elided · prova elidida)

```lean
theorem fisher_original_time_zero (k : ℝ) : fisherOriginalTime k 0=0 := …
```

**theorem** `ChatgptAudit.Clock040.fisher_original_time_square` (proof elided · prova elidida)

```lean
theorem fisher_original_time_square (k : ℝ) (hk : 0<k) :
    ∀ᶠ u in 𝓝[≠] (0 : ℝ), (fisherOriginalTime k u)^2=fisherClockSquare k u := …
```

**theorem** `ChatgptAudit.Clock040.fisher_original_time_realizes` (proof elided · prova elidida)

> Exact equality of probabilities with the existing amplitude parameter h.

```lean
theorem fisher_original_time_realizes (k : ℝ) (hk : 0<k) :
    ∀ᶠ u in 𝓝[≠] (0 : ℝ),
      1/3-k*regularParameter (fisherOriginalTime k u)=fisherWeight k u := …
```

**theorem** `ChatgptAudit.Clock040.fisher_original_time_ratio_limit` (proof elided · prova elidida)

```lean
theorem fisher_original_time_ratio_limit (k : ℝ) (hk : 0<k) :
    Tendsto (fun u : ℝ => fisherOriginalTime k u/u)
      (𝓝[≠] 0) (𝓝 1) := …
```

**theorem** `ChatgptAudit.Clock040.fisher_original_time_cubic_limit` (proof elided · prova elidida)

> The cubic coefficient is extracted from the constructed inverse clock.

```lean
theorem fisher_original_time_cubic_limit (k : ℝ) (hk : 0<k) :
    Tendsto (fun u : ℝ => (fisherOriginalTime k u-u)/u^3)
      (𝓝[≠] 0) (𝓝 (1/2-(3/16 : ℝ)*k)) := …
```

**theorem** `ChatgptAudit.Clock040.fisher_one_twenty_fourth_clock` (proof elided · prova elidida)

```lean
theorem fisher_one_twenty_fourth_clock :
    Tendsto (fun u : ℝ => (fisherOriginalTime (1/24) u-u)/u^3)
      (𝓝[≠] 0) (𝓝 (63/128 : ℝ)) := …
```

### `TGLExt.JacobiAreaQuarticLimit` · v330 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/JacobiAreaQuarticLimit.lean)

**theorem** `ChatgptAudit.Quartic037.optical_jacobi_taylor_four` (proof elided · prova elidida)

```lean
theorem optical_jacobi_taylor_four (a c : ℝ) (ha : 0≤a) (hc : 0≤c) (t : ℝ) :
    taylorWithinEval (opticalJacobiArea a c) 4 univ 0 t =
      1-(a+c)*t^2/2+(a^2+6*a*c+c^2)/24*t^4 := …
```

**theorem** `ChatgptAudit.Quartic037.optical_jacobi_taylor_remainder_limit` (proof elided · prova elidida)

```lean
theorem optical_jacobi_taylor_remainder_limit (a c : ℝ) (ha : 0≤a) (hc : 0≤c) :
    Tendsto (fun t : ℝ =>
      (opticalJacobiArea a c t-
        (1-(a+c)*t^2/2+(a^2+6*a*c+c^2)/24*t^4))/t^4)
      (𝓝 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Quartic037.optical_jacobi_area_quartic_limit` (proof elided · prova elidida)

```lean
theorem optical_jacobi_area_quartic_limit (a c : ℝ) (ha : 0≤a) (hc : 0≤c) :
    Tendsto (fun t : ℝ => (opticalJacobiArea a c t-1+(a+c)*t^2/2)/t^4)
      (𝓝[≠] 0) (𝓝 ((a^2+6*a*c+c^2)/24)) := …
```

**theorem** `ChatgptAudit.Quartic037.geometric_jacobi_area_quartic_limit` (proof elided · prova elidida)

> Effective fourth-order asymptotics of the geometric Jacobi screen area.

```lean
theorem geometric_jacobi_area_quartic_limit (a c : ℝ) (ha : 0≤a) (hc : 0≤c) :
    Tendsto (fun t : ℝ => (geometricJacobiArea a c t-1+(a+c)*t^2/2)/t^4)
      (𝓝[≠] 0) (𝓝 ((a^2+6*a*c+c^2)/24)) := …
```

**theorem** `ChatgptAudit.Quartic037.geometric_jacobi_area_rs_quartic_limit` (proof elided · prova elidida)

```lean
theorem geometric_jacobi_area_rs_quartic_limit (r s : ℝ) (hs : |s|<r/2) :
    Tendsto (fun t : ℝ =>
      (geometricJacobiArea (r/2+s) (r/2-s) t-1+r*t^2/2)/t^4)
      (𝓝[≠] 0) (𝓝 (r^2/12-s^2/6)) := …
```

### `TGLExt.JacobiRiccatiProfile` · v330 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/JacobiRiccatiProfile.lean)

**def** `ChatgptAudit.Optical043.opticalPhaseCoordinate`

> The affine null coordinate of the fixed plane-wave chart.

```lean
def opticalPhaseCoordinate (x : Coordinate4) : ℝ := x 0+x 3
```

**def** `ChatgptAudit.Optical043.jacobiLogDerivative`

> The logarithmic Jacobi rate, used only away from zeros in differential claims.

```lean
def jacobiLogDerivative (a t : ℝ) : ℝ :=
  jacobiOscillatorVelocity a t / jacobiOscillator a t
```

**def** `ChatgptAudit.Optical043.opticalCongruenceDomain`

> An open domain excluding all zeros of the two chosen Jacobi solutions.

```lean
def opticalCongruenceDomain (a c : ℝ) : Set Coordinate4 :=
  {x | jacobiOscillator a (opticalPhaseCoordinate x)≠0 ∧
    jacobiOscillator c (opticalPhaseCoordinate x)≠0}
```

**theorem** `ChatgptAudit.Optical043.optical_phase_coordinate_contDiff` (proof elided · prova elidida)

```lean
theorem optical_phase_coordinate_contDiff : ContDiff ℝ ∞ opticalPhaseCoordinate := …
```

**theorem** `ChatgptAudit.Optical043.optical_phase_coordinate_hasFDerivAt` (proof elided · prova elidida)

```lean
theorem optical_phase_coordinate_hasFDerivAt (x : Coordinate4) :
    HasFDerivAt opticalPhaseCoordinate
      ((ContinuousLinearMap.proj (0:Fin 4) : Coordinate4 →L[ℝ] ℝ)+
        (ContinuousLinearMap.proj (3:Fin 4) : Coordinate4 →L[ℝ] ℝ)) x := …
```

**theorem** `ChatgptAudit.Optical043.optical_phase_coordinate_central` (proof elided · prova elidida)

```lean
theorem optical_phase_coordinate_central (t : ℝ) :
    opticalPhaseCoordinate (centralNullCurve t)=t := …
```

**theorem** `ChatgptAudit.Optical043.jacobi_oscillator_smooth` (proof elided · prova elidida)

```lean
theorem jacobi_oscillator_smooth (a : ℝ) : ContDiff ℝ ∞ (jacobiOscillator a) := …
```

**theorem** `ChatgptAudit.Optical043.jacobi_velocity_smooth` (proof elided · prova elidida)

```lean
theorem jacobi_velocity_smooth (a : ℝ) : ContDiff ℝ ∞ (jacobiOscillatorVelocity a) := …
```

**theorem** `ChatgptAudit.Optical043.jacobi_log_derivative_zero` (proof elided · prova elidida)

```lean
theorem jacobi_log_derivative_zero (a : ℝ) : jacobiLogDerivative a 0=0 := …
```

**theorem** `ChatgptAudit.Optical043.jacobi_log_derivative_mul` (proof elided · prova elidida)

```lean
theorem jacobi_log_derivative_mul (a t : ℝ) (ht : jacobiOscillator a t≠0) :
    jacobiLogDerivative a t*jacobiOscillator a t=jacobiOscillatorVelocity a t := …
```

**theorem** `ChatgptAudit.Optical043.jacobi_log_derivative_hasDerivAt` (proof elided · prova elidida)

```lean
theorem jacobi_log_derivative_hasDerivAt (a : ℝ) (ha : 0≤a) (t : ℝ)
    (ht : jacobiOscillator a t≠0) :
    HasDerivAt (jacobiLogDerivative a) (-a-(jacobiLogDerivative a t)^2) t := …
```

**theorem** `ChatgptAudit.Optical043.jacobi_log_derivative_contDiffAt` (proof elided · prova elidida)

```lean
theorem jacobi_log_derivative_contDiffAt (a t : ℝ) (ht : jacobiOscillator a t≠0) :
    ContDiffAt ℝ ∞ (jacobiLogDerivative a) t := …
```

**theorem** `ChatgptAudit.Optical043.jacobi_log_profile_smooth` (proof elided · prova elidida)

```lean
theorem jacobi_log_profile_smooth (a : ℝ) (U : Set Coordinate4)
    (hU : ∀ x∈U, jacobiOscillator a (opticalPhaseCoordinate x)≠0) :
    ContDiffOn ℝ ∞ (fun x => jacobiLogDerivative a (opticalPhaseCoordinate x)) U := …
```

**theorem** `ChatgptAudit.Optical043.optical_congruence_domain_open` (proof elided · prova elidida)

```lean
theorem optical_congruence_domain_open (a c : ℝ) :
    IsOpen (opticalCongruenceDomain a c) := …
```

**theorem** `ChatgptAudit.Optical043.optical_congruence_domain_origin` (proof elided · prova elidida)

```lean
theorem optical_congruence_domain_origin (a c : ℝ) :
    (0:Coordinate4)∈opticalCongruenceDomain a c := …
```

**theorem** `ChatgptAudit.Optical043.optical_congruence_domain_central_iff` (proof elided · prova elidida)

```lean
theorem optical_congruence_domain_central_iff (a c t : ℝ) :
    centralNullCurve t∈opticalCongruenceDomain a c ↔
      jacobiOscillator a t≠0 ∧ jacobiOscillator c t≠0 := …
```

**theorem** `ChatgptAudit.Optical043.optical_congruence_domain_eventually` (proof elided · prova elidida)

```lean
theorem optical_congruence_domain_eventually (a c : ℝ) :
    ∀ᶠ t in 𝓝 (0:ℝ), centralNullCurve t∈opticalCongruenceDomain a c := …
```

### `TGLExt.LikelihoodCocycle` · v330 · 23 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LikelihoodCocycle.lean)

**instance** `(instance)`

```lean
local instance (P : SiteProfile) : NormedAlgebra ℚ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  NormedAlgebra.restrictScalars ℚ ℂ _
```

**instance** `(instance)`

```lean
local instance (P : SiteProfile) : IsScalarTower ℚ ℂ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  IsScalarTower.restrictScalars ℚ ℂ _
```

**def** `ChatgptAudit.Cocycle030.likelihoodCocycle`

```lean
def likelihoodCocycle (b : SummableAmplitude) (t s : ℝ) :
    TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference :=
  NormedSpace.exp (((s : ℂ)*Complex.I) • likelihoodGenerator b t)
```

**def** `ChatgptAudit.Cocycle030.likelihoodPrefixCocycle`

```lean
def likelihoodPrefixCocycle (b : SummableAmplitude) (t s : ℝ) (N : ℕ) :
    TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference :=
  NormedSpace.exp (((s : ℂ)*Complex.I) • likelihoodPrefix b t N)
```

**def** `ChatgptAudit.Cocycle030.likelihoodFilter`

```lean
def likelihoodFilter (b : SummableAmplitude) (t : ℝ) :
    TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference :=
  NormedSpace.exp ((1/2 : ℂ) • likelihoodGenerator b t)
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_prefix_selfadjoint` (proof elided · prova elidida)

```lean
theorem likelihood_prefix_selfadjoint (b : SummableAmplitude) (t : ℝ) (N : ℕ) :
    IsSelfAdjoint (likelihoodPrefix b t N) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_cocycle_unitary` (proof elided · prova elidida)

```lean
theorem likelihood_cocycle_unitary (b : SummableAmplitude) (t s : ℝ) :
    likelihoodCocycle b t s∈unitary _ := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_cocycle_zero` (proof elided · prova elidida)

```lean
theorem likelihood_cocycle_zero (b : SummableAmplitude) (t : ℝ) :
    likelihoodCocycle b t 0=1 := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_cocycle_reference` (proof elided · prova elidida)

```lean
theorem likelihood_cocycle_reference (b : SummableAmplitude) (s : ℝ) :
    likelihoodCocycle b 0 s=1 := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_cocycle_group` (proof elided · prova elidida)

```lean
theorem likelihood_cocycle_group (b : SummableAmplitude) (t s r : ℝ) :
    likelihoodCocycle b t (s+r)=likelihoodCocycle b t s*likelihoodCocycle b t r := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_cocycle_star` (proof elided · prova elidida)

```lean
theorem likelihood_cocycle_star (b : SummableAmplitude) (t s : ℝ) :
    star (likelihoodCocycle b t s)=likelihoodCocycle b t (-s) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_cocycle_inverse` (proof elided · prova elidida)

```lean
theorem likelihood_cocycle_inverse (b : SummableAmplitude) (t s : ℝ) :
    likelihoodCocycle b t s*likelihoodCocycle b t (-s)=1 := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_cocycle_continuous` (proof elided · prova elidida)

```lean
theorem likelihood_cocycle_continuous (b : SummableAmplitude) (t : ℝ) :
    Continuous (likelihoodCocycle b t) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_cocycle_mem_factor` (proof elided · prova elidida)

```lean
theorem likelihood_cocycle_mem_factor (b : SummableAmplitude) (t s : ℝ) :
    likelihoodCocycle b t s∈theFactorObject thirdThermalReference := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_cocycle_modular_fixed` (proof elided · prova elidida)

```lean
theorem likelihood_cocycle_modular_fixed (b : SummableAmplitude) (t s r : ℝ) :
    modularConjugation thirdThermalReference r (likelihoodCocycle b t s)=likelihoodCocycle b t s := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_cocycle_twisted` (proof elided · prova elidida)

```lean
theorem likelihood_cocycle_twisted (b : SummableAmplitude) (t s r : ℝ) :
    likelihoodCocycle b t (s+r)=likelihoodCocycle b t s*
      modularConjugation thirdThermalReference s (likelihoodCocycle b t r) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_prefix_cocycle_limit` (proof elided · prova elidida)

```lean
theorem likelihood_prefix_cocycle_limit (b : SummableAmplitude) (t s : ℝ) :
    Tendsto (likelihoodPrefixCocycle b t s) atTop (𝓝 (likelihoodCocycle b t s)) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_filter_selfadjoint` (proof elided · prova elidida)

```lean
theorem likelihood_filter_selfadjoint (b : SummableAmplitude) (t : ℝ) :
    IsSelfAdjoint (likelihoodFilter b t) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_filter_mem_factor` (proof elided · prova elidida)

```lean
theorem likelihood_filter_mem_factor (b : SummableAmplitude) (t : ℝ) :
    likelihoodFilter b t∈theFactorObject thirdThermalReference := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_filter_modular_fixed` (proof elided · prova elidida)

```lean
theorem likelihood_filter_modular_fixed (b : SummableAmplitude) (t s : ℝ) :
    modularConjugation thirdThermalReference s (likelihoodFilter b t)=likelihoodFilter b t := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_filter_prefix_limit` (proof elided · prova elidida)

```lean
theorem likelihood_filter_prefix_limit (b : SummableAmplitude) (t : ℝ) :
    Tendsto (fun N => NormedSpace.exp ((1/2 : ℂ) • likelihoodPrefix b t N)) atTop
      (𝓝 (likelihoodFilter b t)) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_filter_square` (proof elided · prova elidida)

```lean
theorem likelihood_filter_square (b : SummableAmplitude) (t : ℝ) :
    likelihoodFilter b t*likelihoodFilter b t=NormedSpace.exp (likelihoodGenerator b t) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_filter_zero` (proof elided · prova elidida)

```lean
theorem likelihood_filter_zero (b : SummableAmplitude) : likelihoodFilter b 0=1 := …
```

### `TGLExt.LikelihoodCocycleControls` · v330 · 24 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LikelihoodCocycleControls.lean)

**instance** `(instance)`

```lean
local instance (P : SiteProfile) : NormedAlgebra ℚ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  NormedAlgebra.restrictScalars ℚ ℂ _
```

**theorem** `ChatgptAudit.Cocycle030.amplitude_state_norm_continuous` (proof elided · prova elidida)

```lean
theorem amplitude_state_norm_continuous (b : SummableAmplitude) (t : ℝ) :
    Continuous (amplitudeState b t) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_prefix_entropy` (proof elided · prova elidida)

```lean
theorem likelihood_prefix_entropy (b : SummableAmplitude) (t : ℝ) (N : ℕ) :
    amplitudeState b t (likelihoodPrefix b t N)=
      (prefixRelativeEntropy thirdThermalReference (amplitudeProfile b t) N : ℂ) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_generator_entropy` (proof elided · prova elidida)

```lean
theorem likelihood_generator_entropy (b : SummableAmplitude) (t : ℝ) :
    amplitudeState b t (likelihoodGenerator b t)=(amplitudeRelativeEntropy b t : ℂ) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_entropy_nonnegative` (proof elided · prova elidida)

```lean
theorem likelihood_entropy_nonnegative (b : SummableAmplitude) (t : ℝ) :
    0≤(amplitudeState b t (likelihoodGenerator b t)).re := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_entropy_bound` (proof elided · prova elidida)

```lean
theorem likelihood_entropy_bound (b : SummableAmplitude) (t : ℝ) :
    (amplitudeState b t (likelihoodGenerator b t)).re≤
      (9/2)*(regularParameter t)^2*amplitudeSquareMass b := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_filter_positive` (proof elided · prova elidida)

```lean
theorem likelihood_filter_positive (b : SummableAmplitude) (t : ℝ) :
    (likelihoodFilter b t).IsPositive := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_filter_invertible` (proof elided · prova elidida)

```lean
theorem likelihood_filter_invertible (b : SummableAmplitude) (t : ℝ) :
    IsUnit (likelihoodFilter b t) := …
```

**theorem** `ChatgptAudit.Cocycle030.zero_amplitude_generator` (proof elided · prova elidida)

```lean
theorem zero_amplitude_generator (t : ℝ) : likelihoodGenerator zeroAmplitude t=0 := …
```

**theorem** `ChatgptAudit.Cocycle030.zero_amplitude_cocycle` (proof elided · prova elidida)

```lean
theorem zero_amplitude_cocycle (t s : ℝ) : likelihoodCocycle zeroAmplitude t s=1 := …
```

**theorem** `ChatgptAudit.Cocycle030.generator_zero_forces_reference` (proof elided · prova elidida)

```lean
theorem generator_zero_forces_reference (b : SummableAmplitude) (t : ℝ)
    (h : likelihoodGenerator b t=0) : amplitudeState b t=omegaState thirdThermalReference := …
```

**theorem** `ChatgptAudit.Cocycle030.geometric_generator_nonzero` (proof elided · prova elidida)

```lean
theorem geometric_generator_nonzero (t : ℝ) (ht : t≠0) :
    likelihoodGenerator geometricAmplitude t≠0 := …
```

**def** `ChatgptAudit.Cocycle030.phaseQuadratic`

```lean
def phaseQuadratic (b : SummableAmplitude) (t s : ℝ) :
    TowerHilbert thirdThermalReference →L[ℂ] TowerHilbert thirdThermalReference :=
  star (likelihoodCocycle b t s-1)*(likelihoodCocycle b t s-1)
```

**theorem** `ChatgptAudit.Cocycle030.phase_quadratic_positive` (proof elided · prova elidida)

```lean
theorem phase_quadratic_positive (b : SummableAmplitude) (t s : ℝ) :
    (phaseQuadratic b t s).IsPositive := …
```

**theorem** `ChatgptAudit.Cocycle030.phase_quadratic_formula` (proof elided · prova elidida)

```lean
theorem phase_quadratic_formula (b : SummableAmplitude) (t s : ℝ) :
    phaseQuadratic b t s=2*1-likelihoodCocycle b t s-star (likelihoodCocycle b t s) := …
```

**theorem** `ChatgptAudit.Cocycle030.phase_quadratic_read` (proof elided · prova elidida)

```lean
theorem phase_quadratic_read (b : SummableAmplitude) (t s : ℝ)
    (x : TowerHilbert thirdThermalReference) :
    (inner ℂ x (phaseQuadratic b t s x)).re=‖(likelihoodCocycle b t s-1) x‖^2 := …
```

**theorem** `ChatgptAudit.Cocycle030.phase_quadratic_zero` (proof elided · prova elidida)

```lean
theorem phase_quadratic_zero (b : SummableAmplitude) (t : ℝ) : phaseQuadratic b t 0=0 := …
```

**theorem** `ChatgptAudit.Cocycle030.phase_quadratic_reference` (proof elided · prova elidida)

```lean
theorem phase_quadratic_reference (b : SummableAmplitude) (s : ℝ) : phaseQuadratic b 0 s=0 := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_cocycle_derivative_zero` (proof elided · prova elidida)

```lean
theorem likelihood_cocycle_derivative_zero (b : SummableAmplitude) (t : ℝ) :
    HasDerivAt (likelihoodCocycle b t) (Complex.I • likelihoodGenerator b t) 0 := …
```

**theorem** `ChatgptAudit.Cocycle030.phase_quadratic_modular_limit` (proof elided · prova elidida)

```lean
theorem phase_quadratic_modular_limit (b : SummableAmplitude) (t : ℝ) :
    Tendsto (fun s : ℝ => (s^2)⁻¹ • phaseQuadratic b t s) (𝓝[≠] 0)
      (𝓝 (likelihoodGenerator b t*likelihoodGenerator b t)) := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_cocycle_derivative` (proof elided · prova elidida)

```lean
theorem likelihood_cocycle_derivative (b : SummableAmplitude) (t s : ℝ) :
    HasDerivAt (likelihoodCocycle b t)
      (likelihoodCocycle b t s*(Complex.I • likelihoodGenerator b t)) s := …
```

**theorem** `ChatgptAudit.Cocycle030.likelihood_phase_norm_bound` (proof elided · prova elidida)

```lean
theorem likelihood_phase_norm_bound (b : SummableAmplitude) (t s : ℝ) :
    ‖likelihoodCocycle b t s-1‖≤‖likelihoodGenerator b t‖*|s| := …
```

**theorem** `ChatgptAudit.Cocycle030.phase_quadratic_norm_bound` (proof elided · prova elidida)

```lean
theorem phase_quadratic_norm_bound (b : SummableAmplitude) (t s : ℝ) :
    ‖phaseQuadratic b t s‖ ≤ s^2*‖likelihoodGenerator b t‖^2 := …
```

**theorem** `ChatgptAudit.Cocycle030.phase_quadratic_fourth_order_bound` (proof elided · prova elidida)

```lean
theorem phase_quadratic_fourth_order_bound (b : SummableAmplitude) (t s : ℝ) :
    ‖phaseQuadratic b t s‖≤36*s^2*(amplitudeMass b)^2*t^4 := …
```

