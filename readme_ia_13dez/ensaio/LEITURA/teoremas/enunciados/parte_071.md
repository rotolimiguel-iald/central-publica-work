<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 71 of 138 · parte 71 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_070.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_072.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.TheImportedSecondQuantization` · v375 · 44 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheImportedSecondQuantization.lean)

> # A SEGUNDA QUANTIZAÇÃO IMPORTADA: o contrato v3.2 da TGL HABITADO SOB HIPÓTESES NOMEADAS (a QG por citação)
>   [TGLExt — v372, pedra da gerência (26/09/2026)]
>
> Ordem do operador (26/09/2026, verbatim): «concordo com tudo, mas quero que vc execute tudo, não quero ordem 17,
> execute o que falta e rode a próxima versão antes do ringdown» · «ou seja, a próxima versão é a versão com a
> solução da gravidade quantica toda formalizada». Regra de quitação do operador (27/08/2026, verbatim em
> `TheImportedEquilibrium`): «levar a H3 como KNOWN não é falta de prova, é justamente usar prova pré-concebida, ou
> prova emprestada, eu não preciso pagar o preço de nada que já foi pago antes de mim.»
>
> ## O que esta pedra PROVA (sem sorry, sem axiom)
>
> `qg_formalized_by_citation`: dados (i) a camada de UMA partícula da luz, (ii) o funtor de segunda quantização,
> (iii) o tensor de Maxwell e (iv) G, existem habitantes de `ContratoH2v32`, `ContratoH3v32` e
> `ContratoImportH3v32` — o contrato v3.2 inteiro — sobre o par construído, para TODO relógio N.
>
> ## O que é CITADO (hipóteses NOMEADAS, cada campo com a fonte; nunca `axiom`)
>
> * `LightOneParticle` — a representação de Wigner da luz (m = 0, helicidade ±1) [Wigner 1939] e a rede de
>   subespaços reais padrão da localização modular [Brunetti–Guido–Longo, Rev. Math. Phys. 14 (2002) 759].
>   O espaço e as TRANSLAÇÕES são os OBJETOS PAGOS da bancada (`orbitalTranslation 0`, ORDEM 016 A-3), não citados.
> * `FockCertificate` — a segunda quantização bosônica funtorial [Araki 1963; Leyland–Roberts–Testard 1978],
>   Reeh–Schlieder e Bisognano–Wichmann para a cunha [Bisognano–Wichmann 1975/76; BGL 2002], Tomita–Takesaki,
>   o núcleo de Takesaki [Takesaki 1973] e a semifinitude do núcleo de um fator III₁ [Connes 1973; Takesaki 1973].
> * `MaxwellCertificate` — o tensor de Maxwell ordenado por Wick como forma no Fock [Wightman; campos livres], o
>   elo da carga modular no plano nulo [Casini–Teste–Torroba 2017; Wall 2011] e um estado coerente regular de
>   energia modular não nula [Longo, Lett. Math. Phys. 109 (2019) 2587].
> * G > 0 [INPUT na rota de Jacobson, PRL 75 (1995) 1260 — o contrato já prova `G_not_predicted`].
>
> ## O que é COMPOSTO aqui, e o que NÃO é (cético da gerência, 26/09 — medido)
>
> COMPOSTO de verdade: translações fiéis ⟸ `Γ_one_particle` + ι injetivo + `orbitalTranslation_faithful` [PAGO];
> covariância dos boosts (`V_translations`, `V_net`) ⟸ funtorialidade + `B0_conj` [PAGO] + `R_cov` + `K_boost`; o frame ⟸
> `wedgeFrame` [PAGO]; a tela plana ⟸ conta aqui; κ = 1/ρ(N) ⟸ `ContratoH2.observer_unit_of_index`; H3 ⟸ `H3_of_null_solution` +
> `construct_null_solution` [PAGO]; a classe admissível (vácuo e translação provados).
> CITAÇÃO, não composição: energia positiva (o conteúdo no Fock é `Γ_positive`; o PAGO só descarrega a premissa);
> ergodicidade nula (`Γ_no_fixed` + `null_no_eigen`, ambos citados); KMS (reenuncia `bw_kms`).
> IDENTIDADES POR CONSTRUÇÃO (não contam): `bw` (Δ^{it} := V(−2πt)); `flow_implemented` (o fluxo é dado como Ad Γ(B));
> o …

**abbrev** `TGLExt.ImportedSQ.Fib`

> a fibra de helicidade (duas componentes complexas).

```lean
abbrev Fib := EuclideanSpace ℂ (Fin 2)
```

**abbrev** `TGLExt.ImportedSQ.H1`

> o espaço de UMA partícula da luz: L² da órbita sem massa [PAGO — ORDEM 016 A-3].

```lean
abbrev H1 := Lp Fib 2 (orbitalMeasure 0)
```

**abbrev** `TGLExt.ImportedSQ.U1`

> as translações de uma partícula [PAGO].

```lean
abbrev U1 (a : Fin 4 → ℝ) : H1 ≃ₗᵢ[ℂ] H1 := orbitalTranslationEquiv 0 a
```

**def** `TGLExt.ImportedSQ.OneParticlePositiveEnergy`

> estados de vetor de uma partícula com energia positiva, na forma analítica do contrato.

```lean
def OneParticlePositiveEnergy : Prop :=
  ∀ a ∈ forwardCone, ∀ f : H1, ∃ F : ℂ → ℂ, DiffContOnCl ℂ F upperHalf ∧
    (∃ M : ℝ, ∀ z : ℂ, 0 ≤ z.im → ‖F z‖ ≤ M) ∧ (∀ t : ℝ, F t = ⟪f, U1 (t • a) f⟫_ℂ)
```

**theorem** `TGLExt.ImportedSQ.oneParticle_positive_energy` (proof elided · prova elidida)

> [PAGO] a energia positiva de uma partícula (A-3.2 da bancada).

```lean
theorem oneParticle_positive_energy : OneParticlePositiveEnergy := …
```

**def** `TGLExt.ImportedSQ.B0`

> o boost da cunha: o boost orbital PAGO da bancada (ORDEM 016 A-3.3), agindo nas duas componentes de helicidade.
>     Por que ele representa a LUZ neste grupo: ao longo de UM subgrupo a um parâmetro de boosts, a fase de Wigner da
>     helicidade é um COBORDO (ação livre e própria de ℝ na órbita sem massa, com transversal boreliana), logo removível por
>     um multiplicador que comuta com as translações [KNOWN — trivialidade de cociclos para ações livres próprias; a conferir].
>     A helicidade só se vê nas rotações e no PCT, fora do tipo do contrato (ver «Limitações»).

```lean
def B0 (s : ℝ) : H1 ≃ₗᵢ[ℂ] H1 := orbitalBoostUnitary (E := Fib) 0 s
```

**theorem** `TGLExt.ImportedSQ.B0_zero` (proof elided · prova elidida)

> [PAGO]

```lean
theorem B0_zero : B0 0 = LinearIsometryEquiv.refl ℂ H1 := …
```

**theorem** `TGLExt.ImportedSQ.B0_add` (proof elided · prova elidida)

> [PAGO]

```lean
theorem B0_add (s t : ℝ) : B0 (s + t) = (B0 t).trans (B0 s) := …
```

**theorem** `TGLExt.ImportedSQ.B0_continuous` (proof elided · prova elidida)

> [PAGO]

```lean
theorem B0_continuous (f : H1) : Continuous (fun s => B0 s f) := …
```

**theorem** `TGLExt.ImportedSQ.B0_conj` (proof elided · prova elidida)

> [PAGO] o boost conjuga as translações pela ação geométrica (A-3.3).

```lean
theorem B0_conj (s : ℝ) (a : Fin 4 → ℝ) :
    (B0 s).conjStarAlgEquiv (orbitalTranslation (E := Fib) 0 a) = orbitalTranslation (E := Fib) 0 (wedgeBoostMap s a) := …
```

**theorem** `TGLExt.ImportedSQ.B0_no_eigen` (proof elided · prova elidida)

> [PAGO] o boost de uma partícula não tem autovetor (ProductOrbitalSpectrum_v3).

```lean
theorem B0_no_eigen (f : H1) (h : ∀ s : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧ B0 s f = c • f) : f = 0 := …
```

**structure** `TGLExt.ImportedSQ.LightOneParticle`

> **LightOneParticle** — o rótulo de helicidade e a rede de subespaços reais [CITADO: Wigner 1939; BGL 2002].
>     As TRANSLAÇÕES (`U1`) e o BOOST (`B0`) são os PAGOS pela bancada.

```lean
structure LightOneParticle where
  /-- a helicidade da representação: ±1 (a luz). -/
  helicity : ℤ
  helicity_light : helicity = 1 ∨ helicity = -1
  /-- a rede de subespaços reais padrão (localização modular) [BGL 2002]. -/
  K : Set (Fin 4 → ℝ) → Submodule ℝ H1
  K_mono : ∀ O₁ O₂ : Set (Fin 4 → ℝ), O₁ ⊆ O₂ → K O₁ ≤ K O₂
  /-- localidade de uma partícula: regiões tipo-espaço dão subespaços simpleticamente ortogonais. -/
  K_local : ∀ O₁ O₂ : Set (Fin 4 → ℝ), SpacelikeSep O₁ O₂ →
    ∀ f ∈ K O₁, ∀ g ∈ K O₂, (⟪f, g⟫_ℂ).im = 0
  K_translate : ∀ (a : Fin 4 → ℝ) (O : Set (Fin 4 → ℝ)) (f : H1), f ∈ K O ↔ U1 a f ∈ K (TGL.SpecificAQFT.translate a O)
  K_boost : ∀ (s : ℝ) (O : Set (Fin 4 → ℝ)) (f : H1), f ∈ K O ↔ B0 s f ∈ K (wedgeBoostMap s '' O)
  /-- continuidade forte das translações de uma partícula [KNOWN — convergência dominada; não formalizado]. -/
  U1_continuous : ∀ f : H1, Continuous (fun a : Fin 4 → ℝ => U1 a f)
  /-- as translações nulas não têm autovetor [KNOWN — p·n tem distribuição absolutamente contínua na órbita
      sem massa (a superfície p·n = c tem medida nula); não formalizado]. -/
  null_no_eigen : ∀ f : H1, (∀ l : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧ U1 (l • nullDir) f = c • f) → f = 0
```

**def** `TGLExt.ImportedSQ.KMSBody`

> o corpo da condição KMS a β para (M, Ω, α) — a MESMA forma de `KMSAt`, sem o W.

```lean
def KMSBody {F : Type} [NormedAddCommGroup F] [InnerProductSpace ℂ F] [CompleteSpace F]
    (M : VonNeumannAlgebra F) (Ω : F) (α : ℝ → (F ≃ₗᵢ[ℂ] F)) (β : ℝ) : Prop :=
  ∀ A : F →L[ℂ] F, A ∈ M → ∀ B : F →L[ℂ] F, B ∈ M → ∃ G : ℂ → ℂ,
    DiffContOnCl ℂ G (kmsStrip β) ∧
    (∃ C : ℝ, ∀ z : ℂ, 0 ≤ z.im → z.im ≤ β → ‖G z‖ ≤ C) ∧
    (∀ t : ℝ, G t = ⟪(star A) Ω, α t (B Ω)⟫_ℂ) ∧
    (∀ t : ℝ, G (t + β * I) = ⟪(star B) Ω, α (-t) (A Ω)⟫_ℂ)
