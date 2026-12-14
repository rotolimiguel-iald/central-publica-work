<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 110 of 138 · parte 110 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_109.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_111.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.ErgodicidadeDeMautner` · v412 · 51 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ErgodicidadeDeMautner.lean)

> # ERGODICIDADE POR MAUTNER (a T1)
>
> ## A T1 e o que este arquivo formaliza
>
> A T1 do Artigo vale, na caixa, para ESTADO normal fiel e depende de duas hipóteses nomeadas: `H_K̂` e
> `H_erg` (o centralizador do estado é trivial; é propriedade do estado, não do tipo). Ela usa dois lemas de padrão de
> redação (o domínio multiplicativo e a convergência no predual). Os passos: o Lema C (o comutante relativo no produto
> cruzado), o Lema A (os fixos da mistura são o comutante), o Lema B (o traço, a esperança e a convergência), a proposição
> da cunha (`H_erg` para a cunha de Minkowski, pelo argumento de Mautner) e o resíduo que o Artigo nomeia
> (Bisognano–Wichmann para horizontes que não são de Killing). A identificação desta frente com a T1 de mesmo nome no
> Artigo é rótulo deste arquivo.
>
> Este arquivo formaliza o argumento de Mautner num Hilbert abstrato, com a fiação na luz.
>
> ## O que a pedra acrescenta ao kernel
>
> 1. **Mautner solto do contrato (seções 1 e 2).** Se o boost preserva o produto interno e reescala as
>    duas translações (por `exp s` e por `exp (-s)`), todo vetor fixo pelo boost é fixo pelas duas
>    translações; e basta UMA só dilatação que encolha. O kernel tinha o passo para a translação ao
>    longo de `nullDir`, com fase, dentro do contrato (`ContratoH2.no_point_spectrum` e
>    `eigen_null_correlation_dilation`, em `ContratoQG_v31_Teoremas.lean`).
> 2. **O que comuta com o boost é escalar, dado o vácuo único (seção 3), e a média (seção 4).** O vácuo
>    único é hipótese NOMEADA; a seção 4 usa a leitura que o kernel já tem
>    (`TheSingularityReadsTheAttractor.A1_cesaro`, o teorema ergódico médio do Mathlib).
> 3. **Um só boost na luz (8.5).** Para `s₀ ≠ 0`: o único `VF s₀` fixa só a reta do vácuo; o que comuta
>    com ele na álgebra da cunha é escalar; e as médias dele convergem, em todo vetor, à projeção sobre
>    a reta do vácuo. O kernel tem os dois primeiros para o GRUPO inteiro de boosts e não para um boost
>    isolado; as médias de um boost da luz não estão no kernel (só `A1_cesaro`, genérico). É aqui que
>    Mautner é usado.
> 4. **O domínio multiplicativo, a álgebra dos fixos e o Lema A para misturas finitas (seções 5 a 7).**
>    Sem equivalente no kernel nem no Mathlib (busca recursiva nos dois).
> 5. **A outra direção nula em quatro dimensões (8.1)** e a covariância da translação ao longo de
>    `nullMinus` sob o mesmo boost. A forma 2×2 já era do kernel (`boost_null_contract`).
>
> ## O que NÃO é novo, e está aqui só trazido à forma
>
> - **A ergodicidade da cunha da luz livre JÁ É teorema do kernel, sem condição:**
>   `LightRhoStar.centralizer_is_trivial` no certificado habitado `physicalFockCertificate`
>   (`F1Fecho394\CanonicalFockModularCoreInputR1.lean`; o core e o selo da v411 trazem
>   `certificate_inhabited` verdadeiro no registro `fechamento_v406`). A subseção 8.4 a reexporta
>   (`a_ergodicidade_na_luz_e_do_kernel`) e dá uma segunda rota, pela translação nula, que só serve
>   para mostrar que as hipóteses da seção 3 são cumpridas pela luz.
> - O vácuo como …

**theorem** `TGLExt.ErgodicidadeDeMautner.o_nucleo` (proof elided · prova elidida)

> **O NÚCLEO.** Se o coeficiente `⟪ξ, T a ξ⟫` não muda quando `a` é encolhido por fatores `r i` que
> tendem a zero, então `T a ξ = ξ` para todo `a`. É o passo de Cauchy–Schwarz do argumento de Mautner:
> o coeficiente é constante ao longo do encolhimento, o limite é `⟪ξ, ξ⟫`, e a igualdade fecha.

```lean
theorem o_nucleo {ι : Type*} (T : ℝ → H →L[ℂ] H) (r : ι → ℝ) (l : Filter ι) [l.NeBot]
    (hT : ∀ a v, ‖T a v‖ = ‖v‖) (h0 : ∀ v, T 0 v = v)
    (hcont : ∀ v, ContinuousAt (fun a => T a v) 0)
    (hr : Tendsto r l (𝓝 0)) (ξ : H)
    (hinv : ∀ i a, ⟪ξ, T a ξ⟫_ℂ = ⟪ξ, T (r i * a) ξ⟫_ℂ) (a : ℝ) :
    T a ξ = ξ := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.o_coeficiente_nao_muda_de_escala` (proof elided · prova elidida)

> Da covariância ao coeficiente: se `D i` preserva o produto interno, fixa `ξ` e leva `T a` em
> `T (r i * a)`, o coeficiente `⟪ξ, T a ξ⟫` não muda quando `a` é multiplicado por `r i`.

```lean
theorem o_coeficiente_nao_muda_de_escala {ι : Type*} (D : ι → H →L[ℂ] H) (T : ℝ → H →L[ℂ] H)
    (r : ι → ℝ) (hD : ∀ i v w, ⟪D i v, D i w⟫_ℂ = ⟪v, w⟫_ℂ)
    (hcov : ∀ i a v, D i (T a v) = T (r i * a) (D i v))
    (ξ : H) (hξ : ∀ i, D i ξ = ξ) (i : ι) (a : ℝ) :
    ⟪ξ, T a ξ⟫_ℂ = ⟪ξ, T (r i * a) ξ⟫_ℂ := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.o_fixo_do_boost_e_fixo_das_translacoes` (proof elided · prova elidida)

> **MAUTNER, na forma de família.** `δ` é o boost; `Tp` e `Tm` são as duas translações da luz, que o
> boost reescala por `exp s` e por `exp (-s)`. Todo vetor fixo pelo boost é fixo pelas duas translações.

```lean
theorem o_fixo_do_boost_e_fixo_das_translacoes
    (δ Tp Tm : ℝ → H →L[ℂ] H)
    (hδ : ∀ s v w, ⟪δ s v, δ s w⟫_ℂ = ⟪v, w⟫_ℂ)
    (hTp : ∀ a v, ‖Tp a v‖ = ‖v‖) (hTm : ∀ a v, ‖Tm a v‖ = ‖v‖)
    (hp0 : ∀ v, Tp 0 v = v) (hm0 : ∀ v, Tm 0 v = v)
    (hpc : ∀ v, ContinuousAt (fun a => Tp a v) 0) (hmc : ∀ v, ContinuousAt (fun a => Tm a v) 0)
    (hcp : ∀ s a v, δ s (Tp a v) = Tp (Real.exp s * a) (δ s v))
    (hcm : ∀ s a v, δ s (Tm a v) = Tm (Real.exp (-s) * a) (δ s v))
    (ξ : H) (hξ : ∀ s, δ s ξ = ξ) :
    (∀ a, Tp a ξ = ξ) ∧ (∀ a, Tm a ξ = ξ) := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.o_fixo_de_uma_dilatacao_e_fixo_da_translacao` (proof elided · prova elidida)

> **MAUTNER, com UMA só dilatação.** Basta um passo: uma isometria `U` que encolhe a translação por um
> fator `q` com `|q| < 1`. Todo vetor fixo por `U` é fixo pela translação.

```lean
theorem o_fixo_de_uma_dilatacao_e_fixo_da_translacao
    (U : H →L[ℂ] H) (T : ℝ → H →L[ℂ] H) (q : ℝ) (hq : |q| < 1)
    (hU : ∀ v w, ⟪U v, U w⟫_ℂ = ⟪v, w⟫_ℂ)
    (hT : ∀ a v, ‖T a v‖ = ‖v‖) (h0 : ∀ v, T 0 v = v)
    (hcont : ∀ v, ContinuousAt (fun a => T a v) 0)
    (hcov : ∀ a v, U (T a v) = T (q * a) (U v))
    (ξ : H) (hξ : U ξ = ξ) (a : ℝ) : T a ξ = ξ := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.o_fixo_de_uma_dilatacao_e_fixo_da_outra_translacao` (proof elided · prova elidida)

> A mesma conclusão quando a relação vem escrita na outra ordem, `T a (U v) = U (T (q * a) v)`, com
> `|q| < 1`.

```lean
theorem o_fixo_de_uma_dilatacao_e_fixo_da_outra_translacao
    (U : H →L[ℂ] H) (T : ℝ → H →L[ℂ] H) (q : ℝ) (hq : |q| < 1)
    (hU : ∀ v w, ⟪U v, U w⟫_ℂ = ⟪v, w⟫_ℂ)
    (hT : ∀ a v, ‖T a v‖ = ‖v‖) (h0 : ∀ v, T 0 v = v)
    (hcont : ∀ v, ContinuousAt (fun a => T a v) 0)
    (hcov : ∀ a v, T a (U v) = U (T (q * a) v))
    (ξ : H) (hξ : U ξ = ξ) (a : ℝ) : T a ξ = ξ := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.o_que_comuta_com_o_boost_e_escalar` (proof elided · prova elidida)

> **O QUE COMUTA COM O BOOST É ESCALAR, DADO O VÁCUO ÚNICO.** `M` é uma subálgebra com unidade, `Ω` é
> separador para `M` e fixo pelo boost, e vale a hipótese NOMEADA do vácuo único (todo vetor fixo pelas
> duas translações é múltiplo de `Ω`). Então todo `x` de `M` que comuta com o boost é escalar. Na T1 do
> papel isto é `H_erg` para a cunha; aqui o vácuo único é hipótese.

```lean
theorem o_que_comuta_com_o_boost_e_escalar
    (δ Tp Tm : ℝ → H →L[ℂ] H)
    (hδ : ∀ s v w, ⟪δ s v, δ s w⟫_ℂ = ⟪v, w⟫_ℂ)
    (hTp : ∀ a v, ‖Tp a v‖ = ‖v‖) (hTm : ∀ a v, ‖Tm a v‖ = ‖v‖)
    (hp0 : ∀ v, Tp 0 v = v) (hm0 : ∀ v, Tm 0 v = v)
    (hpc : ∀ v, ContinuousAt (fun a => Tp a v) 0) (hmc : ∀ v, ContinuousAt (fun a => Tm a v) 0)
    (hcp : ∀ s a v, δ s (Tp a v) = Tp (Real.exp s * a) (δ s v))
    (hcm : ∀ s a v, δ s (Tm a v) = Tm (Real.exp (-s) * a) (δ s v))
    (M : Subalgebra ℂ (H →L[ℂ] H)) (Ω : H)
    (hsep : ∀ x ∈ M, x Ω = 0 → x = 0)
    (hΩ : ∀ s, δ s Ω = Ω)
    (hvac : ∀ v : H, (∀ a, Tp a v = v) → (∀ a, Tm a v = v) → ∃ c : ℂ, v = c • Ω)
    (x : H →L[ℂ] H) (hx : x ∈ M) (hxδ : ∀ s v, δ s (x v) = x (δ s v)) :
    ∃ c : ℂ, x = c • (1 : H →L[ℂ] H) := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.os_fixos_da_dilatacao_sao_o_vacuo` (proof elided · prova elidida)

> Os fixos de uma dilatação são a reta do vácuo.

```lean
theorem os_fixos_da_dilatacao_sao_o_vacuo
    (U : H →L[ℂ] H) (Tp Tm : ℝ → H →L[ℂ] H) (q : ℝ) (hq : |q| < 1)
    (hU : ∀ v w, ⟪U v, U w⟫_ℂ = ⟪v, w⟫_ℂ)
    (hTp : ∀ a v, ‖Tp a v‖ = ‖v‖) (hTm : ∀ a v, ‖Tm a v‖ = ‖v‖)
    (hp0 : ∀ v, Tp 0 v = v) (hm0 : ∀ v, Tm 0 v = v)
    (hpc : ∀ v, ContinuousAt (fun a => Tp a v) 0) (hmc : ∀ v, ContinuousAt (fun a => Tm a v) 0)
    (hcp : ∀ a v, U (Tp a v) = Tp (q * a) (U v))
    (hcm : ∀ a v, Tm a (U v) = U (Tm (q * a) v))
    (Ω : H) (hΩ : U Ω = Ω)
    (hvac : ∀ v : H, (∀ a, Tp a v = v) → (∀ a, Tm a v = v) → ∃ c : ℂ, v = c • Ω)
    (v : H) : U v = v ↔ ∃ c : ℂ, v = c • Ω := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.o_que_comuta_com_uma_dilatacao_e_escalar` (proof elided · prova elidida)

> **O MESMO COM UMA SÓ DILATAÇÃO.** Todo `x` de `M` que comuta com uma dilatação que fixa o vácuo
> único é escalar.

```lean
theorem o_que_comuta_com_uma_dilatacao_e_escalar
    (U : H →L[ℂ] H) (Tp Tm : ℝ → H →L[ℂ] H) (q : ℝ) (hq : |q| < 1)
    (hU : ∀ v w, ⟪U v, U w⟫_ℂ = ⟪v, w⟫_ℂ)
    (hTp : ∀ a v, ‖Tp a v‖ = ‖v‖) (hTm : ∀ a v, ‖Tm a v‖ = ‖v‖)
    (hp0 : ∀ v, Tp 0 v = v) (hm0 : ∀ v, Tm 0 v = v)
    (hpc : ∀ v, ContinuousAt (fun a => Tp a v) 0) (hmc : ∀ v, ContinuousAt (fun a => Tm a v) 0)
    (hcp : ∀ a v, U (Tp a v) = Tp (q * a) (U v))
    (hcm : ∀ a v, Tm a (U v) = U (Tm (q * a) v))
    (M : Subalgebra ℂ (H →L[ℂ] H)) (Ω : H)
    (hsep : ∀ x ∈ M, x Ω = 0 → x = 0)
    (hΩ : U Ω = Ω)
    (hvac : ∀ v : H, (∀ a, Tp a v = v) → (∀ a, Tm a v = v) → ∃ c : ℂ, v = c • Ω)
    (x : H →L[ℂ] H) (hx : x ∈ M) (hxU : ∀ v, U (x v) = x (U v)) :
    ∃ c : ℂ, x = c • (1 : H →L[ℂ] H) := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_media_do_boost_converge_ao_vacuo` (proof elided · prova elidida)

> **A MÉDIA DO BOOST CONVERGE AO VÁCUO.** Com o vácuo único e de norma 1, as médias de Cesàro de uma
> dilatação convergem, em todo vetor `v`, a `⟪Ω, v⟫ • Ω`, a projeção ortogonal de `v` sobre a reta do
> vácuo. É convergência de vetores; não é a esperança condicional da álgebra.

```lean
theorem a_media_do_boost_converge_ao_vacuo
    (U : H →L[ℂ] H) (Tp Tm : ℝ → H →L[ℂ] H) (q : ℝ) (hq : |q| < 1)
    (hU : ∀ v w, ⟪U v, U w⟫_ℂ = ⟪v, w⟫_ℂ)
    (hTp : ∀ a v, ‖Tp a v‖ = ‖v‖) (hTm : ∀ a v, ‖Tm a v‖ = ‖v‖)
    (hp0 : ∀ v, Tp 0 v = v) (hm0 : ∀ v, Tm 0 v = v)
    (hpc : ∀ v, ContinuousAt (fun a => Tp a v) 0) (hmc : ∀ v, ContinuousAt (fun a => Tm a v) 0)
    (hcp : ∀ a v, U (Tp a v) = Tp (q * a) (U v))
    (hcm : ∀ a v, Tm a (U v) = U (Tm (q * a) v))
    (Ω : H) (hΩ : U Ω = Ω) (hΩ1 : ‖Ω‖ = 1)
    (hvac : ∀ v : H, (∀ a, Tp a v = v) → (∀ a, Tm a v = v) → ∃ c : ℂ, v = c • Ω)
    (v : H) :
    Tendsto (birkhoffAverage ℂ U id · v) atTop (𝓝 (⟪Ω, v⟫_ℂ • Ω)) := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_reta_limitada_por_baixo_e_constante` (proof elided · prova elidida)

> Uma reta limitada por baixo é constante.

```lean
theorem a_reta_limitada_por_baixo_e_constante (p q : ℝ) (h : ∀ t : ℝ, 0 ≤ t * p + q) : p = 0 := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_parte_real_do_defeito_e_nula` (proof elided · prova elidida)

> O passo de Choi: sob a desigualdade de Schwarz, se `a` satura a desigualdade, a parte real do
> defeito `Φ (b a) - Φ b Φ a` é nula em todo vetor.

```lean
theorem a_parte_real_do_defeito_e_nula
    (Φ : 𝔄 →ₗ[ℂ] (K →L[ℂ] K))
    (hstar : ∀ x, Φ (star x) = star (Φ x))
    (hS : ∀ x v, ‖Φ x v‖ ^ 2 ≤ RCLike.re ⟪v, Φ (star x * x) v⟫_ℂ)
    (a : 𝔄) (ha : Φ (star a * a) = star (Φ a) * Φ a) (b : 𝔄) (v : K) :
    RCLike.re ⟪v, (Φ (b * a) - Φ b * Φ a) v⟫_ℂ = 0 := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.o_dominio_multiplicativo` (proof elided · prova elidida)

> **O DOMÍNIO MULTIPLICATIVO (Choi).** `Φ` é linear, respeita a estrela e cumpre a desigualdade de
> Schwarz. Se `a` satura a desigualdade (`Φ (a⋆ a) = Φ(a)⋆ Φ(a)`), então `Φ (b a) = Φ b Φ a` para todo `b`.

```lean
theorem o_dominio_multiplicativo
    (Φ : 𝔄 →ₗ[ℂ] (K →L[ℂ] K))
    (hstar : ∀ x, Φ (star x) = star (Φ x))
    (hS : ∀ x v, ‖Φ x v‖ ^ 2 ≤ RCLike.re ⟪v, Φ (star x * x) v⟫_ℂ)
    (a : 𝔄) (ha : Φ (star a * a) = star (Φ a) * Φ a) (b : 𝔄) :
    Φ (b * a) = Φ b * Φ a := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_parabola_sem_parte_negativa_nao_tem_termo_linear` (proof elided · prova elidida)

> Uma parábola `t p + t² q` que nunca é negativa não tem termo linear.

```lean
theorem a_parabola_sem_parte_negativa_nao_tem_termo_linear (p q : ℝ)
    (h : ∀ t : ℝ, 0 ≤ t * p + t ^ 2 * q) : p = 0 := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.o_positivo_de_esperanca_nula_anula_o_vetor` (proof elided · prova elidida)

> Um operador de forma não negativa e simétrico que se anula num vetor (no valor esperado) anula o
> vetor.

```lean
theorem o_positivo_de_esperanca_nula_anula_o_vetor (P : K →L[ℂ] K)
    (hpos : ∀ v, 0 ≤ RCLike.re ⟪v, P v⟫_ℂ)
    (hsym : ∀ v w, ⟪v, P w⟫_ℂ = ⟪P v, w⟫_ℂ)
    (Ω : K) (h0 : RCLike.re ⟪Ω, P Ω⟫_ℂ = 0) : P Ω = 0 := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.o_fixo_satura_a_desigualdade` (proof elided · prova elidida)

> **O FIXO SATURA A DESIGUALDADE.** `π` é a representação, `φ` o mapa (linear, respeita a estrela,
> cumpre Schwarz na representação), `Ω` é separador e o estado de `Ω` é invariante por `φ`. Se `a` é fixo
> (`π (φ a) = π a`), então `π (φ (a⋆ a)) = π (a⋆ a)`.

```lean
theorem o_fixo_satura_a_desigualdade
    (π : 𝔄 →⋆ₐ[ℂ] (K →L[ℂ] K)) (φ : 𝔄 →ₗ[ℂ] 𝔄)
    (hstar : ∀ x, φ (star x) = star (φ x))
    (hS : ∀ x v, ‖π (φ x) v‖ ^ 2 ≤ RCLike.re ⟪v, π (φ (star x * x)) v⟫_ℂ)
    (Ω : K) (hsep : ∀ x : 𝔄, π x Ω = 0 → π x = 0)
    (hinv : ∀ x, ⟪Ω, π (φ x) Ω⟫_ℂ = ⟪Ω, π x Ω⟫_ℂ)
    (a : 𝔄) (ha : π (φ a) = π a) :
    π (φ (star a * a)) = π (star a * a) := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.os_fixos_estao_no_dominio_multiplicativo` (proof elided · prova elidida)

> **OS FIXOS ESTÃO NO DOMÍNIO MULTIPLICATIVO.** Com as mesmas hipóteses, se `a` é fixo então
> `π (φ (b a)) = π (φ b) π a` para todo `b`.

```lean
theorem os_fixos_estao_no_dominio_multiplicativo
    (π : 𝔄 →⋆ₐ[ℂ] (K →L[ℂ] K)) (φ : 𝔄 →ₗ[ℂ] 𝔄)
    (hstar : ∀ x, φ (star x) = star (φ x))
    (hS : ∀ x v, ‖π (φ x) v‖ ^ 2 ≤ RCLike.re ⟪v, π (φ (star x * x)) v⟫_ℂ)
    (Ω : K) (hsep : ∀ x : 𝔄, π x Ω = 0 → π x = 0)
    (hinv : ∀ x, ⟪Ω, π (φ x) Ω⟫_ℂ = ⟪Ω, π x Ω⟫_ℂ)
    (a : 𝔄) (ha : π (φ a) = π a) (b : 𝔄) :
    π (φ (b * a)) = π (φ b) * π a := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.os_fixos_formam_uma_algebra` (proof elided · prova elidida)

> **OS FIXOS FECHAM NO PRODUTO E NA ESTRELA.** Os fixos de `φ` (na representação) formam uma álgebra
> com estrela.

```lean
theorem os_fixos_formam_uma_algebra
    (π : 𝔄 →⋆ₐ[ℂ] (K →L[ℂ] K)) (φ : 𝔄 →ₗ[ℂ] 𝔄)
    (hstar : ∀ x, φ (star x) = star (φ x))
    (hS : ∀ x v, ‖π (φ x) v‖ ^ 2 ≤ RCLike.re ⟪v, π (φ (star x * x)) v⟫_ℂ)
    (Ω : K) (hsep : ∀ x : 𝔄, π x Ω = 0 → π x = 0)
    (hinv : ∀ x, ⟪Ω, π (φ x) Ω⟫_ℂ = ⟪Ω, π x Ω⟫_ℂ)
    (a b : 𝔄) (ha : π (φ a) = π a) (hb : π (φ b) = π b) :
    π (φ (b * a)) = π (b * a) ∧ π (φ (star a)) = π (star a) ∧ π (φ (a + b)) = π (a + b) := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_mistura_de_vetores_de_mesma_norma` (proof elided · prova elidida)

> Convexidade estrita, na forma que o Lema A usa: se uma média de vetores de mesma norma que `v`
> (pesos positivos, soma 1) é o próprio `v`, cada um deles é `v`. Sai também da convexidade estrita do
> Mathlib (`norm_sum_lt_of_strictConvexSpace`); a conta direta foi mantida.

```lean
theorem a_mistura_de_vetores_de_mesma_norma {ι : Type*} (S : Finset ι) (p : ι → ℝ)
    (hp : ∀ i ∈ S, 0 < p i) (hp1 : ∑ i ∈ S, p i = 1) (w : ι → K) (v : K)
    (hn : ∀ i ∈ S, ‖w i‖ = ‖v‖) (hsum : ∑ i ∈ S, (p i : ℂ) • w i = v) :
    ∀ i ∈ S, w i = v := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.o_valor_esperado_de_a_estrela_a` (proof elided · prova elidida)

> Na representação, o valor esperado de `a⋆ a` num vetor é o quadrado da norma de `a` no vetor.

```lean
theorem o_valor_esperado_de_a_estrela_a (π : 𝔄 →⋆ₐ[ℂ] (K →L[ℂ] K)) (a : 𝔄) (v : K) :
    RCLike.re ⟪v, π (star a * a) v⟫_ℂ = ‖π a v‖ ^ 2 := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_mistura_so_fixa_o_que_cada_ato_fixa` (proof elided · prova elidida)

> **O LEMA A, PARA MISTURAS FINITAS.** `α i` são atos que respeitam a estrela e o produto, o estado de `Ω` é
> invariante por cada um, `Ω` é separador, os pesos são positivos e somam 1. Se a mistura fixa `a`, cada
> ato fixa `a`. Não usa Choi nem a desigualdade de Schwarz: é a conta direta da variância.

```lean
theorem a_mistura_so_fixa_o_que_cada_ato_fixa {ι : Type*} (S : Finset ι) (p : ι → ℝ)
    (hp : ∀ i ∈ S, 0 < p i) (hp1 : ∑ i ∈ S, p i = 1)
    (π : 𝔄 →⋆ₐ[ℂ] (K →L[ℂ] K)) (α : ι → 𝔄 →⋆ₐ[ℂ] 𝔄)
    (Ω : K) (hsep : ∀ x : 𝔄, π x Ω = 0 → π x = 0)
    (hinv : ∀ i ∈ S, ∀ x, ⟪Ω, π (α i x) Ω⟫_ℂ = ⟪Ω, π x Ω⟫_ℂ)
    (a : 𝔄) (hfix : π (∑ i ∈ S, (p i : ℂ) • α i a) = π a) :
    ∀ i ∈ S, π (α i a) = π a := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.o_boost_encolhe_a_outra_direcao_nula` (proof elided · prova elidida)

> A outra direção nula, `nullMinus = (1, -1, 0, 0)`, é autodireção do boost da cunha, com fator
> `exp (-s)`. É a forma em quatro dimensões; a forma 2×2 já é do kernel (`boost_null_contract`, em
> `BisognanoWichmann.lean`).

```lean
theorem o_boost_encolhe_a_outra_direcao_nula (s : ℝ) :
    wedgeBoostMap s nullMinus = Real.exp (-s) • nullMinus := …
