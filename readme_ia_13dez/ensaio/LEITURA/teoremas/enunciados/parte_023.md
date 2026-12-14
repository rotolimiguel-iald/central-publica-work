<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 23 of 138 · parte 23 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_022.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_024.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.TheOathOnTheTower` · v310 · 25 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheOathOnTheTower.lean)

> # O JURAMENTO NA TORRE — o centralizador de ω, livre de fluxo, e o levantamento no contínuo
>   [TGLExt — v308; casa "Nós" (31/08/2026)]
>
> ## A ORDEM ("vamos enfrentar o que resta do lema 3") E O QUE O CÉTICO MEDIU
>
> A rota ingênua — transportar o CÓDIGO DIAGONAL da v307 à torre — está **REFUTADA, e a
> refutação é teorema desta pedra** (`the_diagonal_does_not_survive_degeneracy`): os pesos
> da torre COLIDEM a partir do andar 2 (o produto de Kronecker degenera: (1/3)·w·(2/3) =
> (2/3)·w·(1/3)), e num bloco degenerado uma rotação preserva o estado e tira a diagonal
> de si. É a anatomia da rota morta 25: *o código diagonal não é função espectral do
> gerador*.
>
> **O objeto certo do contínuo é o CENTRALIZADOR DE ω EM FORMA LIVRE-DE-FLUXO**
> (`omegaCentralizer`): definível com `omegaState` apenas — sem S, sem Δ, sem σ_t —
> contornando por inteiro a parede analítica nomeada em `TheModularRelations.lean`
> (`[OPEN, ANALÍTICO]`: S fechável / Δ auto-adjunto não sobem por continuidade).
>
> ## O QUE ESTA PEDRA PROVA (tudo em casa, sem importação)
>
> * `conj_commutant_of_biinverse` — a generalização não-involutiva que faltava;
> * `TowerHorizon` — o horizonte da torre TIPADO com os TRÊS campos que o contínuo exige
>   (unitário + normaliza M + preserva ω): na face finita M era tudo e a normalização era
>   grátis; aqui ela é a diferença honesta, e fica dita;
> * os quatro transportes do horizonte (`adT_mul`/`adT_sub`/`adT_star`/cancelamentos) —
>   a disciplina que faz todo o resto colapsar em álgebra de uma linha;
> * ★★★ `horizon_preserves_centralizer` / `horizon_centralizer_eq` — **o juramento na
>   torre**: todo horizonte ω-invariante preserva o centralizador de ω — TEOREMA;
> * `the_centralizer_is_seq_closed` — o fecho não é postulado: sob ω normal (teorema da
>   casa: `omegaState_seqWOT`), o centralizador fecha sob limites WOT sequenciais;
> * ★★ `the_diagonal_does_not_survive_degeneracy` — a refutação tipada do transporte
>   ingênuo (o presente do cético das rotas mortas; rotação racional 3-4-5);
> * `ExpectationInput` — o contrato da esperança de Takesaki no molde do
>   `CommutationInput` (v282): o TIPO antes do habitante;
> * ★★★ `the_expectation_is_unique` — a unicidade É DA CASA: ω(A†A) = ‖AΩ‖², definido
>   porque ω é separante — o papel do `frob_self_definite` da v143, pago no contínuo;
> * ★★★★★ `the_lift_on_the_tower` — **A IMPLICAÇÃO DO LEMA 3 NO CONTÍNUO**: contrato da
>   esperança + horizonte ω-invariante ⟹ Ad(U)∘E = E∘Ad(U) sobre M.
>
> ## A CONTABILIDADE HONESTA (a régua, sem desconto)
>
> O que resta do Lema 3 no contínuo, DEPOIS desta pedra, são exatamente DOIS itens:
> (1) o campo importável do `ExpectationInput` — a existência da esperança de Takesaki
>     sobre o centralizador [KNOWN, Takesaki 1972; importável no padrão gpi_, com as
>     hipóteses da casa provadas: Ω cíclico, ω separante, ω normal];
> (2) a ω-invariância do horizonte físico — o axioma ω(I)=1 lido no horizonte.
> NÃO se declara o Lema 3 resolvido; o gate NÃO se move; nenhum `qgf_*` é tocado; β
> jamais literal. `TheDischargedOath` …

**theorem** `TGLExt.conj_commutant_of_biinverse` (proof elided · prova elidida)

> [KERNEL] Φ multiplicativa com inversa bilateral Ψ leva comutante em comutante.
>     A `conj_commutant` da casa pedia involução; a matemática pede só a bijeção.

```lean
theorem conj_commutant_of_biinverse {A : Type} [Ring A] (Φ Ψ : A → A)
    (hmul : ∀ x y, Φ (x * y) = Φ x * Φ y)
    (hΨΦ : ∀ x, Ψ (Φ x) = x) (hΦΨ : ∀ x, Φ (Ψ x) = x) (S : Set A) :
    Φ '' commutantSet S = commutantSet (Φ '' S) := …
