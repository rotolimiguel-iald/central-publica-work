<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 117 of 138 · parte 117 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_116.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_118.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.T1PontesAoKernel` · v412 · 33 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/T1PontesAoKernel.lean)

> # A T1 na face finita: as pontes aos objetos que o kernel já tem
>
> ## O que as pontes ligam
>
> `T1CompostoFinito` define, com nomes próprios, objetos que o kernel selado já tem. As pontes abaixo ligam cada
> definição ao objeto do kernel, na saída (itens 1 e 3) e na entrada (item 2).
>
> ## Nota sobre a palavra estado
>
> O kernel define `rhoD d = diag(d)`, sem normalizar o traço. O que as pontes de entrada usam é a matriz positiva
> diagonal `D` de pesos `e^{√k}`; o logaritmo de `D` é a matriz das frequências. Em dimensão positiva, a densidade do
> estado é `D/Tr(D)`. A normalização subtrai `log Tr(D)` vezes a identidade ao gerador e conserva o fluxo, as médias e
> os fixos (na fórmula do kernel entram só diferenças de logaritmos). Exemplo: em dimensão dois com os dois
> níveis zero, `D = I` tem traço 2; o estado é `I/2`, com logaritmo `−log 2 · I`, e a matriz das frequências é zero.
> Onde as docstrings abaixo dizem estado de pesos, leia-se a matriz `D` desses pesos, antes de normalizar.
>
> ## O que fica provado
>
> 1. **A ligação ao kernel, na saída.** A média gaussiana é o `TGLExt.dephase` do kernel com taxa `(√kᵢ − √kⱼ)²/2` e
>    tempo `v` (`media_e_dephase`); a `esperanca` é a `TGLExt.specExpect` nas frequências (`esperanca_e_specExpect`), nos
>    níveis quando são não negativos (`esperanca_e_specExpect_nivel`) e, no espectro simples, a `TGLExt.diagExpect`
>    (`esperanca_e_diagExpect`). O `dephase` do kernel é genérico na taxa; a taxa que ele nomeia (`modularGap`,
>    `|log dᵢ − log dⱼ|`) não é a da média gaussiana (metade do quadrado dessa diferença): mesma família, mesmo fixo,
>    mesmo limite.
> 2. **A ligação ao kernel, na entrada.** A conjugação pelas fases é o fluxo modular `TGLExt.sigma` do estado diagonal de
>    pesos `e^{√k}` (`conjugacao_e_sigma`), e a própria média é a média gaussiana desse fluxo, entrada por entrada
>    (`media_e_a_media_do_sigma`); o sinal dos pesos é escolha: com `e^{−√k}` o fluxo é o mesmo com o tempo invertido
>    (`sinal_dos_pesos_e_inversao_do_tempo`), e a média e o fixo não mudam; a matriz das frequências é `logRho D`, para a
>    diagonal positiva `D = diag(e^{√k})`, antes de normalizar o traço
>    (`frequencias_e_logRho`); a média gaussiana do fluxo modular do kernel é o dephasing do kernel, para pesos
>    positivos quaisquer (`media_gaussiana_do_sigma_e_dephase`); e ★ ser fixo por UMA média gaussiana de variância não
>    nula é ser fixo por TODO o fluxo modular (`fixo_da_media_sse_fixo_do_fluxo`, sobre a estrela do kernel
>    `sigma_fixed_iff_specExpect`).
> 3. **Repetições, ditas:** `media_compoe_pelo_kernel`, `idempotente_pelo_kernel` e `cai_no_comutante_pelo_kernel` têm o
>    mesmo enunciado de três teoremas de `T1CompostoFinito`, com a prova pelo kernel; `esperanca_um` e
>    `esperanca_e_diagExpect` são instâncias de `specExpect_one` e `specExpect_of_injective`, provadas à mão;
>    `esperanca_positiva_pelo_kernel` é caso de `esperanca_posSemidef`; `fixo_sse_specExpect` é `fixo_sse_esperanca` com
>    o objeto do kernel; `media_zero` é instância …

**theorem** `TGLExt.T1CompostoFinito.polinomio_e_fixo` (proof elided · prova elidida)

> Todo polinômio na matriz das frequências é fixo pela média.

```lean
theorem polinomio_e_fixo (k : n → ℝ) (v : ℝ≥0) (p : Polynomial ℂ) :
    mediaGaussiana k v (aeval (Matrix.diagonal (freq k)) p) = aeval (Matrix.diagonal (freq k)) p := …
```

**theorem** `TGLExt.T1CompostoFinito.fixo_sse_polinomio` (proof elided · prova elidida)

> **O COMPOSTO NUM TERMO SÓ.** Com variância não nula e frequências distintas, fixo = polinômio na matriz das
> frequências.

```lean
theorem fixo_sse_polinomio (k : n → ℝ) {v : ℝ≥0} (hv : v ≠ 0)
    (hinj : Function.Injective (freq k)) (x : Matrix n n ℂ) :
    mediaGaussiana k v x = x ↔ ∃ p : Polynomial ℂ, aeval (Matrix.diagonal (freq k)) p = x := …
```

**theorem** `TGLExt.T1CompostoFinito.comuta_diag_sse` (proof elided · prova elidida)

> Comutar com uma matriz diagonal: as entradas que ligam valores diferentes da diagonal são nulas.

```lean
theorem comuta_diag_sse (d : n → ℂ) (x : Matrix n n ℂ) :
    Commute (Matrix.diagonal d) x ↔ ∀ i j, d i ≠ d j → x i j = 0 := …
```

**theorem** `TGLExt.T1CompostoFinito.comuta_freq_sse_comuta_nivel` (proof elided · prova elidida)

> **A PONTE DAS FREQUÊNCIAS PARA OS NÍVEIS.** Com níveis não negativos, comutar com `diag √k` é comutar com
> `diag k`.

```lean
theorem comuta_freq_sse_comuta_nivel (k : n → ℝ) (hk : ∀ i, 0 ≤ k i) (x : Matrix n n ℂ) :
    Commute (Matrix.diagonal (freq k)) x ↔
      Commute (Matrix.diagonal (fun i => ((k i : ℝ) : ℂ))) x := …
```

**theorem** `TGLExt.T1CompostoFinito.fixo_da_media_sse_comuta_nivel` (proof elided · prova elidida)

> O fixo da média é o comutante do gerador de NÍVEIS (com `k ≥ 0` dito no enunciado).

```lean
theorem fixo_da_media_sse_comuta_nivel (k : n → ℝ) (hk : ∀ i, 0 ≤ k i) {v : ℝ≥0} (hv : v ≠ 0)
    (x : Matrix n n ℂ) :
    mediaGaussiana k v x = x ↔ Commute (Matrix.diagonal (fun i => ((k i : ℝ) : ℂ))) x := …
```

**theorem** `TGLExt.T1CompostoFinito.o_fixo_e_gerado_pelo_nivel_sse` (proof elided · prova elidida)

> Todo fixo é polinômio no gerador de NÍVEIS se e somente se os níveis são distintos.

```lean
theorem o_fixo_e_gerado_pelo_nivel_sse (k : n → ℝ) (hk : ∀ i, 0 ≤ k i) {v : ℝ≥0} (hv : v ≠ 0) :
    (∀ x : Matrix n n ℂ, mediaGaussiana k v x = x →
        ∃ p : Polynomial ℂ, aeval (Matrix.diagonal (fun i => ((k i : ℝ) : ℂ))) p = x) ↔
      Function.Injective k := …
```

**theorem** `TGLExt.T1CompostoFinito.esperanca_um` (proof elided · prova elidida)

> A projeção leva a unidade na unidade.

```lean
theorem esperanca_um (k : n → ℝ) : esperanca k (1 : Matrix n n ℂ) = 1 := …
```

**theorem** `TGLExt.T1CompostoFinito.esperanca_traco` (proof elided · prova elidida)

> A projeção preserva o traço.

```lean
theorem esperanca_traco (k : n → ℝ) (x : Matrix n n ℂ) : (esperanca k x).trace = x.trace := …
```

**theorem** `TGLExt.T1CompostoFinito.esperanca_estrela` (proof elided · prova elidida)

> A projeção comuta com a estrela.

```lean
theorem esperanca_estrela (k : n → ℝ) (x : Matrix n n ℂ) :
    esperanca k x.conjTranspose = (esperanca k x).conjTranspose := …
```

**theorem** `TGLExt.T1CompostoFinito.esperanca_bimodulo` (proof elided · prova elidida)

> A lei de bimódulo sobre o comutante: `E(a x b) = a E(x) b`.

```lean
theorem esperanca_bimodulo (k : n → ℝ) (a b x : Matrix n n ℂ)
    (ha : Commute (Matrix.diagonal (freq k)) a) (hb : Commute (Matrix.diagonal (freq k)) b) :
    esperanca k (a * x * b) = a * esperanca k x * b := …
```

**theorem** `TGLExt.T1CompostoFinito.a_media_tende_matriz` (proof elided · prova elidida)

> O limite da MATRIZ (topologia produto), a partir do termo entrada a entrada.

```lean
theorem a_media_tende_matriz (k : n → ℝ) (x : Matrix n n ℂ) :
    Tendsto (fun t : ℝ => mediaGaussiana k (Real.toNNReal t) x) atTop (𝓝 (esperanca k x)) := …
```

**theorem** `TGLExt.T1CompostoFinito.media_e_dephase` (proof elided · prova elidida)

> A média gaussiana É o semigrupo de dephasing do kernel, com taxa `(√kᵢ − √kⱼ)²/2` e tempo `v`.

```lean
theorem media_e_dephase (k : m → ℝ) (v : ℝ≥0) (x : Matrix m m ℂ) :
    mediaGaussiana k v x =
      TGLExt.dephase (fun i j => (Real.sqrt (k i) - Real.sqrt (k j)) ^ 2 / 2) (v : ℝ) x := …
```

**theorem** `TGLExt.T1CompostoFinito.media_compoe_pelo_kernel` (proof elided · prova elidida)

> `media_compoe` é instância de `TGLExt.dephase_add`.

```lean
theorem media_compoe_pelo_kernel (k : m → ℝ) (v w : ℝ≥0) (x : Matrix m m ℂ) :
    mediaGaussiana k v (mediaGaussiana k w x) = mediaGaussiana k (v + w) x := …
```

**theorem** `TGLExt.T1CompostoFinito.esperanca_e_specExpect` (proof elided · prova elidida)

> A `esperanca` é a seção espectral do kernel nas frequências `√k`.

```lean
theorem esperanca_e_specExpect (k : m → ℝ) (x : Matrix m m ℂ) :
    esperanca k x = TGLExt.specExpect (fun i => Real.sqrt (k i)) x := …
```

**theorem** `TGLExt.T1CompostoFinito.gerador_e_rhoD` (proof elided · prova elidida)

> Mesma matriz, outro papel. Esta igualdade identifica, por definição, `diag(√k)` com `rhoD (√k)`: no kernel `rhoD`
> é só a matriz diagonal dos números dados, e aqui os números são as frequências `√k` (a matriz pode ter traço zero, e é
> a matriz nula quando todo `kᵢ = 0`). O gerador do fluxo é outra coisa: `logRho D`, para a diagonal
> estritamente positiva `D = diag(e^{√k})` (`frequencias_e_logRho`). A igualdade por `rfl` vale para a álgebra
> (comutante, seção). O nome do teorema diz menos que esta docstring: a igualdade é só de matrizes.

```lean
theorem gerador_e_rhoD (k : m → ℝ) :
    Matrix.diagonal (freq k) = TGLExt.rhoD (fun i => Real.sqrt (k i)) := …