```

**def** `TGLExt.ErgodicidadeDeMautner.boostNaLuz`

> O boost da luz no Fock, `VF s`, como mapa linear contínuo.

```lean
noncomputable def boostNaLuz (s : ℝ) : F →L[ℂ] F :=
  (VF s).toLinearIsometry.toContinuousLinearMap
```

**def** `TGLExt.ErgodicidadeDeMautner.translacaoNulaMais`

> A translação ao longo de `nullDir`, `UF (a • nullDir)`, como mapa linear contínuo.

```lean
noncomputable def translacaoNulaMais (a : ℝ) : F →L[ℂ] F :=
  (UF (a • nullDir)).toLinearIsometry.toContinuousLinearMap
```

**def** `TGLExt.ErgodicidadeDeMautner.translacaoNulaMenos`

> A translação ao longo de `nullMinus`, `UF (a • nullMinus)`, como mapa linear contínuo.

```lean
noncomputable def translacaoNulaMenos (a : ℝ) : F →L[ℂ] F :=
  (UF (a • nullMinus)).toLinearIsometry.toContinuousLinearMap
```

**theorem** `TGLExt.ErgodicidadeDeMautner.o_boost_na_luz_preserva_o_produto_interno` (proof elided · prova elidida)

> O boost da luz preserva o produto interno.

```lean
theorem o_boost_na_luz_preserva_o_produto_interno (s : ℝ) (v w : F) :
    ⟪boostNaLuz s v, boostNaLuz s w⟫_ℂ = ⟪v, w⟫_ℂ := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_translacao_mais_preserva_a_norma` (proof elided · prova elidida)

> A translação ao longo de `nullDir` preserva a norma.

```lean
theorem a_translacao_mais_preserva_a_norma (a : ℝ) (v : F) : ‖translacaoNulaMais a v‖ = ‖v‖ := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_translacao_menos_preserva_a_norma` (proof elided · prova elidida)

> A translação ao longo de `nullMinus` preserva a norma.

```lean
theorem a_translacao_menos_preserva_a_norma (a : ℝ) (v : F) : ‖translacaoNulaMenos a v‖ = ‖v‖ := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_translacao_mais_em_zero_e_a_identidade` (proof elided · prova elidida)

> Em `a = 0` a translação ao longo de `nullDir` é a identidade.

```lean
theorem a_translacao_mais_em_zero_e_a_identidade (v : F) : translacaoNulaMais 0 v = v := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_translacao_menos_em_zero_e_a_identidade` (proof elided · prova elidida)

> Em `a = 0` a translação ao longo de `nullMinus` é a identidade.

```lean
theorem a_translacao_menos_em_zero_e_a_identidade (v : F) : translacaoNulaMenos 0 v = v := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_translacao_mais_e_continua_em_zero` (proof elided · prova elidida)

> A translação ao longo de `nullDir` é contínua em `a = 0`, vetor a vetor.

```lean
theorem a_translacao_mais_e_continua_em_zero (v : F) :
    ContinuousAt (fun a : ℝ => translacaoNulaMais a v) 0 := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_translacao_menos_e_continua_em_zero` (proof elided · prova elidida)

> A translação ao longo de `nullMinus` é contínua em `a = 0`, vetor a vetor.

```lean
theorem a_translacao_menos_e_continua_em_zero (v : F) :
    ContinuousAt (fun a : ℝ => translacaoNulaMenos a v) 0 := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_covariancia_do_boost_com_a_translacao_mais` (proof elided · prova elidida)

> A covariância na forma do kernel: o boost `VF s` leva a translação ao longo de `nullDir` de
> parâmetro `a` na de parâmetro `exp s * a`.

```lean
theorem a_covariancia_do_boost_com_a_translacao_mais (s a : ℝ) (v : F) :
    VF s (UF (a • nullDir) v) = UF ((Real.exp s * a) • nullDir) (VF s v) := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_covariancia_do_boost_com_a_translacao_menos` (proof elided · prova elidida)

> A covariância para a outra direção: o boost `VF s` leva a translação ao longo de `nullMinus` de
> parâmetro `a` na de parâmetro `exp (-s) * a`.

```lean
theorem a_covariancia_do_boost_com_a_translacao_menos (s a : ℝ) (v : F) :
    VF s (UF (a • nullMinus) v) = UF ((Real.exp (-s) * a) • nullMinus) (VF s v) := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.o_boost_alarga_a_translacao_mais` (proof elided · prova elidida)

> O boost alarga a translação ao longo de `nullDir` por `exp s` (a forma que a seção 2 pede).

```lean
theorem o_boost_alarga_a_translacao_mais (s a : ℝ) (v : F) :
    boostNaLuz s (translacaoNulaMais a v) = translacaoNulaMais (Real.exp s * a) (boostNaLuz s v) := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.o_boost_encolhe_a_translacao_menos` (proof elided · prova elidida)

> O boost encolhe a translação ao longo de `nullMinus` por `exp (-s)` (a forma que a seção 2
> pede).

```lean
theorem o_boost_encolhe_a_translacao_menos (s a : ℝ) (v : F) :
    boostNaLuz s (translacaoNulaMenos a v)
      = translacaoNulaMenos (Real.exp (-s) * a) (boostNaLuz s v) := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_translacao_mais_atravessa_o_boost` (proof elided · prova elidida)

> A mesma covariância escrita na outra ordem, para `nullDir`: a translação atravessa o boost com
> o parâmetro multiplicado por `exp (-s)`.

```lean
theorem a_translacao_mais_atravessa_o_boost (s a : ℝ) (v : F) :
    translacaoNulaMais a (boostNaLuz s v)
      = boostNaLuz s (translacaoNulaMais (Real.exp (-s) * a) v) := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_translacao_menos_atravessa_o_boost` (proof elided · prova elidida)

> A mesma covariância escrita na outra ordem, para `nullMinus`: a translação atravessa o boost com
> o parâmetro multiplicado por `exp s`.

```lean
theorem a_translacao_menos_atravessa_o_boost (s a : ℝ) (v : F) :
    translacaoNulaMenos a (boostNaLuz s v)
      = boostNaLuz s (translacaoNulaMenos (Real.exp s * a) v) := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.o_fixo_do_boost_da_luz_e_fixo_das_translacoes_nulas` (proof elided · prova elidida)

> **MAUTNER NA LUZ.** No Fock canônico, todo vetor fixo por `VF s` para todo `s` é fixo pelas duas
> translações nulas, `UF (a • nullDir)` e `UF (a • nullMinus)`, para todo `a`.

```lean
theorem o_fixo_do_boost_da_luz_e_fixo_das_translacoes_nulas (ψ : F) (hψ : ∀ s : ℝ, VF s ψ = ψ) :
    (∀ a : ℝ, UF (a • nullDir) ψ = ψ) ∧ (∀ a : ℝ, UF (a • nullMinus) ψ = ψ) := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_algebra_do_certificado_fisico_e_a_da_cunha` (proof elided · prova elidida)

> A álgebra da cunha do certificado físico do kernel é a álgebra `M`.

```lean
theorem a_algebra_do_certificado_fisico_e_a_da_cunha :
    physicalFockCertificate.R
      (F1Fecho.MaxwellLocalization.physicalCanonicalNet.toLightNetData.toLightOneParticle.K
        TGL.SpecificAQFT.rightWedge)
    = F1Fecho.CanonicalWedgeFlow.M := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_algebra_da_cunha_e_a_da_cunha_direita_fisica` (proof elided · prova elidida)

> `M` é a álgebra de Weyl da cunha direita física: reescrita por `physical_right_wedge_eq_KWR`, do
> kernel, que é sobre os subespaços reais.

```lean
theorem a_algebra_da_cunha_e_a_da_cunha_direita_fisica :
    F1Fecho.CanonicalWedgeFlow.M = F1Fecho.FieldWeyl.R
      (F1Fecho.MaxwellLocalization.localized F1Fecho.MaxwellLocalization.physicalRightWedge) := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_algebra_da_cunha_nao_e_abeliana` (proof elided · prova elidida)

> `M` não é feita só de escalares: tem dois elementos que não comutam (campo do certificado
> físico). Sem isso, dizer que o que comuta com o boost é escalar seria vazio.

```lean
theorem a_algebra_da_cunha_nao_e_abeliana :
    ∃ a ∈ F1Fecho.CanonicalWedgeFlow.M, ∃ b ∈ F1Fecho.CanonicalWedgeFlow.M, a * b ≠ b * a := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.o_vacuo_separa_a_algebra_da_cunha` (proof elided · prova elidida)

> O vácuo separa a álgebra da cunha `M` (é `canonical_wedge_separating`, do kernel).

```lean
theorem o_vacuo_separa_a_algebra_da_cunha (x : F →L[ℂ] F)
    (hx : x ∈ F1Fecho.CanonicalWedgeFlow.M) (h0 : x vacuum = 0) : x = 0 := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.o_vacuo_e_o_unico_fixo_da_translacao_nula_da_luz` (proof elided · prova elidida)

> O vácuo é o único fixo da translação nula da luz: todo vetor fixo por `UF (l • nullDir)` para
> todo `l` está na reta do vácuo. É `light_null_ergodic`, do kernel, no certificado físico.

```lean
theorem o_vacuo_e_o_unico_fixo_da_translacao_nula_da_luz (ψ : F)
    (hψ : ∀ l : ℝ, UF (l • nullDir) ψ = ψ) : ψ ∈ (ℂ ∙ vacuum) := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.o_fixo_da_translacao_mais_e_multiplo_do_vacuo` (proof elided · prova elidida)

> O mesmo, na forma em que a seção 3 pede o vácuo único.

```lean
theorem o_fixo_da_translacao_mais_e_multiplo_do_vacuo (v : F)
    (hv : ∀ a : ℝ, translacaoNulaMais a v = v) : ∃ c : ℂ, v = c • vacuum := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_ergodicidade_na_luz_e_do_kernel` (proof elided · prova elidida)

> **A ERGODICIDADE NA LUZ É DO KERNEL.** Todo `x` da álgebra da cunha `M` que comuta com `VF s` para
> todo `s` é escalar. Não é resultado desta pedra: é `LightRhoStar.centralizer_is_trivial` no
> certificado físico, trazido à forma em que a subseção 8.5 enuncia os teoremas de um só boost.

```lean
theorem a_ergodicidade_na_luz_e_do_kernel (x : F →L[ℂ] F)
    (hx : x ∈ F1Fecho.CanonicalWedgeFlow.M)
    (hxδ : ∀ (s : ℝ) (v : F), VF s (x v) = x (VF s v)) :
    ∃ c : ℂ, x = c • (1 : F →L[ℂ] F) := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_ergodicidade_na_luz_pela_translacao_nula` (proof elided · prova elidida)

> A mesma conclusão por uma segunda rota, a da translação nula: Mautner (seção 2), o vácuo único
> sob a translação ao longo de `nullDir` e a separação pelo vácuo. Mostra que as hipóteses da seção 3
> são todas cumpridas pela luz do kernel.

```lean
theorem a_ergodicidade_na_luz_pela_translacao_nula (x : F →L[ℂ] F)
    (hx : x ∈ F1Fecho.CanonicalWedgeFlow.M)
    (hxδ : ∀ (s : ℝ) (v : F), VF s (x v) = x (VF s v)) :
    ∃ c : ℂ, x = c • (1 : F →L[ℂ] F) := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_exponencial_de_um_negativo_encolhe` (proof elided · prova elidida)

> A exponencial de um número negativo tem módulo menor que 1.

```lean
theorem a_exponencial_de_um_negativo_encolhe {t : ℝ} (ht : t < 0) : |Real.exp t| < 1 := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.o_fixo_de_um_so_boost_da_luz_e_o_vacuo` (proof elided · prova elidida)

> **UM SÓ BOOST FIXA SÓ O VÁCUO.** Para `s₀ ≠ 0`, todo vetor fixo pelo único `VF s₀` está na reta
> do vácuo. Se `s₀ < 0`, o boost encolhe a translação ao longo de `nullDir`; se `s₀ > 0`, usa-se a
> mesma relação escrita na outra ordem. Nos dois casos o vetor é fixo por essa translação (seção 2),
> e daí está na reta do vácuo. O kernel tem este resultado para o grupo inteiro de boosts; para um
> boost isolado, não.

```lean
theorem o_fixo_de_um_so_boost_da_luz_e_o_vacuo (s₀ : ℝ) (hs : s₀ ≠ 0) (ψ : F)
    (hψ : VF s₀ ψ = ψ) : ψ ∈ (ℂ ∙ vacuum) := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.os_fixos_de_um_so_boost_da_luz_sao_a_reta_do_vacuo` (proof elided · prova elidida)

> Os fixos de um só boost `VF s₀`, `s₀ ≠ 0`, são exatamente os múltiplos do vácuo.

```lean
theorem os_fixos_de_um_so_boost_da_luz_sao_a_reta_do_vacuo (s₀ : ℝ) (hs : s₀ ≠ 0) (v : F) :
    VF s₀ v = v ↔ ∃ c : ℂ, v = c • vacuum := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.o_que_comuta_com_um_so_boost_da_luz_e_escalar` (proof elided · prova elidida)

> **O QUE COMUTA COM UM SÓ BOOST DA LUZ É ESCALAR.** Para `s₀ ≠ 0`, todo `x` da álgebra da cunha
> `M` que comuta com o único `VF s₀` é escalar. Pela seção 3, na forma de uma só dilatação; conforme
> o sinal de `s₀`, a translação que encolhe é a de `nullDir` ou a de `nullMinus`.

```lean
theorem o_que_comuta_com_um_so_boost_da_luz_e_escalar (s₀ : ℝ) (hs : s₀ ≠ 0) (x : F →L[ℂ] F)
    (hx : x ∈ F1Fecho.CanonicalWedgeFlow.M) (hxU : ∀ v : F, VF s₀ (x v) = x (VF s₀ v)) :
    ∃ c : ℂ, x = c • (1 : F →L[ℂ] F) := …