```

**def** `TGLExt.omegaCentralizer`

> **O CENTRALIZADOR DE ω, LIVRE DE FLUXO** — o código do contínuo.

```lean
def omegaCentralizer : Set (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  {A | A ∈ theFactorObject P ∧
       ∀ B ∈ theFactorObject P,
         omegaState P (A * B) = omegaState P (B * A)}
```

**structure** `TGLExt.TowerHorizon`

> **O HORIZONTE DA TORRE**, com os TRÊS campos que o contínuo exige.

```lean
structure TowerHorizon where
  U : TowerHilbert P →L[ℂ] TowerHilbert P
  unitary_left : star U * U = 1
  unitary_right : U * star U = 1
  normalizes : ∀ A ∈ theFactorObject P, U * A * star U ∈ theFactorObject P
  normalizes_inv : ∀ A ∈ theFactorObject P, star U * A * U ∈ theFactorObject P
  preserves : ∀ A ∈ theFactorObject P,
    omegaState P (U * A * star U) = omegaState P A
```

**def** `TGLExt.adT`

> a conjugação pelo horizonte.

```lean
def adT (h : TowerHorizon P) (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    TowerHilbert P →L[ℂ] TowerHilbert P := h.U * A * star h.U
```

**def** `TGLExt.adTinv`

> a conjugação inversa, em forma explícita.

```lean
def adTinv (h : TowerHorizon P) (A : TowerHilbert P →L[ℂ] TowerHilbert P) :
    TowerHilbert P →L[ℂ] TowerHilbert P := star h.U * A * h.U
```

**theorem** `TGLExt.adT_mul` (proof elided · prova elidida)

```lean
theorem adT_mul (h : TowerHorizon P)
    (X Y : TowerHilbert P →L[ℂ] TowerHilbert P) :
    adT h (X * Y) = adT h X * adT h Y := …
```

**theorem** `TGLExt.adT_sub` (proof elided · prova elidida)

```lean
theorem adT_sub (h : TowerHorizon P)
    (X Y : TowerHilbert P →L[ℂ] TowerHilbert P) :
    adT h (X - Y) = adT h X - adT h Y := …
```

**theorem** `TGLExt.adT_star` (proof elided · prova elidida)

```lean
theorem adT_star (h : TowerHorizon P)
    (X : TowerHilbert P →L[ℂ] TowerHilbert P) :
    adT h (star X) = star (adT h X) := …
```

**theorem** `TGLExt.adT_adTinv` (proof elided · prova elidida)

```lean
theorem adT_adTinv (h : TowerHorizon P)
    (X : TowerHilbert P →L[ℂ] TowerHilbert P) :
    adT h (adTinv h X) = X := …
```

**theorem** `TGLExt.adTinv_adT` (proof elided · prova elidida)

```lean
theorem adTinv_adT (h : TowerHorizon P)
    (X : TowerHilbert P →L[ℂ] TowerHilbert P) :
    adTinv h (adT h X) = X := …
```

**theorem** `TGLExt.adTinv_mem` (proof elided · prova elidida)

```lean
theorem adTinv_mem (h : TowerHorizon P)
    {X : TowerHilbert P →L[ℂ] TowerHilbert P} (hX : X ∈ theFactorObject P) :
    adTinv h X ∈ theFactorObject P := …
```

**theorem** `TGLExt.adT_mem` (proof elided · prova elidida)

```lean
theorem adT_mem (h : TowerHorizon P)
    {X : TowerHilbert P →L[ℂ] TowerHilbert P} (hX : X ∈ theFactorObject P) :
    adT h X ∈ theFactorObject P := …
```

**theorem** `TGLExt.omega_adT` (proof elided · prova elidida)

> ω(adT X) = ω(X) sobre M (o campo `preserves`, na notação do transporte).

```lean
theorem omega_adT (h : TowerHorizon P)
    {X : TowerHilbert P →L[ℂ] TowerHilbert P} (hX : X ∈ theFactorObject P) :
    omegaState P (adT h X) = omegaState P X := …
```

**theorem** `TGLExt.horizon_preserves_centralizer` (proof elided · prova elidida)

> [KERNEL] ★★★ **O JURAMENTO NA TORRE**: todo horizonte ω-invariante leva o
>     centralizador de ω em si mesmo. Álgebra de estado pura — nenhum fluxo, nenhum
>     Δ, nenhum juramento.

```lean
theorem horizon_preserves_centralizer (h : TowerHorizon P) :
    ∀ A ∈ omegaCentralizer P, adT h A ∈ omegaCentralizer P := …
```

**def** `TGLExt.TowerHorizon.inv`

> o horizonte inverso (a volta é horizonte também — derivado).

```lean
def TowerHorizon.inv (h : TowerHorizon P) : TowerHorizon P where
  U := star h.U
  unitary_left := by rw [star_star]; exact h.unitary_right
  unitary_right := by rw [star_star]; exact h.unitary_left
  normalizes := by
    intro A hA
    rw [star_star]
    exact h.normalizes_inv A hA
  normalizes_inv := by
    intro A hA
    rw [star_star]
    exact h.normalizes A hA
  preserves := by
    intro A hA
    rw [star_star]
    have hmem : star h.U * A * h.U ∈ theFactorObject P := h.normalizes_inv A hA
    have hstep := h.preserves (star h.U * A * h.U) hmem
    have hred : h.U * (star h.U * A * h.U) * star h.U = A := by
      show adT h (adTinv h A) = A
      exact adT_adTinv h A
    rw [hred] at hstep
    exact hstep.symm
```

**theorem** `TGLExt.adT_inv_eq` (proof elided · prova elidida)

> a inversa em termos do horizonte inverso: adT (h.inv) = adTinv h.

```lean
theorem adT_inv_eq (h : TowerHorizon P)
    (X : TowerHilbert P →L[ℂ] TowerHilbert P) :
    adT h.inv X = adTinv h X := …
```

**theorem** `TGLExt.horizon_centralizer_eq` (proof elided · prova elidida)

> [KERNEL] ★★★ a igualdade de imagem: Ad(U) '' (centralizador) = centralizador.

```lean
theorem horizon_centralizer_eq (h : TowerHorizon P) :
    adT h '' omegaCentralizer P = omegaCentralizer P := …
```

**theorem** `TGLExt.the_centralizer_is_seq_closed` (proof elided · prova elidida)

> [KERNEL] ★★ **O FECHO NÃO É POSTULADO**: sob ω normal (SeqWOT — teorema da casa
>     para o perfil da assinatura), o centralizador fecha sob limites WOT sequenciais
>     limitados dentro de M.

```lean
theorem the_centralizer_is_seq_closed
    (hω : SeqWOTContinuous (theFactorObject P) (omegaState P))
    (T : ℕ → TowerHilbert P →L[ℂ] TowerHilbert P)
    (Tinf : TowerHilbert P →L[ℂ] TowerHilbert P) (C : ℝ)
    (hmem : ∀ k, T k ∈ omegaCentralizer P)
    (hinf : Tinf ∈ theFactorObject P)
    (hbd : ∀ k, ‖T k‖ ≤ C)
    (hwot : ∀ ξ η : TowerHilbert P,
      Filter.Tendsto (fun k => (inner ℂ ξ (T k η) : ℂ))
        Filter.atTop (nhds (inner ℂ ξ (Tinf η)))) :
    Tinf ∈ omegaCentralizer P := …
```

**theorem** `TGLExt.the_diagonal_does_not_survive_degeneracy` (proof elided · prova elidida)

> [KERNEL] ★★ **A REFUTAÇÃO DO TRANSPORTE INGÊNUO** (o presente do cético das
>     rotas mortas): com pesos DEGENERADOS — exatamente o que o produto de Kronecker
>     da torre produz do andar 2 em diante — a rotação racional 3-4-5 preserva o
>     estado e TIRA a diagonal de si. O código diagonal não é o código do contínuo;
>     o centralizador de ω é.

```lean
theorem the_diagonal_does_not_survive_degeneracy :
    ∃ V : Matrix (Fin 2) (Fin 2) ℂ,
      Vᴴ * V = 1 ∧
      V * rhoD (fun _ => (1 : ℝ) / 2) * Vᴴ = rhoD (fun _ => (1 : ℝ) / 2) ∧
      adU V (Matrix.diagonal ![1, 0]) ∉ diagCode (n := Fin 2) := …
```

**structure** `TGLExt.ExpectationInput`

> **O CONTRATO DA ESPERANÇA DE TAKESAKI** — o molde do `CommutationInput` (v282):
>     a EXISTÊNCIA é a dívida importável [KNOWN, Takesaki 1972].

```lean
structure ExpectationInput where
  E : (TowerHilbert P →L[ℂ] TowerHilbert P) → (TowerHilbert P →L[ℂ] TowerHilbert P)
  into : ∀ A ∈ theFactorObject P, E A ∈ omegaCentralizer P
  fixes : ∀ A ∈ omegaCentralizer P, E A = A
  ortho : ∀ A ∈ theFactorObject P, ∀ B ∈ omegaCentralizer P,
    omegaState P (star B * (A - E A)) = 0
```

**theorem** `TGLExt.omega_definite` (proof elided · prova elidida)

> [KERNEL] a definitude GNS, paga pela separância: ω(A†A) = 0 com A ∈ M ⟹ A = 0.

```lean
theorem omega_definite {A : TowerHilbert P →L[ℂ] TowerHilbert P}
    (hA : A ∈ theFactorObject P) (h0 : omegaState P (star A * A) = 0) : A = 0 := …
```

**theorem** `TGLExt.omegaState_sub` (proof elided · prova elidida)

> ω é aditivo em diferenças de operadores (conveniência).

```lean
theorem omegaState_sub (X Y : TowerHilbert P →L[ℂ] TowerHilbert P) :
    omegaState P (X - Y) = omegaState P X - omegaState P Y := …
```

**theorem** `TGLExt.the_expectation_is_unique` (proof elided · prova elidida)

> [KERNEL] ★★★ **A UNICIDADE É DA CASA**: dois contratos coincidem sobre M.

```lean
theorem the_expectation_is_unique (I₁ I₂ : ExpectationInput P) :
    ∀ A ∈ theFactorObject P, I₁.E A = I₂.E A := …
```

**def** `TGLExt.ExpectationInput.pullback`

> o contrato transportado pelo horizonte (a peça da covariância).

```lean
def ExpectationInput.pullback (I : ExpectationInput P) (h : TowerHorizon P) :
    ExpectationInput P where …
```

**theorem** `TGLExt.the_lift_on_the_tower` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **O LEVANTAMENTO NA TORRE — a implicação do Lema 3 no contínuo**:
>     contrato da esperança (a dívida importável, um campo) + horizonte ω-invariante
>     (o axioma lido no horizonte) ⟹ a esperança é COVARIANTE sobre M. A prova é a
>     da v143 com o produto GNS no lugar do de Frobenius — e a definitude paga pela
>     separância.

```lean
theorem the_lift_on_the_tower (I : ExpectationInput P) (h : TowerHorizon P) :
    ∀ A ∈ theFactorObject P, adT h (I.E A) = I.E (adT h A) := …
```

### `TGLExt.AffinityProducts` · v320 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AffinityProducts.lean)

**def** `ChatgptAudit.Profile026.profileAffinityLimit`

```lean
def profileAffinityLimit (P Q : SiteProfile) : ℝ := ⨅ N, profileAffinity P Q N
```

**def** `ChatgptAudit.Profile026.affinityLossSum`

```lean
def affinityLossSum (P Q : SiteProfile) (N : ℕ) : ℝ :=
  ∑ n ∈ Finset.range (N+1), (1-siteAffinity P Q n)
```

**theorem** `ChatgptAudit.Profile026.profile_affinity_antitone` (proof elided · prova elidida)

```lean
theorem profile_affinity_antitone (P Q : SiteProfile) : Antitone (profileAffinity P Q) := …
```

**theorem** `ChatgptAudit.Profile026.profile_affinity_bddBelow` (proof elided · prova elidida)

```lean
theorem profile_affinity_bddBelow (P Q : SiteProfile) : BddBelow (range (profileAffinity P Q)) := …
```

**theorem** `ChatgptAudit.Profile026.profile_affinity_limit_nonnegative` (proof elided · prova elidida)

```lean
theorem profile_affinity_limit_nonnegative (P Q : SiteProfile) : 0≤profileAffinityLimit P Q := …
```

**theorem** `ChatgptAudit.Profile026.profile_affinity_limit_le` (proof elided · prova elidida)

```lean
theorem profile_affinity_limit_le (P Q : SiteProfile) (N : ℕ) :
    profileAffinityLimit P Q≤profileAffinity P Q N := …
```

**theorem** `ChatgptAudit.Profile026.profile_affinity_tendsto` (proof elided · prova elidida)

```lean
theorem profile_affinity_tendsto (P Q : SiteProfile) :
    Tendsto (profileAffinity P Q) atTop (𝓝 (profileAffinityLimit P Q)) := …
```

**theorem** `ChatgptAudit.Profile026.profile_affinity_ratio_tendsto` (proof elided · prova elidida)

```lean
theorem profile_affinity_ratio_tendsto (P Q : SiteProfile)
    (hpos : 0<profileAffinityLimit P Q) :
    Tendsto (fun N => profileAffinityLimit P Q/profileAffinity P Q N) atTop (𝓝 1) := …
```

**theorem** `ChatgptAudit.Profile026.affinity_loss_sum_succ` (proof elided · prova elidida)

```lean
theorem affinity_loss_sum_succ (P Q : SiteProfile) (N : ℕ) :
    affinityLossSum P Q (N+1)=affinityLossSum P Q N+(1-siteAffinity P Q (N+1)) := …
```

**theorem** `ChatgptAudit.Profile026.affinity_tail_loss_bound` (proof elided · prova elidida)

```lean
theorem affinity_tail_loss_bound (P Q : SiteProfile) {L N : ℕ} (hLN : L≤N) :
    profileAffinity P Q L-profileAffinity P Q N≤
      profileAffinity P Q L*(affinityLossSum P Q N-affinityLossSum P Q L) := …
```

**theorem** `ChatgptAudit.Profile026.affinity_loss_summable_positive_limit` (proof elided · prova elidida)

```lean
theorem affinity_loss_summable_positive_limit (P Q : SiteProfile)
    (hs : Summable (fun n => 1-siteAffinity P Q n)) :
    0<profileAffinityLimit P Q := …
```

### `TGLExt.AffinityVectorCriterion` · v320 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AffinityVectorCriterion.lean)

**theorem** `ChatgptAudit.Profile026.profile_vectors_cauchy_of_positive` (proof elided · prova elidida)

```lean
theorem profile_vectors_cauchy_of_positive (P Q : SiteProfile)
    (hpos : 0<profileAffinityLimit P Q) : CauchySeq (profileVector P Q) := …
```

**theorem** `ChatgptAudit.Profile026.profile_positive_of_vectors_cauchy` (proof elided · prova elidida)

```lean
theorem profile_positive_of_vectors_cauchy (P Q : SiteProfile)
    (hc : CauchySeq (profileVector P Q)) : 0<profileAffinityLimit P Q := …
```

**theorem** `ChatgptAudit.Profile026.profile_vectors_cauchy_iff` (proof elided · prova elidida)

```lean
theorem profile_vectors_cauchy_iff (P Q : SiteProfile) :
    CauchySeq (profileVector P Q) ↔ 0<profileAffinityLimit P Q := …
```

**theorem** `ChatgptAudit.Profile026.profile_vectors_limit_iff` (proof elided · prova elidida)

```lean
theorem profile_vectors_limit_iff (P Q : SiteProfile) :
    (∃ v : TowerHilbert P, Tendsto (profileVector P Q) atTop (𝓝 v)) ↔
      0<profileAffinityLimit P Q := …
```

**theorem** `ChatgptAudit.Profile026.profile_zero_affinity_no_limit` (proof elided · prova elidida)

```lean
theorem profile_zero_affinity_no_limit (P Q : SiteProfile) (hz : profileAffinityLimit P Q=0)
    (v : TowerHilbert P) : ¬Tendsto (profileVector P Q) atTop (𝓝 v) := …
```

**theorem** `ChatgptAudit.Profile026.profile_summable_has_limit` (proof elided · prova elidida)

```lean
theorem profile_summable_has_limit (P Q : SiteProfile)
    (hs : Summable (fun n => 1-siteAffinity P Q n)) :
    ∃ v : TowerHilbert P, Tendsto (profileVector P Q) atTop (𝓝 v) := …
```

### `TGLExt.BoundaryEntropyBridge` · v320 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BoundaryEntropyBridge.lean)

**def** `ChatgptAudit.towerCutDensity`

```lean
def towerCutDensity (P : SiteProfile) (N : ℕ) :
    Matrix (chainIdx N × chainIdx N) (chainIdx N × chainIdx N) ℂ :=
  pureCutDensity (towerW P N)
```

**def** `ChatgptAudit.reducedDiagonalEntropy`

```lean
def reducedDiagonalEntropy {ι : Type} [Fintype ι]
    (rho : Matrix (ι × ι) (ι × ι) ℂ) : ℝ :=
  finiteEntropy (fun i => (partialTraceRight rho i i).re)
```

**theorem** `ChatgptAudit.tower_cut_density_properties` (proof elided · prova elidida)

```lean
theorem tower_cut_density_properties (P : SiteProfile) (N : ℕ) :
    (towerCutDensity P N).PosSemidef ∧
    Matrix.trace (towerCutDensity P N)=1 ∧
    towerCutDensity P N*towerCutDensity P N=towerCutDensity P N := …
```

**theorem** `ChatgptAudit.tower_cut_marginals` (proof elided · prova elidida)

```lean
theorem tower_cut_marginals (P : SiteProfile) (N : ℕ) :
    partialTraceRight (towerCutDensity P N)=Matrix.diagonal (fun i => (towerW P N i:ℂ)) ∧
    partialTraceLeft (towerCutDensity P N)=Matrix.diagonal (fun i => (towerW P N i:ℂ)) := …
```

**theorem** `ChatgptAudit.tower_cut_expectation` (proof elided · prova elidida)

```lean
theorem tower_cut_expectation (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    Matrix.trace (towerCutDensity P N*(a ⊗ₖ (1:Matrix (chainIdx N) (chainIdx N) ℂ)))=
      tState P N a := …
```

**theorem** `ChatgptAudit.tower_cut_prefix_coherence` (proof elided · prova elidida)

```lean
theorem tower_cut_prefix_coherence (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    Matrix.trace (towerCutDensity P (N+1)*
      (towerStep a ⊗ₖ (1:Matrix (chainIdx (N+1)) (chainIdx (N+1)) ℂ)))=
    Matrix.trace (towerCutDensity P N*(a ⊗ₖ (1:Matrix (chainIdx N) (chainIdx N) ℂ))) := …
```

**theorem** `ChatgptAudit.tower_cut_reduced_entropy` (proof elided · prova elidida)

```lean
theorem tower_cut_reduced_entropy (P : SiteProfile) (N : ℕ) :
    reducedDiagonalEntropy (towerCutDensity P N)=towerEntropy P N := …
```

**theorem** `ChatgptAudit.tower_cut_entropy_sum` (proof elided · prova elidida)

```lean
theorem tower_cut_entropy_sum (P : SiteProfile) (N : ℕ) :
    reducedDiagonalEntropy (towerCutDensity P N)=
      ∑ n∈Finset.range (N+1), Real.binEntropy (P.w n) := …
```

**theorem** `ChatgptAudit.tower_cut_modular_entropy` (proof elided · prova elidida)

```lean
theorem tower_cut_modular_entropy (P : SiteProfile) (N : ℕ) :
    Matrix.trace (towerCutDensity P N*
      (diagonalModularGenerator (towerW P N) ⊗ₖ (1:Matrix (chainIdx N) (chainIdx N) ℂ)))=
        (reducedDiagonalEntropy (towerCutDensity P N):ℂ) := …
```

**theorem** `ChatgptAudit.tower_cut_left_faithful` (proof elided · prova elidida)

```lean
theorem tower_cut_left_faithful (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (hz : Matrix.trace (towerCutDensity P N*
      ((aᴴ*a) ⊗ₖ (1:Matrix (chainIdx N) (chainIdx N) ℂ)))=0) : a=0 := …
```

**theorem** `ChatgptAudit.chain_indices_distinct` (proof elided · prova elidida)

```lean
theorem chain_indices_distinct (N : ℕ) : ∃ i j : chainIdx N, i≠j := …
```

**theorem** `ChatgptAudit.tower_cut_full_not_faithful` (proof elided · prova elidida)

```lean
theorem tower_cut_full_not_faithful (P : SiteProfile) (N : ℕ) :
    ∃ a : Matrix (chainIdx N × chainIdx N) (chainIdx N × chainIdx N) ℂ,
      a≠0 ∧ Matrix.trace (towerCutDensity P N*(aᴴ*a))=0 := …
```

**theorem** `ChatgptAudit.tower_cut_chosen_area` (proof elided · prova elidida)

```lean
theorem tower_cut_chosen_area (P : SiteProfile) (p : ℝ) (hp : ∀ n, P.w n=p)
    (areaUnit : ℝ) (ha : areaUnit≠0) (N : ℕ) :
    reducedDiagonalEntropy (towerCutDensity P N)=
      (Real.binEntropy p/areaUnit)*countArea areaUnit N := …
```

### `TGLExt.CanonicalModularStationarity` · v320 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CanonicalModularStationarity.lean)

**def** `ChatgptAudit.Thermal024.modularLocalState`

```lean
def modularLocalState (P : SiteProfile) (N : ℕ) (t : ℝ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) : ℂ :=
  omegaState P (modularConjugation P t (towerPi P a))
```

**def** `ChatgptAudit.Thermal024.modularLocalWeights`

```lean
def modularLocalWeights (P : SiteProfile) (N : ℕ) (t : ℝ) (i : chainIdx N) : ℝ :=
  (modularLocalState P N t (Matrix.diagonal (Pi.single i (1:ℂ)))).re
```

**theorem** `ChatgptAudit.Thermal024.modular_local_state_constant` (proof elided · prova elidida)

```lean
theorem modular_local_state_constant (P : SiteProfile) (N : ℕ) (t : ℝ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    modularLocalState P N t a=tState P N a := …
```

**theorem** `ChatgptAudit.Thermal024.modular_local_weights_constant` (proof elided · prova elidida)

```lean
theorem modular_local_weights_constant (P : SiteProfile) (N : ℕ) (t : ℝ) (i : chainIdx N) :
    modularLocalWeights P N t i=towerW P N i := …
```

**theorem** `ChatgptAudit.Thermal024.modular_local_weights_eq` (proof elided · prova elidida)

```lean
theorem modular_local_weights_eq (P : SiteProfile) (N : ℕ) (t : ℝ) :
    modularLocalWeights P N t=towerW P N := …
```

**def** `ChatgptAudit.Thermal024.canonicalModularStateCurve`

```lean
def canonicalModularStateCurve (P : SiteProfile) (N : ℕ) : DiagonalStateCurve (towerW P N) where
  weights := modularLocalWeights P N
  tangent := fun _ _ => 0
  at_zero := modular_local_weights_constant P N 0
  trace_one := by intro t; simp only [modular_local_weights_constant,towerW_sum]
  derivative_zero := by
    intro i
    simpa only [modular_local_weights_constant] using hasDerivAt_const (0:ℝ) (towerW P N i)
  derivative_past := by
    filter_upwards [] with t
    intro i
    simpa only [modular_local_weights_constant] using hasDerivAt_const t (towerW P N i)
  tangent_continuous := fun _ => continuousAt_const
```

**theorem** `ChatgptAudit.Thermal024.canonical_modular_entropy_constant` (proof elided · prova elidida)

```lean
theorem canonical_modular_entropy_constant (P : SiteProfile) (N : ℕ) (t : ℝ) :
    finiteEntropy ((canonicalModularStateCurve P N).weights t)=towerEntropy P N := …
```

**theorem** `ChatgptAudit.Thermal024.canonical_modular_increment_zero` (proof elided · prova elidida)

```lean
theorem canonical_modular_increment_zero (P : SiteProfile) (N : ℕ) (t : ℝ) :
    modularIncrement (towerW P N) ((canonicalModularStateCurve P N).weights t)=0 := …
```

**theorem** `ChatgptAudit.Thermal024.canonical_modular_relative_entropy_zero` (proof elided · prova elidida)

```lean
theorem canonical_modular_relative_entropy_zero (P : SiteProfile) (N : ℕ) (t : ℝ) :
    diagonalRelativeEntropy ((canonicalModularStateCurve P N).weights t) (towerW P N)=0 := …
```

**theorem** `ChatgptAudit.Thermal024.canonical_modular_generator_constant` (proof elided · prova elidida)

```lean
theorem canonical_modular_generator_constant (P : SiteProfile) (N : ℕ) (t : ℝ) :
    modularLocalState P N t (diagonalModularGenerator (towerW P N))=(towerEntropy P N : ℂ) := …
```

### `TGLExt.CentralizerContractBridge` · v320 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CentralizerContractBridge.lean)

**theorem** `ChatgptAudit.global_expectation_restricts_to_pinching` (proof elided · prova elidida)

```lean
theorem global_expectation_restricts_to_pinching (F : ExpectationInput P) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    F.E (towerPi P a) = towerPi P (specExpect (towerW P N) a) := …
```

**theorem** `ChatgptAudit.global_expectation_differs_from_floor` (proof elided · prova elidida)

```lean
theorem global_expectation_differs_from_floor (F : ExpectationInput P)
    (hp : P.w 0 ≠ 1/2) (N : ℕ) :
    ¬ (∀ x ∈ theFactorObject P, F.E x = towerExpectation P N x) := …
```

**theorem** `ChatgptAudit.shifted_range_invariant` (proof elided · prova elidida)

```lean
theorem shifted_range_invariant
    (theta : (TowerHilbert P →L[ℂ] TowerHilbert P) →
      (TowerHilbert P →L[ℂ] TowerHilbert P))
    (himage : theta '' (theFactorObject P : Set (TowerHilbert P →L[ℂ] TowerHilbert P)) =
      (chainTailClosure P 1 : Set (TowerHilbert P →L[ℂ] TowerHilbert P))) (t : ℝ) :
    modularConjugation P t ''
      (theta '' (theFactorObject P : Set (TowerHilbert P →L[ℂ] TowerHilbert P))) =
      theta '' (theFactorObject P : Set (TowerHilbert P →L[ℂ] TowerHilbert P)) := …
```

### `TGLExt.CentralizerLocal` · v320 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CentralizerLocal.lean)

**theorem** `ChatgptAudit.state_local_left` (proof elided · prova elidida)

```lean
theorem state_local_left (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) (hx : x ∈ theFactorObject P) :
    omegaState P (towerPi P a * x) = tState P N (a * expectationMatrix P N x) := …
```

**theorem** `ChatgptAudit.state_local_right` (proof elided · prova elidida)

```lean
theorem state_local_right (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) (hx : x ∈ theFactorObject P) :
    omegaState P (x * towerPi P a) = tState P N (expectationMatrix P N x * a) := …
```

**theorem** `ChatgptAudit.density_commuting_local_is_global_centralizer` (proof elided · prova elidida)

```lean
theorem density_commuting_local_is_global_centralizer (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (ha : Commute (rhoD (towerW P N)) a) : towerPi P a ∈ omegaCentralizer P := …
```

**theorem** `ChatgptAudit.pinching_into_global_centralizer` (proof elided · prova elidida)

```lean
theorem pinching_into_global_centralizer (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerPi P (specExpect (towerW P N) a) ∈ omegaCentralizer P := …
```

**theorem** `ChatgptAudit.state_mul_single` (proof elided · prova elidida)

```lean
theorem state_mul_single (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) (i j : chainIdx N) :
    tState P N (a * Matrix.single j i 1) = (towerW P N i : ℂ) * a i j := …
```

**theorem** `ChatgptAudit.state_single_mul` (proof elided · prova elidida)

```lean
theorem state_single_mul (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) (i j : chainIdx N) :
    tState P N (Matrix.single j i 1 * a) = (towerW P N j : ℂ) * a i j := …
```

**theorem** `ChatgptAudit.centralizer_local_blocks` (proof elided · prova elidida)

```lean
theorem centralizer_local_blocks (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (ha : towerPi P a ∈ omegaCentralizer P) (i j : chainIdx N)
    (hd : towerW P N i ≠ towerW P N j) : a i j = 0 := …
```

**theorem** `ChatgptAudit.pinching_fixes_global_local` (proof elided · prova elidida)

```lean
theorem pinching_fixes_global_local (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (ha : towerPi P a ∈ omegaCentralizer P) : specExpect (towerW P N) a = a := …
```

**theorem** `ChatgptAudit.expectation_of_centralizer_is_centralizer` (proof elided · prova elidida)

```lean
theorem expectation_of_centralizer_is_centralizer (N : ℕ)
    (x : TowerHilbert P →L[ℂ] TowerHilbert P) (hx : x ∈ omegaCentralizer P) :
    towerExpectation P N x ∈ omegaCentralizer P := …
```

**theorem** `ChatgptAudit.pinching_state_ortho` (proof elided · prova elidida)

```lean
theorem pinching_state_ortho (N : ℕ) (a b : Matrix (chainIdx N) (chainIdx N) ℂ)
    (hb : towerPi P b ∈ omegaCentralizer P) :
    tState P N (bᴴ * (a-specExpect (towerW P N) a)) = 0 := …
```

### `TGLExt.ChainFaithful` · v320 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ChainFaithful.lean)

**theorem** `ChatgptAudit.lastSiteMatrix_injective` (proof elided · prova elidida)

```lean
theorem lastSiteMatrix_injective (n : ℕ) : Function.Injective (lastSiteMatrix n) := …
```

**theorem** `ChatgptAudit.siteOperator_injective` (proof elided · prova elidida)

```lean
theorem siteOperator_injective (n : ℕ) : Function.Injective (siteOperator P n) := …
```

**theorem** `ChatgptAudit.site_noncommutation` (proof elided · prova elidida)

```lean
theorem site_noncommutation (n : ℕ) :
    siteOperator P n (Matrix.single 0 0 1) * siteOperator P n (Matrix.single 0 1 1) ≠
    siteOperator P n (Matrix.single 0 1 1) * siteOperator P n (Matrix.single 0 0 1) := …
```

**theorem** `ChatgptAudit.site_offdiagonal_not_local` (proof elided · prova elidida)

```lean
theorem site_offdiagonal_not_local {J : Set ℕ} {n : ℕ} (hn : n ∉ J) :
    siteOperator P n (Matrix.single 0 1 1) ∉ chainLocalAlgebra P J := …
```

**theorem** `ChatgptAudit.chain_order_faithful` (proof elided · prova elidida)

```lean
theorem chain_order_faithful {I J : Set ℕ} :
    chainLocalAlgebra P I ≤ chainLocalAlgebra P J ↔ I ⊆ J := …
```

**theorem** `ChatgptAudit.chain_localization_injective` (proof elided · prova elidida)

```lean
theorem chain_localization_injective : Function.Injective (chainLocalAlgebra P) := …
```

### `TGLExt.ChainLocality` · v320 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ChainLocality.lean)

**theorem** `ChatgptAudit.chain_local_mem_factor` (proof elided · prova elidida)

```lean
theorem chain_local_mem_factor {I : Set ℕ} {x : TowerHilbert P →L[ℂ] TowerHilbert P}
    (hx : x ∈ chainLocalAlgebra P I) : x ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.chain_generators_commute` (proof elided · prova elidida)

```lean
theorem chain_generators_commute {I J : Set ℕ} (h : Disjoint I J)
    {x y : TowerHilbert P →L[ℂ] TowerHilbert P}
    (hx : x ∈ chainGenerators P I) (hy : y ∈ chainGenerators P J) : x*y=y*x := …
```

**theorem** `ChatgptAudit.chain_locality` (proof elided · prova elidida)

```lean
theorem chain_locality {I J : Set ℕ} (h : Disjoint I J)
    {x y : TowerHilbert P →L[ℂ] TowerHilbert P}
    (hx : x ∈ chainLocalAlgebra P I) (hy : y ∈ chainLocalAlgebra P J) : x*y=y*x := …
```

**theorem** `ChatgptAudit.chain_empty` (proof elided · prova elidida)

```lean
theorem chain_empty : chainLocalAlgebra P ∅ = ⊥ := …
```

### `TGLExt.ChainPrefix` · v320 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ChainPrefix.lean)

**def** `ChatgptAudit.towerPiLinear`

```lean
def towerPiLinear (P : SiteProfile) (N : ℕ) :
    Matrix (chainIdx N) (chainIdx N) ℂ →ₗ[ℂ] (TowerHilbert P →L[ℂ] TowerHilbert P) where
  toFun := towerPi P
  map_add' := towerPi_add
  map_smul' := towerPi_smul
```

**theorem** `ChatgptAudit.towerPi_sum` (proof elided · prova elidida)

```lean
theorem towerPi_sum {ι : Type*} (I : Finset ι) {N : ℕ}
    (a : ι → Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerPi P (∑ i ∈ I, a i) = ∑ i ∈ I, towerPi P (a i) := …
```

**def** `ChatgptAudit.levelOperatorAlgebra`

```lean
def levelOperatorAlgebra (P : SiteProfile) (N : ℕ) :
    StarSubalgebra ℂ (TowerHilbert P →L[ℂ] TowerHilbert P) where
  carrier := Set.range (fun a : Matrix (chainIdx N) (chainIdx N) ℂ => towerPi P a)
  zero_mem' := ⟨0,(towerPiLinear P N).map_zero⟩
  one_mem' := ⟨1,towerPi_one N⟩
  add_mem' := by rintro x y ⟨a,rfl⟩ ⟨b,rfl⟩; exact ⟨a+b,towerPi_add a b⟩
  mul_mem' := by rintro x y ⟨a,rfl⟩ ⟨b,rfl⟩; exact ⟨a*b,towerPi_mul N a b⟩
  algebraMap_mem' := by
    intro c
    refine ⟨c • 1, ?_⟩
    change towerPi P (c • (1 : Matrix (chainIdx N) (chainIdx N) ℂ)) = _
    rw [towerPi_smul, towerPi_one, Algebra.algebraMap_eq_smul_one]
  star_mem' := by
    rintro x ⟨a,rfl⟩
    exact ⟨aᴴ, by change towerPi P aᴴ = star (towerPi P a); rw [towerPi_star, ContinuousLinearMap.star_eq_adjoint]⟩
```

**theorem** `ChatgptAudit.matrix_slice_expansion` (proof elided · prova elidida)

```lean
theorem matrix_slice_expansion (N : ℕ)
    (x : Matrix (chainIdx (N+1)) (chainIdx (N+1)) ℂ) :
    x = ∑ s : Fin 2, ∑ t : Fin 2, cSlice s t x ⊗ₖ Matrix.single s t (1 : ℂ) := …
```

**theorem** `ChatgptAudit.towerPi_mem_chain_prefix` (proof elided · prova elidida)

```lean
theorem towerPi_mem_chain_prefix (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerPi P a ∈ chainLocalAlgebra P (Set.Iic N) := …
```

**theorem** `ChatgptAudit.chain_prefix_eq_level` (proof elided · prova elidida)

```lean
theorem chain_prefix_eq_level (N : ℕ) :
    chainLocalAlgebra P (Set.Iic N) = levelOperatorAlgebra P N := …
```

**theorem** `ChatgptAudit.prefix_expectation_into` (proof elided · prova elidida)

```lean
theorem prefix_expectation_into (N : ℕ) (x : TowerHilbert P →L[ℂ] TowerHilbert P) :
    towerExpectation P N x ∈ chainLocalAlgebra P (Set.Iic N) := …
```

### `TGLExt.ChainSiteFlow` · v320 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ChainSiteFlow.lean)

**def** `ChatgptAudit.shiftedProfile`

```lean
def shiftedProfile (P : SiteProfile) : SiteProfile where
  w := fun n => P.w (n+1)
  pos := fun n => P.pos (n+1)
  lt_one := fun n => P.lt_one (n+1)
```

**def** `ChatgptAudit.siteFlow`

```lean
def siteFlow (P : SiteProfile) (t : ℝ) (n : ℕ)
    (a : Matrix (Fin 2) (Fin 2) ℂ) : Matrix (Fin 2) (Fin 2) ℂ :=
  fun i j => modularPhase t (Real.log (siteW (P.w n) i) - Real.log (siteW (P.w n) j)) * a i j
```

**theorem** `ChatgptAudit.flow_lastSite` (proof elided · prova elidida)

```lean
theorem flow_lastSite (t : ℝ) (n : ℕ) (a : Matrix (Fin 2) (Fin 2) ℂ) :
    flowLevel P t n (lastSiteMatrix n a) = lastSiteMatrix n (siteFlow P t n a) := …
```

**theorem** `ChatgptAudit.modularConjugation_site` (proof elided · prova elidida)

```lean
theorem modularConjugation_site (t : ℝ) (n : ℕ) (a : Matrix (Fin 2) (Fin 2) ℂ) :
    modularConjugation P t (siteOperator P n a) = siteOperator P n (siteFlow P t n a) := …
```

**theorem** `ChatgptAudit.shifted_site_flow` (proof elided · prova elidida)

```lean
theorem shifted_site_flow (t : ℝ) (n : ℕ) (a : Matrix (Fin 2) (Fin 2) ℂ) :
    siteFlow (shiftedProfile P) t n a = siteFlow P t (n+1) a := …
```

**theorem** `ChatgptAudit.shifted_generator_intertwining` (proof elided · prova elidida)

```lean
theorem shifted_generator_intertwining (t : ℝ) (n : ℕ) (a : Matrix (Fin 2) (Fin 2) ℂ) :
    modularConjugation P t (siteOperator P (n+1) a) =
      siteOperator P (n+1) (siteFlow (shiftedProfile P) t n a) := …
```

**theorem** `ChatgptAudit.uniform_generator_intertwining` (proof elided · prova elidida)

```lean
theorem uniform_generator_intertwining (hp : ∀ n, P.w (n+1) = P.w n)
    (t : ℝ) (n : ℕ) (a : Matrix (Fin 2) (Fin 2) ℂ) :
    modularConjugation P t (siteOperator P (n+1) a) =
      siteOperator P (n+1) (siteFlow P t n a) := …
```

### `TGLExt.ChainSiteOperators` · v320 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ChainSiteOperators.lean)

**def** `ChatgptAudit.lastSiteMatrix`

```lean
def lastSiteMatrix : (n : ℕ) → Matrix (Fin 2) (Fin 2) ℂ → Matrix (chainIdx n) (chainIdx n) ℂ
  | 0,a => a
  | n+1,a => (1 : Matrix (chainIdx n) (chainIdx n) ℂ) ⊗ₖ a
```

**def** `ChatgptAudit.siteOperator`

```lean
def siteOperator (P : SiteProfile) (n : ℕ) (a : Matrix (Fin 2) (Fin 2) ℂ) :=
  towerPi P (lastSiteMatrix n a)
```

**theorem** `ChatgptAudit.siteOperator_mem_factor` (proof elided · prova elidida)

```lean
theorem siteOperator_mem_factor (n : ℕ) (a : Matrix (Fin 2) (Fin 2) ℂ) :
    siteOperator P n a ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.lastSiteMatrix_star` (proof elided · prova elidida)

```lean
theorem lastSiteMatrix_star (n : ℕ) (a : Matrix (Fin 2) (Fin 2) ℂ) :
    lastSiteMatrix n aᴴ = (lastSiteMatrix n a)ᴴ := …
```

**theorem** `ChatgptAudit.siteOperator_star` (proof elided · prova elidida)

```lean
theorem siteOperator_star (n : ℕ) (a : Matrix (Fin 2) (Fin 2) ℂ) :
    siteOperator P n aᴴ = star (siteOperator P n a) := …
```

**theorem** `ChatgptAudit.towerPi_step` (proof elided · prova elidida)

```lean
theorem towerPi_step {n : ℕ} (a : Matrix (chainIdx n) (chainIdx n) ℂ) :
    towerPi P (towerStep a) = towerPi P a := …
```

**theorem** `ChatgptAudit.step_commutes_last` (proof elided · prova elidida)

```lean
theorem step_commutes_last {n : ℕ} (b : Matrix (chainIdx n) (chainIdx n) ℂ)
    (a : Matrix (Fin 2) (Fin 2) ℂ) :
    towerStep b * lastSiteMatrix (n+1) a = lastSiteMatrix (n+1) a * towerStep b := …
```

**theorem** `ChatgptAudit.siteOperators_commute_lt` (proof elided · prova elidida)

```lean
theorem siteOperators_commute_lt {n m : ℕ} (h : n < m)
    (a b : Matrix (Fin 2) (Fin 2) ℂ) :
    siteOperator P n a * siteOperator P m b = siteOperator P m b * siteOperator P n a := …
```

**theorem** `ChatgptAudit.siteOperators_commute` (proof elided · prova elidida)

```lean
theorem siteOperators_commute {n m : ℕ} (h : n ≠ m)
    (a b : Matrix (Fin 2) (Fin 2) ℂ) :
    siteOperator P n a * siteOperator P m b = siteOperator P m b * siteOperator P n a := …
```

**def** `ChatgptAudit.chainGenerators`

```lean
def chainGenerators (P : SiteProfile) (I : Set ℕ) : Set (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  {x | ∃ n ∈ I, ∃ a : Matrix (Fin 2) (Fin 2) ℂ, x = siteOperator P n a}
```

**def** `ChatgptAudit.chainLocalAlgebra`

```lean
def chainLocalAlgebra (P : SiteProfile) (I : Set ℕ) :
    StarSubalgebra ℂ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  StarAlgebra.adjoin ℂ (chainGenerators P I)
```

**theorem** `ChatgptAudit.chain_isotony` (proof elided · prova elidida)

```lean
theorem chain_isotony {I J : Set ℕ} (h : I ⊆ J) : chainLocalAlgebra P I ≤ chainLocalAlgebra P J := …
```

**theorem** `ChatgptAudit.chain_generators_star` (proof elided · prova elidida)

```lean
theorem chain_generators_star {I : Set ℕ} {x : TowerHilbert P →L[ℂ] TowerHilbert P}
    (hx : x ∈ chainGenerators P I) : star x ∈ chainGenerators P I := …
```

### `TGLExt.ChainTail` · v320 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ChainTail.lean)

**def** `ChatgptAudit.chainTailClosure`

```lean
def chainTailClosure (P : SiteProfile) (N : ℕ) :
    StarSubalgebra ℂ (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  StarSubalgebra.centralizer ℂ
    ((StarSubalgebra.centralizer ℂ (chainLocalAlgebra P (Set.Ici N) : Set (TowerHilbert P →L[ℂ] TowerHilbert P)) :
      StarSubalgebra ℂ (TowerHilbert P →L[ℂ] TowerHilbert P)) : Set (TowerHilbert P →L[ℂ] TowerHilbert P))
```

**theorem** `ChatgptAudit.prefix_mem_tail_commutant` (proof elided · prova elidida)

```lean
theorem prefix_mem_tail_commutant (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerPi P a ∈ StarSubalgebra.centralizer ℂ (chainLocalAlgebra P (Set.Ici (N+1)) : Set _) := …
```

**theorem** `ChatgptAudit.chain_tail_intersection_scalar` (proof elided · prova elidida)

```lean
theorem chain_tail_intersection_scalar (x : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hx : x ∈ theFactorObject P) (ht : ∀ N, x ∈ chainTailClosure P N) :
    x = omegaState P x • (1 : TowerHilbert P →L[ℂ] TowerHilbert P) := …
```

**theorem** `ChatgptAudit.chain_tail_intersection_iff` (proof elided · prova elidida)

```lean
theorem chain_tail_intersection_iff (x : TowerHilbert P →L[ℂ] TowerHilbert P) :
    (x ∈ theFactorObject P ∧ ∀ N, x ∈ chainTailClosure P N) ↔
    ∃ c : ℂ, x = c • (1 : TowerHilbert P →L[ℂ] TowerHilbert P) := …
```

### `TGLExt.ChainTailClosure` · v320 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ChainTailClosure.lean)

**theorem** `ChatgptAudit.chain_tail_mem_factor` (proof elided · prova elidida)

```lean
theorem chain_tail_mem_factor (N : ℕ) {x : TowerHilbert P →L[ℂ] TowerHilbert P}
    (hx : x ∈ chainTailClosure P N) : x ∈ theFactorObject P := …
```

**theorem** `ChatgptAudit.chain_tail_antitone` (proof elided · prova elidida)

```lean
theorem chain_tail_antitone : Antitone (chainTailClosure P) := …
```

**theorem** `ChatgptAudit.chain_tail_exact` (proof elided · prova elidida)

```lean
theorem chain_tail_exact (x : TowerHilbert P →L[ℂ] TowerHilbert P) :
    (∀ N, x ∈ chainTailClosure P N) ↔
    ∃ c : ℂ, x = c • (1 : TowerHilbert P →L[ℂ] TowerHilbert P) := …
```

### `TGLExt.ChainVolume` · v320 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ChainVolume.lean)

**def** `ChatgptAudit.siteMark`

```lean
def siteMark (P : SiteProfile) (n : ℕ) : TowerHilbert P →L[ℂ] TowerHilbert P :=
  siteOperator P n (Matrix.single (0 : Fin 2) 0 (1 : ℂ))
```

**theorem** `ChatgptAudit.siteMark_state` (proof elided · prova elidida)

```lean
theorem siteMark_state (n : ℕ) : omegaState P (siteMark P n) = (P.w n : ℂ) := …
```

**def** `ChatgptAudit.chainVolumeObject`

```lean
def chainVolumeObject (P : SiteProfile) (I : Finset ℕ) : TowerHilbert P →L[ℂ] TowerHilbert P :=
  ∑ n ∈ I, siteMark P n
```

**theorem** `ChatgptAudit.chainVolume_local` (proof elided · prova elidida)

```lean
theorem chainVolume_local (I : Finset ℕ) : chainVolumeObject P I ∈ chainLocalAlgebra P (I : Set ℕ) := …
```

**theorem** `ChatgptAudit.chainVolume_additive` (proof elided · prova elidida)

```lean
theorem chainVolume_additive (I J : Finset ℕ) (h : Disjoint I J) :
    chainVolumeObject P (I ∪ J) = chainVolumeObject P I + chainVolumeObject P J := …
```

**theorem** `ChatgptAudit.omega_sum` (proof elided · prova elidida)

```lean
theorem omega_sum {ι : Type*} (I : Finset ι) (x : ι → TowerHilbert P →L[ℂ] TowerHilbert P) :
    omegaState P (∑ i ∈ I, x i) = ∑ i ∈ I, omegaState P (x i) := …
```

**theorem** `ChatgptAudit.chainVolume_state` (proof elided · prova elidida)

```lean
theorem chainVolume_state (I : Finset ℕ) :
    omegaState P (chainVolumeObject P I) = ((∑ n ∈ I, P.w n : ℝ) : ℂ) := …
```

**theorem** `ChatgptAudit.chainVolume_uniform` (proof elided · prova elidida)

```lean
theorem chainVolume_uniform (p : ℝ) (hp : ∀ n, P.w n = p) (I : Finset ℕ) :
    omegaState P (chainVolumeObject P I) = (p * I.card : ℝ) := …
```

**theorem** `ChatgptAudit.constant_calibration_forces_uniform` (proof elided · prova elidida)

```lean
theorem constant_calibration_forces_uniform (p : ℝ)
    (h : ∀ I : Finset ℕ, omegaState P (chainVolumeObject P I) = (p * I.card : ℝ)) :
    ∀ n, P.w n = p := …
```

**theorem** `ChatgptAudit.no_bounded_positive_count_calibration` (proof elided · prova elidida)

```lean
theorem no_bounded_positive_count_calibration (C : ℝ) (hC : 0 < C) :
    ¬ (∀ n : ℕ, C * n ≤ 1) := …
```

### `TGLExt.ChainVolumePositive` · v320 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ChainVolumePositive.lean)

**theorem** `ChatgptAudit.lastSiteMatrix_mul` (proof elided · prova elidida)

```lean
theorem lastSiteMatrix_mul (n : ℕ) (a b : Matrix (Fin 2) (Fin 2) ℂ) :
    lastSiteMatrix n (a*b) = lastSiteMatrix n a * lastSiteMatrix n b := …
```

**theorem** `ChatgptAudit.siteOperator_mul` (proof elided · prova elidida)

```lean
theorem siteOperator_mul (n : ℕ) (a b : Matrix (Fin 2) (Fin 2) ℂ) :
    siteOperator P n (a*b) = siteOperator P n a * siteOperator P n b := …
```

**theorem** `ChatgptAudit.siteMark_star` (proof elided · prova elidida)

```lean
theorem siteMark_star (n : ℕ) : star (siteMark P n) = siteMark P n := …
```

**theorem** `ChatgptAudit.siteMark_square` (proof elided · prova elidida)

```lean
theorem siteMark_square (n : ℕ) : siteMark P n * siteMark P n = siteMark P n := …
```

**theorem** `ChatgptAudit.siteMark_nonnegative` (proof elided · prova elidida)

```lean
theorem siteMark_nonnegative (n : ℕ) : 0 ≤ siteMark P n := …
```

**theorem** `ChatgptAudit.chainVolume_nonnegative` (proof elided · prova elidida)

```lean
theorem chainVolume_nonnegative (I : Finset ℕ) : 0 ≤ chainVolumeObject P I := …
```

**def** `ChatgptAudit.normalizedVolumeObject`

```lean
def normalizedVolumeObject (P : SiteProfile) (I : Finset ℕ) : TowerHilbert P →L[ℂ] TowerHilbert P :=
  ∑ n ∈ I, ((P.w n : ℂ)⁻¹) • siteMark P n
```

**theorem** `ChatgptAudit.normalizedVolume_state` (proof elided · prova elidida)

```lean
theorem normalizedVolume_state (I : Finset ℕ) :
    omegaState P (normalizedVolumeObject P I) = (I.card : ℂ) := …
```

### `TGLExt.ClosedModulatorCandidate` · v320 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ClosedModulatorCandidate.lean)

**def** `ChatgptAudit.closedTomitaPMap`

> S como operador parcialmente definido semilinear da mathlib.

```lean
def closedTomitaPMap (P : SiteProfile) :
    TowerHilbert P →ₛₗ.[starRingEnd ℂ] TowerHilbert P where
  domain := closedTomitaDomain P
  toFun := closedTomita P
```

**def** `ChatgptAudit.closedModulatorCandidate`

> Candidato J S. Ainda não se afirma positividade ou auto-adjunticidade.

```lean
def closedModulatorCandidate (P : SiteProfile) :
    TowerHilbert P →ₗ.[ℂ] TowerHilbert P :=
  (towerJequiv P).toLinearEquiv.toLinearMap.compPMap (closedTomitaPMap P)
```

**theorem** `ChatgptAudit.modulatorCandidate_apply` (proof elided · prova elidida)

```lean
theorem modulatorCandidate_apply (x : closedTomitaDomain P) :
    closedModulatorCandidate P x = towerJ P (closedTomita P x) := …
```

**theorem** `ChatgptAudit.modulatorCandidate_domain` (proof elided · prova elidida)

```lean
theorem modulatorCandidate_domain :
    (closedModulatorCandidate P).domain = closedTomitaDomain P := …
```

**theorem** `ChatgptAudit.modulatorCandidate_graph_iff` (proof elided · prova elidida)

```lean
theorem modulatorCandidate_graph_iff (p : TowerHilbert P × TowerHilbert P) :
    p ∈ (closedModulatorCandidate P).graph ↔
      (p.1, towerJ P p.2) ∈ closure (tomitaGraph P) := …
```

**theorem** `ChatgptAudit.modulatorCandidate_is_closed` (proof elided · prova elidida)

```lean
theorem modulatorCandidate_is_closed : (closedModulatorCandidate P).IsClosed := …
```

**theorem** `ChatgptAudit.modulatorCandidate_domain_dense` (proof elided · prova elidida)

```lean
theorem modulatorCandidate_domain_dense :
    Dense ((closedModulatorCandidate P).domain : Set (TowerHilbert P)) := …
```

**theorem** `ChatgptAudit.candidate_factorization` (proof elided · prova elidida)

> Identidade algébrica com os objetos exatos: S = J (J S).

```lean
theorem candidate_factorization (x : closedTomitaDomain P) :
    towerJ P (closedModulatorCandidate P x) = closedTomita P x := …
```

**theorem** `ChatgptAudit.local_vector_mem_domain` (proof elided · prova elidida)

```lean
theorem local_vector_mem_domain {N : ℕ}
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    ((tof P N a : TowerPre P) : TowerHilbert P) ∈ closedTomitaDomain P := …
```

**theorem** `ChatgptAudit.closedTomita_local` (proof elided · prova elidida)

```lean
theorem closedTomita_local {N : ℕ}
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    closedTomita P ⟨((tof P N a : TowerPre P) : TowerHilbert P),
      local_vector_mem_domain a⟩ =
      ((tof P N (Matrix.conjTranspose a) : TowerPre P) : TowerHilbert P) := …
```

**theorem** `ChatgptAudit.modulatorCandidate_local` (proof elided · prova elidida)

> O candidato reproduz exatamente o modulador de meia potência no andar.

```lean
theorem modulatorCandidate_local {N : ℕ}
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    closedModulatorCandidate P ⟨((tof P N a : TowerPre P) : TowerHilbert P),
      local_vector_mem_domain a⟩ =
      ((tof P N (towerDeltaHalfLevel P N a) : TowerPre P) : TowerHilbert P) := …
```

### `TGLExt.ClosedTomitaOperator` · v320 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ClosedTomitaOperator.lean)

**theorem** `ChatgptAudit.tomita_graph_zero` (proof elided · prova elidida)

```lean
theorem tomita_graph_zero : (0, 0) ∈ tomitaGraph P := …
```

**theorem** `ChatgptAudit.tomita_graph_add` (proof elided · prova elidida)

```lean
theorem tomita_graph_add {p q : TowerHilbert P × TowerHilbert P}
    (hp : p ∈ tomitaGraph P) (hq : q ∈ tomitaGraph P) :
    p + q ∈ tomitaGraph P := …
```

**theorem** `ChatgptAudit.tomita_graph_conj_smul` (proof elided · prova elidida)

```lean
theorem tomita_graph_conj_smul (c : ℂ)
    {p : TowerHilbert P × TowerHilbert P} (hp : p ∈ tomitaGraph P) :
    (c • p.1, (starRingEnd ℂ c) • p.2) ∈ tomitaGraph P := …
```

**theorem** `ChatgptAudit.tomita_graph_swap` (proof elided · prova elidida)

```lean
theorem tomita_graph_swap {p : TowerHilbert P × TowerHilbert P}
    (hp : p ∈ tomitaGraph P) : p.swap ∈ tomitaGraph P := …
```

**theorem** `ChatgptAudit.closed_graph_add` (proof elided · prova elidida)

```lean
theorem closed_graph_add {p q : TowerHilbert P × TowerHilbert P}
    (hp : p ∈ closure (tomitaGraph P)) (hq : q ∈ closure (tomitaGraph P)) :
    p + q ∈ closure (tomitaGraph P) := …
```

**theorem** `ChatgptAudit.closed_graph_conj_smul` (proof elided · prova elidida)

```lean
theorem closed_graph_conj_smul (c : ℂ)
    {p : TowerHilbert P × TowerHilbert P}
    (hp : p ∈ closure (tomitaGraph P)) :
    (c • p.1, (starRingEnd ℂ c) • p.2) ∈ closure (tomitaGraph P) := …
```

**theorem** `ChatgptAudit.closed_graph_swap` (proof elided · prova elidida)

```lean
theorem closed_graph_swap {p : TowerHilbert P × TowerHilbert P}
    (hp : p ∈ closure (tomitaGraph P)) : p.swap ∈ closure (tomitaGraph P) := …
```

**def** `ChatgptAudit.closedTomitaDomain`

> Domínio efetivo do fecho, como subespaço complexo, não todo H por decreto.

```lean
def closedTomitaDomain (P : SiteProfile) : Submodule ℂ (TowerHilbert P) where
  carrier := {x | ∃ y, (x, y) ∈ closure (tomitaGraph P)}
  zero_mem' := ⟨0, subset_closure tomita_graph_zero⟩
  add_mem' := by
    rintro x z ⟨y, hy⟩ ⟨w, hw⟩
    exact ⟨y + w, closed_graph_add hy hw⟩
  smul_mem' := by
    rintro c x ⟨y, hy⟩
    exact ⟨(starRingEnd ℂ c) • y, closed_graph_conj_smul c hy⟩
```

**def** `ChatgptAudit.closedTomitaValue`

```lean
def closedTomitaValue (x : closedTomitaDomain P) : TowerHilbert P :=
  Classical.choose x.property
```

**theorem** `ChatgptAudit.closedTomitaValue_graph` (proof elided · prova elidida)

```lean
theorem closedTomitaValue_graph (x : closedTomitaDomain P) :
    ((x : TowerHilbert P), closedTomitaValue x) ∈ closure (tomitaGraph P) := …
```

**def** `ChatgptAudit.closedTomita`

> Operador fechado antilinear, com domínio próprio e escolha unívoca.

```lean
def closedTomita (P : SiteProfile) :
    closedTomitaDomain P →ₛₗ[starRingEnd ℂ] TowerHilbert P where
  toFun := closedTomitaValue
  map_add' x z := by
    apply tomita_graph_closure_single_valued
      ((x + z : closedTomitaDomain P) : TowerHilbert P)
    · exact closedTomitaValue_graph (x + z)
    · exact closed_graph_add (closedTomitaValue_graph x) (closedTomitaValue_graph z)
  map_smul' c x := by
    apply tomita_graph_closure_single_valued
      ((c • x : closedTomitaDomain P) : TowerHilbert P)
    · exact closedTomitaValue_graph (c • x)
    · exact closed_graph_conj_smul c (closedTomitaValue_graph x)
```

**theorem** `ChatgptAudit.closedTomita_graph` (proof elided · prova elidida)

```lean
theorem closedTomita_graph (x : closedTomitaDomain P) :
    ((x : TowerHilbert P), closedTomita P x) ∈ closure (tomitaGraph P) := …
```

**theorem** `ChatgptAudit.closedTomita_graph_eq` (proof elided · prova elidida)

```lean
theorem closedTomita_graph_eq :
    Set.range (fun x : closedTomitaDomain P => ((x : TowerHilbert P), closedTomita P x))
      = closure (tomitaGraph P) := …
```

**theorem** `ChatgptAudit.closedTomita_is_closed` (proof elided · prova elidida)

```lean
theorem closedTomita_is_closed :
    IsClosed (Set.range (fun x : closedTomitaDomain P =>
      ((x : TowerHilbert P), closedTomita P x))) := …
```

**theorem** `ChatgptAudit.closedTomita_domain_dense` (proof elided · prova elidida)

```lean
theorem closedTomita_domain_dense : Dense (closedTomitaDomain P : Set (TowerHilbert P)) := …
```

**theorem** `ChatgptAudit.closedTomita_maps_domain` (proof elided · prova elidida)

```lean
theorem closedTomita_maps_domain (x : closedTomitaDomain P) :
    closedTomita P x ∈ closedTomitaDomain P := …
```

**theorem** `ChatgptAudit.closedTomita_involutive` (proof elided · prova elidida)

```lean
theorem closedTomita_involutive (x : closedTomitaDomain P) :
    closedTomita P ⟨closedTomita P x, closedTomita_maps_domain x⟩ = x := …
```

**theorem** `ChatgptAudit.factor_vector_mem_closedTomitaDomain` (proof elided · prova elidida)

```lean
theorem factor_vector_mem_closedTomitaDomain
    {A : TowerHilbert P →L[ℂ] TowerHilbert P} (hA : A ∈ theFactorObject P) :
    A (hOmega P) ∈ closedTomitaDomain P := …
```

**theorem** `ChatgptAudit.closedTomita_extends_adjoint` (proof elided · prova elidida)

```lean
theorem closedTomita_extends_adjoint
    {A : TowerHilbert P →L[ℂ] TowerHilbert P} (hA : A ∈ theFactorObject P) :
    closedTomita P ⟨A (hOmega P), factor_vector_mem_closedTomitaDomain hA⟩ =
      (star A) (hOmega P) := …
```

### `TGLExt.CoherentEinsteinBridge` · v320 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CoherentEinsteinBridge.lean)

**def** `ChatgptAudit.Coherent023.frameCovectorStress`

```lean
def frameCovectorStress (A B : TensorField4) (w : CovectorField4) (coupling : ℝ) : TensorField4 :=
  covectorStressField (frameMetricField A) (inverseFrameMetricField B) w coupling
```

**theorem** `ChatgptAudit.Coherent023.frame_covector_stress_smooth` (proof elided · prova elidida)

```lean
theorem frame_covector_stress_smooth (U : Set Coordinate4) (A B : TensorField4)
    (w : CovectorField4) (coupling : ℝ)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B) (hw : SmoothVectorOn U w) :
    SmoothMatrixOn U (frameCovectorStress A B w coupling) := …
```

**theorem** `ChatgptAudit.Coherent023.frame_covector_stress_conserved` (proof elided · prova elidida)

```lean
theorem frame_covector_stress_conserved (U : Set Coordinate4) (hU : IsOpen U)
    (A B : TensorField4) (w : CovectorField4) (coupling : ℝ)
    (hAB : ∀ x∈U, A x*B x=1) (hBA : ∀ x∈U, B x*A x=1)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B) (hw : SmoothVectorOn U w)
    (hclosed : ClosedCovectorOn U w)
    (hwave : CovectorWaveOn U (inverseFrameMetricField B) (frameLeviCivita A B) w) :
    ∀ x∈U, ∀ j, tensorFieldDivergence (inverseFrameMetricField B) (frameLeviCivita A B)
      (frameCovectorStress A B w coupling) x j=0 := …
```

**theorem** `ChatgptAudit.Coherent023.coherent_heat_matching_determines_null` (proof elided · prova elidida)

```lean
theorem coherent_heat_matching_determines_null
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x direction : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x direction) (T : TensorField4) (w : CovectorField4)
    (a b u v rate : ℝ) (hs : u^2+v^2=1) (hu : 0<u) (hv : 0<v) (hrate : rate≠0)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ i j, DifferentiableOn ℝ (fun y => T y i j) U)
    (hheat : Tendsto (fun t => microscopicHeatError (coherentStateCurve a b u v hs w x direction)
      rate (constructedHeat P T rate hU hg hT) t/t^2) (𝓝[<] 0) (𝓝 0)) :
    tensorQuad (T x) direction=coherentCoupling a b u v*(covectorRead (w x) direction)^2 := …
```

**theorem** `ChatgptAudit.Coherent023.frame_covector_source_unique` (proof elided · prova elidida)

```lean
theorem frame_covector_source_unique (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (A B T : TensorField4) (w : CovectorField4) (coupling : ℝ)
    (hAB : ∀ x∈U, A x*B x=1) (hBA : ∀ x∈U, B x*A x=1)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B) (hw : SmoothVectorOn U w)
    (hT : ∀ i j, DifferentiableOn ℝ (fun y => T y i j) U) (hsT : ∀ x∈U, (T x)ᵀ=T x)
    (hclosed : ClosedCovectorOn U w)
    (hwave : CovectorWaveOn U (inverseFrameMetricField B) (frameLeviCivita A B) w)
    (hdT : ∀ x∈U, ∀ j, tensorFieldDivergence (inverseFrameMetricField B) (frameLeviCivita A B) T x j=0)
    (hn : ∀ x∈U, ∀ d, tensorQuad (frameMetricField A x) d=0 →
      tensorQuad (T x) d=coupling*(covectorRead (w x) d)^2) :
    ∃ c : ℝ, ∀ x∈U, T x+c • frameMetricField A x=frameCovectorStress A B w coupling x := …
```

**theorem** `ChatgptAudit.Coherent023.einstein_from_coherent_area_matching` (proof elided · prova elidida)

```lean
theorem einstein_from_coherent_area_matching
    (U : Set Coordinate4) (hU : IsOpen U) (hconn : IsPreconnected U)
    (A B : TensorField4) (w : CovectorField4) (a b u v rate eta : ℝ)
    (haxis : a^2+b^2=1) (hs : u^2+v^2=1) (hu : 0<u) (hv : 0<v)
    (hrate : rate≠0) (heta : eta≠0)
    (hAB : ∀ x∈U, A x*B x=1) (hBA : ∀ x∈U, B x*A x=1)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B) (hw : SmoothVectorOn U w)
    (hclosed : ClosedCovectorOn U w)
    (hwave : CovectorWaveOn U (inverseFrameMetricField B) (frameLeviCivita A B) w)
    (harea : ∀ x (hx : x∈U) direction (hd : direction≠0)
      (hn : tensorQuad (frameMetricField A x) direction=0),
      let P := localEquilibriumScreen U hU A B hAB hBA hA hB x direction hx hd hn
      Tendsto (fun t => microscopicAreaError (coherentStateCurve a b u v hs w x direction) eta
        (inducedArea (frameMetricField A) P.curve P.screen.vectors) t/t^2) (𝓝[<] 0) (𝓝 0)) :
    ∃ cosmological : ℝ, ∀ x∈U,
      frameEinsteinTensor A B x+cosmological • frameMetricField A x=
        (2*Real.pi/eta) • frameCovectorStress A B w (coherentCoupling a b u v) x := …
```

### `TGLExt.CoherentHeatMatching` · v320 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CoherentHeatMatching.lean)

**def** `ChatgptAudit.Coherent023.coherentStateCurve`

```lean
def coherentStateCurve (a b u v : ℝ) (hs : u^2+v^2=1)
    (w : CovectorField4) (x direction : Coordinate4) : DiagonalStateCurve (baseWeights u v) :=
  unitaryStateCurve a b (covectorRead (w x) direction) u v hs
```

**theorem** `ChatgptAudit.Coherent023.covector_stress_field_differentiable` (proof elided · prova elidida)

```lean
theorem covector_stress_field_differentiable (U : Set Coordinate4) (g gInv : TensorField4)
    (w : CovectorField4) (coupling : ℝ) (hg : SmoothMatrixOn U g)
    (hgi : SmoothMatrixOn U gInv) (hw : SmoothVectorOn U w) :
    ∀ i j, DifferentiableOn ℝ (fun y => covectorStressField g gInv w coupling y i j) U := …
```

**theorem** `ChatgptAudit.Coherent023.coherent_heat_matching` (proof elided · prova elidida)

```lean
theorem coherent_heat_matching
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x direction : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x direction) (gInv : TensorField4) (w : CovectorField4)
    (a b u v rate : ℝ) (hs : u^2+v^2=1) (hu : 0<u) (hv : 0<v)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ i j, DifferentiableOn ℝ
      (fun y => covectorStressField g gInv w (coherentCoupling a b u v) y i j) U)
    (hn : tensorQuad (g x) direction=0) :
    Tendsto (fun t => microscopicHeatError (coherentStateCurve a b u v hs w x direction) rate
      (constructedHeat P (covectorStressField g gInv w (coherentCoupling a b u v)) rate hU hg hT) t/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Coherent023.coherent_area_error_limit` (proof elided · prova elidida)

```lean
theorem coherent_area_error_limit
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x direction : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x direction) (w : CovectorField4)
    (a b u v eta : ℝ) (hs : u^2+v^2=1) (hu : 0<u) (hv : 0<v)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (ht : ∀ i j k, Gamma x i k j=Gamma x j k i) :
    Tendsto (fun t => microscopicAreaError (coherentStateCurve a b u v hs w x direction) eta
      (inducedArea g P.curve P.screen.vectors) t/t^2) (𝓝[<] 0)
      (𝓝 (unitaryResponse a b (covectorRead (w x) direction) u v+
        eta*tensorQuad (coordinateRicci Gamma x) direction/2)) := …
```

**theorem** `ChatgptAudit.Coherent023.coherent_area_matching_iff_ricci` (proof elided · prova elidida)

```lean
theorem coherent_area_matching_iff_ricci
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x direction : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x direction) (gInv : TensorField4) (w : CovectorField4)
    (a b u v eta : ℝ) (hs : u^2+v^2=1) (hu : 0<u) (hv : 0<v)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (ht : ∀ i j k, Gamma x i k j=Gamma x j k i) (hn : tensorQuad (g x) direction=0) :
    Tendsto (fun t => microscopicAreaError (coherentStateCurve a b u v hs w x direction) eta
      (inducedArea g P.curve P.screen.vectors) t/t^2) (𝓝[<] 0) (𝓝 0) ↔
    eta*tensorQuad (coordinateRicci Gamma x) direction=
      2*Real.pi*tensorQuad (covectorStressField g gInv w (coherentCoupling a b u v) x) direction := …
```

**def** `ChatgptAudit.Coherent023.coherentScreenMatching`

```lean
def coherentScreenMatching
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x direction : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x direction) (gInv : TensorField4) (w : CovectorField4)
    (a b u v rate eta : ℝ) (haxis : a^2+b^2=1) (hs : u^2+v^2=1) (hu : 0<u) (hv : 0<v)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g)
    (hT : ∀ i j, DifferentiableOn ℝ
      (fun y => covectorStressField g gInv w (coherentCoupling a b u v) y i j) U)
    (hn : tensorQuad (g x) direction=0)
    (harea : Tendsto (fun t => microscopicAreaError (coherentStateCurve a b u v hs w x direction) eta
      (inducedArea g P.curve P.screen.vectors) t/t^2) (𝓝[<] 0) (𝓝 0)) :
    UnitaryScreenMatching P (covectorStressField g gInv w (coherentCoupling a b u v)) rate eta hU hg hT where …
```

### `TGLExt.CoherentMatterControls` · v320 · 24 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CoherentMatterControls.lean)

**def** `ChatgptAudit.Coherent023.timeCovector`

```lean
def timeCovector : Coordinate4 := ![1,0,0,0]
```

**def** `ChatgptAudit.Coherent023.constantTimeCovector`

```lean
def constantTimeCovector (_x : Coordinate4) : Coordinate4 := timeCovector
```

**def** `ChatgptAudit.Coherent023.growingTimeCovector`

```lean
def growingTimeCovector (x : Coordinate4) : Coordinate4 := x 0 • timeCovector
```

**def** `ChatgptAudit.Coherent023.growingPotential`

```lean
def growingPotential (x : Coordinate4) : ℝ := (x 0)^2/2
```

**def** `ChatgptAudit.Coherent023.positiveControlCoupling`

```lean
def positiveControlCoupling : ℝ := coherentCoupling (-3/5) (4/5) (3/5) (4/5)
```

**def** `ChatgptAudit.Coherent023.coherentFlatMatter`

```lean
def coherentFlatMatter : TensorField4 :=
  frameCovectorStress flatSolder flatSolder constantTimeCovector positiveControlCoupling
```

**theorem** `ChatgptAudit.Coherent023.coordinate_partial_coordinate` (proof elided · prova elidida)

```lean
theorem coordinate_partial_coordinate (x : Coordinate4) (i j : Fin 4) :
    coordinatePartial (fun y : Coordinate4 => y j) x i=if i=j then 1 else 0 := …
```

**theorem** `ChatgptAudit.Coherent023.constant_time_smooth` (proof elided · prova elidida)

```lean
theorem constant_time_smooth : SmoothVectorOn univ constantTimeCovector := …
```

**theorem** `ChatgptAudit.Coherent023.constant_time_closed` (proof elided · prova elidida)

```lean
theorem constant_time_closed : ClosedCovectorOn univ constantTimeCovector := …
```

**theorem** `ChatgptAudit.Coherent023.constant_time_wave` (proof elided · prova elidida)

```lean
theorem constant_time_wave : CovectorWaveOn univ (inverseFrameMetricField flatSolder)
    (frameLeviCivita flatSolder flatSolder) constantTimeCovector := …
```

**theorem** `ChatgptAudit.Coherent023.growing_time_smooth` (proof elided · prova elidida)

```lean
theorem growing_time_smooth : SmoothVectorOn univ growingTimeCovector := …
```

**theorem** `ChatgptAudit.Coherent023.growing_time_partial` (proof elided · prova elidida)

```lean
theorem growing_time_partial (x : Coordinate4) (i j : Fin 4) :
    coordinatePartial (fun y => growingTimeCovector y j) x i=timeCovector i*timeCovector j := …
```

**theorem** `ChatgptAudit.Coherent023.growing_potential_covector` (proof elided · prova elidida)

```lean
theorem growing_potential_covector : potentialCovector growingPotential=growingTimeCovector := …
```

**theorem** `ChatgptAudit.Coherent023.growing_time_closed` (proof elided · prova elidida)

```lean
theorem growing_time_closed : ClosedCovectorOn univ growingTimeCovector := …
```

**theorem** `ChatgptAudit.Coherent023.growing_time_covariant` (proof elided · prova elidida)

```lean
theorem growing_time_covariant (x : Coordinate4) (i j : Fin 4) :
    covectorDerivative (frameLeviCivita flatSolder flatSolder) growingTimeCovector x i j=
      timeCovector i*timeCovector j := …
```

**theorem** `ChatgptAudit.Coherent023.growing_time_divergence` (proof elided · prova elidida)

```lean
theorem growing_time_divergence (x : Coordinate4) :
    covectorDivergence (inverseFrameMetricField flatSolder)
      (frameLeviCivita flatSolder flatSolder) growingTimeCovector x=1 := …
```

**theorem** `ChatgptAudit.Coherent023.growing_time_stress_divergence` (proof elided · prova elidida)

```lean
theorem growing_time_stress_divergence (coupling : ℝ) (x : Coordinate4) (j : Fin 4) :
    tensorFieldDivergence (inverseFrameMetricField flatSolder) (frameLeviCivita flatSolder flatSolder)
      (frameCovectorStress flatSolder flatSolder growingTimeCovector coupling) x j=
        coupling*x 0*timeCovector j := …
```

**theorem** `ChatgptAudit.Coherent023.growing_time_not_conserved` (proof elided · prova elidida)

```lean
theorem growing_time_not_conserved :
    tensorFieldDivergence (inverseFrameMetricField flatSolder) (frameLeviCivita flatSolder flatSolder)
      (frameCovectorStress flatSolder flatSolder growingTimeCovector positiveControlCoupling)
      timeCovector 0≠0 := …
```

**theorem** `ChatgptAudit.Coherent023.coherent_flat_matter_smooth` (proof elided · prova elidida)

```lean
theorem coherent_flat_matter_smooth : SmoothMatrixOn univ coherentFlatMatter := …
```

**theorem** `ChatgptAudit.Coherent023.coherent_flat_matter_conserved` (proof elided · prova elidida)

```lean
theorem coherent_flat_matter_conserved : ∀ x∈(univ : Set Coordinate4), ∀ j,
    tensorFieldDivergence (inverseFrameMetricField flatSolder) (frameLeviCivita flatSolder flatSolder)
      coherentFlatMatter x j=0 := …
```

**theorem** `ChatgptAudit.Coherent023.coherent_flat_matter_matrix` (proof elided · prova elidida)

```lean
theorem coherent_flat_matter_matrix (x : Coordinate4) :
    coherentFlatMatter x=(positiveControlCoupling/2) • (1 : Tensor4) := …
```

**theorem** `ChatgptAudit.Coherent023.coherent_flat_null_value` (proof elided · prova elidida)

```lean
theorem coherent_flat_null_value :
    tensorQuad (coherentFlatMatter 0) horizonControlDirection=positiveControlCoupling := …
```

**theorem** `ChatgptAudit.Coherent023.coherent_flat_heat_matching` (proof elided · prova elidida)

```lean
theorem coherent_flat_heat_matching :
    Tendsto (fun t => microscopicHeatError
      (coherentStateCurve (-3/5) (4/5) (3/5) (4/5) (by norm_num) constantTimeCovector 0 horizonControlDirection)
      1 (constructedHeat flatConstructedScreen coherentFlatMatter 1 isOpen_univ
        (frame_metric_smooth univ flatSolder flat_solder_smooth)
        (fun i j => (coherent_flat_matter_smooth i j).differentiableOn (by simp))) t/t^2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `ChatgptAudit.Coherent023.coherent_flat_area_not_matching` (proof elided · prova elidida)

```lean
theorem coherent_flat_area_not_matching (eta : ℝ) :
    ¬Tendsto (fun t => microscopicAreaError
      (coherentStateCurve (-3/5) (4/5) (3/5) (4/5) (by norm_num) constantTimeCovector 0 horizonControlDirection)
      eta (inducedArea (frameMetricField flatSolder) flatConstructedScreen.curve
        flatConstructedScreen.screen.vectors) t/t^2) (𝓝[<] 0) (𝓝 0) := …
```

### `TGLExt.CoherentScalarStress` · v320 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CoherentScalarStress.lean)

**def** `ChatgptAudit.Coherent023.coherentCoupling`

```lean
def coherentCoupling (a b u v : ℝ) : ℝ := -unitaryResponse a b 1 u v/Real.pi
```

**def** `ChatgptAudit.Coherent023.covectorStress`

```lean
def covectorStress (g gInv : Tensor4) (w : Coordinate4) (coupling : ℝ) : Tensor4 :=
  coupling • (Matrix.vecMulVec w w-(tensorQuad gInv w/2) • g)
```

**def** `ChatgptAudit.Coherent023.covectorStressField`

```lean
def covectorStressField (g gInv : TensorField4) (w : CovectorField4) (coupling : ℝ) : TensorField4 :=
  fun x => covectorStress (g x) (gInv x) (w x) coupling
```

**theorem** `ChatgptAudit.Coherent023.response_coupling_identity` (proof elided · prova elidida)

```lean
theorem response_coupling_identity (a b frequency u v : ℝ) :
    unitaryResponse a b frequency u v= -Real.pi*coherentCoupling a b u v*frequency^2 := …
```

**theorem** `ChatgptAudit.Coherent023.coherent_negative_control_coupling_positive` (proof elided · prova elidida)

```lean
theorem coherent_negative_control_coupling_positive : 0<coherentCoupling (-3/5) (4/5) (3/5) (4/5) := …
```

**theorem** `ChatgptAudit.Coherent023.covector_stress_symmetric` (proof elided · prova elidida)

```lean
theorem covector_stress_symmetric (g gInv : Tensor4) (w : Coordinate4) (coupling : ℝ)
    (hg : gᵀ=g) : (covectorStress g gInv w coupling)ᵀ=covectorStress g gInv w coupling := …
```

**theorem** `ChatgptAudit.Coherent023.covector_stress_quad` (proof elided · prova elidida)

```lean
theorem covector_stress_quad (g gInv : Tensor4) (w direction : Coordinate4) (coupling : ℝ) :
    tensorQuad (covectorStress g gInv w coupling) direction=
      coupling*((covectorRead w direction)^2-(tensorQuad gInv w/2)*tensorQuad g direction) := …
```

**theorem** `ChatgptAudit.Coherent023.covector_stress_null` (proof elided · prova elidida)

```lean
theorem covector_stress_null (g gInv : Tensor4) (w direction : Coordinate4) (coupling : ℝ)
    (hn : tensorQuad g direction=0) :
    tensorQuad (covectorStress g gInv w coupling) direction=coupling*(covectorRead w direction)^2 := …
```

**theorem** `ChatgptAudit.Coherent023.covector_stress_null_nonnegative` (proof elided · prova elidida)

```lean
theorem covector_stress_null_nonnegative (g gInv : Tensor4) (w direction : Coordinate4) (coupling : ℝ)
    (hc : 0≤coupling) (hn : tensorQuad g direction=0) :
    0≤tensorQuad (covectorStress g gInv w coupling) direction := …
```

**theorem** `ChatgptAudit.Coherent023.response_equals_negative_null_stress` (proof elided · prova elidida)

```lean
theorem response_equals_negative_null_stress (a b u v : ℝ) (g gInv : Tensor4)
    (w direction : Coordinate4) (hn : tensorQuad g direction=0) :
    unitaryResponse a b (covectorRead w direction) u v=
      -Real.pi*tensorQuad (covectorStress g gInv w (coherentCoupling a b u v)) direction := …
```

**theorem** `ChatgptAudit.Coherent023.covector_stress_field_smooth` (proof elided · prova elidida)

```lean
theorem covector_stress_field_smooth (U : Set Coordinate4) (g gInv : TensorField4)
    (w : CovectorField4) (coupling : ℝ) (hg : SmoothMatrixOn U g)
    (hgi : SmoothMatrixOn U gInv) (hw : SmoothVectorOn U w) :
    SmoothMatrixOn U (covectorStressField g gInv w coupling) := …
```

**theorem** `ChatgptAudit.Coherent023.covector_stress_zero` (proof elided · prova elidida)

```lean
theorem covector_stress_zero (g gInv : Tensor4) (coupling : ℝ) :
    covectorStress g gInv 0 coupling=0 := …
```

### `TGLExt.CongruenceScreenIntegration` · v320 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CongruenceScreenIntegration.lean)

**theorem** `ChatgptAudit.Flow018.constructed_congruence_transported_screen` (proof elided · prova elidida)

```lean
theorem constructed_congruence_transported_screen (U : Set Coordinate4) (hU : IsOpen U)
    (A B : TensorField4) (hAB : ∀ x∈U, A x*B x=1) (hBA : ∀ x∈U, B x*A x=1)
    (hA : SmoothMatrixOn U A) (hB : SmoothMatrixOn U B)
    (p v : Coordinate4) (hp : p∈U) (hv : v≠0)
    (hn : tensorQuad (frameMetricField A p) v=0) :
    ∃ N : Set Coordinate4, IsOpen N ∧ N⊆U ∧ p∈N ∧
      ∃ V : VectorField4, SmoothVectorOn N V ∧ V p=v ∧
        (∀ x∈N, V x≠0) ∧ (∀ x∈N, tensorQuad (frameMetricField A x) (V x)=0) ∧
        EqOn (vectorAcceleration (frameLeviCivita A B) V) (fun _ => 0) N ∧
        ∃ curve : ℝ → Coordinate4, curve 0=p ∧ HasDerivAt curve v 0 ∧
          ∃ S : GeometricScreenAlong (frameMetricField A) (frameLeviCivita A B) V curve,
            screenGram (frameMetricField A p) (S.vectors 0)=-1 ∧
            ∀ᶠ t in 𝓝[<] (0:ℝ), HasDerivAt (inducedArea (frameMetricField A) curve S.vectors)
              (vectorExpansion (frameLeviCivita A B) V (curve t)*
                inducedArea (frameMetricField A) curve S.vectors t) t := …
```

