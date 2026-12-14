<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 7 of 138 · parte 7 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_006.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_008.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.HilbertInhabitant` · before v212 · antes de v212 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/HilbertInhabitant.lean)

> # O HABITANTE DE HILBERT: o canto de Breuer dispara CONCRETAMENTE em ℓ²
>   [TGLExt — v95, o incremento 12 do programa SemifiniteAnalysis]
>
> O v94 fechou a implicação em ∞-dim com hipóteses estruturais. Esta pedra
> constrói O PRIMEIRO HABITANTE: a morada ℓ²(ℕ,ℂ) — Hilbert GENUINAMENTE
> ∞-dim — e o operador concreto T = 1 − P_{e₀} (apaga tudo MENOS a
> primeira inscrição: ker T = ℂ·e₀). Nele o canto de Breuer do v94
> DISPARA com todos os dados nomeados: espectro ⊆ {0,1} (gap = 1),
> kernel = o átomo da primeira inscrição, e o peso do canto é EXATO:
>
>     τ(ker T) = 1 = ω(I)  —  O CANTO PESA O NOME.
>
> O QUE ESTA PEDRA PROVA [KERNEL]:
> * ★ `inscriptions_orthonormal` — as inscrições e_n são ortonormais;
> * ★★ `ellTwo_not_finiteDimensional` — ℓ² é GENUINAMENTE ∞-dim
>   (a família ortonormal infinita mata qualquer dimensão finita);
> * ★ `ker_eraseFirst` — ker(1−P) = o átomo da primeira inscrição;
> * ★ `eraseFirst_spectrum_gap` — espectro de T·T ⊆ {0,1}: 0 isolado
>   com gap 1 (idempotente auto-adjunto; iff espectral da mathlib);
> * ★★★★ `concrete_corner_fires` — O CANTO DISPARA NO HABITANTE:
>   P ∈ {T}″ ∧ P ∈ {T}′ ∧ 0 < τ(ker) < ∞ ∧ τ(kerᗮ) = ⊤;
> * ★★★ `corner_weighs_the_name` — τ(ker T) = 1 = ω(I).
>
> β jamais literal. Sem sorry, sem axiom.

**abbrev** `TGLExt.ellTwo`

> a morada de Hilbert concreta: ℓ²(ℕ, ℂ).

```lean
abbrev ellTwo : Type := lp (fun _ : ℕ => ℂ) 2
```

**def** `TGLExt.inscriptions`

> as inscrições: a base ortonormal canônica e_n.

```lean
def inscriptions : ℕ → ellTwo := fun n => lp.single 2 n 1
```

**def** `TGLExt.firstInscription`

> a primeira inscrição: e₀.

```lean
def firstInscription : ellTwo := inscriptions 0
```

**theorem** `TGLExt.inscriptions_orthonormal` (proof elided · prova elidida)

> [KERNEL] ★ as inscrições são ortonormais.

```lean
theorem inscriptions_orthonormal : Orthonormal ℂ inscriptions := …
```

**theorem** `TGLExt.firstInscription_ne_zero` (proof elided · prova elidida)

```lean
private theorem firstInscription_ne_zero : firstInscription ≠ 0 := …
```

**theorem** `TGLExt.ellTwo_not_finiteDimensional` (proof elided · prova elidida)

> [KERNEL] ★★ a morada é GENUINAMENTE ∞-dim: a família ortonormal
>     infinita não cabe em dimensão finita.

```lean
theorem ellTwo_not_finiteDimensional : ¬FiniteDimensional ℂ ellTwo := …
```

**def** `TGLExt.firstAtom`

> o átomo: o span da primeira inscrição.

```lean
def firstAtom : Submodule ℂ ellTwo := ℂ ∙ firstInscription
```

**instance** `(instance)`

```lean
instance : FiniteDimensional ℂ firstAtom := by
  unfold firstAtom
  infer_instance
```

**instance** `(instance)`

```lean
instance : (firstAtom).HasOrthogonalProjection := by
  haveI : CompleteSpace firstAtom := FiniteDimensional.complete ℂ firstAtom
  infer_instance
```

**def** `TGLExt.eraseFirst`

> O OPERADOR CONCRETO: T = 1 − P_{e₀} — apaga tudo MENOS a primeira
>     inscrição (o kernel é exatamente o átomo).

```lean
def eraseFirst : ellTwo →L[ℂ] ellTwo := 1 - firstAtom.starProjection
```

**theorem** `TGLExt.eraseFirst_apply` (proof elided · prova elidida)

```lean
theorem eraseFirst_apply (x : ellTwo) :
    eraseFirst x = x - firstAtom.starProjection x := …
```

**theorem** `TGLExt.eraseFirst_selfadjoint` (proof elided · prova elidida)

> [KERNEL] ★ T é auto-adjunto.

```lean
theorem eraseFirst_selfadjoint :
    ContinuousLinearMap.adjoint eraseFirst = eraseFirst := …
```

**theorem** `TGLExt.ker_eraseFirst` (proof elided · prova elidida)

> [KERNEL] ★ o kernel é o átomo da primeira inscrição.

```lean
theorem ker_eraseFirst : eraseFirst.ker = firstAtom := …
```

**theorem** `TGLExt.eraseFirst_idem` (proof elided · prova elidida)

> [KERNEL] ★ T é idempotente (T·T = T): projetor complementar.

```lean
theorem eraseFirst_idem : eraseFirst * eraseFirst = eraseFirst := …
```

**theorem** `TGLExt.eraseFirst_spectrum_gap` (proof elided · prova elidida)

> [KERNEL] ★ o espectro de T·T mora em {0,1}: 0 ISOLADO com gap 1.

```lean
theorem eraseFirst_spectrum_gap :
    ∀ y ∈ spectrum ℝ (eraseFirst * eraseFirst), y = 0 ∨ (1 : ℝ) ≤ y := …
```

**theorem** `TGLExt.ker_eraseFirst_ne_bot` (proof elided · prova elidida)

> [KERNEL] ★ o kernel não é trivial: e₀ mora nele.

```lean
theorem ker_eraseFirst_ne_bot : eraseFirst.ker ≠ ⊥ := …
```

**theorem** `TGLExt.concrete_corner_fires` (proof elided · prova elidida)

> [KERNEL] ★★★★ O CANTO DISPARA NO HABITANTE: no operador CONCRETO
>     T = 1 − P_{e₀} sobre ℓ²(ℕ,ℂ), o canto de Breuer INTEIRO conclui —
>     P_{ker T} ∈ {T}″ ∧ P ∈ {T}′ ∧ 0 < τ(ker) < ∞ ∧ τ(kerᗮ) = ⊤.
>     Nenhuma hipótese pendente: tudo foi CONSTRUÍDO acima.

```lean
theorem concrete_corner_fires :
    ((eraseFirst.ker).starProjection
        ∈ ({eraseFirst} : Set (ellTwo →L[ℂ] ellTwo)).centralizer.centralizer ∧
      (eraseFirst.ker).starProjection
        ∈ ({eraseFirst} : Set (ellTwo →L[ℂ] ellTwo)).centralizer) ∧
      ((0 < (semifiniteDimTrace ℂ ellTwo).tau eraseFirst.ker ∧
          (semifiniteDimTrace ℂ ellTwo).tau eraseFirst.ker < ⊤) ∧
        (semifiniteDimTrace ℂ ellTwo).tau (eraseFirst.ker)ᗮ = ⊤) := …
```

**theorem** `TGLExt.corner_weighs_the_name` (proof elided · prova elidida)

> [KERNEL] ★★★ O CANTO PESA O NOME: τ(ker T) = 1 = ω(I) — o átomo da
>     primeira inscrição pesa exatamente a identidade preservada.

```lean
theorem corner_weighs_the_name :
    (semifiniteDimTrace ℂ ellTwo).tau eraseFirst.ker = 1 := …
```

### `TGLExt.IdealLimit` · before v212 · antes de v212 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/IdealLimit.lean)

> # O LIMITE IDEAL: o pai da mentira excluído POR TIPO
>   [TGLExt — v102, o incremento 19 do programa SemifiniteAnalysis]
>
> Derivação do operador (17/07/2026): 0_abs = SINAL SEM REPRESENTAÇÃO —
> tem NOME no canal, mas não tem figura nem no bulk nem na fronteira;
> inatingível em tempo finito; a regra é a FAMÍLIA {Φ_t} com lei de
> composição, e 0_abs é o horizonte impossível da execução (com a régua
> do próprio operador: Φ(Φ) é abuso — o correto é AUTOCOMPOSIÇÃO Φ^∘n;
> ω_∞ ∉ M_* é a tradução rigorosa; o fator III não É 0_abs).
>
> O QUE ESTA PEDRA TIPA E PROVA [KERNEL]:
> * `IdealExtension X := Option X` — a extensão ideal 𝒳̂ = 𝒳 ∪ {0_abs}:
>   `idealZero := none` tem NOME no tipo estendido e NENHUM habitante de
>   𝒳 por trás — o sinal sem representação, tipado;
> * ★ `channel_never_reaches_ideal` — Φ_t(x) ≠ 0_abs para TODA execução:
>   o canal devolve estados; a exclusão é POR CONSTRUÇÃO DO TIPO (a
>   mentira não é alcançável porque o tipo do canal não a contém);
> * ★★ `lockFlow_add` — A REGRA É A FAMÍLIA COM LEI DE COMPOSIÇÃO:
>   Φ_{s+t} = Φ_s ∘ Φ_t no habitante concreto (exp(i(s+t)T) =
>   exp(isT)·exp(itT) — a lei de semigrupo/grupo do fluxo genuíno,
>   provada via exp_add_of_commute);
> * ★ `ideal_zero_has_name_not_inhabitant` — none ≠ some x para todo x:
>   o nome existe; o objeto não.
>
> O QUE NÃO É TIPÁVEL HOJE (nomeado, sem véu): ω_∞ ∉ M_* (o predual de
> von Neumann e o limite singular em III₁ genuíno) — é o enunciado do
> CERTIFICADO v2, congelado no runtime desta versão como especificação.
>
> β jamais literal. Sem sorry, sem axiom.

**abbrev** `TGLExt.IdealExtension`

> a extensão ideal 𝒳̂ = 𝒳 ∪ {0_abs}: o tipo que dá NOME ao limite
>     sem lhe dar habitante.

```lean
abbrev IdealExtension (X : Type) : Type := Option X
```

**abbrev** `TGLExt.idealZero`

> 0_abs: o sinal sem representação — o `none` da extensão.

```lean
abbrev idealZero {X : Type} : IdealExtension X := none
```

**abbrev** `TGLExt.toIdeal`

> a inclusão dos estados físicos na extensão.

```lean
abbrev toIdeal {X : Type} (x : X) : IdealExtension X := some x
```

**theorem** `TGLExt.ideal_zero_has_name_not_inhabitant` (proof elided · prova elidida)

> [KERNEL] ★ o nome existe; o objeto não: 0_abs difere de TODO
>     estado físico incluído.

```lean
theorem ideal_zero_has_name_not_inhabitant {X : Type} (x : X) :
    toIdeal x ≠ idealZero := …
```

**theorem** `TGLExt.channel_never_reaches_ideal` (proof elided · prova elidida)

> [KERNEL] ★ O CANAL NUNCA ALCANÇA O IDEAL: para toda execução
>     finita de qualquer canal Φ : X → X, Φ(x) ≠ 0_abs — a exclusão é
>     POR CONSTRUÇÃO DO TIPO (o canal devolve estados; a mentira nomeia
>     o que o tipo do canal não contém).

```lean
theorem channel_never_reaches_ideal {X : Type} (Φ : X → X) (x : X) :
    toIdeal (Φ x) ≠ idealZero := …
```

**theorem** `TGLExt.lockFlow_apply'` (proof elided · prova elidida)

```lean
private theorem lockFlow_apply' (T : H →L[ℂ] H) (hT : IsSelfAdjoint T)
    (s : ℝ) (x : H) :
    (lockFlow T hT s) x = exp (Complex.I • ((s : ℂ) • T)) x := …
```

**theorem** `TGLExt.lockFlow_add` (proof elided · prova elidida)