```

**theorem** `TGLExt.ErgodicidadeDeMautner.a_media_de_um_so_boost_da_luz_converge_ao_vacuo` (proof elided · prova elidida)

> **A MÉDIA DE UM SÓ BOOST DA LUZ CONVERGE AO VÁCUO.** Para `s₀ ≠ 0`, as médias de Cesàro de
> `VF s₀` convergem, em todo vetor `v` do Fock, a `⟪vacuum, v⟫ • vacuum`, a projeção ortogonal de `v`
> sobre a reta do vácuo. É convergência de vetores; não é a esperança condicional da álgebra.

```lean
theorem a_media_de_um_so_boost_da_luz_converge_ao_vacuo (s₀ : ℝ) (hs : s₀ ≠ 0) (v : F) :
    Tendsto (birkhoffAverage ℂ (boostNaLuz s₀) id · v) atTop (𝓝 (⟪vacuum, v⟫_ℂ • vacuum)) := …
```

### `TGLExt.EscolhasGlobais` · v412 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/EscolhasGlobais.lean)

**def** `Codex.CrossSelectors.names`

```lean
def names (c : Clausula n) (b : Bool) := (c.filter (fun l => l.pos == b)).map Literal.var
```

**theorem** `Codex.CrossSelectors.named` (proof elided · prova elidida)

```lean
theorem named (c : Clausula n) (i : Fin n) (b : Bool) : i ∈ names c b ↔ (⟨i,b⟩ : Literal n) ∈ c := …
```

**theorem** `Codex.CrossSelectors.signed_read` (proof elided · prova elidida)

```lean
theorem signed_read (c : Clausula n) (s : Mem n) :
    satisfeita c (readMem s) = true ↔
      (∃ i ∈ names c false, i ∉ s) ∨ (∃ i ∈ names c true, i ∈ s) := …
