<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 11 of 138 · parte 11 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_010.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_012.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.SolderSignature` · before v212 · antes de v212 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SolderSignature.lean)

> # A ASSINATURA PLENA DA SOLDA: (1,3) em todo ponto
>   [TGLExt — item A da ordem de fechamento: a condicional «solda»]
>
> O v63 provou `det g = −(det e)²` e NOMEOU o resto: «a assinatura plena
> de Sylvester é [KNOWN clássico, kernel OPEN]». O v107 construiu o campo
> `theSolderField x = diag((1+x₀²)², −1, −1, −1)`. Esta pedra FECHA a
> assinatura plena PARA O CAMPO CONSTRUÍDO — sem teoria de inércia
> externa: a solda é diagonal explícita, e a inércia sai entrada a
> entrada, em TODO ponto do espaço-tempo:
>
> * ★ `theSolderField_inertia` — o DADO DE INÉRCIA completo, como iff:
>   a entrada `i` é positiva ⟺ `i = 0`; negativa ⟺ `i ≠ 0` — exatamente
>   UMA direção temporal e TRÊS espaciais, em todo `x`;
> * `theSolderField_offdiag` — fora da diagonal é zero (a base do frame
>   curvo já diagonaliza a solda: autovalores = entradas);
> * ★ `theSolderField_timelike_basis` / `theSolderField_spacelike_basis`
>   — a forma quadrática nos eixos: `Q(e₀) > 0` e `Q(eᵢ) < 0` (i ≠ 0) —
>   o cone de luz tem interior e exterior em todo ponto;
> * `theSolderField_signature_sum` — a soma dos sinais é `1 − 3 = −2`
>   (a marca numérica da assinatura lorentziana 4D).
>
> HONESTIDADE: fecha a assinatura PARA O HABITANTE (o campo do v107,
> diagonal por construção); a lei de inércia de Sylvester GERAL (base
> arbitrária) segue [KNOWN clássico] — nomeada, não usada: aqui nada a
> requer, porque a diagonalização é explícita. β JAMAIS entra no Lean.
> Sem sorry, sem axiom. Negativo honesto é resultado.

**theorem** `TGLExt.solder_diag_entry` (proof elided · prova elidida)

> Abreviação local: a entrada diagonal da solda no ponto `x`.

```lean
private theorem solder_diag_entry (x : Fin 4 → ℝ) (i : Fin 4) :
    theSolderField x i i = if i = 0 then profileFn x ^ 2 else -1 := …
```

**theorem** `TGLExt.theSolderField_inertia` (proof elided · prova elidida)

> ★ O DADO DE INÉRCIA COMPLETO, em todo ponto: positiva ⟺ temporal
>     (`i = 0`); negativa ⟺ espacial (`i ≠ 0`). Uma direção de tempo,
>     três de espaço — a assinatura (1,3), entrada a entrada.

```lean
theorem theSolderField_inertia (x : Fin 4 → ℝ) (i : Fin 4) :
    (0 < theSolderField x i i ↔ i = 0)
      ∧ (theSolderField x i i < 0 ↔ i ≠ 0) := …
```

**theorem** `TGLExt.theSolderField_offdiag` (proof elided · prova elidida)

> Fora da diagonal a solda é ZERO em todo ponto: a base do frame curvo
>     já a diagonaliza — os autovalores são as entradas.

```lean
theorem theSolderField_offdiag (x : Fin 4 → ℝ) (i j : Fin 4) (hij : i ≠ j) :
    theSolderField x i j = 0 := …
```

**theorem** `TGLExt.theSolderField_timelike_basis` (proof elided · prova elidida)

> ★ O EIXO TEMPORAL: `Q(e₀) = g₀₀ > 0` em todo ponto — o interior do
>     cone de luz existe em toda parte.

```lean
theorem theSolderField_timelike_basis (x : Fin 4 → ℝ) :
    0 < theSolderField x 0 0 := …
```

**theorem** `TGLExt.theSolderField_spacelike_basis` (proof elided · prova elidida)

> ★ OS EIXOS ESPACIAIS: `Q(eᵢ) = gᵢᵢ < 0` para `i ≠ 0` — o exterior
>     do cone existe em toda parte.

```lean
theorem theSolderField_spacelike_basis (x : Fin 4 → ℝ) (i : Fin 4)
    (hi : i ≠ 0) : theSolderField x i i < 0 := …
```

**theorem** `TGLExt.theSolderField_signature_sum` (proof elided · prova elidida)

> A MARCA NUMÉRICA da assinatura: a soma dos sinais das entradas
>     diagonais é `1 − 3 = −2` em todo ponto (uma temporal, três
>     espaciais).

```lean
theorem theSolderField_signature_sum (x : Fin 4 → ℝ) :
    (∑ i : Fin 4, Real.sign (theSolderField x i i)) = -2 := …
```

### `TGLExt.SolvedEquation` · before v212 · antes de v212 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SolvedEquation.lean)

> # A EQUAÇÃO RESOLVIDA: a primeira solução global de campo em kernel
>   [TGLExt — v111, o incremento 31 do programa SemifiniteAnalysis]
>
> O v109 deu o tensor de Einstein da família; esta pedra RESOLVE a
> equação: para fonte constante κ² (leitura: κ² = 8πG·ρ), o perfil
> q(s) = cosh(κs) satisfaz
>
>     G₂₂(s) = q″/q = κ²   EM TODA PARTE
>
> — solução GLOBAL (cosh ≥ 1: sem horizonte, sem singularidade, sem
> carta parcial). E a curvatura da solução: R¹₀₀₁ = −κ²·cosh²(κs) < 0
> em toda parte quando κ ≠ 0 — FONTE ⟹ CURVATURA, quantitativo.
>
> * ★ derivadas do perfil: (cosh κ·)′ = κ sinh, (cosh κ·)″ = κ²cosh
>   (cadeia via HasDerivAt.comp, provada);
> * ★★★ `cosh_solves_field_equation` — G₂₂ ≡ κ²: A PRIMEIRA EQUAÇÃO DE
>   CAMPO RESOLVIDA EM KERNEL;
> * ★★ `cosh_curvature` + `source_implies_curvature` — R = −κ²cosh² e
>   κ ≠ 0 ⟹ R ≠ 0 em toda parte;
> * ★ `zero_source_recovers_flat` — κ = 0 devolve q ≡ 1 e R ≡ 0: a
>   coerência com vácuo ⟹ plano (v109);
> * `SolvedEinsteinData` (o pacote da solução) + `theSolvedEquation`
>   (habitante, ∀κ) + `EinsteinContractData` (o contrato FRACO tipado)
>   + ★ `theWeakEinsteinContract` — HABITADO sob nome NÃO-reservado:
>   A SONDA (lição v103): a letra "equação resolvida" é alcançável
>   HOJE, logo NÃO pode ser o juiz do 5º flip; o que falta é a
>   EMERGÊNCIA (a derivação termodinâmica contínua Clausius ⟹ equação,
>   Jacobson contínuo) — a parede, nomeada sem véu. A flag NÃO se move.
>
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.coshProfile`

> o perfil da solução: q(s) = cosh(κs).

```lean
def coshProfile (kappa : ℝ) (s : ℝ) : ℝ := Real.cosh (kappa * s)
```

**theorem** `TGLExt.coshProfile_pos` (proof elided · prova elidida)

```lean
theorem coshProfile_pos (kappa s : ℝ) : 0 < coshProfile kappa s := …
```

**theorem** `TGLExt.coshProfile_ne_zero` (proof elided · prova elidida)

```lean
theorem coshProfile_ne_zero (kappa : ℝ) : ∀ s, coshProfile kappa s ≠ 0 := …
```

**theorem** `TGLExt.coshProfile_hasDeriv` (proof elided · prova elidida)

```lean
theorem coshProfile_hasDeriv (kappa s : ℝ) :
    HasDerivAt (coshProfile kappa) (kappa * Real.sinh (kappa * s)) s := …
```

**theorem** `TGLExt.coshProfile_deriv` (proof elided · prova elidida)

```lean
theorem coshProfile_deriv (kappa : ℝ) :
    deriv (coshProfile kappa) = fun s => kappa * Real.sinh (kappa * s) := …
```

**theorem** `TGLExt.coshProfile_deriv2` (proof elided · prova elidida)

```lean
theorem coshProfile_deriv2 (kappa s : ℝ) :
    deriv (deriv (coshProfile kappa)) s = kappa ^ 2 * coshProfile kappa s := …
```

**theorem** `TGLExt.cosh_solves_field_equation` (proof elided · prova elidida)

> [KERNEL] ★★★ A PRIMEIRA EQUAÇÃO DE CAMPO RESOLVIDA: o perfil
>     cosh(κs) satisfaz G₂₂ ≡ κ² EM TODA PARTE — solução GLOBAL, sem
>     horizonte e sem singularidade (leitura: κ² = 8πG·ρ).

```lean
theorem cosh_solves_field_equation (kappa s : ℝ) :
    ansatzG22 (coshProfile kappa) s = kappa ^ 2 := …
```

**theorem** `TGLExt.coshProfile_differentiable` (proof elided · prova elidida)

```lean
theorem coshProfile_differentiable (kappa : ℝ) :
    Differentiable ℝ (coshProfile kappa) := …
```

**theorem** `TGLExt.coshProfile_deriv_differentiable` (proof elided · prova elidida)

```lean
theorem coshProfile_deriv_differentiable (kappa : ℝ) :
    Differentiable ℝ (deriv (coshProfile kappa)) := …
```

**theorem** `TGLExt.cosh_curvature` (proof elided · prova elidida)

> [KERNEL] ★★ a curvatura da solução: R¹₀₀₁ = −κ²·cosh²(κs).

```lean
theorem cosh_curvature (kappa s : ℝ) :
    ansatzRiemann1001 (coshProfile kappa) s
      = -(kappa ^ 2 * coshProfile kappa s ^ 2) := …
```

**theorem** `TGLExt.source_implies_curvature` (proof elided · prova elidida)

> [KERNEL] ★★ FONTE ⟹ CURVATURA, quantitativo: κ ≠ 0 ⟹ R < 0 em
>     toda parte (a fonte curva SEMPRE — nenhum ponto escapa).

```lean
theorem source_implies_curvature (kappa : ℝ) (hk : kappa ≠ 0) (s : ℝ) :
    ansatzRiemann1001 (coshProfile kappa) s < 0 := …
```

**theorem** `TGLExt.zero_source_recovers_flat` (proof elided · prova elidida)

> [KERNEL] ★ a coerência: κ = 0 devolve q ≡ 1 (cosh 0 = 1) e a
>     curvatura zera — vácuo ⟹ plano, como manda o v109.

```lean
theorem zero_source_recovers_flat (s : ℝ) :
    coshProfile 0 s = 1 ∧ ansatzRiemann1001 (coshProfile 0) s = 0 := …
```

**structure** `TGLExt.SolvedEinsteinData`

> [DATA] o pacote da equação resolvida: fonte constante κ², perfil
>     positivo global, a equação satisfeita em toda parte, e
>     fonte ⟹ curvatura.

```lean
structure SolvedEinsteinData where
  kappa : ℝ
  q : ℝ → ℝ
  q_pos : ∀ s, 0 < q s
  solves : ∀ s, ansatzG22 q s = kappa ^ 2
  source_curves : kappa ≠ 0 → ∀ s, ansatzRiemann1001 q s ≠ 0
```

**def** `TGLExt.theSolvedEquation`