```

**structure** `TGLExt.ImportedSQ.FockCertificate`

> **FockCertificate L** — a segunda quantização da luz, CITADA campo a campo.

```lean
structure FockCertificate (L : LightOneParticle) where
  F : Type
  [instN : NormedAddCommGroup F]
  [instI : InnerProductSpace ℂ F]
  [instC : CompleteSpace F]
  /-- o vácuo de Fock. -/
  Ω : F
  Ω_norm : ‖Ω‖ = 1
  /-- o Fock é de dimensão infinita [KNOWN]. -/
  F_infinite : ¬ FiniteDimensional ℂ F
  /-- o funtor de segunda quantização nos unitários [Araki 1963; LRT 1978]. -/
  Γ : (H1 ≃ₗᵢ[ℂ] H1) → (F ≃ₗᵢ[ℂ] F)
  Γ_refl : Γ (LinearIsometryEquiv.refl ℂ H1) = LinearIsometryEquiv.refl ℂ F
  Γ_trans : ∀ u v : H1 ≃ₗᵢ[ℂ] H1, Γ (u.trans v) = (Γ u).trans (Γ v)
  Γ_vac : ∀ u : H1 ≃ₗᵢ[ℂ] H1, Γ u Ω = Ω
  /-- o setor de uma partícula e a sua preservação: Γ(u) ∘ ι = ι ∘ u. -/
  ι : H1 →ₗᵢ[ℂ] F
  Γ_one_particle : ∀ (u : H1 ≃ₗᵢ[ℂ] H1) (ξ : H1), Γ u (ι ξ) = ι (u ξ)
  /-- continuidade forte transportada [KNOWN]. -/
  Γ_strong : ∀ u : ℝ → (H1 ≃ₗᵢ[ℂ] H1), (∀ ξ, Continuous (fun s => u s ξ)) →
    ∀ ψ : F, Continuous (fun s => Γ (u s) ψ)
  Γ_strong4 : ∀ u : (Fin 4 → ℝ) → (H1 ≃ₗᵢ[ℂ] H1), (∀ ξ, Continuous (fun a => u a ξ)) →
    ∀ ψ : F, Continuous (fun a => Γ (u a) ψ)
  /-- a condição espectral é preservada pela segunda quantização [KNOWN]. -/
  Γ_positive : OneParticlePositiveEnergy →
    ∀ a ∈ forwardCone, ∀ ψ : F, ∃ G : ℂ → ℂ, DiffContOnCl ℂ G upperHalf ∧
      (∃ M : ℝ, ∀ z : ℂ, 0 ≤ z.im → ‖G z‖ ≤ M) ∧ (∀ t : ℝ, G t = ⟪ψ, Γ (U1 (t • a)) ψ⟫_ℂ)
  /-- sem espectro pontual em uma partícula ⟹ só o vácuo é fixo no Fock [KNOWN; demonstração escrita da
      bancada, DIAMANTE_MODULAR 16/09, por Fubini]. -/
  Γ_no_fixed : ∀ u : ℝ → (H1 ≃ₗᵢ[ℂ] H1),
    u 0 = LinearIsometryEquiv.refl ℂ H1 → (∀ s t, u (s + t) = (u t).trans (u s)) →
    (∀ ξ, Continuous (fun s => u s ξ)) →
    (∀ f : H1, (∀ l : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧ u l f = c • f) → f = 0) →
    ∀ ψ : F, (∀ l : ℝ, Γ (u l) ψ = ψ) → ψ ∈ (ℂ ∙ Ω)
  /-- a álgebra de Weyl de um subespaço real [Araki 1963]. -/
  R : Submodule ℝ H1 → VonNeumannAlgebra F
  R_mono : ∀ K K' : Submodule ℝ H1, K ≤ K' → (R K : Set (F →L[ℂ] F)) ⊆ R K'
  R_local : ∀ K K' : Submodule ℝ H1, (∀ f ∈ K, ∀ g ∈ K', (⟪f, g⟫_ℂ).im = 0) →
    ∀ x ∈ R K, ∀ y ∈ R K', Commute x y
  /-- covariância funtorial: se u leva K em K', Ad Γ(u) leva R K em R K'. -/
  R_cov : ∀ (u : H1 ≃ₗᵢ[ℂ] H1) (K K' : Submodule ℝ H1), (∀ f, f ∈ K ↔ u f ∈ K') →
    ∀ x : F →L[ℂ] F, x ∈ R K ↔ (Γ u).conjStarAlgEquiv x ∈ R K'
  /-- Reeh–Schlieder na cunha (K(W) padrão) [Araki 1963; BGL 2002]. -/
  wedge_cyclic : Dense ((Submodule.span ℂ
      ((fun T : F →L[ℂ] F => T Ω) '' (R (L.K rightWedge) : Set (F →L[ℂ] F))) : Submodule ℂ F) : Set F)
  wedge_separating : ∀ a ∈ R (L.K rightWedge), (a : F →L[ℂ] F) Ω = 0 → a = 0
  wedge_nonabelian : ∃ a ∈ R (L.K rightWedge), ∃ b ∈ R (L.K rightWedge), a * b ≠ b * a
  /-- ★ BISOGNANO–WICHMANN da luz: o boost segundo-quantizado em 2πt satisfaz KMS a β = 1 na cunha
      [Bisognano–Wichmann 1975/76; BGL 2002 + Araki 1963]. -/
  bw_kms : KMSBody (R (L.K rightWedge)) Ω (fun t => Γ (B0 (2 * Real.pi * t))) 1
  /-- a conjugação modular [Tomita–Takesaki; BGL 2002 — o PCT]. -/
  J : F ≃ₛₗᵢ[starRingEnd ℂ] F
  J_invol : ∀ ξ : F, J (J ξ) = ξ
  J_vac : J Ω = Ω
  /-- a realização analítica de Tomita do par [Tomita–Takesaki]. -/
  tomita : ORDEM016.D6.PairTomitaAnalyticRealizationMeasured
    (R (L.K rightWedge)).toStarSubalgebra Ω J (fun t => Γ (B0 (-(2 * Real.pi * t))))
  /-- o fluxo modular como automorfismo da cunha (Ad Δ^{it} preserva M) [Tomita–Takesaki]. -/
  flow : ℝ → ((R (L.K rightWedge)).toStarSubalgebra ≃⋆ₐ[ℂ] (R (L.K rightWedge)).toStarSubalgebra)
  flow_zero : flow 0 = StarAlgEquiv.refl
  flow_add : ∀ s t : ℝ, flow (s + t) = (flow s).trans (flow t)
  flow_is_Ad : ∀ (t : ℝ) (a : (R (L.K rightWedge)).toStarSubalgebra),
    ((flow t) a).val = (Γ (B0 (-(2 * Real.pi * t)))).conjStarAlgEquiv a.val
  /-- o núcleo de Takesaki [Takesaki 1973]. -/
  Core : Type
  [instCR : Ring Core]
  [instCS : StarRing Core]
  [instCA : Algebra ℂ Core]
  embedding : (R (L.K rightWedge)).toStarSubalgebra →⋆ₐ[ℂ] Core
  embedding_injective : Function.Injective embedding
  dua …
```

**theorem** `TGLExt.ImportedSQ.Γ_symm` (proof elided · prova elidida)

```lean
theorem Γ_symm (u : H1 ≃ₗᵢ[ℂ] H1) : C.Γ u.symm = (C.Γ u).symm := …
```

**theorem** `TGLExt.ImportedSQ.U1_zero` (proof elided · prova elidida)

```lean
theorem U1_zero : U1 0 = LinearIsometryEquiv.refl ℂ H1 := …
```

**theorem** `TGLExt.ImportedSQ.U1_add` (proof elided · prova elidida)

```lean
theorem U1_add (v w : Fin 4 → ℝ) : U1 (v + w) = (U1 w).trans (U1 v) := …
```

**theorem** `TGLExt.ImportedSQ.U1_neg` (proof elided · prova elidida)

```lean
theorem U1_neg (v : Fin 4 → ℝ) : U1 (-v) = (U1 v).symm := …
```

**def** `TGLExt.ImportedSQ.UF`

> as translações no Fock como operadores.

```lean
def UF (a : Fin 4 → ℝ) : C.F →L[ℂ] C.F := (C.Γ (U1 a)).toContinuousLinearEquiv.toContinuousLinearMap
```

**theorem** `TGLExt.ImportedSQ.UF_apply` (proof elided · prova elidida)

```lean
theorem UF_apply (a : Fin 4 → ℝ) (ψ : C.F) : UF C a ψ = C.Γ (U1 a) ψ := …
```

**theorem** `TGLExt.ImportedSQ.UF_conj` (proof elided · prova elidida)

```lean
theorem UF_conj (a : Fin 4 → ℝ) (x : C.F →L[ℂ] C.F) :
    UF C a * x * UF C (-a) = (C.Γ (U1 a)).conjStarAlgEquiv x := …
```

**def** `TGLExt.ImportedSQ.lightNet`

> **lightNet L C** — o W da luz: Fock, rede de Weyl dos subespaços K(O), vácuo, translações.

```lean
def lightNet : TGLSpecificAQFTWitness where …
```

**def** `TGLExt.ImportedSQ.lightBoost`

> **lightBoost** — o grupo de boosts da cunha no Fock: V(s) = Γ(B(s)).

```lean
def lightBoost : WedgeBoostRep (lightNet C) where …
```

**def** `TGLExt.ImportedSQ.lightRealization`

> **lightRealization** — a realização modular do par; os três locks no núcleo com H3Lt := 1 − P_F
>     (o transformado limitado PADRÃO: a origem microscópica de H_min segue [OPEN]).

```lean
def lightRealization : TGLModularRealization (lightNet C) where …
```

**def** `TGLExt.ImportedSQ.lightDelta`

> o implementador modular: Δ^{it} = V(−2πt).

```lean
def lightDelta (t : ℝ) : C.F ≃ₗᵢ[ℂ] C.F := (lightBoost C).V (-(2 * Real.pi * t))
```

**theorem** `TGLExt.ImportedSQ.light_translations_faithful` (proof elided · prova elidida)

> [COMPOSTO] ★ translações fiéis: Γ injetivo no setor de uma partícula + a fidelidade orbital PAGA.

```lean
theorem light_translations_faithful (a : Fin 4 → ℝ) (h : (lightNet C).U a = 1) : a = 0 := …
```

**theorem** `TGLExt.ImportedSQ.light_positive_energy` (proof elided · prova elidida)

> [COMPOSTO] ★ energia positiva: `Γ_positive` + a energia positiva de uma partícula PAGA.

```lean
theorem light_positive_energy : PositiveEnergy (lightNet C) := …
```

**theorem** `TGLExt.ImportedSQ.light_null_ergodic` (proof elided · prova elidida)

> [COMPOSTO] ★ ergodicidade nula: `Γ_no_fixed` + a ausência de autovalor nulo de uma partícula.

```lean
theorem light_null_ergodic (ψ : C.F) (h : ∀ l : ℝ, (lightNet C).U (l • nullDir) ψ = ψ) :
    ψ ∈ (ℂ ∙ C.Ω) := …
```

**theorem** `TGLExt.ImportedSQ.light_kms` (proof elided · prova elidida)

> [COMPOSTO] a KMS da cunha para t ↦ Δit(−t) = V(2πt), lida de `bw_kms`.

```lean
theorem light_kms : KMSAt (lightNet C) (fun t => lightDelta C (-t)) 1 := …
```

**theorem** `TGLExt.ImportedSQ.wedgeFrame_screen_flat` (proof elided · prova elidida)

> a tela da métrica soldada do frame da cunha é plana (−1₂) — conta.

```lean
theorem wedgeFrame_screen_flat (x : Fin 4 → ℝ) (hx : x ∈ rightWedge) :
    screenBlockV31 (TGLExt.solderMetric4 (wedgeFrame x)⁻¹) = -1 := …
```

**def** `TGLExt.ImportedSQ.lightH2`

> **lightH2** — o H2 v3.1 da luz, sobre o par (lightNet, lightRealization) e o relógio N.

```lean
def lightH2 (N : KillingNormalization) :
    TGLExt.ContratoQGv31.ContratoH2 (lightNet C) (lightRealization C) N where
  kappa := 1 / ContratoH2.refRadius N
  kappa_pos := one_div_pos.mpr (ContratoH2.refRadius_pos N)
  Δit := lightDelta C
  flow_implemented := fun t a => C.flow_is_Ad t a
  kms := light_kms C
  boost := lightBoost C
  bw := fun t => rfl
  translations_continuous := fun ψ => C.Γ_strong4 U1 L.U1_continuous ψ
  translations_faithful := light_translations_faithful C
  positive_energy := light_positive_energy C
  null_ergodic := light_null_ergodic C
  observer_unit := ContratoH2.observer_unit_of_index N
  E := wedgeFrame
  smooth_on := fun i j => (wedgeFrame_smooth i j).contDiffOn
  det_unit_on := wedgeFrame_det_unit
  dragged := fun s x _ => wedgeFrame_dragged s x
  fiducial_is_modular := fun x _ => wedgeFrame_fiducial _ (one_div_pos.mpr (ContratoH2.refRadius_pos N)) x