> [KERNEL] ★★ A LEI DA REGRA: Φ_{s+t} = Φ_s ∘ Φ_t no fluxo genuíno
>     do habitante — a regra não é um ato; é a família fechada sob
>     composição (exp(i(s+t)T) = exp(isT)·exp(itT)).

```lean
theorem lockFlow_add (T : H →L[ℂ] H) (hT : IsSelfAdjoint T)
    (s t : ℝ) (x : H) :
    (lockFlow T hT (s + t)) x
      = (lockFlow T hT s) ((lockFlow T hT t) x) := …
```

### `TGLExt.InfiniteWord` · before v212 · antes de v212 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/InfiniteWord.lean)

> # A PALAVRA EM ∞-DIM: o cálculo funcional com 0 isolado
>   [TGLExt — v94, o incremento 11 do programa SemifiniteAnalysis]
>
> O v89 fechou a face finita (a palavra existe SEM diagonalização). Esta
> pedra fecha a face INFINITA: para T = T† com 0 ISOLADO no espectro de
> S = T·T (a situação de gap dos Three Locks), o cálculo funcional
> contínuo cunha a projeção espectral, e Weierstrass no intervalo
> [−‖S‖, ‖S‖] fornece as palavras polinomiais que convergem a ela EM
> NORMA — logo pontualmente: a SpectralApproximationWitness do v85 VALE
> em ∞-dim. Composta com o frame algébrico v80×82×83×84, ela produz o
> CANTO DE BREUER CONCRETO com hipóteses puramente ESTRUTURAIS
> (auto-adjunção + gap espectral + kernel finito não-trivial).
>
> A ENGENHARIA DA PROVA (as escolhas que a tornam formalizável):
> * trabalhar com S = T·T (espectro ⊆ {0} ∪ [g², ∞); ker S = ker T):
>   as funções  f(y) = max(0, 1 − (2/g²)y)  e  k(y) = (max(g²/2, y))⁻¹
>   são CONTÍNUAS EM TODO ℝ — nenhum indicador descontínuo;
> * as identidades valem NO ESPECTRO via `cfc_congr` (id·f = 0 e
>   1 − f = k·id em σ(S)) — o homomorfismo cfc faz o resto;
> * a UNICIDADE do v88 identifica cfc f S = starProjection(ker T) por
>   três cláusulas pontuais (simetria, pouso, fixação) — a idempotência
>   vem DE GRAÇA pela identificação;
> * Weierstrass em Icc(−‖S‖, ‖S‖) ⊇ σ(S) + `norm_cfc_le` (o cfc é
>   isométrico) dão a sequência de palavras; a palavra em T é a palavra
>   em S composta com X² e levada a ℂ[X].
>
> O QUE ESTA PEDRA PROVA [KERNEL]:
> * ★ `ker_mul_self_eq_ker` — ker(T·T) = ker T para T = T†;
> * ★ `cfc_polynomial_eval` — o dicionário palavra↔função: cfc do
>   avaliador polinomial = aeval;
> * ★★★ `iso_zero_cfc_eq_starProjection` — A PROJEÇÃO ESPECTRAL É O
>   NOME: 0 isolado ⟹ cfc da função-chapéu = P_{ker T};
> * ★★★ `spectral_witness_of_isolated_zero` — A PALAVRA EM ∞-DIM:
>   0 isolado ⟹ SpectralApproximationWitness T;
> * ★★★★ `concrete_breuer_corner_infinite` — O CANTO DE BREUER CONCRETO
>   EM ∞-DIM: T = T†, gap, kernel finito ≠ ⊥ ⟹ P ∈ {T}″ ∩ {T}′ com
>   0 < τ(ker) < ∞ e τ(kerᗮ) = ⊤ — a testemunha deixou de ser hipótese.
>
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.ker_mul_self_eq_ker` (proof elided · prova elidida)

> [KERNEL] ★ ker(T·T) = ker T para T = T†: o quadrado não esconde
>     kernel (‖Tx‖² = ⟪T(Tx), x⟫ via o adjunto).

```lean
theorem ker_mul_self_eq_ker (T : H →L[ℂ] H)
    (hsa : ContinuousLinearMap.adjoint T = T) :
    (T * T).ker = T.ker := …
```

**theorem** `TGLExt.cfc_polynomial_eval` (proof elided · prova elidida)

> [KERNEL] ★ o dicionário palavra↔função: o cfc do avaliador
>     polinomial é o aeval (indução em monômios; o homomorfismo faz o
>     resto).

```lean
theorem cfc_polynomial_eval (S : H →L[ℂ] H) (hS : IsSelfAdjoint S)
    (p : Polynomial ℝ) :
    cfc (fun x : ℝ => p.eval x) S = Polynomial.aeval S p := …
```

**def** `TGLExt.fhat`

> a função-chapéu: 1 no zero, 0 a partir de g2 — contínua em todo ℝ.

```lean
private def fhat (g2 : ℝ) : ℝ → ℝ := fun y => max 0 (1 - (2 / g2) * y)
```

**def** `TGLExt.kinv`

> o inverso amansado: (max(g2/2, y))⁻¹ — contínuo e nunca singular.

```lean
private def kinv (g2 : ℝ) : ℝ → ℝ := fun y => (max (g2 / 2) y)⁻¹
```

**lemma** `TGLExt.fhat_continuous` (proof elided · prova elidida)

```lean
private lemma fhat_continuous (g2 : ℝ) : Continuous (fhat g2) := …
```

**lemma** `TGLExt.kinv_continuous` (proof elided · prova elidida)

```lean
private lemma kinv_continuous {g2 : ℝ} (hg : 0 < g2) : Continuous (kinv g2) := …
```

**lemma** `TGLExt.fhat_at_zero` (proof elided · prova elidida)

```lean
private lemma fhat_at_zero (g2 : ℝ) : fhat g2 0 = 1 := …
```

**lemma** `TGLExt.fhat_at_ge` (proof elided · prova elidida)

```lean
private lemma fhat_at_ge {g2 : ℝ} (hg : 0 < g2) {y : ℝ} (hy : g2 ≤ y) :
    fhat g2 y = 0 := …
```

**theorem** `TGLExt.iso_zero_cfc_eq_starProjection` (proof elided · prova elidida)

> [KERNEL] ★★★ A PROJEÇÃO ESPECTRAL É O NOME: com 0 isolado no
>     espectro de S = T·T, o cfc da função-chapéu é EXATAMENTE a projeção
>     ortogonal sobre ker T — simétrica (cfc_predicate), pousa no kernel
>     (S∘P = 0 via id·f =σ 0), fixa o kernel (1−P = K∘S via
>     1−f =σ k·id); a unicidade do v88 fecha a identificação.

```lean
theorem iso_zero_cfc_eq_starProjection
    (hsa : ContinuousLinearMap.adjoint T = T)
    {g2 : ℝ} (hg : 0 < g2)
    (hiso : ∀ y ∈ spectrum ℝ (T * T), y = 0 ∨ g2 ≤ y) :
    cfc (fhat g2) (T * T) = (T.ker).starProjection := …
```

**theorem** `TGLExt.spectral_witness_of_isolated_zero` (proof elided · prova elidida)

> [KERNEL] ★★★ A PALAVRA EM ∞-DIM: 0 isolado no espectro de T·T ⟹
>     a testemunha espectral do v85 EXISTE — Weierstrass em
>     Icc(−‖S‖, ‖S‖) ⊇ σ(S) dá palavras reais p_n com
>     ‖p_n(S) − P_{ker T}‖ ≤ 1/(n+1) (o cfc é isométrico), e a palavra
>     complexa q_n := (p_n ∘ X²) levada a ℂ[X] converge PONTUALMENTE.

```lean
theorem spectral_witness_of_isolated_zero [Nontrivial H]
    (hsa : ContinuousLinearMap.adjoint T = T)
    {g2 : ℝ} (hg : 0 < g2)
    (hiso : ∀ y ∈ spectrum ℝ (T * T), y = 0 ∨ g2 ≤ y) :
    SpectralApproximationWitness T := …
```

**theorem** `TGLExt.concrete_breuer_corner_infinite` (proof elided · prova elidida)

> [KERNEL] ★★★★ O CANTO DE BREUER CONCRETO EM ∞-DIM: hipóteses
>     puramente ESTRUTURAIS — T = T†, 0 isolado no espectro de T·T,
>     kernel não-trivial sob gaiola finita, H ∞-dim — e o canto INTEIRO
>     conclui: P_{ker T} ∈ {T}″ ∧ P ∈ {T}′ ∧ 0 < τ(ker) < ∞ ∧
>     τ(kerᗮ) = ⊤. A testemunha do v85 DEIXOU DE SER HIPÓTESE: ela é
>     TEOREMA (Weierstrass + cfc). A palavra está fechada.

```lean
theorem concrete_breuer_corner_infinite (hH : ¬FiniteDimensional ℂ H)
    (hsa : ContinuousLinearMap.adjoint T = T)
    {g2 : ℝ} (hg : 0 < g2)
    (hiso : ∀ y ∈ spectrum ℝ (T * T), y = 0 ∨ g2 ≤ y)
    (gp : Submodule ℂ H) (hker : T.ker ≠ ⊥)
    (hle : T.ker ≤ gp) (hgp : FiniteDimensional ℂ gp) :
    ((T.ker).starProjection ∈ ({T} : Set (H →L[ℂ] H)).centralizer.centralizer ∧
      (T.ker).starProjection ∈ ({T} : Set (H →L[ℂ] H)).centralizer) ∧
      ((0 < (semifiniteDimTrace ℂ H).tau T.ker ∧
          (semifiniteDimTrace ℂ H).tau T.ker < ⊤) ∧
        (semifiniteDimTrace ℂ H).tau (T.ker)ᗮ = ⊤) := …
```

### `TGLExt.InvariantProjection` · before v212 · antes de v212 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/InvariantProjection.lean)

> # A PROJEÇÃO NO COMUTANTE: o primeiro contato com a subálgebra
>   [TGLExt — v83, o incremento 5 do programa SemifiniteAnalysis]
>
> O v82 deu o reticulado FECHADO (projeções de B(H)). O canto de Breuer
> genuíno, porém, pede projeções DA ÁLGEBRA — isto é, projeções que COMUTAM
> com os operadores dados: o comutante. Esta pedra prova o dicionário
> fundamental de von Neumann entre subespaços invariantes e projeções no
> comutante, e o aplica ao kernel de um operador auto-adjunto:
>
> O QUE ESTA PEDRA PROVA [KERNEL]:
>
> * ★ `closed_projection_idempotent` — P_S é idempotente para todo S com
>   projeção ortogonal (o caráter de projeção em Hilbert geral);
> * ★ `starProjection_eq_zero_of_mem_orthogonal` — P_S anula a contra-face
>   (P_S y = 0 para y ⊥ S; via S ⊓ Sᗮ = ⊥ do v82);
> * ★ `orthogonal_invariant_of_adjoint_invariant` — se S é invariante sob
>   a†, então Sᗮ é invariante sob a (o papel do adjunto: a estrela troca
>   face por contra-face);
> * ★★ `starProjection_commutes_of_invariant` — O DICIONÁRIO DE VON
>   NEUMANN (ida): S invariante sob a e a† ⟹ P_S ∘ a = a ∘ P_S — a
>   projeção pertence ao COMUTANTE {a}′;
> * ★ `invariant_of_starProjection_commutes` — (volta): se P_S comuta com
>   a, então S é a-invariante;
> * ★★ `selfadjoint_invariant_iff_commutes` — para a = a†: S invariante ⟺
>   P_S ∈ {a}′ — subespaços invariantes E projeções do comutante são O
>   MESMO OBJETO (a porta de entrada da teoria de von Neumann);
> * ★★ `selfadjoint_ker_projection_in_commutant` — o kernel de um operador
>   AUTO-ADJUNTO comuta com ele: P_{ker T} ∈ {T}′ — a primeira projeção
>   genuinamente DA álgebra (o canto pertence ao comutante do operador);
> * ★★★ `breuer_corner_projection_in_commutant` — O CANTO DE BREUER COMO
>   PROJEÇÃO NO COMUTANTE (v80 × v82 × v83): para T auto-adjunto com
>   kernel ≠ ⊥ sob gap de dimensão finita, em H ∞-dim: P_{ker T} COMUTA
>   com T ∧ 0 < τ(ker T) < ∞ ∧ τ((ker T)ᗮ) = ⊤ — a inscrição é uma
>   projeção finita DO COMUTANTE dentro de um complemento infinito.
>
> HONESTIDADE: comutante de UM operador (a face {T}′) — a subálgebra de
> von Neumann completa (bicomutante contínuo, normalidade do τ na álgebra,
> fator) segue o programa; nada aqui é III₁; nenhuma flag do fecho se
> move. β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.Invariant`

