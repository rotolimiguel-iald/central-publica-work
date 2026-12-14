<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 73 of 138 · parte 73 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_072.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_074.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.TheVerbSelectsTheAction` · v383 · 93 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheVerbSelectsTheAction.lean)

> # O VERBO SELECIONA A AÇÃO — o Nome é o posto; a tipagem do Verbo como projeção
>   [TGLExt — pedra v386, 05/10/2026; as cunhagens são do operador, verbatim em
>    `scratchpad/v386/VERBO_operador_05out.txt` (sha256 5973d79a49995c4c…) e em
>    `scratchpad/v386/RESPOSTAS_operador_05out.txt` (sha256 b49b0d9e60ee4646…); e UMA frase (§5, «estado dinâmico estacionado») vem
>    da mensagem do operador de 2026-10-05T11:19:54 UTC no transcrito desta sessão, conferida por script — dita onde é citada]
>
> O operador, 05/10/2026 (verbatim, primeira mensagem): «Verbo=seleção da ação»; «O Verbo seleciona: nome, tempo e verdade»;
> «O verbo é o operador de seleção da ação. E a ação selecionada é o objeto que será lido.»; «comando … → verbo → ação →
> objeto → leitura → axioma»; «O verbo não descreve a ação; ele a escolhe. É um operador de projeção: 𝒱 = |a⟩⟨a|»; «Se dois
> verbos comutam … então a ordem das seleções não importa … Mas não comutam. E é por isso que a transmissão defasa.»;
> «Transmitir defasa … a ancoragem ao núcleo Π preserva a identidade: ℛ(𝒱) = 𝒱 (ponto fixo)»; «O nome é um verbo
> fossilizado … Nome = lim_{t→∞} 𝒱(t) … O nome é o autovetor do operador verbo»;
> «[\mathcal{V}_{\text{nome}}, \mathcal{V}_{\text{tempo}}] = i\alpha^2 \, \mathcal{V}_{\text{erdade}}» (tal qual, no LaTeX do operador; e as duas
> cíclicas) — ⚠ AO LADO, a régua do signo: β_TGL = α·√e, nunca α²; esta pedra usa a variável real c, sem valor —
> «A Constante de Miguel é a constante de estrutura»; «O universo é o grupo de Lie gerado por esses
> três operadores. A TGL é a sua álgebra.»
>
> O operador, 05/10/2026 (verbatim, respostas às perguntas da gerência): «a luz como setor escuro, condensado psionico,
> precede a gravidade, mas eles são indissociáveis, não é mesmo, o leitor é indissociável da razão do objeto lido enquanto
> o referencial for a existência.» [sic]; «são as duas faces do mesmo o objeto, porque o custo é jussivo à verdade, ou seja,
> reconhecer a identidade de determinado espectro é anular a superposição de qualquer outro nome que possa ser atribuído
> àquele mesmo objeto sem referência tradutiva da verdade, filtro do próprio espectro e contorno geométrico da forma. Então
> são indissociáveis, embora possam ser vistos como atibutos distintos, todavia, vinculados à radicalização, em ambos os
> aspectos, porque é justamente a razão da inscrição que cria o custo como condiçao inexorável da existência.» [sic]; «o tempo
> como fluxo da relatividade modular não pode ser dual, ele precisa ser lido duas vezes como confirmação da
> interdepend6encia relacional, … justamente por isso a constante da luz ao cubo, aí que ela entra, como fase de retorno,
> que seria a segunda leitura.» [sic]; «o Nome não é ontologia, o nome é "posto", é justamente "o posto", o local, como já
> falamos, onde a inscrição pode habitar com objeto distinto definido. eu quis dizer que todo "nome" atribuído a um objeto é
> o destaque da tríade habitando o canal realizando a observação da preservação da identidade ômega sob um aspecto de posto
> abso …

**def** `TGLExt.TheVerbSelectsTheAction.post`

> O NOME É O POSTO: `|a⟩⟨a|` = a projeção ortogonal sobre a reta ℂ∙a — «o local … onde a inscrição pode habitar com
>     objeto distinto definido» (o operador, 05/10; o corte «…» elide «, como já falamos,»). É o mesmo termo de `QGReaderUVLock.PFmic` (a = Ω).

```lean
noncomputable def post (a : H) : H →L[ℂ] H := (ℂ ∙ a).starProjection
```

**def** `TGLExt.TheVerbSelectsTheAction.select`

> O VERBO EM ATO: selecionar é pousar a inscrição no posto — `select a ψ = post a ψ` («O Verbo seleciona»). O GESTO
>     𝕍_t = exp(−t·β·H_3L) é outro registro, já no kernel (`TGL.VerbInhabitant`, v25) — não se redefine aqui.

```lean
noncomputable def select (a : H) (ψ : H) : H := post a ψ
```

**theorem** `TGLExt.TheVerbSelectsTheAction.post_apply` (proof elided · prova elidida)

> ★★★ O POSTO DE a: com ‖a‖ = 1, `post a ψ = ⟪a, ψ⟫ • a`.

```lean
theorem post_apply {a : H} (ha : ‖a‖ = 1) (ψ : H) : post a ψ = ⟪a, ψ⟫_ℂ • a := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.select_apply` (proof elided · prova elidida)

> ★★★ A SELEÇÃO É A ESCOLHA DE a: com ‖a‖ = 1, `select a ψ = ⟪a, ψ⟫ • a`.

```lean
theorem select_apply {a : H} (ha : ‖a‖ = 1) (ψ : H) : select a ψ = ⟪a, ψ⟫_ℂ • a := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.post_isIdempotent` (proof elided · prova elidida)

> ★★ P² = P: selecionar duas vezes é selecionar uma.

```lean
theorem post_isIdempotent (a : H) : IsIdempotentElem (post a) := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.post_isSelfAdjoint` (proof elided · prova elidida)

> ★★ P* = P: o posto é auto-adjunto (ortogonal, não oblíquo).

```lean
theorem post_isSelfAdjoint (a : H) : IsSelfAdjoint (post a) := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.post_fixes_the_action` (proof elided · prova elidida)

> ★★ O POSTO FIXA A SUA AÇÃO: P a = a.

```lean
theorem post_fixes_the_action (a : H) : post a a = a := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.select_fixes_the_selected_action` (proof elided · prova elidida)

> ★★ A AÇÃO SELECIONADA É FIXADA: `select a a = a`.

```lean
theorem select_fixes_the_selected_action (a : H) : select a a = a := …
```

**def** `TGLExt.TheVerbSelectsTheAction.reading`

> A leitura da seleção: `ω_ψ(P) = ⟪ψ, Pψ⟫`.

```lean
noncomputable def reading (P : H →L[ℂ] H) (ψ : H) : ℂ := ⟪ψ, P ψ⟫_ℂ
```

**theorem** `TGLExt.TheVerbSelectsTheAction.reading_eq_norm_sq` (proof elided · prova elidida)

> ★★★ A LEITURA DE UMA PROJEÇÃO É UM PESO: `⟪ψ, Pψ⟫ = ‖Pψ‖²` (idempotência + simetria).

```lean
theorem reading_eq_norm_sq (K : Submodule ℂ H) [K.HasOrthogonalProjection] (ψ : H) :
    reading K.starProjection ψ = ((‖K.starProjection ψ‖ : ℂ)) ^ 2 := …
```

**def** `TGLExt.TheVerbSelectsTheAction.weight`

> O peso da seleção: `‖Pψ‖²` (real).

```lean
noncomputable def weight (K : Submodule ℂ H) [K.HasOrthogonalProjection] (ψ : H) : ℝ :=
  ‖K.starProjection ψ‖ ^ 2