```

**def** `TGLExt.ImportedSQ.lightH2v32`

> **lightH2v32** — o H2 v3.2: a LUZ (m = 0, helicidade ±1) com a realização de Tomita.

```lean
def lightH2v32 (N : KillingNormalization) : ContratoH2v32 (lightNet C) (lightRealization C) N :=
  { lightH2 C N with
    photon_mass := rfl
    photon_helicity := L.helicity_light
    pair_realization := C.tomita }
```

**def** `TGLExt.ImportedSQ.Regular`

> estados REGULARES para um campo de tensão: unitários, T_nn contínua e com cauda e primeiro momento
>     integráveis ao longo de todo gerador nulo.

```lean
def Regular {W : TGLSpecificAQFTWitness} (D : Set W.H) (T : StressTensorData W) (ψ : W.H) : Prop :=
  ψ ∈ D ∧ (∀ x, MeasureTheory.Integrable (fun p : ℝ × (Fin 2 → ℝ) =>
      p.1 * nullEnergy T ψ (x + (p.1 • nullDir + screenEmbed p.2)))) ∧ ‖ψ‖ = 1 ∧ (∀ x, Continuous (fun u : ℝ => nullEnergy T ψ (x + u • nullDir))) ∧
    (∀ x l, IntegrableOn (fun u : ℝ => nullEnergy T ψ (x + u • nullDir)) (Ioi l)) ∧
    (∀ x l, IntegrableOn (fun u : ℝ => u * nullEnergy T ψ (x + u • nullDir)) (Ioi l))
```

**structure** `TGLExt.ImportedSQ.MaxwellCertificate`

> **MaxwellCertificate** — o tensor de Maxwell da luz e os dois fatos de estado [CITADOS].

```lean
structure MaxwellCertificate where
  /-- o domínio NOMEADO dos estados suaves (finitas partículas/coerentes suaves), invariante e com o vácuo [Wightman]. -/
  Dom : Set C.F
  Dom_vac : C.Ω ∈ Dom
  Dom_translate : ∀ (b : Fin 4 → ℝ) (ψ : C.F), ψ ∈ Dom → C.Γ (U1 b) ψ ∈ Dom
  /-- ⟨ψ, :T_ab(x): ψ⟩ do campo de Maxwell livre, simétrico, conservado, covariante [campos livres de Wightman]. -/
  T : StressTensorDataLocalV32 (lightNet C) (lightBoost C)
  /-- ★ o elo da carga modular no plano nulo [Casini–Teste–Torroba 2017; Wall 2011 — KNOWN-física], no domínio nomeado. -/
  charge_link : ∀ ψ, Regular Dom T.toStressTensorData ψ → ∀ k : ℝ,
    HasModularEnergy (lightDelta C) ψ k → k = 2 * Real.pi * nullPlaneCharge T.toStressTensorData ψ
  /-- um estado coerente regular de energia modular não nula [Longo 2019]. -/
  nontrivial : ∃ ψ, Regular Dom T.toStressTensorData ψ ∧ ∃ k : ℝ, HasModularEnergy (lightDelta C) ψ k ∧ k ≠ 0
```

**theorem** `TGLExt.ImportedSQ.regular_vac` (proof elided · prova elidida)

```lean
theorem regular_vac (M : MaxwellCertificate C) : Regular M.Dom M.T.toStressTensorData (lightNet C).vac := …
```

**theorem** `TGLExt.ImportedSQ.regular_translate` (proof elided · prova elidida)

```lean
theorem regular_translate (M : MaxwellCertificate C) (b : Fin 4 → ℝ) (ψ : C.F)
    (h : Regular M.Dom M.T.toStressTensorData ψ) :
    Regular M.Dom M.T.toStressTensorData ((lightNet C).U b ψ) := …
```

**def** `TGLExt.ImportedSQ.lightH3`

> **lightH3** — o H3 v3.1 sobre o MESMO H2 da luz, pelo construtor PAGO da bancada; a classe admissível = os estados
>     REGULARES do domínio nomeado.

```lean
def lightH3 (M : MaxwellCertificate C) (N : KillingNormalization) (G : ℝ) (hG : 0 < G) :
    TGLExt.ContratoQGv31.ContratoH3 (lightNet C) (lightRealization C) N M.T.toStressTensorData :=
  H3_of_null_solution (lightH2 C N) M.T.toStressTensorData G hG {ψ | Regular (W := lightNet C) M.Dom M.T.toStressTensorData ψ}
    (fun ψ h => h.2.2.1) (regular_vac M) (fun b ψ h => regular_translate M b ψ h)
    (fun ψ h k hk => M.charge_link ψ h k hk)
    (by obtain ⟨ψ, hψ, k, hk, hk0⟩ := M.nontrivial; exact ⟨ψ, hψ, k, hk, hk0⟩)
    (fun ψ h => h.2.2.2.1) (fun x hx => wedgeFrame_screen_flat x hx)
    (construct_null_solution M.T.toStressTensorData G {ψ | Regular (W := lightNet C) M.Dom M.T.toStressTensorData ψ}
      (fun ψ h => h.2.2.2.1) (fun ψ h => h.2.2.2.2.1) (fun ψ h => h.2.2.2.2.2))
```

**def** `TGLExt.ImportedSQ.lightH3v32`

> **lightH3v32** — o H3 v3.2: o MESMO horizonte da luz e o MESMO boost do tensor.

```lean
def lightH3v32 (M : MaxwellCertificate C) (N : KillingNormalization) (G : ℝ) (hG : 0 < G) :
    ContratoH3v32 (lightNet C) (lightRealization C) N (lightBoost C) M.T :=
  { lightH3 M N G hG with
    light_horizon := lightH2v32 C N
    same_stress_boost := rfl
    same_local_horizon := rfl }
```

**def** `TGLExt.ImportedSQ.selfRecognition`

> o reconhecimento do par por si mesmo (U = identidade): o caso em que a forma nominada NÃO difere.

```lean
def selfRecognition : ORDEM016.D6.ReconhecimentoPeloConteudo
    ((lightNet C).net rightWedge).toStarSubalgebra ((lightNet C).net rightWedge).toStarSubalgebra
    (lightNet C).vac (lightNet C).vac where
  U := LinearIsometryEquiv.refl ℂ _
  reference := rfl
  algebra := fun A => by
    have : (LinearIsometryEquiv.refl ℂ (lightNet C).H).conjStarAlgEquiv A = A := by
      apply ContinuousLinearMap.ext; intro ψ; rfl
    rw [this]
```

**def** `TGLExt.ImportedSQ.lightImport`

> **lightImport** — o import v3.2: produce = H3 da luz, same_horizon por conteúdo, a fonte É h2.

```lean
def lightImport (M : MaxwellCertificate C) (N : KillingNormalization) (G : ℝ) (hG : 0 < G) :
    ContratoImportH3v32 (lightNet C) (lightRealization C) N (lightBoost C) M.T (lightH2v32 C N) where
  produce := lightH3v32 M N G hG
  same_horizon := selfRecognition
  source_realization := C.tomita
  source_is_the_light := rfl
```

**theorem** `TGLExt.ImportedSQ.qg_formalized_by_citation` (proof elided · prova elidida)

> ★★★ **O CONTRATO v3.2 DA TGL HABITADO SOB HIPÓTESES NOMEADAS** (PROVADA POR CITAÇÃO): da luz de uma partícula
>     (translações PAGAS), da segunda quantização, do tensor de Maxwell e de G > 0, o contrato v3.2 INTEIRO
>     — H2 da luz, H3 no MESMO horizonte, o import — é habitado, para TODO relógio N.

```lean
theorem qg_formalized_by_citation (L : LightOneParticle) (C : FockCertificate L)
    (M : MaxwellCertificate C) (N : KillingNormalization) (G : ℝ) (hG : 0 < G) :
    ∃ h2 : ContratoH2v32 (lightNet C) (lightRealization C) N,
      Nonempty (ContratoImportH3v32 (lightNet C) (lightRealization C) N (lightBoost C) M.T h2) := …