```

**theorem** `TGLExt.T1CompostoFinito.idempotente_pelo_kernel` (proof elided · prova elidida)

> `esperanca_idempotente` é instância de `TGLExt.specExpect_idem`.

```lean
theorem idempotente_pelo_kernel (k : m → ℝ) (x : Matrix m m ℂ) :
    esperanca k (esperanca k x) = esperanca k x := …
```

**theorem** `TGLExt.T1CompostoFinito.cai_no_comutante_pelo_kernel` (proof elided · prova elidida)

> `esperanca_cai_no_comutante` é instância de `TGLExt.rhoD_commute_specExpect`.

```lean
theorem cai_no_comutante_pelo_kernel (k : m → ℝ) (x : Matrix m m ℂ) :
    Commute (Matrix.diagonal (freq k)) (esperanca k x) := …
```

**theorem** `TGLExt.T1CompostoFinito.esperanca_e_diagExpect` (proof elided · prova elidida)

> No espectro simples a `esperanca` é a `diagExpect` do kernel.

```lean
theorem esperanca_e_diagExpect (k : m → ℝ) (hinj : Function.Injective (freq k)) (x : Matrix m m ℂ) :
    esperanca k x = TGLExt.diagExpect x := …
```

**theorem** `TGLExt.T1CompostoFinito.media_tende_pelo_kernel` (proof elided · prova elidida)

> No espectro simples o limite sai de `TGLExt.dephase_tendsto_expectation`, já para a matriz inteira.

```lean
theorem media_tende_pelo_kernel (k : m → ℝ) (hinj : Function.Injective (freq k)) (x : Matrix m m ℂ) :
    Tendsto (fun t : ℝ => mediaGaussiana k (Real.toNNReal t) x) atTop (𝓝 (TGLExt.diagExpect x)) := …
```

**theorem** `TGLExt.T1CompostoFinito.fixo_sse_esperanca` (proof elided · prova elidida)

> Ser fixo por UMA média de variância não nula é ser ponto fixo da projeção.

```lean
theorem fixo_sse_esperanca (k : n → ℝ) {v : ℝ≥0} (hv : v ≠ 0) (x : Matrix n n ℂ) :
    mediaGaussiana k v x = x ↔ x = esperanca k x := …
```

**theorem** `TGLExt.T1CompostoFinito.polinomio_nivel_e_fixo` (proof elided · prova elidida)

> Todo polinômio na matriz dos NÍVEIS é fixo (sem hipótese sobre o sinal dos níveis).

```lean
theorem polinomio_nivel_e_fixo (k : n → ℝ) (v : ℝ≥0) (p : Polynomial ℂ) :
    mediaGaussiana k v (aeval (Matrix.diagonal (fun i => ((k i : ℝ) : ℂ))) p) =
      aeval (Matrix.diagonal (fun i => ((k i : ℝ) : ℂ))) p := …
```

**theorem** `TGLExt.T1CompostoFinito.fixo_sse_polinomio_nivel` (proof elided · prova elidida)

> **O COMPOSTO NUM TERMO SÓ, NOS NÍVEIS.** Com níveis não negativos e distintos e variância não nula, ser fixo é ser
> polinômio na matriz dos níveis.

```lean
theorem fixo_sse_polinomio_nivel (k : n → ℝ) (hk : ∀ i, 0 ≤ k i) {v : ℝ≥0} (hv : v ≠ 0)
    (hinj : Function.Injective k) (x : Matrix n n ℂ) :
    mediaGaussiana k v x = x ↔
      ∃ p : Polynomial ℂ, aeval (Matrix.diagonal (fun i => ((k i : ℝ) : ℂ))) p = x := …
```

**theorem** `TGLExt.T1CompostoFinito.fixo_sse_specExpect` (proof elided · prova elidida)

> A mesma, com o objeto do kernel.

```lean
theorem fixo_sse_specExpect (k : m → ℝ) {v : ℝ≥0} (hv : v ≠ 0) (x : Matrix m m ℂ) :
    mediaGaussiana k v x = x ↔ x = TGLExt.specExpect (fun i => Real.sqrt (k i)) x := …
```

**theorem** `TGLExt.T1CompostoFinito.esperanca_e_specExpect_nivel` (proof elided · prova elidida)

> Com níveis não negativos, a `esperanca` é a seção espectral do kernel nos NÍVEIS.

```lean
theorem esperanca_e_specExpect_nivel (k : m → ℝ) (hk : ∀ i, 0 ≤ k i) (x : Matrix m m ℂ) :
    esperanca k x = TGLExt.specExpect k x := …
```

**theorem** `TGLExt.T1CompostoFinito.conjugacao_e_sigma` (proof elided · prova elidida)

> A conjugação pelas fases É o fluxo modular do kernel na matriz positiva diagonal de pesos `e^{√k}` (o estado é ela
> dividida pelo traço; o fluxo é o mesmo: nota do cabeçalho).

```lean
theorem conjugacao_e_sigma (k : m → ℝ) (s : ℝ) (x : Matrix m m ℂ) :
    phaseMatrix k s * x * (phaseMatrix k s).conjTranspose =
      TGLExt.sigma (TGLExt.rhoD (fun i => Real.exp (Real.sqrt (k i)))) s x := …
```

**theorem** `TGLExt.T1CompostoFinito.media_gaussiana_do_sigma_e_dephase` (proof elided · prova elidida)

> **A MÉDIA GAUSSIANA DO FLUXO MODULAR DO KERNEL É O DEPHASING DO KERNEL**, para pesos positivos quaisquer: a taxa é
> metade do quadrado da diferença dos logaritmos.

```lean
theorem media_gaussiana_do_sigma_e_dephase (d : m → ℝ) (hd : ∀ i, 0 < d i) (v : ℝ≥0)
    (x : Matrix m m ℂ) (i j : m) :
    ∫ s : ℝ, TGLExt.sigma (TGLExt.rhoD d) s x i j ∂gaussianReal 0 v =
      TGLExt.dephase (fun i j => (Real.log (d i) - Real.log (d j)) ^ 2 / 2) (v : ℝ) x i j := …
```

**theorem** `TGLExt.T1CompostoFinito.fixo_da_media_sse_fixo_do_fluxo` (proof elided · prova elidida)

> **A T1 FINITA NA LÍNGUA DO KERNEL.** Ser fixo por UMA média gaussiana de variância não nula é ser fixo por TODO o
> fluxo modular do estado diagonal de pesos `e^{√k}`. Usa a estrela do kernel `sigma_fixed_iff_specExpect`.

```lean
theorem fixo_da_media_sse_fixo_do_fluxo (k : m → ℝ) {v : ℝ≥0} (hv : v ≠ 0) (x : Matrix m m ℂ) :
    mediaGaussiana k v x = x ↔
      ∀ t : ℝ, TGLExt.sigma (TGLExt.rhoD (fun i => Real.exp (Real.sqrt (k i)))) t x = x := …
```

**theorem** `TGLExt.T1CompostoFinito.frequencias_e_logRho` (proof elided · prova elidida)

> A matriz das frequências é o `logRho` do kernel aplicado à matriz positiva diagonal de pesos `e^{√k}`, antes de
> normalizar o traço (e não à matriz `rhoD` de pesos `√k`, que é só a mesma matriz com outro papel). O gerador do estado
> normalizado difere deste por um múltiplo da identidade: nota do cabeçalho.

```lean
theorem frequencias_e_logRho (k : m → ℝ) :
    Matrix.diagonal (freq k) =
      TGLExt.logRho (TGLExt.rhoD (fun i => Real.exp (Real.sqrt (k i)))) := …
```

**theorem** `TGLExt.T1CompostoFinito.esperanca_positiva_pelo_kernel` (proof elided · prova elidida)

> No espectro simples a positividade sai do kernel (`diagExpect_posSemidef`). É caso de `esperanca_posSemidef`.

```lean
theorem esperanca_positiva_pelo_kernel (k : m → ℝ) (hinj : Function.Injective (freq k))
    {x : Matrix m m ℂ} (hx : x.PosSemidef) : (esperanca k x).PosSemidef := …
```

**theorem** `TGLExt.T1CompostoFinito.media_e_a_media_do_sigma` (proof elided · prova elidida)

> A própria média é a média gaussiana do fluxo modular do kernel, entrada por entrada: é a ligação de entrada sobre a
> definição `mediaGaussiana`, e não só sobre o integrando.

```lean
theorem media_e_a_media_do_sigma (k : m → ℝ) (v : ℝ≥0) (x : Matrix m m ℂ) (i j : m) :
    mediaGaussiana k v x i j =
      ∫ s : ℝ, TGLExt.sigma (TGLExt.rhoD (fun i => Real.exp (Real.sqrt (k i)))) s x i j ∂gaussianReal 0 v := …
```

**theorem** `TGLExt.T1CompostoFinito.sinal_dos_pesos_e_inversao_do_tempo` (proof elided · prova elidida)

> O sinal dos pesos é a inversão do tempo: o fluxo da matriz de pesos `e^{-√k}` no tempo `t` é o da matriz de pesos
> `e^{√k}` no tempo `-t`. A escolha de `e^{√k}` nas pontes de entrada não muda a média nem o fixo.

```lean
theorem sinal_dos_pesos_e_inversao_do_tempo (k : m → ℝ) (t : ℝ) (x : Matrix m m ℂ) :
    TGLExt.sigma (TGLExt.rhoD (fun i => Real.exp (-Real.sqrt (k i)))) t x =
      TGLExt.sigma (TGLExt.rhoD (fun i => Real.exp (Real.sqrt (k i)))) (-t) x := …
```

**theorem** `TGLExt.T1CompostoFinito.esperanca_posSemidef` (proof elided · prova elidida)

> A projeção é POSITIVA também com frequências repetidas: `E(x) = Σ_λ P_λ x P_λ`, com `P_λ` a projeção diagonal do
> conjunto de nível da frequência `λ`.

```lean
theorem esperanca_posSemidef (k : n → ℝ) {x : Matrix n n ℂ} (hx : x.PosSemidef) :
    (esperanca k x).PosSemidef := …
```

**theorem** `TGLExt.T1CompostoFinito.media_zero` (proof elided · prova elidida)

> A média de variância zero é a identidade (a unidade do semigrupo).

```lean
theorem media_zero (k : n → ℝ) (x : Matrix n n ℂ) : mediaGaussiana k 0 x = x := …
```

### `TGLExt.TamanhoDoEco` · v412 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TamanhoDoEco.lean)

> Equality of named boundary words as a deterministic challenge. The
> choice of names and ordering is common. One side transmits once; the
> receiver has the other word. No backing store or error allowance.

**abbrev** `Codex.NamedWire.Word`

```lean
abbrev Word (w : Nat) := Fin w → Bool
```

**theorem** `Codex.NamedWire.binding_required` (proof elided · prova elidida)

```lean
theorem binding_required {w : Nat} {Tag : Type} (send : Word w → Tag)
    (check : Tag → Word w → Bool)
    (h : ∀ x y, check (send x) y = true ↔ x=y) :
    Function.Injective send := …
```

**theorem** `Codex.NamedWire.bits_required` (proof elided · prova elidida)

```lean
theorem bits_required {w b : Nat} (send : Word w → Word b)
    (check : Word b → Word w → Bool)
    (h : ∀ x y, check (send x) y = true ↔ x=y) : w ≤ b := …