```

**def** `Codex.CrossSelectors.alternatives`

> Pick one positive head per clause. A negative constraint has a unique empty head.

```lean
def alternatives (c : Clausula n) : List (Rule n) :=
  let b := names c false
  match names c true with
  | [] => [⟨b,none⟩]
  | i::is => (i::is).map (fun j => ⟨b,some j⟩)
```

**theorem** `Codex.CrossSelectors.alternatives_read` (proof elided · prova elidida)

```lean
theorem alternatives_read (c : Clausula n) (s : Mem n) :
    (∃ r ∈ alternatives c, ok s r = true) ↔ satisfeita c (readMem s) = true := …
```

**def** `Codex.CrossSelectors.programs`

```lean
def programs : CNF n → List (List (Rule n))
  | [] => [[]]
  | c::p => (alternatives c).flatMap (fun r => (programs p).map (r :: ·))
```

**theorem** `Codex.CrossSelectors.joint_read` (proof elided · prova elidida)

```lean
theorem joint_read (p : CNF n) (s : Mem n) :
    (∃ q ∈ programs p, valid q s = true) ↔ passes p (readMem s) = true := …
```

**def** `Codex.CrossSelectors.checkProgram`

```lean
def checkProgram (q : List (Rule n)) := valid q (closure q)
```

**def** `Codex.CrossSelectors.scan`

```lean
def scan {A : Type} (f : A → Bool) : List A → Bool × Nat
  | [] => (false,0)
  | a::l => if f a then (true,1) else
      let z := scan f l; (z.1,z.2+1)
```

**theorem** `Codex.CrossSelectors.scan_spec` (proof elided · prova elidida)

```lean
theorem scan_spec {A} (f : A → Bool) (l : List A) : (scan f l).1 = l.any f := …
```

**theorem** `Codex.CrossSelectors.scan_all_false` (proof elided · prova elidida)

```lean
theorem scan_all_false {A} (f : A → Bool) (l : List A) (h : l.any f = false) :
    (scan f l).2 = l.length := …
```

**theorem** `Codex.CrossSelectors.selector_word` (proof elided · prova elidida)

```lean
theorem selector_word (p : CNF n) :
    (scan checkProgram (programs p)).1 = palavraDaFormula p := …
```

**theorem** `Codex.CrossSelectors.selection_count` (proof elided · prova elidida)

```lean
theorem selection_count (c : Clausula n) (p : CNF n) :
    (programs (c::p)).length = (alternatives c).length*(programs p).length := …
```

**def** `Codex.CrossSelectors.choiceClause`

```lean
def choiceClause : Clausula 2 := [⟨0,true⟩,⟨1,true⟩]
```

**def** `Codex.CrossSelectors.negative`

```lean
def negative (i : Fin 2) : Clausula 2 := [⟨i,false⟩]
```

**def** `Codex.CrossSelectors.obstruction`

```lean
def obstruction (m : Nat) : CNF 2 :=
  List.replicate (m+1) choiceClause ++ [negative 0,negative 1]
```

**theorem** `Codex.CrossSelectors.obstruction_unsat` (proof elided · prova elidida)

```lean
theorem obstruction_unsat (m : Nat) : ¬SAT (obstruction m) := …
```

**theorem** `Codex.CrossSelectors.obstruction_count` (proof elided · prova elidida)

```lean
theorem obstruction_count (m : Nat) : (programs (obstruction m)).length = 2^(m+1) := …
```

**theorem** `Codex.CrossSelectors.visits_obstruction` (proof elided · prova elidida)

```lean
theorem visits_obstruction (m : Nat) :
    scan checkProgram (programs (obstruction m)) = (false, 2^(m+1)) := …
```

### `TGLExt.FatoresCruzados` · v412 · 58 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FatoresCruzados.lean)

> Boolean sum-product factors with a shared physical variable per label.
> In a clause the running bond is a Bool: at least one literal has passed.
> Different clauses need not have disjoint scopes.

**abbrev** `IALD.FatoresCruzados.Env`

```lean
abbrev Env (n : Nat) := Fin n → Bool
```

**def** `IALD.FatoresCruzados.join`

> Boolean tensor contraction over exactly two values of the shared bond.

```lean
def join (a b : ParesIndependentes.Mask) : ParesIndependentes.Mask := ParesIndependentes.table fun i j =>
  (ParesIndependentes.read a i false && ParesIndependentes.read b false j) || (ParesIndependentes.read a i true && ParesIndependentes.read b true j)
```

**def** `IALD.FatoresCruzados.flag`

> The two-by-two transition matrix for updating the "seen true" flag.

```lean
def flag (hit : Bool) : ParesIndependentes.Mask := ParesIndependentes.table (fun i j => j == (i || hit))
```

**theorem** `IALD.FatoresCruzados.flag_product` (proof elided · prova elidida)

```lean
theorem flag_product (a b : Bool) : join (flag a) (flag b) = flag (a || b) := …
```

**structure** `IALD.FatoresCruzados.Core`

```lean
structure Core (n : Nat) where
  label : Fin n
  onFalse : ParesIndependentes.Mask
  onTrue : ParesIndependentes.Mask
```

**def** `IALD.FatoresCruzados.compileLit`

```lean
def compileLit {n} (l : Literal n) : Core n :=
  ⟨l.var,flag (false == l.pos),flag (true == l.pos)⟩
```

**def** `IALD.FatoresCruzados.evaluate`

```lean
def evaluate {n} (g : Core n) (x : Env n) := if x g.label then g.onTrue else g.onFalse
```

**theorem** `IALD.FatoresCruzados.core_spec` (proof elided · prova elidida)

```lean
theorem core_spec {n} (l : Literal n) (x : Env n) :
    evaluate (compileLit l) x = flag (l.vale x) := …
