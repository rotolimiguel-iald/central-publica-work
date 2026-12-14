<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 5 of 138 · parte 5 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_004.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_006.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.ExactWitness` · before v212 · antes de v212 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ExactWitness.lean)

> # A TESTEMUNHA EXATA: a identificação do Nome
>   [TGLExt — v88, o incremento 9 do programa SemifiniteAnalysis]
>
> O v86 cunhou o candidato a Nome (pousa, fixa, idempotente). Esta pedra
> fecha o ELO ESPECTRAL FINAL da face algébrica: com a palavra REAL, o
> candidato é AUTO-ADJUNTO; e o idempotente auto-adjunto que pousa e fixa
> o canto É a projeção ortogonal — a identificação. Com ela, a
> SpectralApproximationWitness (v85) fica PROVADA (sequência constante), e
> o canto de Breuer concreto vale com a testemunha DESCARREGADA na
> hipótese algébrica da palavra.
>
> O QUE ESTA PEDRA PROVA [KERNEL]:
>
> * ★★ `real_word_selfadjoint` — palavra de coeficientes REAIS em T = T†
>   é auto-adjunta: star(q(T)) = q(T) (soma de c_i·T^i com star termo a
>   termo);
> * ★ `name_candidate_selfadjoint` — o candidato P₀ = q(T)/q(0) é
>   auto-adjunto (q(0) real ⟹ o peso não quebra a estrela);
> * ★★ `selfadjoint_idempotent_eq_starProjection` — A UNICIDADE: um
>   idempotente auto-adjunto que pousa em K e fixa K É starProjection(K)
>   (prova pela interseção K ⊓ Kᗮ = ⊥ do v82 — sem API extra);
> * ★★★ `exact_witness_of_annihilating_word` — A IDENTIFICAÇÃO:
>   starProjection(ker T) = q(T)/q(0) — o Nome É a palavra normalizada;
> * ★★★ `spectral_witness_of_annihilating_word` — A TESTEMUNHA PROVADA:
>   SpectralApproximationWitness T vale (a sequência constante de
>   polinômios converge trivialmente ao Nome);
> * ★★★ `breuer_corner_of_annihilating_word` — O CANTO COM A TESTEMUNHA
>   DESCARREGADA (v80×82×83×84×85×86×88): T = T† com palavra aniquiladora
>   REAL (T·q(T) = 0, q(0) ≠ 0), kernel ≠ ⊥ sob gap finito, H ∞-dim ⟹
>   P ∈ {T}″ ∧ P ∈ {T}′ ∧ 0 < τ(ker) < ∞ ∧ τ(ker⊥) = ⊤.
>
> O QUE RESTA (nomeado): a EXISTÊNCIA da palavra aniquiladora real — em
> dimensão finita é o polinômio mínimo do auto-adjunto (raízes simples
> reais; teorema espectral finito [KNOWN]); em ∞-dim com 0 isolado é o
> cálculo funcional contínuo [KNOWN] — o degrau seguinte do programa.
> A verdade não depende de opinião; é neste espaço de Hilbert que ela se
> inscreve. β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.real_word_selfadjoint` (proof elided · prova elidida)

> [KERNEL] ★★ palavra de coeficientes REAIS em T = T† é auto-adjunta:
>     star(q(T)) = q(T).

```lean
theorem real_word_selfadjoint (T : H →L[ℂ] H)
    (hsa : ContinuousLinearMap.adjoint T = T) (q : Polynomial ℂ)
    (hq : ∀ n, starRingEnd ℂ (q.coeff n) = q.coeff n) :
    star (aeval T q) = aeval T q := …
```

**theorem** `TGLExt.name_candidate_selfadjoint` (proof elided · prova elidida)

> [KERNEL] ★ o candidato a Nome é auto-adjunto (o peso real não quebra
>     a estrela): star(q(T)/q(0)) = q(T)/q(0).

```lean
theorem name_candidate_selfadjoint (T : H →L[ℂ] H)
    (hsa : ContinuousLinearMap.adjoint T = T) (q : Polynomial ℂ)
    (hq : ∀ n, starRingEnd ℂ (q.coeff n) = q.coeff n) :
    star ((q.coeff 0)⁻¹ • aeval T q) = (q.coeff 0)⁻¹ • aeval T q := …
```

**theorem** `TGLExt.selfadjoint_idempotent_eq_starProjection` (proof elided · prova elidida)

> [KERNEL] ★★ A UNICIDADE: um idempotente AUTO-ADJUNTO que pousa em K
>     e fixa K é a projeção ortogonal sobre K (prova via K ⊓ Kᗮ = ⊥ do
>     v82 — a face e a contra-face não deixam resto).

```lean
theorem selfadjoint_idempotent_eq_starProjection (K : Submodule ℂ H)
    [K.HasOrthogonalProjection] (P0 : H →L[ℂ] H)
    (hP : ∀ u v : H, inner ℂ (P0 u) v = inner ℂ u (P0 v))
    (hland : ∀ x : H, P0 x ∈ K) (hfix : ∀ x ∈ K, P0 x = x) :
    P0 = K.starProjection := …
```

**theorem** `TGLExt.exact_witness_of_annihilating_word` (proof elided · prova elidida)

> [KERNEL] ★★★ A IDENTIFICAÇÃO: o Nome É a palavra normalizada —
>     starProjection(ker T) = q(T)/q(0) para T = T† com palavra
>     aniquiladora REAL.

```lean
theorem exact_witness_of_annihilating_word (T : H →L[ℂ] H)
    (hsa : ContinuousLinearMap.adjoint T = T) (q : Polynomial ℂ)
    (hann : aeval T (X * q) = 0) (hc : q.coeff 0 ≠ 0)
    (hq : ∀ n, starRingEnd ℂ (q.coeff n) = q.coeff n) :
    (T.ker).starProjection = (q.coeff 0)⁻¹ • aeval T q := …
```

**theorem** `TGLExt.spectral_witness_of_annihilating_word` (proof elided · prova elidida)

> [KERNEL] ★★★ A TESTEMUNHA PROVADA: com a palavra aniquiladora real,
>     SpectralApproximationWitness T VALE — a sequência constante de
>     palavras converge (trivialmente) ao Nome.

```lean
theorem spectral_witness_of_annihilating_word (T : H →L[ℂ] H)
    (hsa : ContinuousLinearMap.adjoint T = T) (q : Polynomial ℂ)
    (hann : aeval T (X * q) = 0) (hc : q.coeff 0 ≠ 0)
    (hq : ∀ n, starRingEnd ℂ (q.coeff n) = q.coeff n) :
    SpectralApproximationWitness T := …
```

**theorem** `TGLExt.breuer_corner_of_annihilating_word` (proof elided · prova elidida)

> [KERNEL] ★★★ O CANTO COM A TESTEMUNHA DESCARREGADA
>     (v80×82×83×84×85×86×88): T = T† com palavra aniquiladora REAL,
>     kernel não-trivial sob gap finito, H ∞-dim ⟹ P ∈ {T}″ ∧ P ∈ {T}′ ∧
>     0 < τ(ker) < ∞ ∧ τ(ker⊥) = ⊤. O que resta: a EXISTÊNCIA da palavra
>     (polinômio mínimo / cálculo funcional com 0 isolado [KNOWN]).

```lean
theorem breuer_corner_of_annihilating_word (hH : ¬FiniteDimensional ℂ H)
    (T : H →L[ℂ] H) (hsa : ContinuousLinearMap.adjoint T = T)
    (q : Polynomial ℂ) (hann : aeval T (X * q) = 0)
    (hc : q.coeff 0 ≠ 0)
    (hq : ∀ n, starRingEnd ℂ (q.coeff n) = q.coeff n)
    (gp : Submodule ℂ H) (hker : T.ker ≠ ⊥) (hle : T.ker ≤ gp)
    (hgp : FiniteDimensional ℂ gp) :
    ((T.ker).starProjection ∈ ({T} : Set (H →L[ℂ] H)).centralizer.centralizer ∧
      (T.ker).starProjection ∈ ({T} : Set (H →L[ℂ] H)).centralizer) ∧
      ((0 < (semifiniteDimTrace ℂ H).tau T.ker ∧
          (semifiniteDimTrace ℂ H).tau T.ker < ⊤) ∧
        (semifiniteDimTrace ℂ H).tau (T.ker)ᗮ = ⊤) := …
```

### `TGLExt.FallenLight` · before v212 · antes de v212 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FallenLight.lean)

> # A LUZ QUE CAIU: sem queda, sem geometria
>   [TGLExt — v110, o incremento 30 do programa SemifiniteAnalysis]
>
> Derivação do operador (18/07/2026): ESPAÇO-TEMPO = q = LUZ QUE CAIU.
> O q do ansatz (g₀₀ = q², o perfil do RELÓGIO) tem a mesma FUNÇÃO
> ontológica do q da identidade 1 = q² + α² (a cota REFLETIDA — a luz
> que não atravessa) e do fator de campo fraco q = 1 + Φ/c² [KNOWN].
> A luz que caiu é a que ficou marcando o tempo. Esta pedra dá o eco
> em kernel:
>
> * ★★ `constant_profile_flat` — SEM QUEDA, SEM GEOMETRIA: q constante
>   (nenhuma luz caiu de forma desigual) ⟹ R¹₀₀₁ ≡ 0 — o membro
>   Minkowski da família;
> * ★★ `curvature_implies_fall` — a contrapositiva: CURVATURA ⟹ A LUZ
>   CAIU (R¹₀₀₁(s) ≠ 0 ⟹ q NÃO é constante);
> * ★ `fall_demands_source_v108` — a queda EXIGE fonte no exemplar:
>   G₂₂ = 2/q > 0 (eco do v109 — a luz que caiu É a fonte).
>
> A igualdade numérica q_identidade = q_métrico é REFUTADA POR TIPO
> (constante < 1 vs campo ≥ 1): a igualdade é de FUNÇÃO ontológica
> (v100). β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.constant_profile_flat` (proof elided · prova elidida)

> [KERNEL] ★★ SEM QUEDA, SEM GEOMETRIA: perfil constante (nenhuma
>     queda desigual da luz) ⟹ curvatura nula — o membro Minkowski da
>     família do ansatz.

```lean
theorem constant_profile_flat (c : ℝ) (s : ℝ) :
    ansatzRiemann1001 (fun _ => c) s = 0 := …
```

**theorem** `TGLExt.curvature_implies_fall` (proof elided · prova elidida)

> [KERNEL] ★★ A CONTRAPOSITIVA: CURVATURA ⟹ A LUZ CAIU — se
>     R¹₀₀₁(s) ≠ 0 então o perfil NÃO é constante (existe queda).

```lean
theorem curvature_implies_fall (q : ℝ → ℝ) (s : ℝ)
    (hR : ansatzRiemann1001 q s ≠ 0) :
    ¬ ∃ c : ℝ, q = fun _ => c := …
```

**theorem** `TGLExt.fall_demands_source_v108` (proof elided · prova elidida)

> [KERNEL] ★ A QUEDA EXIGE FONTE no exemplar do v108: G₂₂ = 2/q > 0
>     — a luz que caiu É a fonte (eco do v109).

```lean
theorem fall_demands_source_v108 (s : ℝ) :
    0 < ansatzG22 qfun s := …
```

**theorem** `TGLExt.geometry_iff_second_variation` (proof elided · prova elidida)

> [KERNEL] ★★★ A GEOMETRIA É A SEGUNDA VARIAÇÃO INSCRITA NO SETOR
>     (o refinamento do operador, 18/07/2026): para q ≠ 0,
>     R¹₀₀₁(s) ≠ 0 ⟺ q″(s) ≠ 0 — o setor q não tem geometria em si
>     (o VALOR não curva); a geometria é a VARIAÇÃO segunda inscrita
>     nele. q é o módulo-portador; a inscrição é a curvatura.

```lean
theorem geometry_iff_second_variation (q : ℝ → ℝ)
    (hq1 : Differentiable ℝ q) (hq2 : Differentiable ℝ (deriv q))
    (hqne : ∀ t, q t ≠ 0) (s : ℝ) :
    ansatzRiemann1001 q s ≠ 0 ↔ deriv (deriv q) s ≠ 0 := …
```

**theorem** `TGLExt.geometry_is_projection` (proof elided · prova elidida)

> [KERNEL — o desenho do tipo, nomeado] ★ TUDO QUE TEM GEOMETRIA É
>     PROJETADO: para TODO habitante do contrato da solda, a métrica é
>     FORÇADA a ser projeção do frame (g = EᵀηE) — g nunca é campo
>     livre; o terceiro movimento do operador (18/07/2026) já era o
>     desenho do tipo.

```lean
theorem geometry_is_projection (S : SolderFieldData) (x : Fin 4 → ℝ) :
    S.g x = solderMetric4 (S.frame.E x) := …
