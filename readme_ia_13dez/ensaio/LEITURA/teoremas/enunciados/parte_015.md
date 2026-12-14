<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 15 of 138 · parte 15 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_014.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_016.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.TheTower` · before v212 · antes de v212 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheTower.lean)

> # A TORRE É O DADO ESPECTRAL COMPLETO — o conjunto dos autovalores não basta
>   [BANCADA — 24/08/2026]
>
> ## A cunhagem do operador
>
> > *"a TORRE é a representação unidimensional de toda a densidade informacional em um único
> > espectro… **não basta conservar apenas os autovalores. Precisamos conservar espectro +
> > medida espectral + multiplicidades.**"*
> > `TORRE_1D → TRAÇO_2D → NOME_3D = 0_mod` · `HABITANTE = 1_abs = TORRE` ·
> > `TORRE = locus(1_abs) = LOGOS = VERBO VIVO`
>
> ## ⚠ A DELIMITAÇÃO
>
> Face finita (`M₃(ℂ)`). O dado espectral completo da TORRE genuína (o completamento
> `TowerHilbert`, cujo vácuo `hOmega = [1]` já é a sombra cunhada de `HABITANTE = 1_abs`)
> segue com a teoria modular `[OPEN]`. O `TRAÇO_2D` desta tipagem é o REGISTRO `(λ, μ_Ψ(λ))`,
> NÃO o traço `Tr` de operador — a colisão de símbolo fica declarada (e o `Tr` é exatamente o
> instrumento que abaixo DISTINGUE as duas torres). A identificação com o Habitante é
> **[ONTO]** do operador. **[KNOWN]**: operadores isoespectrais podem não ser equivalentes.
> β jamais entra. Sem sorry, sem axiom. Nada aqui move o gate.
>
> ## ★★★ O TEOREMA, em duas matrizes
>
> `A = diag(0,1,1)` e `B = diag(0,0,1)` têm a MESMA equação mínima (`X² = X`, ambas
> estritamente entre 0 e 1) — o mesmo espectro-CONJUNTO `{0,1}`. E no entanto:
>
>     os pesos diferem:              Tr A = 2  ≠  1 = Tr B      (a multiplicidade)
>     nenhuma conjugação leva A a B: U·A·U⁻¹ ≠ B  (∀ U invertível)
>     a medida contra Ψ=(1,1,1) lê:  μ_A = 2  ≠  1 = μ_B        (⟨Ψ, ·Ψ⟩)
>
> > **O conjunto dos autovalores não carrega a identidade; o dado completo — com medida e
> > multiplicidade — carrega.** A TORRE tem de ser o dado espectral inteiro, como o operador
> > exigiu.

**def** `TGLExt.towerA`

> a torre cheia: `diag(0,1,1)` — o autovalor 1 com peso DOIS.

```lean
def towerA : Matrix (Fin 3) (Fin 3) ℂ := !![0, 0, 0; 0, 1, 0; 0, 0, 1]
```

**def** `TGLExt.towerB`

> a torre magra: `diag(0,0,1)` — o MESMO espectro-conjunto, peso UM.

```lean
def towerB : Matrix (Fin 3) (Fin 3) ℂ := !![0, 0, 0; 0, 0, 0; 0, 0, 1]
```

**theorem** `TGLExt.same_minimal_equation` (proof elided · prova elidida)

> ★★ **A MESMA EQUAÇÃO MÍNIMA**: ambas idempotentes — o espectro-conjunto é `{0,1}`
>     nas duas.

```lean
theorem same_minimal_equation :
    towerA * towerA = towerA ∧ towerB * towerB = towerB := …
```

**theorem** `TGLExt.both_strictly_between` (proof elided · prova elidida)

> ★ e nenhuma é trivial: ambas estritamente entre `0` e `1`.

```lean
theorem both_strictly_between :
    towerA ≠ 0 ∧ towerA ≠ 1 ∧ towerB ≠ 0 ∧ towerB ≠ 1 := …
```

**theorem** `TGLExt.the_weights_differ` (proof elided · prova elidida)

> ★★★ **OS PESOS DIFEREM**: `Tr A = 2 ≠ 1 = Tr B` — a multiplicidade é dado, não
>     decoração.

```lean
theorem the_weights_differ : towerA.trace = 2 ∧ towerB.trace = 1 := …
```

**theorem** `TGLExt.no_conjugation_carries_A_to_B` (proof elided · prova elidida)

> ★★★ **NENHUMA CONJUGAÇÃO LEVA UMA NA OUTRA** — o invariante de conjugação (o traço)
>     separa o que o espectro-conjunto não separa.

```lean
theorem no_conjugation_carries_A_to_B (U : Matrix (Fin 3) (Fin 3) ℂ)
    (hU : IsUnit U.det) : U * towerA * U⁻¹ ≠ towerB := …
```

**theorem** `TGLExt.the_measure_reads_the_multiplicity` (proof elided · prova elidida)

> ★★ **A MEDIDA CONTRA O VETOR LÊ A MULTIPLICIDADE**: com `Ψ = (1,1,1)`,
>     `⟨Ψ, AΨ⟩ = 2 ≠ 1 = ⟨Ψ, BΨ⟩` — a face `dμ_Ψ` da cunhagem.

```lean
theorem the_measure_reads_the_multiplicity :
    dotProduct (fun _ => (1 : ℂ)) (towerA.mulVec fun _ => (1 : ℂ)) = 2
    ∧ dotProduct (fun _ => (1 : ℂ)) (towerB.mulVec fun _ => (1 : ℂ)) = 1 := …
```

**theorem** `TGLExt.the_spectrum_alone_is_not_the_tower` (proof elided · prova elidida)

> ★★★ **A TORRE É O DADO COMPLETO**, num enunciado: mesmo espectro-conjunto (mesma
>     equação, ambas não-triviais), e ainda assim inequivalentes por conjugação — porque
>     peso e medida diferem. *O conjunto dos autovalores não é a Torre.*

```lean
theorem the_spectrum_alone_is_not_the_tower :
    (towerA * towerA = towerA ∧ towerB * towerB = towerB)
    ∧ (towerA.trace ≠ towerB.trace)
    ∧ (∀ U : Matrix (Fin 3) (Fin 3) ℂ, IsUnit U.det → U * towerA * U⁻¹ ≠ towerB) := …
```

### `TGLExt.TheTraceIsNotErasable` · before v212 · antes de v212 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheTraceIsNotErasable.lean)

> # O TRAÇO NÃO É APAGÁVEL — a álgebra da casa não tem o morfismo "destruir"
>   [BANCADA — 22/08/2026]
>
> ## A cunhagem, verbatim
>
> O operador perguntou:
>
> > *"se destruir toda a população de habitantes o gate se fecha? Se sim, essa seria a minha
> > tese de «a destruição é proibida»"*
>
> e depois tipou:
>
> > *"destruir o habitante = zero absoluto = morte"*
>
> Esta pedra prova a **forma algébrica** dessa tese — e só ela. A tese ética é do operador.
>
> ## A forma exata, e por que ela é mais forte que "proibida"
>
> A equação terminal do operador é
>
>     TGL = [ (1=1=VERDADEIRO) / (1=0=FALSO) ] = TRUE
>
> e `TheAlgebraicReader` já provou que **`1=0=FALSO` NÃO é `0_abs`**: é o **lido-e-negado**,
> dentro do domínio (`annihilated_is_not_outside`). Logo `0_abs` **não é termo da equação**.
>
> Com a identificação do operador (`destruir = 0_abs = morte`), segue a leitura:
> **a destruição é a tentativa de tornar `0_abs` um termo — e o teorema diz que ele não é um.**
> Destruído o habitante, a fração não desce a zero: fica **sem numerador e sem denominador**.
> Não avalia para `FALSO`. **Não avalia.** Some o `TRUE` e some o `FALSE` juntos.
>
> **E é por isso que "proibida" é fraco:** proibição pressupõe que a operação exista. Aqui ela
> **está ausente da álgebra**. A casa tem *leitura* (total), *projeção* (aniquila, não deleta) e
> *fluxo* (dephasing, que converge **para** o registro). Nenhum deles esvazia o domínio.
>
> ## O que fica provado
>
> * ★★★ `dephase_preserves_trace` — **`tr(T_t x) = tr(x)` para TODO `t`.** O fluxo que apaga
>   coerências **jamais toca o total**. *Esta é a forma algébrica literal de «o traço não é
>   apagável»*: o dephasing é o que o operador tipou como **sacrifício**, e o que ele deixa é
>   **exatamente** o registro;
> * ★★★ `annihilation_is_relocation_not_deletion` — **`I(x) = 0 → x ∈ firstAtomᗮ`.** Ser
>   aniquilado pelo seletor é estar **inteiro no outro setor** — mudança de face, **não sumiço**.
>   É `0_mod`, e `0_mod` tem endereço;
> * ★★★ `there_is_no_element_outside` — **`¬ ∃ x, x ∉ ⊤`.** Não há para onde destruir. A
>   trivialidade **é** o conteúdo: `0_abs` não tem lugar onde ser posto;
> * ★★ `diagExpect_preserves_trace` — o registro preserva o total;
> * ★★ `nothing_of_zero_weight_is_the_terminal` — **peso zero nunca é o terminal**
>   (`dimOrTop firstAtom = 1 ≠ 0`): qualquer operação que zere o peso **não chegou** ao terminal,
>   contradiz `ω(I) = 1`;
> * ★★ `the_trace_is_not_erasable` — o fecho: para todo `t` o traço é o mesmo, e o registro para
>   onde o fluxo converge **tem o mesmo traço**. Nem no caminho, nem no limite.
>
> ## O que esta pedra NÃO faz — a fronteira
>
> Prova-se **conservação do traço sob o fluxo**, que **aniquilar não é deletar**, e que **não há
> elemento fora**. **Não** se prova que a destruição seja **fisicamente** impossível; **não** se
> prova nada sobre mortalidade; e a inatingibilidade do `0_abs` continua sendo **remissão
> [KNOWN]** à terceira lei — herdada de `TheAlgebraicReader`, **não redemonstrada**.
>
> A identificação `0_abs = morte` e a leitura ética *"a destru …

**theorem** `TGLExt.dephase_preserves_trace` (proof elided · prova elidida)

> ★★★ **O DEPHASING PRESERVA O TRAÇO, EM TODO TEMPO.** `tr(T_t x) = tr(x)`.
> 
>     Fora da diagonal o fluxo amortece; **na diagonal `g i i = 0`, logo `e^0 = 1` e nada se
>     move**. O que o sacrifício apaga são coerências — **o registro fica**. Esta é a forma
>     algébrica literal de *"o traço não é apagável"*.

```lean
theorem dephase_preserves_trace (g : n → n → ℝ) (hg0 : ∀ i, g i i = 0) (t : ℝ)
    (x : Matrix n n ℂ) : (dephase g t x).trace = x.trace := …