```

**inductive** `Codex.NamedWire.Cell`

```lean
inductive Cell where | zero | one
```

**def** `Codex.NamedWire.cell`

```lean
def cell : Bool → Cell | false => .zero | true => .one
```

**def** `Codex.NamedWire.packet`

> Fixed shared schema. On each wire the first bit records acceptance
> of the local fragment of the challenge clause. Remaining bits are the
> assigned values in the declared variable order.

```lean
def packet (hit : Bool) (body : List Bool) := cell hit :: body.map cell
```

**def** `Codex.NamedWire.compareCells`

```lean
def compareCells : List Cell → List Cell → Bool → Bool × Nat
  | a::as,b::bs,valid =>
    let r := compareCells as bs (valid && a == b)
    (r.1,r.2+2)
  | [],[],valid => (valid,0)
  | _,_,_ => (false,0)
```

**def** `Codex.NamedWire.receive`

```lean
def receive : List Cell → List Cell → Bool × Nat
  | a::as,b::bs =>
    let r := compareCells as bs (a == .one || b == .one)
    (r.1,r.2+2)
  | _,_ => (false,0)
```

**theorem** `Codex.NamedWire.cell_eq` (proof elided · prova elidida)

```lean
private theorem cell_eq (a b : Bool) : (cell a == cell b) = (a == b) := …
```

**theorem** `Codex.NamedWire.compare_result` (proof elided · prova elidida)

```lean
private theorem compare_result (xs ys : List Bool) (v : Bool) :
    (compareCells (xs.map cell) (ys.map cell) v).1 = (v && (xs == ys)) := …
```

**theorem** `Codex.NamedWire.compare_travel` (proof elided · prova elidida)

```lean
private theorem compare_travel (xs ys : List Bool) (v : Bool) :
    (compareCells (xs.map cell) (ys.map cell) v).2 = 2 * min xs.length ys.length := …
```

**theorem** `Codex.NamedWire.charged_comparison` (proof elided · prova elidida)

> Two read-only, unit-move heads, finite local control. No precomputed
> digest, content comparison or integer address is a primitive.

```lean
theorem charged_comparison (xs ys : List Bool) (a b : Bool) :
    receive (packet a xs) (packet b ys) =
      (((a || b) && (xs == ys)), 2*(min xs.length ys.length + 1)) := …
```

**theorem** `Codex.NamedWire.reject_marginals` (proof elided · prova elidida)

```lean
theorem reject_marginals :
    receive (packet true [true,false]) (packet true [false,true]) = (false,6) ∧
    receive (packet false [true,false]) (packet true [true,false]) = (true,6) := …
```

### `TGLExt.TipoIIIControles` · v412 · 29 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TipoIIIControles.lean)

> # O critério do núcleo para a luz na cunha: controles, alcance e o que o nome NÃO diz
> ## A letra que o arquivo tipa
>
> O que se quer conhecer pelo nome é: a luz testemunhada na cunha (porque é o Nome), a construção da Torre (porque é o
> índice), a fronteira do horizonte (porque é a borda) e o vínculo entre elas, que é a relatividade. A luz é o sujeito e os
> outros três são papéis. O arquivo trata do predicado `Vinculo.IsTypeIII1` e do teorema
> `Vinculo.maxwell_right_wedge_type_III1`, dos módulos de que depende. Cinco dos teoremas daqui são reexportações de
> teoremas desses módulos, em sentido amplo: contam também a projeção de um teorema e a reescrita imediata por uma igualdade.
>
> ## O que o predicado diz, e o que o nome dele NÃO diz
>
> `IsTypeIII1 A` exige: (1) o centro de `A` é escalar; (2) há um vetor unitário cíclico e separador; (3) há um fluxo
> unitário que é o do grafo fechado de Tomita desse vetor (campo `PairTomitaAnalyticRealizationMeasured`); (4) o fluxo
> preserva `A`; (5) o núcleo `core B A` (o produto cruzado concreto por esse fluxo, em `L²(ℝ; H)`) tem centro escalar.
>
> Isto é o CRITÉRIO DO NÚCLEO (o fluxo dos pesos é trivial). Que uma álgebra que o cumpre seja de tipo III₁ no sentido
> de Connes (o invariante `S(M)` igual à semirreta) é teorema da literatura [KNOWN: Connes–Takesaki 1977; Takesaki
> 1973], citado e NÃO formalizado aqui nem no kernel. O identificador `IsTypeIII1` diz, portanto, mais do que o termo
> prova; o mesmo risco aparece em `TheMarkIsNotATypeMark` (a marca que não era marca de tipo). Este
> arquivo não renomeia nada.
>
> ## O que este arquivo acrescenta (tudo com termo, sem `sorry`, sem axioma além do trio)
>
> 1. **O relógio e a conjugação não têm escolha, dado o vetor.** Duas realizações para a mesma álgebra e o mesmo
>    vetor têm o mesmo fluxo e a mesma conjugação (`o_fluxo_e_a_conjugacao_de_tomita_sao_unicos`). NÃO é fato novo: é
>    corolário do reconhecimento pelo conteúdo que o kernel já tinha
>    (`ORDEM016.D6.same_horizon_by_content_from_realizations`). O que o predicado deixa livre é só o vetor; com outra testemunha o relógio pode ser outro (a unicidade está provada para o
>    mesmo vetor; a recíproca não).
> 2. **O predicado recusa, por teorema, o que não é do critério:** a álgebra que contém os operadores de posto um em
>    dimensão ≥ 2 (não tem vetor separador); a álgebra com um elemento central não escalar, em particular a abeliana
>    não escalar (falha o centro); a álgebra dos escalares, a única sobre `H = ℂ` (o núcleo não é fator); e todo fluxo
>    que age por escalar no tempo 1, em particular o fluxo parado (o núcleo não é fator). NÃO há recusa por termo para
>    os tipos I_n com n ≥ 2 e I_∞ em forma padrão, II₁, II∞, III₀ e III_λ com λ < 1: essa recusa é da literatura [não
>    aberta no primário].
> 3. **A cunha, peça por peça:** o centro da álgebra da cunha é escalar; o centro do núcleo dela é escalar; o fluxo do
>    critério na cunha é o boost, sem escolha; a unicidade não é vazia (`ha_realizacao_na_cunha`); o boost não age por …

**theorem** `Vinculo.Controles.o_fluxo_e_a_conjugacao_de_tomita_sao_unicos` (proof elided · prova elidida)

> **O relógio e a conjugação não têm escolha, dado o vetor.** Duas realizações para a mesma álgebra e o mesmo
> vetor, com conjugações quaisquer, têm o mesmo fluxo e a mesma conjugação. Corolário do reconhecimento pelo conteúdo
> do kernel (`ORDEM016.D6.same_horizon_by_content_from_realizations`, com o reconhecimento identidade).

```lean
theorem o_fluxo_e_a_conjugacao_de_tomita_sao_unicos {M : StarSubalgebra ℂ (H →L[ℂ] H)} {omega : H}
    {J1 J2 : H ≃ₛₗᵢ[starRingEnd ℂ] H} {f1 f2 : ℝ → H ≃ₗᵢ[ℂ] H}
    (h1 : PairTomitaAnalyticRealizationMeasured M omega J1 f1)
    (h2 : PairTomitaAnalyticRealizationMeasured M omega J2 f2) : f1 = f2 ∧ J1 = J2 := …
```

**theorem** `Vinculo.Controles.o_fluxo_do_criterio_e_unico` (proof elided · prova elidida)

> O mesmo, para duas testemunhas do predicado com o mesmo vetor.

```lean
theorem o_fluxo_do_criterio_e_unico (A : VonNeumannAlgebra H) (Ω : H)
    (J1 J2 : H ≃ₛₗᵢ[starRingEnd ℂ] H) (B1 B2 : UnitaryFlow H)
    (h1 : PairTomitaAnalyticRealizationMeasured A.toStarSubalgebra Ω J1 B1.U)
    (h2 : PairTomitaAnalyticRealizationMeasured A.toStarSubalgebra Ω J2 B2.U) :
    B1.U = B2.U ∧ J1 = J2 := …
```

**theorem** `Vinculo.Controles.quem_contem_os_postos_um_nao_cumpre` (proof elided · prova elidida)

> Uma álgebra que contém os operadores de posto um, em dimensão ≥ 2, não tem vetor separador: não cumpre o
> critério. (Cobre `B(H)` e as matrizes na representação de origem.)

```lean
theorem quem_contem_os_postos_um_nao_cumpre (A : VonNeumannAlgebra H)
    (hrank : ∀ η : H, (innerSL ℂ η).smulRight η ∈ A)
    (hdim : ∀ Ω : H, ∃ η : H, η ≠ 0 ∧ inner ℂ η Ω = (0 : ℂ)) : ¬ IsTypeIII1 A := …
```

**theorem** `Vinculo.Controles.a_abeliana_nao_escalar_nao_cumpre` (proof elided · prova elidida)

> Uma álgebra com um elemento central não escalar (em particular a abeliana não escalar) falha a primeira
> cláusula.

```lean
theorem a_abeliana_nao_escalar_nao_cumpre (A : VonNeumannAlgebra H) (z : H →L[ℂ] H) (hz : z ∈ A)
    (hab : ∀ a ∈ A, a * z = z * a) (hns : ∀ c : ℂ, z ≠ c • (1 : H →L[ℂ] H)) :
    ¬ IsTypeIII1 A := …
```

**theorem** `Vinculo.Controles.o_deslocamento_nao_e_escalar` (proof elided · prova elidida)

> A translação por 1 em `L²(ℝ; H)` não é escalar, se `H` não é nulo.

```lean
theorem o_deslocamento_nao_e_escalar (hH : ∃ v : H, v ≠ 0) :
    ¬ ∃ c : ℂ, (shift (H := H) 1) = c • (1 : RegularHilbert H →L[ℂ] RegularHilbert H) := …
```

**theorem** `Vinculo.Controles.fluxo_escalar_no_tempo_um_o_nucleo_nao_e_fator` (proof elided · prova elidida)

> ★ Se o fluxo age por um escalar no tempo 1, o núcleo NÃO é fator, seja qual for a álgebra.

```lean
theorem fluxo_escalar_no_tempo_um_o_nucleo_nao_e_fator (A : VonNeumannAlgebra H) (B : UnitaryFlow H)
    (hH : ∃ v : H, v ≠ 0) (c : ℂ) (hB : boostCLM B 1 = c • (1 : H →L[ℂ] H)) :
    ¬ HasScalarCenter (core B A) := …
```

**theorem** `Vinculo.Controles.o_fluxo_parado_nao_da_nucleo_fator` (proof elided · prova elidida)

> O fluxo parado não dá núcleo fator.

```lean
theorem o_fluxo_parado_nao_da_nucleo_fator (A : VonNeumannAlgebra H) (B : UnitaryFlow H)
    (hH : ∃ v : H, v ≠ 0) (hB : ∀ t, B.U t = LinearIsometryEquiv.refl ℂ H) :
    ¬ HasScalarCenter (core B A) := …
```

**theorem** `Vinculo.Controles.sobre_a_reta_complexa_o_nucleo_nao_e_fator` (proof elided · prova elidida)

> Sobre `H = ℂ`, todo fluxo age por escalar: o núcleo de qualquer álgebra não é fator.

```lean
theorem sobre_a_reta_complexa_o_nucleo_nao_e_fator (A : VonNeumannAlgebra ℂ) (B : UnitaryFlow ℂ) :
    ¬ HasScalarCenter (core B A) := …