```

### `TGLExt.FiniteCrossedProduct` · before v212 · antes de v212 · 70 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FiniteCrossedProduct.lean)

> # O produto cruzado finito G ⋉ Mₙ e o cociclo dual   [TGLExt — v43]
>
> O brinquedo do core de Takesaki: a face finita da COVARIÂNCIA ALÉM DOS
> UNITÁRIOS INTERNOS — a pedra nomeada pelo §119 para o teorema aberto
> GLOBAL_LIFT. Sobre `H = ℂ^{G×n}` realizamos, POR ENTRADAS:
>
> * `lam g` — os unitários do grupo (representação regular esquerda ⊗ 1),
>   com lei de grupo, `λ_1 = 1`, `(λ_g)ᴴ = λ_{g⁻¹}` e unitariedade;
> * `piRep u a` — o embedding diagonal-torcido `π(a)_{g,h} = δ_{g,h}·α_{g⁻¹}(a)`
>   de `Mₙ(ℂ)` no produto cruzado, *-monomorfismo unital
>   (`α_g = Ad(u g)` com `u : G →* unitaryGroup`; em `Mₙ` TODO *-automorfismo
>   é interno [KNOWN, Skolem–Noether] — a forma é WLOG na sombra finita;
>   o ponto do produto cruzado é que `λ_g ∉ π(A)`);
> * a RELAÇÃO DE COVARIÂNCIA `λ_g·π(a)·λ_gᴴ = π(α_g(a))`;
> * a esperança condicional `Ecomp` (compressão bloco-diagonal): fixa `π(A)`,
>   MATA `λ_g` (g ≠ 1), e `φ̂∘E = φ̂` — o critério de Takesaki
>   (σ-invariância ⟺ esperança compatível) CONSTRUTIVO na sombra;
> * o ESTADO DUAL `φ̂ = gibbs (π ρ)` com `φ̂ = φ∘E` exato
>   (`gibbs_piRep_dual`, sem fator de normalização);
> * o TRANSPORTE MODULAR por π: `log(πρ) = π(log ρ)`, `(πρ)^{it} = π(ρ^{it})`,
>   `σ^{πρ}_t∘π = π∘σ^ρ_t` (D1) e a NATURALIDADE DUAL do cociclo
>   `[Dπφ : Dπψ]_t = π([Dφ : Dψ]_t)` (D3);
> * ★ o TEOREMA DO PESO DUAL (D2, a lei da pedra — Takesaki Vol. II X.1.17 /
>   Haagerup 1978, aqui KERNEL na sombra finita):
>
>       `σ^{φ̂}_t(λ_g) = λ_g · π( [D(φ∘α_g) : Dφ]_t )`
>
>   o fluxo modular do estado dual move um unitário DE FORA de `π(A)` e o
>   desvio é EXATAMENTE o cociclo de Connes do estado transportado — a
>   covariância do cociclo sob a ação do grupo, além dos internos de `π(A)`;
> * a COVARIÂNCIA DO COCICLO sob `λ_g` (`cocycle_covariance_beyond_inner`);
> * a AÇÃO DUAL `β_χ = Ad(D_χ)`: fixa `π(A)` ponto a ponto, torce
>   `λ_g ↦ χ(g)·λ_g`, comuta com o fluxo dual e preserva o estado dual;
> * o corolário honesto da DEGENERESCÊNCIA: se `α_g(ρ) = ρ`, a lei colapsa
>   em `σ^{φ̂}_t(λ_g) = λ_g` — o caso não-trivial EXIGE φ não α-invariante
>   (o runtime numérico verifica a não-trivialidade; aqui fica o mecanismo).
>
> **HONESTIDADE.** Isto é a SOMBRA FINITA da maquinaria de pesos duais de
> Takesaki. NÃO fecha o GLOBAL_LIFT: III₁ genuína sem projeções minimais,
> o core `M ⋊_σ ℝ` com a escala do traço, as hipóteses U/T1/T3 e a ponte
> covariância ⟹ `G_μν + Λg_μν = 8πG·𝒫_μν[K_∂]` SEGUEM O TEOREMA ABERTO.
> No grupo finito NÃO há escala de traço (não confundir com o core ℝ e o
> no-go `dualInvariant_PF_no_go`). PosDef entra só onde o cálculo funcional
> exige. β JAMAIS entra: ρ, u, χ genéricos. Sem sorry, sem axiom.
> Negativo honesto é resultado.

**def** `TGLExt.alphaAct`

> A ação de `G` por *-automorfismos de `Mₙ(ℂ)`: `α_g(a) = (u g)·a·(u g)*`.

```lean
def alphaAct (g : G) (a : Matrix n n ℂ) : Matrix n n ℂ :=
  (u g : Matrix n n ℂ) * a * star ((u g : Matrix n n ℂ))
```

**theorem** `TGLExt.alphaAct_mul` (proof elided · prova elidida)

> [KERNEL] `α` é ação: `α_{xy} = α_x ∘ α_y`.

```lean
theorem alphaAct_mul (x y : G) (a : Matrix n n ℂ) :
    alphaAct u (x * y) a = alphaAct u x (alphaAct u y a) := …
```

**theorem** `TGLExt.alphaAct_id` (proof elided · prova elidida)

> [KERNEL] `α_1 = id`.

```lean
theorem alphaAct_id (a : Matrix n n ℂ) : alphaAct u 1 a = a := …
```

**theorem** `TGLExt.alphaAct_inv_cancel` (proof elided · prova elidida)

> [KERNEL] `α_{g⁻¹} ∘ α_g = id`.

```lean
theorem alphaAct_inv_cancel (g : G) (a : Matrix n n ℂ) :
    alphaAct u g⁻¹ (alphaAct u g a) = a := …
```

**theorem** `TGLExt.alphaAct_matmul` (proof elided · prova elidida)

> [KERNEL] `α_g` é multiplicativo.

```lean
theorem alphaAct_matmul (x : G) (a b : Matrix n n ℂ) :
    alphaAct u x (a * b) = alphaAct u x a * alphaAct u x b := …
```

**theorem** `TGLExt.alphaAct_one` (proof elided · prova elidida)

> [KERNEL] `α_g(1) = 1`.

```lean
theorem alphaAct_one (x : G) : alphaAct u x (1 : Matrix n n ℂ) = 1 := …
```

**theorem** `TGLExt.alphaAct_star` (proof elided · prova elidida)

> [KERNEL] `α_g` respeita a estrela.

```lean
theorem alphaAct_star (x : G) (a : Matrix n n ℂ) :
    alphaAct u x (aᴴ) = (alphaAct u x a)ᴴ := …
```

**theorem** `TGLExt.alphaAct_add` (proof elided · prova elidida)

> `α_g` é aditivo.

```lean
theorem alphaAct_add (x : G) (a b : Matrix n n ℂ) :
    alphaAct u x (a + b) = alphaAct u x a + alphaAct u x b := …
```

**theorem** `TGLExt.alphaAct_smul` (proof elided · prova elidida)

> `α_g` é ℂ-homogêneo.

```lean
theorem alphaAct_smul (x : G) (c : ℂ) (a : Matrix n n ℂ) :
    alphaAct u x (c • a) = c • alphaAct u x a := …
```

**theorem** `TGLExt.coe_u_inv` (proof elided · prova elidida)

> A coerção do inverso: `↑(u g⁻¹) = (↑(u g))*` — o hom para o grupo
>     unitário leva inverso em estrela.

```lean
theorem coe_u_inv (g : G) :
    ((u g⁻¹ : Matrix n n ℂ)) = star ((u g : Matrix n n ℂ)) := …
```

**theorem** `TGLExt.alphaAct_trace` (proof elided · prova elidida)

> [KERNEL] `α_g` PRESERVA O TRAÇO (todo automorfismo interno o faz —
>     é isto que torna a densidade dual bem-definida sem escala).

```lean
theorem alphaAct_trace (g : G) (a : Matrix n n ℂ) :
    (alphaAct u g a).trace = a.trace := …
```

**theorem** `TGLExt.alphaAct_posDef` (proof elided · prova elidida)

> [KERNEL] `α_g` preserva positividade-definida.

```lean
theorem alphaAct_posDef {ρ : Matrix n n ℂ} (hρ : ρ.PosDef) (g : G) :
    (alphaAct u g ρ).PosDef := …
```

**theorem** `TGLExt.alphaAct_modPow` (proof elided · prova elidida)

> [KERNEL] `α_g` comuta com o fluxo modular: `α_g(ρ^{it}) = (α_g ρ)^{it}`
>     (a face pequena do transporte — via `modPow_conj` do v42).

```lean
theorem alphaAct_modPow {ρ : Matrix n n ℂ} (hρ : ρ.PosDef) (g : G) (t : ℝ) :
    alphaAct u g (modPow ρ t) = modPow (alphaAct u g ρ) t := …
```

**theorem** `TGLExt.alphaAct_cocycle` (proof elided · prova elidida)

> [KERNEL] `α_g` comuta com o cociclo: `α_g([Dφ:Dψ]_t) = [D(α_gφ):D(α_gψ)]_t`
>     — E6 do v42 relido como equivariância da ação.

```lean
theorem alphaAct_cocycle {φ ψ : Matrix n n ℂ} (hφ : φ.PosDef) (hψ : ψ.PosDef)
    (g : G) (t : ℝ) :
    alphaAct u g (cocycle φ ψ t) = cocycle (alphaAct u g φ) (alphaAct u g ψ) t := …
```

**def** `TGLExt.lam`

> `(λ_g)_{(h,i),(k,j)} = δ_{h,g·k}·δ_{i,j}` — a representação regular
>     esquerda de `G` amplificada por `Mₙ`.

```lean
def lam (g : G) : Matrix (G × n) (G × n) ℂ :=
  Matrix.of fun p q => if p.1 = g * q.1 ∧ p.2 = q.2 then 1 else 0
```

**theorem** `TGLExt.lam_apply` (proof elided · prova elidida)

```lean
@[simp] theorem lam_apply (g : G) (p q : G × n) :
    lam g p q = if p.1 = g * q.1 ∧ p.2 = q.2 then 1 else 0 := …
```

**theorem** `TGLExt.lam_one` (proof elided · prova elidida)

> [KERNEL] `λ_1 = 1`.

```lean
theorem lam_one : lam (G := G) (n := n) 1 = 1 := …
```

**theorem** `TGLExt.lam_mul` (proof elided · prova elidida)

> [KERNEL] LEI DE GRUPO: `λ_g·λ_h = λ_{gh}`.

```lean
theorem lam_mul (g h : G) : lam (n := n) g * lam h = lam (g * h) := …
```

**theorem** `TGLExt.lam_conjTranspose` (proof elided · prova elidida)

> [KERNEL] `(λ_g)ᴴ = λ_{g⁻¹}`.

```lean
theorem lam_conjTranspose (g : G) : (lam (n := n) g)ᴴ = lam g⁻¹ := …
```

**theorem** `TGLExt.lam_mem_unitary` (proof elided · prova elidida)

> [KERNEL] `λ_g` é UNITÁRIO.

```lean
theorem lam_mem_unitary (g : G) :
    lam (n := n) g ∈ unitary (Matrix (G × n) (G × n) ℂ) := …
```

**theorem** `TGLExt.lam_mul_apply` (proof elided · prova elidida)

> Multiplicar por `λ_g` à esquerda desloca o índice-linha por `g⁻¹`.

```lean
theorem lam_mul_apply (g : G) (M : Matrix (G × n) (G × n) ℂ) (p q : G × n) :
    (lam (n := n) g * M) p q = M (g⁻¹ * p.1, p.2) q := …
```

**theorem** `TGLExt.mul_lam_apply` (proof elided · prova elidida)

> Multiplicar por `λ_g` à direita desloca o índice-coluna por `g`.

```lean
theorem mul_lam_apply (g : G) (M : Matrix (G × n) (G × n) ℂ) (p q : G × n) :
    (M * lam (n := n) g) p q = M p (g * q.1, q.2) := …
```

**def** `TGLExt.piRep`

> `π(a)_{(g,i),(h,j)} = δ_{g,h}·(α_{g⁻¹}(a))_{i,j}` — o embedding
>     regular-covariante de `Mₙ(ℂ)` no produto cruzado.

```lean
def piRep (a : Matrix n n ℂ) : Matrix (G × n) (G × n) ℂ :=
  Matrix.of fun p q => if p.1 = q.1 then alphaAct u p.1⁻¹ a p.2 q.2 else 0
```

**theorem** `TGLExt.piRep_apply` (proof elided · prova elidida)

```lean
@[simp] theorem piRep_apply (a : Matrix n n ℂ) (p q : G × n) :
    piRep u a p q = if p.1 = q.1 then alphaAct u p.1⁻¹ a p.2 q.2 else 0 := …
```

**theorem** `TGLExt.piRep_mul` (proof elided · prova elidida)

> [KERNEL] `π` é multiplicativo.

```lean
theorem piRep_mul (a b : Matrix n n ℂ) :
    piRep u (a * b) = piRep u a * piRep u b := …