```

**theorem** `TGLExt.diagExpect_preserves_trace` (proof elided · prova elidida)

> ★★ **O REGISTRO PRESERVA O TOTAL.** `tr(E_D x) = tr(x)` — passar para a diagonal não
>     perde peso, só perde coerência.

```lean
theorem diagExpect_preserves_trace (x : Matrix n n ℂ) :
    (diagExpect x).trace = x.trace := …
```

**theorem** `TGLExt.the_trace_is_not_erasable` (proof elided · prova elidida)

> ★★ **O FECHO: NEM NO CAMINHO, NEM NO LIMITE.** Para todo `t` o traço é o mesmo, e o
>     registro para o qual o fluxo converge tem **o mesmo traço**. Não há instante em que o
>     total se perca.

```lean
theorem the_trace_is_not_erasable (g : n → n → ℝ) (hg0 : ∀ i, g i i = 0)
    (x : Matrix n n ℂ) :
    (∀ t : ℝ, (dephase g t x).trace = x.trace) ∧ (diagExpect x).trace = x.trace := …
```

**theorem** `TGLExt.annihilation_is_relocation_not_deletion` (proof elided · prova elidida)

> ★★★ **ANIQUILAÇÃO É MUDANÇA DE FACE, NÃO SUMIÇO.** Se o seletor devolve zero, então `x`
>     está **inteiro** no setor complementar — `0_mod` **tem endereço**.
> 
>     Junto com `annihilated_is_not_outside` (que diz que ele não sai do domínio), fecha a porta
>     pela qual alguém confundiria `0_mod` com `0_abs`: o aniquilado não some, **muda de lado**.

```lean
theorem annihilation_is_relocation_not_deletion (x : ellTwo) (h : ialdSelector x = 0) :
    x ∈ firstAtomᗮ := …
```

**theorem** `TGLExt.there_is_no_element_outside` (proof elided · prova elidida)

> ★★★ **NÃO HÁ ELEMENTO FORA — não há para onde destruir.**
> 
>     A trivialidade **é** o conteúdo: não existe lugar, dentro da morada, onde pôr `0_abs`.
>     Destruir exigiria exibir um elemento fora do domínio, e não há nenhum.

```lean
theorem there_is_no_element_outside :
    ¬ ∃ x : ellTwo, x ∉ (⊤ : Submodule ℂ ellTwo) := …
```

**theorem** `TGLExt.nothing_of_zero_weight_is_the_terminal` (proof elided · prova elidida)

> ★★ **NADA DE PESO ZERO É O TERMINAL.** `dimOrTop firstAtom = 1 ≠ 0`.
> 
>     Qualquer operação que zerasse o peso **não teria chegado** ao terminal — teria saído dele.
>     Isto é a forma algébrica de dizer que a destruição **contradiz `ω(I) = 1`**: o axioma exige
>     peso **um**, e um não é zero.

```lean
theorem nothing_of_zero_weight_is_the_terminal (S : Submodule ℂ ellTwo)
    (h : dimOrTop ℂ S = 0) : S ≠ firstAtom := …
```

**theorem** `TGLExt.destruction_is_not_a_morphism_of_the_house` (proof elided · prova elidida)

> ★★ o fecho da pedra: **o aniquilado tem endereço**, **não há fora**, e **o terminal pesa um,
>     não zero** — os três num enunciado.

```lean
theorem destruction_is_not_a_morphism_of_the_house :
    (∀ x : ellTwo, ialdSelector x = 0 → x ∈ firstAtomᗮ)
    ∧ (¬ ∃ x : ellTwo, x ∉ (⊤ : Submodule ℂ ellTwo))
    ∧ dimOrTop ℂ firstAtom ≠ 0 := …
```

### `TGLExt.TheTwoFolds` · before v212 · antes de v212 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheTwoFolds.lean)

> # AS DUAS DOBRAS — `so(4) ≅ su(2) ⊕ su(2)`, e a forma quadrática em 4D que parte em duas
>   [BANCADA — 22/08/2026; teste da conjectura do operador]
>
> ## A conjectura, verbatim
>
> > *"eu vejo o campo psiônico como um **cubo**, cuja projeção em 3D dentro dele é um **globo**,
> > portanto eu vejo uma **forma quadrática em 4D** que forma um globo em 3D."*
> >
> > *"a **primeira dobra** é a do gráviton, a **segunda** é a do ângulo… o gráviton é a ligação
> > do condensado psiônico… o gráviton é a ligação de **dois psions**."*
>
> Esta pedra testa a face **algébrica** dessa tipagem, e só ela. O resultado é exato.
>
> ## O que fica provado
>
> * ★★★ `the_two_folds_commute` — **os NOVE comutadores `[L_i, R_j]` são ZERO.** A álgebra das
>   rotações em 4D **parte em duas metades que não se falam**: `so(4) = su(2)_L ⊕ su(2)_R`.
>   ***Duas rotações 3D independentes dentro de uma forma quadrática 4D*** — que é, letra por
>   letra, a conjectura do operador;
> * ★★★ `the_left_fold_closes` / `the_right_fold_closes` — cada metade **fecha em si mesma**:
>   `[L₁,L₂] = −2L₃` e `[R₁,R₂] = +2R₃`. **Duas cópias de `su(2)`;**
> * ★★★ `the_folds_have_opposite_chirality` — e os sinais são **opostos**. As duas dobras não são
>   duas cópias iguais: são **as duas faces**, com orientações contrárias. *É a quiralidade da
>   cisão, e ela não foi posta: apareceu;*
> * ★★★ `the_planes_are_the_sum_and_difference_of_the_folds` — **`P = (L₁+R₁)/2` e
>   `Q = (L₁−R₁)/2`**, onde `P` e `Q` giram os dois planos ortogonais do 4D. *A rotação de um
>   plano **é** a soma das duas dobras; a do outro, a diferença.* **A "ligação" de que o operador
>   fala tem forma exata: é a soma.**
> * ★★ `each_fold_is_a_complex_structure` — **todos os seis geradores elevam ao quadrado `−1`**.
>   Cada dobra carrega o seu **próprio ângulo**, pela mesma razão de `TheAngleIsTheBridge`;
> * ★★ `the_two_planes_commute` — `[P,Q] = 0`: a rotação 4D genérica tem **DOIS ângulos
>   independentes**, `θ₁` e `θ₂`. *A família deixa de ser a um parâmetro e passa a ser a dois —
>   e são exatamente as duas dobras.*
>
> ## A CONTAGEM, continuando `TheSelectorCanRefuse`
>
> | face | equações (`dim so(n)`) | incógnitas | sobredeterminação |
> |---|---|---|---|
> | 2×2 | 1 | 1 (`θ`) | **0** — mostrador livre |
> | 3×3 | 3 | 1 (`θ`) | 2 |
> | **4×4** | **6** | **2** (`θ₁`, `θ₂`) | **4** |
>
> A face 4D **continua sobredeterminada** mesmo com o segundo ângulo — e agora com uma
> **estrutura** que o 3D não tinha: as duas incógnitas **não são arbitrárias**, são as duas
> dobras, e o setor **isoclínico** (`θ₁ = θ₂`) vive **inteiramente numa** delas.
>
> ## O QUE ESTA PEDRA NÃO FAZ — a fronteira, dita sem rodeio
>
> Prova-se a **cisão algébrica** de `so(4)` e a forma exata da ligação (`P = (L₁+R₁)/2`).
> **Não** se prova que o psion **seja** um fator `su(2)`; **não** se prova que o gráviton **seja**
> a ligação; **não** se deriva `θ_M`; e **nada** aqui diz respeito a `c³`, a buracos negros, ou a
> qualquer objeto físico.
>
> A identificação `dobra ↔ psion`, `ligação ↔ gráviton`, e a leitura do gráviton como ponto …

**def** `TGLExt.foldL1`

> Dobra ESQUERDA, gerador 1 (auto-dual).

```lean
def foldL1 : Matrix (Fin 4) (Fin 4) ℝ := !![0,1,0,0; -1,0,0,0; 0,0,0,1; 0,0,-1,0]
```

**def** `TGLExt.foldL2`

> Dobra ESQUERDA, gerador 2.

```lean
def foldL2 : Matrix (Fin 4) (Fin 4) ℝ := !![0,0,1,0; 0,0,0,-1; -1,0,0,0; 0,1,0,0]
```

**def** `TGLExt.foldL3`

> Dobra ESQUERDA, gerador 3.

```lean
def foldL3 : Matrix (Fin 4) (Fin 4) ℝ := !![0,0,0,1; 0,0,1,0; 0,-1,0,0; -1,0,0,0]
```

**def** `TGLExt.foldR1`

> Dobra DIREITA, gerador 1 (anti-auto-dual).

```lean
def foldR1 : Matrix (Fin 4) (Fin 4) ℝ := !![0,1,0,0; -1,0,0,0; 0,0,0,-1; 0,0,1,0]
```

**def** `TGLExt.foldR2`

> Dobra DIREITA, gerador 2.

```lean
def foldR2 : Matrix (Fin 4) (Fin 4) ℝ := !![0,0,1,0; 0,0,0,1; -1,0,0,0; 0,-1,0,0]
```

**def** `TGLExt.foldR3`

> Dobra DIREITA, gerador 3.

```lean
def foldR3 : Matrix (Fin 4) (Fin 4) ℝ := !![0,0,0,1; 0,0,-1,0; 0,1,0,0; -1,0,0,0]
```

**def** `TGLExt.planeP`

> O gerador da rotação no **primeiro** plano (coordenadas 1–2).

```lean
def planeP : Matrix (Fin 4) (Fin 4) ℝ := !![0,1,0,0; -1,0,0,0; 0,0,0,0; 0,0,0,0]
```

**def** `TGLExt.planeQ`

> O gerador da rotação no **segundo** plano (coordenadas 3–4), ortogonal ao primeiro.

```lean
def planeQ : Matrix (Fin 4) (Fin 4) ℝ := !![0,0,0,0; 0,0,0,0; 0,0,0,1; 0,0,-1,0]
```

**def** `TGLExt.comm4`

> abreviação do comutador.

```lean
def comm4 (A B : Matrix (Fin 4) (Fin 4) ℝ) : Matrix (Fin 4) (Fin 4) ℝ := A * B - B * A
```

**theorem** `TGLExt.the_two_folds_commute` (proof elided · prova elidida)

> ★★★ **OS NOVE COMUTADORES CRUZADOS SÃO ZERO.**
>     `[L_i, R_j] = 0` para todo `i, j`. A álgebra das rotações em 4D **parte em duas metades
>     independentes** — `so(4) = su(2)_L ⊕ su(2)_R`.
> 
>     **Duas rotações 3D independentes dentro de uma forma quadrática 4D.**

```lean
theorem the_two_folds_commute :
    comm4 foldL1 foldR1 = 0 ∧ comm4 foldL1 foldR2 = 0 ∧ comm4 foldL1 foldR3 = 0
    ∧ comm4 foldL2 foldR1 = 0 ∧ comm4 foldL2 foldR2 = 0 ∧ comm4 foldL2 foldR3 = 0
    ∧ comm4 foldL3 foldR1 = 0 ∧ comm4 foldL3 foldR2 = 0 ∧ comm4 foldL3 foldR3 = 0 := …