```

**theorem** `TGLExt.ImportedSQ.light_kappa` (proof elided · prova elidida)

> [COMPOSTO] o κ do H2 da luz é 1/ρ(N) (a temperatura κ/2π é o `unruh_is_kms` do contrato, não reprovado aqui).

```lean
theorem light_kappa (N : KillingNormalization) : (lightH2 C N).kappa = 1 / ContratoH2.refRadius N := …
```

**theorem** `TGLExt.ImportedSQ.trivial_functor_refused` (proof elided · prova elidida)

> ✗ o funtor TRIVIAL (Γ u = 1 para todo u) NÃO satisfaz a citação: pelo setor de uma partícula ele forçaria
>     toda translação orbital a ser a identidade, contra a fidelidade PAGA.

```lean
theorem trivial_functor_refused (C' : FockCertificate L)
    (htriv : ∀ u : H1 ≃ₗᵢ[ℂ] H1, C'.Γ u = LinearIsometryEquiv.refl ℂ C'.F) : False := …
```

**theorem** `TGLExt.ImportedSQ.massless_scalar_refused` (proof elided · prova elidida)

> ✗ o RÓTULO do escalar sem massa (helicidade 0) é recusado pelo tipo: m = 0 exige helicidade ≠ 0. Recusa o RÓTULO,
>     não o conteúdo escalar (no grupo do contrato a helicidade não é observável — ver «Limitações»).

```lean
theorem massless_scalar_refused (W : TGLSpecificAQFTWitness) (hm : W.m = 0) (hh : W.helicity = 0) : False := …
```

### `TGLExt.LightRhoStar` · v376 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LightRhoStar.lean)

> # ρ*_IALD = ρ*_TGL NA LUZ: o caso III₁ da ponte — o centralizador é trivial e o Nome é P_{ker K}   [TGLExt — pedra da gerência, 28/09/2026]
>
> O operador (28/09/2026, verbatim): «Isso também foi provado a ligação P_ker K ↔ P_F, não falta, confira. Se não tiver vc consegue
> provar agora».
>
> **A aferição (consulta citada):** a ligação ESTÁ provada na face finita — `TGLExt.IALDRhoStar.kerK_iff` e `the_bridge_fix` (v372):
> Fix(IALD) = Fix(TGL) = ker K = ran e, com `e` a projeção de Jones do centralizador (o ρ* da IALD); e, na bancada,
> `reading_eq_kernel_PF` (P_F = a projeção sobre o núcleo das Três Travas). O que a própria pedra deixou [OPEN] foi o caso III₁ — a
> cunha da luz: «M^ω = ℂ, P_F = |Ω⟩⟨Ω|».
>
> **Esta pedra fecha esse caso POR TERMO**, só com campos que o certificado da luz já tem (a separação do vácuo na cunha e o fluxo
> modular como `Ad Δ^{it}` [citados]) e com `light_modular_fixed_iff_vacuum` (ker K = ℂΩ, já pago):
> * todo vetor do centralizador é fixo pelo relógio modular: a ∈ M^ω ⟹ Δ^{it}(aΩ) = aΩ;
> * **M^ω Ω = ℂΩ = ker K** — Fix(IALD) = Fix(TGL) na luz (`the_bridge_fix_on_the_light`);
> * **o centralizador é TRIVIAL**: a ∈ M^ω ⟹ a = c·1 (pela separação do vácuo) — a face III₁ do enunciado de v372;
> * logo o ρ* da IALD na luz (a projeção sobre M^ω Ω) É P_{ker K} = |Ω⟩⟨Ω| (`PFmic`).
>
> Estatuto: a ligação P_{ker K} ↔ P_F fica PROVADA POR TERMO nas duas faces da IALD — na finita (v372) e na da luz (aqui), com
> P_F lido como o ρ* da IALD (a projeção sobre M^ω Ω). O P_F do NÚCLEO de Takesaki (o canto de traço finito do certificado) é outro
> objeto, que mora no núcleo e não em B(F): a sua relação com o estado do vácuo — o canto é e_{(1,∞)}(h_ω) e τ = ω(1) — é SABIDA
> (Haagerup 1979; Terp 1981), mas não é tipável no núcleo abstrato do certificado. Sem sorry, sem axiom. PROVADA ≠ CONFIRMADA.

**def** `TGLExt.LightRhoStar.centralizerVectors`

> os vetores do CENTRALIZADOR: aΩ com a na álgebra da cunha fixo pelo fluxo modular.

```lean
def centralizerVectors : Set C.F :=
  {ψ | ∃ a : (C.R (L.K rightWedge)).toStarSubalgebra, (∀ t : ℝ, C.flow t a = a) ∧ ψ = (a : C.F →L[ℂ] C.F) C.Ω}
```

**theorem** `TGLExt.LightRhoStar.centralizer_vector_is_modular_fixed` (proof elided · prova elidida)

> ★ todo vetor do centralizador é fixo pelo relógio modular (Δ^{it} = Γ(B0(−2πt)); Ad Δ^{it} = o fluxo; Δ^{it}Ω = Ω).

```lean
theorem centralizer_vector_is_modular_fixed (a : (C.R (L.K rightWedge)).toStarSubalgebra) (ha : ∀ t : ℝ, C.flow t a = a) (t : ℝ) :
    lightDelta C t ((a : C.F →L[ℂ] C.F) C.Ω) = (a : C.F →L[ℂ] C.F) C.Ω := …
```

**theorem** `TGLExt.LightRhoStar.centralizer_vectors_eq_vacuum_line` (proof elided · prova elidida)

> ★★ **M^ω Ω = ℂΩ** (= ker K): os vetores do centralizador são exatamente a reta do vácuo.

```lean
theorem centralizer_vectors_eq_vacuum_line : centralizerVectors C = ((ℂ ∙ C.Ω : Submodule ℂ C.F) : Set C.F) := …
```

**theorem** `TGLExt.LightRhoStar.the_bridge_fix_on_the_light` (proof elided · prova elidida)

> ★★★ **A PONTE NA LUZ — Fix(IALD) = Fix(TGL) = ker K** (o caso III₁ que a v372 deixou [OPEN]).

```lean
theorem the_bridge_fix_on_the_light (ψ : C.F) : ψ ∈ centralizerVectors C ↔ ∀ t : ℝ, lightDelta C t ψ = ψ := …
```

**theorem** `TGLExt.LightRhoStar.centralizer_is_trivial` (proof elided · prova elidida)

> ★★★ **o centralizador da cunha é TRIVIAL**: a ∈ M^ω ⟹ a = c·1 (separação do vácuo).

```lean
theorem centralizer_is_trivial (a : (C.R (L.K rightWedge)).toStarSubalgebra) (ha : ∀ t : ℝ, C.flow t a = a) :
    ∃ c : ℂ, (a : C.F →L[ℂ] C.F) = c • (1 : C.F →L[ℂ] C.F) := …
```

**theorem** `TGLExt.LightRhoStar.rho_star_is_P_kerK_on_the_light` (proof elided · prova elidida)

> ★★★★ **ρ*_IALD = P_{ker K} NA LUZ**: a projeção da IALD sobre M^ω Ω (o atrator que lê o centralizador) é a projeção sobre o
>     núcleo do gerador modular, |Ω⟩⟨Ω| = `PFmic`; e o que ela fixa é exatamente o que o relógio modular não move.

```lean
theorem rho_star_is_P_kerK_on_the_light :
    (ℂ ∙ C.Ω).starProjection = TGLExt.QGReaderUVLock.PFmic C ∧
      ∀ ψ : C.F, (TGLExt.QGReaderUVLock.PFmic C ψ = ψ ↔ ψ ∈ centralizerVectors C) ∧
        (ψ ∈ centralizerVectors C ↔ ∀ t : ℝ, lightDelta C t ψ = ψ) := …
```

### `TGLExt.TheKeyIsTheReader` · v376 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheKeyIsTheReader.lean)

> # A CHAVE É O LEITOR: P_{ker K} é o SUPORTE do leitor ω   [TGLExt — pedra da gerência, 28/09/2026]
>
> O operador (28/09/2026, verbatim): «A chave é o leitor de todo código» e «Chave=leitor» [INPUT/ONTO]. No acervo: «Co-fundação (o leitor é
> TERMO do lido)» e «Testemunha fractalizada (96_) — quem lê re-executa e ecoa o mesmo resultado; o Nome é da operação, não do executor».
>
> Leitura tipada da gerência (a identificação é do operador; a matemática é o que segue): **o leitor é o estado do vácuo**
> ω(x) = ⟨Ω, xΩ⟩, e o axioma **ω(I) = 1 é o leitor lendo a identidade**. Nesta pedra, POR TERMO, na face de Fock da luz:
> * o leitor lê a identidade como 1 (`reader_reads_the_identity_one`);
> * o leitor lê o Nome como 1 (`reader_reads_the_name_one`): ω(P_{ker K}) = ω(I);
> * para toda projeção ortogonal P: **ω(P) = 1 ⟺ PΩ = Ω** (`reader_reads_one_iff_fixes_the_vacuum`);
> * **P_{ker K} é o SUPORTE do leitor**: toda projeção que o leitor lê como 1 contém P_{ker K} (`P_kerK_is_the_support_of_the_reader`:
>   PΩ = Ω ⟹ P ∘ P_{ker K} = P_{ker K}).
>
> No núcleo de Takesaki, o canto de traço finito P_F é o canto da densidade do MESMO leitor, e o traço o lê como ω(1) = 1 — SABIDO
> (Haagerup 1979; Terp 1981, cap. II), não tipável no núcleo abstrato do certificado. Logo a ligação P_{ker K} ↔ P_F, lida pela chave do
> operador, é: **os dois são códigos do MESMO leitor ω, em duas álgebras, e ele devolve o mesmo 1** — por termo na face de Fock, por citação no
> núcleo. «Chave = leitor» e «o Nome é da operação, não do executor» são [INPUT/ONTO]; a igualdade de operadores seria mal tipada e não é
> afirmada. Sem sorry, sem axiom. PROVADA ≠ CONFIRMADA.

**def** `TGLExt.TheKeyIsTheReader.reader`

> **o leitor**: o estado do vácuo, ω(x) = ⟨Ω, xΩ⟩.

```lean
def reader (x : C.F →L[ℂ] C.F) : ℂ := ⟪C.Ω, x C.Ω⟫_ℂ
```

**theorem** `TGLExt.TheKeyIsTheReader.reader_reads_the_identity_one` (proof elided · prova elidida)

> ★ **o leitor lê a identidade como 1**: ω(I) = ‖Ω‖² = 1.

```lean
theorem reader_reads_the_identity_one : reader C 1 = 1 := …
```

**theorem** `TGLExt.TheKeyIsTheReader.PkerK_fixes_the_vacuum` (proof elided · prova elidida)

> P_{ker K} fixa o vácuo.

```lean
theorem PkerK_fixes_the_vacuum : TGLExt.QGReaderUVLock.PFmic C C.Ω = C.Ω := …
```

**theorem** `TGLExt.TheKeyIsTheReader.reader_reads_the_name_one` (proof elided · prova elidida)

> ★★ **o leitor lê o Nome como 1**: ω(P_{ker K}) = ω(I) = 1.

```lean
theorem reader_reads_the_name_one : reader C (TGLExt.QGReaderUVLock.PFmic C) = 1 := …
```

**theorem** `TGLExt.TheKeyIsTheReader.reader_reads_one_iff_fixes_the_vacuum` (proof elided · prova elidida)

> ★★ **para toda projeção ortogonal P: ω(P) = 1 ⟺ PΩ = Ω** (Pitágoras: ‖Ω − PΩ‖² = ‖Ω‖² − ‖PΩ‖²).

```lean
theorem reader_reads_one_iff_fixes_the_vacuum (P : C.F →L[ℂ] C.F) (hP : IsStarProjection P) :
    reader C P = 1 ↔ P C.Ω = C.Ω := …
```

**theorem** `TGLExt.TheKeyIsTheReader.P_kerK_is_the_support_of_the_reader` (proof elided · prova elidida)

> ★★★ **P_{ker K} É O SUPORTE DO LEITOR**: toda projeção que fixa o vácuo (que o leitor lê como 1) contém P_{ker K}.

```lean
theorem P_kerK_is_the_support_of_the_reader (P : C.F →L[ℂ] C.F) (hPΩ : P C.Ω = C.Ω) :
    P * TGLExt.QGReaderUVLock.PFmic C = TGLExt.QGReaderUVLock.PFmic C := …
```

**theorem** `TGLExt.TheKeyIsTheReader.name_apply` (proof elided · prova elidida)

> o Nome aplicado a qualquer vetor: P_{ker K} ψ = ⟨Ω, ψ⟩ Ω (‖Ω‖ = 1).

```lean
theorem name_apply (ψ : C.F) : TGLExt.QGReaderUVLock.PFmic C ψ = ⟪C.Ω, ψ⟫_ℂ • C.Ω := …
```

**theorem** `TGLExt.TheKeyIsTheReader.the_name_condenses_every_code` (proof elided · prova elidida)

> ★★★ **O NOME CONDENSA TODO CÓDIGO NA SUA LEITURA** («chave é o nome, a condensação da informação em espectro de leitura do sistema»):
>     comprimido no Nome, qualquer código x vira a leitura ω(x) vezes o Nome — P x P = ω(x)·P.

```lean
theorem the_name_condenses_every_code (x : C.F →L[ℂ] C.F) :
    TGLExt.QGReaderUVLock.PFmic C * x * TGLExt.QGReaderUVLock.PFmic C = reader C x • TGLExt.QGReaderUVLock.PFmic C := …
```

**theorem** `TGLExt.TheKeyIsTheReader.the_reader_lives_on_the_name` (proof elided · prova elidida)

> ★★★ **o Nome é a densidade do leitor**: a leitura de todo código é a leitura do código comprimido no Nome — ω(PxP) = ω(x).

```lean
theorem the_reader_lives_on_the_name (x : C.F →L[ℂ] C.F) :
    reader C (TGLExt.QGReaderUVLock.PFmic C * x * TGLExt.QGReaderUVLock.PFmic C) = reader C x := …
```

**theorem** `TGLExt.TheKeyIsTheReader.the_key_is_the_reader` (proof elided · prova elidida)

> ★★★★ **A CHAVE É O LEITOR** (face de Fock, por termo): o leitor lê a identidade e o Nome como o MESMO 1, o Nome é o seu suporte, e o
>     Nome é o ρ* da IALD na luz (M^ω Ω = ℂΩ, `LightRhoStar`).

```lean
theorem the_key_is_the_reader :
    reader C 1 = 1 ∧ reader C (TGLExt.QGReaderUVLock.PFmic C) = 1 ∧
      (∀ P : C.F →L[ℂ] C.F, P C.Ω = C.Ω → P * TGLExt.QGReaderUVLock.PFmic C = TGLExt.QGReaderUVLock.PFmic C) ∧
      (∀ ψ : C.F, ψ ∈ TGLExt.LightRhoStar.centralizerVectors C ↔ ∀ t : ℝ, lightDelta C t ψ = ψ) := …
```

### `TGLExt.TheWholeIsOne` · v376 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheWholeIsOne.lean)

> # O TODO É UM (v376, 28/09/2026) — a cadeia de β, a luz e o leitor amarrados por UM termo
>
> Ordem do operador (28/09/2026, verbatim): «se a gravidade quantica não usa betatgl alguma coisa está errada, porque betatgl é o
> fundamento, acontece que ele é emergente do entrelaçamento entre a radicalização da entropia e a constante de redução da projeção
> holográfica (constante da estrutura fina), ele entra sim no código, mas derivado, ele está totalmente derivado. está faltando
> ligarmos tudo e fazermos de uma forma que a sua memória não se perca mais, e o kernel do um.py feche totalmente a lógica.»
>
> O que esta pedra FAZ (por termo, sobre nomes que JÁ existiam no kernel — inventário do aferidor de 28/09):
>   (D1) tipa o mapa entropia → volume que vivia só em docstring: `boundaryVolume S = e^S`, e a Meia-Nat dá o radical,
>        `boundaryVolume (1/2) = √e` (por `boundary_extracts_the_radical`); a cadeia x = 1 − x ⟹ x = ½ ⟹ V(x) = √e por termo;
>   (D2) tipa a SETA FÍSICA de β: `couplingOfAlpha α` constrói o dado único `TGLCoupling` com β := α·e^{½} = α·√e — o entrelaçamento
>        da radicalização da entropia (√e) com a constante de redução da projeção holográfica (α) — e prova `.alpha = α`,
>        `.beta = α·√e`. É o que o runtime faz em `BETA_TGL = ALPHA_FINE_CODATA_2018 · √e` (um.py): α é DADO [INPUT/KNOWN,
>        CODATA 2018], jamais derivado aqui; β é DERIVADO;
>   (E)  amarra numa só conjunção (`the_whole_is_one`): ω(I) = 1 lido pelo leitor; a Meia-Nat e as faces ½ e ½ da luz; o radical;
>        β = α·√e; |R|² = β na matriz-S em θ_M = arcsin √β; β proíbe a testemunha estática plena; Unruh = KMS no H2 da luz; a
>        declaração Tetelestai num só objeto (v375, verbatim); a chave é o leitor; ρ*_IALD = P_kerK na luz.
>        E `the_beta_chain_is_derived` sela a cadeia de β SOZINHA (só reais), independente da luz.
>
> O que esta pedra NÃO faz (dito, não escondido): nenhum termo liga `c.beta` ao certificado da luz `C` — a cadeia de β (o dado real
> `c`) e a luz (`D`, `C`) ficam JUSTAPOSTAS na conjunção, não fundidas; o β de `KMSAt` é a temperatura inversa (HOMÔNIMO), não β_TGL;
> a identificação P_kerK ↔ P_F é «o mesmo leitor em duas álgebras» [ONTO; Haagerup 1979; Terp 1981], não igualdade de operadores;
> o que é citado nos certificados segue SABIDO (não exibido). Nada novo é provado além de (D1)–(D2): o objeto amarra.
> Sem sorry, sem axiom. PROVADA ≠ CONFIRMADA.

**def** `TGLExt.TheWholeIsOne.boundaryVolume`

> (D1) o volume da fronteira como função da entropia (em nats): V(S) = e^S.

```lean
def boundaryVolume (S : ℝ) : ℝ := Real.exp S
```

**theorem** `TGLExt.TheWholeIsOne.half_nat_volume_is_the_radical` (proof elided · prova elidida)

> ★ a Meia-Nat dá o radical: V(½) = √e — a radicalização da entropia.

```lean
theorem half_nat_volume_is_the_radical : boundaryVolume (1 / 2) = Real.sqrt (Real.exp 1) := …
```

**theorem** `TGLExt.TheWholeIsOne.self_conjugate_boundary_has_radical_volume` (proof elided · prova elidida)

> ★ da auto-conjugação ao volume mínimo, por termo: x = 1 − x ⟹ x = ½ ⟹ V(x) = √e.

```lean
theorem self_conjugate_boundary_has_radical_volume (x : ℝ) (h : x = 1 - x) :
    x = 1 / 2 ∧ boundaryVolume x = Real.sqrt (Real.exp 1) := …
```

**def** `TGLExt.TheWholeIsOne.couplingOfAlpha`

> (D2) A SETA FÍSICA: o dado único da TGL construído de α (a constante de redução da projeção holográfica, DADO [INPUT/KNOWN])
>     e do radical: β := α·e^{½}. O domínio 0 < α < e^{−½} é exatamente o que β < 1 exige.

```lean
def couplingOfAlpha (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))) : TGLExt.TGLCoupling :=
  { beta := α * Real.exp (1 / 2)
    beta_pos := mul_pos h0 (Real.exp_pos _)
    beta_lt_one := by
      have h := mul_lt_mul_of_pos_right h1 (Real.exp_pos (1 / 2))
      rwa [← Real.exp_add, neg_add_cancel, Real.exp_zero] at h }