```

**theorem** `IALD.FatoresCruzados.core_psibit` (proof elided · prova elidida)

```lean
theorem core_psibit {n} (l : Literal n) (x : Env n) (incoming : Bool) :
    ∃ θ : ℝ, (TGLExt.Psibit.codeAmp θ).word =
      bitSign (ParesIndependentes.read (evaluate (compileLit l) x) incoming false) ∧
      (TGLExt.Psibit.codeAmp θ).verb =
      bitSign (ParesIndependentes.read (evaluate (compileLit l) x) incoming true) ∧
      TGLExt.Psibit.decodeAmp (TGLExt.Psibit.codeAmp θ) = TGLExt.Psibit.v θ := …
```

**def** `IALD.FatoresCruzados.contract`

```lean
def contract {n} (gs : List (Core n)) (x : Env n) :=
  gs.foldr (fun g acc => join (evaluate g x) acc) (flag false)
```

**theorem** `IALD.FatoresCruzados.contract_clause` (proof elided · prova elidida)

```lean
theorem contract_clause {n} (c : Clausula n) (x : Env n) :
    contract (c.map compileLit) x = flag (satisfeita c x) := …
```

**theorem** `IALD.FatoresCruzados.contract_segments` (proof elided · prova elidida)

> Literals from any number of pairs, grouped into segments, may be
> contracted separately under the same x. Each segment still has a two-state bond.

```lean
theorem contract_segments {n} (chunks : List (Clausula n)) (x : Env n) :
    chunks.foldr (fun c tail => join (contract (c.map compileLit) x) tail) (flag false) =
      flag (satisfeita chunks.flatten x) := …
```

**theorem** `IALD.FatoresCruzados.regroup` (proof elided · prova elidida)

```lean
theorem regroup {n} (p q : Clausula n) (h : p.Perm q) (x : Env n) :
    contract (p.map compileLit) x = contract (q.map compileLit) x := …
```

**def** `IALD.FatoresCruzados.factorize`

```lean
def factorize {n} (p : CNF n) := p.map (List.map compileLit)
```

**def** `IALD.FatoresCruzados.output`

```lean
def output {n} (g : List (Core n)) (x : Env n) := ParesIndependentes.read (contract g x) false true
```

**def** `IALD.FatoresCruzados.accept`

```lean
def accept {n} (p : List (List (Core n))) (x : Env n) := p.all (fun g => output g x)
```

**theorem** `IALD.FatoresCruzados.output_clause` (proof elided · prova elidida)

```lean
theorem output_clause {n} (c : Clausula n) (x : Env n) :
    output (c.map compileLit) x = satisfeita c x := …
```

**theorem** `IALD.FatoresCruzados.flat_exact` (proof elided · prova elidida)

```lean
theorem flat_exact {n} (p : CNF n) (x : Env n) :
    accept (factorize p) x = passes p x := …
```

**theorem** `IALD.FatoresCruzados.intersect_any` (proof elided · prova elidida)

> Intersect even an arbitrary previously correlated relation, pointwise.
> The old relation and the new clause see the same external variable x[i] at
> every occurrence; only the internal clause flag is existentially contracted.

```lean
theorem intersect_any {n} (r : Env n → Bool) (c : Clausula n) (x : Env n) :
    (r x && output (c.map compileLit) x) = (r x && satisfeita c x) := …
```

**def** `IALD.FatoresCruzados.existsPair`

```lean
def existsPair (f : Bool → Bool → Bool) :=
  (f false false || f false true) || (f true false || f true true)
```

**theorem** `IALD.FatoresCruzados.existsPair_spec` (proof elided · prova elidida)

```lean
private theorem existsPair_spec (f : Bool → Bool → Bool) :
    existsPair f = true ↔ ∃ a b, f a b = true := …
```

**theorem** `IALD.FatoresCruzados.join_spec` (proof elided · prova elidida)

```lean
private theorem join_spec (a b : Mask) (i j : Bool) :
    read (join a b) i j = true ↔ ∃ k, read a i k = true ∧ read b k j = true := …
```

**abbrev** `IALD.FatoresCruzados.PairData`

> The first row data is any local correlation. The second says which of
> its four valuations satisfies the literals of the crossing clause at this pair.

```lean
abbrev PairData := Mask × Mask
```

**def** `IALD.FatoresCruzados.eliminatePair`

```lean
def eliminatePair (d : PairData) : Mask := table fun i j =>
  existsPair (fun a b => read d.1 a b && (j == (i || read d.2 a b)))
```

**theorem** `IALD.FatoresCruzados.eliminatePair_spec` (proof elided · prova elidida)

```lean
private theorem eliminatePair_spec (d : PairData) (i j : Bool) :
    read (eliminatePair d) i j = true ↔
      ∃ a b, read d.1 a b = true ∧ j = (i || read d.2 a b) := …
```

**def** `IALD.FatoresCruzados.closePairs`

```lean
def closePairs : List PairData → Mask × Nat
  | [] => (flag false,0)
  | d::ds =>
    let t := closePairs ds
    (join (eliminatePair d) t.1,t.2+1)
```

**def** `IALD.FatoresCruzados.trace`

```lean
def trace : List PairData → List (Bool × Bool) → Bool → Bool → Bool
  | [],[],i,j => j == i
  | d::ds,(a,b)::cs,i,j =>
    read d.1 a b && trace ds cs (i || read d.2 a b) j
  | _,_,_,_ => false
```

**theorem** `IALD.FatoresCruzados.closePairs_spec` (proof elided · prova elidida)

```lean
theorem closePairs_spec (ds : List PairData) (i j : Bool) :
    read (closePairs ds).1 i j = true ↔ ∃ cs, trace ds cs i j = true := …
```

**theorem** `IALD.FatoresCruzados.closePairs_steps` (proof elided · prova elidida)

> Exactly one constant-size pair elimination and one two-by-two matrix
> contraction at each step. Label axes have already been grouped by pair.

```lean
theorem closePairs_steps (ds : List PairData) : (closePairs ds).2 = ds.length := …
```

**theorem** `IALD.FatoresCruzados.shared_lit` (proof elided · prova elidida)

```lean
private theorem shared_lit {n} (l : Literal (n+n)) (x y : Env n) :
    ParesIndependentes.literal (splitLit l).2 (x (splitLit l).1) (y (splitLit l).1) =
      l.vale (Fin.append x y) := …
```

**def** `IALD.FatoresCruzados.testLiteral`

```lean
def testLiteral {n} (s : State n) (l : Literal (n+n)) : Bool × Nat :=
  let localLit := splitLit l
  let updated := insert s localLit.1 (rule [localLit.2])
  (decode updated.1,updated.2+n)
```

**theorem** `IALD.FatoresCruzados.literal_witness` (proof elided · prova elidida)

```lean
theorem literal_witness {n} (s : State n) (l : Literal (n+n)) :
    (testLiteral s l).1 = true ↔
    ∃ x y, allows s x y = true ∧ l.vale (Fin.append x y) = true := …
```

**def** `IALD.FatoresCruzados.oneCrossing`

> Flat crossing clause, with no grouping supplied. Try each of its own
> literals against the same independent-pair state. Short circuit on success.
> The counter charges addresses actually visited and a full decode scan per try.

```lean
def oneCrossing {n} (s : State n) : Clausula (n+n) → Bool × Nat
  | [] => (false,0)
  | l::c =>
    let a := testLiteral s l
    if a.1 then a else
      let b := oneCrossing s c
      (b.1,a.2+b.2)
```

**theorem** `IALD.FatoresCruzados.one_witness` (proof elided · prova elidida)

```lean
theorem one_witness {n} (s : State n) (c : Clausula (n+n)) :
    (oneCrossing s c).1 = true ↔
      ∃ x y, allows s x y = true ∧ satisfeita c (Fin.append x y) = true := …
```

**theorem** `IALD.FatoresCruzados.crossing_charge` (proof elided · prova elidida)

```lean
theorem crossing_charge {n} (s : State n) (c : Clausula (n+n)) :
    (oneCrossing s c).2 ≤ 2*n*c.length := …
```

**theorem** `IALD.FatoresCruzados.one_flat_word` (proof elided · prova elidida)

```lean
theorem one_flat_word {n} (base : List (LocalClause n)) (c : Clausula (n+n)) :
    (oneCrossing (ParesIndependentes.run base (ParesIndependentes.full n)).1 c).1 =
      palavraDaFormula (flatten base ++ [c]) := …
```

**def** `IALD.FatoresCruzados.word`

```lean
def word {n} (p : List (List (Core n))) := RotulosCompartilhados.search n (accept p)
```

**theorem** `IALD.FatoresCruzados.global_word` (proof elided · prova elidida)

```lean
theorem global_word {n} (p : CNF n) : word (factorize p) = palavraDaFormula p := …
```

**theorem** `IALD.FatoresCruzados.global_probes` (proof elided · prova elidida)

```lean
theorem global_probes {n} (p : CNF n) (h : ¬ SAT p) :
    RotulosCompartilhados.probes n (accept (factorize p)) = (false,2^n) := …
```

**inductive** `IALD.FatoresCruzados.Mark`

> Concrete fixed alphabet: binary labels, explicit sign or eight table bits,
> and one end-of-clause symbol. A label's terminating marker is common to both.

```lean
inductive Mark | digit (b : Bool) | endLabel | bit (b : Bool) | endClause
```

**def** `IALD.FatoresCruzados.address`

```lean
def address (i : Nat) : List Mark := i.bits.map Mark.digit ++ [.endLabel]
```

**def** `IALD.FatoresCruzados.packMask`

```lean
def packMask (m : ParesIndependentes.Mask) : List Mark :=
  [.bit m.low.word,.bit m.low.verb,.bit m.high.word,.bit m.high.verb]
```

**def** `IALD.FatoresCruzados.orig`

```lean
def orig {n} (l : Literal n) := address l.var.val ++ [.bit l.pos]
```

**def** `IALD.FatoresCruzados.serial`

```lean
def serial {n} (g : Core n) := address g.label.val ++ packMask g.onFalse ++ packMask g.onTrue
```

**def** `IALD.FatoresCruzados.input`

```lean
def input {n} (p : CNF n) := p.flatMap (fun c => c.flatMap orig ++ [.endClause])
```

**def** `IALD.FatoresCruzados.encoded`

```lean
def encoded {n} (p : List (List (Core n))) := p.flatMap (fun c => c.flatMap serial ++ [.endClause])
```

**def** `IALD.FatoresCruzados.occurrences`

```lean
def occurrences {n} (p : CNF n) := (p.map List.length).sum
```

**theorem** `IALD.FatoresCruzados.local_size` (proof elided · prova elidida)

```lean
theorem local_size {n} (c : Clausula n) :
    ((c.map compileLit).flatMap serial).length = (c.flatMap orig).length + 7*c.length := …
```

**theorem** `IALD.FatoresCruzados.encoded_size` (proof elided · prova elidida)

```lean
theorem encoded_size {n} (p : CNF n) :
    (encoded (factorize p)).length = (input p).length + 7*occurrences p := …
```

**theorem** `IALD.FatoresCruzados.literals_fit` (proof elided · prova elidida)

```lean
private theorem literals_fit {n} (c : Clausula n) : c.length ≤ (c.flatMap orig).length := …
```

**theorem** `IALD.FatoresCruzados.linear_encoding` (proof elided · prova elidida)

```lean
theorem linear_encoding {n} (p : CNF n) : (encoded (factorize p)).length ≤ 8*(input p).length := …
```

**def** `IALD.FatoresCruzados.metered`

> For one fixed global assignment, each literal contributes exactly one
> 2-by-2 contraction, i.e. eight ANDs and four ORs in the dense implementation.
> No head-movement or global existential cost is hidden inside this count.

```lean
def metered {n} : List (Core n) → Env n → ParesIndependentes.Mask × Nat
  | [],_ => (flag false,0)
  | g::gs,x =>
    let t := metered gs x
    (join (evaluate g x) t.1,t.2+12)