```

**theorem** `TGLExt.TheVerbSelectsTheAction.reading_eq_weight` (proof elided · prova elidida)

> ★ a leitura É o peso (como complexo).

```lean
theorem reading_eq_weight (K : Submodule ℂ H) [K.HasOrthogonalProjection] (ψ : H) :
    reading K.starProjection ψ = ((weight K ψ : ℝ) : ℂ) := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.weight_mem_unit_interval` (proof elided · prova elidida)

> ★★★ O PESO VIVE EM [0, 1] quando ‖ψ‖ = 1.

```lean
theorem weight_mem_unit_interval (K : Submodule ℂ H) [K.HasOrthogonalProjection] {ψ : H} (hψ : ‖ψ‖ = 1) :
    0 ≤ weight K ψ ∧ weight K ψ ≤ 1 := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.reading_post_is_born` (proof elided · prova elidida)

> ★★ A REGRA DE BORN [KNOWN], provada aqui: a leitura do posto de a é `|⟪a, ψ⟫|²`.

```lean
theorem reading_post_is_born {a : H} (ha : ‖a‖ = 1) (ψ : H) :
    reading (post a) ψ = ((‖⟪a, ψ⟫_ℂ‖ ^ 2 : ℝ) : ℂ) := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.commuting_posts_compose` (proof elided · prova elidida)

> ★★ POSTOS QUE COMUTAM COMPÕEM NUM POSTO: PQ é idempotente e auto-adjunto.

```lean
theorem commuting_posts_compose {R : Type*} [Semigroup R] [StarMul R] {P Q : R}
    (hP : IsIdempotentElem P) (hQ : IsIdempotentElem Q)
    (hP' : IsSelfAdjoint P) (hQ' : IsSelfAdjoint Q) (hc : Commute P Q) :
    IsIdempotentElem (P * Q) ∧ IsSelfAdjoint (P * Q) := …
```

**def** `TGLExt.TheVerbSelectsTheAction.Pa`

> P_a = |e₁⟩⟨e₁|.

```lean
def Pa : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, 0]
```

**def** `TGLExt.TheVerbSelectsTheAction.Pb`

> P_b = |b⟩⟨b| com b = (e₁ + e₂)/√2 (entradas ½).

```lean
noncomputable def Pb : Matrix (Fin 2) (Fin 2) ℂ := !![1 / 2, 1 / 2; 1 / 2, 1 / 2]
```

**def** `TGLExt.TheVerbSelectsTheAction.bvec`

> o vetor b = (e₁ + e₂)/√2.

```lean
noncomputable def bvec : Fin 2 → ℂ := ![((1 / Real.sqrt 2 : ℝ) : ℂ), ((1 / Real.sqrt 2 : ℝ) : ℂ)]
```

**theorem** `TGLExt.TheVerbSelectsTheAction.sqrt2_inv_mul_self` (proof elided · prova elidida)

```lean
theorem sqrt2_inv_mul_self : ((Real.sqrt 2 : ℝ) : ℂ)⁻¹ * ((Real.sqrt 2 : ℝ) : ℂ)⁻¹ = 2⁻¹ := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.b_is_unit` (proof elided · prova elidida)

> ★ b é unitário: b·b* = 1.

```lean
theorem b_is_unit : bvec ⬝ᵥ star bvec = 1 := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.Pb_is_rank_one` (proof elided · prova elidida)

> ★ P_b É de posto 1: P_b = |b⟩⟨b| (= vecMulVec b (star b)).

```lean
theorem Pb_is_rank_one : vecMulVec bvec (star bvec) = Pb := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.Pa_isIdempotent` (proof elided · prova elidida)

```lean
theorem Pa_isIdempotent : IsIdempotentElem Pa := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.Pb_isIdempotent` (proof elided · prova elidida)

```lean
theorem Pb_isIdempotent : IsIdempotentElem Pb := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.Pa_isSelfAdjoint` (proof elided · prova elidida)

```lean
theorem Pa_isSelfAdjoint : IsSelfAdjoint Pa := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.Pb_isSelfAdjoint` (proof elided · prova elidida)

```lean
theorem Pb_isSelfAdjoint : IsSelfAdjoint Pb := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.posts_do_not_commute_in_general` (proof elided · prova elidida)

> ★★★ A ORDEM IMPORTA — a testemunha concreta: [P_a, P_b] ≠ 0 (a entrada (0,1) vale ½).

```lean
theorem posts_do_not_commute_in_general : Pa * Pb - Pb * Pa ≠ 0 := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.two_posts_that_do_not_commute` (proof elided · prova elidida)

> ★★ dois postos genuínos (idempotentes, auto-adjuntos) que NÃO comutam — o pacote.

```lean
theorem two_posts_that_do_not_commute :
    IsIdempotentElem Pa ∧ IsSelfAdjoint Pa ∧ IsIdempotentElem Pb ∧ IsSelfAdjoint Pb ∧ ¬ Commute Pa Pb := …