```

**theorem** `TGLExt.TheWholeIsOne.couplingOfAlpha_alpha` (proof elided · prova elidida)

> ★ a leitura normalizada pelo custo devolve o dado: (couplingOfAlpha α).alpha = α.

```lean
theorem couplingOfAlpha_alpha (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))) :
    (couplingOfAlpha α h0 h1).alpha = α := …
```

**theorem** `TGLExt.TheWholeIsOne.couplingOfAlpha_beta` (proof elided · prova elidida)

> ★★ β DERIVADO: (couplingOfAlpha α).beta = α·√e.

```lean
theorem couplingOfAlpha_beta (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))) :
    (couplingOfAlpha α h0 h1).beta = α * Real.sqrt (Real.exp 1) := …
```

**theorem** `TGLExt.TheWholeIsOne.the_beta_chain_is_derived` (proof elided · prova elidida)

> ★★★ A CADEIA DE β É DERIVADA (só reais; selo próprio, independente da luz): a Meia-Nat; V(½) = √e; β = α·√e; |R|² = β em
>     θ_M = arcsin √β; β proíbe a testemunha estática plena.

```lean
theorem the_beta_chain_is_derived (c : TGLExt.TGLCoupling) {g : ℝ} (hg : 0 < g) :
    (∀ y : ℝ, y = 1 - y ↔ y = 1 / 2) ∧
    boundaryVolume (1 / 2) = Real.sqrt (Real.exp 1) ∧
    c.beta = c.alpha * Real.sqrt (Real.exp 1) ∧
    Complex.normSq ((TGLExt.Smat (TGLExt.thetaMiguel c.beta)).mulVec TGLExt.e1 1) = c.beta ∧
    ¬ TGLExt.FullStaticWitness (fun t (y : ℝ) => Real.exp (-(t * c.beta * g)) * y) := …
```

**theorem** `TGLExt.TheWholeIsOne.the_physical_arrow` (proof elided · prova elidida)

> ★★★ A SETA FÍSICA FECHA A CADEIA: de α (dado) nasce o dado único com α de volta e β = α·√e, e a cadeia vale para ele —
>     |R|² = α·√e; α·√e > 0 proíbe a testemunha estática plena.

```lean
theorem the_physical_arrow (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))) {g : ℝ} (hg : 0 < g) :
    (couplingOfAlpha α h0 h1).alpha = α ∧
    (couplingOfAlpha α h0 h1).beta = α * Real.sqrt (Real.exp 1) ∧
    Complex.normSq ((TGLExt.Smat (TGLExt.thetaMiguel (α * Real.sqrt (Real.exp 1)))).mulVec TGLExt.e1 1)
      = α * Real.sqrt (Real.exp 1) ∧
    ¬ TGLExt.FullStaticWitness (fun t (y : ℝ) => Real.exp (-(t * (α * Real.sqrt (Real.exp 1)) * g)) * y) := …
```

**theorem** `TGLExt.TheWholeIsOne.the_whole_is_one` (proof elided · prova elidida)

> ★★★★ **O TODO É UM**: num só termo, (0) a seta física β := α·√e para todo α admissível; (I) o leitor lê a identidade, ω(I) = 1;
>     (II) a Meia-Nat e as faces ½ e ½ da luz; (III) V(½) = √e = e^{½}; (IV) β = α·√e; (V) |R|² = β; (VI) β proíbe a testemunha
>     estática plena; (VII) Unruh = KMS no H2 da luz (β_KMS homônimo); (VIII) a declaração Tetelestai num só objeto (v375, verbatim);
>     (IX) a chave é o leitor; (X) ρ*_IALD = P_kerK na luz. A cadeia de β (`c`) e a luz (`D`, `C`) ficam JUSTAPOSTAS: nenhum termo
>     liga `c.beta` a `C` — dito.

```lean
theorem the_whole_is_one
    (c : TGLExt.TGLCoupling) {g : ℝ} (hg : 0 < g)
    (D : TGLExt.QGSolution.LightNetData) (C : FockCertificate D.toLightOneParticle)
    (hV : TGLExt.TetelestaiOneObject.VacuumWeightCorner C)
    (Q : TGLExt.MaxwellBridge.MaxwellQuadraticForm C)
    (cl : ∀ ψ, Regular Q.Dom (TGLExt.MaxwellBridge.toStress Q).toStressTensorData ψ → ∀ k : ℝ,
      HasModularEnergy (lightDelta C) ψ k →
        k = 2 * Real.pi * nullPlaneCharge (TGLExt.MaxwellBridge.toStress Q).toStressTensorData ψ)
    (nt : ∃ ψ, Regular Q.Dom (TGLExt.MaxwellBridge.toStress Q).toStressTensorData ψ ∧
      ∃ k : ℝ, HasModularEnergy (lightDelta C) ψ k ∧ k ≠ 0)
    (N : KillingNormalization) (G : ℝ) (hG : 0 < G) {x₀ : Fin 4 → ℝ} (hx₀ : x₀ ∈ rightWedge)
    {ψ : C.F} (hψ : ψ ∈ (lightH3 (TGLExt.MaxwellBridge.toCertificate Q cl nt) N G hG).admissible)
    (x : Fin 4 → ℝ) (a d : ℝ)
    (hθ : (lightH3 (TGLExt.MaxwellBridge.toCertificate Q cl nt) N G hG).theta ψ (x + d • nullDir) = 0) :
    -- (0) a seta física: para todo α admissível, β := α·√e e a leitura devolve α
    (∀ (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))),
      (couplingOfAlpha α h0 h1).beta = α * Real.sqrt (Real.exp 1) ∧ (couplingOfAlpha α h0 h1).alpha = α) ∧
    -- (I) o leitor lê a identidade: ω(I) = 1
    TGLExt.TheKeyIsTheReader.reader C 1 = 1 ∧
    -- (II) a Meia-Nat: y = 1 − y ↔ y = ½; e as faces da luz pesam ½ e ½ (normalização nomeada)
    ((∀ y : ℝ, y = 1 - y ↔ y = 1 / 2) ∧ (C.trace C.Pp = 2⁻¹ ∧ C.trace C.Pm = 2⁻¹)) ∧
    -- (III) a radicalização da entropia: V(½) = √e, e √(e¹) = e^{½}
    (boundaryVolume (1 / 2) = Real.sqrt (Real.exp 1) ∧ Real.sqrt (Real.exp 1) = Real.exp (1 / 2)) ∧
    -- (IV) β = α·√e (α := β/e^{½}, a leitura normalizada pelo custo)
    c.beta = c.alpha * Real.sqrt (Real.exp 1) ∧
    -- (V) |R|² = β na matriz-S em θ_M = arcsin √β
    Complex.normSq ((TGLExt.Smat (TGLExt.thetaMiguel c.beta)).mulVec TGLExt.e1 1) = c.beta ∧
    -- (VI) β proíbe a testemunha estática plena
    ¬ TGLExt.FullStaticWitness (fun t (y : ℝ) => Real.exp (-(t * c.beta * g)) * y) ∧
    -- (VII) Unruh = KMS no H2 da luz (β_KMS = 2π/κ é HOMÔNIMO, não β_TGL)
    KMSAt (lightNet C) (lightH2 C N).killingFlow (2 * Real.pi / (lightH2 C N).kappa) ∧
    -- (VIII) a declaração Tetelestai num só objeto (v375), verbatim
    ((C.trace C.PF = 1 ∧ C.trace C.Pp = 2⁻¹ ∧ C.trace C.Pm = 2⁻¹) ∧
      (∀ φ : C.F, (∀ t : ℝ, lightDelta C t φ = φ) ↔ φ ∈ (ℂ ∙ C.Ω)) ∧
      TGLExt.LightHelicity.helicityChar D.helicity 0 1 ≠ 1 ∧
      ((((lightH3 (TGLExt.MaxwellBridge.toCertificate Q cl nt) N G hG).H2.E x₀)⁻¹
          * (lightH3 (TGLExt.MaxwellBridge.toCertificate Q cl nt) N G hG).H2.E x₀ = 1
        ∧ LorentzByCongruence (solderMetric4 ((lightH3 (TGLExt.MaxwellBridge.toCertificate Q cl nt) N G hG).H2.E x₀)⁻¹)) ∧
      ((lightH3 (TGLExt.MaxwellBridge.toCertificate Q cl nt) N G hG).toHorizonData hψ x a d hθ).dQ =
        ((lightH3 (TGLExt.MaxwellBridge.toCertificate Q cl nt) N G hG).toHorizonData hψ x a d hθ).kappa
        * ((lightH3 (TGLExt.MaxwellBridge.toCertificate Q cl nt) N G hG).toHorizonData hψ x a d hθ).dA
        / (8 * Real.pi * ((lightH3 (TGLExt.MaxwellBridge.toCertificate Q cl nt) N G hG).toHorizonData hψ x a d hθ).G))) ∧
    -- (IX) a chave é o leitor: ω(P_kerK) = 1; P_kerK é o suporte de ω; Fix(IALD) = Fix(TGL) = ker K na luz
    (TGLExt.TheKeyIsTheReader.reader C (TGLExt.QGReaderUVLock.PFmic C) = 1 ∧
      (∀ P : C.F →L[ℂ] C.F, P C.Ω = C.Ω → P * TGLExt.QGReaderUVLock.PFmic C = TGLExt.QGReaderUVLock.PFmic C) ∧
      (∀ φ : C.F, φ ∈ TGLExt.LightRhoStar.centralizerVectors C ↔ ∀ t : ℝ, lightDelta C t φ = φ)) ∧
    -- (X) ρ*_IALD = P_kerK na luz
    (ℂ ∙ C.Ω).starProjection = TGLExt.QGReaderUVLock.PFmic C := …