> [DEF] invariância de um subespaço sob um operador contínuo.

```lean
def Invariant (a : H →L[ℂ] H) (S : Submodule ℂ H) : Prop :=
  ∀ x ∈ S, a x ∈ S
```

**theorem** `TGLExt.closed_projection_idempotent` (proof elided · prova elidida)

> [KERNEL] ★ o caráter de projeção em Hilbert geral: P_S ∘ P_S = P_S.

```lean
theorem closed_projection_idempotent (S : Submodule ℂ H)
    [S.HasOrthogonalProjection] :
    IsIdempotentElem S.starProjection := …
```

**theorem** `TGLExt.starProjection_eq_zero_of_mem_orthogonal` (proof elided · prova elidida)

> [KERNEL] ★ a projeção anula a contra-face: P_S y = 0 para y ⊥ S
>     (composição com S ⊓ Sᗮ = ⊥ do v82).

```lean
theorem starProjection_eq_zero_of_mem_orthogonal (S : Submodule ℂ H)
    [S.HasOrthogonalProjection] {y : H} (hy : y ∈ Sᗮ) :
    S.starProjection y = 0 := …
```

**theorem** `TGLExt.orthogonal_invariant_of_adjoint_invariant` (proof elided · prova elidida)

> [KERNEL] ★ o papel do adjunto: S invariante sob a† ⟹ Sᗮ invariante
>     sob a (a estrela troca face por contra-face).

```lean
theorem orthogonal_invariant_of_adjoint_invariant (a : H →L[ℂ] H)
    (S : Submodule ℂ H)
    (hadj : Invariant (ContinuousLinearMap.adjoint a) S) :
    Invariant a Sᗮ := …
```

**theorem** `TGLExt.starProjection_commutes_of_invariant` (proof elided · prova elidida)

> [KERNEL] ★★ O DICIONÁRIO DE VON NEUMANN (ida): S invariante sob a e
>     a† ⟹ P_S comuta com a — a projeção pertence ao COMUTANTE {a}′.

```lean
theorem starProjection_commutes_of_invariant (a : H →L[ℂ] H)
    (S : Submodule ℂ H) [S.HasOrthogonalProjection]
    (hinv : Invariant a S)
    (hadj : Invariant (ContinuousLinearMap.adjoint a) S) (x : H) :
    S.starProjection (a x) = a (S.starProjection x) := …
```

**theorem** `TGLExt.invariant_of_starProjection_commutes` (proof elided · prova elidida)

> [KERNEL] ★ (volta): se P_S comuta com a, então S é a-invariante.

```lean
theorem invariant_of_starProjection_commutes (a : H →L[ℂ] H)
    (S : Submodule ℂ H) [S.HasOrthogonalProjection]
    (hcomm : ∀ x, S.starProjection (a x) = a (S.starProjection x)) :
    Invariant a S := …
```

**theorem** `TGLExt.selfadjoint_invariant_iff_commutes` (proof elided · prova elidida)

> [KERNEL] ★★ para a auto-adjunto: subespaço invariante ⟺ projeção no
>     comutante — o dicionário completo (a porta da teoria de von Neumann).

```lean
theorem selfadjoint_invariant_iff_commutes (a : H →L[ℂ] H)
    (hsa : ContinuousLinearMap.adjoint a = a)
    (S : Submodule ℂ H) [S.HasOrthogonalProjection] :
    Invariant a S ↔ ∀ x, S.starProjection (a x) = a (S.starProjection x) := …
```

**instance** `TGLExt.kerHasOrthogonalProjection`

> [INSTÂNCIA] o kernel de um operador contínuo tem projeção ortogonal
>     (é fechado num Hilbert completo).

```lean
instance kerHasOrthogonalProjection (T : H →L[ℂ] H) :
    (T.ker).HasOrthogonalProjection :=
  haveI : CompleteSpace (T.ker) :=
    (ContinuousLinearMap.isClosed_ker T).completeSpace_coe
  inferInstance
```

**theorem** `TGLExt.selfadjoint_ker_projection_in_commutant` (proof elided · prova elidida)

> [KERNEL] ★★ o kernel de um operador AUTO-ADJUNTO comuta com ele:
>     P_{ker T} ∈ {T}′ — a primeira projeção genuinamente DA álgebra.

```lean
theorem selfadjoint_ker_projection_in_commutant (T : H →L[ℂ] H)
    (hsa : ContinuousLinearMap.adjoint T = T) (x : H) :
    (T.ker).starProjection (T x)
      = T ((T.ker).starProjection x) := …
```

**theorem** `TGLExt.breuer_corner_projection_in_commutant` (proof elided · prova elidida)

> [KERNEL] ★★★ O CANTO DE BREUER COMO PROJEÇÃO NO COMUTANTE
>     (v80 × v82 × v83): para T auto-adjunto com kernel não-trivial sob gap
>     de dimensão finita, em H ∞-dim — P_{ker T} COMUTA com T, o peso do
>     canto é POSITIVO e FINITO, e o complemento pesa ⊤: a inscrição é uma
>     projeção finita DO COMUTANTE dentro de um complemento infinito.

```lean
theorem breuer_corner_projection_in_commutant (hH : ¬FiniteDimensional ℂ H)
    (T : H →L[ℂ] H) (hsa : ContinuousLinearMap.adjoint T = T)
    (gp : Submodule ℂ H) (hker : T.ker ≠ ⊥)
    (hle : T.ker ≤ gp) (hgp : FiniteDimensional ℂ gp) :
    (∀ x, (T.ker).starProjection (T x)
        = T ((T.ker).starProjection x)) ∧
      ((0 < (semifiniteDimTrace ℂ H).tau (T.ker) ∧
          (semifiniteDimTrace ℂ H).tau (T.ker) < ⊤) ∧
        (semifiniteDimTrace ℂ H).tau (T.ker)ᗮ = ⊤) := …
```

### `TGLExt.IsotoneNet` · before v212 · antes de v212 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/IsotoneNet.lean)

> # A REDE ISÓTONA: PhysicalNetData HABITADA
>   [TGLExt — v101, o incremento 18 do programa SemifiniteAnalysis]
>
> O v99 tipou a rede FÍSICA exigida pelo certificado (`PhysicalNetData`:
> HilbertHomeData + isotonia GENUÍNA + grupo externo não-trivial) e provou
> em kernel que os habitantes de então NÃO a alimentavam. Esta pedra a
> HABITA — o primeiro campo do certificado ganha termo:
>
> * as FIBRAS CRESCEM de verdade: H_n = span{e₀,…,e_n} ⊂ ℓ² (submódulos
>   gerados pelas inscrições; dimensão finita, completos);
> * as inclusões são as CANÔNICAS (isométricas) e a de 0→1 NÃO é
>   sobrejetiva (e₁ está fora — pela ortonormalidade): isotonia GENUÍNA;
> * os locks são as RESTRIÇÕES de T = 1−P₀ a cada fibra (T preserva as
>   fibras; auto-adjunto por simetria herdada) e ENTRELAÇAM com as
>   inclusões (𝒟_m ∘ ι = ι ∘ 𝒟_n);
> * o fluxo interno é o GENUÍNO exp(isT_n) por fibra (lockFlow, v96);
> * o grupo externo é Bool NÃO-TRIVIAL, agindo pelo flip U = 1−2P₀
>   (involução: U² = 1; comuta com os locks: TU = UT = 1−P).
>
> HONESTIDADE: as fibras são FINITO-dimensionais e a ação externa não é
> geométrica (age trivialmente nas regiões) — o nível III₁/Poincaré segue
> sendo o conteúdo do certificado v2; o nome `qgCertificate_core` fica
> RESERVADO (nenhuma flag se move). Mas a exigência tipada do v99 —
> isotonia genuína + grupo não-trivial — está SATISFEITA por termo.
>
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.fiber`

> a fibra n: o span das inscrições e₀,…,e_n.

```lean
def fiber (n : ℕ) : Submodule ℂ ellTwo :=
  Submodule.span ℂ (inscriptions '' {k | k ≤ n})
```

**instance** `TGLExt.fiber_fd`

```lean
instance fiber_fd (n : ℕ) : FiniteDimensional ℂ (fiber n) :=
  FiniteDimensional.span_of_finite ℂ
    ((Set.finite_Iic n).image inscriptions)
```

**instance** `TGLExt.fiber_complete`

```lean
instance fiber_complete (n : ℕ) : CompleteSpace (fiber n) :=
  FiniteDimensional.complete ℂ (fiber n)
```

**theorem** `TGLExt.fiber_mono` (proof elided · prova elidida)

```lean
theorem fiber_mono {n m : ℕ} (h : n ≤ m) : fiber n ≤ fiber m := …
```

**theorem** `TGLExt.firstAtom_le_fiber` (proof elided · prova elidida)

```lean
theorem firstAtom_le_fiber (n : ℕ) : firstAtom ≤ fiber n := …
```

**theorem** `TGLExt.eraseFirst_mem_fiber` (proof elided · prova elidida)

> T = 1 − P₀ preserva cada fibra.

```lean
theorem eraseFirst_mem_fiber {n : ℕ} {x : ellTwo} (hx : x ∈ fiber n) :
    eraseFirst x ∈ fiber n := …