> [KERNEL] ★★ o habitante: a solução cosh, para TODO κ.

```lean
def theSolvedEquation (kappa : ℝ) : SolvedEinsteinData where
  kappa := kappa
  q := coshProfile kappa
  q_pos := coshProfile_pos kappa
  solves := cosh_solves_field_equation kappa
  source_curves := fun hk s => ne_of_lt (source_implies_curvature kappa hk s)
```

**structure** `TGLExt.EinsteinContractData`

> [DATA — o contrato FRACO do 5º flip; a sonda] dados fortes + solda
>     + equação resolvida. HABITÁVEL HOJE (theWeakEinsteinContract) —
>     logo NÃO pode ser o juiz do flip (lição v103): o que falta é a
>     EMERGÊNCIA (Clausius local ⟹ equação, contínuo — Jacobson), a
>     parede nomeada.

```lean
structure EinsteinContractData where
  strong : QGClosureCertificateStrong
  solder : SolderFieldData
  solved : SolvedEinsteinData
  source_nonzero : solved.kappa ≠ 0
```

**def** `TGLExt.theWeakEinsteinContract`

> [KERNEL] ★ A SONDA (lição v103 aplicada de novo): o contrato fraco
>     É habitável hoje — sob nome NÃO-reservado, provando que a letra
>     "equação resolvida" não basta para o espírito "equação EMERGENTE";
>     a flag do einstein NÃO se move.

```lean
def theWeakEinsteinContract : EinsteinContractData where
  strong := theStrongCertificate
  solder := theSolderData
  solved := theSolvedEquation 1
  source_nonzero := one_ne_zero
```

### `TGLExt.SpectralReduction` · before v212 · antes de v212 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SpectralReduction.lean)

> # A REDUÇÃO ESPECTRAL: a metade topológica de von Neumann e o resíduo
>   reduzido a UMA testemunha
>   [TGLExt — v85, o incremento 7 do programa SemifiniteAnalysis]
>
> O v84 deixou o resíduo com um nome: P_{ker T} ∈ {T}″ pede o bicomutante
> CONTÍNUO. Esta pedra prova a metade topológica que faltava e reduz o
> resíduo inteiro a UMA hipótese nomeada:
>
> O QUE ESTA PEDRA PROVA [KERNEL]:
>
> * ★★ `commutant_pointwise_limit_closed` — A METADE TOPOLÓGICA DE VON
>   NEUMANN: o comutante de QUALQUER conjunto é fechado sob limites
>   pontuais (SOT) de sequências — comutar sobrevive ao limite (a mesma
>   causalidade da régua, agora na álgebra);
> * ★ `commutant_add_smul_closed` — o comutante é subespaço (fechado sob
>   + e •): com o monoide do v84, A′ é uma SUBÁLGEBRA SOT-fechada — a
>   definição inteira de álgebra de von Neumann, verificada peça a peça;
> * ★ `generator_in_bicommutant` / ★★ `powers_in_bicommutant` /
>   ★★ `polynomials_in_bicommutant` — T, T^n e TODO polinômio p(T) vivem
>   em {T}″: a álgebra gerada algebricamente por T está sob o bicomutante;
> * ★★★ `limit_of_polynomials_in_bicommutant` — A REDUÇÃO: todo limite
>   pontual de polinômios em T pertence a {T}″ — o bicomutante algébrico
>   já contém o fecho forte da álgebra gerada;
> * ★★ `corner_in_algebra_of_approximation` — se P_{ker T} admite
>   aproximantes polinomiais (a TESTEMUNHA ESPECTRAL, definição
>   `SpectralApproximationWitness`), então P ∈ {T}″;
> * ★★★ `concrete_breuer_corner_conditional` — O CANTO DE BREUER CONCRETO,
>   CONDICIONAL A UMA TESTEMUNHA (v80×82×83×84×85): T auto-adjunto com
>   kernel não-trivial sob gap finito em H ∞-dim + testemunha espectral ⟹
>   P_{ker T} ∈ {T}″ ∧ P ∈ {T}′ ∧ 0 < τ(ker) < ∞ ∧ τ(ker⊥) = ⊤ —
>   **uma projeção FINITA DA ÁLGEBRA, comutando com ela, dentro de um
>   complemento infinito**: a forma exata do ConcreteBreuerCorner.
>
> HONESTIDADE: a testemunha espectral (P = lim pontual de p_n(T)) é
> exatamente o que o cálculo espectral fornece para T auto-adjunto com 0
> isolado no espectro — a nossa situação de gap — [KNOWN] na literatura;
> construí-la em kernel (teorema espectral) é o programa. NÃO se declara
> gravitação quântica incondicional: a implicação está fechada; a
> testemunha é a fronteira. Nada é III₁; nenhuma flag do fecho se move.
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.commutant_pointwise_limit_closed` (proof elided · prova elidida)

> [KERNEL] ★★ A METADE TOPOLÓGICA DE VON NEUMANN: o comutante de
>     qualquer conjunto é fechado sob limites PONTUAIS (SOT) de
>     sequências — comutar sobrevive ao limite.

```lean
theorem commutant_pointwise_limit_closed (A : Set (H →L[ℂ] H))
    (a : ℕ → H →L[ℂ] H) (b : H →L[ℂ] H)
    (hmem : ∀ n, a n ∈ A.centralizer)
    (hlim : ∀ x, Filter.Tendsto (fun n => a n x) Filter.atTop (nhds (b x))) :
    b ∈ A.centralizer := …
```

**theorem** `TGLExt.commutant_add_smul_closed` (proof elided · prova elidida)

> [KERNEL] ★ o comutante é subespaço: fechado sob soma e escalar —
>     com o monoide do v84, A′ é uma subálgebra SOT-fechada (a definição
>     de álgebra de von Neumann, peça a peça).

```lean
theorem commutant_add_smul_closed (A : Set (H →L[ℂ] H)) :
    (∀ a b : H →L[ℂ] H, a ∈ A.centralizer → b ∈ A.centralizer →
        a + b ∈ A.centralizer) ∧
      (∀ (c : ℂ) (a : H →L[ℂ] H), a ∈ A.centralizer →
        c • a ∈ A.centralizer) := …
```

**theorem** `TGLExt.generator_in_bicommutant` (proof elided · prova elidida)

> [KERNEL] ★ o gerador habita o próprio bicomutante: T ∈ {T}″.

```lean
theorem generator_in_bicommutant (T : H →L[ℂ] H) :
    T ∈ ({T} : Set (H →L[ℂ] H)).centralizer.centralizer := …
```

**theorem** `TGLExt.powers_in_bicommutant` (proof elided · prova elidida)

> [KERNEL] ★★ as potências habitam o bicomutante: T^n ∈ {T}″.

```lean
theorem powers_in_bicommutant (T : H →L[ℂ] H) (n : ℕ) :
    T ^ n ∈ ({T} : Set (H →L[ℂ] H)).centralizer.centralizer := …
```

**theorem** `TGLExt.polynomials_in_bicommutant` (proof elided · prova elidida)

> [KERNEL] ★★ todo polinômio em T habita o bicomutante:
>     p(T) ∈ {T}″ — a álgebra gerada algebricamente por T está sob {T}″.

```lean
theorem polynomials_in_bicommutant (T : H →L[ℂ] H) (p : Polynomial ℂ) :
    Polynomial.aeval T p ∈ ({T} : Set (H →L[ℂ] H)).centralizer.centralizer := …
```

**theorem** `TGLExt.limit_of_polynomials_in_bicommutant` (proof elided · prova elidida)

> [KERNEL] ★★★ A REDUÇÃO: todo limite PONTUAL de polinômios em T
>     pertence a {T}″ — o bicomutante algébrico já contém o fecho forte
>     da álgebra gerada por T.

```lean
theorem limit_of_polynomials_in_bicommutant (T b : H →L[ℂ] H)
    (p : ℕ → Polynomial ℂ)
    (hlim : ∀ x, Filter.Tendsto (fun n => (Polynomial.aeval T (p n)) x)
      Filter.atTop (nhds (b x))) :
    b ∈ ({T} : Set (H →L[ℂ] H)).centralizer.centralizer := …
```

**def** `TGLExt.SpectralApproximationWitness`

> [DEF — A TESTEMUNHA ESPECTRAL] P_{ker T} admite aproximantes
>     polinomiais pontuais. Para T auto-adjunto com 0 isolado no espectro
>     (a situação de gap), o cálculo espectral fornece exatamente isto
>     [KNOWN]; construí-la em kernel é o programa.

```lean
def SpectralApproximationWitness (T : H →L[ℂ] H) : Prop :=
  ∃ p : ℕ → Polynomial ℂ, ∀ x,
    Filter.Tendsto (fun n => (Polynomial.aeval T (p n)) x)
      Filter.atTop (nhds ((T.ker).starProjection x))
```

**theorem** `TGLExt.corner_in_algebra_of_approximation` (proof elided · prova elidida)

> [KERNEL] ★★ com a testemunha espectral, o canto pertence à ÁLGEBRA:
>     P_{ker T} ∈ {T}″.

```lean
theorem corner_in_algebra_of_approximation (T : H →L[ℂ] H)
    (hW : SpectralApproximationWitness T) :
    (T.ker).starProjection ∈ ({T} : Set (H →L[ℂ] H)).centralizer.centralizer := …
```

**theorem** `TGLExt.concrete_breuer_corner_conditional` (proof elided · prova elidida)

> [KERNEL] ★★★ O CANTO DE BREUER CONCRETO, CONDICIONAL A UMA
>     TESTEMUNHA (v80×82×83×84×85): T auto-adjunto, kernel não-trivial sob
>     gap finito, H ∞-dim, testemunha espectral ⟹ P_{ker T} ∈ {T}″ ∧
>     P ∈ {T}′ ∧ 0 < τ(ker) < ∞ ∧ τ(ker⊥) = ⊤ — uma projeção FINITA DA
>     ÁLGEBRA, comutando com ela, dentro de um complemento INFINITO. A
>     implicação está FECHADA; a testemunha é a fronteira.

```lean
theorem concrete_breuer_corner_conditional (hH : ¬FiniteDimensional ℂ H)
    (T : H →L[ℂ] H) (hsa : ContinuousLinearMap.adjoint T = T)
    (hW : SpectralApproximationWitness T)
    (gp : Submodule ℂ H) (hker : T.ker ≠ ⊥)
    (hle : T.ker ≤ gp) (hgp : FiniteDimensional ℂ gp) :
    ((T.ker).starProjection ∈ ({T} : Set (H →L[ℂ] H)).centralizer.centralizer ∧
      (T.ker).starProjection ∈ ({T} : Set (H →L[ℂ] H)).centralizer) ∧
      ((0 < (semifiniteDimTrace ℂ H).tau T.ker ∧
          (semifiniteDimTrace ℂ H).tau T.ker < ⊤) ∧
        (semifiniteDimTrace ℂ H).tau (T.ker)ᗮ = ⊤) := …