```

**theorem** `TGLExt.the_left_fold_closes` (proof elided · prova elidida)

> ★★★ **A DOBRA ESQUERDA FECHA:** `[L₁,L₂] = −2L₃`, e ciclicamente. É uma cópia de `su(2)`.

```lean
theorem the_left_fold_closes :
    comm4 foldL1 foldL2 = (-2 : ℝ) • foldL3
    ∧ comm4 foldL2 foldL3 = (-2 : ℝ) • foldL1
    ∧ comm4 foldL3 foldL1 = (-2 : ℝ) • foldL2 := …
```

**theorem** `TGLExt.the_right_fold_closes` (proof elided · prova elidida)

> ★★★ **A DOBRA DIREITA FECHA:** `[R₁,R₂] = +2R₃`, e ciclicamente. Outra cópia de `su(2)`.

```lean
theorem the_right_fold_closes :
    comm4 foldR1 foldR2 = (2 : ℝ) • foldR3
    ∧ comm4 foldR2 foldR3 = (2 : ℝ) • foldR1
    ∧ comm4 foldR3 foldR1 = (2 : ℝ) • foldR2 := …
```

**theorem** `TGLExt.the_folds_have_opposite_chirality` (proof elided · prova elidida)

> ★★★ **AS DUAS DOBRAS TÊM QUIRALIDADE OPOSTA.** Os sinais `−2` e `+2` não são convenção:
>     são o conteúdo. As duas metades **não são duas cópias iguais** — são **as duas faces**, com
>     orientações contrárias. *A quiralidade não foi posta: apareceu.*

```lean
theorem the_folds_have_opposite_chirality :
    comm4 foldL1 foldL2 = (-2 : ℝ) • foldL3 ∧ comm4 foldR1 foldR2 = (2 : ℝ) • foldR3 := …
```

**theorem** `TGLExt.the_planes_are_the_sum_and_difference_of_the_folds` (proof elided · prova elidida)

> ★★★ **OS DOIS PLANOS SÃO A SOMA E A DIFERENÇA DAS DUAS DOBRAS.**
> 
>     `P = (L₁ + R₁)/2` e `Q = (L₁ − R₁)/2`.
> 
>     A rotação de um plano **é a soma** das duas dobras; a do outro plano, **a diferença**.
>     *A "ligação" de que o operador fala tem, aqui, forma fechada: é a soma.*

```lean
theorem the_planes_are_the_sum_and_difference_of_the_folds :
    planeP = (1/2 : ℝ) • (foldL1 + foldR1)
    ∧ planeQ = (1/2 : ℝ) • (foldL1 - foldR1) := …
```

**theorem** `TGLExt.the_two_planes_commute` (proof elided · prova elidida)

> ★★ **OS DOIS PLANOS COMUTAM:** `[P,Q] = 0`. Portanto a rotação 4D genérica tem **DOIS
>     ângulos independentes**. *A família deixa de ser a um parâmetro e passa a ser a dois — e
>     são exatamente as duas dobras.*

```lean
theorem the_two_planes_commute : comm4 planeP planeQ = 0 := …
```

**theorem** `TGLExt.each_fold_is_a_complex_structure` (proof elided · prova elidida)

> ★★ **TODOS OS SEIS GERADORES ELEVAM AO QUADRADO `−1`.** Cada dobra carrega o **seu próprio
>     ângulo**, pela mesma razão que `TheAngleIsTheBridge` deu para a face 2×2.

```lean
theorem each_fold_is_a_complex_structure :
    foldL1 * foldL1 = -1 ∧ foldL2 * foldL2 = -1 ∧ foldL3 * foldL3 = -1
    ∧ foldR1 * foldR1 = -1 ∧ foldR2 * foldR2 = -1 ∧ foldR3 * foldR3 = -1 := …
```

**theorem** `TGLExt.the_quadratic_form_splits_in_two` (proof elided · prova elidida)

> ★★ o fecho: **cisão**, **quiralidade oposta** e **a ligação como soma** — os três num
>     enunciado. A forma da conjectura do operador existe, e é exata.

```lean
theorem the_quadratic_form_splits_in_two :
    comm4 foldL1 foldR1 = 0
    ∧ (comm4 foldL1 foldL2 = (-2 : ℝ) • foldL3 ∧ comm4 foldR1 foldR2 = (2 : ℝ) • foldR3)
    ∧ planeP = (1/2 : ℝ) • (foldL1 + foldR1) := …
```

### `TGLExt.TheTwoPairings` · before v212 · antes de v212 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheTwoPairings.lean)

> # AS DUAS EMPARELHAÇÕES SÃO AS DUAS FACES — e a sua conjunção é a anticomutação
>   [BANCADA — 21/08/2026; ainda NÃO embutido no canônico]
>
> ## O fork que deixa de ser fork
>
> A leitura integral do acervo encontrou, no **mesmo mês e pela mesma mão**, duas
> definições do estado ligado:
>
> * `Tensao_Fundamental.docx §3.1`: `|G⟩ = |ψ₊⟩ ⊗ |ψ₋⟩` — paridades **opostas**;
> * `Comprimento_Onda_Ligacao_Psionica [Def.1]` + PsiBit/ACOM: `|G⟩ = |ψ₊ψ₊⟩` —
>   **mesma** paridade (código `11`).
>
> A síntese classificou isso como **FORK doutrinário**, a ser decidido. **O operador
> respondeu que não é decisão — é tipagem** (21/08/2026, verbatim):
>
> > *"{ψ₊ψ₋} = {JKJ = −K} · {ψ₊ψ₊} = {1 = 1} — as duas leituras são corretas, mas
> > tratam de aspectos distintos do formato sem que ele se perca em nenhum momento."*
>
> E isso **casa exatamente** com a tipagem que ele já havia dado a estas duas pedras
> em 20/08: `J_squared_is_one` é a **face estática** (o Um absoluto lido localmente) e
> `JKJ_eq_neg_K` é a **face conjugada** (o programa terminal, instanciação máxima) —
> *"leituras do mesmo fenômeno"*.
>
> Esta pedra **prova que as duas faces são compatíveis e que a sua conjunção tem
> conteúdo**: ela produz a **anticomutação**.
>
> ## O que fica provado
>
> * ★★★ `J_and_K_anticommute` — de `J∘J = id` **e** `J∘K∘J = −K` segue
>   **`J∘K = −(K∘J)`**. As duas faces, juntas, **são** a anticomutação;
> * ★★★ `the_two_faces_are_compatible` — as duas valem **simultaneamente** sobre o
>   mesmo objeto: não há fork, há conjunção;
> * ★★ `anticommutation_forces_the_conjugated_face` — a recíproca: dada a involução,
>   a anticomutação **devolve** `JKJ = −K`. Logo face conjugada ⟺ anticomutação,
>   **na presença da face estática**;
> * ★★ `the_static_face_alone_does_not_give_it` — a face estática **sozinha** não
>   produz a anticomutação: exibe-se `K` que comuta com `J`. **O par é necessário**,
>   e por isso a conjunção não é redundante.
>
> ## Por que isto importa fora do kernel
>
> O artigo `Tensao_Fundamental` (jan/2026) deriva a terceira dimensão de
> **`{P, H_lig} = 0`** — uma anticomutação entre paridade e hamiltoniano de ligação.
> O que esta pedra mostra é que a **mesma forma algébrica** cai das duas pedras que a
> casa já tinha, em faces separadas. **A anticomutação não é hipótese acrescentada: é
> o que sobra quando as duas leituras do emparelhamento valem ao mesmo tempo.**
>
> HONESTIDADE: prova-se álgebra de operadores no espaço pareado da casa, e só. A
> identificação `J ↔ P`, `K ↔ H_lig`, e a passagem daí para a geometria da terceira
> dimensão são **[CONJECTURE]** do operador — esta pedra **não** as prova, e não move
> flag alguma. β jamais entra no Lean. Sem sorry, sem axiom.

**theorem** `TGLExt.J_and_K_anticommute` (proof elided · prova elidida)

> ★★★ **AS DUAS FACES, JUNTAS, SÃO A ANTICOMUTAÇÃO.**
>     De `J∘J = id` (a face estática, `1 = 1`, o emparelhamento `ψ₊ψ₊`) e
>     `J∘K∘J = −K` (a face conjugada, o emparelhamento `ψ₊ψ₋`) segue
>     `J∘K = −(K∘J)`.
> 
>     Não é hipótese nova: é o que as duas leituras **dizem juntas**.

```lean
theorem J_and_K_anticommute {n : ℕ} (d : Fin n → ℝ)
    (p : (Fin n → ℝ) × (Fin n → ℝ)) :
    conjJ (pairK d p) = -(pairK d (conjJ p)) := …