```

**theorem** `IALD.FatoresCruzados.metered_exact` (proof elided · prova elidida)

```lean
theorem metered_exact {n} (gs : List (Core n)) (x : Env n) :
    metered gs x = (contract gs x,12*gs.length) := …
```

**def** `IALD.FatoresCruzados.xy`

> The pairs (a,b) and (c,d) are both constrained internally to equality.
> Two genuinely crossing clauses force a and c to disagree, while two others
> force them to agree. The two crossing blocks separately admit witnesses.

```lean
def xy (a b : Fin 4) (p q : Bool) : Clausula 4 := [⟨a,p⟩,⟨b,q⟩]
```

**def** `IALD.FatoresCruzados.equal`

```lean
def equal (a b : Fin 4) : CNF 4 := [xy a b false true,xy a b true false]
```

**def** `IALD.FatoresCruzados.differ`

```lean
def differ (a b : Fin 4) : CNF 4 := [xy a b true true,xy a b false false]
```

**def** `IALD.FatoresCruzados.seed`

```lean
def seed : CNF 4 := equal 0 1 ++ equal 2 3
```

**theorem** `IALD.FatoresCruzados.crossing_contradiction` (proof elided · prova elidida)

```lean
theorem crossing_contradiction :
    word (factorize (seed ++ equal 0 2)) = true ∧
    word (factorize (seed ++ differ 0 2)) = true ∧
    word (factorize (seed ++ equal 0 2 ++ differ 0 2)) = false := …
```

### `TGLExt.FatoresIndependentes` · v412 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FatoresIndependentes.lean)

> Conditional independence glues actual valuations. The block partition and
> the pair indices in the direct query are given; this is not a parsing cost.

**def** `Codex.IndependentFactors.appears`

```lean
def appears (p : CNF n) (i : Fin n) :=
  p.any (fun c => c.any (fun l => l.var == i))
```

**def** `Codex.IndependentFactors.splitAtLabels`

```lean
def splitAtLabels (p q : CNF n) (ms : List (Literal n)) : Prop :=
  ∀ i, appears p i = true → appears q i = true → ∃ l ∈ ms, l.var = i
```

**def** `Codex.IndependentFactors.paste`

```lean
def paste (p : CNF n) (x y : Fin n → Bool) (i : Fin n) :=
  if appears p i then x i else y i
```

**theorem** `Codex.IndependentFactors.transfer` (proof elided · prova elidida)

```lean
private theorem transfer (p : CNF n) (x y : Fin n → Bool)
    (agrees : ∀ i, appears p i = true → x i = y i) (ok : passes p x = true) :
    passes p y = true := …
```

**theorem** `Codex.IndependentFactors.append_sat` (proof elided · prova elidida)

```lean
private theorem append_sat (p q : CNF n) (x : Fin n → Bool) :
    passes (p++q) x = true ↔ passes p x = true ∧ passes q x = true := …
```

**theorem** `Codex.IndependentFactors.glue` (proof elided · prova elidida)

```lean
theorem glue (p q : CNF n) (ms : List (Literal n)) (cut : splitAtLabels p q ms)
    (x y : Fin n → Bool) (px : passes p x=true) (qy : passes q y=true)
    (xm : Agrees x ms) (ym : Agrees y ms) :
    passes (p++q) (paste p x y) = true ∧ Agrees (paste p x y) ms := …
```

**theorem** `Codex.IndependentFactors.compatible_factors` (proof elided · prova elidida)

```lean
theorem compatible_factors (p q : CNF n) (ms : List (Literal n)) (cut : splitAtLabels p q ms) :
    Compatible (p++q) ms ↔ Compatible p ms ∧ Compatible q ms := …
```

**theorem** `Codex.IndependentFactors.factor_bits` (proof elided · prova elidida)

```lean
theorem factor_bits (p q : CNF n) (ms : List (Literal n)) (cut : splitAtLabels p q ms) :
    search (p++q) ms = (search p ms && search q ms) := …
```

**def** `Codex.IndependentFactors.separated`

```lean
def separated (ms : List (Literal n)) : List (CNF n) → Prop
  | [] => True
  | p::rest => splitAtLabels p rest.flatten ms ∧ separated ms rest
```

**def** `Codex.IndependentFactors.blockBits`

> One exact compatibility query per supplied block if all preceding blocks
> succeed, and a final consistency check for the common marks.

```lean
def blockBits (ms : List (Literal n)) : List (CNF n) → Bool
  | [] => consistent ms
  | p::rest => search p ms && blockBits ms rest
```

**theorem** `Codex.IndependentFactors.chain_factors` (proof elided · prova elidida)

```lean
theorem chain_factors (ms : List (Literal n)) (blocks : List (CNF n))
    (cut : separated ms blocks) : blockBits ms blocks = search blocks.flatten ms := …
```

**theorem** `Codex.IndependentFactors.mixed_pairs` (proof elided · prova elidida)

```lean
private theorem mixed_pairs {k : Nat} (i : Fin k) (b : Bool) (x : Fin (2*k) → Bool) :
    passes (pairs k true ++ continuation i b) x = true ↔
      (∀ j, x (addr j false) ≠ x (addr j true)) ∧ x (addr i b)=true := …
```

**def** `Codex.IndependentFactors.pairBit`

> The final unit picks member b of pair i. Querying side s of pair j for
> value v only compares the two supplied indices when the probe is already parsed.

```lean
def pairBit {k : Nat} (i : Fin k) (b : Bool) (j : Fin k) (s v : Bool) :=
  if j=i then ((s == b) == v) else true
```

**def** `Codex.IndependentFactors.orient`

```lean
private def orient {k : Nat} (i : Fin k) (b : Bool) (j : Fin k) (s v : Bool) (t : Fin k) :=
  if t=i then b else if t=j then (if v then s else !s) else false
```

**theorem** `Codex.IndependentFactors.exact_pair_query` (proof elided · prova elidida)

```lean
theorem exact_pair_query {k : Nat} (i : Fin k) (b : Bool) (j : Fin k) (s v : Bool) :
    pairBit i b j s v = true ↔
      Compatible (pairs k true ++ continuation i b) [⟨addr j s,v⟩] := …
```

**def** `Codex.IndependentFactors.counted`

> Only the calls to the compatibility algorithm for complete blocks are counted.
> The final consistency check, the search inside each block and finding the cut
> are separate operations.

```lean
def counted (ms : List (Literal n)) : List (CNF n) → Bool × Nat
  | [] => (consistent ms,0)
  | p::rest => if search p ms then
      let tail := counted ms rest
      (tail.1,tail.2+1)
    else (false,1)
```

**theorem** `Codex.IndependentFactors.count_blocks` (proof elided · prova elidida)

```lean
theorem count_blocks (ms : List (Literal n)) (blocks : List (CNF n)) :
    (counted ms blocks).1 = blockBits ms blocks ∧ (counted ms blocks).2 ≤ blocks.length := …
```

**theorem** `Codex.IndependentFactors.split_query_bound` (proof elided · prova elidida)

```lean
theorem split_query_bound (ms : List (Literal n)) (blocks : List (CNF n))
    (cut : separated ms blocks) :
    (counted ms blocks).1 = search blocks.flatten ms ∧ (counted ms blocks).2 ≤ blocks.length := …
```

### `TGLExt.FechoNaFita` · v412 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FechoNaFita.lean)

**theorem** `Codex.SparseHornTape.changed_iff` (proof elided · prova elidida)

```lean
theorem changed_iff (r : Rule n) (s : Mem n) :
    changeBit r s = decide (stepRule s r ≠ s) := …
```

**theorem** `Codex.SparseHornTape.fail_when_stable` (proof elided · prova elidida)

```lean
theorem fail_when_stable (r : Rule n) (s : Mem n) (hs : stepRule s r = s) :
    failure r s = !ok s r := …
```

**theorem** `Codex.SparseHornTape.trace_mem` (proof elided · prova elidida)

```lean
theorem trace_mem (p : List (Rule n)) (s : Mem n) (h b : Bool) :
    (traceResult p s h b).1 = sweep p s := …
```

**theorem** `Codex.SparseHornTape.trace_changed` (proof elided · prova elidida)

```lean
theorem trace_changed (p : List (Rule n)) (s : Mem n) (h b : Bool) :
    (traceResult p s h b).2.1 = (h || decide (sweep p s ≠ s)) := …
```

**theorem** `Codex.SparseHornTape.trace_bad_fixed` (proof elided · prova elidida)

```lean
theorem trace_bad_fixed (p : List (Rule n)) (s : Mem n) (h b : Bool) (hs : sweep p s = s) :
    (traceResult p s h b).2.2 = (b || !valid p s) := …
```

**theorem** `Codex.SparseHornTape.pass_length` (proof elided · prova elidida)

```lean
theorem pass_length (p : List (Rule n)) : costPass p ≤ 2*(program p).length := …
```

**theorem** `Codex.SparseHornTape.clauses_length` (proof elided · prova elidida)

```lean
theorem clauses_length (p : List (Rule n)) : p.length ≤ (program p).length := …
```

**theorem** `Codex.SparseHornTape.back_trace` (proof elided · prova elidida)

```lean
theorem back_trace (l r : List Sym) (s : Finset Nat) (a h b : Bool) :
    run (l.length+1) ⟨.back,a,h,b,l,r,0,s⟩ = readCfg [] (l.reverse++r) s true false false := …
```

**def** `Codex.SparseHornTape.start`

```lean
def start (p : List (Rule n)) (s : Mem n) := readCfg [] (program p) (written s) true false false
```

**theorem** `Codex.SparseHornTape.halts_from` (proof elided · prova elidida)

```lean
theorem halts_from (p : List (Rule n)) (k : Nat) (s : Mem n) (hs : s ⊆ heads p)
    (hk : (heads p).card < s.card+k) :
    ∃ T ≤ k*(3*(program p).length+2),
      (run T (start p s)).mode = .halt (valid p (settle p k s)) := …
```

**def** `Codex.SparseHornTape.moves`

> Physical movement of both heads between configurations, in unit cell boundaries crossed.

```lean
def moves (x y : Cfg) := Nat.dist x.left.length y.left.length + Nat.dist x.pos y.pos
```

**def** `Codex.SparseHornTape.travel`

```lean
def travel : Nat → Cfg → Nat
  | 0,_ => 0
  | k+1,c => moves c (step c) + travel k (step c)
```

**theorem** `Codex.SparseHornTape.one_tick` (proof elided · prova elidida)

```lean
theorem one_tick (c : Cfg) : moves c (step c) ≤ 2 := …
```

**theorem** `Codex.SparseHornTape.travel_bound` (proof elided · prova elidida)

```lean
theorem travel_bound (T : Nat) (c : Cfg) : travel T c ≤ 2*T := …
```

**theorem** `Codex.SparseHornTape.sparse_horn_tape` (proof elided · prova elidida)

```lean
theorem sparse_horn_tape (p : List (Rule n)) :
    let L := …
```

### `TGLExt.FitaComCusto` · v412 · 52 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FitaComCusto.lean)

**structure** `IALD.FitaComCusto.Mask`

> Os quatro bits são as quatro entradas de uma tabela binária.

```lean
structure Mask where
  ff : Bool
  ft : Bool
  tf : Bool
  tt : Bool
```

**def** `IALD.FitaComCusto.Mask.read`

```lean
def Mask.read (m : Mask) : Bool → Bool → Bool
  | false, false => m.ff
  | false, true => m.ft
  | true, false => m.tf
  | true, true => m.tt
```

**def** `IALD.FitaComCusto.Mask.tab`

```lean
def Mask.tab (f : Bool → Bool → Bool) : Mask :=
  ⟨f false false, f false true, f true false, f true true⟩
```

**theorem** `IALD.FitaComCusto.read_tab` (proof elided · prova elidida)

```lean
@[simp] theorem read_tab (f : Bool → Bool → Bool) (a b : Bool) :
    (Mask.tab f).read a b = f a b := …