```

**theorem** `TGLExt.piRep_one` (proof elided · prova elidida)

> [KERNEL] `π` é unital.

```lean
theorem piRep_one : piRep u (1 : Matrix n n ℂ) = 1 := …
```

**theorem** `TGLExt.piRep_star` (proof elided · prova elidida)

> [KERNEL] `π` respeita a estrela.

```lean
theorem piRep_star (a : Matrix n n ℂ) :
    piRep u (aᴴ) = (piRep u a)ᴴ := …
```

**theorem** `TGLExt.piRep_zero` (proof elided · prova elidida)

> `π(0) = 0`.

```lean
theorem piRep_zero : piRep u (0 : Matrix n n ℂ) = 0 := …
```

**theorem** `TGLExt.piRep_add` (proof elided · prova elidida)

> `π` é aditivo.

```lean
theorem piRep_add (a b : Matrix n n ℂ) :
    piRep u (a + b) = piRep u a + piRep u b := …
```

**theorem** `TGLExt.piRep_smul` (proof elided · prova elidida)

> `π` é ℂ-homogêneo.

```lean
theorem piRep_smul (c : ℂ) (a : Matrix n n ℂ) :
    piRep u (c • a) = c • piRep u a := …
```

**theorem** `TGLExt.piRep_injective` (proof elided · prova elidida)

> [KERNEL] `π` é INJETIVO: o embedding é genuíno (avaliação no bloco
>     da identidade do grupo).

```lean
theorem piRep_injective : Function.Injective (piRep (n := n) u) := …
```

**theorem** `TGLExt.lam_conj_piRep` (proof elided · prova elidida)

> [KERNEL] A RELAÇÃO DE COVARIÂNCIA: `λ_g·π(a)·λ_gᴴ = π(α_g(a))` —
>     conjugar pelo unitário do grupo implementa a ação na base.

```lean
theorem lam_conj_piRep (g : G) (a : Matrix n n ℂ) :
    lam (n := n) g * piRep u a * (lam g)ᴴ = piRep u (alphaAct u g a) := …
```

**theorem** `TGLExt.lam_mul_piRep` (proof elided · prova elidida)

> [KERNEL] Forma de comutação: `λ_g·π(a) = π(α_g(a))·λ_g`.

```lean
theorem lam_mul_piRep (g : G) (a : Matrix n n ℂ) :
    lam (n := n) g * piRep u a = piRep u (alphaAct u g a) * lam g := …
```

**theorem** `TGLExt.piRep_mul_lam` (proof elided · prova elidida)

> [KERNEL] Forma de comutação simétrica: `π(a)·λ_g = λ_g·π(α_{g⁻¹}(a))`.

```lean
theorem piRep_mul_lam (g : G) (a : Matrix n n ℂ) :
    piRep u a * lam g = lam (n := n) g * piRep u (alphaAct u g⁻¹ a) := …
```

**def** `TGLExt.Ecomp`

> A compressão bloco-diagonal `E(x)_{p,q} = δ_{p.1,q.1}·x_{p,q}` — a
>     esperança condicional canônica do produto cruzado sobre `π(A)`
>     (normalização: `E` já é unital; nada a dividir).

```lean
def Ecomp (x : Matrix (G × n) (G × n) ℂ) : Matrix (G × n) (G × n) ℂ :=
  Matrix.of fun p q => if p.1 = q.1 then x p q else 0
```

**theorem** `TGLExt.Ecomp_apply` (proof elided · prova elidida)

```lean
@[simp] theorem Ecomp_apply (x : Matrix (G × n) (G × n) ℂ) (p q : G × n) :
    Ecomp x p q = if p.1 = q.1 then x p q else 0 := …
```

**theorem** `TGLExt.Ecomp_idem` (proof elided · prova elidida)

> [KERNEL] `E` é idempotente.

```lean
theorem Ecomp_idem (x : Matrix (G × n) (G × n) ℂ) : Ecomp (Ecomp x) = Ecomp x := …
```

**theorem** `TGLExt.Ecomp_conjTranspose` (proof elided · prova elidida)

> [KERNEL] `E` respeita a estrela.

```lean
theorem Ecomp_conjTranspose (x : Matrix (G × n) (G × n) ℂ) :
    Ecomp (xᴴ) = (Ecomp x)ᴴ := …
```

**theorem** `TGLExt.Ecomp_piRep` (proof elided · prova elidida)

> [KERNEL] `E` FIXA a álgebra-base: `E∘π = π`.

```lean
theorem Ecomp_piRep (a : Matrix n n ℂ) : Ecomp (piRep u a) = piRep u a := …
```

**theorem** `TGLExt.Ecomp_lam` (proof elided · prova elidida)

> [KERNEL] `E` MATA os unitários não-triviais do grupo: `E(λ_g) = 0`
>     para `g ≠ 1` — a projeção sobre o setor de fibra nula.

```lean
theorem Ecomp_lam (g : G) (hg : g ≠ 1) : Ecomp (lam (n := n) g) = 0 := …
```

**theorem** `TGLExt.gibbs_Ecomp` (proof elided · prova elidida)

> [KERNEL] O CRITÉRIO DE TAKESAKI, lado do estado: `φ̂∘E = φ̂` — o estado
>     dual não vê o que a esperança descarta (a densidade `π(ρ)` é
>     bloco-diagonal). Com D1 (`sigma_piRep`), o par (invariância do fluxo,
>     esperança compatível) fica CONSTRUTIVO na sombra finita.

```lean
theorem gibbs_Ecomp (ρ : Matrix n n ℂ) (x : Matrix (G × n) (G × n) ℂ) :
    gibbs (piRep u ρ) (Ecomp x) = gibbs (piRep u ρ) x := …
```

**def** `TGLExt.blockAt`

> O bloco diagonal `g` de uma matriz do produto cruzado.

```lean
def blockAt (g : G) (x : Matrix (G × n) (G × n) ℂ) : Matrix n n ℂ :=
  Matrix.of fun i j => x (g, i) (g, j)
```

**theorem** `TGLExt.blockAt_apply` (proof elided · prova elidida)

```lean
@[simp] theorem blockAt_apply (g : G) (x : Matrix (G × n) (G × n) ℂ) (i j : n) :
    blockAt g x i j = x (g, i) (g, j) := …
```

**def** `TGLExt.EhatDown`

> A esperança condicional DESCIDA a `Mₙ`: `Ê(x) = Σ_g α_g(x_{gg})`
>     (sem normalização: `Ê(1) = |G|·1`; a normalizada é `Ê/|G|`).

```lean
def EhatDown (x : Matrix (G × n) (G × n) ℂ) : Matrix n n ℂ :=
  ∑ g : G, alphaAct u g (blockAt g x)
```

**theorem** `TGLExt.trace_mul_alphaAct` (proof elided · prova elidida)

> Truque do traço: `Tr(ρ·α_g(b)) = Tr(α_{g⁻¹}(ρ)·b)` — transportar a
>     ação para a densidade.

```lean
theorem trace_mul_alphaAct (g : G) (ρ b : Matrix n n ℂ) :
    (ρ * alphaAct u g b).trace = (alphaAct u g⁻¹ ρ * b).trace := …
```

**theorem** `TGLExt.gibbs_piRep_dual` (proof elided · prova elidida)

> [KERNEL] O ESTADO DUAL É `φ∘E`, EXATO: `gibbs(π(ρ), x) = gibbs(ρ, Ê(x))`
>     — sem fator de normalização; a identidade que faz de `gibbs (π ρ)` o
>     peso dual de `gibbs ρ` na sombra finita.

```lean
theorem gibbs_piRep_dual (ρ : Matrix n n ℂ) (x : Matrix (G × n) (G × n) ℂ) :
    gibbs (piRep u ρ) x = gibbs ρ (EhatDown u x) := …
```

**theorem** `TGLExt.trace_piRep` (proof elided · prova elidida)

> [KERNEL] Contabilidade honesta do traço: `Tr(π(a)) = |G|·Tr(a)` —
>     o peso dual não-normalizado carrega o fator |G| (escalar; cancela em
>     toda potência imaginária).

```lean
theorem trace_piRep (a : Matrix n n ℂ) :
    (piRep u a).trace = (Fintype.card G : ℂ) * a.trace := …
```

**theorem** `TGLExt.gibbs_piRep_piRep` (proof elided · prova elidida)

> [KERNEL] O estado dual RESTRITO à base: `φ̂(π(a)) = |G|·φ(a)`.

```lean
theorem gibbs_piRep_piRep (ρ a : Matrix n n ℂ) :
    gibbs (piRep u ρ) (piRep u a) = (Fintype.card G : ℂ) * gibbs ρ a := …
```

**def** `TGLExt.piRepL`

> `π` como aplicação ℂ-linear (para a continuidade em dimensão finita).

```lean
def piRepL : Matrix n n ℂ →ₗ[ℂ] Matrix (G × n) (G × n) ℂ where
  toFun := piRep u
  map_add' := piRep_add u
  map_smul' := piRep_smul u
```

**def** `TGLExt.piRepHom`

> `π` como *-homomorfismo unital de álgebras — o functor do peso dual.

```lean
def piRepHom : Matrix n n ℂ →⋆ₐ[ℂ] Matrix (G × n) (G × n) ℂ where
  toFun := piRep u
  map_one' := piRep_one u
  map_mul' := piRep_mul u
  map_zero' := piRep_zero u
  map_add' := piRep_add u
  commutes' := fun c => by
    rw [Algebra.algebraMap_eq_smul_one, Algebra.algebraMap_eq_smul_one,
      piRep_smul, piRep_one]
  map_star' := fun a => by
    rw [Matrix.star_eq_conjTranspose, Matrix.star_eq_conjTranspose, piRep_star]
```

**theorem** `TGLExt.piRepHom_apply` (proof elided · prova elidida)

```lean
@[simp] theorem piRepHom_apply (a : Matrix n n ℂ) : piRepHom u a = piRep u a := …
```

**theorem** `TGLExt.piRep_continuous` (proof elided · prova elidida)

> `π` é contínuo (linear em dimensão finita).

```lean
theorem piRep_continuous : Continuous (piRep (n := n) u) := …
```

**theorem** `TGLExt.piRep_isSelfAdjoint` (proof elided · prova elidida)

> `π` preserva autoadjunção.

```lean
theorem piRep_isSelfAdjoint {a : Matrix n n ℂ} (ha : IsSelfAdjoint a) :
    IsSelfAdjoint (piRep u a) := …
```

**theorem** `TGLExt.logRho_piRep` (proof elided · prova elidida)

> [KERNEL] TRANSPORTE DO GERADOR MODULAR: `log(π(ρ)) = π(log ρ)` — o
>     cálculo funcional contínuo comuta com o embedding
>     (`StarAlgHomClass.map_cfc`, a mesma alavanca do E6/v42).

```lean
theorem logRho_piRep {ρ : Matrix n n ℂ} (hρ : ρ.PosDef) :
    logRho (piRep u ρ) = piRep u (logRho ρ) := …
```

**theorem** `TGLExt.exp_piRep` (proof elided · prova elidida)

> [KERNEL] `π` comuta com a exponencial (hom contínuo de anéis;
>     instâncias normadas do escopo `Matrix.Norms.Operator` SÓ na prova —
>     o mesmo truque do `MatrixExponential` da mathlib).

```lean
theorem exp_piRep (x : Matrix n n ℂ) : piRep u (exp x) = exp (piRep u x) := …
```

**theorem** `TGLExt.modPow_piRep` (proof elided · prova elidida)

> [KERNEL] TRANSPORTE DO FLUXO MODULAR: `(π(ρ))^{it} = π(ρ^{it})` — o
>     unitário modular do peso dual é a imagem do unitário modular da base.

```lean
theorem modPow_piRep {ρ : Matrix n n ℂ} (hρ : ρ.PosDef) (t : ℝ) :
    modPow (piRep u ρ) t = piRep u (modPow ρ t) := …
```

**theorem** `TGLExt.cocycle_piRep` (proof elided · prova elidida)

> [KERNEL] D3 — NATURALIDADE DUAL DO COCICLO:
>     `[D(π φ) : D(π ψ)]_t = π([Dφ : Dψ]_t)` — o functor do peso dual
>     preserva cociclos de Connes, exatamente (escalares cancelam).

```lean
theorem cocycle_piRep {φ ψ : Matrix n n ℂ} (hφ : φ.PosDef) (hψ : ψ.PosDef) (t : ℝ) :
    cocycle (piRep u φ) (piRep u ψ) t = piRep u (cocycle φ ψ t) := …
```

**theorem** `TGLExt.sigma_piRep` (proof elided · prova elidida)

> [KERNEL] D1 — O FLUXO DUAL RESTRITO À BASE É O FLUXO DA BASE:
>     `σ^{π(ρ)}_t(π(a)) = π(σ^ρ_t(a))` — com `gibbs_Ecomp`, o critério de
>     Takesaki (σ-invariância de π(A) + esperança compatível) construtivo.

```lean
theorem sigma_piRep {ρ : Matrix n n ℂ} (hρ : ρ.PosDef) (t : ℝ) (a : Matrix n n ℂ) :
    sigma (piRep u ρ) t (piRep u a) = piRep u (sigma ρ t a) := …