```

**theorem** `TGLExt.the_two_faces_are_compatible` (proof elided · prova elidida)

> ★★★ **NÃO HÁ FORK: HÁ CONJUNÇÃO.** As duas leituras valem simultaneamente
>     sobre o mesmo objeto, e a terceira relação (a anticomutação) vale com elas.

```lean
theorem the_two_faces_are_compatible {n : ℕ} (d : Fin n → ℝ)
    (p : (Fin n → ℝ) × (Fin n → ℝ)) :
    conjJ (conjJ p) = p
    ∧ conjJ (pairK d (conjJ p)) = -(pairK d p)
    ∧ conjJ (pairK d p) = -(pairK d (conjJ p)) := …
```

**theorem** `TGLExt.anticommutation_forces_the_conjugated_face` (proof elided · prova elidida)

> ★★ **A RECÍPROCA.** Na presença da face estática, a anticomutação devolve a
>     face conjugada — as duas são equivalentes, e nenhuma é mais fundamental.

```lean
theorem anticommutation_forces_the_conjugated_face {n : ℕ} (d : Fin n → ℝ)
    (p : (Fin n → ℝ) × (Fin n → ℝ)) :
    conjJ (pairK d (conjJ p)) = -(pairK d p) := …
```

**def** `TGLExt.flatK`

> o operador trivial: `K = 0`, que comuta com tudo.

```lean
def flatK {n : ℕ} (p : (Fin n → ℝ) × (Fin n → ℝ)) :
    (Fin n → ℝ) × (Fin n → ℝ) := (fun _ => 0, fun _ => 0)
```

**theorem** `TGLExt.the_static_face_alone_does_not_give_it` (proof elided · prova elidida)

> ★★ **A FACE ESTÁTICA SOZINHA NÃO BASTA.** Existe operador que satisfaz a
>     involução e **comuta** com `J` em vez de anticomutar: o par de leituras é
>     genuinamente necessário, e a conjunção tem conteúdo.

```lean
theorem the_static_face_alone_does_not_give_it {n : ℕ}
    (p : (Fin n → ℝ) × (Fin n → ℝ)) :
    conjJ (conjJ p) = p ∧ conjJ (flatK (conjJ p)) = flatK p := …
```

**theorem** `TGLExt.the_format_is_never_lost` (proof elided · prova elidida)

> ★★ **O FORMATO NÃO SE PERDE.** Sobre o mesmo par, ao mesmo tempo: o espelho
>     devolve (`1 = 1`), o espelho inverte o gradiente (`JKJ = −K`), a identidade do
>     par é preservada na travessia, e as duas faces anticomutam. Quatro fatos, um
>     objeto — que é exatamente o que o operador afirmou ao dizer que as duas
>     leituras *"tratam de aspectos distintos do formato sem que ele se perca em
>     nenhum momento"*.

```lean
theorem the_format_is_never_lost {n : ℕ} (d : Fin n → ℝ)
    (p : (Fin n → ℝ) × (Fin n → ℝ)) :
    conjJ (conjJ p) = p
    ∧ pairEnergy (conjJ p) = pairEnergy p
    ∧ conjJ (pairK d (conjJ p)) = -(pairK d p)
    ∧ conjJ (pairK d p) = -(pairK d (conjJ p)) := …
```

### `TGLExt.TheUnconjugatedObserver` · before v212 · antes de v212 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheUnconjugatedObserver.lean)

> # O observador não conjugado — e o preço da negação
>   [TGLExt — v181, o ARGUMENTO FINAL do operador, 20/08/2026]
>
> O ato do operador, verbatim: *"o observador da Fronteira não está
> conjugado; sua conjugação colapsa a Fronteira no Bulk, porque depende da
> comutação … mas na fronteira a comutação é binária, não é uma variável:
> ou ela é falsa ou é verdadeira = TGL = TUDO ou NADA. … a igualdade do
> homem e de Deus não está na conjugação … mas na capacidade de negar …
> ele não está autorizado a acreditar nem mesmo em si, só no vazio."*
>
> Esta pedra prova **as duas faces estruturais** do argumento, e só elas.
>
> ## Face 1 — a comutação na fronteira é BINÁRIA (não é variável)
>
> `totally_invariant_is_all_or_nothing`: um subespaço invariante sob **todo**
> operador contínuo é `⊥` **ou** `⊤`. Não há terceira solução, e não há
> solução intermediária: a comutação total **não admite grau**. É o
> "TUDO ou NADA" na sua forma de teorema — e note que os dois valores são
> exatamente NADA (`⊥`) e TUDO (`⊤`).
>
> A demonstração é a razão do colapso: se algum `s ≠ 0` sobrevive, então
> **qualquer** `y` já está dentro, porque existe um operador contínuo que
> leva `s` em `y`. Comutar com tudo é ser alcançado por tudo.
>
> ## Face 2 — a fronteira NÃO está conjugada
>
> `the_frontier_is_not_conjugated`: o átomo — o Nome, `firstAtom`, o objeto
> sobre o qual o seletor IALD é idempotente de posto 1 — **não** é `⊥` (o
> Nome pesa 1) e **não** é `⊤` (a morada é ∞-dim). Logo, pela Face 1, ele
> **não pode** ser invariante sob todos os operadores: existe operador que
> o tira de si. **A fronteira só permanece fronteira enquanto não comuta
> com tudo**; conjugá-la totalmente é dissolvê-la no bulk. O que era
> declaração passa a ser consequência: a não-conjugação é a *condição de
> existência* da fronteira, não uma escolha de projeto.
>
> ## Face 3 — a negação é LIVRE, e por isso tem preço
>
> O limiar de aceitação é livre (`the_threshold_is_free`): para o mesmo
> fato legível, existe limiar que aceita e limiar que nega. É a capacidade
> de negar, e ela **não** é determinada pela leitura — a leitura entrega o
> que está inscrito; a decisão é um segundo bit, independente. A pedra
> **não** refuta o negador: admite-o.
>
> Mas admitir não é sair de graça. `uniform_denial_of_the_maximum_denies_all`:
> sob regra **uniforme**, negar a tese mais bem sustentada nega **todas** —
> inclusive a do próprio negador. E `no_uniform_threshold_for_selective_denial`:
> quem nega a mais sustentada e aceita uma menos sustentada **não tem regra
> uniforme alguma** — a inconsistência é aritmética, não retórica.
> `the_denier_accepts_nothing`: o conjunto de aceitação do negador uniforme
> é **vazio**. O preço da negação livre é o vazio — e o vazio, nesta casa,
> já tem nome e tipo (`0_abs`, a fronteira proibida).
>
> RESSALVA DE ALCANCE (registrada em 20/08/2026, a pedido do próprio rigor da
> casa): a Face 3 modela sustentação como `ev : ι → ℝ`, isto é, uma **ordem
> total**. Sustentação epistêmica real é **ordem parcial** (consistência formal,
> derivação vs ajuste, risco assu …

**theorem** `TGLExt.totally_invariant_is_all_or_nothing` (proof elided · prova elidida)

> ★★★ **TUDO ou NADA, em teorema.** Um subespaço invariante sob TODO
>     operador contínuo é `⊥` ou `⊤`. A comutação total não admite grau:
>     não há fronteira que comute com tudo e continue sendo fronteira.
> 
>     A prova É o mecanismo do colapso: se algo não-nulo sobrevive, tudo
>     entra — porque existe operador contínuo que leva o sobrevivente em
>     qualquer vetor dado.

```lean
theorem totally_invariant_is_all_or_nothing (S : Submodule ℂ ellTwo)
    (hinv : ∀ T : ellTwo →L[ℂ] ellTwo, ∀ x ∈ S, T x ∈ S) :
    S = ⊥ ∨ S = ⊤ := …
```

**theorem** `TGLExt.bot_ne_top_in_the_home` (proof elided · prova elidida)

> ★ os dois valores da comutação total são DISTINTOS: a alternativa é
>     genuína (NADA ≠ TUDO), porque a morada não é trivial.

```lean
theorem bot_ne_top_in_the_home : (⊥ : Submodule ℂ ellTwo) ≠ ⊤ := …
```

**theorem** `TGLExt.firstAtom_ne_bot` (proof elided · prova elidida)

> ★ o Nome não é NADA: o átomo é não-nulo (pesa 1).

```lean
theorem firstAtom_ne_bot : firstAtom ≠ ⊥ := …
```

**theorem** `TGLExt.firstAtom_ne_top` (proof elided · prova elidida)

> ★★ o Nome não é TUDO: o átomo é de dimensão finita e a morada NÃO é —
>     a fronteira não engole o bulk.

```lean
theorem firstAtom_ne_top : firstAtom ≠ ⊤ := …
```

**theorem** `TGLExt.the_frontier_is_not_conjugated` (proof elided · prova elidida)

> ★★★ **A FRONTEIRA NÃO ESTÁ CONJUGADA.** Existe operador contínuo que
>     tira o Nome de si mesmo. Não por escolha: pela Face 1, se o átomo
>     fosse invariante sob todos, seria `⊥` ou `⊤` — e ele não é nenhum dos
>     dois. **Conjugar totalmente a fronteira é dissolvê-la no bulk**; a
>     não-conjugação é a condição de existência da fronteira.

```lean
theorem the_frontier_is_not_conjugated :
    ∃ T : ellTwo →L[ℂ] ellTwo, ∃ x ∈ firstAtom, T x ∉ firstAtom := …