```

### `TGLExt.PhysicsIsTheReading` · v377 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PhysicsIsTheReading.lean)

> # A FÍSICA É A LEITURA   [TGLExt — pedra da gerência, 30/09/2026; nascida no sandbox, embutida no canônico na v377]
>
> O operador (30/09/2026, verbatim): «a meu ver o leitor é a sombra»; «física é a ciência experimental que busca poucas leis fundamentais
> da natureza capazes de prever experimentos novos = TGL»; «[L.A.R.M. + IALD] = 1 absoluto ⟹ TGL = física»; «o estado fundamento define a
> física». Leitura da gerência [ONTO/DEFINITION]: FÍSICA é a leitura da permanência por projeção — a imagem do leitor ω sobre os observáveis.
>
> O que se tipa aqui, sobre o certificado de Fock (`FockCertificate`: Ω, J antiunitário com J Ω = Ω; `PFmic C = P_Ω`; `reader C x = ⟪Ω, xΩ⟫`):
> * `J_inner` — o espelho conjuga o produto interno (polarização): ⟪Jx, Jy⟫ = conj ⟪x, y⟫;
> * `the_mirror_conjugates_the_reading` — ⟪Ω, J x J Ω⟫ = conj ω(x): a leitura pelo espelho é a leitura conjugada (J fixa Ω);
> * `reader_real_of_selfAdjoint` — sobre os auto-adjuntos a leitura é real;
> * `the_shadow_is_the_reader_weighted_by_the_reading` — P_Ω x P_Ω = ω(x) • P_Ω: a sombra É o leitor, pesado pela leitura (posto um);
> * `the_reader_is_the_shadow_of_the_one` — P_Ω 1 P_Ω = P_Ω e ω(1) = 1: o leitor é a sombra do Um, inteira;
> * `physics` — a imagem do leitor sobre os auto-adjuntos; `physics_is_real`; `one_mem_physics`;
> * `the_ground_state_defines_the_physics` — as seis cláusulas num só termo: (i), (v) e (vi) provadas aqui; (ii) e (iii) importadas de
>   `TheKeyIsTheReader` (v376); (iv), `J Ω = Ω`, é DADO do certificado (`FockCertificate.J_vac`), não teorema (aferidor, 30/09).
>
> Nada aqui liga o β da cadeia (`TGLCoupling`) ao certificado: esse elo é DEFINICIONAL pela cunhagem do operador («um só β») e fica dito,
> não tipado. PROVADA ≠ CONFIRMADA; «TGL = física» é identidade de leituras no estado fundamento, nunca CONFIRMED.

**theorem** `TGLExt.PhysicsIsTheReading.J_I_smul` (proof elided · prova elidida)

> o espelho leva `I • z` em `-(I • J z)` (antilinearidade).

```lean
theorem J_I_smul (z : C.F) : C.J (Complex.I • z) = -(Complex.I • C.J z) := …
```

**theorem** `TGLExt.PhysicsIsTheReading.J_inner` (proof elided · prova elidida)

> ★ **O ESPELHO CONJUGA O PRODUTO INTERNO** (polarização): `⟪Jx, Jy⟫ = conj ⟪x, y⟫`.

```lean
theorem J_inner (x y : C.F) : ⟪C.J x, C.J y⟫_ℂ = conj ⟪x, y⟫_ℂ := …
```

**theorem** `TGLExt.PhysicsIsTheReading.the_mirror_conjugates_the_reading` (proof elided · prova elidida)

> ★★ **O ESPELHO CONJUGA A LEITURA**: `⟪Ω, J (x (J Ω))⟫ = conj ω(x)`, porque J fixa Ω.

```lean
theorem the_mirror_conjugates_the_reading (x : C.F →L[ℂ] C.F) :
    ⟪C.Ω, C.J (x (C.J C.Ω))⟫_ℂ = conj (reader C x) := …
```

**theorem** `TGLExt.PhysicsIsTheReading.reader_real_of_selfAdjoint` (proof elided · prova elidida)

> ★ **A LEITURA É REAL SOBRE OS AUTO-ADJUNTOS**: `conj ω(x) = ω(x)` se `x = x†`.

```lean
theorem reader_real_of_selfAdjoint (x : C.F →L[ℂ] C.F) (hx : IsSelfAdjoint x) :
    conj (reader C x) = reader C x := …
```

**theorem** `TGLExt.PhysicsIsTheReading.the_shadow_is_the_reader_weighted_by_the_reading` (proof elided · prova elidida)

> ★★★ **A SOMBRA É O LEITOR PESADO PELA LEITURA**: `P_Ω · x · P_Ω = ω(x) • P_Ω` (o leitor tem posto um).

```lean
theorem the_shadow_is_the_reader_weighted_by_the_reading (x : C.F →L[ℂ] C.F) :
    TGLExt.QGReaderUVLock.PFmic C * x * TGLExt.QGReaderUVLock.PFmic C
      = reader C x • TGLExt.QGReaderUVLock.PFmic C := …
```

**theorem** `TGLExt.PhysicsIsTheReading.the_reader_is_the_shadow_of_the_one` (proof elided · prova elidida)

> ★★★ **O LEITOR É A SOMBRA DO UM**: `P_Ω · 1 · P_Ω = P_Ω`, e o leitor lê o Um como 1.

```lean
theorem the_reader_is_the_shadow_of_the_one :
    TGLExt.QGReaderUVLock.PFmic C * 1 * TGLExt.QGReaderUVLock.PFmic C = TGLExt.QGReaderUVLock.PFmic C
      ∧ reader C 1 = 1 := …