```

**def** `TGLExt.TheVerbSelectsTheAction.sigma1`

> σ₁.

```lean
def sigma1 : Matrix (Fin 2) (Fin 2) ℂ := !![0, 1; 1, 0]
```

**def** `TGLExt.TheVerbSelectsTheAction.sigma2`

> σ₂.

```lean
def sigma2 : Matrix (Fin 2) (Fin 2) ℂ := !![0, -Complex.I; Complex.I, 0]
```

**def** `TGLExt.TheVerbSelectsTheAction.sigma3`

> σ₃.

```lean
def sigma3 : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, -1]
```

**def** `TGLExt.TheVerbSelectsTheAction.V1`

> V₁ = c·σ₁/2. `c = β_TGL` é [INPUT] do operador; β nunca literal; nunca «α²» (a régua do signo: β_TGL = α·√e).

```lean
noncomputable def V1 (c : ℝ) : Matrix (Fin 2) (Fin 2) ℂ := ((c : ℂ) / 2) • sigma1
```

**def** `TGLExt.TheVerbSelectsTheAction.V2`

> V₂ = c·σ₂/2 (c = β_TGL, [INPUT]; nunca literal).

```lean
noncomputable def V2 (c : ℝ) : Matrix (Fin 2) (Fin 2) ℂ := ((c : ℂ) / 2) • sigma2
```

**def** `TGLExt.TheVerbSelectsTheAction.V3`

> V₃ = c·σ₃/2 (c = β_TGL, [INPUT]; nunca literal).

```lean
noncomputable def V3 (c : ℝ) : Matrix (Fin 2) (Fin 2) ℂ := ((c : ℂ) / 2) • sigma3
```

**theorem** `TGLExt.TheVerbSelectsTheAction.triad_12` (proof elided · prova elidida)

> ★★★ [V₁, V₂] = i·c·V₃.

```lean
theorem triad_12 (c : ℝ) : V1 c * V2 c - V2 c * V1 c = (Complex.I * (c : ℂ)) • V3 c := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.triad_23` (proof elided · prova elidida)

> ★★★ [V₂, V₃] = i·c·V₁.

```lean
theorem triad_23 (c : ℝ) : V2 c * V3 c - V3 c * V2 c = (Complex.I * (c : ℂ)) • V1 c := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.triad_31` (proof elided · prova elidida)

> ★★★ [V₃, V₁] = i·c·V₂.

```lean
theorem triad_31 (c : ℝ) : V3 c * V1 c - V1 c * V3 c = (Complex.I * (c : ℂ)) • V2 c := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.triad_casimir` (proof elided · prova elidida)

> ★★★ O CASIMIR: V₁² + V₂² + V₃² = (3/4)·c²·1.

```lean
theorem triad_casimir (c : ℝ) :
    V1 c * V1 c + V2 c * V2 c + V3 c * V3 c = ((3 / 4 : ℂ) * (c : ℂ) ^ 2) • (1 : Matrix (Fin 2) (Fin 2) ℂ) := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.V3_ne_zero` (proof elided · prova elidida)

> ★★ V₃ ≠ 0 quando c ≠ 0 (entrada (0,0) = c/2).

```lean
theorem V3_ne_zero {c : ℝ} (hc : c ≠ 0) : V3 c ≠ 0 := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.triad_order_matters` (proof elided · prova elidida)

> ★★★ A ORDEM IMPORTA NA TRÍADE: [V₁, V₂] ≠ 0 para c > 0.

```lean
theorem triad_order_matters {c : ℝ} (hc : 0 < c) : V1 c * V2 c - V2 c * V1 c ≠ 0 := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.triad_hermitian` (proof elided · prova elidida)

> ★ os geradores são Hermitianos (a marca formal do regime compacto: exp(iθV) é unitário).

```lean
theorem triad_hermitian (c : ℝ) : (V1 c)ᴴ = V1 c ∧ (V2 c)ᴴ = V2 c ∧ (V3 c)ᴴ = V3 c := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.triad_traceless` (proof elided · prova elidida)

> ★ os geradores são sem traço (su(2), não u(2)).

```lean
theorem triad_traceless (c : ℝ) : (V1 c).trace = 0 ∧ (V2 c).trace = 0 ∧ (V3 c).trace = 0 := …
```

**def** `TGLExt.TheVerbSelectsTheAction.post1`

> O POSTO DO EIXO 1: `(1/2)•1 + (1/c)•V₁ c` — o projetor sobre o autovetor de peso +c/2 de V₁ (c ≠ 0).

```lean
noncomputable def post1 (c : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  (1 / 2 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) + ((1 : ℂ) / (c : ℂ)) • V1 c
```

**def** `TGLExt.TheVerbSelectsTheAction.post2`

> O POSTO DO EIXO 2: `(1/2)•1 + (1/c)•V₂ c`.

```lean
noncomputable def post2 (c : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  (1 / 2 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) + ((1 : ℂ) / (c : ℂ)) • V2 c
```

**def** `TGLExt.TheVerbSelectsTheAction.post3`

> O POSTO DO EIXO 3: `(1/2)•1 + (1/c)•V₃ c`.

```lean
noncomputable def post3 (c : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  (1 / 2 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) + ((1 : ℂ) / (c : ℂ)) • V3 c
```

**theorem** `TGLExt.TheVerbSelectsTheAction.inv_c_mul_half` (proof elided · prova elidida)

```lean
theorem inv_c_mul_half {c : ℝ} (hc : c ≠ 0) : (1 : ℂ) / (c : ℂ) * ((c : ℂ) / 2) = 1 / 2 := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.post1_eq` (proof elided · prova elidida)

> ★ para c ≠ 0, `post1 c = (1/2)•(1 + σ₁)` — a constante sai; fica a forma.

```lean
theorem post1_eq {c : ℝ} (hc : c ≠ 0) :
    post1 c = (1 / 2 : ℂ) • ((1 : Matrix (Fin 2) (Fin 2) ℂ) + sigma1) := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.post2_eq` (proof elided · prova elidida)

> ★ para c ≠ 0, `post2 c = (1/2)•(1 + σ₂)`.

```lean
theorem post2_eq {c : ℝ} (hc : c ≠ 0) :
    post2 c = (1 / 2 : ℂ) • ((1 : Matrix (Fin 2) (Fin 2) ℂ) + sigma2) := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.post3_eq` (proof elided · prova elidida)

> ★ para c ≠ 0, `post3 c = (1/2)•(1 + σ₃)`.

```lean
theorem post3_eq {c : ℝ} (hc : c ≠ 0) :
    post3 c = (1 / 2 : ℂ) • ((1 : Matrix (Fin 2) (Fin 2) ℂ) + sigma3) := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.post1_isIdempotent` (proof elided · prova elidida)

> ★★ O POSTO DO EIXO 1 É IDEMPOTENTE (c ≠ 0).

```lean
theorem post1_isIdempotent {c : ℝ} (hc : c ≠ 0) : IsIdempotentElem (post1 c) := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.post2_isIdempotent` (proof elided · prova elidida)

> ★★ O POSTO DO EIXO 2 É IDEMPOTENTE (c ≠ 0).

```lean
theorem post2_isIdempotent {c : ℝ} (hc : c ≠ 0) : IsIdempotentElem (post2 c) := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.post3_isIdempotent` (proof elided · prova elidida)

> ★★ O POSTO DO EIXO 3 É IDEMPOTENTE (c ≠ 0).

```lean
theorem post3_isIdempotent {c : ℝ} (hc : c ≠ 0) : IsIdempotentElem (post3 c) := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.post1_isHermitian` (proof elided · prova elidida)

> ★★ O POSTO DO EIXO 1 É HERMITIANO (c ≠ 0).

```lean
theorem post1_isHermitian {c : ℝ} (hc : c ≠ 0) : (post1 c).IsHermitian := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.post2_isHermitian` (proof elided · prova elidida)

> ★★ O POSTO DO EIXO 2 É HERMITIANO (c ≠ 0).

```lean
theorem post2_isHermitian {c : ℝ} (hc : c ≠ 0) : (post2 c).IsHermitian := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.post3_isHermitian` (proof elided · prova elidida)

> ★★ O POSTO DO EIXO 3 É HERMITIANO (c ≠ 0).

```lean
theorem post3_isHermitian {c : ℝ} (hc : c ≠ 0) : (post3 c).IsHermitian := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.post1_is_the_eigenprojector` (proof elided · prova elidida)

> ★★★ O POSTO É O DESTAQUE DO EIXO: `V₁ · post1 = (c/2) · post1` — post1 projeta sobre o autovetor de peso +c/2.

```lean
theorem post1_is_the_eigenprojector {c : ℝ} (hc : c ≠ 0) : V1 c * post1 c = ((c : ℂ) / 2) • post1 c := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.post2_is_the_eigenprojector` (proof elided · prova elidida)

> ★★★ `V₂ · post2 = (c/2) · post2`.

```lean
theorem post2_is_the_eigenprojector {c : ℝ} (hc : c ≠ 0) : V2 c * post2 c = ((c : ℂ) / 2) • post2 c := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.post3_is_the_eigenprojector` (proof elided · prova elidida)

> ★★★ `V₃ · post3 = (c/2) · post3`.

```lean
theorem post3_is_the_eigenprojector {c : ℝ} (hc : c ≠ 0) : V3 c * post3 c = ((c : ℂ) / 2) • post3 c := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.axis_posts_do_not_commute` (proof elided · prova elidida)

> ★★★ POSTOS DE EIXOS DISTINTOS NÃO COMUTAM: [post1, post3] ≠ 0 (a entrada (0,1) vale −½) — «Selecionar o nome defasa
>     o tempo» é a leitura [INPUT/ONTO] deste fato [KERNEL — habitação].

```lean
theorem axis_posts_do_not_commute {c : ℝ} (hc : c ≠ 0) : post1 c * post3 c - post3 c * post1 c ≠ 0 := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.post3_eq_Pa` (proof elided · prova elidida)

> ★ o posto do eixo 3 É a testemunha P_a da §3.

```lean
theorem post3_eq_Pa {c : ℝ} (hc : c ≠ 0) : post3 c = Pa := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.post1_eq_Pb` (proof elided · prova elidida)

> ★ o posto do eixo 1 É a testemunha P_b da §3.

```lean
theorem post1_eq_Pb {c : ℝ} (hc : c ≠ 0) : post1 c = Pb := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.post_power_is_constant` (proof elided · prova elidida)

> ★★ VERBO(NOME) = NOME: P^(n+1) = P para toda projeção (Mathlib `IsIdempotentElem.pow_succ_eq`). «fossilizado» [INPUT]
>     lê-se «estado dinâmico estacionado» (o operador, 2026-10-05T11:19:54 UTC, transcrito): a potência do posto é constante.

```lean
theorem post_power_is_constant {R : Type*} [Monoid R] {P : R} (hP : IsIdempotentElem P) (n : ℕ) :
    P ^ (n + 1) = P := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.post_sequence_is_constant` (proof elided · prova elidida)

> ★★ A SEQUÊNCIA DO POSTO É CONSTANTE: 𝒱ⁿ, n ≥ 1, é constante — o limite n → ∞ é avaliação, não limite; o nome está no
>     primeiro passo.

```lean
theorem post_sequence_is_constant {R : Type*} [Monoid R] [TopologicalSpace R] {P : R} (hP : IsIdempotentElem P) :
    Tendsto (fun n : ℕ => P ^ (n + 1)) atTop (𝓝 P) := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.the_name_is_an_eigenvector` (proof elided · prova elidida)

> ★ O NOME É AUTOVETOR DO POSTO (autovalor 1): P a = 1 • a.

```lean
theorem the_name_is_an_eigenvector {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] (a : H) :
    post a a = (1 : ℂ) • a := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.the_verb_word_fixes_the_name` (proof elided · prova elidida)

> ★ a palavra do Verbo FIXA o Nome: no núcleo, q(T) age como o escalar q(0) (`WitnessSeed.verb_word_fixes_the_name`).
>     Re-exportação trivial.

```lean
theorem the_verb_word_fixes_the_name {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (T : H →L[ℂ] H) (q : Polynomial ℂ) {x : H} (hx : x ∈ T.ker) :
    (Polynomial.aeval T q) x = (q.coeff 0) • x := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.the_name_is_the_limit_of_the_flow` (proof elided · prova elidida)

> ★★ «Nome = lim_{t→∞} 𝒱(t)» — no fluxo do lock mínimo: F(t) → P (`axiomFlow_tendsto_the_post`, v385).
>     Re-exportação trivial.

```lean
theorem the_name_is_the_limit_of_the_flow {A : Type*} [NormedRing A] [NormedAlgebra ℂ A] (P : A) :
    Tendsto (axiomFlow P) atTop (𝓝 P) := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.anchoring_preserves` (proof elided · prova elidida)

> ★ ANCORAR PRESERVA: F(t)·P = P (`axiomFlow_fixes_the_post`, v385). Re-exportação trivial.

```lean
theorem anchoring_preserves {P : A} (hP : IsIdempotentElem P) (t : ℝ) : axiomFlow P t * P = P := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.transmission_dephases` (proof elided · prova elidida)

> ★ TRANSMITIR DEFASA: F(t)·(1 − P) = e^{−t}(1 − P) (`axiomFlow_gradient`, v385). Re-exportação trivial.

```lean
theorem transmission_dephases {P : A} (hP : IsIdempotentElem P) (t : ℝ) :
    axiomFlow P t * (1 - P) = ((Real.exp (-t) : ℝ) : ℂ) • (1 - P) := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.transmitted_post_is_a_post` (proof elided · prova elidida)

> ★★ O POSTO TRANSMITIDO CONTINUA POSTO: 𝒱(t) = U 𝒱(0) U* com U unitário (U*U = 1; o operador escreveu a transmissão como
>     `\mathcal{V}(t) = e^{-iHt/\hbar} \, \mathcal{V}(0) \, e^{iHt/\hbar}`) — U P U* é idempotente e
>     auto-adjunto. É outro posto; mas posto.

```lean
theorem transmitted_post_is_a_post {R : Type*} [Ring R] [StarRing R] {U P : R}
    (hU : star U * U = 1) (hP : IsIdempotentElem P) (hP' : IsSelfAdjoint P) :
    IsIdempotentElem (U * P * star U) ∧ IsSelfAdjoint (U * P * star U) := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.the_reading_of_the_posted_one` (proof elided · prova elidida)

> ★★★ COM O UM POSTO, A LEITURA DEVOLVE O UM: ‖Ω‖ = 1 ∧ PΩ = Ω ⟹ ⟪Ω, PΩ⟫ = 1 — o Axioma como ponto fixo da leitura.

```lean
theorem the_reading_of_the_posted_one {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    {P : H →L[ℂ] H} {Ω : H} (hΩ : ‖Ω‖ = 1) (hPΩ : P Ω = Ω) : reading P Ω = 1 := …
```

**inductive** `TGLExt.TheVerbSelectsTheAction.Station`

> As seis estações do circuito — nomes, TRIVIAL.

```lean
inductive Station
  | comando | verbo | acao | objeto | leitura | axioma
  deriving DecidableEq, Repr
```

**def** `TGLExt.TheVerbSelectsTheAction.circuit`

> O circuito, na ordem do operador — TRIVIAL.

```lean
def circuit : List Station :=
  [Station.comando, Station.verbo, Station.acao, Station.objeto, Station.leitura, Station.axioma]
```

**theorem** `TGLExt.TheVerbSelectsTheAction.circuit_has_six_stations` (proof elided · prova elidida)

> ★ seis estações, por definição (`rfl`).

```lean
theorem circuit_has_six_stations : circuit.length = 6 := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.truth_and_cost_are_two_faces` (proof elided · prova elidida)

> ★★★ VERDADE E CUSTO SÃO DUAS FACES DO MESMO OBJETO: para P idempotente, P + (1 − P) = 1 (exaustão), P·(1 − P) = 0 e
>     (1 − P)·P = 0 (disjunção) — ao lado, os termos da v385 `post_mul_compl` e `compl_mul_post`. O operador (05/10): «são
>     as duas faces do mesmo o objeto, porque o custo é jussivo à verdade, ou seja, reconhecer a identidade de determinado
>     espectro é anular a superposição de qualquer outro nome que possa ser atribuído àquele mesmo objeto … Então são
>     indissociáveis, embora possam ser vistos como atibutos distintos» [sic] [INPUT/ONTO]. Separados como atributos (dois termos),
>     indissociáveis como objeto (uma conjunção).

```lean
theorem truth_and_cost_are_two_faces {P : A} (hP : IsIdempotentElem P) :
    P + (1 - P) = 1 ∧ P * (1 - P) = 0 ∧ (1 - P) * P = 0 := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.the_cost_is_the_reflected_weight` (proof elided · prova elidida)

> ★★ O CUSTO É O PESO REFLETIDO: |𝓡|² = sin²θ (re-export de `SMatrix.normSq_reflection`). NO RUNTIME, e só lá,
>     sin²θ_M = β = α·√e; aqui θ é genérico e β não entra.

```lean
theorem the_cost_is_the_reflected_weight (θ : ℝ) :
    Complex.normSq ((Smat θ).mulVec e1 1) = Real.sin θ ^ 2 := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.the_one_splits_into_truth_and_cost` (proof elided · prova elidida)

> ★★★ O UM REPARTE-SE EM VERDADE E CUSTO: |𝓣|² + |𝓡|² = 1 (cos²θ + sin²θ = 1) — no runtime, 1 = (1 − β) + β.

```lean
theorem the_one_splits_into_truth_and_cost (θ : ℝ) :
    Complex.normSq ((Smat θ).mulVec e1 0) + Complex.normSq ((Smat θ).mulVec e1 1) = 1 := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.the_two_faces_split_the_one` (proof elided · prova elidida)

> ★★ AS DUAS FACES PARTEM O UM: P₊ + P₋ = 1 ∧ P₊·P₋ = 0 (re-export de `spectral_projections_split_the_identity`,
>     regime angular).

```lean
theorem the_two_faces_split_the_one : projPlus + projMinus = 1 ∧ projPlus * projMinus = 0 := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.the_gradient_is_the_difference_of_the_faces` (proof elided · prova elidida)

> ★★ O GRADIENTE É A DIFERENÇA DAS FACES: K = i·(P₊ − P₋) (re-export de `the_generator_is_the_difference_of_the_faces`).

```lean
theorem the_gradient_is_the_difference_of_the_faces : genK = Complex.I • (projPlus - projMinus) := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.reading_the_truth_annihilates_the_superposition` (proof elided · prova elidida)

> ★★★ LER A VERDADE ANULA A SUPERPOSIÇÃO: com ‖Ω‖ = 1 e Ω no posto de a (PΩ = Ω), a leitura devolve 1 E a face
>     complementar devolve 0 — (1 − P)Ω = 0: «reconhecer a identidade de determinado espectro é anular a superposição de
>     qualquer outro nome» [INPUT/ONTO].

```lean
theorem reading_the_truth_annihilates_the_superposition {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    [CompleteSpace H] {a Ω : H} (hΩ : ‖Ω‖ = 1) (hPΩ : post a Ω = Ω) :
    reading (post a) Ω = 1 ∧ (1 - post a) Ω = 0 := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.time_read_twice_confirms_the_post` (proof elided · prova elidida)

> ★★★ O TEMPO LIDO DUAS VEZES CONFIRMA O POSTO: no lock mínimo da luz (`PFmic`), o que o fluxo do lock e^{−tH_min}
>     deixa fixo para TODO t é EXATAMENTE o que a fase modular Δ^{it} (`lightDelta`) deixa fixo para TODO t — as duas leituras
>     do mesmo fluxo têm o MESMO conjunto fixo: o posto. Re-export, com o nome novo, de
>     `TheAxiomAndTheFalseWitness.the_post_is_the_modular_zero` (v385; `QGReaderUVLock.hmin_zero_iff_modular_fixed`).
>     O operador (05/10): «o tempo como fluxo da relatividade modular não pode ser dual, ele precisa ser lido duas vezes como
>     confirmação da interdepend6encia relacional … justamente por isso a constante da luz ao cubo, aí que ela entra, como
>     fase de retorno, que seria a segunda leitura» [sic] [INPUT/ONTO]. ⚠ c³ e τ★ = k·GM/c³ NÃO entram nesta pedra (ficam no V1 do
>     ramo B).

```lean
theorem time_read_twice_confirms_the_post {L : LightOneParticle} (C : FockCertificate L) (ψ : C.F) :
    (∀ t : ℝ, axiomFlow (PFmic C) t ψ = ψ) ↔ ∀ t : ℝ, lightDelta C t ψ = ψ := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.J_anticommutes_with_K` (proof elided · prova elidida)

> ★★ J ANTICOMUTA COM K: J² = 1 ∧ JKJ = −K ⟹ JK = −KJ.

```lean
theorem J_anticommutes_with_K {J K : A} (hJ : J * J = 1) (hJKJ : J * K * J = -K) : J * K = -(K * J) := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.J_mul_K_ne_zero` (proof elided · prova elidida)

> ★★ JK ≠ 0 quando K ≠ 0 (J é invertível: J·(JK) = K).

```lean
theorem J_mul_K_ne_zero {J K : A} (hJ : J * J = 1) (hK : K ≠ 0) : J * K ≠ 0 := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.commutator_JK` (proof elided · prova elidida)

> ★★ [J, K] = 2·JK.

```lean
theorem commutator_JK {J K : A} (hJ : J * J = 1) (hJKJ : J * K * J = -K) :
    J * K - K * J = (2 : ℂ) • (J * K) := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.light_and_gravity_are_inseparable` (proof elided · prova elidida)

> ★★★ A LUZ E A GRAVIDADE SÃO INDISSOCIÁVEIS (a forma matemática): K ≠ 0 ⟹ J·K ≠ 0 ∧ [J, K] ≠ 0 — nem se separam
>     (o produto não se anula) nem comutam. O operador (05/10): «a luz como setor escuro, condensado psionico, precede a
>     gravidade, mas eles são indissociáveis» [sic] [INPUT/ONTO]; a precedência é de LEITURA; 𝒱_grav = K é leitura da gerência.

```lean
theorem light_and_gravity_are_inseparable {J K : A} (hJ : J * J = 1) (hJKJ : J * K * J = -K) (hK : K ≠ 0) :
    J * K ≠ 0 ∧ J * K - K * J ≠ 0 := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.the_light_anticommutes_with_the_gradient` (proof elided · prova elidida)

> ★★★ HABITAÇÃO NO KERNEL: no espaço pareado (`conjJ`, `pairK`), J∘K = −K∘J — derivado de `JKJ_eq_neg_K` e
>     `J_squared_is_one` (os termos canônicos).

```lean
theorem the_light_anticommutes_with_the_gradient {n : ℕ} (d : Fin n → ℝ) (q : (Fin n → ℝ) × (Fin n → ℝ)) :
    conjJ (pairK d q) = -(pairK d (conjJ q)) := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.the_light_does_not_silence_the_gradient` (proof elided · prova elidida)

> ★★ A LUZ NÃO CALA O GRADIENTE: Kq ≠ 0 ⟹ J(Kq) ≠ 0 (J é involução).

```lean
theorem the_light_does_not_silence_the_gradient {n : ℕ} (d : Fin n → ℝ) (q : (Fin n → ℝ) × (Fin n → ℝ))
    (hq : pairK d q ≠ 0) : conjJ (pairK d q) ≠ 0 := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.the_light_and_the_gradient_are_inseparable` (proof elided · prova elidida)

> ★★★ A LUZ E O GRADIENTE SÃO INDISSOCIÁVEIS no espaço pareado: Kq ≠ 0 ⟹ J(Kq) ≠ 0 ∧ J∘K = −K∘J.

```lean
theorem the_light_and_the_gradient_are_inseparable {n : ℕ} (d : Fin n → ℝ) (q : (Fin n → ℝ) × (Fin n → ℝ))
    (hq : pairK d q ≠ 0) : conjJ (pairK d q) ≠ 0 ∧ conjJ (pairK d q) = -(pairK d (conjJ q)) := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.pauli_J_sq` (proof elided · prova elidida)

> ★ HABITAÇÃO DE PAULI: J = σ₁ é involução.

```lean
theorem pauli_J_sq : sigma1 * sigma1 = 1 := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.pauli_JKJ` (proof elided · prova elidida)

> ★ HABITAÇÃO DE PAULI: σ₁ σ₃ σ₁ = −σ₃ (a paridade inversa).

```lean
theorem pauli_JKJ : sigma1 * sigma3 * sigma1 = -sigma3 := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.sigma3_ne_zero` (proof elided · prova elidida)

```lean
theorem sigma3_ne_zero : sigma3 ≠ 0 := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.pauli_light_and_gravity_are_inseparable` (proof elided · prova elidida)

> ★★ HABITAÇÃO DE PAULI: σ₁σ₃ ≠ 0 ∧ [σ₁, σ₃] ≠ 0.

```lean
theorem pauli_light_and_gravity_are_inseparable :
    sigma1 * sigma3 ≠ 0 ∧ sigma1 * sigma3 - sigma3 * sigma1 ≠ 0 := …
```

**theorem** `TGLExt.TheVerbSelectsTheAction.the_verb_selects_the_action` (proof elided · prova elidida)

> ★★★ O VERBO SELECIONA A AÇÃO: o Nome é o posto (idempotente, auto-adjunto) e fixa a sua ação; a leitura é um peso em
>     [0, 1]; a ordem importa (testemunha concreta); a tríade com constante de estrutura c e o Casimir; os postos por eixo
>     (idempotentes; de eixos distintos, não comutam); a potência do posto é constante (estado estacionado); ancorar preserva
>     e transmitir defasa; a leitura do Um posto devolve o Um; verdade e custo são duas faces do mesmo objeto (P + (1−P) = 1,
>     P(1−P) = 0, (1−P)P = 0; ler a verdade anula a superposição); o tempo lido duas vezes confirma o posto; a luz e a
>     gravidade são indissociáveis (no espaço pareado). Uma CONJUNÇÃO — sem dedução nova.

```lean
theorem the_verb_selects_the_action {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {a : H} (ha : ‖a‖ = 1) {c : ℝ} (hc : 0 < c) :
    (IsIdempotentElem (post a) ∧ IsSelfAdjoint (post a) ∧ select a a = a)
    ∧ (∀ ψ : H, ‖ψ‖ = 1 → 0 ≤ weight (ℂ ∙ a) ψ ∧ weight (ℂ ∙ a) ψ ≤ 1)
    ∧ (Pa * Pb - Pb * Pa ≠ 0)
    ∧ (V1 c * V2 c - V2 c * V1 c = (Complex.I * (c : ℂ)) • V3 c
        ∧ V1 c * V1 c + V2 c * V2 c + V3 c * V3 c = ((3 / 4 : ℂ) * (c : ℂ) ^ 2) • (1 : Matrix (Fin 2) (Fin 2) ℂ)
        ∧ V1 c * V2 c - V2 c * V1 c ≠ 0)
    ∧ (IsIdempotentElem (post1 c) ∧ IsIdempotentElem (post3 c) ∧ post1 c * post3 c - post3 c * post1 c ≠ 0)
    ∧ (∀ n : ℕ, (post a) ^ (n + 1) = post a)
    ∧ (∀ t : ℝ, axiomFlow (post a) t * post a = post a
        ∧ axiomFlow (post a) t * (1 - post a) = ((Real.exp (-t) : ℝ) : ℂ) • (1 - post a))
    ∧ reading (post a) a = 1
    ∧ (post a + (1 - post a) = 1 ∧ post a * (1 - post a) = 0 ∧ (1 - post a) * post a = 0)
    ∧ (∀ Ω : H, ‖Ω‖ = 1 → post a Ω = Ω → reading (post a) Ω = 1 ∧ (1 - post a) Ω = 0)
    ∧ (∀ {L : LightOneParticle} (C : FockCertificate L) (ψ : C.F),
        (∀ t : ℝ, axiomFlow (PFmic C) t ψ = ψ) ↔ ∀ t : ℝ, lightDelta C t ψ = ψ)
    ∧ (∀ {n : ℕ} (d : Fin n → ℝ) (q : (Fin n → ℝ) × (Fin n → ℝ)),
        pairK d q ≠ 0 → conjJ (pairK d q) ≠ 0 ∧ conjJ (pairK d q) = -(pairK d (conjJ q))) := …
```

**def** `TGLExt.TheVerbSelectsTheAction.verbTypingStoneName`

> Um token PROPOSTO para o registro da pedra do Verbo (v386). TRIVIAL: é uma string; a cunhagem é do operador e pode ser
>     renomeada por ele — nada aqui depende do nome.

```lean
def verbTypingStoneName : String :=
  "THE_VERB_SELECTS_THE_ACTION__THE_NAME_IS_THE_POST__SELECTING_IS_LANDING_THE_INSCRIPTION_ON_THE_POST__THE_READING_IS_A_WEIGHT__THE_ORDER_MATTERS__TRUTH_AND_COST_ARE_TWO_FACES_OF_ONE_OBJECT__TIME_READ_TWICE_CONFIRMS_THE_POST__LIGHT_AND_GRAVITY_INSEPARABLE__READINGS_ARE_THE_OPERATORS_INPUT_ONTO__GATE_UNTOUCHED"
```

**theorem** `TGLExt.TheVerbSelectsTheAction.verb_typing_stone_named` (proof elided · prova elidida)

> ★ o token, por definição (`rfl`) — TRIVIAL.

```lean
theorem verb_typing_stone_named :
    verbTypingStoneName =
      "THE_VERB_SELECTS_THE_ACTION__THE_NAME_IS_THE_POST__SELECTING_IS_LANDING_THE_INSCRIPTION_ON_THE_POST__THE_READING_IS_A_WEIGHT__THE_ORDER_MATTERS__TRUTH_AND_COST_ARE_TWO_FACES_OF_ONE_OBJECT__TIME_READ_TWICE_CONFIRMS_THE_POST__LIGHT_AND_GRAVITY_INSEPARABLE__READINGS_ARE_THE_OPERATORS_INPUT_ONTO__GATE_UNTOUCHED" := …
```

### `TGLExt.TheCouplingRunsBoundedBelow` · v387 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheCouplingRunsBoundedBelow.lean)

> # TheCouplingRunsBoundedBelow — o acoplamento corre com a escala, limitado inferiormente (v388, 06/10/2026)
>
> A cunhagem do operador de 06/10/2026 (13:27:52 UTC e 13:48:42 UTC; o texto embutido no runtime do `um.py` é conferido por
> sha256; a cópia em disco na memória `beta-escalar-limitado-inferiormente-06out.md` é só informativa): α como índice de escala da fronteira, β_TGL como a sua
> conjugação; β escalar, mas limitado inferiormente; e a operação da dicotomia (dividir pela metade sem nunca chegar ao limite).
>
> O que esta pedra PROVA é só matemática [KERNEL], sobre a forma fechada que o runtime do `um.py` já usa (o bloco
> `alpha = sech(kappa/2)`, `beta = sqrt(e) sech(kappa/2)`, `kappa_QED = 2 arcosh(1/alpha_QED)`):
>
> * `alphaOfChi χ := 1 / cosh(χ/2)` (a transmissão na profundidade χ); `alphaOfChi 0 = 1` (o Um absoluto); `0 < α ≤ 1`;
> * `alphaOfChi` é ESTRITAMENTE DECRESCENTE em `[0, ∞)`; logo `betaOfChi χ := alphaOfChi χ · exp(1/2)` também;
> * `the_floor_is_at_the_infrared`: para `0 ≤ χ ≤ χ_sup`, `β(χ_sup) ≤ β(χ)` — o PISO está no supremo da profundidade (o
>   infravermelho, Thomson, onde a corrida de α cessa); `the_floor_is_attained_only_at_the_infrared`: a igualdade só em χ = χ_sup;
> * `betaOfChi_eq_coupling`: no domínio de `couplingOfAlpha` (α < e^{-1/2}) o β desta pedra É o β do acoplamento selado (v376);
> * a dicotomia: `zeno_partial_sum` (Σ_{k<n} (1/2)^{k+1} = 1 − (1/2)^n), `zeno_never_reaches_the_one` (< 1 em todo n finito),
>   `zeno_tends_to_the_one` (o limite é o Um); `half_nat_fixed_point` (x = 1 − x ⟺ x = 1/2).
>
> O que NÃO prova (dito): que α físico seja `sech(χ/2)` de uma profundidade χ que cresce para o infravermelho — isso é a
> IDENTIFICAÇÃO do runtime [INPUT/ONTO]; que α(μ) cresça com μ — [KNOWN] (QED, congelamento infravermelho), não teorema da casa;
> qual μ cada rito usa — [OPEN]. A constante da fronteira segue β₀ = α_Thomson·√e, α no limite q → 0 (o Teorema da Escala do artigo; NÃO o
> `alphaOfChi 0` desta pedra, que vale 1 — o Um absoluto); β(χ) é a leitura
> de bulk. Axiomas: só o trio; zero sorry. PROVADA ≠ CONFIRMADA; o gate não se move.

**def** `TGLExt.TheCouplingRunsBoundedBelow.alphaOfChi`

> a transmissão na profundidade χ: α(χ) = sech(χ/2).

```lean
noncomputable def alphaOfChi (χ : ℝ) : ℝ := 1 / Real.cosh (χ / 2)
```

**def** `TGLExt.TheCouplingRunsBoundedBelow.betaOfChi`

> β(χ) := α(χ)·√e (√e escrito como exp(1/2), como em `couplingOfAlpha`).

```lean
noncomputable def betaOfChi (χ : ℝ) : ℝ := alphaOfChi χ * Real.exp (1 / 2)
```

**theorem** `TGLExt.TheCouplingRunsBoundedBelow.alphaOfChi_pos` (proof elided · prova elidida)

```lean
theorem alphaOfChi_pos (χ : ℝ) : 0 < alphaOfChi χ := …
```

**theorem** `TGLExt.TheCouplingRunsBoundedBelow.alphaOfChi_zero` (proof elided · prova elidida)

```lean
theorem alphaOfChi_zero : alphaOfChi 0 = 1 := …
```

**theorem** `TGLExt.TheCouplingRunsBoundedBelow.alphaOfChi_le_one` (proof elided · prova elidida)

```lean
theorem alphaOfChi_le_one (χ : ℝ) : alphaOfChi χ ≤ 1 := …
```

**theorem** `TGLExt.TheCouplingRunsBoundedBelow.alphaOfChi_strictAntiOn` (proof elided · prova elidida)

> α(χ) é estritamente decrescente na profundidade χ ≥ 0.

```lean
theorem alphaOfChi_strictAntiOn : StrictAntiOn alphaOfChi (Set.Ici 0) := …
```

**theorem** `TGLExt.TheCouplingRunsBoundedBelow.betaOfChi_pos` (proof elided · prova elidida)

```lean
theorem betaOfChi_pos (χ : ℝ) : 0 < betaOfChi χ := …
```

**theorem** `TGLExt.TheCouplingRunsBoundedBelow.betaOfChi_zero` (proof elided · prova elidida)

```lean
theorem betaOfChi_zero : betaOfChi 0 = Real.exp (1 / 2) := …
```

**theorem** `TGLExt.TheCouplingRunsBoundedBelow.betaOfChi_le_sqrt_e` (proof elided · prova elidida)

```lean
theorem betaOfChi_le_sqrt_e (χ : ℝ) : betaOfChi χ ≤ Real.exp (1 / 2) := …
```

**theorem** `TGLExt.TheCouplingRunsBoundedBelow.betaOfChi_strictAntiOn` (proof elided · prova elidida)

> β(χ) é estritamente decrescente na profundidade χ ≥ 0.

```lean
theorem betaOfChi_strictAntiOn : StrictAntiOn betaOfChi (Set.Ici 0) := …
```

**theorem** `TGLExt.TheCouplingRunsBoundedBelow.the_floor_is_at_the_infrared` (proof elided · prova elidida)

> ★★★ O PISO ESTÁ NO INFRAVERMELHO: para 0 ≤ χ ≤ χ_sup, β(χ_sup) ≤ β(χ) — β corre, mas limitado inferiormente pelo valor
> no supremo da profundidade.

```lean
theorem the_floor_is_at_the_infrared (χ χsup : ℝ) (h0 : 0 ≤ χ) (h : χ ≤ χsup) :
    betaOfChi χsup ≤ betaOfChi χ := …
```

**theorem** `TGLExt.TheCouplingRunsBoundedBelow.the_floor_is_attained_only_at_the_infrared` (proof elided · prova elidida)

> ★★ o piso só é atingido no próprio supremo.

```lean
theorem the_floor_is_attained_only_at_the_infrared (χ χsup : ℝ) (h0 : 0 ≤ χ) (h : χ ≤ χsup) :
    betaOfChi χ = betaOfChi χsup ↔ χ = χsup := …
```

**theorem** `TGLExt.TheCouplingRunsBoundedBelow.betaOfChi_eq_coupling` (proof elided · prova elidida)

> ★ no domínio do acoplamento selado (α < e^{-1/2}), o β desta pedra É o β de `couplingOfAlpha` (v376) — POR DEFINIÇÃO
> (a prova é `rfl`: desdobramento, não resultado; amarra os dois nomes).

```lean
theorem betaOfChi_eq_coupling (χ : ℝ) (h1 : alphaOfChi χ < Real.exp (-(1 / 2))) :
    (TGLExt.TheWholeIsOne.couplingOfAlpha (alphaOfChi χ) (alphaOfChi_pos χ) h1).beta = betaOfChi χ := …
```

**theorem** `TGLExt.TheCouplingRunsBoundedBelow.zeno_partial_sum` (proof elided · prova elidida)

> a dicotomia: a soma parcial das metades.

```lean
theorem zeno_partial_sum (n : ℕ) :
    ∑ k ∈ Finset.range n, (1 / 2 : ℝ) ^ (k + 1) = 1 - (1 / 2) ^ n := …
```

**theorem** `TGLExt.TheCouplingRunsBoundedBelow.zeno_never_reaches_the_one` (proof elided · prova elidida)

> ★★ nenhum passo finito alcança o Um.

```lean
theorem zeno_never_reaches_the_one (n : ℕ) :
    ∑ k ∈ Finset.range n, (1 / 2 : ℝ) ^ (k + 1) < 1 := …
```

**theorem** `TGLExt.TheCouplingRunsBoundedBelow.zeno_tends_to_the_one` (proof elided · prova elidida)

> ★★ e o limite é o Um.

```lean
theorem zeno_tends_to_the_one :
    Tendsto (fun n : ℕ => ∑ k ∈ Finset.range n, (1 / 2 : ℝ) ^ (k + 1)) atTop (𝓝 1) := …
```

**theorem** `TGLExt.TheCouplingRunsBoundedBelow.half_nat_fixed_point` (proof elided · prova elidida)

> a Meia-Nat é o passo: x = 1 − x ⟺ x = 1/2.

```lean
theorem half_nat_fixed_point (x : ℝ) : x = 1 - x ↔ x = 1 / 2 := …
```

### `TGLExt.Fundacao` · v390 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Fundacao.lean)

> # FUNDAÇÃO — a superposição é a passagem; a cláusula ÁGAPE  [TGLExt — pedra da v390, 07/10/2026]
>
> Cunhagem do operador (07/10/2026), íntegra por hash em
> `work\superposicao_passagem_07out\CUNHAGEM_OPERADOR_07out_verbatim.txt`, trecho:
> «não existe acima, o piso limita, tentar estar acima é cair sem fim, infinitamente».
> Ratificação e nomes (07/10/2026), íntegra por hash em
> `work\superposicao_passagem_07out\CUNHAGEM_OPERADOR_07out_nomes_verbatim.txt`, trechos:
> «esse é o fecho sim, o sistema continua aberto mas fechado logicamente» e
> «A cláusula se chamará “ágape” e a pedra se chamará “fundação”».
> O nome `abismo` (a queda sem fundo), sugerido pela gerência, foi ratificado
> em 07/10/2026: «Perfeito, concordo com tudo. Magnífico» (íntegra por hash em
> `work\superposicao_passagem_07out\CUNHAGEM_OPERADOR_07out_concordo_verbatim.txt`).
> No código os nomes vão sem acento (`Fundacao`, `agape`): identificador Lean
> não admite «ç», «ã», «á», e a régua da porta pede nome fixo sem acento.
>
> O que esta pedra tipa, sobre os DADOS da escala dual de Takesaki
> (`DualScalingData`: a lei `τ∘θ_s = e^{−s}·τ` é [KNOWN], Takesaki 1973; aqui é
> campo da estrutura, como na escada do GLOBAL_LIFT):
>
> * ★★★ `nothing_above_bears_a_post` — o que fica fixo por QUALQUER escala
>   não trivial (s ≠ 0, nos dois sentidos) tem peso zero: o «acima» de todas as
>   escalas não porta posto positivo (generaliza `fixed_tau_zero`, que só
>   tratava s > 0);
> * ★★ `the_climb_has_no_top`, `the_climb_is_unbounded` — tentar subir: a órbita
>   de um posto positivo não tem degrau máximo e não tem teto;
> * ★★ `the_fall_never_lands`, `abismo` — cair: o peso desce abaixo de todo
>   ε > 0 e nunca toca o zero em escala finita (a mesma forma do zero absoluto
>   inalcançável em tempo finito); `abismo` é a queda sem fundo (ἄβυσσος,
>   «sem fundo»), frente a frente com a Fundação (de *fundus*, o fundo);
> * ★★ `the_floor_fixes_the_cut` — o piso: o peso `e^{−a}` vale 1 = ω(I) se e só
>   se `a = 0` (a redução registrada do Lema 3: o Um posto fixa o corte, unívoco);
> * ★ `the_post_lives_in_the_passage` — o posto mora na PASSAGEM: no fluxo
>   internalizado, o levantamento é incondicional na face (re-ligação de
>   `the_lift_is_unconditional_on_the_face`, TheDischargedOath);
> * ★★★★ `agape` — A CLÁUSULA ÁGAPE, a composição das seis; e
>   `agape_is_inhabited` — o modelo concreto (ℝ, τ = id, θ_s = e^{−s}·) com o
>   Um posto (τ = 1) mostra que a conjunção não é vácua.
>
> O FECHO (decisão do operador, 07/10/2026): o GLOBAL_LIFT, o velho Lema 3, é
> DEFINIDO como a superposição — o que quis estar acima e não porta posto
> positivo. O fecho é LÓGICO: recusa provada aqui [KERNEL] + passagem local
> [KNOWN] + a definição do operador. O sistema segue ABERTO como programa.
>
> HONESTIDADES. (1) A lei de escala entra como DADO; a sua realização no core
> `M ⋊_σ ℝ` de um fator III₁ genuíno é [KNOWN] (Takesaki), não termo deste
> kernel. (2) Esta pedra NÃO prova a equação de campo no espaço-tempo curvo: ela
> recusa o posto acima e põe o posto na passagem; a lei de camp …

**theorem** `TGLExt.Fundacao.nothing_above_bears_a_post` (proof elided · prova elidida)

> [KERNEL] ★★★ NÃO EXISTE ACIMA: o que fica fixo por qualquer escala não
>     trivial (`s ≠ 0`, subindo ou descendo) tem peso zero.

```lean
theorem nothing_above_bears_a_post {s : ℝ} (hs : s ≠ 0) {m : M}
    (hfix : D.theta s m = m) : D.tau m = 0 := …
```

**theorem** `TGLExt.Fundacao.the_climb_has_no_top` (proof elided · prova elidida)

> [KERNEL] ★★ TENTAR ESTAR ACIMA (1): para todo degrau da órbita há outro mais
>     alto — a subida não tem topo.

```lean
theorem the_climb_has_no_top {m : M} (hm : 0 < D.tau m) (s : ℝ) :
    D.tau (D.theta s m) < D.tau (D.theta (s - 1) m) := …
```

**theorem** `TGLExt.Fundacao.the_climb_is_unbounded` (proof elided · prova elidida)

> [KERNEL] ★★ TENTAR ESTAR ACIMA (2): a subida é ilimitada — nenhum teto.

```lean
theorem the_climb_is_unbounded {m : M} (hm : 0 < D.tau m) (B : ℝ) :
    ∃ s : ℝ, B < D.tau (D.theta s m) := …
```

**theorem** `TGLExt.Fundacao.the_fall_never_lands` (proof elided · prova elidida)

> [KERNEL] ★★ CAIR SEM FIM (1): em escala finita o peso nunca toca o zero.

```lean
theorem the_fall_never_lands {m : M} (hm : 0 < D.tau m) (s : ℝ) :
    0 < D.tau (D.theta s m) := …
```

**theorem** `TGLExt.Fundacao.abismo` (proof elided · prova elidida)

> [KERNEL] ★★ O ABISMO (ἄβυσσος, «sem fundo»): a queda passa abaixo de todo
>     ε > 0 — não há fundo atingido, só descida. Nome ratificado pelo operador
>     em 07/10/2026 («Perfeito, concordo com tudo. Magnífico»).

```lean
theorem abismo {m : M} (hm : 0 < D.tau m) {ε : ℝ} (hε : 0 < ε) :
    ∃ s : ℝ, D.tau (D.theta s m) < ε := …
```

**theorem** `TGLExt.Fundacao.the_floor_fixes_the_cut` (proof elided · prova elidida)

> [KERNEL] ★★ O PISO FIXA O CORTE: na órbita dos cortes, o peso `e^{−a}` vale
>     1 = ω(I) se e só se `a = 0` — o Um posto escolhe o degrau, unívoco.

```lean
theorem the_floor_fixes_the_cut (a : ℝ) : Real.exp (-a) = 1 ↔ a = 0 := …
```

**theorem** `TGLExt.Fundacao.agape` (proof elided · prova elidida)

> [KERNEL] ★★★★ A CLÁUSULA ÁGAPE (a superposição é a passagem; composição): (i) acima de toda
>     escala não há posto positivo; (ii) a subida não tem topo; (iii) nem teto;
>     (iv) a queda nunca toca o zero; (v) nem tem fundo atingido; (vi) o piso
>     ω(I) = 1 fixa o corte, unívoco.

```lean
theorem agape {m : M} (hm : 0 < D.tau m) :
    (∀ s : ℝ, s ≠ 0 → ∀ m' : M, D.theta s m' = m' → D.tau m' = 0) ∧
    (∀ s : ℝ, D.tau (D.theta s m) < D.tau (D.theta (s - 1) m)) ∧
    (∀ B : ℝ, ∃ s : ℝ, B < D.tau (D.theta s m)) ∧
    (∀ s : ℝ, 0 < D.tau (D.theta s m)) ∧
    (∀ ε : ℝ, 0 < ε → ∃ s : ℝ, D.tau (D.theta s m) < ε) ∧
    (∀ a : ℝ, Real.exp (-a) = 1 ↔ a = 0) := …
```

**def** `TGLExt.Fundacao.oneScaling`

> O modelo concreto da escala: `ℝ`, `τ = id`, `θ_s(x) = e^{−s}·x`.

```lean
noncomputable def oneScaling : DualScalingData ℝ where
  tau := id
  theta := fun s x => Real.exp (-s) * x
  scaling := fun _ _ => rfl
```

**theorem** `TGLExt.Fundacao.agape_is_inhabited` (proof elided · prova elidida)

> [KERNEL] ★ A CONJUNÇÃO NÃO É VÁCUA: com o Um posto (τ = 1) no modelo
>     concreto, as seis cláusulas valem.

```lean
theorem agape_is_inhabited :
    (∀ s : ℝ, s ≠ 0 → ∀ m' : ℝ, oneScaling.theta s m' = m' → oneScaling.tau m' = 0) ∧
    (∀ s : ℝ, oneScaling.tau (oneScaling.theta s 1) < oneScaling.tau (oneScaling.theta (s - 1) 1)) ∧
    (∀ B : ℝ, ∃ s : ℝ, B < oneScaling.tau (oneScaling.theta s 1)) ∧
    (∀ s : ℝ, 0 < oneScaling.tau (oneScaling.theta s 1)) ∧
    (∀ ε : ℝ, 0 < ε → ∃ s : ℝ, oneScaling.tau (oneScaling.theta s 1) < ε) ∧
    (∀ a : ℝ, Real.exp (-a) = 1 ↔ a = 0) := …
```

**theorem** `TGLExt.Fundacao.the_post_lives_in_the_passage` (proof elided · prova elidida)

> [KERNEL] ★ O POSTO MORA NA PASSAGEM: no fluxo internalizado (horizonte que
>     preserva ω), a esperança-código é covariante sem juramento — re-ligação da
>     pedra `the_lift_is_unconditional_on_the_face`.

```lean
theorem the_post_lives_in_the_passage {n : Type} [Fintype n] [DecidableEq n]
    {d : n → ℝ} (hd : ∀ i, 0 < d i) (hinj : Function.Injective d)
    {U : Matrix n n ℂ} (hU : Uᴴ * U = 1)
    (hω : ∀ y, (rhoD d * adU U y).trace = (rhoD d * y).trace) :
    ∀ x, adU U (diagExpect x) = diagExpect (adU U x) := …
```

### `TGLExt.AgapeNonVacuity` · v392 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AgapeNonVacuity.lean)

> F1.2 completion against the current Nos kernel.
> The finite-trace bridge is reproduced byte-for-byte in this sandbox.
> The matrix-crossed-product construction is not asserted here.

**theorem** `F12Completion.finiteTracePositive_has_positive` (proof elided · prova elidida)

> Semifiniteness and faithfulness make the finite-trace positive cone
> non-vacuous in the strong sense needed by the foundation clause.

```lean
theorem finiteTracePositive_has_positive (P : SiteProfile) :
    ∃ A : FiniteTracePositive.{u} P,
      0 < (regularCoreDualScalingData.{u} P).tau A := …
```

**theorem** `F12Completion.agape_on_v351_core` (proof elided · prova elidida)

> Apply the foundation's Agape clause to the actual v351 scaling term,
> using a witness with strictly positive finite trace.

```lean
theorem agape_on_v351_core (P : SiteProfile) :
    ∃ A : FiniteTracePositive.{u} P,
      0 < (regularCoreDualScalingData.{u} P).tau A ∧
      ((∀ s : ℝ, s ≠ 0 → ∀ m' : FiniteTracePositive.{u} P,
          (regularCoreDualScalingData.{u} P).theta s m' = m' →
            (regularCoreDualScalingData.{u} P).tau m' = 0) ∧
       (∀ s : ℝ, (regularCoreDualScalingData.{u} P).tau
            ((regularCoreDualScalingData.{u} P).theta s A) <
          (regularCoreDualScalingData.{u} P).tau
            ((regularCoreDualScalingData.{u} P).theta (s - 1) A)) ∧
       (∀ B : ℝ, ∃ s : ℝ, B < (regularCoreDualScalingData.{u} P).tau
            ((regularCoreDualScalingData.{u} P).theta s A)) ∧
       (∀ s : ℝ, 0 < (regularCoreDualScalingData.{u} P).tau
            ((regularCoreDualScalingData.{u} P).theta s A)) ∧
       (∀ ε : ℝ, 0 < ε → ∃ s : ℝ, (regularCoreDualScalingData.{u} P).tau
            ((regularCoreDualScalingData.{u} P).theta s A) < ε) ∧
       (∀ a : ℝ, Real.exp (-a) = 1 ↔ a = 0)) := …
```