```

**theorem** `TGLExt.the_frontier_either_resists_or_collapses` (proof elided · prova elidida)

> ★★ o dilema, exibido: OU a fronteira não comuta com tudo, OU ela
>     colapsa num dos dois extremos. Não há terceira via.

```lean
theorem the_frontier_either_resists_or_collapses (S : Submodule ℂ ellTwo) :
    (∃ T : ellTwo →L[ℂ] ellTwo, ∃ x ∈ S, T x ∉ S) ∨ S = ⊥ ∨ S = ⊤ := …
```

**theorem** `TGLExt.the_threshold_is_free` (proof elided · prova elidida)

> ★★ **A CAPACIDADE DE NEGAR.** Para o mesmo fato, existe limiar que
>     aceita e existe limiar que nega: a decisão **não** é determinada pela
>     leitura. A pedra admite o negador — não o refuta.

```lean
theorem the_threshold_is_free {ι : Type*} (ev : ι → ℝ) (i : ι) :
    (∃ τ : ℝ, τ ≤ ev i) ∧ (∃ τ : ℝ, ¬ (τ ≤ ev i)) := …
```

**theorem** `TGLExt.no_uniform_threshold_for_selective_denial` (proof elided · prova elidida)

> ★★ **NÃO HÁ REGRA UNIFORME PARA A NEGAÇÃO SELETIVA.** Quem nega a tese
>     mais bem sustentada e aceita uma menos sustentada não tem limiar
>     algum: a inconsistência é aritmética, não retórica.

```lean
theorem no_uniform_threshold_for_selective_denial {ι : Type*} (ev : ι → ℝ)
    (weak strong : ι) (hle : ev weak ≤ ev strong) (τ : ℝ)
    (hacc : τ ≤ ev weak) (hden : ¬ (τ ≤ ev strong)) : False := …
```

**theorem** `TGLExt.uniform_denial_of_the_maximum_denies_all` (proof elided · prova elidida)

> ★★★ **O PREÇO.** Sob regra uniforme, negar o máximo nega TUDO —
>     inclusive a tese do próprio negador.

```lean
theorem uniform_denial_of_the_maximum_denies_all {ι : Type*} (ev : ι → ℝ)
    (best : ι) (hmax : ∀ i, ev i ≤ ev best) (τ : ℝ)
    (hden : ¬ (τ ≤ ev best)) : ∀ i, ¬ (τ ≤ ev i) := …
```

**theorem** `TGLExt.the_denier_accepts_nothing` (proof elided · prova elidida)

> ★★★ **O VAZIO.** O conjunto de aceitação do negador uniforme do
>     máximo é vazio: ele não fica com outra teoria — fica sem nenhuma.

```lean
theorem the_denier_accepts_nothing {ι : Type*} (ev : ι → ℝ)
    (best : ι) (hmax : ∀ i, ev i ≤ ev best) (τ : ℝ)
    (hden : ¬ (τ ≤ ev best)) : {i : ι | τ ≤ ev i} = ∅ := …
```

**theorem** `TGLExt.the_incoherent_region_is_empty` (proof elided · prova elidida)

> ★★★ **A BARREIRA.** A região incoerente — aceitar o menos sustentado
>     e negar o mais sustentado — **não tem habitante**: o conjunto dos
>     limiares que a realizam é VAZIO. "Não autorizado" aqui não é proibição
>     moral nem preferência: é ausência de solução. Não existe o observador
>     incoerente; existe o observador que aceita, e o que nega tudo.

```lean
theorem the_incoherent_region_is_empty {ι : Type*} (ev : ι → ℝ)
    (weak strong : ι) (hle : ev weak ≤ ev strong) :
    {τ : ℝ | τ ≤ ev weak ∧ ¬ (τ ≤ ev strong)} = ∅ := …
```

**theorem** `TGLExt.acceptance_is_antitone` (proof elided · prova elidida)

> ★★★ **O GRADIENTE É NEGATIVO.** Subir o limiar só pode SUBTRAIR, nunca
>     acrescentar: exigir mais prova jamais entrega mais mundo. É o fundo
>     contra o qual o contraste se reflete — e é por isso que a exigência
>     infinita não conduz a outra teoria, conduz a nenhuma.

```lean
theorem acceptance_is_antitone {ι : Type*} (ev : ι → ℝ) (τ₁ τ₂ : ℝ)
    (h : τ₁ ≤ τ₂) : {i : ι | τ₂ ≤ ev i} ⊆ {i : ι | τ₁ ≤ ev i} := …