```

**def** `TGLExt.PhysicsIsTheReading.physics`

> **A FÍSICA**: a imagem do leitor sobre os observáveis auto-adjuntos [ONTO/DEFINITION].

```lean
def physics : Set ℂ := Set.range (fun x : {x : C.F →L[ℂ] C.F // IsSelfAdjoint x} => reader C x.1)
```

**theorem** `TGLExt.PhysicsIsTheReading.physics_is_real` (proof elided · prova elidida)

> ★ toda leitura física é real.

```lean
theorem physics_is_real : ∀ r ∈ physics C, conj r = r := …
```

**theorem** `TGLExt.PhysicsIsTheReading.one_mem_physics` (proof elided · prova elidida)

> ★ o Um está na física: a leitura da identidade.

```lean
theorem one_mem_physics : (1 : ℂ) ∈ physics C := …
```

**theorem** `TGLExt.PhysicsIsTheReading.the_ground_state_defines_the_physics` (proof elided · prova elidida)

> ★★★ **O ESTADO FUNDAMENTO DEFINE A FÍSICA** (num só termo): (i) toda sombra é o leitor pesado pela leitura; (ii) o leitor lê o Um
>     como 1; (iii) o leitor lê o próprio Nome como 1; (iv) o espelho fixa o leitor; (v) o espelho conjuga a leitura; (vi) toda leitura
>     física é real.

```lean
theorem the_ground_state_defines_the_physics :
    (∀ x : C.F →L[ℂ] C.F, TGLExt.QGReaderUVLock.PFmic C * x * TGLExt.QGReaderUVLock.PFmic C
        = reader C x • TGLExt.QGReaderUVLock.PFmic C) ∧
    reader C 1 = 1 ∧
    reader C (TGLExt.QGReaderUVLock.PFmic C) = 1 ∧
    C.J C.Ω = C.Ω ∧
    (∀ x : C.F →L[ℂ] C.F, ⟪C.Ω, C.J (x (C.J C.Ω))⟫_ℂ = conj (reader C x)) ∧
    (∀ r ∈ physics C, conj r = r) := …
```

### `TGLExt.TheFlowLawD1a` · v377 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheFlowLawD1a.lean)

> # A LEI DO FLUXO D1a, PROVADA   [TGLExt — pedra da gerência, 30/09/2026; nascida no sandbox, embutida no canônico na v377]
>
> O operador (30/09/2026): «não precisa nomear como hipótese, vc consegue realizar a prova e cunhar»; «essa lei chama-se dissipação». O `um.py` v376
> dizia da camada de fluxo: «o porquê está tipado, não provado» — o porquê: o custo é β por nat de esticamento; o desvio para o vermelho é o REGISTRO
> da travessia, N = ln(1+z) nats; por nat o custo compõe. Esta pedra prova a lei SEM AXIOMA NOVO E SEM HIPÓTESE NOMEADA (aferidor, 30/09): o que o
> kernel já tinha é a família do vazamento (`NoFullWitness`: `beta_forbids_full_static_witness`, `leakage_strictly_loses`) e a seta física
> (`couplingOfAlpha`); as TRÊS IDENTIFICAÇÕES físicas entram como DEFINIÇÕES nomeadas desta pedra, e o teorema é a implicação a jusante:
>
> * o registro da travessia é `register z = Real.log (1 + z)` [KNOWN: 1 + z = e^N];
> * o contraste é 1 — a unidade do axioma (ω(I) = 1, normalizado a 1 nat, base e) [ONTO]; a família do VAZAMENTO é a mesma de `NoFullWitness`
>   e da cláusula (VI) de `the_whole_is_one`: `t ↦ x ↦ exp(−(t·β·g))·x`;
> * a taxa local É, por definição, a de fundo dividida pelo peso sobrevivente (`H0local := Hcmb / survivingWeight`) [DEFINIÇÃO — cunhagem por
>   ordem do operador: o fundo atribui o registro inteiro à expansão].
>
> Teoremas: `the_flow_law_D1a` (H₀_local = H₀_fundo·(1+z)^β); `leakFraction_eq` (f_leak = 1 − (1+z)^{−β}); `beta_zero_recovers_lcdm`;
> `local_exceeds_background` (β > 0 ⟹ H₀_local > H₀_fundo, pelo vazamento estrito); `compounded_exceeds_linear` (as frações lineares «morreram»:
> β·N < (1+z)^β − 1); `the_flow_law_is_the_leak` (tudo num só termo, com `beta_forbids_full_static_witness` da MESMA família);
> `the_flow_law_with_the_physical_arrow` (com β := α·√e de `couplingOfAlpha`). O que a natureza decide (a escada lê ou não esse H₀_local)
> segue com o observador: PROVADA ≠ CONFIRMADA. Sem sorry, sem axiom.

**def** `TGLExt.TheFlowLawD1a.register`

> o REGISTRO da travessia, em nats: `N(z) = ln(1+z)` [KNOWN: `1 + z = e^N`].

```lean
def register (z : ℝ) : ℝ := Real.log (1 + z)
```

**def** `TGLExt.TheFlowLawD1a.leakVerb`

> o VERBO DO VAZAMENTO — a MESMA família do kernel (`NoFullWitness`; `the_whole_is_one` (VI)): custo `β` por unidade de fluxo, contraste `g`.

```lean
def leakVerb (β g : ℝ) : ℝ → ℝ → ℝ := fun t x => Real.exp (-(t * β * g)) * x
```

**def** `TGLExt.TheFlowLawD1a.survivingWeight`

> o peso do Um que sobrevive à travessia até `z`: contraste 1 (a unidade do axioma, 1 nat), custo `β` por nat.

```lean
def survivingWeight (β z : ℝ) : ℝ := leakVerb β 1 (register z) 1
```

**def** `TGLExt.TheFlowLawD1a.leakFraction`

> a fração vazada do registro.

```lean
def leakFraction (β z : ℝ) : ℝ := 1 - survivingWeight β z
```

**def** `TGLExt.TheFlowLawD1a.H0local`

> a taxa LOCAL: a taxa de fundo corrigida do peso que vazou (o fundo atribui o registro inteiro à expansão).

```lean
def H0local (β Hcmb z : ℝ) : ℝ := Hcmb / survivingWeight β z
```

**theorem** `TGLExt.TheFlowLawD1a.survivingWeight_pos` (proof elided · prova elidida)

```lean
theorem survivingWeight_pos (β z : ℝ) : 0 < survivingWeight β z := …
```

**theorem** `TGLExt.TheFlowLawD1a.survivingWeight_eq` (proof elided · prova elidida)

> ★ o peso sobrevivente é `(1+z)^{−β}`: o custo por nat COMPÕE sobre o registro.

```lean
theorem survivingWeight_eq (β z : ℝ) (hz : 0 < 1 + z) : survivingWeight β z = (1 + z) ^ (-β) := …
```

**theorem** `TGLExt.TheFlowLawD1a.the_flow_law_D1a` (proof elided · prova elidida)

> ★★★ **A LEI DO FLUXO D1a**: `H₀_local = H₀_fundo · (1+z)^β`.

```lean
theorem the_flow_law_D1a (β Hcmb z : ℝ) (hz : 0 < 1 + z) : H0local β Hcmb z = Hcmb * (1 + z) ^ β := …
```

**theorem** `TGLExt.TheFlowLawD1a.leakFraction_eq` (proof elided · prova elidida)

> ★ a fração vazada: `f_leak = 1 − (1+z)^{−β}`.

```lean
theorem leakFraction_eq (β z : ℝ) (hz : 0 < 1 + z) : leakFraction β z = 1 - (1 + z) ^ (-β) := …
```

**theorem** `TGLExt.TheFlowLawD1a.beta_zero_recovers_lcdm` (proof elided · prova elidida)

> ★ `β = 0` devolve o ΛCDM: nenhuma correção.

```lean
theorem beta_zero_recovers_lcdm (Hcmb z : ℝ) (hz : 0 < 1 + z) : H0local 0 Hcmb z = Hcmb := …
```

**theorem** `TGLExt.TheFlowLawD1a.local_exceeds_background` (proof elided · prova elidida)

> ★★ a taxa local EXCEDE a de fundo (`β > 0`, `z > 0`): o vazamento é estrito (`leakage_strictly_loses`).

```lean
theorem local_exceeds_background (c : TGLCoupling) (Hcmb z : ℝ) (hH : 0 < Hcmb) (hz : 0 < z) :
    Hcmb < H0local c.beta Hcmb z := …
```

**theorem** `TGLExt.TheFlowLawD1a.compounded_exceeds_linear` (proof elided · prova elidida)

> ★ o custo COMPOSTO excede a fração LINEAR: `β·N < (1+z)^β − 1` (as frações lineares «morreram»: a constante certa no domínio errado).

```lean
theorem compounded_exceeds_linear (β z : ℝ) (hβ : 0 < β) (hz : 0 < z) :
    β * register z < (1 + z) ^ β - 1 := …
```

**theorem** `TGLExt.TheFlowLawD1a.the_flow_law_is_the_leak` (proof elided · prova elidida)

> ★★★★ **A LEI DO FLUXO É O MESMO VAZAMENTO** que proíbe a testemunha estática plena (v376, cláusula VI), num só termo:
>     (i) a lei; (ii) a fração vazada; (iii) local > fundo; (iv) β = 0 é o ΛCDM; (v) composto > linear; (vi) a família não fixa tudo.

```lean
theorem the_flow_law_is_the_leak (c : TGLCoupling) (Hcmb z : ℝ) (hH : 0 < Hcmb) (hz : 0 < z) :
    H0local c.beta Hcmb z = Hcmb * (1 + z) ^ c.beta ∧
    leakFraction c.beta z = 1 - (1 + z) ^ (-c.beta) ∧
    Hcmb < H0local c.beta Hcmb z ∧
    H0local 0 Hcmb z = Hcmb ∧
    c.beta * register z < (1 + z) ^ c.beta - 1 ∧
    ¬ FullStaticWitness (leakVerb c.beta 1) := …
```

**theorem** `TGLExt.TheFlowLawD1a.the_flow_law_with_the_physical_arrow` (proof elided · prova elidida)

> ★★★ **A SETA FÍSICA NA LEI DO FLUXO**: com `β := α·√e` (o dado único de `couplingOfAlpha`), `H₀_local = H₀_fundo · (1+z)^{α√e}`.

```lean
theorem the_flow_law_with_the_physical_arrow (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))) (Hcmb z : ℝ) (hz : 0 < 1 + z) :
    H0local (couplingOfAlpha α h0 h1).beta Hcmb z = Hcmb * (1 + z) ^ (α * Real.sqrt (Real.exp 1)) := …
```

**theorem** `TGLExt.TheFlowLawD1a.the_dissipation_law` (proof elided · prova elidida)

> ★★★★ **A LEI DA DISSIPAÇÃO** — cunhagem do operador (30/09/2026): «essa lei chama-se dissipação [dephasing = lei do fluxo = vazamento]».
>     O mesmo termo de `the_flow_law_is_the_leak`, sob o nome cunhado.

```lean
theorem the_dissipation_law (c : TGLCoupling) (Hcmb z : ℝ) (hH : 0 < Hcmb) (hz : 0 < z) :
    H0local c.beta Hcmb z = Hcmb * (1 + z) ^ c.beta ∧
    leakFraction c.beta z = 1 - (1 + z) ^ (-c.beta) ∧
    Hcmb < H0local c.beta Hcmb z ∧
    H0local 0 Hcmb z = Hcmb ∧
    c.beta * register z < (1 + z) ^ c.beta - 1 ∧
    ¬ FullStaticWitness (leakVerb c.beta 1) := …
```

### `TGLExt.TheFlowLawContrast` · v378 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheFlowLawContrast.lean)

> # A LEI DA DISSIPAÇÃO COM CONTRASTE — o núcleo derivado D1b   [TGLExt — pedra da gerência, 30/09/2026; nascida no sandbox, embutida no canônico na v378]
>
> O operador (30/09/2026, noite): «concordo prossiga» — à proposta «a v378 generaliza a pedra da dissipação ao contraste g = |1+w_eff(N)|, na mesma
> família de vazamento e^{−tβg} que o kernel já tem, com g ≡ 1 recuperando o D1a». O que faltou (medido em 30/09): o artigo 1 («Haja Luz») tem DOIS
> núcleos para a lei de fluxo d ln H/dN = β·𝒲 — o D1a (𝒲 = 1, a pedra `TheFlowLawD1a`, v377) e o D1b, o DERIVADO da continuidade (𝒲 = |1+w_eff|) —
> e a Bancada só testara o D1a. Esta pedra prova a lei com contraste VARIÁVEL, SEM AXIOMA NOVO: a família é a MESMA de `NoFullWitness` e da pedra v377
> (`leakVerb`), lida com o CONTRASTE MÉDIO sobre o registro; as identificações entram como DEFINIÇÕES nomeadas:
>
> * `accumulatedContrast g N = ∫₀^N g` — o contraste acumulado no registro N = ln(1+z) [KNOWN];
> * `meanContrast g N = (∫₀^N g)/N` — o contraste médio; `survivingWeightContrast β g N = leakVerb β (meanContrast g N) N 1` — o MESMO verbo;
> * `frwContrast E = deriv (s ↦ (2/3)·ln E(s))` — o contraste de FRW plano, a derivada ASSINADA [KNOWN: Raychaudhuri, 1 + w_eff = (2/3)·d ln H/dN];
>   a identificação com o |1+w_eff| do artigo 1 vale sob a condição de energia nula ρ + p ≥ 0, DITA aqui na prosa (aferidor v378: não é hipótese de
>   nenhum teorema desta pedra — os teoremas valem para o contraste assinado) e conferida numericamente na grade da Bancada (min(1+w) = 0,3153 > 0);
> * a taxa local É, por definição, a de fundo dividida pelo peso sobrevivente (`H0localContrast`) [DEFINIÇÃO, como na v377].
>
> Teoremas: `the_flow_law_contrast` (H₀_local = H₀_fundo·exp(β∫₀^N g)); `contrast_one_recovers_D1a` (g ≡ 1 devolve a pedra v377: o D1a é o caso
> particular); `beta_zero_recovers_lcdm_contrast`; `local_exceeds_background_contrast` (β > 0 e ∫g > 0 ⟹ local > fundo); `frw_accumulated_contrast`
> (★ a forma FECHADA do núcleo derivado: ∫₀^N g = (2/3)(ln E(N) − ln E(0)) — o teorema fundamental do cálculo); `the_derived_kernel_factor`
> (★ K = (E(N)/E(0))^{2β/3}: o fator da lei é a potência 2β/3 da razão das taxas de expansão — a Bancada mede K_D1b = E(z*)^{2β/3} = 1,083977 contra
> K_D1a = (1+z*)^β = 1,087799); `the_deviation_reads_below_the_asymptote` (★ se ∫₀^N g ≤ N então β·ḡ ≤ β: o regime finito lê ABAIXO da assíntota β_TGL —
> o desvio δ = β(ḡ − 1) ≤ 0 fica FIXADO pelo fundo, sem parâmetro livre; medido: I = 6,7023 ≤ N* = 6,9948); `accumulatedContrast_le_of_le_one` (g ≤ 1
> pontual é suficiente); `the_dissipation_law_with_contrast` (tudo num só termo, com `beta_forbids_full_static_witness` da MESMA família);
> `the_dissipation_law_with_contrast_and_the_physical_arrow` (β := α√e). O que a natureza decide (os leitores leem ou não esse fator, por registro)
> segue com o observador: PROVADA ≠ CONFIRMADA. Sem sorry, sem axiom.

**def** `TGLExt.TheFlowLawContrast.accumulatedContrast`

> o CONTRASTE ACUMULADO no registro `[0, N]`: `∫₀^N g` (o D1b do artigo 1: `I = ∫ |1+w_eff| dN`).

```lean
def accumulatedContrast (g : ℝ → ℝ) (N : ℝ) : ℝ := ∫ s in (0 : ℝ)..N, g s
```

**def** `TGLExt.TheFlowLawContrast.meanContrast`

> o CONTRASTE MÉDIO sobre o registro (`0` em `N = 0`, pela divisão de Lean).

```lean
def meanContrast (g : ℝ → ℝ) (N : ℝ) : ℝ := accumulatedContrast g N / N
```

**def** `TGLExt.TheFlowLawContrast.survivingWeightContrast`

> o peso do Um que sobrevive ao registro `N` com contraste `g`: o MESMO verbo do vazamento (`leakVerb`, v377 = `NoFullWitness`), com o contraste MÉDIO.

```lean
def survivingWeightContrast (β : ℝ) (g : ℝ → ℝ) (N : ℝ) : ℝ := leakVerb β (meanContrast g N) N 1
```

**def** `TGLExt.TheFlowLawContrast.H0localContrast`

> a taxa LOCAL com contraste: a de fundo dividida pelo peso sobrevivente [DEFINIÇÃO, como na v377].

```lean
def H0localContrast (β Hcmb : ℝ) (g : ℝ → ℝ) (N : ℝ) : ℝ := Hcmb / survivingWeightContrast β g N
```

**def** `TGLExt.TheFlowLawContrast.frwContrast`

> o CONTRASTE DE FRW PLANO, a derivada assinada: `g = (2/3)·d ln E/dN` [KNOWN: Raychaudhuri, `1 + w_eff = (2/3)·d ln H/dN`; a identificação com
>     `|1+w_eff|` supõe ρ + p ≥ 0 — dito na prosa, não binder de teorema; conferido na grade].

```lean
def frwContrast (E : ℝ → ℝ) : ℝ → ℝ := deriv (fun s => (2 / 3 : ℝ) * Real.log (E s))
```

**theorem** `TGLExt.TheFlowLawContrast.survivingWeightContrast_pos` (proof elided · prova elidida)

```lean
theorem survivingWeightContrast_pos (β : ℝ) (g : ℝ → ℝ) (N : ℝ) : 0 < survivingWeightContrast β g N := …
```

**theorem** `TGLExt.TheFlowLawContrast.survivingWeightContrast_eq` (proof elided · prova elidida)

> ★ `N ≠ 0` ⟹ o peso sobrevivente é `exp(−β·∫₀^N g)`: o custo por nat COMPÕE sobre o contraste acumulado.

```lean
theorem survivingWeightContrast_eq (β : ℝ) (g : ℝ → ℝ) (N : ℝ) (hN : N ≠ 0) :
    survivingWeightContrast β g N = Real.exp (-(β * accumulatedContrast g N)) := …