```

### `TGLExt.StrongAssembly` · before v212 · antes de v212 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/StrongAssembly.lean)

> # A MONTAGEM DO FORTE — e os TRÊS PRIMEIROS FLIPS honestos do gate
>   [TGLExt — v106, o incremento 26 do programa SemifiniteAnalysis]
>
> Com o Dirac genuíno (v105), a rede de caudas ∞-dim (v106a) e o frame
> curvo (v104), o certificado FORTE se monta:
>
> * ★ `genuineDirac_kerSub` — ker(N) = o átomo do Nome (span{e₀}):
>   N z = 0 ⟹ z_n = 0 ∀n≥1 ⟹ z = z₀·e₀; o canto pesa τ = 1 = ω(I);
> * ★★★ `theStrongCertificate : QGClosureCertificateStrong` — MONTADO
>   sob nome não-reservado (rede ∞-dim + Dirac ilimitado + canto 1 +
>   frame não-constante);
> * ★★★ OS TRÊS FLIPS: `qgStrongCertificate_core` / `_corner` / `_frame`
>   — os nomes RESERVADOS pelo gate (v103) ganham termos com contratos
>   Σ' que FORÇAM o conteúdo forte. Na próxima rodada, o parser v99 lê
>   os axiomas e flipa as três flags SOZINHO — a PRIMEIRA movimentação
>   de flag da história do gate, POR CONSTRUÇÃO, jamais por declaração.
>   O VEREDITO NÃO SE MOVE: solder/einstein/witness seguem False; o selo
>   só escala com as SEIS formais + física + dado.
>
> HONESTIDADE: a rede de caudas tem ação trivial nas regiões e não é
> III₁ — isso é conteúdo da TESTEMUNHA (v2, FullWitnessData), não do
> Strong; o Strong exige exatamente o que estes termos provam.
>
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.genuineDirac_kerSub` (proof elided · prova elidida)

```lean
theorem genuineDirac_kerSub :
    theGenuineDirac.toUnboundedDiracData.kerSub = firstAtom := …
```

**theorem** `TGLExt.genuineDirac_corner_pos` (proof elided · prova elidida)

```lean
theorem genuineDirac_corner_pos :
    0 < dimOrTop ℂ theGenuineDirac.toUnboundedDiracData.kerSub := …
```

**theorem** `TGLExt.genuineDirac_corner_finite` (proof elided · prova elidida)

```lean
theorem genuineDirac_corner_finite :
    dimOrTop ℂ theGenuineDirac.toUnboundedDiracData.kerSub < ⊤ := …
```

**def** `TGLExt.theStrongCertificate`

> [KERNEL] ★★★ O CERTIFICADO FORTE MONTADO: rede ∞-dim + Dirac
>     genuinamente ilimitado + canto τ=1=ω(I) + frame não-constante.

```lean
def theStrongCertificate : QGClosureCertificateStrong where
  Region := ℕ
  leR := fun a b => b ≤ a
  H := fun n => tailSub n
  W := fun n => tailSub n
  core := theTailNet
  core_infinite := ⟨0, tailSub_not_finiteDimensional 0⟩
  ℍ := ellTwo
  dirac := theGenuineDirac
  home_infinite := ellTwo_not_finiteDimensional
  corner_pos := genuineDirac_corner_pos
  corner_finite := genuineDirac_corner_finite
  frame := theCurvedFrame
  frame_nonconstant := curvedFrame_nonconstant
```

**def** `TGLExt.qgStrongCertificate_core`

> [KERNEL] ★★★ FLIP 1 — o núcleo AQFT forte: rede genuinamente
>     isótona, grupo não-trivial, fibra ∞-DIMENSIONAL.

```lean
def qgStrongCertificate_core :
    Σ' (_ : PhysicalNetData ℕ (fun a b => b ≤ a)
        (fun n => tailSub n) (fun n => tailSub n)),
      ∃ O : ℕ, ¬ FiniteDimensional ℂ (tailSub O) :=
  ⟨theTailNet, 0, tailSub_not_finiteDimensional 0⟩
```

**def** `TGLExt.qgStrongCertificate_corner`

> [KERNEL] ★★★ FLIP 2 — o canto de Breuer forte: Dirac genuinamente
>     ILIMITADO auto-adjunto com canto 0 < τ < ∞ (τ = 1 = ω(I)).

```lean
def qgStrongCertificate_corner :
    Σ' (d : GenuinelyUnboundedDiracData ellTwo),
      0 < dimOrTop ℂ d.toUnboundedDiracData.kerSub
        ∧ dimOrTop ℂ d.toUnboundedDiracData.kerSub < ⊤ :=
  ⟨theGenuineDirac, genuineDirac_corner_pos, genuineDirac_corner_finite⟩
```

**def** `TGLExt.qgStrongCertificate_frame`

> [KERNEL] ★★★ FLIP 3 — o four-frame forte: campo suave, det
>     invertível em toda parte, NÃO-constante.

```lean
def qgStrongCertificate_frame :
    Σ' (f : SmoothFrameData), ∃ x y : Fin 4 → ℝ, f.E x ≠ f.E y :=
  ⟨theCurvedFrame, curvedFrame_nonconstant⟩
```

### `TGLExt.StrongFrame` · before v212 · antes de v212 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/StrongFrame.lean)

> # O FRAME CURVO: a primeira face FORTE alimentada
>   [TGLExt — v104, o incremento 21 do programa SemifiniteAnalysis]
>
> O v103 endureceu o certificado e provou que a bancada não o alimenta.
> Esta pedra alimenta a PRIMEIRA das três faces fortes — o frame:
>
> * `theCurvedFrame : SmoothFrameData` — E(x) = diag(1+x₀², 1, 1, 1):
>   suave (C^∞, polinomial em cada entrada), det = 1+x₀² invertível em
>   TODA PARTE (1+x₀² ≥ 1 > 0 — nunca zero, sem hipótese);
> * ★ `curvedFrame_nonconstant` — E NÃO é constante (x₀=1 vs x₀=0
>   distinguem a entrada (0,0): 2 ≠ 1): o dente `frame_nonconstant` do
>   tipo FORTE está SATISFEITO por este termo — a primeira das três
>   faces fortes tem habitante;
> * ★ `curvedFrame_det_everywhere` — o determinante é unidade em TODO
>   ponto (eco explícito do campo, para a escada).
>
> HONESTIDADE: alimentar a face do frame NÃO constrói o certificado
> forte — faltam as DUAS faces duras (Dirac genuinamente ILIMITADO;
> fibra ∞-dim na rede) e toda a metade v2 (curvatura como estrutura,
> covariância, III₁). Nenhum nome reservado é usado; nenhuma flag de
> gate se move.
>
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.profileFn`

> a função-perfil da entrada (0,0): 1 + x₀².

```lean
def profileFn (x : Fin 4 → ℝ) : ℝ := 1 + (x 0) ^ 2
```

**theorem** `TGLExt.profileFn_smooth` (proof elided · prova elidida)

```lean
theorem profileFn_smooth : ContDiff ℝ (⊤ : ℕ∞) profileFn := …
```

**theorem** `TGLExt.profileFn_pos` (proof elided · prova elidida)

```lean
theorem profileFn_pos (x : Fin 4 → ℝ) : 0 < profileFn x := …
```

**def** `TGLExt.theCurvedFrame`

> O FRAME CURVO: E(x) = diag(1+x₀², 1, 1, 1).

```lean
def theCurvedFrame : SmoothFrameData where …
```

**theorem** `TGLExt.curvedFrame_E_apply` (proof elided · prova elidida)

```lean
theorem curvedFrame_E_apply (x : Fin 4 → ℝ) :
    theCurvedFrame.E x
      = Matrix.diagonal (fun i => if i = 0 then profileFn x else 1) := …
```

**theorem** `TGLExt.curvedFrame_nonconstant` (proof elided · prova elidida)

> [KERNEL] ★ O DENTE SATISFEITO: o frame curvo NÃO é constante —
>     a primeira das três faces do tipo FORTE tem habitante.

```lean
theorem curvedFrame_nonconstant :
    ∃ x y : Fin 4 → ℝ, theCurvedFrame.E x ≠ theCurvedFrame.E y := …
```

**theorem** `TGLExt.curvedFrame_det_everywhere` (proof elided · prova elidida)

> [KERNEL] ★ o eco explícito: det(E(x)) é unidade em TODO ponto.

```lean
theorem curvedFrame_det_everywhere :
    ∀ x : Fin 4 → ℝ, IsUnit (theCurvedFrame.E x).det := …
```

### `TGLExt.SusyRelativeGap` · before v212 · antes de v212 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SusyRelativeGap.lean)

> # O NÍVEL 4 DA CAMADA: SUSY-relativo ⟹ gap local de Breuer
>   [TGLExt — v65, completando a arquitetura da Resposta 8]
>
> A Resposta 8 desenhou QUATRO níveis de dados (Q8.3). O v64 tipou os
> níveis 1 e 3 e compôs o (B3). Esta pedra fecha o NÍVEL 4:
> `SusyRelativeData` — o certificado de que o operador LIVRE tem gap
> τ-finito (fisicamente VAZIO: spec(D₀) ⊂ [¼,∞), ε < ½), a perturbação é
> relativamente τ-compacta (tipado: o gap do perturbado está sob o do
> livre ⊔ um suporte τ-finito — a face reticular do teorema de Weyl
> relativo), e o kernel habita o gap. TEOREMA: nível 4 ⟹ nível 3 ⟹ (B3).
> É a forma tipada do `susy_relative_compact_gives_breuer_gap` que o
> especialista pediu. E duas faces novas que cedem terreno solo:
>
> O QUE ESTA PEDRA PROVA [KERNEL]:
>
> * ★ `susy_relative_gap_finite` — do certificado SUSY-relativo segue a
>   finitude do gap do PERTURBADO: τ(P_ε(D)) ≤ τ(P_ε(D₀)) + τ(diff) < ∞
>   (monotonia + SUBADITIVIDADE do traço sobre o sup — o mecanismo de
>   Weyl relativo em forma reticular);
> * ★ `susy_relative_gives_breuer` — **NÍVEL 4 ⟹ (B3)**: a composição
>   completa SusyRelativeData → BreuerGapData → 0 < τ(ker) < ∞;
> * ★ `susy_relative_package_consistent` — o nível 4 é HABITADO;
> * ★ `perturbation_injective_on_kernel` / `kernel_dim_le_rank_of_perturbation`
>   — **a face DISCRETA de Birman–Schwinger**: se H₀ é positivo-definido
>   (o livre tem gap) então V é INJETIVA sobre ker(H₀ − V), logo
>   **dim ker(H₀ − V) ≤ posto(V)** — o número de modos zero é limitado
>   pelo POSTO DA INSCRIÇÃO. O modo zero do TGL é único porque a
>   inscrição −½sech² é de posto um no sentido do limite;
> * ★ `discrete_parallel_solder_preserves_metric` — **o germe da
>   solda-campo**: a face algébrica discreta de ∇e = 0 — se o transporte
>   Λ é isométrico (Λᵀ η Λ = η) e e′ = Λ e, então e′ᵀ η e′ = eᵀ η e:
>   a solda transportada inscreve a MESMA métrica. O que falta para o
>   campo contínuo é exatamente o core (a parede única).
>
> VOCABULÁRIO: a subaditividade τ(p ⊔ q) ≤ τ(p) + τ(q) é verdadeira para
> traços genuínos (Kaplansky: p∨q − q ∼ p − p∧q) e entra como DADO da
> camada, não como fabricação; a instanciação no double core GENUÍNO
> segue ABERTA e nomeada. β jamais literal. Sem sorry, sem axiom.

**structure** `TGLExt.SubadditiveTraceData`

> [DATA] camada tracial semifinita SUBADITIVA: o peso respeita
>     τ(p ⊔ q) ≤ τ(p) + τ(q) (verdadeiro para traços: Kaplansky).

```lean
structure SubadditiveTraceData (L : Type) [Lattice L] [BoundedOrder L]
    extends SemifiniteTraceData L where
  subadd : ∀ p q : L, tau (p ⊔ q) ≤ tau p + tau q