```

**theorem** `Vinculo.Controles.sobre_a_reta_complexa_ninguem_cumpre` (proof elided · prova elidida)

> ★ A álgebra dos escalares, a única sobre `H = ℂ`, não cumpre o critério.

```lean
theorem sobre_a_reta_complexa_ninguem_cumpre (A : VonNeumannAlgebra ℂ) : ¬ IsTypeIII1 A := …
```

**theorem** `Vinculo.Controles.a_luz_na_cunha_cumpre_o_criterio_do_nucleo` (proof elided · prova elidida)

> A álgebra da luz na cunha cumpre o CRITÉRIO DO NÚCLEO (o teorema `maxwell_right_wedge_type_III1`, reexportado com o aviso: o
> identificador `IsTypeIII1` nomeia o critério; a identificação com o tipo III₁ de Connes é citada, não provada).

```lean
theorem a_luz_na_cunha_cumpre_o_criterio_do_nucleo : IsTypeIII1 (net rightWedge) := …
```

**theorem** `Vinculo.Controles.o_centro_da_cunha_e_escalar` (proof elided · prova elidida)

> O centro da álgebra da cunha é escalar (a álgebra é uma peça só).

```lean
theorem o_centro_da_cunha_e_escalar : HasScalarCenter (net rightWedge) := …
```

**theorem** `Vinculo.Controles.o_centro_do_nucleo_da_cunha_e_escalar` (proof elided · prova elidida)

> O centro do núcleo da cunha, pelo boost, é escalar (o núcleo é uma peça só).

```lean
theorem o_centro_do_nucleo_da_cunha_e_escalar : HasScalarCenter (core fockFlow (net rightWedge)) := …
```

**theorem** `Vinculo.Controles.na_cunha_o_fluxo_do_criterio_e_o_boost` (proof elided · prova elidida)

> Na cunha, com o vácuo por testemunha, o fluxo do critério é o boost e a conjugação é a canônica, sem escolha:
> toda realização para a álgebra da cunha e o vácuo tem esse fluxo e essa conjugação.

```lean
theorem na_cunha_o_fluxo_do_criterio_e_o_boost (B : UnitaryFlow F) (J : F ≃ₛₗᵢ[starRingEnd ℂ] F)
    (h : PairTomitaAnalyticRealizationMeasured (net rightWedge).toStarSubalgebra vacuum J B.U) :
    B.U = fockFlow.U ∧ J = canonicalFockJ := …
```

**theorem** `Vinculo.Controles.o_fluxo_da_leitura_e_o_do_criterio` (proof elided · prova elidida)

> ★ O fluxo com que a cunha é lida (`lightDelta`) é o fluxo do critério (`fockFlow`).

```lean
theorem o_fluxo_da_leitura_e_o_do_criterio (t : ℝ) :
    lightDelta physicalFockCertificate t = fockFlow.U t := …
```

**theorem** `Vinculo.Controles.a_torre_e_lida_pelo_fluxo_do_criterio` (proof elided · prova elidida)

> ★ A leitura da Torre, escrita com o fluxo do critério: a unidade `(i, j)` do nível `N`, de razão de pesos
> `λ`, é lida no tempo modular `t = −log λ / 2π` do MESMO fluxo cujo núcleo é fator, e leva a translação nula de
> passo `l` à de passo `λ·l`.

```lean
theorem a_torre_e_lida_pelo_fluxo_do_criterio (N : ℕ) (i j : chainIdx N) (l : ℝ) :
    (fockFlow.U (modularTime (rapidity mixProfile N i j))).conjStarAlgEquiv
        ((lightNet physicalFockCertificate).U (l • nullDir)) =
      (lightNet physicalFockCertificate).U ((localEigenvalue mixProfile N i j * l) • nullDir) := …
```

**theorem** `Vinculo.Controles.a_leitura_vale_para_todo_real` (proof elided · prova elidida)

> A leitura por boost vale para TODO real `s`, com ou sem Torre.

```lean
theorem a_leitura_vale_para_todo_real (s l : ℝ) :
    ((lightBoost C).V s).conjStarAlgEquiv ((lightNet C).U (l • nullDir)) =
      (lightNet C).U ((Real.exp s * l) • nullDir) := …
```

**theorem** `Vinculo.Controles.a_torre_entra_como_indice` (proof elided · prova elidida)

> A leitura da Torre é o caso `s = log (razão dos pesos)` da leitura geral: a Torre entra como índice.

```lean
theorem a_torre_entra_como_indice (P : SiteProfile) (N : ℕ) (i j : chainIdx N) (l : ℝ) :
    ((lightBoost C).V (rapidity P N i j)).conjStarAlgEquiv ((lightNet C).U (l • nullDir)) =
      (lightNet C).U ((localEigenvalue P N i j * l) • nullDir) := …
```

**theorem** `Vinculo.Controles.a_leitura_modular_vale_para_todo_real` (proof elided · prova elidida)

> A mesma leitura no tempo modular, para todo real.

```lean
theorem a_leitura_modular_vale_para_todo_real (s l : ℝ) :
    (lightDelta C (modularTime s)).conjStarAlgEquiv ((lightNet C).U (l • nullDir)) =
      (lightNet C).U ((Real.exp s * l) • nullDir) := …
```

**theorem** `Vinculo.Controles.a_borda_determina_a_transformacao_afim` (proof elided · prova elidida)

> ★ Duas transformações afins de `ℝ⁴` que coincidem em todo ponto da borda da cunha direita são iguais.

```lean
theorem a_borda_determina_a_transformacao_afim (M' N' : Matrix (Fin 4) (Fin 4) ℝ) (a b : Point)
    (h : ∀ x ∈ frontier rightWedge, M'.mulVec x + a = N'.mulVec x + b) : M' = N' ∧ a = b := …