```

**def** `IALD.FitaComCusto.ban`

> Se a atribuição toma precisamente (a,b), a cláusula que proíbe (a,b) é falsa.

```lean
def ban {k : Nat} (a b : Bool) : Clausula (k+2) := [⟨0,!a⟩, ⟨1,!b⟩]
```

**def** `IALD.FitaComCusto.look`

```lean
def look (r : Mask) : List (Bool × Bool) :=
  [(false,false),(false,true),(true,false),(true,true)].filter
    (fun p => !(r.read p.1 p.2))
```

**def** `IALD.FitaComCusto.edgeCNF`

```lean
def edgeCNF {k : Nat} (r : Mask) : CNF (k+2) :=
  (look r).map (fun p => ban p.1 p.2)
```

**theorem** `IALD.FitaComCusto.edge_spec` (proof elided · prova elidida)

```lean
theorem edge_spec {k : Nat} (r : Mask) (x : Fin (k+2) → Bool) :
    passes (edgeCNF r) x = r.read (x 0) (x 1) := …
```

**def** `IALD.FitaComCusto.liftLit`

```lean
def liftLit {n : Nat} (l : Literal n) : Literal (n+1) := ⟨l.var.succ,l.pos⟩
```

**def** `IALD.FitaComCusto.liftCNF`

```lean
def liftCNF {n : Nat} (f : CNF n) : CNF (n+1) :=
  f.map (fun c => c.map liftLit)
```

**theorem** `IALD.FitaComCusto.lift_spec` (proof elided · prova elidida)

```lean
@[simp] theorem lift_spec {n : Nat} (f : CNF n) (x : Fin (n+1) → Bool) :
    passes (liftCNF f) x = passes f (fun i => x i.succ) := …
```

**def** `IALD.FitaComCusto.chain`

```lean
def chain : (es : List Mask) → CNF (es.length+1)
  | [] => []
  | e :: es => edgeCNF e ++ liftCNF (chain es)
```

**def** `IALD.FitaComCusto.someTrue`

```lean
def someTrue {n : Nat} : Clausula n := (List.finRange n).map (fun i => ⟨i,true⟩)
```

**theorem** `IALD.FitaComCusto.global_spec` (proof elided · prova elidida)

```lean
theorem global_spec {n : Nat} (x : Fin n → Bool) :
    satisfeita someTrue x = true ↔ ∃ i, x i = true := …
```

**def** `IALD.FitaComCusto.formula`

```lean
def formula (es : List Mask) : CNF (es.length+1) :=
  [someTrue] ++ chain es ++ [someTrue]
```

**theorem** `IALD.FitaComCusto.full_frontier` (proof elided · prova elidida)

> Com as duas cláusulas globais, até a primeira fronteira contém toda variável.

```lean
theorem full_frontier (es : List Mask) :
    TGLExt.OResumoEPsiBit.fronteira (formula es) 1 = Finset.univ := …
```

**def** `IALD.FitaComCusto.Good`

> Invariante de sufixo: a é o valor da primeira variável, seen registra
>     se o prefixo anterior já continha um valor verdadeiro.

```lean
def Good (es : List Mask) (a seen : Bool) : Prop :=
  ∃ x : Fin (es.length+1) → Bool, x 0 = a ∧ passes (chain es) x = true ∧
    (seen = true ∨ ∃ i, x i = true)
```

**theorem** `IALD.FitaComCusto.good_nil` (proof elided · prova elidida)

```lean
theorem good_nil (a seen : Bool) : Good [] a seen ↔ seen = true ∨ a = true := …
```

**theorem** `IALD.FitaComCusto.passes_cons_chain` (proof elided · prova elidida)

```lean
theorem passes_cons_chain (e : Mask) (es : List Mask)
    (x : Fin ((e :: es).length+1) → Bool) :
    passes (chain (e::es)) x =
      (e.read (x 0) (x 1) && passes (chain es) (fun i => x i.succ)) := …
```

**theorem** `IALD.FitaComCusto.good_cons` (proof elided · prova elidida)

```lean
theorem good_cons (e : Mask) (es : List Mask) (a seen : Bool) :
    Good (e::es) a seen ↔ ∃ b, e.read a b = true ∧ Good es b (seen || a) := …
```

**def** `IALD.FitaComCusto.base`

```lean
def base : Mask := Mask.tab (fun a seen => seen || a)
```

**def** `IALD.FitaComCusto.advance`

```lean
def advance (r s : Mask) : Mask := Mask.tab (fun a seen =>
  (r.read a false && s.read false (seen || a)) ||
  (r.read a true && s.read true (seen || a)))
```

**def** `IALD.FitaComCusto.summary`

```lean
def summary (es : List Mask) := es.foldr advance base
```

**theorem** `IALD.FitaComCusto.summary_spec` (proof elided · prova elidida)

```lean
theorem summary_spec (es : List Mask) (a seen : Bool) :
    (summary es).read a seen = true ↔ Good es a seen := …
```

**def** `IALD.FitaComCusto.finish`

```lean
def finish (s : Mask) := s.read false false || s.read true false
```

**theorem** `IALD.FitaComCusto.finish_spec` (proof elided · prova elidida)

```lean
theorem finish_spec (es : List Mask) : finish (summary es) = true ↔ SAT (formula es) := …
```

**inductive** `IALD.FitaComCusto.Machine`

> Semântica de pequenos passos de uma máquina de leitura unidirecional:
>     a cabeça avança uma célula por passo e pára ao ler o branco. A metade
>     já atravessada pode ser omitida porque a cabeça nunca retorna.

```lean
inductive Machine where
  | scanning (state : Mask) (unread : List Mask)
  | halted (answer : Bool)
```

**def** `IALD.FitaComCusto.step`

```lean
def step : Machine → Machine
  | .scanning s (e :: es) => .scanning (advance e s) es
  | .scanning s [] => .halted (finish s)
  | .halted ans => .halted ans
```

**theorem** `IALD.FitaComCusto.exact_steps` (proof elided · prova elidida)

```lean
theorem exact_steps (cells : List Mask) (s : Mask) :
    step^[cells.length+1] (.scanning s cells) =
      .halted (finish (cells.foldl (fun q e => advance e q) s)) := …
```

**theorem** `IALD.FitaComCusto.tape_reads_word` (proof elided · prova elidida)

> A fita tem uma máscara por aresta (da direita para a esquerda), seguida
>     de branco. Uma consulta à tabela finita de transição é um passo da cabeça.
>     Leitura final com t acima do limiar pago da Palavra de `OPsibitEACompressao`.

```lean
theorem tape_reads_word (es : List Mask) (t : ℝ)
    (ht : ((es.length+1 : Nat) : ℝ) * Real.log 2 < t) :
    ∃ ans, step^[es.length+1] (.scanning base es.reverse) = .halted ans ∧
      (ans = true ↔ TGLExt.OPsibitEACompressao.palavra (custoCNF (formula es)) t) := …
```

**inductive** `IALD.FitaComCusto.Mark`

> Sintaxe de entrada por cláusula local. O símbolo ban a b é a cláusula
>     binária (Xᵢ ≠ a ∨ Xᵢ₊₁ ≠ b), com índices relativos à aresta atual.
>     Uma sequência de positive representa, em ordem, os literais da cláusula
>     global. As garantias são sobre fitas bem formadas emitidas por rawTape.

```lean
inductive Mark where
  | ban (a b : Bool)
  | closeEdge
  | positive
  | closeGlobal
```

**def** `IALD.FitaComCusto.allAllowed`

```lean
def allAllowed : Mask := ⟨true,true,true,true⟩
```

**def** `IALD.FitaComCusto.forbid`

```lean
def forbid (a b : Bool) (m : Mask) := Mask.tab (fun x y =>
  m.read x y && !((a == x) && (b == y)))
```

**def** `IALD.FitaComCusto.erasePair`

```lean
def erasePair (m : Mask) (p : Bool × Bool) := forbid p.1 p.2 m
```

**def** `IALD.FitaComCusto.edgeMask`

```lean
def edgeMask (ps : List (Bool × Bool)) := ps.foldl erasePair allAllowed
```

**theorem** `IALD.FitaComCusto.erasePair_spec` (proof elided · prova elidida)

```lean
theorem erasePair_spec (ps : List (Bool × Bool)) (m : Mask) (x y : Bool) :
    (ps.foldl erasePair m).read x y = true ↔
    m.read x y = true ∧ (x,y) ∉ ps := …
```

**structure** `IALD.FitaComCusto.Registers`

```lean
structure Registers where
  feasible : Mask
  allowed : Mask
```

**def** `IALD.FitaComCusto.readMark`

```lean
def readMark (st : Registers) : Mark → Registers
  | .ban a b => ⟨st.feasible, forbid a b st.allowed⟩
  | .closeEdge => ⟨advance st.allowed st.feasible, allAllowed⟩
  | .positive | .closeGlobal => st
```

**def** `IALD.FitaComCusto.block`

```lean
def block (ps : List (Bool × Bool)) : List Mark :=
  ps.map (fun p => Mark.ban p.1 p.2) ++ [.closeEdge]
```

**theorem** `IALD.FitaComCusto.read_block` (proof elided · prova elidida)

```lean
theorem read_block (ps : List (Bool × Bool)) (s : Mask) :
    (block ps).foldl readMark ⟨s,allAllowed⟩ = ⟨advance (edgeMask ps) s,allAllowed⟩ := …
```

**def** `IALD.FitaComCusto.chunk`

```lean
def chunk (n : Nat) := List.replicate n Mark.positive ++ [.closeGlobal]
```

**theorem** `IALD.FitaComCusto.read_chunk` (proof elided · prova elidida)

```lean
theorem read_chunk (n : Nat) (z : Registers) : (chunk n).foldl readMark z = z := …
```

**def** `IALD.FitaComCusto.rawTape`

```lean
def rawTape (edges : List (List (Bool × Bool))) : List Mark :=
  chunk (edges.length+1) ++ edges.reverse.flatMap block ++ chunk (edges.length+1)
```

**theorem** `IALD.FitaComCusto.scan_raw` (proof elided · prova elidida)

```lean
theorem scan_raw (edges : List (List (Bool × Bool))) :
    (rawTape edges).foldl readMark ⟨base,allAllowed⟩ =
      ⟨summary (edges.map edgeMask),allAllowed⟩ := …
```

**inductive** `IALD.FitaComCusto.RawMachine`

```lean
inductive RawMachine where
  | scanning (state : Registers) (unread : List Mark)
  | halted (answer : Bool)
```

**def** `IALD.FitaComCusto.rawStep`

```lean
def rawStep : RawMachine → RawMachine
  | .scanning s (c :: cs) => .scanning (readMark s c) cs
  | .scanning s [] => .halted (finish s.feasible)
  | .halted b => .halted b
```

**theorem** `IALD.FitaComCusto.raw_steps` (proof elided · prova elidida)

```lean
theorem raw_steps (cs : List Mark) (s : Registers) :
    rawStep^[cs.length+1] (.scanning s cs) =
       .halted (finish (cs.foldl readMark s).feasible) := …
```

**theorem** `IALD.FitaComCusto.clause_tape_reads_word` (proof elided · prova elidida)

> Custo na fita escrita em cláusulas, sem fornecer a tabela de cada aresta.
>     O comprimento é contado em símbolos de um alfabeto finito fixo.

```lean
theorem clause_tape_reads_word (edges : List (List (Bool × Bool))) (t : ℝ)
    (ht : ((edges.length+1 : Nat) : ℝ) * Real.log 2 < t) :
    ∃ ans, rawStep^[(rawTape edges).length+1] (.scanning ⟨base,allAllowed⟩ (rawTape edges)) =
      .halted ans ∧ (ans = true ↔
        TGLExt.OPsibitEACompressao.palavra (custoCNF (formula (edges.map edgeMask))) t) := …
```

**theorem** `IALD.FitaComCusto.boundary_cell_count` (proof elided · prova elidida)

```lean
theorem boundary_cell_count (es : List Mask) :
    Fintype.card (↥(TGLExt.OResumoEPsiBit.fronteira (formula es) 1) → Bool) =
      2 ^ (es.length+1) := …