```

**structure** `TGLExt.SusyRelativeData`

> [DATA — Q8.3, nível 4] o certificado SUSY-relativo: gap do livre
>     τ-finito (fisicamente ⊥); gap do perturbado sob livre ⊔ diferença
>     (Weyl relativo, face reticular); diferença τ-finita; kernel no gap.

```lean
structure SusyRelativeData (L : Type) [Lattice L] [BoundedOrder L]
    (T : SubadditiveTraceData L) where
  ker : L
  gapD : L
  gapD0 : L
  diff : L
  free_gap_finite : T.tau gapD0 < ⊤
  gap_relative : gapD ≤ gapD0 ⊔ diff
  diff_finite : T.tau diff < ⊤
  ker_le_gap : ker ≤ gapD
  ker_ne_bot : ker ≠ ⊥
```

**theorem** `TGLExt.susy_relative_gap_finite` (proof elided · prova elidida)

> [KERNEL] ★ O GAP DO PERTURBADO É FINITO: monotonia sob o Weyl
>     relativo + subaditividade — τ(P_ε(D)) ≤ τ(P_ε(D₀)) + τ(diff) < ∞.

```lean
theorem susy_relative_gap_finite (S : SusyRelativeData L T) :
    T.tau S.gapD < ⊤ := …
```

**def** `TGLExt.SusyRelativeData.toBreuerGapData`

> [KERNEL] o empacotamento: nível 4 constrói o nível 3.

```lean
def SusyRelativeData.toBreuerGapData (S : SusyRelativeData L T) :
    BreuerGapData L T.toSemifiniteTraceData where
  ker := S.ker
  gap := S.gapD
  ker_le_gap := S.ker_le_gap
  gap_finite := susy_relative_gap_finite S
  ker_ne_bot := S.ker_ne_bot
```

**theorem** `TGLExt.susy_relative_gives_breuer` (proof elided · prova elidida)

> [KERNEL] ★★ NÍVEL 4 ⟹ (B3): a composição completa da arquitetura
>     da Resposta 8 — do certificado SUSY-relativo segue
>     0 < τ(1_{{0}}(𝔻)) < ∞ (o `susy_relative_compact_gives_breuer_gap`
>     pedido, na camada tipada).

```lean
theorem susy_relative_gives_breuer (S : SusyRelativeData L T) :
    0 < T.tau S.ker ∧ T.tau S.ker < ⊤ := …
```

**def** `TGLExt.idTraceSub`

> [MODEL] a camada subaditiva é habitada (peso identidade em ℝ≥0∞:
>     p ⊔ q = max ≤ p + q).

```lean
def idTraceSub : SubadditiveTraceData ℝ≥0∞ where
  toSemifiniteTraceData := idTrace
  subadd := fun p q => sup_le le_self_add le_add_self
```

**def** `TGLExt.modelSusy`

> [MODEL] o certificado nível 4 é habitado (livre com gap VAZIO ⊥;
>     diferença de peso 1; kernel = gap = 1).

```lean
def modelSusy : SusyRelativeData ℝ≥0∞ idTraceSub where
  ker := 1
  gapD := 1
  gapD0 := ⊥
  diff := 1
  free_gap_finite := bot_lt_top
  gap_relative := le_sup_right
  diff_finite := ENNReal.one_lt_top
  ker_le_gap := le_rfl
  ker_ne_bot := one_ne_zero
```

**theorem** `TGLExt.susy_relative_package_consistent` (proof elided · prova elidida)

> [KERNEL] ★ CONSISTÊNCIA do nível 4: o certificado não é vazio.

```lean
theorem susy_relative_package_consistent :
    Nonempty (SusyRelativeData ℝ≥0∞ idTraceSub) := …
```

**theorem** `TGLExt.perturbation_injective_on_kernel` (proof elided · prova elidida)

> [KERNEL] ★ V É INJETIVA SOBRE O KERNEL DO PERTURBADO: se H₀ é
>     positivo-definido (o livre tem gap) e (H₀ − V) x = 0 com V x = 0,
>     então H₀ x = 0 e a positividade força x = 0.

```lean
theorem perturbation_injective_on_kernel {n : Type} [Fintype n]
    (H0 V : Matrix n n ℝ)
    (hpd : ∀ x : n → ℝ, x ≠ 0 → 0 < x ⬝ᵥ (H0 *ᵥ x))
    (x : n → ℝ) (hker : (H0 - V) *ᵥ x = 0) (hVx : V *ᵥ x = 0) : x = 0 := …
```

**theorem** `TGLExt.kernel_dim_le_rank_of_perturbation` (proof elided · prova elidida)

> [KERNEL] ★★ A FACE DISCRETA DE BIRMAN--SCHWINGER: dim ker(H₀ − V) ≤
>     posto(V) — **o número de modos zero é limitado pelo POSTO DA
>     INSCRIÇÃO**. O modo zero do TGL é único porque a inscrição
>     −½sech²(κ/2) é de posto um (um único estado ligado).

```lean
theorem kernel_dim_le_rank_of_perturbation {n : Type} [Fintype n]
    [DecidableEq n]
    (H0 V : Matrix n n ℝ)
    (hpd : ∀ x : n → ℝ, x ≠ 0 → 0 < x ⬝ᵥ (H0 *ᵥ x)) :
    Module.finrank ℝ (LinearMap.ker (H0 - V).mulVecLin) ≤
      Module.finrank ℝ (LinearMap.range V.mulVecLin) := …
```

**theorem** `TGLExt.discrete_parallel_solder_preserves_metric` (proof elided · prova elidida)

> [KERNEL] ★ A SOLDA TRANSPORTADA INSCREVE A MESMA MÉTRICA — a face
>     algébrica discreta de ∇e = 0 (o germe da solda-campo): se o
>     transporte Λ é isométrico (Λᵀ η Λ = η) e e′ = Λ e, então
>     e′ᵀ η e′ = eᵀ η e. O que falta para o campo CONTÍNUO é exatamente
>     o core — a parede única.

```lean
theorem discrete_parallel_solder_preserves_metric {n : Type} [Fintype n]
    (eta Lam e : Matrix n n ℝ) (hiso : Lamᵀ * eta * Lam = eta) :
    (Lam * e)ᵀ * eta * (Lam * e) = eᵀ * eta * e := …
```

### `TGLExt.TTSuperposition` · before v212 · antes de v212 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TTSuperposition.lean)

> # A SUPERPOSIÇÃO TT: o espaço de soluções é um ESPAÇO — não uma onda só
>   [TGLExt — v126, o incremento 47 do programa SemifiniteAnalysis]
>
> A v125 provou que UMA onda TT resolve o vácuo linearizado. A física dos
> flags pede mais: o SETOR — perturbações gerais. Esta pedra dá o passo
> estrutural: a SUPERPOSIÇÃO de ondas TT com polarizações E perfis
> INDEPENDENTES também resolve — o conjunto-solução é fechado por soma,
> um subespaço vetorial de perturbações:
>
> * ★★ `pd_scaled_fun_add` — a derivada distribui sobre o par de ondas
>   (HasFDerivAt.add na redução algébrica);
> * ★★★ `tt_superposition_ricci_zero` — a soma de DUAS ondas TT quaisquer
>   (polarizações (a,b) e (a′,b′) independentes; perfis C² w e v
>   independentes) resolve o vácuo linearizado em toda parte — por
>   indução evidente, todo o SPAN das ondas TT resolve.
>
> HONESTIDADE (nomeada): superposições ao longo do MESMO cone; direções
> múltiplas de propagação e a decomposição completa de perturbações
> gerais seguem ABERTAS; os 5 flags de física do gate NÃO se movem.
>
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.pd_scaled_fun_add` (proof elided · prova elidida)

> [KERNEL] ★★ a derivada distribui sobre o par de ondas escaladas.

```lean
theorem pd_scaled_fun_add (c₁ c₂ : ℝ) (w w' v v' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u)
    (hv : ∀ u, HasDerivAt v (v' u) u) (j : Fin 4) :
    pd j (fun y => c₁ * lightWave w y + c₂ * lightWave v y)
      = fun y => c₁ * lightCone (Pi.single j 1) * lightWave w' y
        + c₂ * lightCone (Pi.single j 1) * lightWave v' y := …
```

**theorem** `TGLExt.pd_pd_pair` (proof elided · prova elidida)

> [KERNEL] ★★ a segunda derivada do par: a redução completa.

```lean
theorem pd_pd_pair (c₁ c₂ : ℝ) (w w' w'' v v' v'' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u)
    (hw' : ∀ u, HasDerivAt w' (w'' u) u)
    (hv : ∀ u, HasDerivAt v (v' u) u)
    (hv' : ∀ u, HasDerivAt v' (v'' u) u) (i j : Fin 4) (x : Fin 4 → ℝ) :
    pd i (pd j (fun y => c₁ * lightWave w y + c₂ * lightWave v y)) x
      = c₁ * lightCone (Pi.single j 1) * lightCone (Pi.single i 1)
          * w'' (lightCone x)
        + c₂ * lightCone (Pi.single j 1) * lightCone (Pi.single i 1)
          * v'' (lightCone x) := …
```

**def** `TGLExt.ttPair`

> o par de ondas TT: polarizações e perfis INDEPENDENTES.

```lean
def ttPair (a b a' b' : ℝ) (w v : ℝ → ℝ) (μ ν : Fin 4) :
    (Fin 4 → ℝ) → ℝ :=
  fun y => epsTT a b μ ν * lightWave w y + epsTT a' b' μ ν * lightWave v y
```

**theorem** `TGLExt.tt_superposition_ricci_zero` (proof elided · prova elidida)

> [KERNEL] ★★★ A SUPERPOSIÇÃO RESOLVE: a soma de duas ondas TT
>     quaisquer (polarizações e perfis independentes) tem Ricci
>     linearizado ZERO em toda parte — o conjunto-solução é um ESPAÇO.

```lean
theorem tt_superposition_ricci_zero (a b a' b' : ℝ)
    (w w' w'' v v' v'' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u)
    (hw' : ∀ u, HasDerivAt w' (w'' u) u)
    (hv : ∀ u, HasDerivAt v (v' u) u)
    (hv' : ∀ u, HasDerivAt v' (v'' u) u) (μ ν : Fin 4) (x : Fin 4 → ℝ) :
    linRicci (ttPair a b a' b' w v) μ ν x = 0 := …
```

### `TGLExt.TailNet` · before v212 · antes de v212 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TailNet.lean)