```

**theorem** `Vinculo.Controles.o_cisalhamento_nao_e_afim` (proof elided · prova elidida)

> ★ O que a borda deixa livre é exatamente o que não é afim: o cisalhamento (`K07.Horizon.shear`), que
> fixa todo ponto da borda e muda intervalos, não é transformação afim alguma. A borda sozinha não determina; os
> valores na borda, mais a regra afim, determinam.

```lean
theorem o_cisalhamento_nao_e_afim (s : ℝ) (hs : s ≠ 0) :
    ¬ ∃ (M' : Matrix (Fin 4) (Fin 4) ℝ) (a : Point), ∀ x, shear s x = M'.mulVec x + a := …
```

**theorem** `Vinculo.Controles.dois_observadores_iguais_na_borda_sao_o_mesmo` (proof elided · prova elidida)

> A face da relatividade: dois observadores (Lorentz gerado mais translação) cujas cartas coincidem em
> todo ponto da borda da cunha são o mesmo observador.

```lean
theorem dois_observadores_iguais_na_borda_sao_o_mesmo (L L' : generatedLorentz) (a a' : Point)
    (h : ∀ x ∈ frontier rightWedge, observerChart L a x = observerChart L' a' x) :
    L = L' ∧ a = a' := …
```

**theorem** `Vinculo.Controles.ha_realizacao_na_cunha` (proof elided · prova elidida)

> A unicidade não é vazia: há realização para a cunha e o vácuo.

```lean
theorem ha_realizacao_na_cunha : ∃ (J : F ≃ₛₗᵢ[starRingEnd ℂ] F) (B : UnitaryFlow F),
    PairTomitaAnalyticRealizationMeasured (net rightWedge).toStarSubalgebra vacuum J B.U := …
```

**theorem** `Vinculo.Controles.o_boost_nao_age_por_escalar_no_tempo_um` (proof elided · prova elidida)

> O boost não age por escalar no tempo 1: a recusa do fluxo escalar e o núcleo fator, juntos.

```lean
theorem o_boost_nao_age_por_escalar_no_tempo_um (c : ℂ) :
    boostCLM fockFlow 1 ≠ c • (1 : F →L[ℂ] F) := …
```

**theorem** `Vinculo.Controles.marca_do_estado_no_certificado_fisico` (proof elided · prova elidida)

> A marca do ESTADO, como o kernel já a tinha, no certificado físico: o que o relógio da cunha deixa parado é
> múltiplo do Um. Fica aqui ao lado da marca do núcleo.

```lean
theorem marca_do_estado_no_certificado_fisico
    (a : wedgeAlgebra physicalFockCertificate)
    (ha : ∀ t : ℝ, physicalFockCertificate.flow t a = a) :
    ∃ c : ℂ, (a : physicalFockCertificate.F →L[ℂ] physicalFockCertificate.F) = c • 1 := …
```

**theorem** `Vinculo.Controles.marca_do_estado_na_lingua_do_criterio` (proof elided · prova elidida)

> A marca do ESTADO escrita com os MESMOS objetos do critério do núcleo: a álgebra é `net rightWedge` e o relógio é
> `fockFlow` (o fluxo do predicado). O que a conjugação pelo relógio deixa parado, na álgebra da cunha, é múltiplo do Um.
> Sai do teorema do kernel pelas igualdades por construção do certificado físico (`physical_net`, `flow_is_Ad`): sem
> elas, pôr as duas marcas lado a lado seria encadear homônimos.

```lean
theorem marca_do_estado_na_lingua_do_criterio (a : F →L[ℂ] F) (ha : a ∈ net rightWedge)
    (hfix : ∀ t : ℝ, (fockFlow.U t).conjStarAlgEquiv a = a) :
    ∃ c : ℂ, a = c • (1 : F →L[ℂ] F) := …
```

**theorem** `Vinculo.Controles.a_cunha_de_todo_observador_cumpre_o_criterio_do_nucleo` (proof elided · prova elidida)

> A cunha de todo observador (Lorentz gerado mais translação) cumpre o critério do núcleo. É o teorema
> `K07.Horizon.TransportCenter.maxwell_observer_wedge_type_III1`, com o nome do que ele prova.

```lean
theorem a_cunha_de_todo_observador_cumpre_o_criterio_do_nucleo (L : generatedLorentz) (a : Point) :
    IsTypeIII1 (net (observerChart L a '' rightWedge)) := …
```

**theorem** `Vinculo.Controles.a_borda_como_conjunto_nao_determina` (proof elided · prova elidida)

> **CONTROLE.** A borda COMO LUGAR não determina o observador: existe um observador, diferente da
> identidade, que leva a borda nela mesma. O `s` do enunciado só escolhe a testemunha (a conclusão não fala dele); a
> família inteira está nos dois termos seguintes. A unicidade vale só ponto a ponto.

```lean
theorem a_borda_como_conjunto_nao_determina (s : ℝ) (hs : s ≠ 0) :
    ∃ L : generatedLorentz, L ≠ 1 ∧
      observerChart L 0 '' frontier rightWedge = frontier rightWedge := …
```

**theorem** `Vinculo.Controles.todo_boost_da_cunha_leva_a_borda_nela_mesma` (proof elided · prova elidida)

> TODO boost da cunha é um observador que leva a borda nela mesma.

```lean
theorem todo_boost_da_cunha_leva_a_borda_nela_mesma (s : ℝ) :
    ∃ h : theBoost s ∈ generatedLorentz,
      observerChart ⟨theBoost s, h⟩ 0 '' frontier rightWedge = frontier rightWedge := …
```

**theorem** `Vinculo.Controles.boosts_de_parametros_diferentes_sao_diferentes` (proof elided · prova elidida)

> Boosts de parâmetros diferentes são transformações de Lorentz diferentes (em particular, só o de parâmetro zero
> é a identidade): há uma família a um parâmetro de observadores distintos com a mesma borda.

```lean
theorem boosts_de_parametros_diferentes_sao_diferentes (s t : ℝ) (h : theBoost s = theBoost t) : s = t := …
```

### `TGLExt.TipoIIIUmSoBoost` · v412 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TipoIIIUmSoBoost.lean)

> # Um só número da Torre já lê o vácuo
>
> `K07.TowerWedge.two_tower_boosts_read_vacuum` prova que um vetor fixo por DOIS boosts indexados pela Torre
> está na reta do vácuo. `ErgodicidadeDeMautner` prova que UM boost não nulo basta.
> Aqui os dois se encontram: a Torre, que é índice, não precisa de dois números para apontar o vácuo; um só,
> desde que não nulo, aponta. A hipótese de dois boosts é, portanto, mais forte do que o necessário,
> e a equivalência abaixo o diz por termo.
>
> Depende de `ErgodicidadeDeMautner`, por isso fica em arquivo separado de
> `TipoIIIControles`.

**theorem** `Vinculo.Controles.o_primeiro_numero_da_torre_nao_e_zero` (proof elided · prova elidida)

> O primeiro número da Torre (nível 0, unidade (0,1)) não é zero.

```lean
theorem o_primeiro_numero_da_torre_nao_e_zero : rapidity mixProfile 0 0 1 ≠ 0 := …
```

**theorem** `Vinculo.Controles.um_so_numero_da_torre_le_o_vacuo` (proof elided · prova elidida)

> ★ Um vetor fixo pelo boost de UM só número da Torre está na reta do vácuo.

```lean
theorem um_so_numero_da_torre_le_o_vacuo (v : physicalFockCertificate.F)
    (h : (lightBoost physicalFockCertificate).V (rapidity mixProfile 0 0 1) v = v) :
    v ∈ (ℂ ∙ physicalFockCertificate.Ω) := …
```

**theorem** `Vinculo.Controles.dois_numeros_nao_acrescentam_a_um` (proof elided · prova elidida)

> A hipótese de dois boosts equivale à de um só: o segundo número não acrescenta.

```lean
theorem dois_numeros_nao_acrescentam_a_um (v : physicalFockCertificate.F) :
    ((lightBoost physicalFockCertificate).V (rapidity mixProfile 0 0 1) v = v ∧
      (lightBoost physicalFockCertificate).V (rapidity mixProfile 1 (0,0) (0,1)) v = v) ↔
      (lightBoost physicalFockCertificate).V (rapidity mixProfile 0 0 1) v = v := …
```

### `TGLExt.Token2` · v412 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Token2.lean)

> # TOKEN2 — a unidade de leitura é o token: o signo, lido pela imagem
>
> ## A lei que o arquivo tipa
>
> Lei da teoria: a unidade de leitura é o signo, o sinal. Não é a letra, porque a letra é a forma: é a letra lida pelo seu
> conteúdo. O signo pode ser traduzido na palavra, que é o sinal fixado com sentido. A leitura não é soletrada: lê-se pela
> imagem, que é o conjunto singularizado do signo em ato (verbo).
>
> ## A solução, na estrutura da TGL
>
> Tese da teoria: esta é a solução do problema na estrutura da TGL. Com o token como unidade de leitura e a lei do custo,
> decidir e conferir usam as mesmas imagens (`no_token_decidir_e_conferir_levam_os_mesmos_atos`), e o custo definido pela
> lei é polinomial (`o_custo_pela_lei_e_polinomial`). A solução na estrutura da TGL é posição da teoria.
>
> Fora dessa estrutura, contando letra por letra, o procedimento daqui custa o todo: um código que distinga todos os
> conjuntos pede pelo menos `2ⁿ` casas (item 9). Isso não responde ao enunciado de Cook, que pergunta se há ALGUM
> procedimento de letras com número polinomial de passos para toda fórmula; essa pergunta não é tautológica e segue em
> aberto. A creditação é do Instituto.
>
> Esta pedra lê-se em conjunto com a pedra `Token` (v397): lá o token é o psibit na testemunha estática; aqui é a unidade de
> leitura. O termo `os_dois_tokens_leem_se_em_conjunto` é a conjunção das duas, por citação. Nenhum termo identifica o psibit
> com o conjunto singularizado.
>
> ## Como o arquivo lê a lei (escolhas deste arquivo; não são termo)
>
> * **a forma** é a fórmula escrita: a lista das cláusulas (`CNF n`);
> * **o conteúdo** da forma é o conjunto das atribuições que a satisfazem (`conteudo`);
> * **o conjunto singularizado** é um conjunto de configurações tomado como UM objeto (um termo de `Set (Config n)`): é o signo
>   que a máquina lê. Não é um símbolo de fita, e a sua representação executável e o custo de prepará-lo não estão tipados;
> * **ler pela imagem** é levar o conjunto inteiro pela regra de passo, de uma vez: a imagem direta (`aImagem`);
> * **o signo em ato** é a imagem repetida, um ato por cláusula;
> * **a palavra, o sinal fixado**, é o signo depois de tantos atos quantas são as cláusulas: mais um ato não o muda;
> * na língua da computação, a unidade que a máquina lê como uma só, forma com conteúdo, é o **token**, e o alfabeto é o
>   vocabulário. O item 9 se lê com essas palavras: a letra de um alfabeto fixo é o token de um vocabulário fixo. (Um token
>   léxico pode ter várias letras; o nome, sozinho, não fixa custo.)
>
> ## O que fica provado
>
> 1. `o_ato_sobre_uma_parcela_e_o_passo`: sobre um conjunto de uma só configuração, o ato é o passo da máquina.
> 2. ★ `le_se_pela_imagem`: `k` atos sobre o signo são a imagem de `k` passos: a mesma regra, aplicada ao conjunto inteiro.
> 3. ★ `o_signo_em_ato_calcula_todos_os_custos`: posto o todo (todas as atribuições, cada uma com a fórmula por ler e o
>    registro em zero), tantos atos quantas são as cláusulas dão o conjunto de todas as atribuições com o seu custo. …

**def** `TGLExt.Token2.aImagem`

> [DEF] **LER PELA IMAGEM**: o ato sobre o conjunto singularizado. O conjunto inteiro é levado pela regra de passo, de
> uma vez: é a imagem direta.

```lean
def aImagem (S : Set (Config n)) : Set (Config n) := passo '' S
```

**theorem** `TGLExt.Token2.o_ato_sobre_uma_parcela_e_o_passo` (proof elided · prova elidida)

> Sobre um conjunto de uma só configuração, o ato é o passo da máquina.

```lean
theorem o_ato_sobre_uma_parcela_e_o_passo (c : Config n) : aImagem ({c} : Set (Config n)) = {passo c} := …
```

**theorem** `TGLExt.Token2.le_se_pela_imagem` (proof elided · prova elidida)

> ★ **LÊ-SE PELA IMAGEM.** `k` atos sobre o signo são a imagem de `k` passos: a mesma regra, aplicada ao conjunto
> inteiro.

```lean
theorem le_se_pela_imagem (S : Set (Config n)) (k : ℕ) : (aImagem^[k]) S = (passo^[k]) '' S := …
```

**def** `TGLExt.Token2.oTodo`

> [DEF] **O TODO POSTO**: todas as atribuições, cada uma com a fórmula por ler e o registro em zero, como um conjunto
> só.

```lean
def oTodo (φ : CNF n) : Set (Config n) := Set.range (fun x : Fin n → Bool => (⟨x, φ, 0⟩ : Config n))
```

**theorem** `TGLExt.Token2.o_signo_em_ato_calcula_todos_os_custos` (proof elided · prova elidida)

> ★ **O SIGNO EM ATO CALCULA TODOS OS CUSTOS.** Posto o todo, tantos atos quantas são as cláusulas dão o conjunto de
> todas as atribuições com o seu custo.

```lean
theorem o_signo_em_ato_calcula_todos_os_custos (φ : CNF n) :
    (aImagem^[φ.length]) (oTodo φ)
      = Set.range (fun x : Fin n → Bool => (⟨x, [], custoCNF φ x⟩ : Config n)) := …
```

**theorem** `TGLExt.Token2.o_signo_decide` (proof elided · prova elidida)

> ★★ **O SIGNO DECIDE.** A fórmula é satisfazível se e somente se, no signo obtido com um ato por cláusula sobre o
> todo posto, há configuração de registro zero.

```lean
theorem o_signo_decide (φ : CNF n) :
    SAT φ ↔ ∃ c ∈ (aImagem^[φ.length]) (oTodo φ), c.conta = 0 := …
```

**theorem** `TGLExt.Token2.o_signo_de_uma_parcela_confere` (proof elided · prova elidida)

> **O SIGNO DE UMA SÓ PARCELA CONFERE.** Os mesmos atos, sobre o signo de uma só atribuição, dizem se AQUELA atribuição
> é solução.

```lean
theorem o_signo_de_uma_parcela_confere (φ : CNF n) (x : Fin n → Bool) :
    (∃ c ∈ (aImagem^[φ.length]) ({(⟨x, φ, 0⟩ : Config n)} : Set (Config n)), c.conta = 0)
      ↔ custoCNF φ x = 0 := …
```

**theorem** `TGLExt.Token2.no_token_decidir_e_conferir_levam_os_mesmos_atos` (proof elided · prova elidida)

> ★★★ **NO TOKEN, DECIDIR E CONFERIR LEVAM OS MESMOS ATOS.** Com o todo posto, um ato por cláusula decide a fórmula;
> com uma só atribuição posta, os mesmos atos conferem essa atribuição.

```lean
theorem no_token_decidir_e_conferir_levam_os_mesmos_atos (φ : CNF n) (x : Fin n → Bool) :
    (SAT φ ↔ ∃ c ∈ (aImagem^[φ.length]) (oTodo φ), c.conta = 0)
      ∧ ((∃ c ∈ (aImagem^[φ.length]) ({(⟨x, φ, 0⟩ : Config n)} : Set (Config n)), c.conta = 0)
          ↔ custoCNF φ x = 0) := …
```

**theorem** `TGLExt.Token2.os_dois_tokens_leem_se_em_conjunto` (proof elided · prova elidida)

> **OS DOIS TOKENS LEEM-SE EM CONJUNTO.** A conjunção, por citação, do termo da pedra `Token` (o token como o psibit na
> testemunha estática) com o termo desta pedra (no token, decidir e conferir levam os mesmos atos). Nenhuma matemática nova.

```lean
theorem os_dois_tokens_leem_se_em_conjunto (φ : CNF n) (x : Fin n → Bool) :
    (type_of% TGLExt.Token.token_is_the_psibit_in_the_static_witness)
    ∧ (type_of% (no_token_decidir_e_conferir_levam_os_mesmos_atos φ x)) := …
```

**def** `TGLExt.Token2.conteudo`

> [DEF] **O CONTEÚDO DA FORMA**: o conjunto das atribuições que satisfazem a fórmula escrita.

```lean
def conteudo (φ : CNF n) : Set (Fin n → Bool) := {x | custoCNF φ x = 0}
```

**theorem** `TGLExt.Token2.o_signo_em_ato_devolve_o_conteudo_da_forma` (proof elided · prova elidida)

> ★ **O SIGNO EM ATO DEVOLVE O CONTEÚDO DA FORMA.** Lido no registro zero, o signo obtido com um ato por cláusula é
> exatamente o conjunto das soluções da fórmula escrita.

```lean
theorem o_signo_em_ato_devolve_o_conteudo_da_forma (φ : CNF n) :
    Config.x '' {c | c ∈ (aImagem^[φ.length]) (oTodo φ) ∧ c.conta = 0} = conteudo φ := …
```

**theorem** `TGLExt.Token2.ha_solucao_sse_o_conteudo_nao_e_vazio` (proof elided · prova elidida)

> Há solução se e somente se o conteúdo da forma não é vazio.

```lean
theorem ha_solucao_sse_o_conteudo_nao_e_vazio (φ : CNF n) : SAT φ ↔ (conteudo φ).Nonempty := …
```

**theorem** `TGLExt.Token2.a_palavra_e_o_sinal_fixado` (proof elided · prova elidida)

> **A PALAVRA É O SINAL FIXADO.** Depois de tantos atos quantas são as cláusulas, mais um ato devolve o mesmo signo.

```lean
theorem a_palavra_e_o_sinal_fixado (φ : CNF n) :
    aImagem ((aImagem^[φ.length]) (oTodo φ)) = (aImagem^[φ.length]) (oTodo φ) := …
```

**theorem** `TGLExt.Token2.o_signo_e_a_maquina_levantada_decidem_o_mesmo` (proof elided · prova elidida)

> A decisão pelo signo e a decisão pela máquina levantada mais uma leitura são a mesma.

```lean
theorem o_signo_e_a_maquina_levantada_decidem_o_mesmo (φ : CNF n) :
    (∃ c ∈ (aImagem^[φ.length]) (oTodo φ), c.conta = 0)
      ↔ leituraDoZero ((passoLevantado ^ φ.length) (entrada φ)) ≠ 0 := …
```

**def** `TGLExt.Token2.atos`

> [DEF] **OS ATOS SOBRE SIGNOS**: pôr o todo, uma imagem por cláusula, uma leitura.

```lean
def atos (φ : CNF n) : ℕ := φ.length + 2
```

**def** `TGLExt.Token2.custoPelaLei`

> [DEF, a lei do custo como entrada] **O CUSTO PELA LEI**: cada ato sobre o todo paga `n·ln 2`.

```lean
noncomputable def custoPelaLei (φ : CNF n) : ℝ := (atos φ : ℝ) * ((n : ℝ) * Real.log 2)
```

**theorem** `TGLExt.Token2.o_preco_de_um_ato_e_a_carga` (proof elided · prova elidida)

> O preço de um ato sobre o todo é a carga das atribuições de `n` variáveis.

```lean
theorem o_preco_de_um_ato_e_a_carga (n : ℕ) : (n : ℝ) * Real.log 2 = carga (Fin n → Bool) := …
```

**theorem** `TGLExt.Token2.o_custo_pela_lei_e_polinomial` (proof elided · prova elidida)

> ★ **O CUSTO PELA LEI É POLINOMIAL.** Com o preço da lei, decidir uma fórmula de `n` variáveis e `m` cláusulas custa
> `(m + 2)·n·ln 2`, que não passa de `(m + 2)·n`.

```lean
theorem o_custo_pela_lei_e_polinomial (φ : CNF n) :
    custoPelaLei φ = ((φ.length : ℝ) + 2) * ((n : ℝ) * Real.log 2)
      ∧ custoPelaLei φ ≤ ((φ.length : ℝ) + 2) * (n : ℝ) := …
```

**theorem** `TGLExt.Token2.soletrar_todo_signo_pede_dois_a_card_letras` (proof elided · prova elidida)

> ★ **SOLETRAR TODO SIGNO.** Um código que escreve cada conjunto de um tipo finito `A` com `L` letras de um alfabeto
> fixo, sem confundir dois conjuntos, obriga `2^|A| ≤ |alfabeto|^L`. (Contagem.)

```lean
theorem soletrar_todo_signo_pede_dois_a_card_letras {A Letra : Type} [Fintype A] [Fintype Letra] (L : ℕ)
    (cod : Finset A → (Fin L → Letra)) (h : Function.Injective cod) :
    2 ^ Fintype.card A ≤ Fintype.card Letra ^ L := …
```

**theorem** `TGLExt.Token2.com_duas_letras_soletrar_o_signo_pede_dois_a_n_casas` (proof elided · prova elidida)

> Com duas letras, soletrar os signos das atribuições de `n` variáveis pede pelo menos `2ⁿ` casas.

```lean
theorem com_duas_letras_soletrar_o_signo_pede_dois_a_n_casas (L : ℕ)
    (cod : Finset (Fin n → Bool) → (Fin L → Bool)) (h : Function.Injective cod) : 2 ^ n ≤ L := …
```

**theorem** `TGLExt.Token2.para_caber_num_token_so_o_vocabulario_cresce` (proof elided · prova elidida)

> **PARA O SIGNO CABER NUM TOKEN SÓ, O VOCABULÁRIO CRESCE.** Se cada signo das atribuições de `n` variáveis é escrito
> por UM token, sem confundir dois signos, o vocabulário tem pelo menos `2^(2ⁿ)` tokens.

```lean
theorem para_caber_num_token_so_o_vocabulario_cresce {Token : Type} [Fintype Token]
    (cod : Finset (Fin n → Bool) → Token) (h : Function.Injective cod) : 2 ^ (2 ^ n) ≤ Fintype.card Token := …
```

### `TGLExt.TowerWedgeIndex` · v412 · 35 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TowerWedgeIndex.lean)

> Vínculo entre os rótulos modulares da torre e o observador da cunha direita.
>     A orientação de rapidez é fixada por `wedgeBoostMap_nullDir`.

**def** `K07.TowerWedge.rapidity`

> Rapidez que tem por fator de dilatação o autovalor modular da unidade
> matricial (i,j) na representação da torre.

```lean
def rapidity (P : SiteProfile) (N : ℕ) (i j : chainIdx N) : ℝ :=
  Real.log (localEigenvalue P N i j)
```

**theorem** `K07.TowerWedge.exp_rapidity` (proof elided · prova elidida)

```lean
theorem exp_rapidity (P : SiteProfile) (N : ℕ) (i j : chainIdx N) :
    Real.exp (rapidity P N i j) = localEigenvalue P N i j := …
```

**theorem** `K07.TowerWedge.rapidity_unique` (proof elided · prova elidida)

```lean
theorem rapidity_unique (P : SiteProfile) (N : ℕ) (i j : chainIdx N) (s : ℝ) :
    Real.exp s = localEigenvalue P N i j ↔ s = rapidity P N i j := …
```

**theorem** `K07.TowerWedge.rapidity_comp` (proof elided · prova elidida)

> As unidades matriciais componíveis somam suas rapidezes.

```lean
theorem rapidity_comp (P : SiteProfile) (N : ℕ) (i j k : chainIdx N) :
    rapidity P N i j + rapidity P N j k = rapidity P N i k := …
```

**theorem** `K07.TowerWedge.rapidity_refine` (proof elided · prova elidida)

> O embutimento da torre envia Eᵢⱼ a Eᵢⱼ ⊗ 1. Cada parcela diagonal
> na letra acrescentada guarda exatamente a rapidez anterior.

```lean
theorem rapidity_refine (P : SiteProfile) (N : ℕ) (i j : chainIdx N) (a : Fin 2) :
    rapidity P (N+1) (i,a) (j,a) = rapidity P N i j := …
```

**theorem** `K07.TowerWedge.tower_unit_flow` (proof elided · prova elidida)

```lean
theorem tower_unit_flow (P : SiteProfile) (N : ℕ) (i j : chainIdx N) (t : ℝ) :
    modularFlow P t (localEigenvector P N i j) =
      modularPhase t (rapidity P N i j) • localEigenvector P N i j := …
```

**theorem** `K07.TowerWedge.indexed_boost_translation` (proof elided · prova elidida)

> O boost de rapidez lida na torre atua na translação física de Fock.

```lean
theorem indexed_boost_translation (P : SiteProfile) (N : ℕ) (i j : chainIdx N) (l : ℝ) :
    ((lightBoost C).V (rapidity P N i j)).conjStarAlgEquiv ((lightNet C).U (l • nullDir)) =
      (lightNet C).U ((localEigenvalue P N i j * l) • nullDir) := …
```

**theorem** `K07.TowerWedge.indexed_modular_translation` (proof elided · prova elidida)

> A mesma operação é um instante do relógio modular da cunha.

```lean
theorem indexed_modular_translation (P : SiteProfile) (N : ℕ) (i j : chainIdx N) (l : ℝ) :
    (lightDelta C (-(rapidity P N i j)/(2*Real.pi))).conjStarAlgEquiv
      ((lightNet C).U (l • nullDir)) =
      (lightNet C).U ((localEigenvalue P N i j * l) • nullDir) := …
```

**def** `K07.TowerWedge.rapidityLabels`

```lean
def rapidityLabels (P : SiteProfile) : Set ℝ :=
  {s | ∃ (N : ℕ) (i j : chainIdx N), s = rapidity P N i j}
```

**theorem** `K07.TowerWedge.first_mixed_rapidity` (proof elided · prova elidida)

```lean
theorem first_mixed_rapidity :
    rapidity mixProfile 0 0 1 = Real.log ((1:ℝ)/2) := …
```

**theorem** `K07.TowerWedge.second_mixed_rapidity` (proof elided · prova elidida)

```lean
theorem second_mixed_rapidity :
    rapidity mixProfile 1 (0,0) (0,1) = Real.log ((1:ℝ)/3) := …
```

**theorem** `K07.TowerWedge.mixed_generators` (proof elided · prova elidida)

```lean
theorem mixed_generators :
    ({Real.log ((1:ℝ)/2), Real.log ((1:ℝ)/3)} : Set ℝ) ⊆ rapidityLabels mixProfile := …
```

**theorem** `K07.TowerWedge.mixed_rapidities_dense` (proof elided · prova elidida)

```lean
theorem mixed_rapidities_dense :
    Dense ((AddSubgroup.closure (rapidityLabels mixProfile) : AddSubgroup ℝ) : Set ℝ) := …
```

**theorem** `K07.TowerWedge.mixed_boost_orbit_dense` (proof elided · prova elidida)

> Em cada vetor de Fock, a órbita de todos os boosts é aproximada pelas
> composições dos boosts indexados. A topologia usada aqui é a norma do vetor.

```lean
theorem mixed_boost_orbit_dense (v : C.F) :
    Set.range (fun s : ℝ => (lightBoost C).V s v) ⊆
      closure ((fun s : ℝ => (lightBoost C).V s v) ''
        ((AddSubgroup.closure (rapidityLabels mixProfile) : AddSubgroup ℝ) : Set ℝ)) := …
```

**abbrev** `K07.TowerWedge.towerAlgebra`

```lean
abbrev towerAlgebra (P : SiteProfile) := (theFactorObject P).toStarSubalgebra
```

**abbrev** `K07.TowerWedge.wedgeAlgebra`

```lean
abbrev wedgeAlgebra := (C.R (L.K rightWedge)).toStarSubalgebra
```

**def** `K07.TowerWedge.towerUnit`

> Unidade matricial dentro do objeto de von Neumann da torre.

```lean
def towerUnit (P : SiteProfile) (N : ℕ) (i j : chainIdx N) : towerAlgebra P :=
  ⟨towerPi P (Matrix.single i j 1), towerPi_mem_factor _⟩
```

**theorem** `K07.TowerWedge.tower_unit_character` (proof elided · prova elidida)

```lean
theorem tower_unit_character (P : SiteProfile) (N : ℕ) (i j : chainIdx N) (t : ℝ) :
    V350Continuous.factorFlow P t (towerUnit P N i j) =
      modularPhase t (rapidity P N i j) • towerUnit P N i j := …
```

**def** `K07.TowerWedge.nullWedge`

> Cunha direita deslocada no gerador nulo futuro.

```lean
def nullWedge (l : ℝ) : Set (Fin 4 → ℝ) :=
  TGL.SpecificAQFT.translate (l • nullDir) rightWedge
```

**theorem** `K07.TowerWedge.boost_null_wedge` (proof elided · prova elidida)

```lean
theorem boost_null_wedge (s l : ℝ) :
    wedgeBoostMap s '' nullWedge l = nullWedge (Real.exp s * l) := …
```

**theorem** `K07.TowerWedge.indexed_local_covariance` (proof elided · prova elidida)

> Em álgebras locais, o mesmo índice transporta a cunha inteira.

```lean
theorem indexed_local_covariance (P : SiteProfile) (N : ℕ) (i j : chainIdx N) (l : ℝ)
    (a : (lightNet C).H →L[ℂ] (lightNet C).H) (ha : a ∈ (lightNet C).net (nullWedge l)) :
    ((lightBoost C).V (rapidity P N i j)).conjStarAlgEquiv a ∈
      (lightNet C).net (nullWedge (localEigenvalue P N i j * l)) := …
```

**theorem** `K07.TowerWedge.translations_injective` (proof elided · prova elidida)

```lean
private theorem translations_injective : Function.Injective (lightNet C).U := …
```

**theorem** `K07.TowerWedge.null_translation_reads_rapidity` (proof elided · prova elidida)

> A ação em uma translação nula unitária discrimina quaisquer duas
> rapidezes; a identificação da escala também é fiel na representação.

```lean
theorem null_translation_reads_rapidity :
    Function.Injective (fun s : ℝ =>
      ((lightBoost C).V s).conjStarAlgEquiv ((lightNet C).U nullDir)) := …
```

**def** `K07.TowerWedge.boostPeriods`

> Períodos do vetor no grupo unitário do observador da cunha.

```lean
def boostPeriods (v : C.F) : AddSubgroup ℝ where
  carrier := {s | (lightBoost C).V s v = v}
  zero_mem' := by change (lightBoost C).V 0 v = v; rw [(lightBoost C).V_zero]; rfl
  add_mem' := by
    intro s t hs ht
    change (lightBoost C).V s v = v at hs
    change (lightBoost C).V t v = v at ht
    change (lightBoost C).V (s+t) v = v
    rw [(lightBoost C).V_add, LinearIsometryEquiv.trans_apply, ht, hs]
  neg_mem' := by
    intro s hs
    change (lightBoost C).V s v = v at hs
    change (lightBoost C).V (-s) v = v
    calc
      (lightBoost C).V (-s) v = (lightBoost C).V (-s) ((lightBoost C).V s v) := congrArg _ hs.symm
      _ = (lightBoost C).V (-s + s) v := by rw [(lightBoost C).V_add]; rfl
      _ = v := by rw [neg_add_cancel, (lightBoost C).V_zero]; rfl
```

**theorem** `K07.TowerWedge.two_tower_boosts_read_vacuum` (proof elided · prova elidida)

> Duas leituras efetivas dos primeiros andares da torre recuperam a
> reta do vácuo no espaço de Fock completo.

```lean
theorem two_tower_boosts_read_vacuum (v : C.F) :
    ((lightBoost C).V (rapidity mixProfile 0 0 1) v = v ∧
      (lightBoost C).V (rapidity mixProfile 1 (0,0) (0,1)) v = v) ↔
      v ∈ (ℂ ∙ C.Ω) := …
```

**def** `K07.TowerWedge.modularTime`

```lean
def modularTime (s : ℝ) : ℝ := -s / (2*Real.pi)
```

**theorem** `K07.TowerWedge.boost_parameter_at_modular_time` (proof elided · prova elidida)

```lean
theorem boost_parameter_at_modular_time (s : ℝ) :
    -(2*Real.pi*modularTime s) = s := …
```

**theorem** `K07.TowerWedge.boost_vector_fixed` (proof elided · prova elidida)

```lean
private theorem boost_vector_fixed (s : ℝ) (a : wedgeAlgebra C)
    (h : C.flow (modularTime s) a = a) :
    (lightBoost C).V s ((a : C.F →L[ℂ] C.F) C.Ω) = (a : C.F →L[ℂ] C.F) C.Ω := …
```

**theorem** `K07.TowerWedge.two_tower_times_read_scalars` (proof elided · prova elidida)

> Os dois instantes determinados na torre separam os escalares de todos
> os demais observáveis da cunha por dois testes exatos de fixidez.

```lean
theorem two_tower_times_read_scalars (a : wedgeAlgebra C) :
    (C.flow (modularTime (rapidity mixProfile 0 0 1)) a = a ∧
      C.flow (modularTime (rapidity mixProfile 1 (0,0) (0,1))) a = a) ↔
      ∃ c : ℂ, a = algebraMap ℂ (wedgeAlgebra C) c := …
```

**def** `K07.TowerWedge.siteProjection`

> Projeção de um sítio da torre, dentro do bicomutante.

```lean
def siteProjection (P : SiteProfile) (n : ℕ) : towerAlgebra P :=
  ⟨siteOperator P n (Matrix.single 0 0 1), siteOperator_mem_factor _ _⟩
```

**theorem** `K07.TowerWedge.site_fixed` (proof elided · prova elidida)

```lean
theorem site_fixed (P : SiteProfile) (n : ℕ) (t : ℝ) :
    V350Continuous.factorFlow P t (siteProjection P n) = siteProjection P n := …
```

**theorem** `K07.TowerWedge.site_nonscalar` (proof elided · prova elidida)

> O confronto com E₀₁, no mesmo sítio, exclui qualquer valor escalar.

```lean
theorem site_nonscalar (P : SiteProfile) (n : ℕ) (c : ℂ) :
    siteProjection P n ≠ algebraMap ℂ (towerAlgebra P) c := …
```

**theorem** `K07.TowerWedge.no_flow_intertwining_embedding` (proof elided · prova elidida)

> Nenhuma injeção algébrica unital e complexa entrelaça os dois fluxos
> com seus estados escolhidos, mesmo admitindo qualquer reparametrização
> do tempo da torre como função do tempo da cunha.

```lean
theorem no_flow_intertwining_embedding (P : SiteProfile) (clock : ℝ → ℝ)
    (φ : towerAlgebra P →ₐ[ℂ] wedgeAlgebra C) (hinj : Function.Injective φ)
    (hcov : ∀ (t : ℝ) (a : towerAlgebra P),
      φ (V350Continuous.factorFlow P (clock t) a) = C.flow t (φ a)) : False := …
```

**theorem** `K07.TowerWedge.physical_wedge_index` (proof elided · prova elidida)

```lean
theorem physical_wedge_index (N : ℕ) (i j : chainIdx N) (l : ℝ) :
    ((lightBoost physicalFockCertificate).V (rapidity mixProfile N i j)).conjStarAlgEquiv
      ((lightNet physicalFockCertificate).U (l • nullDir)) =
      (lightNet physicalFockCertificate).U ((localEigenvalue mixProfile N i j * l) • nullDir) := …
```

**theorem** `K07.TowerWedge.physical_no_flow_intertwining_embedding` (proof elided · prova elidida)

```lean
theorem physical_no_flow_intertwining_embedding (P : SiteProfile) (clock : ℝ → ℝ)
    (φ : towerAlgebra P →ₐ[ℂ] wedgeAlgebra physicalFockCertificate) (hinj : Function.Injective φ)
    (hcov : ∀ (t : ℝ) (a : towerAlgebra P),
      φ (V350Continuous.factorFlow P (clock t) a) = physicalFockCertificate.flow t (φ a)) : False := …
```

### `TGLExt.TrabalhoPorCorte` · v412 · 29 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TrabalhoPorCorte.lean)

> Contador do leitor de fronteira. Uma visita a literal, coordenada, linha, célula
> do saco ou célula-alvo vale uma unidade. Preparar os domínios, obter bits por índice,
> copiar endereços e mover a cabeça de uma máquina de fita têm custos separados.

**def** `IALD.TrabalhoPorCorte.checkList`

> Com stop=true, procura um sucesso. Com stop=false, procura uma falha.
> A resposta e o contador compartilham a mesma visita, com curto-circuito real.

```lean
def checkList {α : Type} (stop : Bool) (visit : α → Bool × Nat) : List α → Bool × Nat
  | [] => (!stop, 0)
  | x :: xs =>
    let a := visit x
    if a.1 == stop then (stop, 1+a.2)
    else let b := checkList stop visit xs; (b.1, 1+a.2+b.2)
```

**theorem** `IALD.TrabalhoPorCorte.check_any` (proof elided · prova elidida)

```lean
private theorem check_any {α : Type} (v : α → Bool × Nat) (xs : List α) :
    (checkList true v xs).1 = xs.any (fun x => (v x).1) := …
```

**theorem** `IALD.TrabalhoPorCorte.check_all` (proof elided · prova elidida)

```lean
private theorem check_all {α : Type} (v : α → Bool × Nat) (xs : List α) :
    (checkList false v xs).1 = xs.all (fun x => (v x).1) := …
```

**theorem** `IALD.TrabalhoPorCorte.check_le` (proof elided · prova elidida)

```lean
private theorem check_le {α : Type} (stop : Bool) (v : α → Bool × Nat) (k : Nat)
    (h : ∀ x, (v x).2 ≤ k) (xs : List α) :
    (checkList stop v xs).2 ≤ xs.length * (1+k) := …
```

**def** `IALD.TrabalhoPorCorte.measuredAgree`

```lean
def measuredAgree {n} (s : Finset (Fin n)) (x y : Assignment n) :=
  checkList false (fun i => (x i == y i, 0)) (keys s)
```

**def** `IALD.TrabalhoPorCorte.measuredLookup`

```lean
def measuredLookup {n} (s : Finset (Fin n)) (rows : List (Assignment n)) (z : Assignment n) :=
  checkList true (fun y => measuredAgree s y z) rows
```

**def** `IALD.TrabalhoPorCorte.measuredClause`

```lean
def measuredClause {n} (c : Clausula n) (z : Assignment n) :=
  checkList true (fun l => (l.vale z, 0)) c
```

**def** `IALD.TrabalhoPorCorte.checkContext`

```lean
def checkContext {n} (s t : Finset (Fin n)) (c : Clausula n)
    (rows : List (Assignment n)) (u z : Assignment n) : Bool × Nat :=
  let a := measuredLookup s rows z
  let b := measuredClause c z
  let d := measuredAgree t z u
  (a.1 && b.1 && d.1, a.2+b.2+d.2)
```

**def** `IALD.TrabalhoPorCorte.measuredCell`

```lean
def measuredCell {n} (s t : Finset (Fin n)) (c : Clausula n)
    (rows : List (Assignment n)) (u : Assignment n) :=
  checkList true (checkContext s t c rows u) (cells (bag s t c))
```

**def** `IALD.TrabalhoPorCorte.selectRows`

```lean
def selectRows {α : Type} (v : α → Bool × Nat) : List α → List α × Nat
  | [] => ([],0)
  | x :: xs =>
    let a := v x
    let b := selectRows v xs
    (if a.1 then x :: b.1 else b.1, 1+a.2+b.2)
```

**theorem** `IALD.TrabalhoPorCorte.select_spec` (proof elided · prova elidida)

```lean
private theorem select_spec {α : Type} (v : α → Bool × Nat) (xs : List α) :
    (selectRows v xs).1 = xs.filter (fun x => (v x).1) := …
```

**theorem** `IALD.TrabalhoPorCorte.select_le` (proof elided · prova elidida)

```lean
private theorem select_le {α : Type} (v : α → Bool × Nat) (k : Nat)
    (h : ∀ x, (v x).2 ≤ k) (xs : List α) :
    (selectRows v xs).2 ≤ xs.length * (1+k) := …
```

**def** `IALD.TrabalhoPorCorte.measuredAdvance`

```lean
def measuredAdvance {n} (s t : Finset (Fin n)) (c : Clausula n) (rows : List (Assignment n)) :=
  selectRows (measuredCell s t c rows) (cells t)
```

**theorem** `IALD.TrabalhoPorCorte.same_rows` (proof elided · prova elidida)

```lean
theorem same_rows {n} (s t : Finset (Fin n)) (c : Clausula n) (rows : List (Assignment n)) :
    (measuredAdvance s t c rows).1 = advance s t c rows := …
```

**theorem** `IALD.TrabalhoPorCorte.keys_size` (proof elided · prova elidida)

```lean
private theorem keys_size {n} (s : Finset (Fin n)) : (keys s).length = s.card := …
```

**theorem** `IALD.TrabalhoPorCorte.cost_agree` (proof elided · prova elidida)

```lean
private theorem cost_agree {n} (s : Finset (Fin n)) (x y : Assignment n) :
    (measuredAgree s x y).2 ≤ s.card := …
```

**theorem** `IALD.TrabalhoPorCorte.cost_lookup` (proof elided · prova elidida)

```lean
private theorem cost_lookup {n} (s : Finset (Fin n)) (rows : List (Assignment n)) (x : Assignment n) :
    (measuredLookup s rows x).2 ≤ rows.length * (1+s.card) := …
```

**theorem** `IALD.TrabalhoPorCorte.cost_clause` (proof elided · prova elidida)

```lean
private theorem cost_clause {n} (c : Clausula n) (x : Assignment n) :
    (measuredClause c x).2 ≤ c.length := …
```

**theorem** `IALD.TrabalhoPorCorte.paid_visits` (proof elided · prova elidida)

```lean
theorem paid_visits {n} (s t : Finset (Fin n)) (c : Clausula n) (rows : List (Assignment n)) :
    (measuredAdvance s t c rows).2 ≤
    2 ^ t.card * (1 + 2 ^ (bag s t c).card *
      (1 + (rows.length * (1+s.card) + c.length + t.card))) := …
```

**def** `IALD.TrabalhoPorCorte.polynomial`

```lean
def polynomial (L P : Nat) : Nat :=
  P * (1 + P * (1 + (P*(1+L) + L + L)))
```

**theorem** `IALD.TrabalhoPorCorte.bounded_width_cost` (proof elided · prova elidida)

```lean
theorem bounded_width_cost {n} (s t : Finset (Fin n)) (c : Clausula n)
    (rows : List (Assignment n)) (L P : Nat)
    (hrows : rows.length ≤ P) (ht : 2^t.card ≤ P) (hb : 2^(bag s t c).card ≤ P)
    (hs : s.card ≤ L) (hc : c.length ≤ L) (hn : t.card ≤ L) :
    (measuredAdvance s t c rows).2 ≤ polynomial L P := …
```

**def** `IALD.TrabalhoPorCorte.measuredScan`

> Contador encadeado, sem consultar a especificação semântica da Palavra.

```lean
def measuredScan {n} (p : CNF n) (rows : List (Assignment n)) :
    CNF n → List (Assignment n) × Nat
  | [] => (rows,0)
  | c :: rest =>
    let a := measuredAdvance (boundary p (c :: rest)) (boundary (p ++ [c]) rest) c rows
    let b := measuredScan (p ++ [c]) a.1 rest
    (b.1,a.2+b.2)
```

**theorem** `IALD.TrabalhoPorCorte.measuredScan_spec` (proof elided · prova elidida)

```lean
theorem measuredScan_spec {n} (p r : CNF n) (rows : List (Assignment n)) :
    (measuredScan p rows r).1 = scan p rows r := …
```

**theorem** `IALD.TrabalhoPorCorte.measured_word` (proof elided · prova elidida)

```lean
theorem measured_word {n} (f : CNF n) (s : ℝ) (hs : (n:ℝ)*Real.log 2 < s) :
    lookup ∅ (measuredScan [] [zero] f).1 zero = true ↔
    TGLExt.OPsibitEACompressao.palavra (custoCNF f) s := …
```

**def** `IALD.TrabalhoPorCorte.geometry`

> Hipóteses inteiramente sintáticas em cada corte. Nenhuma menciona o
> veredito, a execução do leitor ou o número de visitas efetuadas.

```lean
def geometry {n} (p : CNF n) (L P : Nat) : CNF n → Prop
  | [] => True
  | c :: rest =>
    let s := boundary p (c :: rest)
    let t := boundary (p ++ [c]) rest
    2^t.card ≤ P ∧ 2^(bag s t c).card ≤ P ∧ s.card ≤ L ∧ c.length ≤ L ∧
      t.card ≤ L ∧ geometry (p ++ [c]) L P rest
```

**theorem** `IALD.TrabalhoPorCorte.scan_cost` (proof elided · prova elidida)

```lean
theorem scan_cost {n} (p r : CNF n) (rows : List (Assignment n)) (L P : Nat)
    (hrows : rows.length ≤ P) (hgeom : geometry p L P r) :
    (measuredScan p rows r).1.length ≤ P ∧
    (measuredScan p rows r).2 ≤ r.length * polynomial L P := …
```

**def** `IALD.TrabalhoPorCorte.measuredRead`

```lean
def measuredRead {n} (f : CNF n) : Bool × Nat :=
  let a := measuredScan [] [zero] f
  let b := measuredLookup ∅ a.1 zero
  (b.1, a.2+b.2)
```

**theorem** `IALD.TrabalhoPorCorte.measuredRead_spec` (proof elided · prova elidida)

```lean
theorem measuredRead_spec {n} (f : CNF n) (s : ℝ) (hs : (n:ℝ)*Real.log 2 < s) :
    (measuredRead f).1 = true ↔ TGLExt.OPsibitEACompressao.palavra (custoCNF f) s := …
```

**theorem** `IALD.TrabalhoPorCorte.total_visits` (proof elided · prova elidida)

```lean
theorem total_visits {n} (f : CNF n) (L P : Nat) (hp : 1 ≤ P) (hg : geometry [] L P f) :
    (measuredRead f).2 ≤ f.length * polynomial L P + P := …
```

### `TGLExt.TransicaoDaFronteira` · v412 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TransicaoDaFronteira.lean)

**theorem** `Codex.FrontierUpdate.fiber_mass` (proof elided · prova elidida)

```lean
private theorem fiber_mass (S : Finset (Fin n)) (u : Assignment n) (W : Assignment n → ℝ) :
    fiber S u W = Codex.Fresh.mass S u W := …
```

**def** `Codex.FrontierUpdate.table`

> A labeled table with one argument per actual frontier variable.

```lean
noncomputable def table (φ : CNF n) (t : ℝ) (j : ℕ) (v : Cells (fronteira φ j)) : ℝ :=
  resumo φ t j (extendCell _ v)
```

**theorem** `Codex.FrontierUpdate.table_read` (proof elided · prova elidida)

```lean
theorem table_read (φ : CNF n) (t : ℝ) (j : ℕ) (u : Assignment n) :
    table φ t j (readAt _ u) = resumo φ t j u := …
```

**def** `Codex.FrontierUpdate.numerator`

> Numerator of one transition. Only labels on F ∪ vars(C) are summed.
> The formula prefix is not an argument. G is the new interface and u selects its cell.

```lean
noncomputable def numerator (F G : Finset (Fin n)) (C : Clausula n) (t : ℝ)
    (old : Cells F → ℝ) (u : Assignment n) : ℝ := by
  classical
  let D := F ∪ varsClausula C
  exact ∑ z ∈ Finset.univ.filter (fun z : Cells D => readAt G (extendCell D z) = readAt G u),
    old (readAt F (extendCell D z)) * fator C t (extendCell D z)
```

**theorem** `Codex.FrontierUpdate.transition_scaled` (proof elided · prova elidida)

> Fresh bits share the old unnormalized mass equally, including bits retiring immediately.

```lean
theorem transition_scaled (φ : CNF n) (t : ℝ) (j : ℕ) (hj : j < φ.length) (u : Assignment n) :
    let C := …
```

**def** `Codex.FrontierUpdate.advanceTable`

```lean
noncomputable def advanceTable (F G : Finset (Fin n)) (C : Clausula n) (t : ℝ)
    (old : Cells F → ℝ) (v : Cells G) : ℝ :=
  numerator F G C t old (extendCell G v) / (2 : ℝ) ^ ((F ∪ varsClausula C) \ F).card
```

**theorem** `Codex.FrontierUpdate.transition` (proof elided · prova elidida)

> Equality of functions, for every clause at every legal cut of every finite CNF.
> On the right the only prefix information is the old labeled table and old/new interface.

```lean
theorem transition (φ : CNF n) (t : ℝ) (j : ℕ) (hj : j < φ.length) :
    table φ t (j+1) = advanceTable (fronteira φ j) (fronteira φ (j+1))
      (φ.get ⟨j,hj⟩) t (table φ t j) := …
```

### `TGLExt.TransicaoPorConsulta` · v412 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TransicaoPorConsulta.lean)

**def** `Codex.PersistentQueries.state`

> Prefixo lido, com a cláusula mais recente na cabeça.

```lean
def state (φ : CNF n) (j : ℕ) : CNF n := (φ.take j).reverse
```

**def** `Codex.PersistentQueries.push`

```lean
def push (s : CNF n) (c : Clausula n) : CNF n := c :: s
```

**theorem** `Codex.PersistentQueries.state_start` (proof elided · prova elidida)

```lean
theorem state_start (φ : CNF n) : state φ 0 = [] := …
```

**theorem** `Codex.PersistentQueries.state_step` (proof elided · prova elidida)

```lean
theorem state_step (φ : CNF n) (j : ℕ) (hj : j < φ.length) :
    state φ (j + 1) = push (state φ j) (φ.get ⟨j, hj⟩) := …
```

**theorem** `Codex.PersistentQueries.weight_reverse` (proof elided · prova elidida)

```lean
private theorem weight_reverse (p : CNF n) (t : ℝ) (x : Assignment n) :
    pesoDas p.reverse t x = pesoDas p t x := …
```

**theorem** `Codex.PersistentQueries.query_reverse` (proof elided · prova elidida)

```lean
theorem query_reverse (t : ℝ) (p : CNF n) (M : Mask n) :
    readReal t p.reverse M = readReal t p M := …
```

**def** `Codex.PersistentQueries.view`

> Uma função de consulta. O seu argumento escolhe as coordenadas na interface.

```lean
noncomputable def view (t : ℝ) (s : CNF n) (G : Finset (Fin n)) (v : Cells G) : ℝ :=
  readReal t s (pin G (extendCell G v))
```

**theorem** `Codex.PersistentQueries.cell_exact` (proof elided · prova elidida)

```lean
theorem cell_exact (φ : CNF n) (t : ℝ) (j : ℕ) (u : Assignment n) :
    readReal t (state φ j) (pin (fronteira φ j) u) = resumo φ t j u := …
```

**theorem** `Codex.PersistentQueries.view_eq_table` (proof elided · prova elidida)

```lean
theorem view_eq_table (φ : CNF n) (t : ℝ) (j : ℕ) :
    view t (state φ j) (fronteira φ j) = table φ t j := …
```

**def** `Codex.PersistentQueries.nextView`

> As duas consultas referem-se à mesma lista antiga; só a máscara da segunda muda.

```lean
noncomputable def nextView (t : ℝ) (s : CNF n) (c : Clausula n) (G : Finset (Fin n))
    (v : Cells G) : ℝ :=
  let M := pin G (extendCell G v)
  readReal t s M + (Real.exp (-t) - 1) * readReal t s (miss M c)
```

**theorem** `Codex.PersistentQueries.two_queries_are_push` (proof elided · prova elidida)

```lean
theorem two_queries_are_push (t : ℝ) (s : CNF n) (c : Clausula n) (G : Finset (Fin n)) :
    nextView t s c G = view t (push s c) G := …
```

**theorem** `Codex.PersistentQueries.transition_by_query` (proof elided · prova elidida)

> Para cada corte legal, consultar o novo estado e avançar a tabela dão a mesma
> função em todas as células da nova interface.

```lean
theorem transition_by_query (φ : CNF n) (t : ℝ) (j : ℕ) (hj : j < φ.length) :
    nextView t (state φ j) (φ.get ⟨j,hj⟩) (fronteira φ (j+1)) =
      advanceTable (fronteira φ j) (fronteira φ (j+1)) (φ.get ⟨j,hj⟩) t
        (view t (state φ j) (fronteira φ j)) := …
```