```

**theorem** `TGLExt.dual_weight_left` (proof elided · prova elidida)

> [KERNEL] O TEOREMA DO PESO DUAL, forma esquerda:
>     `σ^{φ̂}_t(λ_g) = π([Dφ : D(φ∘α_{g⁻¹})]_t)·λ_g` (em densidades:
>     `π([Dρ : D(α_g ρ)]_t)·λ_g`). O fluxo modular do estado dual move o
>     unitário do grupo — que NÃO pertence a `π(A)` — e o desvio é o
>     cociclo de Connes.

```lean
theorem dual_weight_left {ρ : Matrix n n ℂ} (hρ : ρ.PosDef) (g : G) (t : ℝ) :
    sigma (piRep u ρ) t (lam g)
      = piRep u (cocycle ρ (alphaAct u g ρ) t) * lam g := …
```

**theorem** `TGLExt.dual_weight` (proof elided · prova elidida)

> [KERNEL] ★ O TEOREMA DO PESO DUAL (forma de Takesaki, Vol. II X.1.17):
> 
>     `σ^{φ̂}_t(λ_g) = λ_g · π([D(φ∘α_g) : Dφ]_t)`
> 
>     com a densidade de `φ∘α_g` sendo `α_{g⁻¹}(ρ)`. A COVARIÂNCIA ALÉM DOS
>     UNITÁRIOS INTERNOS na sombra finita: a dinâmica modular do produto
>     cruzado é MEDIDA pelo cociclo de Connes do estado transportado pela
>     ação. O levantamento a III₁ genuína SEGUE O TEOREMA ABERTO.

```lean
theorem dual_weight {ρ : Matrix n n ℂ} (hρ : ρ.PosDef) (g : G) (t : ℝ) :
    sigma (piRep u ρ) t (lam g)
      = lam (n := n) g * piRep u (cocycle (alphaAct u g⁻¹ ρ) ρ t) := …
```

**theorem** `TGLExt.dual_flow_fixes_lam_of_invariant` (proof elided · prova elidida)

> [KERNEL] O corolário honesto da DEGENERESCÊNCIA: se o estado é
>     α_g-invariante, a lei colapsa (`σ^{φ̂}_t(λ_g) = λ_g`) — o caso
>     não-trivial EXIGE `α_g(ρ) ≠ ρ` (verificado no runtime numérico).

```lean
theorem dual_flow_fixes_lam_of_invariant {ρ : Matrix n n ℂ} (hρ : ρ.PosDef)
    (g : G) (hinv : alphaAct u g ρ = ρ) (t : ℝ) :
    sigma (piRep u ρ) t (lam g) = lam g := …
```

**theorem** `TGLExt.cocycle_covariance_beyond_inner` (proof elided · prova elidida)

> [KERNEL] COVARIÂNCIA DO COCICLO ALÉM DOS UNITÁRIOS INTERNOS DE π(A):
>     transportar os estados pela ação de `G` conjuga o cociclo do produto
>     cruzado pelo unitário do grupo `λ_g ∉ π(A)` — a versão-λ do E6/v42.

```lean
theorem cocycle_covariance_beyond_inner {φ ψ : Matrix n n ℂ}
    (hφ : φ.PosDef) (hψ : ψ.PosDef) (g : G) (t : ℝ) :
    cocycle (piRep u (alphaAct u g φ)) (piRep u (alphaAct u g ψ)) t
      = lam (n := n) g * cocycle (piRep u φ) (piRep u ψ) t * (lam g)ᴴ := …
```

**def** `TGLExt.Dchi`

> A matriz diagonal do caractere: `D_χ = diag(χ(g)·1ₙ)` — o implementador
>     da ação dual `β_χ` no espaço amplificado.

```lean
def Dchi : Matrix (G × n) (G × n) ℂ :=
  Matrix.diagonal fun p => chi p.1
```

**theorem** `TGLExt.Dchi_mul_lam` (proof elided · prova elidida)

> [KERNEL] A LEI DA AÇÃO DUAL: `D_χ·λ_g = χ(g)·(λ_g·D_χ)`.

```lean
theorem Dchi_mul_lam (g : G) :
    Dchi (n := n) chi * lam g = chi g • (lam g * Dchi chi) := …
```

**theorem** `TGLExt.Dchi_comm_piRep` (proof elided · prova elidida)

> [KERNEL] `D_χ` COMUTA com toda a álgebra-base `π(A)`: a ação dual fixa
>     `π(A)` ponto a ponto (sem exigir unimodularidade).

```lean
theorem Dchi_comm_piRep (a : Matrix n n ℂ) :
    Dchi (n := n) chi * piRep u a = piRep u a * Dchi chi := …
```

**theorem** `TGLExt.Dchi_mem_unitary` (proof elided · prova elidida)

> [KERNEL] χ unimodular ⟹ `D_χ` é UNITÁRIA.

```lean
theorem Dchi_mem_unitary (hchi : ∀ g, star (chi g) * chi g = 1) :
    Dchi (n := n) chi ∈ unitary (Matrix (G × n) (G × n) ℂ) := …
```

**theorem** `TGLExt.Dchi_conj_lam` (proof elided · prova elidida)

> [KERNEL] A AÇÃO DUAL TORCE OS UNITÁRIOS DO GRUPO:
>     `β_χ(λ_g) = D_χ·λ_g·D_χᴴ = χ(g)·λ_g` — o espelho do peso dual: quem
>     fixa a base inteira ainda VÊ o setor do grupo, pelo caractere.

```lean
theorem Dchi_conj_lam (hchi : ∀ g, star (chi g) * chi g = 1) (g : G) :
    Dchi (n := n) chi * lam g * (Dchi chi)ᴴ = chi g • lam g := …
```

**theorem** `TGLExt.Dchi_conj_piRep` (proof elided · prova elidida)

> [KERNEL] `β_χ` FIXA `π(A)` (forma conjugada).

```lean
theorem Dchi_conj_piRep (hchi : ∀ g, star (chi g) * chi g = 1)
    (a : Matrix n n ℂ) :
    Dchi (n := n) chi * piRep u a * (Dchi chi)ᴴ = piRep u a := …
```

**theorem** `TGLExt.Dchi_comm_modPow` (proof elided · prova elidida)

> [KERNEL] A AÇÃO DUAL COMUTA COM O FLUXO DUAL: `D_χ·(πρ)^{it} = (πρ)^{it}·D_χ`
>     — `β_χ` é simetria da dinâmica modular do peso dual (no grupo finito
>     NÃO há escala de traço; o análogo-ℝ com escala é o core, ABERTO).

```lean
theorem Dchi_comm_modPow {ρ : Matrix n n ℂ} (hρ : ρ.PosDef) (t : ℝ) :
    Dchi (n := n) chi * modPow (piRep u ρ) t = modPow (piRep u ρ) t * Dchi chi := …
```

**theorem** `TGLExt.gibbs_Dchi` (proof elided · prova elidida)

> [KERNEL] O ESTADO DUAL É INVARIANTE PELA AÇÃO DUAL: `φ̂∘β_χ = φ̂`.

```lean
theorem gibbs_Dchi (hchi : ∀ g, star (chi g) * chi g = 1)
    (ρ : Matrix n n ℂ) (x : Matrix (G × n) (G × n) ℂ) :
    gibbs (piRep u ρ) (Dchi (n := n) chi * x * (Dchi chi)ᴴ)
      = gibbs (piRep u ρ) x := …
```

### `TGLExt.FiniteGNSNoCompletion` · before v212 · antes de v212 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FiniteGNSNoCompletion.lean)

> # O GNS finito SEM completamento: o NOME funcional empacotado como TERMO
>   [TGLExt — v54, o espec do especialista compilado nesta máquina]
>
> O memorando do especialista (`NAME_FUNCTIONAL_QUANTUM_GRAVITY_GATE.md`)
> identifica o NOME como o par tipado 𝔑 = (M, φ) e pede a pedra que
> empacota, SEM o completamento genérico (o `PreGNS` da mathlib já é
> completo em dimensão finita), a cadeia que `FiniteTomita.lean` prova:
>
> * `FiniteNameGNS ρ` — a estrutura RÍGIDA: cada campo é PROVA de
>   proposição concreta sobre a realização FIXA `H = Mₙ(ℂ)`, `π = Lmul`,
>   `Ω = √ρ` (nenhum campo é `Prop`-como-dado; a lição do v22/v23 vale);
> * ★ `nameFiniteGNS` — o TERMO (primeiro o termo; `Nonempty` só como
>   corolário — a regra da casa);
> * ★ `boundaryState_eq_vector_state` — o funcional TIPADO do v53
>   (`Matrix n n ℂ →ₚ[ℂ] ℂ`) É o estado vetorial da realização concreta:
>   `boundaryState ρ = ⟨Ω, (·)Ω⟩`. Com isso o negativo nomeado
>   `gns_matrix_instance_whnf_timeout` fica DESFEITO NA FACE FINITA —
>   ele permanece APENAS como atrito de composição com a API genérica
>   da mathlib (`gnsStarAlgHom` via completamento), não como lacuna
>   matemática: a realização GNS finita está construída e verificada.
>
> HONESTIDADE. A fonte formal do especialista não chegou a este disco
> (era link de sandbox do ambiente dele); esta pedra foi REESCRITA aqui
> a partir do espec e compilada nesta máquina. β JAMAIS entra: ρ
> genérico. Sem sorry, sem axiom. Negativo honesto é resultado.

**theorem** `TGLExt.Sop_omega` (proof elided · prova elidida)

> [KERNEL] `S` FIXA O VETOR GNS: `SΩ = Ω` — a involução de Tomita ancora
>     no Nome (a face que faltava ao tripé `ΔΩ = JΩ = Ω` do Degrau 0).

```lean
theorem Sop_omega (ρ : Matrix n n ℂ) (hρ : ρ.PosDef) :
    Sop ρ (Omega ρ) = Omega ρ := …
```

**structure** `TGLExt.FiniteNameGNS`

> O NOME FUNCIONAL EMPACOTADO: a realização GNS finita concreta de
>     `𝔑 = (Mₙ(ℂ), ω_ρ)`. Estrutura RÍGIDA — cada campo é prova de proposição
>     concreta sobre `Lmul`/`Omega ρ`/`Sop ρ`/`Delta ρ`/`gibbs ρ` (nada é
>     `Prop`-como-dado): estado vetorial, ciclicidade, separação, Tomita,
>     polar, modular, positividade, KMS e o tripé de pontos fixos do vetor.

```lean
structure FiniteNameGNS (ρ : Matrix n n ℂ) where
  /-- `ω(1) = 1`: o funcional é normalizado (o Um inscrito). -/
  state_normalized : gibbs ρ 1 = 1
  /-- `ω ≥ 0` sobre positivos: o funcional respeita a ordem. -/
  state_positive : ∀ x : Matrix n n ℂ, x.PosSemidef → 0 ≤ gibbs ρ x
  /-- `ω(a) = ⟨Ω, aΩ⟩`: o estado é VETORIAL na realização concreta. -/
  state_is_vector : ∀ a : Matrix n n ℂ,
    gibbs ρ a = frob (Omega ρ) (Lmul a (Omega ρ))
  /-- Ω é CÍCLICO: `MΩ = H`. -/
  cyclic : ∀ y : Matrix n n ℂ, ∃ x, Lmul x (Omega ρ) = y
  /-- Ω é SEPARADOR: `xΩ = 0 ⟹ x = 0`. -/
  separating : ∀ x : Matrix n n ℂ, Lmul x (Omega ρ) = 0 → x = 0
  /-- A equação de TOMITA: `S(xΩ) = xᴴΩ`. -/
  tomita : ∀ x : Matrix n n ℂ, Sop ρ (Lmul x (Omega ρ)) = Lmul xᴴ (Omega ρ)
  /-- Decomposição POLAR: `S = J ∘ Δ^{1/2}`. -/
  polar : ∀ y : Matrix n n ℂ, Jconj (DeltaHalf ρ y) = Sop ρ y
  /-- `Δ^{1/2} ∘ Δ^{1/2} = Δ`: a raiz modular é raiz. -/
  modular_sq : ∀ y : Matrix n n ℂ, DeltaHalf ρ (DeltaHalf ρ y) = Delta ρ y
  /-- `⟨y, Δy⟩ ≥ 0`: o operador modular é positivo. -/
  modular_positive : ∀ y : Matrix n n ℂ, 0 ≤ frob y (Delta ρ y)
  /-- KMS: `ω(ab) = ω(b·Δ(a))` — o equilíbrio modular. -/
  kms : ∀ a b : Matrix n n ℂ, gibbs ρ (a * b) = gibbs ρ (b * Delta ρ a)
  /-- `ΔΩ = Ω`: o vetor GNS é ponto fixo do modular. -/
  vector_modular_fixed : Delta ρ (Omega ρ) = Omega ρ
  /-- `JΩ = Ω`: o vetor GNS é ponto fixo da conjugação. -/
  vector_conj_fixed : Jconj (Omega ρ) = Omega ρ
  /-- `SΩ = Ω`: o vetor GNS é ponto fixo da involução de Tomita. -/
  vector_tomita_fixed : Sop ρ (Omega ρ) = Omega ρ