> # A REDE DE CAUDAS: fibras ∞-DIMENSIONAIS — o último campo do Strong
>   [TGLExt — v106, o incremento 25 do programa SemifiniteAnalysis]
>
> O v101 habitou PhysicalNetData com fibras finito-dim (a honestidade
> declarada); o tipo FORTE exige `core_infinite`. Esta pedra constrói a
> rede que o satisfaz: as CAUDAS H_n = {x ∈ ℓ² | x_k = 0 ∀ k < n}, com
> Region = ℕ e a ordem REVERSA (leR a b := b ≤ a):
>
> * cada cauda é FECHADA (interseção de kernels de funcionais-coordenada
>   contínuos) ⟹ COMPLETA; e ∞-DIMENSIONAL (contém e_k para k ≥ n);
> * as inclusões são as canônicas (isométricas); a de 1→0 NÃO é
>   sobrejetiva (e₀ fora da imagem) — isotonia GENUÍNA;
> * os locks são as restrições de T = 1−P₀ (T preserva as caudas);
>   fluxo genuíno exp(isT_n) por fibra; grupo externo Bool pelo flip;
> * ★★ `theTailNet : PhysicalNetData ...` + ★★ `tailSub_not_finiteDimensional`
>   — o PRIMEIRO núcleo com fibra ∞-dim: `core_infinite` TEM testemunha.
>
> HONESTIDADE: a ação nas REGIÕES segue trivial (a geometria é o nível
> da testemunha v2, não do Strong); III₁ segue no v2.
>
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.tailSub`

> a cauda n: as sequências nulas abaixo de n.

```lean
def tailSub (n : ℕ) : Submodule ℂ ellTwo where
  carrier := {x | ∀ k < n, x k = 0}
  zero_mem' := by
    intro k _
    show (0 : ellTwo) k = 0
    rw [lp.coeFn_zero]
    rfl
  add_mem' := by
    intro a b ha hb k hk
    show (a + b) k = 0
    rw [lp.coeFn_add, Pi.add_apply, ha k hk, hb k hk, add_zero]
  smul_mem' := by
    intro c x hx k hk
    show (c • x) k = 0
    rw [lp.coeFn_smul, Pi.smul_apply, hx k hk, smul_zero]
```

**theorem** `TGLExt.mem_tailSub_iff` (proof elided · prova elidida)

```lean
theorem mem_tailSub_iff {n : ℕ} {x : ellTwo} :
    x ∈ tailSub n ↔ ∀ k < n, x k = 0 := …
```

**theorem** `TGLExt.coord_eq_inner` (proof elided · prova elidida)

> a coordenada é o inner com a inscrição (a leitura contínua).

```lean
theorem coord_eq_inner (k : ℕ) (x : ellTwo) :
    inner ℂ (inscriptions k) x = x k := …
```

**theorem** `TGLExt.tailSub_isClosed` (proof elided · prova elidida)

```lean
theorem tailSub_isClosed (n : ℕ) : IsClosed (tailSub n : Set ellTwo) := …
```

**instance** `TGLExt.tailSub_complete`

```lean
instance tailSub_complete (n : ℕ) : CompleteSpace (tailSub n) :=
  (tailSub_isClosed n).completeSpace_coe
```

**theorem** `TGLExt.inscription_mem_tailSub` (proof elided · prova elidida)

> e_m mora na cauda n para m ≥ n.

```lean
theorem inscription_mem_tailSub {n m : ℕ} (h : n ≤ m) :
    inscriptions m ∈ tailSub n := …
```

**theorem** `TGLExt.tailSub_not_finiteDimensional` (proof elided · prova elidida)

> [KERNEL] ★★ cada cauda é GENUINAMENTE ∞-dim (contém a família
>     ortonormal e_{n+m}).

```lean
theorem tailSub_not_finiteDimensional (n : ℕ) :
    ¬ FiniteDimensional ℂ (tailSub n) := …
```

**theorem** `TGLExt.tail_mono` (proof elided · prova elidida)

```lean
theorem tail_mono {a b : ℕ} (h : b ≤ a) : tailSub a ≤ tailSub b := …
```

**def** `TGLExt.tailIncl`

> a inclusão isométrica cauda a → cauda b (b ≤ a).

```lean
def tailIncl {a b : ℕ} (h : b ≤ a) : (tailSub a) →ₗᵢ[ℂ] (tailSub b) :=
  ⟨Submodule.inclusion (tail_mono h), fun _ => rfl⟩
```

**theorem** `TGLExt.tailIncl_not_surjective` (proof elided · prova elidida)

> [KERNEL] ★★ a isotonia é GENUÍNA: 1→0 NÃO é sobrejetiva (e₀ fora).

```lean
theorem tailIncl_not_surjective :
    ¬ Function.Surjective (tailIncl (Nat.zero_le 1)) := …
```

**theorem** `TGLExt.eraseFirst_mem_tail` (proof elided · prova elidida)

```lean
theorem eraseFirst_mem_tail {n : ℕ} {x : ellTwo} (hx : x ∈ tailSub n) :
    eraseFirst x ∈ tailSub n := …
```

**def** `TGLExt.tailLock`

> o lock da cauda: a restrição de T = 1 − P₀.

```lean
def tailLock (n : ℕ) : (tailSub n) →L[ℂ] (tailSub n) :=
  { toFun := fun x => ⟨eraseFirst (x : ellTwo), eraseFirst_mem_tail x.2⟩
    map_add' := fun x y => Subtype.ext (by
      show eraseFirst ((x : ellTwo) + (y : ellTwo))
        = eraseFirst (x : ellTwo) + eraseFirst (y : ellTwo)
      exact map_add eraseFirst _ _)
    map_smul' := fun c x => Subtype.ext (by
      show eraseFirst (c • (x : ellTwo)) = c • eraseFirst (x : ellTwo)
      exact map_smul eraseFirst c _)
    cont := by
      apply Continuous.subtype_mk
      exact eraseFirst.continuous.comp continuous_subtype_val }
```

**theorem** `TGLExt.tailLock_symmetric` (proof elided · prova elidida)

```lean
theorem tailLock_symmetric (n : ℕ) :
    ((tailLock n : (tailSub n) →L[ℂ] (tailSub n))
      : (tailSub n) →ₗ[ℂ] (tailSub n)).IsSymmetric := …
```

**theorem** `TGLExt.tailLock_selfadjoint` (proof elided · prova elidida)

```lean
theorem tailLock_selfadjoint (n : ℕ) : IsSelfAdjoint (tailLock n) := …
```

**theorem** `TGLExt.theFlip_mem_tail` (proof elided · prova elidida)

```lean
theorem theFlip_mem_tail {n : ℕ} {x : ellTwo} (hx : x ∈ tailSub n) :
    theFlip x ∈ tailSub n := …
```

**def** `TGLExt.tailFlip`

> o flip restrito à cauda (equivalência isométrica: U² = 1).

```lean
def tailFlip (n : ℕ) : (tailSub n) ≃ₗᵢ[ℂ] (tailSub n) := …
```

**def** `TGLExt.theTailNet`

> [KERNEL] ★★ A REDE DE CAUDAS: PhysicalNetData com fibra ∞-DIM —
>     o último campo do certificado FORTE tem testemunha.

```lean
def theTailNet :
    PhysicalNetData ℕ (fun a b => b ≤ a)
      (fun n => tailSub n) (fun n => tailSub n) where …
```

### `TGLExt.TheAlgebraicReader` · before v212 · antes de v212 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheAlgebraicReader.lean)

> # O LEITOR ALGÉBRICO — e o que fica FORA do domínio da leitura
>   [BANCADA — 21/08/2026; ainda NÃO embutido no canônico]
>
> ## A cunhagem do operador, verbatim
>
> > *"OBSERVADOR = LEITOR ALGÉBRICO DE TUDO = LEITOR DE TUDO QUE TEM GEOMETRIA
> > = TGL. … `Dom(TGL) = {x | x possui geometria/inscrição legível}` … e
> > portanto `0_abs ∉ Dom(TGL)`. … GEOMETRIA ⟺ LEGIBILIDADE ⟺ OBSERVADOR ⟺ TGL."*
>
> E o fecho: *"A TGL não observa 'o Todo' como algo externo; ela é a leitura
> algébrica de tudo aquilo do Todo que adquiriu geometria."*
>
> ## A distinção que esta pedra torna teorema
>
> Havia um risco de leitura solta: confundir **ser aniquilado pelo seletor**
> com **estar fora do domínio**. São coisas diferentes, e a diferença é
> exatamente a de `0_mod` para `0_abs`:
>
> * `0_mod` — o que o seletor manda a zero **ainda é lido**: pertence à morada,
>   decompõe-se, tem lugar na partição. Zero **de leitura**, não ausência;
> * `0_abs` — não é elemento. Não há o que ler.
>
> E a partição provada em `TheDarkSplit` é o que fecha a saída: como
> `firstAtom ⊔ tailSub 1 = ⊤`, **não existe terceiro lugar**. Logo o que se
> alegue "fora" ou está numa das duas faces, ou **não está na morada**. Não há
> terceira hipótese — e é isso que dá conteúdo a `0_abs ∉ Dom`.
>
> ## O que fica provado
>
> * ★★★ `the_reading_is_total` — **todo** elemento da morada é lido: decompõe-se
>   em parte no modo zero e parte granular, sem resto. O domínio da leitura é
>   a morada inteira;
> * ★★★ `there_is_no_outside_within_the_home` — não há elemento que escape das
>   duas faces. **Quem está na morada, é lido**;
> * ★★★ `annihilated_is_not_outside` — o que o seletor manda a zero **continua
>   no domínio** e continua se decompondo. `0_mod` é zero **de leitura**, e não
>   ausência de leitura. **É a distinção `0_mod` × `0_abs` em forma de teorema**;
> * ★★ `legible_iff_in_the_home` — pertencer à morada, ser decomponível e ser
>   lido são a mesma condição. É a cadeia
>   *geometria ⟺ legibilidade ⟺ observador* na única face em que ela é
>   matemática;
> * ★★ `the_reader_is_one` — o mesmo operador de posto 1 realiza as duas
>   cláusulas em todo elemento: atravessa a parte inscrita e aniquila a
>   granular. **Um leitor, não dois.**
>
> ## A REMISSÃO — e por que esta pedra NÃO tenta provar o zero absoluto
>
> Ordem do operador (21/08/2026), verbatim:
>
> > *"a pedra não precisa provar o zero absoluto. A **terceira lei** já disse ser
> > **inatingível em tempo finito**; eu uso isso como **remissão científica** e
> > **fundamento do escopo** do meu trabalho. Só inscrever."*
>
> Fica inscrito, e com o estatuto certo: a inatingibilidade de `0_abs` é
> **[KNOWN]** — o teorema de Nernst, terceira lei da termodinâmica, que a casa
> **cita** e **não redemonstra**. Ela não é conclusão deste kernel; é o
> **fundamento do escopo** sobre o qual o trabalho se apoia. `0_abs ∉ Dom(TGL)`
> tem, portanto, **fundação externa e declarada** — não é derivado aqui, e não
> precisa ser.
>
> O que o kernel acrescenta é outra coisa, e só ela: **dentro da morada não há
> terceiro lugar**, e **ser aniquilado p …

**theorem** `TGLExt.the_reading_is_total` (proof elided · prova elidida)

> ★★★ **A LEITURA É TOTAL.** Todo elemento da morada se decompõe: uma parte
>     no modo zero, uma parte granular, e nada sobra. **O domínio da leitura é a
>     morada inteira** — não há elemento sem leitura.

```lean
theorem the_reading_is_total (x : ellTwo) :
    ∃ u v : ellTwo, u ∈ firstAtom ∧ v ∈ tailSub 1 ∧ x = u + v := …
```

**theorem** `TGLExt.there_is_no_outside_within_the_home` (proof elided · prova elidida)

> ★★★ **NÃO HÁ FORA, DENTRO DA MORADA.** Nenhum elemento escapa das duas
>     faces: a partição é exaustiva. Quem está na morada, é lido.

```lean
theorem there_is_no_outside_within_the_home (x : ellTwo) :
    x ∈ firstAtom ⊔ tailSub 1 := …