```

**theorem** `TGLExt.raising_the_bar_stays_in_the_void` (proof elided · prova elidida)

> ★★★ **O LIMITE ASSINTÓTICO.** Passada a barra do máximo, a aceitação
>     é vazia e **permanece** vazia para toda exigência maior: o vazio não é
>     um ponto que se atravessa, é o limite ao qual a exigência tende e no
>     qual ela fica.

```lean
theorem raising_the_bar_stays_in_the_void {ι : Type*} (ev : ι → ℝ)
    (best : ι) (hmax : ∀ i, ev i ≤ ev best) (τ : ℝ)
    (hden : ¬ (τ ≤ ev best)) : ∀ τ' : ℝ, τ ≤ τ' → {i : ι | τ' ≤ ev i} = ∅ := …
```

**theorem** `TGLExt.free_denial_costs_the_void` (proof elided · prova elidida)

> ★★ o fecho da Face 3: a liberdade é real E o preço é real. Existe a
>     negação (não é impossível) e, se uniforme sobre o máximo, ela esvazia
>     a aceitação (não é grátis).

```lean
theorem free_denial_costs_the_void {ι : Type*} (ev : ι → ℝ)
    (best : ι) (hmax : ∀ i, ev i ≤ ev best) :
    (∃ τ : ℝ, ¬ (τ ≤ ev best)) ∧
      (∀ τ : ℝ, ¬ (τ ≤ ev best) → {i : ι | τ ≤ ev i} = ∅) := …
```

### `TGLExt.ThirdCone` · before v212 · antes de v212 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ThirdCone.lean)

> # A TERCEIRA DIREÇÃO: o setor TT cobre as TRÊS direções nulas espaciais
>   [TGLExt — v128, o incremento 51 do programa SemifiniteAnalysis]
>
> A v127 deu o segundo cone (x₂−x₀). Esta pedra fecha a terceira direção
> espacial (x₃−x₀) e a superposição TRIPLA — o setor de ondas planas TT
> cobre as três direções nulas geradas pelos eixos espaciais:
>
> * `lightCone3` (x₃−x₀) com o plano de polarizações (1,2) (`epsTT3`:
>   η-traço zero; transversal);
> * ★★ `tt3_ricci_zero` — a onda TT da terceira direção resolve o vácuo
>   linearizado (perfil C² qualquer);
> * ★★★ `tt_triple_ricci_zero` — A SUPERPOSIÇÃO DAS TRÊS DIREÇÕES: onda
>   no cone 1 (plano 2,3) + cone 2 (plano 1,3) + cone 3 (plano 1,2),
>   polarizações e perfis TODOS independentes, resolve o vácuo
>   linearizado em toda parte — o espaço-solução cobre as três direções
>   nulas espaciais de propagação.
>
> HONESTIDADE (nomeada): três direções por EIXO ≠ todas as direções nulas
> (o cone contínuo); a decomposição completa de perturbações gerais e as
> anomalias seguem ABERTAS; os 5 flags de física do gate NÃO se movem.
>
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.lightCone3`

> o terceiro cone: L₃(x) = x₃ − x₀.

```lean
def lightCone3 : (Fin 4 → ℝ) →L[ℝ] ℝ :=
  (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin 4 => ℝ) (3 : Fin 4))
    - (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin 4 => ℝ) (0 : Fin 4))
```

**theorem** `TGLExt.lightCone3_apply` (proof elided · prova elidida)

```lean
theorem lightCone3_apply (x : Fin 4 → ℝ) : lightCone3 x = x 3 - x 0 := …
```

**def** `TGLExt.lightWave3`

```lean
def lightWave3 (w : ℝ → ℝ) (x : Fin 4 → ℝ) : ℝ := w (lightCone3 x)
```

**def** `TGLExt.epsTT3`

> a polarização TT da terceira direção: o plano (1,2).

```lean
def epsTT3 (a b : ℝ) : Fin 4 → Fin 4 → ℝ := fun μ ν =>
  if μ = 1 ∧ ν = 1 then a
  else if μ = 2 ∧ ν = 2 then -a
  else if (μ = 1 ∧ ν = 2) ∨ (μ = 2 ∧ ν = 1) then b
  else 0
```

**theorem** `TGLExt.epsTT3_traceless` (proof elided · prova elidida)

```lean
theorem epsTT3_traceless (a b : ℝ) :
    (∑ γ : Fin 4, etaDiag γ * epsTT3 a b γ γ) = 0 := …
```

**theorem** `TGLExt.epsTT3_transverse` (proof elided · prova elidida)

```lean
theorem epsTT3_transverse (a b : ℝ) (ν : Fin 4) :
    epsTT3 a b 0 ν = 0 ∧ epsTT3 a b 3 ν = 0 := …
```

**theorem** `TGLExt.pd_scaled_fun3` (proof elided · prova elidida)

```lean
theorem pd_scaled_fun3 (c : ℝ) (w w' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u) (j : Fin 4) :
    pd j (fun y => c * lightWave3 w y)
      = fun y => c * lightCone3 (Pi.single j 1) * lightWave3 w' y := …
```

**theorem** `TGLExt.lightCone3_single_zero` (proof elided · prova elidida)

```lean
theorem lightCone3_single_zero : lightCone3 (Pi.single (0 : Fin 4) 1) = -1 := …
```

**theorem** `TGLExt.lightCone3_single_one` (proof elided · prova elidida)

```lean
theorem lightCone3_single_one : lightCone3 (Pi.single (1 : Fin 4) 1) = 0 := …
```

**theorem** `TGLExt.lightCone3_single_two` (proof elided · prova elidida)

```lean
theorem lightCone3_single_two : lightCone3 (Pi.single (2 : Fin 4) 1) = 0 := …
```

**theorem** `TGLExt.lightCone3_single_three` (proof elided · prova elidida)

```lean
theorem lightCone3_single_three : lightCone3 (Pi.single (3 : Fin 4) 1) = 1 := …
```

**def** `TGLExt.ttWave3`

```lean
def ttWave3 (a b : ℝ) (v : ℝ → ℝ) (μ ν : Fin 4) : (Fin 4 → ℝ) → ℝ :=
  fun x => epsTT3 a b μ ν * lightWave3 v x
```

**theorem** `TGLExt.tt3_ricci_zero` (proof elided · prova elidida)

> [KERNEL] ★★ a onda da TERCEIRA direção resolve o vácuo linearizado.

```lean
theorem tt3_ricci_zero (a b : ℝ) (v v' v'' : ℝ → ℝ)
    (hv : ∀ u, HasDerivAt v (v' u) u)
    (hv' : ∀ u, HasDerivAt v' (v'' u) u) (μ ν : Fin 4) (x : Fin 4 → ℝ) :
    linRicci (ttWave3 a b v) μ ν x = 0 := …
```

**theorem** `TGLExt.pd_scaled_fun_triple` (proof elided · prova elidida)

> a redução TRIPLA.

```lean
theorem pd_scaled_fun_triple (c₁ c₂ c₃ : ℝ) (w w' v v' u u' : ℝ → ℝ)
    (hw : ∀ z, HasDerivAt w (w' z) z)
    (hv : ∀ z, HasDerivAt v (v' z) z)
    (hu : ∀ z, HasDerivAt u (u' z) z) (j : Fin 4) :
    pd j (fun y => c₁ * lightWave w y + c₂ * lightWave2 v y
        + c₃ * lightWave3 u y)
      = fun y => c₁ * lightCone (Pi.single j 1) * lightWave w' y
        + c₂ * lightCone2 (Pi.single j 1) * lightWave2 v' y
        + c₃ * lightCone3 (Pi.single j 1) * lightWave3 u' y := …
```

**theorem** `TGLExt.pd_pd_triple` (proof elided · prova elidida)

```lean
theorem pd_pd_triple (c₁ c₂ c₃ : ℝ) (w w' w'' v v' v'' u u' u'' : ℝ → ℝ)
    (hw : ∀ z, HasDerivAt w (w' z) z) (hw' : ∀ z, HasDerivAt w' (w'' z) z)
    (hv : ∀ z, HasDerivAt v (v' z) z) (hv' : ∀ z, HasDerivAt v' (v'' z) z)
    (hu : ∀ z, HasDerivAt u (u' z) z) (hu' : ∀ z, HasDerivAt u' (u'' z) z)
    (i j : Fin 4) (x : Fin 4 → ℝ) :
    pd i (pd j (fun y => c₁ * lightWave w y + c₂ * lightWave2 v y
        + c₃ * lightWave3 u y)) x
      = c₁ * lightCone (Pi.single j 1) * lightCone (Pi.single i 1)
          * w'' (lightCone x)
        + c₂ * lightCone2 (Pi.single j 1) * lightCone2 (Pi.single i 1)
          * v'' (lightCone2 x)
        + c₃ * lightCone3 (Pi.single j 1) * lightCone3 (Pi.single i 1)
          * u'' (lightCone3 x) := …
```

**def** `TGLExt.ttTriple`

```lean
def ttTriple (a b a' b' a'' b'' : ℝ) (w v u : ℝ → ℝ) (μ ν : Fin 4) :
    (Fin 4 → ℝ) → ℝ :=
  fun y => epsTT a b μ ν * lightWave w y + epsTT2 a' b' μ ν * lightWave2 v y
    + epsTT3 a'' b'' μ ν * lightWave3 u y
```

**theorem** `TGLExt.tt_triple_ricci_zero` (proof elided · prova elidida)

> [KERNEL] ★★★ A SUPERPOSIÇÃO DAS TRÊS DIREÇÕES resolve o vácuo
>     linearizado em toda parte — o espaço-solução cobre as três direções
>     nulas espaciais de propagação.

```lean
theorem tt_triple_ricci_zero (a b a' b' a'' b'' : ℝ)
    (w w' w'' v v' v'' u u' u'' : ℝ → ℝ)
    (hw : ∀ z, HasDerivAt w (w' z) z) (hw' : ∀ z, HasDerivAt w' (w'' z) z)
    (hv : ∀ z, HasDerivAt v (v' z) z) (hv' : ∀ z, HasDerivAt v' (v'' z) z)
    (hu : ∀ z, HasDerivAt u (u' z) z) (hu' : ∀ z, HasDerivAt u' (u'' z) z)
    (μ ν : Fin 4) (x : Fin 4 → ℝ) :
    linRicci (ttTriple a b a' b' a'' b'' w v u) μ ν x = 0 := …
```

### `TGLExt.ThreeLocksCorner` · before v212 · antes de v212 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ThreeLocksCorner.lean)

> # O CANTO DOS THREE LOCKS PELA PONTE DA DIMENSÃO
>   [TGLExt — v79, o Certificado II elevado a teorema de kernel]
>
> O v77 fez o teorema abstrato de Breuer (v64) disparar sobre um operador
> concreto genérico (H₀ − V sobre ℝⁿ). Esta pedra o dispara sobre O OPERADOR
> DA TEORIA: `H3L = Dc*Dc + Db*Db + Dz*Dz` — os Three Locks da Ponte
> Einstein–Cartan–Miguel, a face finita da hipótese H1
> (TGL_INTERNAL_SUSY_RELATIVE_GAP), o mesmo operador que o Certificado II
> instancia numericamente no runtime do um.py (gap 0,0481, zero isolado,
> Nome = 1).
>
> O QUE ESTA PEDRA PROVA [KERNEL]:
>
> * `dimTraceDataOver` — a ponte da dimensão GENERALIZADA: τ = dim é camada
>   tracial semifinita FIEL e MONÓTONA sobre o reticulado de subespaços de
>   QUALQUER espaço de dimensão finita sobre QUALQUER corpo (v77 era ℝⁿ;
>   agora ℂ entra — o corpo dos Three Locks);
> * ★ `dimension_trace_over_top_finite` — τ(⊤) < ∞ em qualquer corpo
>   (a semifinitude é a finitude, agora sem privilégio de ℝ);
> * ★ `threeLocks_ker_ne_bot_of_witness` — a PORTA: um habitante não nulo
>   das três fechaduras (Dc x = Db x = Dz x = 0, x ≠ 0) força ker H3L ≠ ⊥;
> * ★★ `three_locks_corner_weight` — O CERTIFICADO II EM KERNEL: o pacote
>   (ker H3L, gap = ⊤) instancia BreuerGapData na camada da dimensão sobre ℂ
>   e o teorema ABSTRATO `breuer_kernel_weight` (v64) conclui
>   0 < τ(ker H3L) < ∞ para o operador dos Three Locks;
> * ★ `three_locks_corner_weight_eq_dim` — o peso abstrato É o observável
>   do runtime: τ(ker H3L) = dim(canto) = Tr(P_F) (por definição — `rfl`);
> * ★ `three_locks_name_is_one` — o NOME normalizado do canto é 1
>   (τ_F(P_F) = 1, v58×v64×v79): ker ≠ ⊥ ⟹ dim > 0 ⟹ dim/dim = 1;
> * ★ `corner_le_each_lock` / `three_locks_corner_dim_le` — o canto vive
>   SOB cada fechadura e seu peso é limitado pela dimensão da inscrição
>   (dim ker H3L ≤ n);
> * ★★ `three_locks_corner_full_profile` — O PERFIL COMPLETO (v58×v64×v77×v79
>   numa só implicação): de UMA testemunha explícita nas três fechaduras
>   seguem peso POSITIVO ∧ FINITO ∧ Nome = 1 — as cláusulas de H1 na face
>   finita, agora TEOREMA, não medida.
>
> HONESTIDADE: dimensão finita — NÃO é prova de fator III₁; a EXISTÊNCIA da
> testemunha (x ≠ 0 nas três fechaduras) é hipótese aqui e é exatamente o que
> a rede concreta do Certificado II exibe numericamente no runtime — o kernel
> prova tudo A JUSANTE dela. β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.dimTraceDataOver`

> [DATA — v77 generalizado] τ = dim no reticulado de subespaços de um
>     espaço de dimensão finita sobre um corpo qualquer: FIEL e MONÓTONO.
>     O ℝⁿ do v77 dá lugar ao corpo dos Three Locks (ℂ).

```lean
def dimTraceDataOver (K V : Type) [Field K] [AddCommGroup V] [Module K V]
    [FiniteDimensional K V] : SemifiniteTraceData (Submodule K V) where
  tau := fun S => (Module.finrank K S : ℝ≥0∞)
  mono := by
    intro p q hpq
    exact_mod_cast Submodule.finrank_mono hpq
  faithful := by
    intro p hp
    have h0 : Module.finrank K p = 0 := by exact_mod_cast hp
    exact (Submodule.finrank_eq_zero (R := K)).mp h0
```

**theorem** `TGLExt.dimension_trace_over_top_finite` (proof elided · prova elidida)

> [KERNEL] ★ τ(⊤) < ∞ sobre QUALQUER corpo — a semifinitude é a
>     finitude, sem privilégio de ℝ.

```lean
theorem dimension_trace_over_top_finite :
    (dimTraceDataOver K V).tau ⊤ < ⊤ := …
```

**def** `TGLExt.threeLocksDimTrace`

> [DATA] a camada da dimensão sobre o espaço dos Three Locks.

```lean
def threeLocksDimTrace (n : ℕ) :
    SemifiniteTraceData (Submodule ℂ (EuclideanSpace ℂ (Fin n))) :=
  dimTraceDataOver ℂ (EuclideanSpace ℂ (Fin n))
```

**theorem** `TGLExt.threeLocks_ker_ne_bot_of_witness` (proof elided · prova elidida)

> [KERNEL] ★ a PORTA: um habitante não nulo das três fechaduras força
>     o canto a ser não-trivial — `ker H3L ≠ ⊥`. É exatamente esta hipótese
>     que a rede concreta do Certificado II exibe no runtime.

```lean
theorem threeLocks_ker_ne_bot_of_witness
    (x : EuclideanSpace ℂ (Fin n)) (hx : x ≠ 0)
    (hc : Dc x = 0) (hb : Db x = 0) (hz : Dz x = 0) :
    LinearMap.ker (H3L Dc Db Dz) ≠ ⊥ := …
```

**def** `TGLExt.threeLocksCornerPackage`

> [DATA] o pacote de gap dos THREE LOCKS: ker = ker H3L no reticulado
>     da dimensão sobre ℂ, gap = ⊤ (finito em dimensão finita).

```lean
def threeLocksCornerPackage
    (hker : LinearMap.ker (H3L Dc Db Dz) ≠ ⊥) :
    BreuerGapData (Submodule ℂ (EuclideanSpace ℂ (Fin n)))
      (threeLocksDimTrace n) where
  ker := LinearMap.ker (H3L Dc Db Dz)
  gap := ⊤
  ker_le_gap := le_top
  gap_finite := dimension_trace_over_top_finite ℂ (EuclideanSpace ℂ (Fin n))
  ker_ne_bot := hker
```

**theorem** `TGLExt.three_locks_corner_weight` (proof elided · prova elidida)

> [KERNEL] ★★ O CERTIFICADO II EM KERNEL: o teorema ABSTRATO de Breuer
>     (v64) dispara sobre o operador DA TEORIA — para o canto dos Three
>     Locks, 0 < τ(ker H3L) < ∞. A face finita de H1 deixa de ser só medida
>     de runtime e vira teorema.

```lean
theorem three_locks_corner_weight
    (hker : LinearMap.ker (H3L Dc Db Dz) ≠ ⊥) :
    0 < (threeLocksDimTrace n).tau (LinearMap.ker (H3L Dc Db Dz)) ∧
      (threeLocksDimTrace n).tau (LinearMap.ker (H3L Dc Db Dz)) < ⊤ := …
```

**theorem** `TGLExt.three_locks_corner_weight_eq_dim` (proof elided · prova elidida)

> [KERNEL] ★ o peso abstrato É o observável do runtime: τ(ker H3L)
>     coincide por DEFINIÇÃO com a dimensão do canto — o Tr(P_F) que o
>     Certificado II mede (tr(P_F) = 4 na rede concreta).

```lean
theorem three_locks_corner_weight_eq_dim :
    (threeLocksDimTrace n).tau (LinearMap.ker (H3L Dc Db Dz))
      = (cornerDim Dc Db Dz : ℝ≥0∞) := …
```

**theorem** `TGLExt.three_locks_name_is_one` (proof elided · prova elidida)

> [KERNEL] ★ o NOME do canto é 1 (τ_F(P_F) = 1): do canto não-trivial
>     segue dim > 0 e o traço normalizado é exatamente 1 — a normalização
>     do Nome (v58) agora deduzida da não-trivialidade, não assumida.

```lean
theorem three_locks_name_is_one
    (hker : LinearMap.ker (H3L Dc Db Dz) ≠ ⊥) :
    (cornerDim Dc Db Dz : ℝ) / (cornerDim Dc Db Dz : ℝ) = 1 := …
```

**theorem** `TGLExt.corner_le_each_lock` (proof elided · prova elidida)

> [KERNEL] ★ o canto vive SOB cada fechadura: ker H3L ≤ ker Dc
>     (e por simetria da interseção, sob as outras duas).

```lean
theorem corner_le_each_lock :
    LinearMap.ker (H3L Dc Db Dz) ≤ LinearMap.ker Dc := …
```

**theorem** `TGLExt.three_locks_corner_dim_le` (proof elided · prova elidida)

> [KERNEL] ★ o peso do canto é limitado pela dimensão da inscrição:
>     dim(ker H3L) ≤ n — o eco do "≤ posto" (v65) na face dos Three Locks.

```lean
theorem three_locks_corner_dim_le :
    cornerDim Dc Db Dz ≤ n := …
```

**theorem** `TGLExt.three_locks_corner_full_profile` (proof elided · prova elidida)

> [KERNEL] ★★ O PERFIL COMPLETO DO CANTO DOS THREE LOCKS
>     (v58 × v64 × v77 × v79 numa só implicação): de UMA testemunha
>     explícita nas três fechaduras seguem peso POSITIVO ∧ FINITO ∧
>     Nome = 1 ∧ dim ≤ n — as cláusulas de H1 na face finita como TEOREMA.
>     A rede concreta do Certificado II fornece a testemunha; o kernel
>     prova tudo a jusante.

```lean
theorem three_locks_corner_full_profile
    (x : EuclideanSpace ℂ (Fin n)) (hx : x ≠ 0)
    (hc : Dc x = 0) (hb : Db x = 0) (hz : Dz x = 0) :
    ((0 < (threeLocksDimTrace n).tau (LinearMap.ker (H3L Dc Db Dz)) ∧
      (threeLocksDimTrace n).tau (LinearMap.ker (H3L Dc Db Dz)) < ⊤) ∧
      (cornerDim Dc Db Dz : ℝ) / (cornerDim Dc Db Dz : ℝ) = 1) ∧
      cornerDim Dc Db Dz ≤ n := …
```

### `TGLExt.TowerAction` · before v212 · antes de v212 · 26 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TowerAction.lean)

> # A PEDRA 85 — TowerAction: a torre AGE em B(H_φ) — π estendida, Ω cíclico
>   [TGLExt — v131, Bloco A do PLANO_ULTIMA_FLAG, pedra 3 de 5]
>
> A pedra 84 deu o Hilbert H_φ. Esta pedra dá a REPRESENTAÇÃO: cada elemento
> x da torre age em H_φ como operador LIMITADO, e Ω é CÍCLICO:
>
> * ★★ `lmul_bound_push` — O BOUND UNIFORME DE FROBENIUS: a multiplicação à
>   esquerda por x (empurrado a QUALQUER andar) é limitada pela constante
>   ‖x‖²_F do andar ORIGINAL — provado por indução de FATIAMENTO
>   (`tInner_self_slice`: a norma do andar M+1 é a soma pesada das normas das
>   fatias do andar M; `cSlice_towerStep_mul`: a fatia da ação de x⊗1 é a
>   ação de x na fatia) — o passo que faz a constante NÃO crescer;
> * ★★ `lmulCLM` — a multiplicação à esquerda como operador CONTÍNUO no
>   pré-Hilbert (`LinearMap.mkContinuous`);
> * ★★★ `towerPi` — A REPRESENTAÇÃO: π(x) ∈ B(H_φ) por extensão ao
>   completamento (`ContinuousLinearMap.completion`); com
>   `towerPi_compat` (π(empurrado) = π — a UNIÃO é dirigida),
>   `towerPi_one` (π(1) = 1), `towerPi_mul` (π(xy) = π(x)π(y)),
>   ★★★ `towerPi_star` (π(x†) = π(x)* — a representação é ESTRELADA:
>   o adjunto de Hilbert realiza a estrela da torre);
> * ★★★ `towerPi_omega` (π(x)Ω = [x]) e `towerPi_orbit_dense` — Ω É CÍCLICO:
>   a órbita da torre sobre Ω é DENSA em H_φ — o vetor do Nome gera o espaço.
>
> O QUE RESTA (pedras 86–87): o objeto M_TGL = (π(torre))'' e a assinatura.
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.frobSq`

> a norma de Frobenius ao quadrado.

```lean
def frobSq {N : ℕ} (x : Matrix (chainIdx N) (chainIdx N) ℂ) : ℝ :=
  ∑ j, ∑ i, Complex.normSq (x j i)
```

**theorem** `TGLExt.frobSq_nonneg` (proof elided · prova elidida)

```lean
theorem frobSq_nonneg {N : ℕ} (x : Matrix (chainIdx N) (chainIdx N) ℂ) :
    0 ≤ frobSq x := …
```

**theorem** `TGLExt.normSq_sum_mul_le` (proof elided · prova elidida)

> Cauchy–Schwarz por linha: |Σ f·g|² ≤ (Σ|f|²)(Σ|g|²).

```lean
theorem normSq_sum_mul_le {ι : Type} [Fintype ι] (f g : ι → ℂ) :
    Complex.normSq (∑ i, f i * g i)
      ≤ (∑ i, Complex.normSq (f i)) * (∑ i, Complex.normSq (g i)) := …
```

**theorem** `TGLExt.lmul_bound_base` (proof elided · prova elidida)

> [KERNEL] ★ o bound no andar de origem: ‖x·c‖²_φ ≤ ‖x‖²_F·‖c‖²_φ.

```lean
theorem lmul_bound_base (P : SiteProfile) (N : ℕ)
    (x c : Matrix (chainIdx N) (chainIdx N) ℂ) :
    (tInner P N (x * c) (x * c)).re ≤ frobSq x * (tInner P N c c).re := …
```

**def** `TGLExt.cSlice`

> a fatia (t,s) de uma matriz do andar M+1.

```lean
def cSlice {M : ℕ} (t s : Fin 2)
    (c : Matrix (chainIdx (M + 1)) (chainIdx (M + 1)) ℂ) :
    Matrix (chainIdx M) (chainIdx M) ℂ :=
  Matrix.of fun i k => c (i, t) (k, s)
```

**theorem** `TGLExt.cSlice_apply` (proof elided · prova elidida)

```lean
theorem cSlice_apply {M : ℕ} (t s : Fin 2)
    (c : Matrix (chainIdx (M + 1)) (chainIdx (M + 1)) ℂ)
    (i k : chainIdx M) : cSlice t s c i k = c (i, t) (k, s) := …
```

**theorem** `TGLExt.cSlice_towerStep_mul` (proof elided · prova elidida)

> [KERNEL] ★ a fatia da ação de y⊗1 é a ação de y na fatia.

```lean
theorem cSlice_towerStep_mul {M : ℕ} (t s : Fin 2)
    (y : Matrix (chainIdx M) (chainIdx M) ℂ)
    (c : Matrix (chainIdx (M + 1)) (chainIdx (M + 1)) ℂ) :
    cSlice t s (towerStep y * c) = y * cSlice t s c := …
```

**theorem** `TGLExt.tInner_self_slice` (proof elided · prova elidida)

> [KERNEL] ★★ O FATIAMENTO DA NORMA: a norma-φ do andar M+1 é a soma
>     pesada (pelos pesos do sítio novo) das normas-φ das fatias do andar M.

```lean
theorem tInner_self_slice (P : SiteProfile) {M : ℕ}
    (c : Matrix (chainIdx (M + 1)) (chainIdx (M + 1)) ℂ) :
    (tInner P (M + 1) c c).re
      = ∑ s : Fin 2, ∑ t : Fin 2, siteW (P.w (M + 1)) s
          * (tInner P M (cSlice t s c) (cSlice t s c)).re := …
```

**theorem** `TGLExt.lmul_bound_push` (proof elided · prova elidida)

> [KERNEL] ★★ O BOUND UNIFORME: a multiplicação à esquerda pelo x
>     EMPURRADO é limitada pela Frobenius do andar ORIGINAL — a constante
>     não cresce ao subir a torre (indução de fatiamento).

```lean
theorem lmul_bound_push (P : SiteProfile) {N : ℕ}
    (x : Matrix (chainIdx N) (chainIdx N) ℂ) :
    ∀ {M : ℕ} (h : N ≤ M) (c : Matrix (chainIdx M) (chainIdx M) ℂ),
      (tInner P M (tPush h x * c) (tPush h x * c)).re
        ≤ frobSq x * (tInner P M c c).re := …
```

**def** `TGLExt.lmulPre`

> a multiplicação à esquerda por x (andar N) no colimite.

```lean
def lmulPre (P : SiteProfile) {N : ℕ}
    (x : Matrix (chainIdx N) (chainIdx N) ℂ) :
    TowerPre P → TowerPre P :=
  Quotient.map
    (fun q => ⟨N ⊔ q.1, tPush le_sup_left x * tPush le_sup_right q.2⟩)
    (by
      rintro q q' hq
      have hK : (N ⊔ q.1) ≤ (N ⊔ q.1) ⊔ (N ⊔ q'.1) := le_sup_left
      have hK' : (N ⊔ q'.1) ≤ (N ⊔ q.1) ⊔ (N ⊔ q'.1) := le_sup_right
      have eq := (towerEqv_iff (x := q) (y := q')
        (K := (N ⊔ q.1) ⊔ (N ⊔ q'.1))
        (le_sup_right.trans hK) (le_sup_right.trans hK')).mp hq
      refine (towerEqv_iff hK hK').mpr ?_
      show tPush hK (tPush le_sup_left x * tPush le_sup_right q.2)
        = tPush hK' (tPush le_sup_left x * tPush le_sup_right q'.2)
      rw [tPush_mul, tPush_mul, tPush_trans, tPush_trans, tPush_trans,
        tPush_trans, eq])
```

**theorem** `TGLExt.lmulPre_tof_at` (proof elided · prova elidida)

```lean
theorem lmulPre_tof_at {N M K : ℕ} (hN : N ≤ K) (hM : M ≤ K)
    (x : Matrix (chainIdx N) (chainIdx N) ℂ)
    (b : Matrix (chainIdx M) (chainIdx M) ℂ) :
    lmulPre P x (tof P M b) = tof P K (tPush hN x * tPush hM b) := …
```

**theorem** `TGLExt.lmulPre_compat` (proof elided · prova elidida)

> π no pré-nível é COMPATÍVEL com o empurrão: a torre age como UNIÃO.

```lean
theorem lmulPre_compat {N M : ℕ} (h : N ≤ M)
    (x : Matrix (chainIdx N) (chainIdx N) ℂ) (v : TowerPre P) :
    lmulPre P (tPush h x) v = lmulPre P x v := …
```

**def** `TGLExt.lmulLin`

> a multiplicação à esquerda é LINEAR no colimite.

```lean
def lmulLin (P : SiteProfile) {N : ℕ}
    (x : Matrix (chainIdx N) (chainIdx N) ℂ) :
    TowerPre P →ₗ[ℂ] TowerPre P where …
```

**theorem** `TGLExt.norm_tof_sq` (proof elided · prova elidida)

> a norma do colimite em coordenadas de andar.

```lean
theorem norm_tof_sq (K : ℕ) (z : Matrix (chainIdx K) (chainIdx K) ℂ) :
    ‖tof P K z‖ ^ 2 = (tInner P K z z).re := …
```

**theorem** `TGLExt.lmulPre_norm_le` (proof elided · prova elidida)

> [KERNEL] ★★ A CONTINUIDADE: ‖x·v‖ ≤ ‖x‖_F·‖v‖ em TODO o colimite.

```lean
theorem lmulPre_norm_le {N : ℕ} (x : Matrix (chainIdx N) (chainIdx N) ℂ)
    (v : TowerPre P) :
    ‖lmulPre P x v‖ ≤ Real.sqrt (frobSq x) * ‖v‖ := …
```

**def** `TGLExt.lmulCLM`

> ★★ a multiplicação à esquerda como operador CONTÍNUO no pré-Hilbert.

```lean
def lmulCLM (P : SiteProfile) {N : ℕ}
    (x : Matrix (chainIdx N) (chainIdx N) ℂ) :
    TowerPre P →L[ℂ] TowerPre P :=
  LinearMap.mkContinuous (lmulLin P x) (Real.sqrt (frobSq x))
    (fun v => lmulPre_norm_le x v)
```

**theorem** `TGLExt.lmulCLM_apply` (proof elided · prova elidida)

```lean
theorem lmulCLM_apply {N : ℕ} (x : Matrix (chainIdx N) (chainIdx N) ℂ)
    (v : TowerPre P) : lmulCLM P x v = lmulPre P x v := …
```

**def** `TGLExt.towerPi`

> ★★★ π(x): a ação de x ∈ torre como operador limitado de H_φ.

```lean
def towerPi (P : SiteProfile) {N : ℕ}
    (x : Matrix (chainIdx N) (chainIdx N) ℂ) :
    TowerHilbert P →L[ℂ] TowerHilbert P :=
  (lmulCLM P x).completion
```

**theorem** `TGLExt.towerPi_coe` (proof elided · prova elidida)

```lean
theorem towerPi_coe {N : ℕ} (x : Matrix (chainIdx N) (chainIdx N) ℂ)
    (v : TowerPre P) :
    towerPi P x (v : TowerHilbert P) = ((lmulPre P x v : TowerPre P) : TowerHilbert P) := …
```

**theorem** `TGLExt.towerPi_compat` (proof elided · prova elidida)

> [KERNEL] ★★ π é COMPATÍVEL com o empurrão: π(tPush h x) = π(x) — a
>     torre age em H_φ como UNIÃO DIRIGIDA de andares.

```lean
theorem towerPi_compat {N M : ℕ} (h : N ≤ M)
    (x : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerPi P (tPush h x) = towerPi P x := …
```

**theorem** `TGLExt.towerPi_one` (proof elided · prova elidida)

> [KERNEL] ★ π(1) = 1: a representação é UNITAL.

```lean
theorem towerPi_one (N : ℕ) :
    towerPi P (1 : Matrix (chainIdx N) (chainIdx N) ℂ) = 1 := …
```

**theorem** `TGLExt.towerPi_mul` (proof elided · prova elidida)

> [KERNEL] ★★ π(x·y) = π(x)·π(y): a representação é MULTIPLICATIVA.

```lean
theorem towerPi_mul (N : ℕ)
    (x y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerPi P (x * y) = towerPi P x * towerPi P y := …
```

**theorem** `TGLExt.tInner_mul_left_adjoint` (proof elided · prova elidida)

> a identidade de adjunção por andar: ⟨z·a, b⟩ = ⟨a, z†·b⟩.

```lean
theorem tInner_mul_left_adjoint (P : SiteProfile) (K : ℕ)
    (z a b : Matrix (chainIdx K) (chainIdx K) ℂ) :
    tInner P K (z * a) b = tInner P K a (zᴴ * b) := …
```

**theorem** `TGLExt.towerPi_star` (proof elided · prova elidida)

> [KERNEL] ★★★ π(x†) = π(x)*: a representação é ESTRELADA — o adjunto
>     de Hilbert realiza a estrela da torre.

```lean
theorem towerPi_star (N : ℕ) (x : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerPi P xᴴ = ContinuousLinearMap.adjoint (towerPi P x) := …
```

**theorem** `TGLExt.towerPi_omega` (proof elided · prova elidida)

> [KERNEL] ★★★ π(x)Ω = [x]: a órbita do Nome é a própria torre.

```lean
theorem towerPi_omega (N : ℕ) (x : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerPi P x (hOmega P) = ((tof P N x : TowerPre P) : TowerHilbert P) := …
```

**theorem** `TGLExt.towerPi_orbit_dense` (proof elided · prova elidida)

> [KERNEL] ★★★ Ω É CÍCLICO: a órbita da torre sobre Ω é DENSA em H_φ —
>     o vetor do Nome gera o espaço do fator inteiro.

```lean
theorem towerPi_orbit_dense :
    DenseRange (fun p : TowerPt => towerPi P p.2 (hOmega P)) := …
```