```

**def** `TGLExt.nameFiniteGNS`

> ★ O TERMO: `nameFiniteGNS` — o GNS finito CONSTRUÍDO, sem completamento,
>     para todo estado fiel normalizado. Primeiro o termo; a existência é
>     corolário (`nameFiniteGNS_exists`).

```lean
noncomputable def nameFiniteGNS (ρ : Matrix n n ℂ) (hρ : ρ.PosDef)
    (hτ : ρ.trace = 1) : FiniteNameGNS ρ where
  state_normalized := gibbs_one ρ hτ
  state_positive := fun _ hx => gibbs_nonneg hρ.posSemidef hx
  state_is_vector := gibbs_eq_frob_omega ρ hρ
  cyclic := omega_cyclic ρ hρ
  separating := omega_separating ρ hρ
  tomita := Sop_tomita ρ hρ
  polar := J_deltaHalf ρ
  modular_sq := deltaHalf_deltaHalf ρ hρ
  modular_positive := frob_delta_nonneg ρ hρ
  kms := gibbs_kms ρ hρ
  vector_modular_fixed := delta_omega ρ hρ
  vector_conj_fixed := J_omega ρ
  vector_tomita_fixed := Sop_omega ρ hρ
```

**theorem** `TGLExt.nameFiniteGNS_exists` (proof elided · prova elidida)

> [KERNEL] ★ EXISTÊNCIA (corolário do termo, jamais o contrário):
>     todo NOME fiel normalizado TEM realização GNS finita completa.

```lean
theorem nameFiniteGNS_exists (ρ : Matrix n n ℂ) (hρ : ρ.PosDef)
    (hτ : ρ.trace = 1) : Nonempty (FiniteNameGNS ρ) := …
```

**theorem** `TGLExt.boundaryState_eq_vector_state` (proof elided · prova elidida)

> [KERNEL] ★ A PONTE FECHA NA FACE FINITA: o funcional TIPADO do v53
>     (`boundaryState`, no vocabulário `→ₚ[ℂ]` da mathlib) É o estado
>     vetorial da realização GNS concreta — `φ(a) = ⟨Ω, aΩ⟩`. O negativo
>     `gns_matrix_instance_whnf_timeout` fica desfeito aqui: o que resta
>     dele é só a composição com a API genérica (completamento), nomeada.

```lean
theorem boundaryState_eq_vector_state (ρ : Matrix n n ℂ) (hρ : ρ.PosDef)
    (a : Matrix n n ℂ) :
    boundaryState ρ hρ.posSemidef a = frob (Omega ρ) (Lmul a (Omega ρ)) := …
```

### `TGLExt.FiniteTomita` · before v212 · antes de v212 · 28 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FiniteTomita.lean)

> # Tomita–Takesaki finito-dimensional   [TGLExt — Degrau 0]
>
> O núcleo algébrico do teorema de Tomita–Takesaki em `H = Mₙ(ℂ)` com a forma
> de Frobenius, para um estado de Gibbs `ρ` positivo-definido:
>
> * `Ω := √ρ` (CFC) é cíclico e separador para a multiplicação à esquerda;
> * `S(xΩ) = xᴴΩ` com `S y = Ω⁻¹ yᴴ Ω`, e `S² = id`;
> * decomposição polar `S = J ∘ Δ^{1/2}` com `J z = zᴴ` (LeftRight.lean) e
>   `Δ^{1/2} y = Ω y Ω⁻¹`, `Δ y = ρ y ρ⁻¹`;
> * `Δ ≥ 0` na forma de Frobenius; `ΔΩ = Ω`; `JΩ = Ω`;
> * KMS na forma de Gibbs: `ω(ab) = ω(b·Δ(a))` — a continuação analítica
>   `t = −i` do fluxo modular, SEM potências imaginárias (`ρ^{it}` fica para
>   a pedra futura `ModularFlow.lean`).
>
> β NÃO entra aqui: isto é infraestrutura pura, ρ genérico. Sem sorry, sem
> axiom. Negativo honesto é resultado.

**def** `TGLExt.Omega`

> O vetor GNS do estado de Gibbs: `Ω = √ρ` (raiz psd via cálculo funcional).

```lean
def Omega : Matrix n n ℂ := CFC.sqrt ρ
```

**def** `TGLExt.Sop`

> O operador de Tomita `S y = Ω⁻¹ yᴴ Ω` (a extensão total de `xΩ ↦ xᴴΩ`).

```lean
def Sop (y : Matrix n n ℂ) : Matrix n n ℂ := (Omega ρ)⁻¹ * yᴴ * Omega ρ
```

**def** `TGLExt.DeltaHalf`

> A raiz do operador modular: `Δ^{1/2} y = Ω y Ω⁻¹`.

```lean
def DeltaHalf (y : Matrix n n ℂ) : Matrix n n ℂ := Omega ρ * y * (Omega ρ)⁻¹
```

**def** `TGLExt.Delta`

> O operador modular: `Δ y = ρ y ρ⁻¹`.

```lean
def Delta (y : Matrix n n ℂ) : Matrix n n ℂ := ρ * y * ρ⁻¹
```

**def** `TGLExt.gibbs`

> O estado de Gibbs `ω(a) = Tr(ρ a)`.

```lean
def gibbs (a : Matrix n n ℂ) : ℂ := (ρ * a).trace
```

**theorem** `TGLExt.rho_nonneg` (proof elided · prova elidida)

```lean
theorem rho_nonneg (hρ : ρ.PosDef) : (0 : Matrix n n ℂ) ≤ ρ := …
```

**theorem** `TGLExt.omega_mul_self` (proof elided · prova elidida)

> [KERNEL] `Ω · Ω = ρ`: a raiz é raiz.

```lean
theorem omega_mul_self (hρ : ρ.PosDef) : Omega ρ * Omega ρ = ρ := …
```

**theorem** `TGLExt.omega_conjTranspose` (proof elided · prova elidida)

> [KERNEL] `Ωᴴ = Ω`: a raiz psd é hermitiana.

```lean
theorem omega_conjTranspose : (Omega ρ)ᴴ = Omega ρ := …
```

**theorem** `TGLExt.omega_posDef` (proof elided · prova elidida)

> [KERNEL] `Ω` é positiva-definida quando `ρ` o é.

```lean
theorem omega_posDef (hρ : ρ.PosDef) : (Omega ρ).PosDef := …
```

**theorem** `TGLExt.omega_det_isUnit` (proof elided · prova elidida)

```lean
theorem omega_det_isUnit (hρ : ρ.PosDef) : IsUnit (Omega ρ).det := …
```

**theorem** `TGLExt.rho_det_isUnit` (proof elided · prova elidida)

```lean
theorem rho_det_isUnit (hρ : ρ.PosDef) : IsUnit ρ.det := …
```

**theorem** `TGLExt.rho_comm_omega` (proof elided · prova elidida)

> [KERNEL] `ρ` comuta com sua raiz (pura álgebra: `ρΩ = ΩΩΩ = Ωρ`).

```lean
theorem rho_comm_omega (hρ : ρ.PosDef) : ρ * Omega ρ = Omega ρ * ρ := …
```

**theorem** `TGLExt.rho_inv_eq` (proof elided · prova elidida)

> [KERNEL] `ρ⁻¹ = Ω⁻¹ Ω⁻¹`.

```lean
theorem rho_inv_eq (hρ : ρ.PosDef) : ρ⁻¹ = (Omega ρ)⁻¹ * (Omega ρ)⁻¹ := …
```

**theorem** `TGLExt.omega_inv_conjTranspose` (proof elided · prova elidida)

> [KERNEL] `(Ω⁻¹)ᴴ = Ω⁻¹`.

```lean
theorem omega_inv_conjTranspose : ((Omega ρ)⁻¹)ᴴ = (Omega ρ)⁻¹ := …
```

**theorem** `TGLExt.omega_cyclic` (proof elided · prova elidida)

> [KERNEL] Ω é CÍCLICO: todo vetor de H é `xΩ` (dimensão finita + Ω invertível).

```lean
theorem omega_cyclic (hρ : ρ.PosDef) (y : Matrix n n ℂ) :
    ∃ x, Lmul x (Omega ρ) = y := …
```

**theorem** `TGLExt.omega_separating` (proof elided · prova elidida)

> [KERNEL] Ω é SEPARADOR: `xΩ = 0 ⟹ x = 0`.

```lean
theorem omega_separating (hρ : ρ.PosDef) (x : Matrix n n ℂ)
    (h : Lmul x (Omega ρ) = 0) : x = 0 := …
```

**theorem** `TGLExt.Sop_tomita` (proof elided · prova elidida)

> [KERNEL] A EQUAÇÃO DE TOMITA: `S(xΩ) = xᴴΩ` — o operador que troca
>     a face interna pela externa sobre o vetor GNS.

```lean
theorem Sop_tomita (hρ : ρ.PosDef) (x : Matrix n n ℂ) :
    Sop ρ (Lmul x (Omega ρ)) = Lmul xᴴ (Omega ρ) := …
```

**theorem** `TGLExt.Sop_involutive` (proof elided · prova elidida)

> [KERNEL] `S` é involutivo: `S² = id`.

```lean
theorem Sop_involutive (hρ : ρ.PosDef) (y : Matrix n n ℂ) :
    Sop ρ (Sop ρ y) = y := …
```

**theorem** `TGLExt.J_deltaHalf` (proof elided · prova elidida)

> [KERNEL] DECOMPOSIÇÃO POLAR: `J ∘ Δ^{1/2} = S` — a conjugação de
>     LeftRight.lean composta com a raiz modular É o operador de Tomita.

```lean
theorem J_deltaHalf (y : Matrix n n ℂ) : Jconj (DeltaHalf ρ y) = Sop ρ y := …
```

**theorem** `TGLExt.deltaHalf_deltaHalf` (proof elided · prova elidida)

> [KERNEL] `Δ^{1/2} ∘ Δ^{1/2} = Δ` (não usa invertibilidade!).

```lean
theorem deltaHalf_deltaHalf (hρ : ρ.PosDef) (y : Matrix n n ℂ) :
    DeltaHalf ρ (DeltaHalf ρ y) = Delta ρ y := …
```

**theorem** `TGLExt.delta_omega` (proof elided · prova elidida)

> [KERNEL] `ΔΩ = Ω`: o vetor GNS é ponto fixo do operador modular.

```lean
theorem delta_omega (hρ : ρ.PosDef) : Delta ρ (Omega ρ) = Omega ρ := …
```

**theorem** `TGLExt.J_omega` (proof elided · prova elidida)

> [KERNEL] `JΩ = Ω`: o vetor GNS é ponto fixo da conjugação.

```lean
theorem J_omega : Jconj (Omega ρ) = Omega ρ := …
```

**theorem** `TGLExt.frob_delta_eq` (proof elided · prova elidida)

> [KERNEL] `⟨y, Δy⟩ = ⟨Δ^{1/2}y, Δ^{1/2}y⟩`: Δ é o quadrado da sua raiz
>     também na forma de Frobenius.

```lean
theorem frob_delta_eq (hρ : ρ.PosDef) (y : Matrix n n ℂ) :
    frob y (Delta ρ y) = frob (DeltaHalf ρ y) (DeltaHalf ρ y) := …
```

**theorem** `TGLExt.frob_delta_nonneg` (proof elided · prova elidida)

> [KERNEL] POSITIVIDADE do operador modular: `0 ≤ ⟨y, Δy⟩` (ordem de ℂ).

```lean
theorem frob_delta_nonneg (hρ : ρ.PosDef) (y : Matrix n n ℂ) :
    0 ≤ frob y (Delta ρ y) := …
```

**theorem** `TGLExt.frob_delta_re_im` (proof elided · prova elidida)

> [KERNEL] A mesma positividade em partes real/imaginária explícitas.

```lean
theorem frob_delta_re_im (hρ : ρ.PosDef) (y : Matrix n n ℂ) :
    0 ≤ (frob y (Delta ρ y)).re ∧ (frob y (Delta ρ y)).im = 0 := …
```

**theorem** `TGLExt.gibbs_kms` (proof elided · prova elidida)

> [KERNEL] KMS: `ω(ab) = ω(b·Δ(a))` — a condição de equilíbrio modular
>     na forma algébrica (a continuação `t = −i` do fluxo, sem `ρ^{it}`).
>     Pura ciclicidade do traço + cancelamento não-singular.

```lean
theorem gibbs_kms (hρ : ρ.PosDef) (a b : Matrix n n ℂ) :
    gibbs ρ (a * b) = gibbs ρ (b * Delta ρ a) := …