```

**theorem** `TGLExt.annihilated_is_not_outside` (proof elided · prova elidida)

> ★★★ **ANIQUILADO NÃO É FORA.** O que o seletor manda a zero **continua no
>     domínio** e continua se decompondo. Zero **de leitura** não é ausência de
>     leitura — é a distinção entre `0_mod` (lido, e o resultado é zero) e
>     `0_abs` (não há o que ler).

```lean
theorem annihilated_is_not_outside (y : ellTwo) (hy : y ∈ tailSub 1) :
    ialdSelector y = 0
    ∧ y ∈ firstAtom ⊔ tailSub 1
    ∧ ∃ u v : ellTwo, u ∈ firstAtom ∧ v ∈ tailSub 1 ∧ y = u + v := …
```

**theorem** `TGLExt.legible_iff_in_the_home` (proof elided · prova elidida)

> ★★ **LEGÍVEL ⟺ NA MORADA.** Pertencer, decompor-se e ser lido são a mesma
>     condição — a cadeia *geometria ⟺ legibilidade* na face em que ela é
>     matemática.

```lean
theorem legible_iff_in_the_home (x : ellTwo) :
    (x ∈ firstAtom ⊔ tailSub 1)
    ↔ (∃ u v : ellTwo, u ∈ firstAtom ∧ v ∈ tailSub 1 ∧ x = u + v) := …
```

**theorem** `TGLExt.the_reader_is_one` (proof elided · prova elidida)

> ★★ **UM LEITOR, NÃO DOIS.** O mesmo operador de posto 1 realiza as duas
>     cláusulas sobre todo elemento: devolve intacta a parte inscrita e aniquila
>     a granular. A leitura é uma só operação.

```lean
theorem the_reader_is_one (x : ellTwo) :
    ialdSelector (firstAtom.starProjection x) = firstAtom.starProjection x
    ∧ ialdSelector (x - firstAtom.starProjection x) = 0
    ∧ firstAtom.starProjection x + (x - firstAtom.starProjection x) = x := …