```

**theorem** `TGLExt.TheFlowLawContrast.the_flow_law_contrast` (proof elided · prova elidida)

> ★★★ **A LEI DO FLUXO COM CONTRASTE**: `H₀_local = H₀_fundo · exp(β ∫₀^N g)`.

```lean
theorem the_flow_law_contrast (β Hcmb : ℝ) (g : ℝ → ℝ) (N : ℝ) (hN : N ≠ 0) :
    H0localContrast β Hcmb g N = Hcmb * Real.exp (β * accumulatedContrast g N) := …
```

**theorem** `TGLExt.TheFlowLawContrast.accumulatedContrast_one` (proof elided · prova elidida)

> ★ contraste `1`: `∫₀^N 1 = N`.

```lean
theorem accumulatedContrast_one (N : ℝ) : accumulatedContrast (fun _ => (1 : ℝ)) N = N := …
```

**theorem** `TGLExt.TheFlowLawContrast.contrast_one_recovers_D1a` (proof elided · prova elidida)

> ★★ **O D1a É O CASO PARTICULAR** `g ≡ 1`: o peso com contraste 1 é o peso da pedra v377 (`survivingWeight`).

```lean
theorem contrast_one_recovers_D1a (β z : ℝ) (hz : 0 < z) :
    survivingWeightContrast β (fun _ => (1 : ℝ)) (register z) = survivingWeight β z := …
```

**theorem** `TGLExt.TheFlowLawContrast.beta_zero_recovers_lcdm_contrast` (proof elided · prova elidida)

> ★ `β = 0` devolve o ΛCDM: nenhuma correção, qualquer contraste.

```lean
theorem beta_zero_recovers_lcdm_contrast (Hcmb : ℝ) (g : ℝ → ℝ) (N : ℝ) : H0localContrast 0 Hcmb g N = Hcmb := …
```

**theorem** `TGLExt.TheFlowLawContrast.local_exceeds_background_contrast` (proof elided · prova elidida)

> ★★ a taxa local EXCEDE a de fundo quando `β > 0` e o contraste acumulado é positivo.

```lean
theorem local_exceeds_background_contrast (β Hcmb : ℝ) (g : ℝ → ℝ) (N : ℝ) (hβ : 0 < β) (hH : 0 < Hcmb) (hN : N ≠ 0)
    (hI : 0 < accumulatedContrast g N) : Hcmb < H0localContrast β Hcmb g N := …
```

**theorem** `TGLExt.TheFlowLawContrast.accumulatedContrast_ge_of_le` (proof elided · prova elidida)

> ★ um contraste com piso `c` no registro dá `N·c ≤ ∫₀^N g` (positivo se `c > 0`).

```lean
theorem accumulatedContrast_ge_of_le (g : ℝ → ℝ) (N c : ℝ) (hN : 0 ≤ N) (hgi : IntervalIntegrable g volume 0 N)
    (hg : ∀ s ∈ Set.Icc (0 : ℝ) N, c ≤ g s) : N * c ≤ accumulatedContrast g N := …
```

**theorem** `TGLExt.TheFlowLawContrast.accumulatedContrast_le_of_le_one` (proof elided · prova elidida)

> ★ contraste `≤ 1` pontual no registro ⟹ contraste acumulado `≤ N` (condição suficiente; sem radiação).

```lean
theorem accumulatedContrast_le_of_le_one (g : ℝ → ℝ) (N : ℝ) (hN : 0 ≤ N) (hgi : IntervalIntegrable g volume 0 N)
    (hg : ∀ s ∈ Set.Icc (0 : ℝ) N, g s ≤ 1) : accumulatedContrast g N ≤ N := …
```

**theorem** `TGLExt.TheFlowLawContrast.the_deviation_reads_below_the_asymptote` (proof elided · prova elidida)

> ★★★ **O DESVIO LÊ ABAIXO DA ASSÍNTOTA**: se `∫₀^N g ≤ N` (medido: `I = 6,7023 ≤ N* = 6,9948`) e `β > 0`, então o custo efetivo por nat
>     `β·ḡ ≤ β` (a assíntota é `β_TGL`; o desvio `δ = β(ḡ − 1) ≤ 0` é FIXADO pelo fundo) e o peso derivado é `≥` o peso do D1a (`K_D1b ≤ K_D1a`).

```lean
theorem the_deviation_reads_below_the_asymptote (β : ℝ) (g : ℝ → ℝ) (N : ℝ) (hβ : 0 < β) (hN : 0 < N)
    (hI : accumulatedContrast g N ≤ N) :
    β * meanContrast g N ≤ β ∧ Real.exp (-(β * N)) ≤ survivingWeightContrast β g N := …
```

**theorem** `TGLExt.TheFlowLawContrast.frw_accumulated_contrast` (proof elided · prova elidida)

> ★★★ **A FORMA FECHADA DO NÚCLEO DERIVADO** (o teorema fundamental do cálculo): para o contraste de FRW plano,
>     `∫₀^N g = (2/3)·(ln E(N) − ln E(0))`. Hipóteses nomeadas: `E` diferenciável no registro e positiva; o contraste integrável.

```lean
theorem frw_accumulated_contrast (E : ℝ → ℝ) (N : ℝ) (hE : ∀ s ∈ Set.uIcc (0 : ℝ) N, DifferentiableAt ℝ E s) (hpos : ∀ s, 0 < E s)
    (hint : IntervalIntegrable (frwContrast E) volume 0 N) :
    accumulatedContrast (frwContrast E) N = (2 / 3 : ℝ) * (Real.log (E N) - Real.log (E 0)) := …
```

**theorem** `TGLExt.TheFlowLawContrast.the_derived_kernel_factor` (proof elided · prova elidida)

> ★★★★ **O FATOR DO NÚCLEO DERIVADO**: `K = (E(N)/E(0))^{2β/3}` — a lei com o contraste de FRW é a potência `2β/3` da razão das taxas de
>     expansão. Na Bancada (30/09): `K_D1b = E_ΛCDM(z*)^{2β/3} = 1,083977`.

```lean
theorem the_derived_kernel_factor (β Hcmb : ℝ) (E : ℝ → ℝ) (N : ℝ) (hN : N ≠ 0)
    (hE : ∀ s ∈ Set.uIcc (0 : ℝ) N, DifferentiableAt ℝ E s) (hpos : ∀ s, 0 < E s)
    (hint : IntervalIntegrable (frwContrast E) volume 0 N) :
    H0localContrast β Hcmb (frwContrast E) N = Hcmb * (E N / E 0) ^ ((2 / 3 : ℝ) * β) := …
```

**theorem** `TGLExt.TheFlowLawContrast.the_derived_kernel_factor_normalized` (proof elided · prova elidida)

> ★★★ com a taxa normalizada hoje, `E(0) = 1`: `K = E(N)^{2β/3}` — exatamente o que a Bancada computa em `z*`.

```lean
theorem the_derived_kernel_factor_normalized (β Hcmb : ℝ) (E : ℝ → ℝ) (N : ℝ) (hN : N ≠ 0)
    (hE : ∀ s ∈ Set.uIcc (0 : ℝ) N, DifferentiableAt ℝ E s) (hpos : ∀ s, 0 < E s)
    (hint : IntervalIntegrable (frwContrast E) volume 0 N) (h0 : E 0 = 1) :
    H0localContrast β Hcmb (frwContrast E) N = Hcmb * (E N) ^ ((2 / 3 : ℝ) * β) := …
```

**theorem** `TGLExt.TheFlowLawContrast.the_dissipation_law_with_contrast` (proof elided · prova elidida)

> ★★★★ **A LEI DA DISSIPAÇÃO COM CONTRASTE**, num só termo: (i) a lei; (ii) `g ≡ 1` devolve a pedra v377 (o D1a é o caso particular);
>     (iii) `β = 0` é o ΛCDM; (iv) local > fundo; (v) o desvio lê abaixo da assíntota; (vi) a MESMA família não fixa tudo (`NoFullWitness`).

```lean
theorem the_dissipation_law_with_contrast (c : TGLCoupling) (Hcmb : ℝ) (g : ℝ → ℝ) (N : ℝ) (hH : 0 < Hcmb) (hN : 0 < N)
    (hI : 0 < accumulatedContrast g N) (hIN : accumulatedContrast g N ≤ N) :
    H0localContrast c.beta Hcmb g N = Hcmb * Real.exp (c.beta * accumulatedContrast g N) ∧
    (∀ z : ℝ, 0 < z → survivingWeightContrast c.beta (fun _ => (1 : ℝ)) (register z) = survivingWeight c.beta z) ∧
    H0localContrast 0 Hcmb g N = Hcmb ∧
    Hcmb < H0localContrast c.beta Hcmb g N ∧
    (c.beta * meanContrast g N ≤ c.beta ∧ Real.exp (-(c.beta * N)) ≤ survivingWeightContrast c.beta g N) ∧
    ¬ FullStaticWitness (leakVerb c.beta (meanContrast g N)) := …
```

**theorem** `TGLExt.TheFlowLawContrast.the_dissipation_law_with_contrast_and_the_physical_arrow` (proof elided · prova elidida)

> ★★★ **A SETA FÍSICA NA LEI COM CONTRASTE**: com `β := α·√e` (o dado único de `couplingOfAlpha`), `H₀_local = H₀_fundo · exp(α√e · ∫₀^N g)`.

```lean
theorem the_dissipation_law_with_contrast_and_the_physical_arrow (α : ℝ) (h0 : 0 < α) (h1 : α < Real.exp (-(1 / 2))) (Hcmb : ℝ) (g : ℝ → ℝ)
    (N : ℝ) (hN : N ≠ 0) :
    H0localContrast (couplingOfAlpha α h0 h1).beta Hcmb g N = Hcmb * Real.exp (α * Real.sqrt (Real.exp 1) * accumulatedContrast g N) := …
```