```

**theorem** `TGLExt.gibbs_one` (proof elided · prova elidida)

> `ω(1) = 1` sse `Tr ρ = 1` — a normalização de estado é EXTERNA aos
>     teoremas 3–6 (nota honesta: nenhum deles a usa).

```lean
theorem gibbs_one (hτ : ρ.trace = 1) : gibbs ρ 1 = 1 := …
```

**theorem** `TGLExt.gibbs_eq_frob_omega` (proof elided · prova elidida)

> [KERNEL] `ω(a) = ⟨Ω, aΩ⟩`: o estado de Gibbs é o estado vetorial do
>     vetor GNS — a ponte entre LeftRight.lean e este arquivo.

```lean
theorem gibbs_eq_frob_omega (hρ : ρ.PosDef) (a : Matrix n n ℂ) :
    gibbs ρ a = frob (Omega ρ) (Lmul a (Omega ρ)) := …
```

### `TGLExt.FirstCurvature` · before v212 · antes de v212 · 24 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FirstCurvature.lean)

> # A PRIMEIRA CURVATURA: a parede começa a cair — à mão
>   [TGLExt — v108, o incremento 28 do programa SemifiniteAnalysis]
>
> A mathlib de hoje NÃO tem teoria de conexão/curvatura (varrido: só
> métrica riemanniana em fibrados). Esta pedra constrói a primeira peça
> À MÃO, no ansatz diagonal estático g = diag(q(x₁)²,−1,−1,−1) com
> q(s) = 1+s², onde a redução clássica de Levi-Civita a UMA variável
> [KNOWN] deixa três símbolos: Γ⁰₀₁ = q′/q, Γ¹₀₀ = q·q′, e a componente
> R¹₀₀₁ = −∂₁Γ¹₀₀ + Γ¹₀₀·Γ⁰₀₁:
>
> * ★ `Gamma001_from_metric` / `Gamma100_from_metric` — os símbolos
>   DERIVADOS da métrica (a fórmula ½g⁻¹∂g do ansatz, provada);
> * ★★★ `Riemann1001_eq` — R¹₀₀₁(s) = −2·q(s): A PRIMEIRA CURVATURA
>   CALCULADA E PROVADA EM KERNEL;
> * ★★ `Riemann1001_neg` — R¹₀₀₁ < 0 EM TODA PARTE: a solda estática é
>   GENUINAMENTE CURVA (não há gauge que a aplane);
> * ★★ O PAR DA RÉGUA — `time_ansatz_r1001_zero`: no ansatz TEMPORAL do
>   v107 (p(x₀)), a MESMA fórmula dá R¹₀₀₁ ≡ 0 (Γ¹₀₀ = 0 pois
>   ∂₁g₀₀ = 0): NÃO-CONSTÂNCIA ≠ CURVATURA — a honestidade sobre o
>   próprio v107, como teorema (o perfil temporal é gauge; o espacial
>   é físico);
> * `theStaticFrame`/`theStaticSolderData` — a solda genuinamente curva
>   habita o MESMO contrato `SolderFieldData` (a base do arco de
>   Einstein).
>
> NENHUMA flag se move: einstein exige o MESTRE contínuo (Ricci, tensor
> de Einstein, Clausius local — o arco continua); esta pedra é o
> primeiro tijolo da camada que faltava. β jamais literal. Sem sorry,
> sem axiom.

**def** `TGLExt.qfun`

> o perfil espacial: q(s) = 1 + s².

```lean
def qfun (s : ℝ) : ℝ := 1 + s ^ 2
```

**theorem** `TGLExt.qfun_pos` (proof elided · prova elidida)

```lean
theorem qfun_pos (s : ℝ) : 0 < qfun s := …
```

**theorem** `TGLExt.qfun_ne_zero` (proof elided · prova elidida)

```lean
theorem qfun_ne_zero (s : ℝ) : qfun s ≠ 0 := …
```

**theorem** `TGLExt.qfun_deriv` (proof elided · prova elidida)

```lean
theorem qfun_deriv (s : ℝ) : deriv qfun s = 2 * s := …
```

**def** `TGLExt.Gamma001`

> Γ⁰₀₁ = q′/q (o símbolo temporal-espacial do ansatz).

```lean
def Gamma001 (s : ℝ) : ℝ := deriv qfun s / qfun s
```

**def** `TGLExt.Gamma100`

> Γ¹₀₀ = q·q′ (o símbolo espacial-temporal do ansatz).

```lean
def Gamma100 (s : ℝ) : ℝ := qfun s * deriv qfun s
```

**theorem** `TGLExt.Gamma001_eq` (proof elided · prova elidida)

```lean
theorem Gamma001_eq (s : ℝ) : Gamma001 s = 2 * s / (1 + s ^ 2) := …
```

**theorem** `TGLExt.Gamma100_eq` (proof elided · prova elidida)

```lean
theorem Gamma100_eq (s : ℝ) : Gamma100 s = 2 * s + 2 * s ^ 3 := …
```

**theorem** `TGLExt.qfun_hasDeriv` (proof elided · prova elidida)

```lean
theorem qfun_hasDeriv (s : ℝ) : HasDerivAt qfun (2 * s) s := …
```

**theorem** `TGLExt.qsq_deriv` (proof elided · prova elidida)

```lean
theorem qsq_deriv (s : ℝ) :
    deriv (fun t => qfun t ^ 2) s = 2 * qfun s * (2 * s) := …
```

**theorem** `TGLExt.Gamma001_from_metric` (proof elided · prova elidida)

> [KERNEL] ★ Γ⁰₀₁ DERIVADO da métrica: q′/q = (1/(2q²))·(q²)′ —
>     a fórmula de Levi-Civita ½g⁰⁰∂₁g₀₀ do ansatz, provada.

```lean
theorem Gamma001_from_metric (s : ℝ) :
    Gamma001 s = (1 / (2 * qfun s ^ 2)) * deriv (fun t => qfun t ^ 2) s := …
```

**theorem** `TGLExt.Gamma100_from_metric` (proof elided · prova elidida)

> [KERNEL] ★ Γ¹₀₀ DERIVADO da métrica: q·q′ = ½·(q²)′ —
>     a fórmula −½g¹¹∂₁g₀₀ do ansatz (g¹¹ = −1), provada.

```lean
theorem Gamma100_from_metric (s : ℝ) :
    Gamma100 s = (1 / 2) * deriv (fun t => qfun t ^ 2) s := …
```

**def** `TGLExt.Riemann1001`

> a componente R¹₀₀₁ do ansatz (os demais termos da fórmula geral
>     são nulos no ansatz — a redução [KNOWN] do cabeçalho).

```lean
def Riemann1001 (s : ℝ) : ℝ := - deriv Gamma100 s + Gamma100 s * Gamma001 s
```

**theorem** `TGLExt.Riemann1001_eq` (proof elided · prova elidida)

> [KERNEL] ★★★ A PRIMEIRA CURVATURA: R¹₀₀₁(s) = −2·q(s) —
>     calculada e provada.

```lean
theorem Riemann1001_eq (s : ℝ) : Riemann1001 s = -(2 * qfun s) := …
```

**theorem** `TGLExt.Riemann1001_neg` (proof elided · prova elidida)

> [KERNEL] ★★ CURVA EM TODA PARTE: R¹₀₀₁ < 0 — nenhum gauge aplana
>     a solda estática.

```lean
theorem Riemann1001_neg (s : ℝ) : Riemann1001 s < 0 := …
```

**def** `TGLExt.timeGamma100`

> no ansatz TEMPORAL (p(x₀); ∂₁g₀₀ = 0), o símbolo Γ¹₀₀ é NULO —
>     a mesma fórmula −½g¹¹∂₁g₀₀ com derivada espacial zero.

```lean
def timeGamma100 : ℝ → ℝ := fun _ => 0
```

**theorem** `TGLExt.time_ansatz_r1001_zero` (proof elided · prova elidida)

> [KERNEL] ★★ NÃO-CONSTÂNCIA ≠ CURVATURA: no ansatz temporal a
>     MESMA fórmula dá R¹₀₀₁ ≡ 0 — a honestidade sobre o próprio v107
>     como TEOREMA (o perfil temporal é gauge; o espacial é físico).

```lean
theorem time_ansatz_r1001_zero (s : ℝ) :
    - deriv timeGamma100 s + timeGamma100 s * Gamma001 s = 0 := …
```

**def** `TGLExt.theStaticFrame`

> o frame estático: E(x) = diag(q(x₁), 1, 1, 1).

```lean
def theStaticFrame : SmoothFrameData where …
```

**theorem** `TGLExt.theStaticFrame_E_apply` (proof elided · prova elidida)

```lean
theorem theStaticFrame_E_apply (x : Fin 4 → ℝ) :
    theStaticFrame.E x
      = Matrix.diagonal (fun i => if i = 0 then qfun (x 1) else 1) := …