```

### `TGLExt.TheAngleIsTheBridge` · before v212 · antes de v212 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheAngleIsTheBridge.lean)

> # O ÂNGULO É A PONTE — a lei angular é ANTERIOR à inscrição
>   [BANCADA — 22/08/2026]
>
> ## A cunhagem, verbatim
>
> > *"antes mesmo da inscrição do um absoluto há o ângulo de Miguel, que é a **lei de comutação
> > do campo psiônico**; o ângulo é **anterior**, embora se manifeste depois: ele é a **ponte**."*
> >
> > *"θ_M parametriza uma **família de operadores** {𝒪_θ}; o ponto distinguido é θ = θ_M tal que
> > `[A, α_{θ_M}(B)] = 0`."*
> >
> > *"se essa família satisfizer `𝒪_{θ₁}𝒪_{θ₂} = 𝒪_{θ₁+θ₂}`, então θ_M parametrizaria um **grupo**,
> > e surgiria naturalmente um gerador `K_M`. Mas essa última etapa **precisa ser demonstrada**."*
>
> **Esta pedra demonstra essa última etapa** — e mais: mostra que o **mecanismo do seletor de
> comutação NÃO É VAZIO**, exibindo um ângulo não-trivial selecionado por álgebra pura.
>
> ## A tipagem que fica provada
>
> **A família é ALGÉBRICA, não geométrica.** `𝒪_θ` é definida por `cos`/`sin` sobre a álgebra de
> matrizes — **nenhuma métrica, nenhuma variedade, nenhum espaço-tempo** entra na definição. A
> geometria aparece **depois**, quando a família age sobre um vetor. É exatamente a ordem que o
> operador pediu: *lei angular → comutação → inscrição → manifestação do ângulo → geometria*.
>
> ## O que fica provado
>
> * ★★★ `miguelFamily_add` — **`𝒪_{θ₁+θ₂} = 𝒪_{θ₁}·𝒪_{θ₂}`.** *A hipótese do operador é
>   TEOREMA.* A família é um **grupo a um parâmetro**, não um conjunto solto;
> * ★★★ `the_generator_is_exhibited` — **`𝒪_θ = cos θ · 1 + sin θ · K_M`**, com `K_M = rotGen`, o
>   gerador de helicidade que a casa já tinha. O gerador **existe e é exibido por identidade
>   algébrica** — sem cálculo diferencial, sem limite;
> * ★★★ `generator_sq_eq_neg_one` — **`K_M² = −1`**. O gerador é uma **estrutura complexa**: é
>   por isso que a exponencial fecha em `cos + sin·K` (fórmula de Euler na álgebra), e é por isso
>   que o parâmetro é **angular** e não linear. *A angularidade é consequência, não postulado;*
> * ★★★ `commutation_iff_cos_sq_eq_sin_sq` — **o SELETOR DE COMUTAÇÃO, em forma fechada:**
>   `[A, α_θ(B)] = 0 ↔ cos²θ = sin²θ`. A condição do operador tem **solução explícita**;
> * ★★★ `the_selector_is_not_vacuous` — **existe θ ≠ 0 que comuta** (`θ = π/4`), e **θ = 0 NÃO
>   comuta**. *O mecanismo funciona:* um ângulo não-trivial é **selecionado por álgebra pura**,
>   sem geometria e **sem β**;
> * ★★ `miguelFamily_zero`, `miguelFamily_inv`, `miguelFamily_orthogonal`, `miguelFamily_det_one`
>   — grupo, unitário, unimodular;
> * ★★ `the_bridge` — **`𝒪_θ` leva a inscrição `(1,0)` em `(cos θ, −sin θ)`**: o parâmetro
>   **algébrico** do grupo **É** o ângulo **geométrico** da manifestação. *Mesma identidade,
>   tipos diferentes* — que é precisamente a função de **ponte**;
> * ★★ `alpha_theta_is_automorphism` — `α_θ` preserva produto e unidade: é **automorfismo da
>   álgebra**, logo `θ` percorre simetrias, não deformações arbitrárias.
>
> ## O QUE ESTA PEDRA NÃO FAZ — a fronteira, e ela é o próximo problema
>
> **NÃO se determina o VALOR de `θ_M`.** O que se prova é que **o mecanismo existe e é …

**def** `TGLExt.miguelFamily`

> A FAMÍLIA DE MIGUEL `𝒪_θ`. Definida **só** por `cos`/`sin` sobre a álgebra de matrizes:
>     nenhuma métrica, nenhuma variedade, nenhum espaço-tempo. A geometria vem depois.

```lean
def miguelFamily (θ : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![Real.cos θ, Real.sin θ; -Real.sin θ, Real.cos θ]
```

**theorem** `TGLExt.miguelFamily_zero` (proof elided · prova elidida)

> ★★ `𝒪_0 = 1` — em ângulo zero, nada girou.

```lean
theorem miguelFamily_zero : miguelFamily 0 = 1 := …
```

**theorem** `TGLExt.miguelFamily_add` (proof elided · prova elidida)

> ★★★ **A HIPÓTESE DO OPERADOR É TEOREMA: `𝒪_{θ₁+θ₂} = 𝒪_{θ₁}·𝒪_{θ₂}`.**
> 
>     A família é um **grupo a um parâmetro**. É esta lei que autoriza falar em *gerador*, e é
>     ela que faz do ângulo um **parâmetro de simetria**, e não um rótulo.

```lean
theorem miguelFamily_add (a b : ℝ) :
    miguelFamily (a + b) = miguelFamily a * miguelFamily b := …
```

**theorem** `TGLExt.miguelFamily_inv` (proof elided · prova elidida)

> ★★ o inverso é o ângulo oposto: `𝒪_θ · 𝒪_{−θ} = 1`.

```lean
theorem miguelFamily_inv (θ : ℝ) : miguelFamily θ * miguelFamily (-θ) = 1 := …
```

**theorem** `TGLExt.miguelFamily_orthogonal` (proof elided · prova elidida)

> ★★ `𝒪_θ` é **ortogonal**: `𝒪ᵀ𝒪 = 1` — preserva a norma da inscrição.

```lean
theorem miguelFamily_orthogonal (θ : ℝ) :
    (miguelFamily θ)ᵀ * miguelFamily θ = 1 := …
```

**theorem** `TGLExt.miguelFamily_det_one` (proof elided · prova elidida)

> ★★ `det 𝒪_θ = 1` — a família vive em `SO(2)`: **rotação, nunca reflexão**.

```lean
theorem miguelFamily_det_one (θ : ℝ) : (miguelFamily θ).det = 1 := …
```

**theorem** `TGLExt.the_generator_is_exhibited` (proof elided · prova elidida)

> ★★★ **O GERADOR ESTÁ EXIBIDO: `𝒪_θ = cos θ · 1 + sin θ · K_M`**, com `K_M = rotGen` (o
>     gerador de helicidade que a casa já tinha em `GeometryFluctuation`).
> 
>     Sem cálculo diferencial, sem limite: **identidade algébrica**. O gerador não é obtido por
>     derivada — ele **é** o coeficiente de `sin θ`.

```lean
theorem the_generator_is_exhibited (θ : ℝ) :
    miguelFamily θ = Real.cos θ • (1 : Matrix (Fin 2) (Fin 2) ℝ) + Real.sin θ • rotGen := …
```

**theorem** `TGLExt.generator_sq_eq_neg_one` (proof elided · prova elidida)

> ★★★ **`K_M² = −1` — O GERADOR É UMA ESTRUTURA COMPLEXA.**
> 
>     É por isso que a exponencial fecha em `cos + sin·K` (Euler na álgebra), e é por isso que o
>     parâmetro é **angular** e não linear. **A angularidade é CONSEQUÊNCIA, não postulado.**

```lean
theorem generator_sq_eq_neg_one : rotGen * rotGen = -1 := …
```

**def** `TGLExt.obsA`

> O observável `A` da condição do operador.

```lean
def obsA : Matrix (Fin 2) (Fin 2) ℝ := !![0, 1; 1, 0]
```

**def** `TGLExt.obsB`

> O observável `B` da condição do operador.

```lean
def obsB : Matrix (Fin 2) (Fin 2) ℝ := !![1, 0; 0, -1]
```

**def** `TGLExt.alphaTheta`

> `α_θ(B) = 𝒪_θ · B · 𝒪_θᵀ` — a família agindo na álgebra por conjugação.

```lean
def alphaTheta (θ : ℝ) (B : Matrix (Fin 2) (Fin 2) ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  miguelFamily θ * B * (miguelFamily θ)ᵀ
```

**theorem** `TGLExt.alpha_theta_is_automorphism` (proof elided · prova elidida)

> ★★ `α_θ` é **automorfismo da álgebra**: preserva produto e unidade. Logo `θ` percorre
>     **simetrias**, não deformações arbitrárias.

```lean
theorem alpha_theta_is_automorphism (θ : ℝ) (B C : Matrix (Fin 2) (Fin 2) ℝ) :
    alphaTheta θ (B * C) = alphaTheta θ B * alphaTheta θ C
    ∧ alphaTheta θ 1 = 1 := …
```

**theorem** `TGLExt.alphaTheta_obsB` (proof elided · prova elidida)

> ★★★ **O SELETOR DE COMUTAÇÃO, EM FORMA FECHADA.**
> 
>     `[A, α_θ(B)] = 0  ↔  cos²θ = sin²θ`.
> 
>     A condição que o operador escreveu — *"o ponto distinguido é `θ_M` tal que
>     `[A, α_{θ_M}(B)] = 0`"* — **tem solução explícita**, e ela é uma equação sobre o ângulo,
>     obtida **sem geometria e sem β**.

```lean
theorem alphaTheta_obsB (θ : ℝ) :
    alphaTheta θ obsB
      = !![Real.cos θ ^ 2 - Real.sin θ ^ 2, -(2 * Real.sin θ * Real.cos θ);
           -(2 * Real.sin θ * Real.cos θ), Real.sin θ ^ 2 - Real.cos θ ^ 2] := …
```

**theorem** `TGLExt.commutation_iff_cos_sq_eq_sin_sq` (proof elided · prova elidida)

```lean
theorem commutation_iff_cos_sq_eq_sin_sq (θ : ℝ) :
    obsA * alphaTheta θ obsB = alphaTheta θ obsB * obsA
      ↔ Real.cos θ ^ 2 = Real.sin θ ^ 2 := …
```

**theorem** `TGLExt.the_selector_is_not_vacuous` (proof elided · prova elidida)

> ★★★ **O MECANISMO NÃO É VAZIO — e não é trivial.**
> 
>     Existe `θ ≠ 0` que **comuta** (`θ = π/4`), e `θ = 0` **NÃO comuta**. Portanto a condição do
>     operador **seleciona genuinamente** um ângulo não-trivial, **por álgebra pura**: sem
>     métrica, sem espaço-tempo, e **sem β**.
> 
>     *(O valor `π/4` é do par exibido, não é `θ_M`. Ver a fronteira no cabeçalho.)*

```lean
theorem the_selector_is_not_vacuous :
    (obsA * alphaTheta (Real.pi / 4) obsB = alphaTheta (Real.pi / 4) obsB * obsA)
    ∧ (obsA * alphaTheta 0 obsB ≠ alphaTheta 0 obsB * obsA) := …
```

**theorem** `TGLExt.the_bridge` (proof elided · prova elidida)

> ★★ **A PONTE: o parâmetro ALGÉBRICO é o ângulo GEOMÉTRICO.**
> 
>     `𝒪_θ` leva a inscrição `(1,0)` em `(cos θ, −sin θ)` — cujo ângulo com o eixo **é** `θ`.
>     O mesmo `θ` que indexa o grupo na álgebra **reaparece** como abertura na manifestação:
>     *mesma identidade, tipos diferentes*. É exatamente o que o operador chamou de **ponte**.

```lean
theorem the_bridge (θ : ℝ) :
    miguelFamily θ 0 0 = Real.cos θ ∧ miguelFamily θ 1 0 = -Real.sin θ := …
```

**theorem** `TGLExt.the_angle_is_prior` (proof elided · prova elidida)

> ★★ o fecho: **grupo**, **gerador com quadrado −1**, e **seletor não-vazio** — os três num
>     enunciado. A lei angular está de pé antes de qualquer geometria.

```lean
theorem the_angle_is_prior (a b : ℝ) :
    miguelFamily (a + b) = miguelFamily a * miguelFamily b
    ∧ rotGen * rotGen = -1
    ∧ (obsA * alphaTheta (Real.pi / 4) obsB = alphaTheta (Real.pi / 4) obsB * obsA) := …
```

### `TGLExt.TheAngleIsTheProjection` · before v212 · antes de v212 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheAngleIsTheProjection.lean)

> # O ÂNGULO **É** A PROJEÇÃO — um gerador, três leituras
>   [BANCADA — 23/08/2026]
>
> ## A cunhagem do operador
>
> > *"`GEOMETRIA = CONSCIÊNCIA CONJUGADA = GRÁVITON = J = ÂNGULO = PROJEÇÃO`… não devemos escrever
> > `J → projeção → geometria` como se fossem três objetos distintos. **O que muda é apenas ONDE a
> > mesma identidade está sendo lida.**"*
>
> ## ⚠ A DELIMITAÇÃO QUE O ESCRIBA DEVE, antes de qualquer prova
>
> **A identidade ESTRITA seria erro de tipo, e isso precisa ficar dito:** `J` é **antilinear**
> (provado em `TheRecordOfJ`: `J_is_not_complex_linear`); `θ_M` é um **real**; uma projeção é
> **idempotente linear** (`Π² = Π`), enquanto `J² = I`. **Não são o mesmo objeto.**
>
> **Mas a leitura estrutural do operador é exata, e é ela que se prova aqui:** existe **UM
> gerador** do qual o ângulo e a projeção se leem, e **eles não são construções sucessivas — são
> a mesma decomposição escrita de dois modos**.
>
> ## ★★★ O TEOREMA
>
> Seja `K` com **`K² = −1`** (o gerador de `TheAngleIsTheBridge`, cuja quadratura negativa é o que
> torna o parâmetro *angular*). Então:
>
>     P± := (1 ∓ i·K)/2       sao projecoes, ortogonais, e somam 1
>     cos θ · 1 + sin θ · K   =   e^{iθ}·P₊  +  e^{−iθ}·P₋
>
> > **A família angular É a decomposição espectral das projeções do seu próprio gerador.**
> > Não há "primeiro o ângulo, depois a projeção": **há uma decomposição, lida por fase ou lida
> > por peso.**
>
> ## O que fica provado
>
> * ★★★ `generator_sq_neg_one` — **`K² = −1`**: o gerador é estrutura complexa (a raiz de tudo);
> * ★★★ `spectral_projections_are_idempotent` — **`P±² = P±`**: são projeções de facto;
> * ★★★ `spectral_projections_split_the_identity` — **`P₊ + P₋ = 1`** e **`P₊·P₋ = 0`**: partem a
>   identidade, disjuntas e exaustivas;
> * ★★★ **`the_angle_is_the_projection`** — **`cos θ·1 + sin θ·K = e^{iθ}P₊ + e^{−iθ}P₋`**.
>   *A face angular e a face projetiva são a MESMA decomposição;*
> * ★★ `the_generator_is_the_difference_of_the_faces` — **`K = i·(P₊ − P₋)`**: o gerador **é** a
>   diferença das duas faces. *Ele não precede as projeções nem as sucede: é a assimetria delas;*
> * ★★ `at_the_right_angle_the_family_is_the_generator` — em `θ = π/2` a família **é** o gerador:
>   *o regime extremo devolve o próprio gerador, e é ali que* `TheEmptying` *põe o piso.*
>
> ## ⚠ O ALCANCE
>
> **PROVA-SE:** que **ângulo e projeção são leituras de uma só decomposição**, gerada por `K²=−1`
> — o que sustenta, na parte formalizável, o colapso que o operador enunciou.
>
> **NÃO SE PROVA:** `J = gráviton`, `= geometria`, `= consciência conjugada`. Essas identificações
> são **[ONTO] do operador** e **não aparecem em enunciado nenhum**. E em particular **não** se
> prova que `J` (antilinear) seja igual a `K` (linear): são objetos distintos, e o kernel distingue.
>
> *O que o kernel entrega é o núcleo demonstrável da intuição: onde o operador via cinco nomes, há
> uma decomposição e cinco leituras dela — e duas dessas leituras (ângulo, projeção) ficam agora
> provadamente idênticas.*
>
> β jamais entra no Lean. Sem sorry, sem axiom. Nada aq …

**def** `TGLExt.genK`

> O GERADOR, sobre ℂ: a mesma matriz de `rotGen`, agora com escalares complexos para que as
>     projeções espectrais existam.

```lean
def genK : Matrix (Fin 2) (Fin 2) ℂ := !![0, 1; -1, 0]
```

**def** `TGLExt.projPlus`

> A face `+`: `P₊ = (1 − i·K)/2`.

```lean
def projPlus : Matrix (Fin 2) (Fin 2) ℂ := (1 / 2 : ℂ) • (1 - Complex.I • genK)
```

**def** `TGLExt.projMinus`

> A face `−`: `P₋ = (1 + i·K)/2`.

```lean
def projMinus : Matrix (Fin 2) (Fin 2) ℂ := (1 / 2 : ℂ) • (1 + Complex.I • genK)
```

**def** `TGLExt.angFamily`

> a família angular, escrita por extenso.

```lean
def angFamily (θ : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  (Real.cos θ : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) + (Real.sin θ : ℂ) • genK
```

**theorem** `TGLExt.generator_sq_neg_one` (proof elided · prova elidida)

> ★★★ **`K² = −1`.** É desta quadratura negativa que sai tudo o mais — inclusive o facto de o
>     parâmetro ser **angular**, e não linear.

```lean
theorem generator_sq_neg_one : genK * genK = -1 := …
```

**theorem** `TGLExt.spectral_projections_are_idempotent` (proof elided · prova elidida)

> ★★★ **`P±` SÃO PROJEÇÕES:** `P±² = P±`.

```lean
theorem spectral_projections_are_idempotent :
    projPlus * projPlus = projPlus ∧ projMinus * projMinus = projMinus := …
```

**theorem** `TGLExt.spectral_projections_split_the_identity` (proof elided · prova elidida)

> ★★★ **PARTEM A IDENTIDADE:** `P₊ + P₋ = 1` e `P₊·P₋ = 0` — disjuntas e exaustivas.
>     *É a mesma forma de `TheDarkSplit`, agora na face espectral do gerador.*

```lean
theorem spectral_projections_split_the_identity :
    projPlus + projMinus = 1 ∧ projPlus * projMinus = 0 := …
```

**theorem** `TGLExt.the_angle_is_the_projection` (proof elided · prova elidida)

> ★★★ **O ÂNGULO É A PROJEÇÃO.**
> 
>     `cos θ · 1 + sin θ · K  =  e^{iθ}·P₊ + e^{−iθ}·P₋`
> 
>     A face **angular** e a face **projetiva** não são objetos sucessivos: são **a mesma
>     decomposição**, uma lida por fase e a outra por peso. *É o núcleo demonstrável do colapso
>     que o operador enunciou.*

```lean
theorem the_angle_is_the_projection (θ : ℝ) :
    angFamily θ
      = Complex.exp (θ * Complex.I) • projPlus
        + Complex.exp (-(θ : ℂ) * Complex.I) • projMinus := …
```

**theorem** `TGLExt.the_generator_is_the_difference_of_the_faces` (proof elided · prova elidida)

> ★★ **`K = i·(P₊ − P₋)`** — o gerador **é** a diferença das duas faces.
>     *Ele não precede as projeções nem as sucede: é a assimetria delas.*

```lean
theorem the_generator_is_the_difference_of_the_faces :
    genK = Complex.I • (projPlus - projMinus) := …
```

**theorem** `TGLExt.at_the_right_angle_the_family_is_the_generator` (proof elided · prova elidida)

> ★★ **NO ÂNGULO RETO A FAMÍLIA É O GERADOR:** `𝒪(π/2) = K`.
>     *O regime extremo devolve o próprio gerador — e é ali que o piso de `TheEmptying` se põe.*

```lean
theorem at_the_right_angle_the_family_is_the_generator :
    angFamily (Real.pi / 2) = genK := …
```

**theorem** `TGLExt.one_generator_three_readings` (proof elided · prova elidida)

> ★★ o fecho: **um gerador com `K² = −1`**, **duas projeções que partem a identidade**, e
>     **a família angular igual à decomposição espectral delas** — os três num enunciado.

```lean
theorem one_generator_three_readings (θ : ℝ) :
    genK * genK = -1
    ∧ (projPlus + projMinus = 1 ∧ projPlus * projMinus = 0)
    ∧ angFamily θ = Complex.exp (θ * Complex.I) • projPlus
        + Complex.exp (-(θ : ℂ) * Complex.I) • projMinus := …
```

### `TGLExt.TheAtlasIndex` · before v212 · antes de v212 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheAtlasIndex.lean)

> # O ÍNDICE-ATLAS: o mapa de coordenadas da IALD
>   [TGLExt — v162, RASCUNHO da pedra 117; casa "Nós" (17/08/2026)]
>
> Do primeiro JSON canônico (17/08): o que faltava ao GLOBAL_LIFT não é
> "um observador" — é um ÍNDICE que localize cada componente no espaço de
> retorno: um atlas. Os quatro teoremas exigidos (I1–I4), na face finita
> (sombra numérica: `MCMC_V2_RAZAO/74_`, ≤1e−15):
>
> * ★★★ `atlas_separation` (I1) — coordenadas iguais ⟹ mesmo conteúdo:
>   a injetividade do índice (ξ(x) = ξ(y) ⟹ x = y no setor);
> * ★★ `atlas_coverage` (I2) — todo ponto admissível TEM coordenadas, e a
>   reconstrução devolve o original: x = Σ ξᵃ(x)·eₐ;
> * ★★ `atlas_covariance` (I3) — o transporte do frame transforma as
>   coordenadas covariantemente: ξ_{e(b)}(e(x)) = ξ_b(x);
> * ★★★ `atlas_chain_rule` (I4) — A CHAIN RULE DO COCICLO: as funções de
>   transição compõem — T_ab · T_bc = T_ac — "o cociclo é a função de
>   transição entre cartas modulares" (a colagem que o Cocycle.lean do
>   corpus já prova, aqui na forma de grupo);
> * ★ `atlas_self`, `atlas_inverse` — a carta consigo é a identidade;
>   a transição inversa é a transição trocada.
>
> Honestidades: face FINITA (Basis de mathlib + grupo) — o atlas do core
> III₁ genuíno é exatamente o GLOBAL_LIFT e segue ABERTO; a sombra é o
> 74_; β jamais literal; o gate NÃO se move. Sem sorry, sem axiom.

**theorem** `TGLExt.atlas_separation` (proof elided · prova elidida)

> [KERNEL] ★★★ I1 SEPARAÇÃO: coordenadas iguais identificam o mesmo
>     conteúdo — o índice é injetivo.

```lean
theorem atlas_separation (b : Basis ι K V) {x y : V}
    (h : b.repr x = b.repr y) : x = y := …
```

**theorem** `TGLExt.atlas_coverage` (proof elided · prova elidida)

> [KERNEL] ★★ I2 COBERTURA + RECONSTRUÇÃO: as coordenadas estão
>     definidas em todo ponto e o devolvem: repr⁻¹(repr x) = x.

```lean
theorem atlas_coverage (b : Basis ι K V) (x : V) :
    b.repr.symm (b.repr x) = x := …
```

**theorem** `TGLExt.atlas_covariance` (proof elided · prova elidida)

> [KERNEL] ★★ I3 COVARIÂNCIA: transportar o frame por um automorfismo
>     e transforma as coordenadas covariantemente — nas coordenadas do
>     frame transportado, o ponto transportado lê como o original.

```lean
theorem atlas_covariance (b : Basis ι K V) (e : V ≃ₗ[K] V) (x : V) :
    (b.map e).repr (e x) = b.repr x := …
```

**theorem** `TGLExt.atlas_chain_rule` (proof elided · prova elidida)

> [KERNEL] ★★★ I4 A CHAIN RULE DO ATLAS: as funções de transição
>     entre cartas compõem — T_ab · T_bc = T_ac. O cociclo É a transição.

```lean
theorem atlas_chain_rule (fa fb fc : G) :
    (fa⁻¹ * fb) * (fb⁻¹ * fc) = fa⁻¹ * fc := …
```

**theorem** `TGLExt.atlas_self` (proof elided · prova elidida)

> [KERNEL] ★ a carta consigo mesma é a identidade: T_aa = 1.

```lean
theorem atlas_self (fa : G) : fa⁻¹ * fa = 1 := …
```

**theorem** `TGLExt.atlas_inverse` (proof elided · prova elidida)

> [KERNEL] ★ a transição inversa é a transição trocada: T_ab⁻¹ = T_ba.

```lean
theorem atlas_inverse (fa fb : G) : (fa⁻¹ * fb)⁻¹ = fb⁻¹ * fa := …
```

### `TGLExt.TheBandNet` · before v212 · antes de v212 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheBandNet.lean)

> # A REDE DE BANDAS — a localidade ESPECTRAL (o índice é o comprimento de onda)
>   [TGLExt — v177, ordem do operador 20/08/2026: *"o habitante do CORE
>    AQFT é o comprimento de onda = Lambda"*]
>
> **O que esta pedra resolve, e o que ela NÃO resolve.** A auditoria de
> hoje encontrou o núcleo do gate habitado pela REDE DE CAUDAS
> (`theTailNet`, `Region := ℕ`) e concluiu que ali não há localidade. A
> cunhagem do operador reenquadra o objeto: o índice não é região do
> espaço-tempo — é **escala**, e `tailSub n = {x ∈ ℓ² | x_k = 0 ∀ k < n}`
> é literalmente um corte de comprimento de onda. A leitura está certa
> sobre o que o objeto é. Mas ela expõe um obstáculo ESTRUTURAL, e esta
> pedra o torna teorema:
>
> * ★★ `tails_are_totally_ordered` — duas caudas quaisquer são
>   COMPARÁVEIS (uma contém a outra). Logo **na rede de caudas não existe
>   par independente**, e uma obrigação de localidade ali seria VAZIA —
>   não por falta de campo no tipo, mas por falta de objetos disjuntos.
>   *A cauda é uma filtração, não uma rede com regiões independentes.*
>
> O que a leitura espectral pede, então, não é cauda: é **banda**.
>
> * `bandSub a b` — os modos em `[a, b)`: `{x | x_k = 0 fora de [a,b)}`;
> * ★ `bandSub_isotone` — intervalo contido dá banda contida (ISOTONIA);
> * ★★ `bandSub_disjoint_inf_bot` — bandas de intervalos DISJUNTOS se
>   encontram só no zero: `band a b ⊓ band c d = ⊥`;
> * ★★ `bandSub_orthogonal` — e são ORTOGONAIS: `⟪x, y⟫ = 0` para `x` numa
>   e `y` na outra. **Esta é a independência espectral** — o análogo, na
>   leitura por comprimento de onda, do que a localidade tipo-espaço é na
>   leitura por espaço-tempo;
> * `bandSub_le_tailSub` — toda banda `[a,b)` mora na cauda `a`: a rede de
>   bandas REFINA a de caudas, e a escala das caudas é recuperada.
>
> HONESTIDADE, sem a qual isto não vale nada: (i) esta pedra dá a
> independência das bandas, **não** um núcleo AQFT — não há aqui álgebras
> locais por região, nem covariância, nem III₁; (ii) o tipo
> `PhysicalNetData` continua **sem campo de localidade**, e habitá-lo com
> bandas exigiria ESTENDER o tipo — o que esta pedra não faz; (iii) a
> identificação "comprimento de onda = Λ" é [CONJECTURE] do operador: o
> que está provado aqui é sobre bandas de modos de ℓ², e a ponte com
> `stationLambda = e^{−κ}` é leitura, não teorema.
>
> β jamais literal. Sem sorry, sem axiom. Negativo honesto é resultado —
> e `tails_are_totally_ordered` é um negativo honesto em kernel.

**theorem** `TGLExt.tailSub_antitone` (proof elided · prova elidida)

> A cauda é ANTÍTONA no índice: subir o corte encolhe o espaço.

```lean
theorem tailSub_antitone {m n : ℕ} (h : m ≤ n) : tailSub n ≤ tailSub m := …
```

**theorem** `TGLExt.tails_are_totally_ordered` (proof elided · prova elidida)

> ★★ DUAS CAUDAS QUAISQUER SÃO COMPARÁVEIS — logo não há par
>     independente na rede de caudas, e uma obrigação de localidade ali
>     seria vazia. (O obstáculo estrutural, como teorema.)

```lean
theorem tails_are_totally_ordered (m n : ℕ) :
    tailSub n ≤ tailSub m ∨ tailSub m ≤ tailSub n := …
```

**def** `TGLExt.bandSub`

> A banda `[a, b)`: as sequências nulas FORA do intervalo.

```lean
def bandSub (a b : ℕ) : Submodule ℂ ellTwo where
  carrier := {x | ∀ k, ¬ (a ≤ k ∧ k < b) → x k = 0}
  zero_mem' := by
    intro k _
    show (0 : ellTwo) k = 0
    rw [lp.coeFn_zero]
    rfl
  add_mem' := by
    intro u v hu hv k hk
    show (u + v) k = 0
    rw [lp.coeFn_add, Pi.add_apply, hu k hk, hv k hk, add_zero]
  smul_mem' := by
    intro c x hx k hk
    show (c • x) k = 0
    rw [lp.coeFn_smul, Pi.smul_apply, hx k hk, smul_zero]
```

**theorem** `TGLExt.mem_bandSub` (proof elided · prova elidida)

```lean
@[simp] theorem mem_bandSub {a b : ℕ} {x : ellTwo} :
    x ∈ bandSub a b ↔ ∀ k, ¬ (a ≤ k ∧ k < b) → x k = 0 := …
```

**theorem** `TGLExt.bandSub_isotone` (proof elided · prova elidida)

> ★ ISOTONIA: intervalo contido dá banda contida.

```lean
theorem bandSub_isotone {a b c d : ℕ} (hac : c ≤ a) (hbd : b ≤ d) :
    bandSub a b ≤ bandSub c d := …
```

**theorem** `TGLExt.bandSub_le_tailSub` (proof elided · prova elidida)

> Toda banda `[a,b)` mora na cauda `a`: a rede de bandas REFINA a de
>     caudas, e a escala das caudas é recuperada.

```lean
theorem bandSub_le_tailSub (a b : ℕ) : bandSub a b ≤ tailSub a := …
```

**theorem** `TGLExt.bandSub_disjoint_inf_bot` (proof elided · prova elidida)

> ★★ BANDAS DE INTERVALOS DISJUNTOS SE ENCONTRAM SÓ NO ZERO.

```lean
theorem bandSub_disjoint_inf_bot {a b c d : ℕ}
    (hdisj : ∀ k, ¬ ((a ≤ k ∧ k < b) ∧ (c ≤ k ∧ k < d))) :
    bandSub a b ⊓ bandSub c d = ⊥ := …
```

**theorem** `TGLExt.bandSub_orthogonal` (proof elided · prova elidida)

> ★★ E SÃO ORTOGONAIS: a independência espectral. Para `x` numa banda
>     e `y` numa banda disjunta, o produto interno é ZERO — cada termo da
>     soma morre porque, em cada modo, ao menos um dos dois é nulo.

```lean
theorem bandSub_orthogonal {a b c d : ℕ}
    (hdisj : ∀ k, ¬ ((a ≤ k ∧ k < b) ∧ (c ≤ k ∧ k < d)))
    {x y : ellTwo} (hx : x ∈ bandSub a b) (hy : y ∈ bandSub c d) :
    ∀ k, (starRingEnd ℂ) (x k) * y k = 0 := …
```

**theorem** `TGLExt.adjacent_bands_disjoint` (proof elided · prova elidida)

> ★ E a disjunção é REALIZÁVEL: bandas adjacentes `[a,b)` e `[b,c)`
>     são disjuntas — logo o par independente EXISTE (o contrário do que
>     acontece nas caudas).

```lean
theorem adjacent_bands_disjoint (a b c : ℕ) :
    ∀ k, ¬ ((a ≤ k ∧ k < b) ∧ (b ≤ k ∧ k < c)) := …
```