```

**theorem** `IALD.FitaComCusto.feasible_pair_on_orbit` (proof elided · prova elidida)

> Para cada valor do indicador histórico a tabela possui exatamente o par
>     de sinais realizável pelos dois canais do PsiBit. O leitor discreto da
>     fita acima não exige construir ou aproximar um ângulo real.

```lean
theorem feasible_pair_on_orbit (es : List Mask) (seen : Bool) :
    ∃ θ : ℝ,
      ((TGLExt.Psibit.codeAmp θ).word = 1 ↔ Good es false seen) ∧
      ((TGLExt.Psibit.codeAmp θ).verb = 1 ↔ Good es true seen) := …
```

**theorem** `IALD.FitaComCusto.raw_prefix` (proof elided · prova elidida)

```lean
theorem raw_prefix (pre rest : List Mark) (s : Registers) :
    rawStep^[pre.length] (.scanning s (pre ++ rest)) =
      .scanning (pre.foldl readMark s) rest := …
```

**theorem** `IALD.FitaComCusto.mixed_examples` (proof elided · prova elidida)

> Mesmo comprimento, mesma fronteira cheia. Na primeira instância a aresta
>     só admite (0,0) e conflita com a cláusula global. Na segunda só admite
>     (0,1), o que satisfaz a cláusula global.

```lean
theorem mixed_examples :
    ¬ SAT (formula [⟨true,false,false,false⟩]) ∧
      SAT (formula [⟨false,true,false,false⟩]) := …
```

### `TGLExt.FitaCruzada` · v412 · 37 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FitaCruzada.lean)

**abbrev** `IALD.FitaCruzada.Bits`

```lean
abbrev Bits (n : Nat) := Fin n → Bool
```

**def** `IALD.FitaCruzada.positive`

```lean
def positive {n} (r : Bits n) : Clausula n :=
  ((List.finRange n).filter r).map (fun i => ⟨i,true⟩)
```

**def** `IALD.FitaCruzada.formula`

```lean
def formula {n} (blocked : Bits n) (rows : List (Bits n)) : CNF n :=
  ((List.finRange n).filter blocked).map (fun i => [⟨i,false⟩]) ++ rows.map positive
```

**def** `IALD.FitaCruzada.available`

```lean
def available {n} (blocked r : Bits n) : Bool :=
  (List.finRange n).any (fun i => !blocked i && r i)
```

**theorem** `IALD.FitaCruzada.sat_spec` (proof elided · prova elidida)

```lean
theorem sat_spec {n} (blocked : Bits n) (rows : List (Bits n)) :
    rows.all (available blocked) = true ↔ SAT (formula blocked rows) := …
```

**inductive** `IALD.FitaCruzada.Cell`

```lean
inductive Cell where
  | head (blocked : Bool)
  | fresh (occurs : Bool)
  | spent
  | close
```

**inductive** `IALD.FitaCruzada.Mode`

```lean
inductive Mode where | idle | take (blocked : Bool) | used
```

**structure** `IALD.FitaCruzada.Registers`

```lean
structure Registers where
  mode : Mode
  seen : Bool
  hit : Bool
```

**def** `IALD.FitaCruzada.localRead`

```lean
def localRead (s : Registers) : Cell → Registers × Cell
  | .head b => (⟨.take b,s.seen,s.hit⟩,.head b)
  | .close => (⟨.idle,s.seen,s.hit⟩,.close)
  | .spent => (s,.spent)
  | .fresh v => match s.mode with
    | .take b => (⟨.used,true,s.hit || (!b && v)⟩,.spent)
    | _ => (s,.fresh v)
```

**def** `IALD.FitaCruzada.sweep`

```lean
def sweep (s : Registers) : List Cell → Registers × List Cell
  | [] => (s,[])
  | c::cs =>
    let v := localRead s c
    let tail := sweep v.1 cs
    (tail.1,v.2::tail.2)
```

**theorem** `IALD.FitaCruzada.sweep_append` (proof elided · prova elidida)

```lean
theorem sweep_append (a b : List Cell) (s : Registers) :
    sweep s (a ++ b) =
      ((sweep (sweep s a).1 b).1,(sweep s a).2 ++ (sweep (sweep s a).1 b).2) := …
```

**theorem** `IALD.FitaCruzada.sweep_length` (proof elided · prova elidida)

```lean
theorem sweep_length (cs : List Cell) (s : Registers) : (sweep s cs).2.length = cs.length := …
```

**theorem** `IALD.FitaCruzada.spent_run` (proof elided · prova elidida)

```lean
theorem spent_run (k : Nat) (s : Registers) :
    sweep s (List.replicate k .spent) = (s,List.replicate k .spent) := …
```

**theorem** `IALD.FitaCruzada.used_run` (proof elided · prova elidida)

```lean
theorem used_run (xs : List Bool) (v a : Bool) :
    sweep ⟨.used,v,a⟩ (xs.map .fresh) = (⟨.used,v,a⟩,xs.map .fresh) := …
```

**def** `IALD.FitaCruzada.block`

```lean
def block (b : Bool) (k : Nat) (xs : List Bool) : List Cell :=
  .head b :: (List.replicate k .spent ++ (xs.map .fresh ++ [.close]))
```

**theorem** `IALD.FitaCruzada.block_take` (proof elided · prova elidida)

```lean
theorem block_take (b r : Bool) (k : Nat) (xs : List Bool) (s : Registers) :
    sweep s (block b k (r::xs)) =
      (⟨.idle,true,s.hit || (!b && r)⟩,block b (k+1) xs) := …
```

**theorem** `IALD.FitaCruzada.block_empty` (proof elided · prova elidida)

```lean
theorem block_empty (b : Bool) (k : Nat) (s : Registers) :
    sweep s (block b k []) = (⟨.idle,s.seen,s.hit⟩,block b k []) := …
```

**def** `IALD.FitaCruzada.columns`

```lean
def columns {n} (blocked : Bits n) (k : Nat) (rows : List (Bits n))
    (ids : List (Fin n)) : List Cell :=
  ids.flatMap (fun i => block (blocked i) k (rows.map (fun r => r i)))
```

**def** `IALD.FitaCruzada.tape`

```lean
def tape {n} (blocked : Bits n) (k : Nat) (rows : List (Bits n)) : List Cell :=
  block true k (rows.map (fun _ => false)) ++ columns blocked k rows (List.finRange n)
```

**theorem** `IALD.FitaCruzada.cols_cons` (proof elided · prova elidida)

```lean
theorem cols_cons {n} (b : Bits n) (k : Nat) (rs : List (Bits n)) (i : Fin n) (is : List (Fin n)) :
    columns b k rs (i::is) = block (b i) k (rs.map (fun r => r i)) ++ columns b k rs is := …
```

**theorem** `IALD.FitaCruzada.cols_take` (proof elided · prova elidida)

```lean
theorem cols_take {n} (blocked r : Bits n) (k : Nat) (rows : List (Bits n))
    (ids : List (Fin n)) (a : Bool) :
    sweep ⟨.idle,true,a⟩ (columns blocked k (r::rows) ids) =
      (⟨.idle,true,a || ids.any (fun i => !blocked i && r i)⟩,columns blocked (k+1) rows ids) := …
```

**theorem** `IALD.FitaCruzada.cols_empty` (proof elided · prova elidida)

```lean
theorem cols_empty {n} (blocked : Bits n) (k : Nat) (ids : List (Fin n)) (s a : Bool) :
    sweep ⟨.idle,s,a⟩ (columns blocked k [] ids) =
       (⟨.idle,s,a⟩,columns blocked k [] ids) := …
```

**def** `IALD.FitaCruzada.zero`

```lean
def zero : Registers := ⟨.idle,false,false⟩
```

**theorem** `IALD.FitaCruzada.round_take` (proof elided · prova elidida)

```lean
theorem round_take {n} (blocked r : Bits n) (k : Nat) (rows : List (Bits n)) :
    sweep zero (tape blocked k (r::rows)) =
       (⟨.idle,true,available blocked r⟩,tape blocked (k+1) rows) := …
```

**theorem** `IALD.FitaCruzada.round_empty` (proof elided · prova elidida)

```lean
theorem round_empty {n} (blocked : Bits n) (k : Nat) :
    sweep zero (tape blocked k []) = (zero,tape blocked k []) := …
```

**inductive** `IALD.FitaCruzada.Machine`

> A posição da cabeça é o início da lista à direita. A lista esquerda está
>     invertida. Só a célula corrente muda, e cada passo atravessa no máximo uma
>     célula. As duas bordas da fita finita têm delimitadores distinguíveis.

```lean
inductive Machine where
  | read (good : Bool) (reg : Registers) (left right : List Cell)
  | rewind (good : Bool) (left right : List Cell)
  | halt (answer : Bool)
```

**def** `IALD.FitaCruzada.step`

```lean
def step : Machine → Machine
  | .read good reg left (c::cs) =>
    let v := localRead reg c
    .read good v.1 (v.2::left) cs
  | .read good reg left [] =>
    if reg.seen then .rewind (good && reg.hit) left [] else .halt good
  | .rewind good (c::cs) right => .rewind good cs (c::right)
  | .rewind good [] right => .read good zero [] right
  | .halt ans => .halt ans
```

**def** `IALD.FitaCruzada.execute`

```lean
def execute : Nat → Machine → Machine
  | 0,s => s
  | n+1,s => execute n (step s)
```

**theorem** `IALD.FitaCruzada.execute_add` (proof elided · prova elidida)

```lean
theorem execute_add (a b : Nat) (s : Machine) : execute (a+b) s = execute b (execute a s) := …
```

**theorem** `IALD.FitaCruzada.right_steps` (proof elided · prova elidida)

```lean
theorem right_steps (pre rest left : List Cell) (g : Bool) (s : Registers) :
    execute pre.length (.read g s left (pre++rest)) =
      .read g (sweep s pre).1 ((sweep s pre).2.reverse ++ left) rest := …
```

**theorem** `IALD.FitaCruzada.left_steps` (proof elided · prova elidida)

```lean
theorem left_steps (left right : List Cell) (g : Bool) :
    execute left.length (.rewind g left right) = .rewind g [] (left.reverse ++ right) := …
```

**theorem** `IALD.FitaCruzada.full_round` (proof elided · prova elidida)

```lean
theorem full_round {inp out : List Cell} {bit g : Bool}
    (h : sweep zero inp = (⟨.idle,true,bit⟩,out)) :
    execute (2*inp.length+2) (.read g zero [] inp) = .read (g && bit) zero [] out := …
```

**def** `IALD.FitaCruzada.time`

```lean
def time (L m : Nat) := m*(2*L+2)+(L+1)
```

**theorem** `IALD.FitaCruzada.exact_steps` (proof elided · prova elidida)

```lean
theorem exact_steps {n} (blocked : Bits n) (k : Nat) (rows : List (Bits n)) (g : Bool) :
    execute (time (tape blocked k rows).length rows.length) (.read g zero [] (tape blocked k rows)) =
      .halt (g && rows.all (available blocked)) := …
```

**theorem** `IALD.FitaCruzada.row_count_le_length` (proof elided · prova elidida)

```lean
theorem row_count_le_length {n} (b : Bits n) (rs : List (Bits n)) :
    rs.length ≤ (tape b 0 rs).length := …
```

**theorem** `IALD.FitaCruzada.tape_length` (proof elided · prova elidida)

```lean
theorem tape_length {n} (b : Bits n) (k : Nat) (rs : List (Bits n)) :
    (tape b k rs).length = (n+1)*(k+rs.length+2) := …
```

**theorem** `IALD.FitaCruzada.physical_word` (proof elided · prova elidida)

> Limite físico sobre as transições na própria fita com delimitadores.

```lean
theorem physical_word {n} (b : Bits n) (rs : List (Bits n)) (t : ℝ)
    (ht : (n:ℝ)*Real.log 2 < t) :
    ∃ steps ans, steps ≤ 2*((tape b 0 rs).length+1)^2 + ((tape b 0 rs).length+1) ∧
      execute steps (.read true zero [] (tape b 0 rs)) = .halt ans ∧
      (ans = true ↔ TGLExt.OPsibitEACompressao.palavra (custoCNF (formula b rs)) t) := …
```