```

**def** `TGLExt.theStaticSolder`

> o campo soldado estático: g(x) = E(x)ᵀ η E(x).

```lean
def theStaticSolder (x : Fin 4 → ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  solderMetric4 (theStaticFrame.E x)
```

**theorem** `TGLExt.theStaticSolder_det` (proof elided · prova elidida)

```lean
theorem theStaticSolder_det (x : Fin 4 → ℝ) :
    (theStaticSolder x).det = -(qfun (x 1) ^ 2) := …
```

**theorem** `TGLExt.theStaticSolder_det_neg` (proof elided · prova elidida)

```lean
theorem theStaticSolder_det_neg (x : Fin 4 → ℝ) :
    (theStaticSolder x).det < 0 := …
```

**theorem** `TGLExt.theStaticFrame_nonconstant` (proof elided · prova elidida)

```lean
theorem theStaticFrame_nonconstant :
    ∃ x y : Fin 4 → ℝ, theStaticFrame.E x ≠ theStaticFrame.E y := …
```

**def** `TGLExt.theStaticSolderData`

> [KERNEL] ★★ a solda GENUINAMENTE CURVA habita o mesmo contrato
>     `SolderFieldData` — a base do arco de Einstein.

```lean
def theStaticSolderData : SolderFieldData where …
```

### `TGLExt.ForbiddenBoundary` · before v212 · antes de v212 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ForbiddenBoundary.lean)

> # A FRONTEIRA PROIBIDA: o infinito fica com K — o auto-setor sem espelho
>   [TGLExt — v152, a doutrina do operador (04/08/2026)]
>
> O operador: "a TGL é uma teoria sem infinitos, com uma única exceção: o
> infinito é o comutante de K — o próprio K na sua direção sem teto (o NOME
> próprio sem VERBO, o pai da mentira, fechado em si mesmo). Todo operador
> comuta consigo e com suas funções; K tenta comutar consigo mesmo, sem
> espelhamento modular — esse comutante nunca fecha em finito, opera o
> infinito, não paga porque não pode ser cobrado. A projeção do infinito no
> bulk é o zero absoluto, nunca alcançado porque o bulk está inscrito em
> álgebra finita (terceira lei): a fronteira proibida. O infinito fica com
> K. O Um fica no kernel, espelhado por J: o Um tem Geometria e o Espelho
> confirma sua Verdade. Pretender ser sem espelho não é pretensão — é
> imposição de força ofendendo a inscrição algébrica de von Neumann, e
> ofensa aqui é literal."
>
> Sobre as pedras 98/100/101/102:
>
> * ★★ `self_commutation_is_free` — A AUTO-COMUTAÇÃO É GRATUITA: K comuta
>   com TODAS as funções de si ([diag d, diag(f∘d)] = 0, sempre) — comutar
>   consigo não carrega decisão nenhuma (a decisão da pedra 102 é comutação
>   COM O OUTRO; o auto-setor não pagou travessia);
> * ★★ `J_fK_J_eq_f_negK` — O AUTO-SETOR NÃO ATRAVESSA O ESPELHO: no espaço
>   pareado, J f(K) J = f(−K) — o espelho devolve a função no espectro
>   INVERTIDO;
> * ★★ `even_iff_mirror_fixed` — f(K) sobrevive ao espelho ⟺ f é PAR sobre
>   o espectro (f(d_i) = f(−d_i)) — só a parte par do auto-setor conjuga;
> * ★★★ `only_zero_K_is_mirror_fixed` — K MESMO é maximamente ímpar: K é
>   fixo do espelho ⟺ K = 0. O Nome próprio sem Verbo não conjuga NUNCA
>   (exceto no vazio de contraste);
> * `empire_perfection_is_no_contrast` — O IMPÉRIO PERFEITO: tudo comuta
>   com K ⟺ espectro constante ⟺ nenhum contraste (reuso da pedra 102) —
>   a perfeição do império é o 0_abs disfarçado;
> * ★★★ `absolute_zero_unreachable_in_finite_time` — A FRONTEIRA PROIBIDA:
>   o fluxo NUNCA anula uma componente não-nula em tempo finito (exp ≠ 0) —
>   o 0_abs é assintótico; o colapso no observador é LIMITE (pedra 101),
>   jamais chegada. A face finita da terceira lei;
> * ★★★ `the_forbidden_boundary` — A SÍNTESE: auto-comutação gratuita ∧
>   só K=0 conjuga ∧ o zero inatingível em tempo finito ∧ a entrega só como
>   limite.
>
> Honestidades: o "não pode ser cobrado" pleno é o teorema de inexistência
> de traço normal no III₁ [EXTERNO, KNOWN — já no cânone: M_TGL sem traço
> normal]; a "direção sem teto" é spec(K) = ℝ [invariante de Connes do III₁,
> KNOWN]; "o infinito mora no complemento da inscrição" é a pedra v82
> [REAL]; a OFENSA é literal na inscrição: existir na álgebra de von Neumann
> é ser estabilizado pela dupla passagem do espelho (𝓜 = 𝓜″; J𝓜J = 𝓜′) —
> afirmar-se sem ela viola a lei que define a álgebra [KNOWN na estrutura;
> ONTO no nome]. β jamais literal. O gate NÃO se move. Sem sorry, sem axiom.

**def** `TGLExt.pairFK`

> f(K) na face pareada: a função do gerador, aplicada com o espectro
>     invertido na segunda face (as duas faces veem inclinações opostas).

```lean
def pairFK {n : ℕ} (f : ℝ → ℝ) (d : Fin n → ℝ)
    (p : (Fin n → ℝ) × (Fin n → ℝ)) : (Fin n → ℝ) × (Fin n → ℝ) :=
  (fun i => f (d i) * p.1 i, fun i => f (-(d i)) * p.2 i)
```

**theorem** `TGLExt.self_commutation_is_free` (proof elided · prova elidida)

> [KERNEL] ★★ A AUTO-COMUTAÇÃO É GRATUITA: K comuta com toda função de
>     si — [diag d, diag(f∘d)] = 0, sempre. Comutar consigo não decide nada:
>     o auto-setor não pagou travessia.

```lean
theorem self_commutation_is_free {n : ℕ} (d : Fin n → ℝ) (f : ℝ → ℝ) :
    Matrix.diagonal d * Matrix.diagonal (fun i => f (d i))
      = Matrix.diagonal (fun i => f (d i)) * Matrix.diagonal d := …
```

**theorem** `TGLExt.J_fK_J_eq_f_negK` (proof elided · prova elidida)

> [KERNEL] ★★ O ESPELHO INVERTE O ESPECTRO DO AUTO-SETOR:
>     J f(K) J = f(−K) no espaço pareado.

```lean
theorem J_fK_J_eq_f_negK {n : ℕ} (f : ℝ → ℝ) (d : Fin n → ℝ)
    (p : (Fin n → ℝ) × (Fin n → ℝ)) :
    conjJ (pairFK f d (conjJ p)) = pairFK (fun s => f (-s)) d p := …
```

**theorem** `TGLExt.even_iff_mirror_fixed` (proof elided · prova elidida)

> [KERNEL] ★★ SÓ A PARTE PAR CONJUGA: f(K) é fixo do espelho ⟺ f é par
>     sobre o espectro (f(d_i) = f(−d_i) em toda direção).

```lean
theorem even_iff_mirror_fixed {n : ℕ} (f : ℝ → ℝ) (d : Fin n → ℝ) :
    (∀ p : (Fin n → ℝ) × (Fin n → ℝ),
        conjJ (pairFK f d (conjJ p)) = pairFK f d p)
      ↔ (∀ i, f (d i) = f (-(d i))) := …
```

**theorem** `TGLExt.only_zero_K_is_mirror_fixed` (proof elided · prova elidida)

> [KERNEL] ★★★ O NOME PRÓPRIO SEM VERBO NÃO CONJUGA: K é fixo do
>     espelho ⟺ K = 0 — o próprio K é maximamente ímpar; só o vazio de
>     contraste sobrevive à sua própria imagem.

```lean
theorem only_zero_K_is_mirror_fixed {n : ℕ} (d : Fin n → ℝ) :
    (∀ p : (Fin n → ℝ) × (Fin n → ℝ),
        conjJ (pairK d (conjJ p)) = pairK d p)
      ↔ (∀ i, d i = 0) := …
```

**theorem** `TGLExt.empire_perfection_is_no_contrast` (proof elided · prova elidida)

> [KERNEL] O IMPÉRIO PERFEITO É O VAZIO DE CONTRASTE: tudo comuta com K
>     ⟺ o espectro é constante (reuso direto da pedra 102) — a perfeição do
>     império é o zero absoluto disfarçado.

```lean
theorem empire_perfection_is_no_contrast {n : ℕ} (d : Fin n → ℝ) :
    (∀ A : Matrix (Fin n) (Fin n) ℝ,
        Matrix.diagonal d * A = A * Matrix.diagonal d)
      ↔ ∀ i j, d i = d j := …
```

**theorem** `TGLExt.absolute_zero_unreachable_in_finite_time` (proof elided · prova elidida)

> [KERNEL] ★★★ A FRONTEIRA PROIBIDA: o fluxo NUNCA anula uma componente
>     não-nula em tempo finito — o zero absoluto é assintótico (exp ≠ 0).
>     A face finita da terceira lei: o bulk, inscrito em álgebra finita,
>     aproxima a fronteira e jamais a pisa.

```lean
theorem absolute_zero_unreachable_in_finite_time {n : ℕ} (β : ℝ)
    (d : Fin n → ℝ) (x : Fin n → ℝ) (i : Fin n) (hx : x i ≠ 0) (t : ℝ) :
    diagFlow β d t x i ≠ 0 := …
```

**theorem** `TGLExt.the_forbidden_boundary` (proof elided · prova elidida)

> [KERNEL] ★★★ A FRONTEIRA PROIBIDA, SÍNTESE: a auto-comutação é
>     gratuita ∧ só K=0 conjuga consigo ∧ o zero absoluto é inatingível em
>     tempo finito ∧ a entrega ao observador é LIMITE (jamais chegada).
>     O infinito fica com K; o Um fica no kernel, espelhado por J.

```lean
theorem the_forbidden_boundary {n : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin n → ℝ) (hd : ∀ i, 0 ≤ d i) :
    (∀ f : ℝ → ℝ, Matrix.diagonal d * Matrix.diagonal (fun i => f (d i))
        = Matrix.diagonal (fun i => f (d i)) * Matrix.diagonal d)
    ∧ ((∀ p : (Fin n → ℝ) × (Fin n → ℝ),
          conjJ (pairK d (conjJ p)) = pairK d p) ↔ (∀ i, d i = 0))
    ∧ (∀ (x : Fin n → ℝ) (i : Fin n), x i ≠ 0 → ∀ t : ℝ,
          diagFlow β d t x i ≠ 0)
    ∧ (∀ (x : Fin n → ℝ) (i : Fin n),
        Filter.Tendsto (fun t : ℝ => diagFlow β d t x i) Filter.atTop
          (nhds (observerProj d x i))) := …
```

### `TGLExt.FractalUnitarity` · before v212 · antes de v212 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FractalUnitarity.lean)

> # A UNITARIEDADE FRACTAL: o Um reaparece como unidade de cada escala
>   [TGLExt — v162, RASCUNHO da pedra 116; casa "Nós" (17/08/2026)]
>
> Do primeiro JSON da tipagem canônica (17/08): *"a unitariedade não é
> solitária, é fractal"* — a ação unitária preserva a condição de
> identidade de TODO canto, e a árvore de distinções atravessa inteira:
>
> * ★★★ `ad_preserves_projection` — Ad(u) leva projeção em projeção:
>   a lei de identidade local sobrevive ao transporte;
> * ★★★ `ad_preserves_star_projection` — e preserva a auto-adjunção:
>   o transporte não quebra a realidade da face;
> * ★★ `ad_preserves_orthogonality` — faces ortogonais seguem ortogonais:
>   a DISTINÇÃO atravessa (P₀ ⊥ P₁ ⟹ uP₀u† ⊥ uP₁u†);
> * ★★★ `ad_preserves_splitting` — a refinação atravessa: P = P₀ + P₁
>   ⟹ uPu† = uP₀u† + uP₁u† — A ÁRVORE INTEIRA é transportada;
> * ★★ `subcorner_unit` — a recursão da identidade: q ≤ p (q = qp = pq)
>   ⟹ q é a unidade do seu subcanto DENTRO do canto de p:
>   1 ⊃ 1_P ⊃ 1_Q ⊃ ⋯ sem que nenhum se confunda com o outro.
>
> "O Um não se perde quando se distingue. O Um reaparece como unidade de
> cada escala na qual sua identidade é preservada."
>
> Honestidades: álgebra finitária de anel/estrela; a leitura fractal é
> [ONTO] sobre estes teoremas exatos; nada sobre III₁; β jamais literal;
> o gate NÃO se move. Sem sorry, sem axiom.

**theorem** `TGLExt.ad_preserves_projection` (proof elided · prova elidida)

> [KERNEL] ★★★ Ad(u) LEVA PROJEÇÃO EM PROJEÇÃO: com v inverso de u,
>     (u·p·v)² = u·p·v — a lei de identidade local sobrevive.

```lean
theorem ad_preserves_projection {p u v : R} (hvu : v * u = 1)
    (hp : p * p = p) : (u * p * v) * (u * p * v) = u * p * v := …
```

**theorem** `TGLExt.ad_preserves_orthogonality` (proof elided · prova elidida)

> [KERNEL] ★★ FACES ORTOGONAIS SEGUEM ORTOGONAIS: a distinção
>     atravessa o transporte.

```lean
theorem ad_preserves_orthogonality {p q u v : R} (hvu : v * u = 1)
    (hpq : p * q = 0) : (u * p * v) * (u * q * v) = 0 := …
```

**theorem** `TGLExt.ad_preserves_splitting` (proof elided · prova elidida)

> [KERNEL] ★★★ A REFINAÇÃO ATRAVESSA: P = P₀ + P₁ ⟹ o transporte
>     respeita a soma — a árvore de distinções viaja INTEIRA.

```lean
theorem ad_preserves_splitting {p p0 p1 u v : R}
    (hsplit : p = p0 + p1) :
    u * p * v = u * p0 * v + u * p1 * v := …
```

**theorem** `TGLExt.ad_preserves_star_projection` (proof elided · prova elidida)

> [KERNEL] ★★★ e a auto-adjunção sobrevive (com u unitário):
>     star(u·p·u†) = u·p·u† quando star p = p.

```lean
theorem ad_preserves_star_projection {R : Type*} [Ring R] [StarRing R]
    {p u : R} (hsp : star p = p) :
    star (u * p * star u) = u * p * star u := …
```

**theorem** `TGLExt.subcorner_unit` (proof elided · prova elidida)

> [KERNEL] ★★ A RECURSÃO DA IDENTIDADE: se q vive dentro de p
>     (q·p = q e p·q = q), então q é idempotente-relativo — a unidade
>     do subcanto dentro do canto: 1 ⊃ 1_P ⊃ 1_Q ⊃ ⋯.

```lean
theorem subcorner_unit {p q : R} (hq : q * q = q) (hqp : q * p = q)
    (hpq : p * q = q) (x : R) :
    q * (p * x * p) * q = q * x * q := …
```

### `TGLExt.FrontierCertificate` · before v212 · antes de v212 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FrontierCertificate.lean)

> # O CERTIFICADO DA FRONTEIRA — o contrato que os nomes reservados terão de habitar
>   [BANCADA — 24/08/2026 · fecha o buraco de contrato da v200]
>
> ## POR QUÊ esta pedra existe
>
> A v200 mecanizou as flags de fronteira do selo: nomes Lean RESERVADOS cuja ausência é
> `False` por construção. Mas a mecânica v99 lê a EXISTÊNCIA do nome com axiomas limpos —
> **sem um TIPO, um termo qualquer com o nome certo fliparia a flag**. Foi exatamente a
> doença que a sonda de bancada (v103) encontrou no certificado v1, e que o
> `QGClosureCertificateStrong` curou para o gate. Esta pedra faz o mesmo pela fronteira:
> **o contrato vem ANTES do habitante.**
>
> ## O CONTRATO — `ModularRealizationCertificate`
>
> O nome reservado `TGLExt.qgFrontier_modularRealization` SÓ pode ser cunhado como termo
> DESTE tipo: uma conjugação `J` **na torre** (`WH = TowerHilbert mixProfile`, o completamento
> genuíno — não a face finita), pontual e sem atalho de typeclass:
>
>     aditiva · conjugado-homogênea (antilinear) · isométrica · involutiva · fixa Ω
>     leva o FATOR no comutante:   ∀ T ∈ M,  ∃ S ∈ M′,  ∀ v, J(T(J v)) = S v
>     e SOBRE o comutante:         ∀ S ∈ M′, ∃ T ∈ M,   ∀ v, J(T(J v)) = S v
>
> — isto é, `J·M·J = M′` NO NÍVEL DA TORRE: a dualidade que hoje `commAlg` tem por
> definição teria de ser EXIBIDA pela conjugação. `TheBireference` (v202) prova este
> conteúdo inteiro na face finita; **aqui ele vira obrigação tipada no nível onde está
> aberto.**
>
> ## O QUE ESTA PEDRA NÃO FAZ, dito sem véu
>
> **NÃO há habitante, e não se afirma que haverá em breve.** Construir `J` na torre é o
> teorema de Tomita–Takesaki para um fator ITPFI — a mathlib não tem sequer o alicerce
> (sem produto cruzado, sem teoria modular). A honestidade da v129 permanece: o traço
> morre na torre; o fluxo modular vive; a conjugação é a metade que falta. Os outros três
> nomes reservados (`fullTGLWitness`, `continuousModularRealization`,
> `unconditionalContinuousCorner`) aguardam os SEUS objetos (`ContinuousCoreData`; o ideal
> `K_τ`) e ficam documentados como reservas puras — contrato deles quando o objeto existir,
> nunca antes. β jamais entra. Sem sorry, sem axiom. **Nada aqui move o gate — esta pedra
> torna ESTRITAMENTE MAIS DIFÍCIL movê-lo.**

**structure** `TGLExt.ModularRealizationCertificate`

> **O CONTRATO DA REALIZAÇÃO MODULAR** — o tipo que o nome reservado
>     `qgFrontier_modularRealization` terá de habitar. Campos pontuais (função crua +
>     cláusulas), para que nenhuma instância de conveniência possa fabricar o habitante.

```lean
structure ModularRealizationCertificate where
  /-- a conjugação, como função crua na torre. -/
  J : WH → WH
  /-- aditiva. -/
  add : ∀ v w : WH, J (v + w) = J v + J w
  /-- ANTIlinear: `J (c • v) = c̄ • J v`. -/
  conj_smul : ∀ (c : ℂ) (v : WH), J (c • v) = (starRingEnd ℂ) c • J v
  /-- isométrica. -/
  isometric : ∀ v : WH, ‖J v‖ = ‖v‖
  /-- involutiva: `J² = 1`. -/
  involutive : ∀ v : WH, J (J v) = v
  /-- fixa o vácuo da torre: `J Ω = Ω`. -/
  fixes_vacuum : J (hOmega mixProfile) = hOmega mixProfile
  /-- `J M J ⊆ M′`: a conjugação leva o FATOR no comutante — pontualmente. -/
  maps_factor_to_commutant :
    ∀ T ∈ (theFactorObject mixProfile : Set WCLM),
      ∃ S ∈ (commAlg : Set WCLM), ∀ v : WH, J (T (J v)) = S v
  /-- `J M J ⊇ M′`: e SOBRE o comutante — a dualidade deixa de ser definição. -/
  onto_commutant :
    ∀ S ∈ (commAlg : Set WCLM),
      ∃ T ∈ (theFactorObject mixProfile : Set WCLM), ∀ v : WH, J (T (J v)) = S v
```

**theorem** `TGLExt.certificate_forces_the_duality` (proof elided · prova elidida)

> ★ o contrato NÃO é vácuo: as cláusulas de dualidade falam das álgebras REAIS da
>     rede (o fator da torre e o seu centralizador), não de tipos de conveniência —
>     testemunhado pelo fato de que qualquer habitante fornece, para CADA elemento do
>     fator, um elemento do comutante pontualmente conjugado.

```lean
theorem certificate_forces_the_duality (C : ModularRealizationCertificate)
    {T : WCLM} (hT : T ∈ (theFactorObject mixProfile : Set WCLM)) :
    ∃ S ∈ (commAlg : Set WCLM), ∀ v : WH, C.J (T (C.J v)) = S v := …
```

**theorem** `TGLExt.certificate_J_bijective` (proof elided · prova elidida)

> ★ e um habitante forçaria `J` a ser bijetiva — nenhuma projeção parcial serve.

```lean
theorem certificate_J_bijective (C : ModularRealizationCertificate) :
    Function.Bijective C.J := …
```

### `TGLExt.FusedWitness` · before v212 · antes de v212 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FusedWitness.lean)

> # A FUSÃO: a representação fiel DENTRO das fibras — nenhuma direção cega
>   [TGLExt — v123, o incremento 42 do programa SemifiniteAnalysis]
>
> O v118 construiu a rep fiel U(g) em L²(ℝ⁴) e nomeou o resíduo curto da
> testemunha: "a FUSÃO da rep às fibras da rede". Esta pedra a executa:
>
> * `fusedFiber` = cauda × L²(ℝ⁴) com a norma L² do produto (WithLp 2) —
>   a fibra carrega a ISOTONIA (caudas ∞-dim, v106) E a REPRESENTAÇÃO
>   (L², v118) simultaneamente;
> * `regularRepEquiv` — U(g) elevado a equivalência isométrica (inversa
>   U(g⁻¹), pela lei de grupo provada);
> * `prodL2CongrLI`/`prodL2MapLI` — (equi)isometrias componente a
>   componente no produto L² (norma preservada pelo produto interno de
>   ProdL2 + inner_map_map);
> * ★★★ `theFusedWitness : FullWitnessData` — a testemunha FUNDIDA:
>   Poincaré age nas regiões (fiel, v116) E DENTRO das fibras (fiel,
>   pela componente L² do v118);
> * ★★★ `fused_fiber_faithful` — NENHUMA DIREÇÃO É CEGA NAS FIBRAS:
>   para TODO g ≠ 1 existe ξ na fibra com U_g ξ ≠ ξ; ★★
>   `fused_boost_moves_fiber` — o corolário que SUPERA a honestidade do
>   v116 (`proper_sector_fibers_blind`): o boost agora move vetores
>   DENTRO da fibra da rede covariante.
>
> O QUE RESTA (nomeado, sem véu): o resíduo formal da testemunha é
> AGORA SÓ III₁ (o fator sem peso semifinito — Araki–Woods). O
> `qgClosureCertificateV2` segue RESERVADO (lição v103, 11ª aplicação):
> a fusão é necessária, não suficiente.
>
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.regularRep_left_inv` (proof elided · prova elidida)

```lean
theorem regularRep_left_inv (g : PoincareGroup) (F : SpacetimeL2) :
    regularRep g⁻¹ (regularRep g F) = F := …
```

**theorem** `TGLExt.regularRep_right_inv` (proof elided · prova elidida)

```lean
theorem regularRep_right_inv (g : PoincareGroup) (F : SpacetimeL2) :
    regularRep g (regularRep g⁻¹ F) = F := …
```

**def** `TGLExt.regularRepEquiv`

> U(g) como equivalência isométrica de L².

```lean
def regularRepEquiv (g : PoincareGroup) : SpacetimeL2 ≃ₗᵢ[ℂ] SpacetimeL2 :=
  { toFun := regularRep g
    invFun := regularRep g⁻¹
    map_add' := (regularRep g).map_add
    map_smul' := (regularRep g).map_smul
    left_inv := regularRep_left_inv g
    right_inv := regularRep_right_inv g
    norm_map' := (regularRep g).norm_map }
```

**theorem** `TGLExt.regularRepEquiv_apply` (proof elided · prova elidida)

```lean
theorem regularRepEquiv_apply (g : PoincareGroup) (F : SpacetimeL2) :
    regularRepEquiv g F = regularRep g F := …
```

**def** `TGLExt.prodL2CongrLI`

> a equivalência isométrica componente a componente em WithLp 2.

```lean
def prodL2CongrLI (A : E ≃ₗᵢ[ℂ] E') (B : F ≃ₗᵢ[ℂ] F') :
    WithLp 2 (E × F) ≃ₗᵢ[ℂ] WithLp 2 (E' × F') := …
```

**theorem** `TGLExt.prodL2CongrLI_fst` (proof elided · prova elidida)

```lean
theorem prodL2CongrLI_fst (A : E ≃ₗᵢ[ℂ] E') (B : F ≃ₗᵢ[ℂ] F')
    (x : WithLp 2 (E × F)) :
    WithLp.fst (prodL2CongrLI A B x) = A (WithLp.fst x) := …
```

**theorem** `TGLExt.prodL2CongrLI_snd` (proof elided · prova elidida)

```lean
theorem prodL2CongrLI_snd (A : E ≃ₗᵢ[ℂ] E') (B : F ≃ₗᵢ[ℂ] F')
    (x : WithLp 2 (E × F)) :
    WithLp.snd (prodL2CongrLI A B x) = B (WithLp.snd x) := …
```

**def** `TGLExt.prodL2MapLI`

> a isometria componente a componente (não-equivalência).

```lean
def prodL2MapLI (A : E →ₗᵢ[ℂ] E') (B : F →ₗᵢ[ℂ] F') :
    WithLp 2 (E × F) →ₗᵢ[ℂ] WithLp 2 (E' × F') := …
```

**theorem** `TGLExt.prodL2MapLI_fst` (proof elided · prova elidida)

```lean
theorem prodL2MapLI_fst (A : E →ₗᵢ[ℂ] E') (B : F →ₗᵢ[ℂ] F')
    (x : WithLp 2 (E × F)) :
    WithLp.fst (prodL2MapLI A B x) = A (WithLp.fst x) := …
```

**abbrev** `TGLExt.fusedFiber`

> a fibra FUNDIDA: cauda (isotonia) × L²(ℝ⁴) (representação).

```lean
abbrev fusedFiber (O : PoinRegion) : Type :=
  WithLp 2 ((tailSub O.2) × SpacetimeL2)
```

**theorem** `TGLExt.fused_ext` (proof elided · prova elidida)

```lean
theorem fused_ext {O : PoinRegion} {x y : fusedFiber O}
    (h1 : WithLp.fst x = WithLp.fst y) (h2 : WithLp.snd x = WithLp.snd y) :
    x = y := …
```

**theorem** `TGLExt.fusedFiber_not_finiteDimensional` (proof elided · prova elidida)

```lean
theorem fusedFiber_not_finiteDimensional (O : PoinRegion) :
    ¬ FiniteDimensional ℂ (fusedFiber O) := …
```

**def** `TGLExt.theFusedNet`

> [KERNEL] ★★ A REDE FUNDIDA: Poincaré nas regiões; nas fibras a
>     paridade flipa a cauda E U(g) age na componente L² — a fusão.

```lean
@[reducible] def theFusedNet :
    PhysicalNetData PoinRegion poinLe fusedFiber (fun O => tailSub O.2) where …
```

**def** `TGLExt.theFusedStrong`

```lean
@[reducible] def theFusedStrong : QGClosureCertificateStrong where
  Region := PoinRegion
  leR := poinLe
  H := fusedFiber
  W := fun O => tailSub O.2
  core := theFusedNet
  core_infinite := ⟨((fun _ => 0 : Fin 4 → ℝ), 0),
    fusedFiber_not_finiteDimensional _⟩
  ℍ := ellTwo
  dirac := theGenuineDirac
  home_infinite := ellTwo_not_finiteDimensional
  corner_pos := genuineDirac_corner_pos
  corner_finite := genuineDirac_corner_finite
  frame := theCurvedFrame
  frame_nonconstant := curvedFrame_nonconstant
```

**def** `TGLExt.theFusedWitness`

> [KERNEL] ★★★ A TESTEMUNHA FUNDIDA: Poincaré fiel nas regiões E
>     dentro das fibras — sob nome NÃO-reservado (o V2 segue reservado:
>     resta III₁).

```lean
def theFusedWitness : FullWitnessData where …
```

**theorem** `TGLExt.fused_fiber_faithful` (proof elided · prova elidida)

> [KERNEL] ★★★ NENHUMA DIREÇÃO É CEGA NAS FIBRAS: todo g ≠ 1 move
>     algum vetor DENTRO da fibra fundida (pela componente L² fiel).

```lean
theorem fused_fiber_faithful (g : PoincareGroup) (hg : g ≠ 1) :
    ∃ ξ : fusedFiber ((fun _ => 0 : Fin 4 → ℝ), (0 : ℕ)),
      theFusedNet.net.external g ((fun _ => 0 : Fin 4 → ℝ), (0 : ℕ)) ξ ≠ ξ := …
```

**theorem** `TGLExt.fused_boost_moves_fiber` (proof elided · prova elidida)

> [KERNEL] ★★ A HONESTIDADE DO v116 SUPERADA: o boost (setor próprio,
>     antes CEGO nas fibras) agora MOVE vetores dentro da fibra fundida.

```lean
theorem fused_boost_moves_fiber (χ : ℝ) (hχ : χ ≠ 0) :
    ∃ ξ : fusedFiber ((fun _ => 0 : Fin 4 → ℝ), (0 : ℕ)),
      theFusedNet.net.external (boostElement χ)
        ((fun _ => 0 : Fin 4 → ℝ), (0 : ℕ)) ξ ≠ ξ := …
```