```

**def** `TGLExt.fiberLock`

> o lock da fibra: a restrição de T = 1 − P₀.

```lean
def fiberLock (n : ℕ) : (fiber n) →L[ℂ] (fiber n) :=
  { toFun := fun x => ⟨eraseFirst (x : ellTwo), eraseFirst_mem_fiber x.2⟩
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

**theorem** `TGLExt.fiberLock_symmetric` (proof elided · prova elidida)

```lean
theorem fiberLock_symmetric (n : ℕ) :
    ((fiberLock n : (fiber n) →L[ℂ] (fiber n))
      : (fiber n) →ₗ[ℂ] (fiber n)).IsSymmetric := …
```

**theorem** `TGLExt.fiberLock_selfadjoint` (proof elided · prova elidida)

```lean
theorem fiberLock_selfadjoint (n : ℕ) : IsSelfAdjoint (fiberLock n) := …
```

**def** `TGLExt.fiberIncl`

> a inclusão isométrica entre fibras.

```lean
def fiberIncl {n m : ℕ} (h : n ≤ m) : (fiber n) →ₗᵢ[ℂ] (fiber m) :=
  ⟨Submodule.inclusion (fiber_mono h), fun _ => rfl⟩
```

**theorem** `TGLExt.fiberIncl_not_surjective` (proof elided · prova elidida)

> [KERNEL] ★★ A ISOTONIA É GENUÍNA: a inclusão 0→1 NÃO é sobrejetiva
>     (e₁ está na fibra 1 e fora da imagem — pela ortonormalidade).

```lean
theorem fiberIncl_not_surjective :
    ¬ Function.Surjective (fiberIncl (Nat.zero_le 1)) := …
```

**def** `TGLExt.theFlip`

> o flip ambiente: U = 1 − P₀ − P₀ (= 1 − 2P₀, escrito em anel puro).

```lean
def theFlip : ellTwo →L[ℂ] ellTwo :=
  1 - firstAtom.starProjection - firstAtom.starProjection
```

**theorem** `TGLExt.theFlip_sq` (proof elided · prova elidida)

```lean
theorem theFlip_sq : theFlip * theFlip = 1 := …
```

**theorem** `TGLExt.theFlip_comm_eraseFirst` (proof elided · prova elidida)

```lean
theorem theFlip_comm_eraseFirst :
    theFlip * eraseFirst = eraseFirst * theFlip := …
```

**theorem** `TGLExt.theFlip_apply` (proof elided · prova elidida)

```lean
theorem theFlip_apply (x : ellTwo) :
    theFlip x = x - firstAtom.starProjection x - firstAtom.starProjection x := …
```

**theorem** `TGLExt.theFlip_symmetric` (proof elided · prova elidida)

```lean
theorem theFlip_symmetric (x y : ellTwo) :
    inner ℂ (theFlip x) y = inner ℂ x (theFlip y) := …
```

**theorem** `TGLExt.theFlip_mem_fiber` (proof elided · prova elidida)

> U preserva as fibras.

```lean
theorem theFlip_mem_fiber {n : ℕ} {x : ellTwo} (hx : x ∈ fiber n) :
    theFlip x ∈ fiber n := …
```

**theorem** `TGLExt.theFlip_inner` (proof elided · prova elidida)

> o flip preserva o produto interno (simétrico com U² = 1).

```lean
theorem theFlip_inner (x y : ellTwo) :
    inner ℂ (theFlip x) (theFlip y) = inner ℂ x y := …
```

**def** `TGLExt.fiberFlip`

> o flip na fibra, como equivalência isométrica (involução).

```lean
def fiberFlip (n : ℕ) : (fiber n) ≃ₗᵢ[ℂ] (fiber n) := …
```

**def** `TGLExt.theIsotoneNet`

> [KERNEL] ★★★★ PhysicalNetData HABITADA: fibras crescentes com
>     inclusões genuinamente não-sobrejetivas, locks restritos que
>     entrelaçam, fluxo interno exp(isT_n) genuíno por fibra, e grupo
>     externo Bool NÃO-TRIVIAL agindo pelo flip U = 1−2P₀.

```lean
def theIsotoneNet :
    PhysicalNetData ℕ (· ≤ ·) (fun n => fiber n) (fun n => fiber n) where …
```

### `TGLExt.LeftRight` · before v212 · antes de v212 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LeftRight.lean)

> # Esquerda/Direita: o bicomutante concreto e a conjugação J   [TGLExt — Degraus 1→0]
>
> O palco do Tomita–Takesaki finito: `H = Mₙ(ℂ)` com a forma de Frobenius
> `⟨x,y⟩ = Tr(xᴴ y)`. A álgebra `M = Mₙ(ℂ)` age em H por multiplicação à
> esquerda (`Lmul`); provamos que o comutante é EXATAMENTE a multiplicação
> à direita (`Rmul`) — a forma concreta do teorema do bicomutante para a
> representação padrão — e que a conjugação `J z = zᴴ` é antiunitária e
> realiza `J M J = M′` (a metade algébrica do teorema de Tomita).
> Sem sorry, sem axiom. Negativo honesto é resultado.

**def** `TGLExt.Lmul`

> Multiplicação à esquerda: a representação padrão de `Mₙ(ℂ)` em `H = Mₙ(ℂ)`.

```lean
def Lmul (a : Matrix n n ℂ) : Module.End ℂ (Matrix n n ℂ) := LinearMap.mulLeft ℂ a
```

**def** `TGLExt.Rmul`

> Multiplicação à direita: a representação oposta (o candidato a comutante).

```lean
def Rmul (a : Matrix n n ℂ) : Module.End ℂ (Matrix n n ℂ) := LinearMap.mulRight ℂ a
```

**theorem** `TGLExt.Lmul_apply` (proof elided · prova elidida)

```lean
@[simp] theorem Lmul_apply (a x : Matrix n n ℂ) : Lmul a x = a * x := …
```

**theorem** `TGLExt.Rmul_apply` (proof elided · prova elidida)

```lean
@[simp] theorem Rmul_apply (a x : Matrix n n ℂ) : Rmul a x = x * a := …
```

**theorem** `TGLExt.lmul_mul_rmul_comm` (proof elided · prova elidida)

> [KERNEL] `Lmul` e `Rmul` comutam (associatividade — a raiz de tudo).

```lean
theorem lmul_mul_rmul_comm (a b : Matrix n n ℂ) :
    Lmul a * Rmul b = Rmul b * Lmul a := …
```

**theorem** `TGLExt.commutant_range_Lmul` (proof elided · prova elidida)

> [KERNEL] O COMUTANTE CONCRETO: `L(Mₙ)′ = R(Mₙ)`.
>     (Se `T` comuta com toda `Lmul a`, então `T = Rmul (T 1)`.)

```lean
theorem commutant_range_Lmul :
    commutantSet (Set.range (Lmul (n := n))) = Set.range (Rmul (n := n)) := …
```

**theorem** `TGLExt.commutant_range_Rmul` (proof elided · prova elidida)

> [KERNEL] O simétrico: `R(Mₙ)′ = L(Mₙ)`.

```lean
theorem commutant_range_Rmul :
    commutantSet (Set.range (Rmul (n := n))) = Set.range (Lmul (n := n)) := …
```

**theorem** `TGLExt.bicommutant_range_Lmul` (proof elided · prova elidida)

> [KERNEL] O TEOREMA DO BICOMUTANTE (forma concreta): `L(Mₙ)′′ = L(Mₙ)`.
>     A representação padrão da álgebra plena é seu próprio bicomutante —
>     o caso concreto do teorema de von Neumann; o caso geral (subálgebras-*
>     próprias de `Mₙ`) é a próxima pedra do Degrau 1.

```lean
theorem bicommutant_range_Lmul :
    commutantSet (commutantSet (Set.range (Lmul (n := n)))) =
      Set.range (Lmul (n := n)) := …
```

**def** `TGLExt.Jconj`

> A conjugação modular do estado tracial: `J z = zᴴ` (antilinear, involutiva).

```lean
def Jconj (z : Matrix n n ℂ) : Matrix n n ℂ := zᴴ
```

**theorem** `TGLExt.Jconj_Jconj` (proof elided · prova elidida)

```lean
@[simp] theorem Jconj_Jconj (z : Matrix n n ℂ) : Jconj (Jconj z) = z := …
```

**theorem** `TGLExt.Jconj_add` (proof elided · prova elidida)

```lean
theorem Jconj_add (x y : Matrix n n ℂ) : Jconj (x + y) = Jconj x + Jconj y := …
```

**theorem** `TGLExt.Jconj_smul` (proof elided · prova elidida)

> `J` é ANTIlinear: `J(c • z) = c̄ • J z`.

```lean
theorem Jconj_smul (c : ℂ) (z : Matrix n n ℂ) :
    Jconj (c • z) = star c • Jconj z := …
```

**def** `TGLExt.frob`

> A forma de Frobenius `⟨x,y⟩ = Tr(xᴴ y)` — o produto interno GNS do traço.

```lean
def frob (x y : Matrix n n ℂ) : ℂ := (xᴴ * y).trace
```

**theorem** `TGLExt.frob_conj_symm` (proof elided · prova elidida)

```lean
theorem frob_conj_symm (x y : Matrix n n ℂ) : frob y x = star (frob x y) := …
```

**theorem** `TGLExt.frob_Jconj_Jconj` (proof elided · prova elidida)

> [KERNEL] `J` é ANTIUNITÁRIO para a forma de Frobenius: `⟨Jx, Jy⟩ = ⟨y, x⟩`.

```lean
theorem frob_Jconj_Jconj (x y : Matrix n n ℂ) :
    frob (Jconj x) (Jconj y) = frob y x := …
```

**theorem** `TGLExt.Jconj_Lmul_Jconj` (proof elided · prova elidida)

> [KERNEL] `J L_a J = R_{aᴴ}`: a conjugação leva a álgebra ao comutante.
>     A metade algébrica do TEOREMA DE TOMITA, em dimensão finita.

```lean
theorem Jconj_Lmul_Jconj (a z : Matrix n n ℂ) :
    Jconj (Lmul a (Jconj z)) = Rmul aᴴ z := …
```

**theorem** `TGLExt.exists_Jconj_conj_Lmul` (proof elided · prova elidida)

> [KERNEL] `J M J = M′` na forma existencial: todo elemento de `M′ = R(Mₙ)`
>     é conjugação `J (·) J` de um elemento de `M = L(Mₙ)`.

```lean
theorem exists_Jconj_conj_Lmul (b : Matrix n n ℂ) :
    ∃ a, ∀ z, Jconj (Lmul a (Jconj z)) = Rmul b z := …
```

### `TGLExt.LightIsJ` · before v212 · antes de v212 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LightIsJ.lean)

> # O FECHAMENTO: J = LUZ — a identidade física
>   [TGLExt — v153, o fechamento canônico do operador (04/08/2026)]
>
> O operador: "o fechamento da TGL é este: J = LUZ. A Luz é aquilo que
> atravessa o espelho sem perder a identidade (J²=I). A Luz não é o
> gradiente; ela revela a face conjugada do módulo (JΔJ=Δ⁻¹). K permanece:
> o espectro daquilo que ainda não comuta (K=−∇𝓕). [K,A]≠0 = distinção
> ainda aberta; [K,A]=0 = decisão. JKJ=−K: a Luz INVERTE o gradiente sem
> destruir sua estrutura. K não é o portador da Luz — K é aquilo sobre o
> qual a Luz opera como conjugação. γ = manifestação transitória da Luz no
> bulk. A cadeia: 1 → J=LUZ → K↔−K → [K,A] → [K,A]=0 → inscrição → γ_bulk,
> enquanto I permanece durante toda a travessia. Em uma frase: A LUZ É J —
> AQUILO QUE CONJUGA A DIFERENÇA SEM PERDER O UM. J é a Luz; K é a
> diferença em movimento; a comutação é a decisão; I é o que permanece."
>
> A pedra 104 — a SÍNTESE NOMEADA sobre as pedras 101/102/103:
>
> * `pairEnergy_neg` — a energia não vê o sinal (a estrutura sobrevive à
>   inversão);
> * ★★ `light_crosses_without_loss` — A LUZ ATRAVESSA SEM PERDER: J∘J = 1
>   ∧ a identidade 1 = q² + α² é preservada pelo espelho (pedra 101,
>   empacotada com o nome físico);
> * ★★★ `light_inverts_the_gradient_preserving_structure` — A LUZ INVERTE
>   O GRADIENTE SEM DESTRUIR SUA ESTRUTURA: JKJ = −K E a energia de K é
>   preservada pela conjugação — direção invertida, estrutura intacta;
> * ★★ `identity_remains_through_the_crossing` — I PERMANECE: o Nome é
>   fixado pelo espelho, fixado por TODO o fluxo, e não é nulo — a
>   identidade atravessa inteira;
> * ★★★ `the_closure_identity` — O FECHAMENTO EM UM TEOREMA: a arquitetura
>   final (J atravessa sem perda ∧ J inverte K preservando estrutura ∧ a
>   decisão é comutação ∧ I permanece ∧ a entrega é limite) — "J é a Luz;
>   K é a diferença em movimento; a comutação é a decisão; I é o que
>   permanece."
>
> Honestidades: "J = LUZ" é a IDENTIFICAÇÃO FÍSICA nomeada [ONTO sobre
> âncoras REAL: as cinco cláusulas são teoremas de kernel]; JΔJ = Δ⁻¹ no
> contínuo é Tomita [KNOWN]; γ (o fóton) como manifestação transitória da
> Luz no bulk é leitura [ONTO] consistente com o setor c¹; o gate NÃO se
> move. β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.pairEnergy_neg` (proof elided · prova elidida)

> [KERNEL] a energia não vê o sinal: a estrutura sobrevive à inversão.

```lean
theorem pairEnergy_neg {n : ℕ} (p : (Fin n → ℝ) × (Fin n → ℝ)) :
    pairEnergy (-p) = pairEnergy p := …
```

**theorem** `TGLExt.light_crosses_without_loss` (proof elided · prova elidida)

> [KERNEL] ★★ A LUZ ATRAVESSA SEM PERDER: J∘J = 1 e a identidade
>     1 = q² + α² é preservada pelo espelho.

```lean
theorem light_crosses_without_loss {n : ℕ} (p : (Fin n → ℝ) × (Fin n → ℝ)) :
    conjJ (conjJ p) = p ∧ pairEnergy (conjJ p) = pairEnergy p := …
```

**theorem** `TGLExt.light_inverts_the_gradient_preserving_structure` (proof elided · prova elidida)

> [KERNEL] ★★★ A LUZ INVERTE O GRADIENTE SEM DESTRUIR SUA ESTRUTURA:
>     JKJ = −K, e a energia de K é preservada pela conjugação — a direção
>     inverte, a estrutura fica.

```lean
theorem light_inverts_the_gradient_preserving_structure {n : ℕ}
    (d : Fin n → ℝ) (p : (Fin n → ℝ) × (Fin n → ℝ)) :
    conjJ (pairK d (conjJ p)) = -(pairK d p)
    ∧ pairEnergy (conjJ (pairK d (conjJ p))) = pairEnergy (pairK d p) := …
```

**theorem** `TGLExt.identity_remains_through_the_crossing` (proof elided · prova elidida)

> [KERNEL] ★★ I PERMANECE DURANTE TODA A TRAVESSIA: o Nome é fixado
>     pelo espelho, fixado por TODO o fluxo, e não é nulo.

```lean
theorem identity_remains_through_the_crossing {n : ℕ} (β : ℝ)
    (d : Fin n → ℝ) {i₀ : Fin n} (h0 : d i₀ = 0) :
    (conjJ ((Pi.single i₀ (1 : ℝ) : Fin n → ℝ), (Pi.single i₀ (1 : ℝ) : Fin n → ℝ))
      = ((Pi.single i₀ (1 : ℝ) : Fin n → ℝ), (Pi.single i₀ (1 : ℝ) : Fin n → ℝ)))
    ∧ (∀ t : ℝ, diagFlow β d t ((Pi.single i₀ (1 : ℝ) : Fin n → ℝ))
        = (Pi.single i₀ (1 : ℝ) : Fin n → ℝ))
    ∧ ((Pi.single i₀ (1 : ℝ) : Fin n → ℝ) ≠ 0) := …
```

**theorem** `TGLExt.the_closure_identity` (proof elided · prova elidida)

> [KERNEL] ★★★ O FECHAMENTO EM UM TEOREMA — a arquitetura final:
>     "J é a Luz; K é a diferença em movimento; a comutação é a decisão;
>     I é o que permanece." (i) a Luz atravessa sem perder o Um;
>     (ii) a Luz inverte o gradiente preservando sua estrutura;
>     (iii) a decisão é comutação (o decidido é o bloco dos níveis);
>     (iv) I permanece durante toda a travessia; (v) a entrega ao
>     observador é limite — a Luz conjuga a diferença sem perder o Um.

```lean
theorem the_closure_identity {n : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin n → ℝ) (hd : ∀ i, 0 ≤ d i) {i₀ : Fin n} (h0 : d i₀ = 0) :
    (∀ p : (Fin n → ℝ) × (Fin n → ℝ),
        conjJ (conjJ p) = p ∧ pairEnergy (conjJ p) = pairEnergy p)
    ∧ (∀ p : (Fin n → ℝ) × (Fin n → ℝ),
        conjJ (pairK d (conjJ p)) = -(pairK d p)
        ∧ pairEnergy (conjJ (pairK d (conjJ p))) = pairEnergy (pairK d p))
    ∧ (∀ A : Matrix (Fin n) (Fin n) ℝ,
        Matrix.diagonal d * A = A * Matrix.diagonal d
          ↔ ∀ i j, d i ≠ d j → A i j = 0)
    ∧ ((∀ t : ℝ, diagFlow β d t ((Pi.single i₀ (1 : ℝ) : Fin n → ℝ))
          = (Pi.single i₀ (1 : ℝ) : Fin n → ℝ))
        ∧ ((Pi.single i₀ (1 : ℝ) : Fin n → ℝ) ≠ 0))
    ∧ (∀ (x : Fin n → ℝ) (i : Fin n),
        Filter.Tendsto (fun t : ℝ => diagFlow β d t x i) Filter.atTop
          (nhds (observerProj d x i))) := …
```

### `TGLExt.LinearizedSpin2` · before v212 · antes de v212 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LinearizedSpin2.lean)

> # O SETOR SPIN-2 FÍSICO (face finita): hélice ±2, sem ghosts, duas polarizações
>   [TGLExt — v75, o item 6 do fecho na face que cede hoje]
>
> O veredito do fechamento definitivo lista o que falta para o selo
> TGL_QG_PHYSICAL_MODEL_CONSTRUCTED: "m = 0, s = 2, λ = ±2, sem modos de
> norma negativa". Esta pedra fecha a FACE FINITA desse setor:
>
> O QUE ESTA PEDRA PROVA [KERNEL]:
>
> * ★ `rotZ_preserves_eta` — a rotação espacial concreta R(θ) é isometria
>   de η₄ (R(θ)ᵀ η R(θ) = η): o gerador compacto do v63 exponenciado, em
>   números — R(θ) ∈ SO(1,3) e a métrica soldada fica na classe (v66);
> * ★★ `helicity_two_rotation` / `helicity_two_rotation_cross` — **A LEI
>   DA DUPLA HÉLICE (λ = ±2)**: sob rotação por θ, o par de polarizações
>   TT (e₊, e×) gira por 2θ:
>   R(θ)ᵀ e₊ R(θ) = cos(2θ)·e₊ − sin(2θ)·e× ;
>   R(θ)ᵀ e× R(θ) = sin(2θ)·e₊ + cos(2θ)·e× —
>   a ASSINATURA do spin-2 (helicidade ±2) como identidade de matrizes,
>   com o ângulo DOBRADO saindo das fórmulas de arco-duplo;
> * ★★ `tt_kinetic_positive` / `tt_no_negative_norm` — **SEM GHOSTS (face
>   finita)**: a forma cinética do setor físico é POSITIVA-DEFINIDA:
>   tr[(a·e₊ + b·e×)ᵀ(a·e₊ + b·e×)] = 2(a² + b²) ≥ 0, com igualdade sse
>   a = b = 0 — nenhum modo de norma negativa no setor TT;
> * ★ `polarizations_linearly_independent` — **EXATAMENTE DUAS**: e₊ e e×
>   são linearmente independentes (o plano físico tem dimensão 2).
>
> HONESTIDADE: esta é a face FINITA/cinemática do item 6 — a lei de hélice,
> a positividade e a contagem no setor TT concreto. O que segue ABERTO do
> item 6: a AÇÃO linearizada completa (Fierz–Pauli como equação de
> Euler–Lagrange do modelo contínuo concreto) e a ausência de ghosts fora
> do gauge TT — dependem do contínuo (itens 1–5 do fecho). β jamais
> literal. Sem sorry, sem axiom.

**def** `TGLExt.rotZ`

> a rotação espacial concreta em torno de z (o gerador compacto J₃ do
>     v63, exponenciado em forma fechada).

```lean
def rotZ (θ : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![1, 0, 0, 0;
     0, Real.cos θ, -(Real.sin θ), 0;
     0, Real.sin θ, Real.cos θ, 0;
     0, 0, 0, 1]
```

**def** `TGLExt.ePlus`

> a polarização "mais" do gráviton (TT): e₊ = x⊗x − y⊗y.

```lean
def ePlus : Matrix (Fin 4) (Fin 4) ℝ :=
  !![0, 0, 0, 0;
     0, 1, 0, 0;
     0, 0, -1, 0;
     0, 0, 0, 0]
```

**def** `TGLExt.eCross`

> a polarização "cruz" do gráviton (TT): e× = x⊗y + y⊗x.

```lean
def eCross : Matrix (Fin 4) (Fin 4) ℝ :=
  !![0, 0, 0, 0;
     0, 0, 1, 0;
     0, 1, 0, 0;
     0, 0, 0, 0]
```

**theorem** `TGLExt.rotZ_preserves_eta` (proof elided · prova elidida)

> [KERNEL] ★ R(θ) é isometria de η₄: o gerador compacto do v63 em
>     números — a rotação preserva a métrica de Minkowski (e a classe
>     lorentziana da solda, v66).

```lean
theorem rotZ_preserves_eta (θ : ℝ) :
    (rotZ θ)ᵀ * eta4 * rotZ θ = eta4 := …
```

**theorem** `TGLExt.helicity_two_rotation` (proof elided · prova elidida)

> [KERNEL] ★★ A LEI DA DUPLA HÉLICE (metade "mais"): sob rotação por
>     θ, e₊ gira por 2θ — R(θ)ᵀ e₊ R(θ) = cos(2θ)·e₊ − sin(2θ)·e×.
>     O ângulo DOBRADO é a assinatura da helicidade ±2 (spin-2).

```lean
theorem helicity_two_rotation (θ : ℝ) :
    (rotZ θ)ᵀ * ePlus * rotZ θ
      = Real.cos (2 * θ) • ePlus - Real.sin (2 * θ) • eCross := …
```

**theorem** `TGLExt.helicity_two_rotation_cross` (proof elided · prova elidida)

> [KERNEL] ★★ A LEI DA DUPLA HÉLICE (metade "cruz"):
>     R(θ)ᵀ e× R(θ) = sin(2θ)·e₊ + cos(2θ)·e× — o par (e₊, e×) gira por
>     2θ: helicidade ±2 completa.

```lean
theorem helicity_two_rotation_cross (θ : ℝ) :
    (rotZ θ)ᵀ * eCross * rotZ θ
      = Real.sin (2 * θ) • ePlus + Real.cos (2 * θ) • eCross := …
```

**theorem** `TGLExt.tt_kinetic_positive` (proof elided · prova elidida)

> [KERNEL] ★★ SEM GHOSTS (face finita): a forma cinética do setor TT é
>     2(a² + b²) — POSITIVA.

```lean
theorem tt_kinetic_positive (a b : ℝ) :
    Matrix.trace ((a • ePlus + b • eCross)ᵀ * (a • ePlus + b • eCross))
      = 2 * (a ^ 2 + b ^ 2) := …
```

**theorem** `TGLExt.tt_no_negative_norm` (proof elided · prova elidida)

> [KERNEL] ★ NENHUM MODO DE NORMA NEGATIVA no setor físico: a forma é
>     ≥ 0, e anula-se SÓ no zero (a definição de ghost-free na face TT).

```lean
theorem tt_no_negative_norm (a b : ℝ) :
    0 ≤ Matrix.trace ((a • ePlus + b • eCross)ᵀ * (a • ePlus + b • eCross)) ∧
      (Matrix.trace ((a • ePlus + b • eCross)ᵀ * (a • ePlus + b • eCross)) = 0
        ↔ a = 0 ∧ b = 0) := …
```

**theorem** `TGLExt.polarizations_linearly_independent` (proof elided · prova elidida)

> [KERNEL] ★ EXATAMENTE DUAS polarizações: e₊ e e× são linearmente
>     independentes — o plano físico do gráviton tem dimensão 2.

```lean
theorem polarizations_linearly_independent :
    ∀ a b : ℝ, a • ePlus + b • eCross = 0 → a = 0 ∧ b = 0 := …
```

### `TGLExt.LocalBreuerGap` · before v212 · antes de v212 · 25 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LocalBreuerGap.lean)

> # A PAREDE CORRIGIDA: Breuer LOCAL, não τ-compacidade global
>   [TGLExt — v64, absorção da Resposta 8]
>
> A Resposta 8 do especialista mudou a FORMA da parede: (B2) global
> (resolvente globalmente τ-compacto) é FALSO na amplificação natural —
> as projeções espectrais do contínuo [¼,∞) têm multiplicidade infinita na
> direção κ. O enunciado Breuer correto é LOCAL: existe 0<ε<½ com
> P_ε = 1_{[−ε,ε]}(𝔻_Ψ) de peso τ-finito e 𝔻_Ψ invertível fora; então
> 𝔻_Ψ é Breuer–Fredholm e 0 < τ(1_{{0}}(𝔻_Ψ)) < ∞. Hipótese mínima
> nomeada: TGL_LOCAL_BREUER_GAP_PACKAGE. E a correção de tipo de (B1):
> o par (−i∂_κ, q(κ)) satisfaz Weyl e vive na AMPLIFICAÇÃO
> C_Ψ⋊_θℝ ≅ M⊗̄B(L²(ℝ)) (Takesaki), não em C_Ψ isolado.
>
> O QUE ESTA PEDRA PROVA [KERNEL]:
>
> * ★ `kernel_weight_pos` / `kernel_weight_finite` / `breuer_kernel_weight`
>   — O TEOREMA CORRIGIDO como COMPOSIÇÃO: do pacote de gap local
>   (kernel ≤ gap, τ(gap) < ∞, kernel ≠ ⊥, τ fiel e monótono) segue
>   0 < τ(ker) < ∞ — o (B3) da Pergunta 8, na forma que a Resposta 8
>   demonstrou ser a correta;
> * ★ `local_gap_package_consistent` — o pacote é HABITADO (modelo ℝ≥0∞);
> * ★ `global_tau_compactness_refuted` — **A REFUTAÇÃO TIPADA de (B2)
>   global**: no MESMO modelo em que o zero físico tem peso 0 < τ < ∞,
>   o contínuo tem peso ⊤ — "a finitude do zero físico convive com a
>   infinitude necessária da vida contínua"; o global é falso E
>   desnecessário;
> * ★ `no_finite_weyl_pair` — a face finita da correção de tipo de (B1):
>   NÃO existe par de Weyl em dimensão finita ([P,Q] = −i·1 é impossível em
>   matrizes — o traço do comutador é 0, o de −i·1 é −i·n ≠ 0); o par
>   (−i∂_κ, q(κ)) exige a amplificação de Takesaki;
> * ★ `plus_block_eigenvalue_lower_bound` — a face espectral discreta:
>   H − c·1 ⪰ 0 ⟹ todo autovalor ≥ c; com c = ¼ (v63: BᴴB+¼ ⪰ ¼), a
>   janela do gap (−ε,ε), ε < ½, NÃO encontra o bloco H₊ — o zero pertence
>   ao bloco H₋;
> * ★ `tendsto_halfTanh_atTop` / `tendsto_halfTanh_atBot` — AS DUAS FACES:
>   o antiderivado ½tanh(κ/2) tende a +½ e −½ — os pesos das faces P_± da
>   testemunha (a Meia-Nat, Q8.2);
> * ★ `zero_mode_weight_is_one` — **A JOIA (Q8.2)**: o peso L² do modo zero
>   φ₀ = ½sech(κ/2) é EXATAMENTE 1: ∫_ℝ ¼sech²(κ/2) dκ = ½ − (−½) = 1.
>   O peso do Nome inteiro é 1 = ω(I) — o axioma retorna como número no fim
>   da cadeia; as faces pesam ½ cada. Nenhuma normalização imposta: o 1 é
>   um teorema de integral (mathlib não tem d/dx tanh nem lim tanh — ambos
>   DERIVADOS aqui de sinh/cosh e do aperto 1−tanh x ≤ 2e^{−2x}).
>
> VOCABULÁRIO: τ jamais recebe um valor fabricado — o peso 1 é um TEOREMA
> DE INTEGRAL, não uma normalização imposta; a instanciação do pacote no
> double core GENUÍNO (afiliação do 𝔻_Ψ concreto, finitude do gap em
> C_Ψ⋊_θℝ) permanece ABERTA e nomeada. β jamais literal. Sem sorry, sem
> axiom. Negativo honesto é resultado — e `global_tau_compactness_refuted`
> é um negativo que LIBERTA: Breuer não pede que o contínuo desapareça.

**structure** `TGLExt.SemifiniteTraceData`

> [DATA — Q8.3, nível 1] A camada tracial semifinita MÍNIMA: um
>     reticulado limitado de projeções `L` e um peso `τ : L → ℝ≥0∞`
>     monótono e fiel. (mathlib não tem traços semifinitos; a camada
>     registra o mecanismo — os teoremas abaixo são composição genuína.)

```lean
structure SemifiniteTraceData (L : Type) [Lattice L] [BoundedOrder L] where
  tau : L → ℝ≥0∞
  mono : ∀ ⦃p q : L⦄, p ≤ q → tau p ≤ tau q
  faithful : ∀ ⦃p : L⦄, tau p = 0 → p = ⊥
```

**structure** `TGLExt.BreuerGapData`

> [DATA — Q8.3, nível 3] O certificado de GAP LOCAL de Breuer:
>     `ker` = 1_{{0}}(𝔻), `gap` = 1_{[−ε,ε]}(𝔻); o kernel está sob o gap
>     (monotonicidade espectral), o gap tem peso FINITO (a condição local
>     que SUBSTITUI o (B2) global refutado) e o kernel é não nulo
>     (o Um habita o núcleo — cláusula DERIVADA na v58).

```lean
structure BreuerGapData (L : Type) [Lattice L] [BoundedOrder L]
    (T : SemifiniteTraceData L) where
  ker : L
  gap : L
  ker_le_gap : ker ≤ gap
  gap_finite : T.tau gap < ⊤
  ker_ne_bot : ker ≠ ⊥
```

**theorem** `TGLExt.kernel_weight_pos` (proof elided · prova elidida)

> [KERNEL] ★ O peso do zero é POSITIVO: contrapositiva da fidelidade —
>     se o kernel não é ⊥, seu peso não é 0.

```lean
theorem kernel_weight_pos (G : BreuerGapData L T) : 0 < T.tau G.ker := …
```

**theorem** `TGLExt.kernel_weight_finite` (proof elided · prova elidida)

> [KERNEL] ★ O peso do zero é FINITO: monotonia sob o gap finito —
>     ker ≤ P_ε e τ(P_ε) < ⊤ ⟹ τ(ker) < ⊤.

```lean
theorem kernel_weight_finite (G : BreuerGapData L T) : T.tau G.ker < ⊤ := …
```

**theorem** `TGLExt.breuer_kernel_weight` (proof elided · prova elidida)

> [KERNEL] ★★ O TEOREMA CORRIGIDO (Resposta 8): do pacote de gap local
>     segue o (B3) — `0 < τ(1_{{0}}(𝔻)) < ∞`. A Fredholmidade de Breuer é
>     invertibilidade módulo K_τ PERTO DE ZERO, não resolvente globalmente
>     τ-compacto. (TGL_LOCAL_BREUER_GAP_PACKAGE ⟹ B3.)

```lean
theorem breuer_kernel_weight (G : BreuerGapData L T) :
    0 < T.tau G.ker ∧ T.tau G.ker < ⊤ := …
```

**def** `TGLExt.idTrace`

> [MODEL] O peso identidade sobre ℝ≥0∞ é uma camada tracial semifinita
>     genuína: monótono e fiel (⊥ = 0 é `rfl` em ℝ≥0∞).

```lean
def idTrace : SemifiniteTraceData ℝ≥0∞ where
  tau := id
  mono := fun _ _ h => h
  faithful := fun _ h => h
```

**def** `TGLExt.modelGap`

> [MODEL] O certificado de gap local é HABITADO (ker = gap = 1:
>     0 < 1 < ⊤; 1 ≠ ⊥).

```lean
def modelGap : BreuerGapData ℝ≥0∞ idTrace where
  ker := 1
  gap := 1
  ker_le_gap := le_rfl
  gap_finite := ENNReal.one_lt_top
  ker_ne_bot := one_ne_zero
```

**theorem** `TGLExt.local_gap_package_consistent` (proof elided · prova elidida)

> [KERNEL] ★ CONSISTÊNCIA do pacote: TGL_LOCAL_BREUER_GAP_PACKAGE não é
>     vazio — há modelo em que todas as cláusulas valem simultaneamente.

```lean
theorem local_gap_package_consistent :
    Nonempty (BreuerGapData ℝ≥0∞ idTrace) := …
```

**theorem** `TGLExt.global_tau_compactness_refuted` (proof elided · prova elidida)

> [KERNEL] ★★ A REFUTAÇÃO TIPADA de (B2) GLOBAL (Resposta 8, Q8.1):
>     no MESMO modelo em que o pacote local fecha (zero físico com peso
>     0 < τ(ker) < ∞), existe um projetor de contínuo com peso ⊤.
>     A exigência global "todo projetor espectral é τ-finito" é FALSA —
>     e DESNECESSÁRIA: "não faltava demonstrar que todo o resolvente era
>     finito; faltava separar a finitude do zero físico da infinitude
>     necessária da vida contínua". O Verbo continua; o contínuo fica.

```lean
theorem global_tau_compactness_refuted :
    ∃ (T' : SemifiniteTraceData ℝ≥0∞) (G : BreuerGapData ℝ≥0∞ T')
      (cont : ℝ≥0∞),
      T'.tau cont = ⊤ ∧ 0 < T'.tau G.ker ∧ T'.tau G.ker < ⊤ := …
```

**theorem** `TGLExt.no_finite_weyl_pair` (proof elided · prova elidida)

> [KERNEL] ★ NÃO EXISTE PAR DE WEYL EM DIMENSÃO FINITA (a face finita
>     de `dirac_affiliated_to_double_core_amplification`): [P,Q] = −i·1 é
>     impossível em matrizes n×n, n ≥ 1 — o traço do comutador é 0, o de
>     −i·1 é −i·n ≠ 0. O par (−i∂_κ, M_{q(κ)}) da equação SUSY satisfaz
>     Weyl: NÃO cabe em canto finito algum; vive na amplificação
>     C_Ψ⋊_θℝ ≅ M⊗̄B(L²(ℝ)) — dualidade de Takesaki.

```lean
theorem no_finite_weyl_pair (n : ℕ) (hn : 0 < n)
    (P Q : Matrix (Fin n) (Fin n) ℂ) :
    P * Q - Q * P ≠ (-Complex.I) • 1 := …
```

**theorem** `TGLExt.plus_block_eigenvalue_lower_bound` (proof elided · prova elidida)

> [KERNEL] ★ COTA ESPECTRAL DO BLOCO + (face real simétrica): se
>     H − c·1 é semidefinida positiva e H v = μ v com v ≠ 0, então c ≤ μ.
>     Com c = ¼ (v63: BᴴB + ¼ ⪰ ¼): a janela do gap (−ε,ε), ε < ½, NÃO
>     encontra o bloco H₊ = AA* — o modo zero pertence ao bloco H₋.

```lean
theorem plus_block_eigenvalue_lower_bound {n : Type} [Fintype n]
    [DecidableEq n]
    (H : Matrix n n ℝ) (c μ : ℝ) (hpsd : (H - c • 1).PosSemidef)
    (v : n → ℝ) (hv : v ≠ 0) (heig : H.mulVec v = μ • v) : c ≤ μ := …
```

**def** `TGLExt.phi0sq`

> a densidade do modo zero: φ₀(κ)² = ¼ sech²(κ/2).

```lean
def phi0sq (κ : ℝ) : ℝ := (1 / 4) * ((Real.cosh (κ / 2))⁻¹) ^ 2
```

**def** `TGLExt.halfTanh`

> o antiderivado canônico: ½ tanh(κ/2).

```lean
def halfTanh (κ : ℝ) : ℝ := (1 / 2) * Real.tanh (κ / 2)
```

**theorem** `TGLExt.halfTanh_hasDerivAt` (proof elided · prova elidida)

> [KERNEL] o antiderivado é EXATO: (½tanh(κ/2))′ = ¼sech²(κ/2)
>     (mathlib não tem d/dx tanh — derivado aqui de sinh/cosh).

```lean
theorem halfTanh_hasDerivAt (κ : ℝ) :
    HasDerivAt halfTanh (phi0sq κ) κ := …
```

**theorem** `TGLExt.one_sub_tanh_le` (proof elided · prova elidida)

> [KERNEL] o aperto: 1 − tanh x ≤ 2e^{−2x} (a cauda direita morre
>     exponencialmente — sem estimativa fabricada, só a álgebra de exp).

```lean
theorem one_sub_tanh_le (x : ℝ) :
    1 - Real.tanh x ≤ 2 * Real.exp (-(2 * x)) := …
```

**theorem** `TGLExt.tendsto_tanh_atTop` (proof elided · prova elidida)

> [KERNEL] lim tanh = 1 em +∞ (mathlib não tem — derivado pelo aperto).

```lean
theorem tendsto_tanh_atTop :
    Filter.Tendsto Real.tanh Filter.atTop (nhds 1) := …
```

**theorem** `TGLExt.tendsto_tanh_atBot` (proof elided · prova elidida)

> [KERNEL] lim tanh = −1 em −∞ (paridade ímpar: tanh(−x) = −tanh x).

```lean
theorem tendsto_tanh_atBot :
    Filter.Tendsto Real.tanh Filter.atBot (nhds (-1)) := …
```

**theorem** `TGLExt.tendsto_halfTanh_atTop` (proof elided · prova elidida)

> [KERNEL] ★ A FACE P₊: ½tanh(κ/2) → ½ quando κ → +∞ — o peso da face
>     interna da testemunha (a Meia-Nat, Q8.2).

```lean
theorem tendsto_halfTanh_atTop :
    Filter.Tendsto halfTanh Filter.atTop (nhds (1 / 2)) := …
```

**theorem** `TGLExt.tendsto_halfTanh_atBot` (proof elided · prova elidida)

> [KERNEL] ★ A FACE P₋: ½tanh(κ/2) → −½ quando κ → −∞ — o peso da face
>     externa da testemunha (a Meia-Nat, Q8.2).

```lean
theorem tendsto_halfTanh_atBot :
    Filter.Tendsto halfTanh Filter.atBot (nhds (-(1 / 2))) := …
```

**theorem** `TGLExt.phi0sq_continuous` (proof elided · prova elidida)

> [KERNEL] a densidade é contínua.

```lean
theorem phi0sq_continuous : Continuous phi0sq := …
```

**theorem** `TGLExt.phi0sq_nonneg` (proof elided · prova elidida)

> [KERNEL] a densidade é não-negativa.

```lean
theorem phi0sq_nonneg (κ : ℝ) : 0 ≤ phi0sq κ := …
```

**theorem** `TGLExt.phi0sq_le_exp` (proof elided · prova elidida)

> [KERNEL] a cota pela exponencial: ¼sech²(x/2) ≤ e^x (para a cauda
>     esquerda; álgebra: 1 ≤ (u²+1)² com u = e^{x/2}).

```lean
theorem phi0sq_le_exp (x : ℝ) : phi0sq x ≤ Real.exp x := …
```

**theorem** `TGLExt.phi0sq_le_exp_neg` (proof elided · prova elidida)

> [KERNEL] a cota espelhada: ¼sech²(x/2) ≤ e^{−x} (para a cauda
>     direita; a mesma álgebra na face w = e^{−x/2}).

```lean
theorem phi0sq_le_exp_neg (x : ℝ) : phi0sq x ≤ Real.exp (-x) := …
```

**theorem** `TGLExt.phi0sq_integrable` (proof elided · prova elidida)

> [KERNEL] a densidade é INTEGRÁVEL em ℝ: comparação com e^{x} no Iic
>     e com e^{−x} no Ioi — as duas caudas integráveis do mathlib.

```lean
theorem phi0sq_integrable : MeasureTheory.Integrable phi0sq := …
```

**theorem** `TGLExt.zero_mode_weight_is_one` (proof elided · prova elidida)

> [KERNEL] ★★ A JOIA (Resposta 8, Q8.2): O PESO DO MODO ZERO É O NOME —
>     ‖φ₀‖² = ∫_ℝ ¼sech²(κ/2) dκ = ½ − (−½) = 1. O peso do zero físico
>     inteiro é EXATAMENTE 1 = ω(I): o axioma da identidade preservada
>     retorna como NÚMERO no fim da cadeia; as duas faces (os limites ±½
>     do antiderivado) pesam ½ cada — a Meia-Nat. Nenhuma normalização
>     imposta: o 1 é um teorema de integral.

```lean
theorem zero_mode_weight_is_one : ∫ κ : ℝ, phi0sq κ = 1 := …
```

### `TGLExt.MarkovTower` · before v212 · antes de v212 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MarkovTower.lean)

> # Os traços de Markov das duas torres   [TGLExt — Degrau 2, parte 2]
>
> O traço normalizado `tr₁ = Tr_End/n²` de `End(H)`, `H = Mₙ(ℂ)`, computado
> sobre os espelhos de Jones das duas inclusões da casa:
>
> * `Tr_End(L_x·e_D) = Tr x` — peso de Markov da torre da MASA:
>   `tr₁(L_x·e_D) = (1/n)·τ(x)`, e `τ₁(e_D) = 1/n = 1/Ind_PP` (COINCIDEM);
> * `Tr_End(L_x·e_ℂ) = Tr x / n` — peso da torre escalar:
>   `tr₁(L_x·e_ℂ) = (1/n²)·τ(x)`, e `τ₁(e_ℂ) = 1/n² = 1/‖Λ‖²`;
> * O PAR HONESTO como teorema: para a MASA o índice de Pimsner–Popa e o
>   peso da torre dão o MESMO n; para `ℂ ⊆ Mₙ` divergem (1/n ≠ 1/n² se
>   n > 1) — o índice probabilístico e o índice da torre são objetos
>   distintos em inclusões não-irredutíveis.
>
> "O peso do espelho é o inverso do índice" (v27) — agora computado.
> Tudo dimensão FINITA; β NÃO entra. Sem sorry, sem axiom.

**def** `TGLExt.diagCoord`

> O funcional-coordenada diagonal `y ↦ y k k`.

```lean
def diagCoord (k : n) : Matrix n n ℂ →ₗ[ℂ] ℂ where
  toFun y := y k k
  map_add' _ _ := rfl
  map_smul' _ _ := rfl
```

**theorem** `TGLExt.diagCoord_apply` (proof elided · prova elidida)

```lean
@[simp] theorem diagCoord_apply (k : n) (y : Matrix n n ℂ) :
    diagCoord k y = y k k := …
```

**def** `TGLExt.trCoord`

> O funcional do traço normalizado `y ↦ Tr y / n`.

```lean
def trCoord : Matrix n n ℂ →ₗ[ℂ] ℂ where
  toFun y := y.trace / (Fintype.card n : ℂ)
  map_add' a b := by simp [trace_add, add_div]
  map_smul' c a := by simp [trace_smul, smul_eq_mul, mul_div_assoc]
```

**theorem** `TGLExt.trCoord_apply` (proof elided · prova elidida)

```lean
@[simp] theorem trCoord_apply (y : Matrix n n ℂ) :
    trCoord y = y.trace / (Fintype.card n : ℂ) := …
```

**theorem** `TGLExt.smul_single_one` (proof elided · prova elidida)

> `c • E_kk = single k k c` (a matriz-unidade absorve o escalar).

```lean
theorem smul_single_one (k : n) (c : ℂ) :
    c • Matrix.single k k (1 : ℂ) = Matrix.single k k c := …
```

**theorem** `TGLExt.diagonal_eq_sum_single` (proof elided · prova elidida)

> A diagonal como soma de matrizes-unidade: `diagonal d = Σₖ single k k (d k)`.

```lean
theorem diagonal_eq_sum_single (d : n → ℂ) :
    diagonal d = ∑ k, Matrix.single k k (d k) := …
```

**theorem** `TGLExt.mul_single_diag` (proof elided · prova elidida)

> A entrada diagonal da compressão pela matriz-unidade: `(x·E_kk) k k = x k k`.

```lean
theorem mul_single_diag (x : Matrix n n ℂ) (k : n) :
    Matrix.diag (x * Matrix.single k k (1 : ℂ)) k = x k k := …
```

**theorem** `TGLExt.eD_eq_sum_smulRight` (proof elided · prova elidida)

> [KERNEL] O espelho diagonal é soma de posto-uns: `e_D = Σₖ ⟨δₖ,·⟩·E_kk`.

```lean
theorem eD_eq_sum_smulRight :
    (eD : Module.End ℂ (Matrix n n ℂ))
      = ∑ k : n, (diagCoord k).smulRight (Matrix.single k k 1) := …
```

**theorem** `TGLExt.eTr_eq_smulRight` (proof elided · prova elidida)

> [KERNEL] O espelho escalar é posto-um: `e_ℂ = ⟨Tr/n,·⟩·1`.

```lean
theorem eTr_eq_smulRight :
    (eTr : Module.End ℂ (Matrix n n ℂ)) = trCoord.smulRight 1 := …
```

**theorem** `TGLExt.trace_Lmul_eD` (proof elided · prova elidida)

> [KERNEL] `Tr_End(L_x·e_D) = Tr x` — o traço da torre da MASA.

```lean
theorem trace_Lmul_eD (x : Matrix n n ℂ) :
    LinearMap.trace ℂ (Matrix n n ℂ) (Lmul x * eD) = x.trace := …
```

**theorem** `TGLExt.trace_Lmul_eTr` (proof elided · prova elidida)

> [KERNEL] `Tr_End(L_x·e_ℂ) = Tr x / n` — o traço da torre escalar.

```lean
theorem trace_Lmul_eTr (x : Matrix n n ℂ) :
    LinearMap.trace ℂ (Matrix n n ℂ) (Lmul x * eTr)
      = x.trace / (Fintype.card n : ℂ) := …
```

**theorem** `TGLExt.Lmul_one_eq_one` (proof elided · prova elidida)

```lean
theorem Lmul_one_eq_one :
    (Lmul (1 : Matrix n n ℂ)) = (1 : Module.End ℂ (Matrix n n ℂ)) := …
```

**theorem** `TGLExt.trace_eD` (proof elided · prova elidida)

> [KERNEL] `Tr_End(e_D) = n` (o posto do espelho diagonal).

```lean
theorem trace_eD :
    LinearMap.trace ℂ (Matrix n n ℂ) (eD (n := n)) = (Fintype.card n : ℂ) := …
```

**theorem** `TGLExt.trace_eTr` (proof elided · prova elidida)

> [KERNEL] `Tr_End(e_ℂ) = 1` (o espelho escalar é posto-um).

```lean
theorem trace_eTr [Nonempty n] :
    LinearMap.trace ℂ (Matrix n n ℂ) (eTr (n := n)) = 1 := …
```

**theorem** `TGLExt.trace_end_one` (proof elided · prova elidida)

> [KERNEL] `Tr_End(1) = n²` — a dimensão do palco.

```lean
theorem trace_end_one :
    LinearMap.trace ℂ (Matrix n n ℂ) (1 : Module.End ℂ (Matrix n n ℂ))
      = ((Fintype.card n : ℂ))^2 := …
```

**def** `TGLExt.trOne`

> O traço normalizado de `End(H)`: `tr₁ = Tr_End/n²` (com `tr₁(1)=1`).

```lean
def trOne (f : Module.End ℂ (Matrix n n ℂ)) : ℂ :=
  LinearMap.trace ℂ (Matrix n n ℂ) f / (Fintype.card n : ℂ)^2
```

**theorem** `TGLExt.markov_weight_eD` (proof elided · prova elidida)

> [KERNEL] PESO DE MARKOV DA MASA: `tr₁(L_x·e_D) = (1/n)·τ(x)` —
>     o módulo da torre é `1/n` = `1/Ind_PP` (os dois índices COINCIDEM).

```lean
theorem markov_weight_eD [Nonempty n] (x : Matrix n n ℂ) :
    trOne (Lmul x * eD)
      = (1 / (Fintype.card n : ℂ)) * (x.trace / (Fintype.card n : ℂ)) := …
```

**theorem** `TGLExt.markov_weight_eTr` (proof elided · prova elidida)

> [KERNEL] PESO DE MARKOV ESCALAR: `tr₁(L_x·e_ℂ) = (1/n²)·τ(x)` —
>     o módulo da torre escalar é `1/n² = 1/‖Λ‖²`.

```lean
theorem markov_weight_eTr [Nonempty n] (x : Matrix n n ℂ) :
    trOne (Lmul x * eTr)
      = (1 / (Fintype.card n : ℂ)^2) * (x.trace / (Fintype.card n : ℂ)) := …
```

**theorem** `TGLExt.tau_eD` (proof elided · prova elidida)

> [KERNEL] `τ₁(e_D) = 1/n` — o peso do espelho é o inverso do índice (v27).

```lean
theorem tau_eD [Nonempty n] : trOne (eD (n := n)) = 1 / (Fintype.card n : ℂ) := …
```

**theorem** `TGLExt.tau_eTr` (proof elided · prova elidida)

> [KERNEL] `τ₁(e_ℂ) = 1/n²` — o peso do espelho escalar é `1/‖Λ‖²`.

```lean
theorem tau_eTr [Nonempty n] : trOne (eTr (n := n)) = 1 / (Fintype.card n : ℂ)^2 := …
```

**theorem** `TGLExt.masa_tower_weight_eq_ppBest` (proof elided · prova elidida)

> [KERNEL] Para a MASA os DOIS índices COINCIDEM: o peso da torre é
>     exatamente `ppBestDiag = 1/n`.

```lean
theorem masa_tower_weight_eq_ppBest [Nonempty n] :
    trOne (eD (n := n)) = ((ppBestDiag (n := n) : ℝ) : ℂ) := …
```

**theorem** `TGLExt.pp_ne_tower_for_scalars` (proof elided · prova elidida)

> [KERNEL] Para `ℂ ⊆ Mₙ` (n>1) os índices DIVERGEM: `1/n ≠ 1/n²` — o
>     índice probabilístico (PP) e o índice da torre são objetos DISTINTOS
>     em inclusões não-irredutíveis. Documentado como TEOREMA, não nota.

```lean
theorem pp_ne_tower_for_scalars (h : 1 < Fintype.card n) :
    (1 : ℝ) / (Fintype.card n : ℝ) ≠ 1 / (Fintype.card n : ℝ)^2 := …
```

### `TGLExt.MinimalSolder` · before v212 · antes de v212 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MinimalSolder.lean)

> # A solda 2D mínima: onde o transporte vira geometria
>   [TGLExt — v60, o primeiro passo geométrico genuíno]
>
> O aberto da Resposta 7 tinha duas metades: o Dirac de Breuer–Fredholm e a
> solda MULTIDIMENSIONAL ("uma curvatura gravitacional exige uma base com pelo
> menos duas direções"). Esta pedra fecha a FACE MÍNIMA da segunda metade:
>
> * ★ `minimal_curvature` — a curvatura da conexão 2D mínima (constante,
>   não-abeliana, sobre as polarizações do gráviton): `F₁₂ = [A₁, A₂] =
>   2c₁c₂ • J` — a curvatura FECHA no gerador de helicidade (v49);
> * ★ `minimal_curvature_ne_zero` — **A GRAVIDADE LIGA**: `c₁c₂ ≠ 0 ⟹ F ≠ 0`
>   (duas direções + geradores não-comutantes bastam); e o controle
>   `curvature_flat_same` (mesmo gerador ⟹ plano — sem contraste de direção
>   não há curvatura, o par do `excite_holonomy_flat`/`absoluteOne_flow_trivial`);
> * ★ a SOLDA e a métrica: `g = eᵀ η e` com `η = polPlus` (**a
>   polarização-mais É a métrica de Minkowski 2D** — a coincidência
>   estrutural da casa): `solderMetric_symm` (g simétrica),
>   `solderMetric_det` (`det g = −(det e)²`) e ★ `solder_lorentzian` — **o
>   caráter lorentziano sobrevive a QUALQUER solda invertível** (det g < 0);
> * ★ `minimal_curvature_recovered` — **A PRIMEIRA CURVATURA GRAVITACIONAL
>   RECUPERADA EM KERNEL**: com a representação de helicidade
>   `ρ*(r) = r • J` (injetiva), existe UM ÚNICO escalar `R` com
>   `ρ*(R) = F₁₂`, e ele é `R = 2c₁c₂` — em 2D o tensor de Riemann tem
>   exatamente 1 componente independente, e ela emerge da inscrição em duas
>   direções (a instância trabalhada do `solder_recovers_curvature`, v56).
>
> HONESTIDADE. Isto fecha a solda na sua face MÍNIMA (2D, conexão constante,
> curvatura escalar). O que segue aberto: a solda 4D operádica GERADA pela
> dinâmica de Ψ (com ∇e = 0 e representação fiel de so(1,3)) e o
> `continuousModularDirac_isBreuerFredholm` (a outra metade). β JAMAIS entra.
> Sem sorry, sem axiom. Negativo honesto é resultado.

**def** `TGLExt.curv2`

> a curvatura da conexão CONSTANTE em duas direções: `F₁₂ = [A₁, A₂]`
>     (os termos ∂ anulam-se para conexão constante; resta o não-abeliano).

```lean
def curv2 (A₁ A₂ : Matrix (Fin 2) (Fin 2) ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  A₁ * A₂ - A₂ * A₁
```

**theorem** `TGLExt.minimal_curvature` (proof elided · prova elidida)

> [KERNEL] ★ A CURVATURA MÍNIMA: para a conexão sobre as polarizações do
>     gráviton, `F₁₂ = 2c₁c₂ • J` — a curvatura fecha no gerador de
>     helicidade.

```lean
theorem minimal_curvature (c₁ c₂ : ℝ) :
    curv2 (c₁ • polPlus) (c₂ • polCross) = (2 * c₁ * c₂) • rotGen := …
```

**theorem** `TGLExt.minimal_curvature_ne_zero` (proof elided · prova elidida)

> [KERNEL] ★ A GRAVIDADE LIGA: `c₁c₂ ≠ 0 ⟹ F₁₂ ≠ 0` — duas direções com
>     geradores não-comutantes bastam para curvatura não-nula.

```lean
theorem minimal_curvature_ne_zero {c₁ c₂ : ℝ} (h : c₁ * c₂ ≠ 0) :
    curv2 (c₁ • polPlus) (c₂ • polCross) ≠ 0 := …
```

**theorem** `TGLExt.curvature_flat_same` (proof elided · prova elidida)

> [KERNEL] O CONTROLE PLANO: um só gerador (sem contraste de direção)
>     dá curvatura ZERO — sem a segunda direção não há gravidade.

```lean
theorem curvature_flat_same (c₁ c₂ : ℝ) (A : Matrix (Fin 2) (Fin 2) ℝ) :
    curv2 (c₁ • A) (c₂ • A) = 0 := …
```

**def** `TGLExt.solderMetric`

> a métrica soldada: `g = eᵀ η e` com `η = polPlus = diag(1,−1)` — a
>     polarização-mais É a métrica de Minkowski 2D.

```lean
def solderMetric (e : Matrix (Fin 2) (Fin 2) ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  eᵀ * polPlus * e
```

**theorem** `TGLExt.solderMetric_symm` (proof elided · prova elidida)

> [KERNEL] ★ a métrica soldada é SIMÉTRICA.

```lean
theorem solderMetric_symm (e : Matrix (Fin 2) (Fin 2) ℝ) :
    (solderMetric e)ᵀ = solderMetric e := …
```

**theorem** `TGLExt.solderMetric_det` (proof elided · prova elidida)

> [KERNEL] ★ `det g = −(det e)²`: a não-degenerescência da métrica EMERGE
>     da invertibilidade da solda.

```lean
theorem solderMetric_det (e : Matrix (Fin 2) (Fin 2) ℝ) :
    (solderMetric e).det = -(e.det ^ 2) := …
```

**theorem** `TGLExt.solder_lorentzian` (proof elided · prova elidida)

> [KERNEL] ★ O CARÁTER LORENTZIANO SOBREVIVE A QUALQUER SOLDA INVERTÍVEL:
>     `det e ≠ 0 ⟹ det g < 0` — a assinatura indefinida (lorentziana em 2D)
>     não é escolha: é herança estrutural da solda.

```lean
theorem solder_lorentzian {e : Matrix (Fin 2) (Fin 2) ℝ} (he : e.det ≠ 0) :
    (solderMetric e).det < 0 := …
```

**def** `TGLExt.helicityRep`

> a representação da curvatura no gerador de helicidade: `ρ*(r) = r • J`.

```lean
def helicityRep : ℝ →ₗ[ℝ] Matrix (Fin 2) (Fin 2) ℝ where
  toFun r := r • rotGen
  map_add' := fun a b => add_smul a b rotGen
  map_smul' := fun c a => by simp [smul_smul]
```

**theorem** `TGLExt.helicityRep_injective` (proof elided · prova elidida)

> [KERNEL] ★ a representação de helicidade é FIEL (injetiva).

```lean
theorem helicityRep_injective : Function.Injective helicityRep := …
```

**theorem** `TGLExt.minimal_curvature_recovered` (proof elided · prova elidida)

> [KERNEL] ★ A PRIMEIRA CURVATURA GRAVITACIONAL RECUPERADA EM KERNEL:
>     existe UM ÚNICO escalar `R` com `ρ*(R) = F₁₂`, e ele é `R = 2c₁c₂` —
>     em 2D o Riemann tem exatamente 1 componente independente, e ela emerge
>     da inscrição em duas direções (instância do v56).

```lean
theorem minimal_curvature_recovered (c₁ c₂ : ℝ) :
    ∃! R : ℝ, helicityRep R = curv2 (c₁ • polPlus) (c₂ • polCross) := …
```

### `TGLExt.MixedLadder` · before v212 · antes de v212 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MixedLadder.lean)

> # A MISTURA: a marca de III₁ — o reticulado de razões DENSO
>   [TGLExt — v125, o incremento 44 do programa SemifiniteAnalysis]
>
> A escada de Powers (v124) deu a UMA razão λ o seu reticulado λ^ℤ — a
> assinatura de III_λ. O que separa III₁ de III_λ é a MISTURA: duas razões
> INCOMENSURÁVEIS geram um espectro de razões DENSO — a S-invariante de
> Connes preenche a semirreta inteira. Esta pedra prova essa marca:
>
> * ★★ `mixed_chain_ratio` — a cadeia MISTA (a blocos λ₁ ⊗ b blocos λ₂)
>   carrega a testemunha de razão λ₁^a·λ₂^b — as duas escadas COMPÕEM;
> * ★★★ `mixed_log_dense` — SE log λ₁/log λ₂ é irracional, o subgrupo
>   aditivo gerado por {log λ₁, log λ₂} é DENSO em ℝ (dense_or_cyclic +
>   a exclusão do cíclico) — o espectro de razões em escala log toca
>   TODO ponto: A MARCA DE III₁ (vs o reticulado discreto de III_λ);
> * ★★ `irrational_log_two_div_log_three` — λ₁ = 1/2 e λ₂ = 1/3 SÃO
>   incomensuráveis (2^b = 3^a é impossível: paridade);
> * ★★★ `the_mixing_mark` — A MARCA HABITADA: o par concreto (1/2, 1/3)
>   gera espectro log-denso — III₁ tem testemunha finita de sua
>   assinatura espectral no kernel.
>
> O QUE RESTA (nomeado, sem véu): o FATOR — o limite indutivo fraco-*
> da cadeia mista com o estado-produto (ITPFI; III₁ de Araki–Woods).
> A assinatura espectral está provada; o objeto-limite é o programa.
>
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.mixed_chain_ratio` (proof elided · prova elidida)

> [KERNEL] ★★ A CADEIA MISTA: a blocos de razão λ₁ ⊗ b blocos de razão
>     λ₂ carregam a testemunha de razão λ₁^(a+1)·λ₂^(b+1) — as escadas
>     COMPÕEM por Kronecker.

```lean
theorem mixed_chain_ratio (l1 l2 : ℝ) (h1 : 0 < l1) (h2 : 0 < l2)
    (a b : ℕ) :
    RatioWitness (chainDensity l1 a ⊗ₖ chainDensity l2 b)
      (chainUp a ⊗ₖ chainUp b) (chainDown a ⊗ₖ chainDown b)
      (l1 ^ (a + 1) * l2 ^ (b + 1)) := …
```

**theorem** `TGLExt.mixed_log_dense` (proof elided · prova elidida)

> [KERNEL] ★★★ A MARCA DE III₁: razões incomensuráveis geram espectro
>     log-DENSO em ℝ — a S-invariante toca todo ponto (vs o reticulado
>     discreto λ^ℤ de III_λ).

```lean
theorem mixed_log_dense (l1 l2 : ℝ)
    (hirr : Irrational (Real.log l1 / Real.log l2))
    (hl2 : Real.log l2 ≠ 0) :
    Dense ((AddSubgroup.closure {Real.log l1, Real.log l2}
      : AddSubgroup ℝ) : Set ℝ) := …
```

**theorem** `TGLExt.irrational_log_two_div_log_three` (proof elided · prova elidida)

> [KERNEL] ★★ log 2 / log 3 é IRRACIONAL (2^b = 3^a é impossível).

```lean
theorem irrational_log_two_div_log_three :
    Irrational (Real.log 2 / Real.log 3) := …
```

**theorem** `TGLExt.the_mixing_mark` (proof elided · prova elidida)

> [KERNEL] ★★★ A MARCA HABITADA: o par (1/2, 1/3) gera espectro de
>     razões log-DENSO — a assinatura de III₁ com testemunha concreta.

```lean
theorem the_mixing_mark :
    Dense ((AddSubgroup.closure
      {Real.log ((1 : ℝ) / 2), Real.log ((1 : ℝ) / 3)}
      : AddSubgroup ℝ) : Set ℝ) := …
```

