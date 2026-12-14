<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 21 of 138 · parte 21 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_020.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_022.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.TheFoldThroughJ` · v274 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheFoldThroughJ.lean)

> # A DOBRA EM J — a cláusula que falta, dobrada no seu próprio operador
>   [TGLExt — a pedra de 28/08/2026]
>
> ## A ordem do operador
>
> > *"a única forma de fechar o que queremos do Lema 3 é fechando o setor na
> > dinâmica de J. **Ele já pagou o custo, é só dobrar tudo nele.**"*
>
> E o custo que J pagou tem nome no kernel: `conjByJ_involutive`. É disso que esta
> pedra vive.
>
> ## ERRATA À v254 — a obstrução foi nomeada errado
>
> A v254 (`TheIntersectionOfCommutants`) escreveu que a cláusula que falta **É** uma
> distributividade da conjugação sobre a interseção dos comutantes dos andares, e
> exibiu como forma do obstáculo `image_does_not_commute_with_intersection`.
>
> **O número corrige a frase — e corrigiu DUAS VEZES.**
>
> Primeira leitura (errada, minha, e registrada para não se repetir): *“o
> contraexemplo é não-injetivo, e J é involução, logo a obstrução não se aplica”*.
> Verdadeira em si, mas **razoão errada** — e razoão errada é palavra falsa.
>
> Razoão CERTA, medida no enunciado Lean: a cláusula da v254 **não contém o subtermo
> `f '' (⋂ …)`**. A interseção está à ESQUERDA do `⊆`; a imagem está à DIREITA e
> não tem interseção nenhuma dentro. Nenhum teorema de distributividade — nem o do
> mathlib, nem o desta pedra — tem ONDE se aplicar. A obstrução da v254 não é
> inaplicável por falta de hipótese: é inaplicável por **falta de forma**.
>
> E a distributividade provada em §A **não é usada por nenhum teorema da cadeia da
> cláusula** — tem UM consumidor só, `the_conjugated_commutant_is_the_intersection_of_the_floors`,
> que é outro enunciado. Fica, MEDIDA como o que é.
>
> A v254 permanece verdadeira teorema a teorema — o que se corrige é a **leitura** do
> seu §D. Correção AO LADO, nunca por cima.
>
> ## O que a dobra faz [REAL]
>
> Escrevendo M := towerImage P e F := conjByJ P, a cláusula que falta é
>
>   M-linha  incluso em  F(M-duas-linhas).
>
> **A DOBRA EXATA, sem perder força** — `the_clause_is_exactly_a_commutant_inclusion`:
> dobrando em F (lícito porque F é involução) e usando `conjByJ_commutant`, a cláusula
> é **equivalente**, sem uma gota de força a mais ou a menos, a
>
>   (F M)-linha  incluso em  M-duas-linhas.
>
> Os dois lados viraram objetos do MESMO tipo (comutantes). Esta é a única
> reformulação desta pedra que é uma equivalência.
>
> ⚠ **E A FORMA DOS GERADORES CUSTA FORÇA** — `the_generator_form_is_sufficient`:
> `M-linha incluso em F(M)` **implica** a cláusula (porque M incluso em M-duas-linhas),
> mas a recíproca NÃO vale em geral. É **condição suficiente**, não redução: troca-se
> um objeto abstrato (o bicomutante, que não se pega com a mão) por um concreto (a
> imagem da torre, definida explicitamente como união dos andares) **pagando em
> força**. Dizer que a cláusula “se reduz” aos geradores seria vender o alvo do
> certificado por um alvo MAIOR.
>
> ★★★ **E A DIFERENÇA TEM NOME EXATO** — `the_two_forms_agree_iff_the_tower_is_closed`:
> as duas formas coincidem exatamente quando M-duas-linhas = M, isto é, quando a
> torre é fracamente fechada. **A força extra que a conjectura cobra é, precisamente, …

**theorem** `TGLExt.an_involution_distributes_over_iInter` (proof elided · prova elidida)

> [KERNEL] ★★★★ **TODA INVOLUÇÃO DISTRIBUI SOBRE INTERSEÇÃO ARBITRÁRIA.**
>     Sem hipótese de `Nonempty` no índice. É a errata da v254: o contraexemplo de lá
>     é um mapa NÃO-INJETIVO, e J não é um mapa qualquer — ele pagou J² = 1.

```lean
theorem an_involution_distributes_over_iInter {α : Type} (f : α → α)
    (hf : Function.Involutive f) {ι : Type} (S : ι → Set α) :
    f '' (⋂ i, S i) = ⋂ i, f '' (S i) := …
```

**theorem** `TGLExt.conjByJ_distributes_over_iInter` (proof elided · prova elidida)

> [KERNEL] ★★★ **E A CONJUGAÇÃO POR J É UMA DELAS**: a distributividade que a
>     v254 apontou como o obstáculo vale, aqui, DE GRAÇA.

```lean
theorem conjByJ_distributes_over_iInter (P : SiteProfile) {ι : Type}
    (S : ι → Set (TowerHilbert P →L[ℂ] TowerHilbert P)) :
    conjByJ P '' (⋂ i, S i) = ⋂ i, conjByJ P '' (S i) := …
```

**theorem** `TGLExt.the_conjugated_commutant_is_the_intersection_of_the_floors` (proof elided · prova elidida)

> [KERNEL] ★★★ **O ÚNICO CONSUMIDOR DA DISTRIBUTIVIDADE**: a conjugada do
>     comutante da torre É a interseção das conjugadas dos comutantes dos andares.
>     Enunciado verdadeiro e útil — mas **note que ele NÃO é a cláusula**, e que a
>     cadeia da cláusula não passa por aqui.

```lean
theorem the_conjugated_commutant_is_the_intersection_of_the_floors (P : SiteProfile) :
    conjByJ P '' (commutantSet (towerImage P))
      = ⋂ N, conjByJ P '' (commutantSet (towerImageAt P N)) := …
```

**theorem** `TGLExt.fold_through_an_involution` (proof elided · prova elidida)

> [KERNEL] ★★★★ **DOBRAR É LÍCITO**: sob uma involução, as duas inclusões são a
>     MESMA proposição. É o que autoriza mover a cláusula do bicomutante para os
>     geradores.

```lean
theorem fold_through_an_involution {α : Type} (f : α → α)
    (hf : Function.Involutive f) (S T : Set α) :
    T ⊆ f '' S ↔ f '' T ⊆ S := …
```

**theorem** `TGLExt.the_clause_is_exactly_a_commutant_inclusion` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **A DOBRA EXATA**: a cláusula do certificado É — sem perder nem
>     ganhar força — uma inclusão entre dois COMUTANTES. Dobrar em J é lícito porque J
>     pagou `J² = 1`; `conjByJ_commutant` faz o resto. É a única **equivalência** desta
>     pedra, e por isso a mais confiável.

```lean
theorem the_clause_is_exactly_a_commutant_inclusion (P : SiteProfile) :
    (commutantSet (towerImage P)
        ⊆ conjByJ P '' (commutantSet (commutantSet (towerImage P))))
      ↔ (commutantSet (conjByJ P '' (towerImage P))
        ⊆ commutantSet (commutantSet (towerImage P))) := …
```

**theorem** `TGLExt.the_generator_form_is_sufficient` (proof elided · prova elidida)

> [KERNEL] ⚠ ★★★★ **A FORMA DOS GERADORES É SUFICIENTE, E CUSTA FORÇA.** Ela
>     IMPLICA a cláusula (porque M ⊆ M″), mas a recíproca não vale em geral: troca-se
>     o bicomutante (abstrato) pela imagem da torre (concreta) **pagando em força**.
>     NÃO é redução — é condição suficiente, e o nome diz isso.

```lean
theorem the_generator_form_is_sufficient (P : SiteProfile)
    (h : commutantSet (towerImage P) ⊆ conjByJ P '' (towerImage P)) :
    commutantSet (towerImage P)
      ⊆ conjByJ P '' (commutantSet (commutantSet (towerImage P))) := …
```

**theorem** `TGLExt.the_two_forms_agree_iff_the_tower_is_closed` (proof elided · prova elidida)

> [KERNEL] ★★★ **E A DIFERENÇA TEM NOME**: as duas formas coincidem exatamente
>     quando a torre é fracamente fechada (M″ = M). **A força extra que a conjectura
>     cobra é, precisamente, o passo de densidade** — não um custo difuso.

```lean
theorem the_two_forms_agree_iff_the_tower_is_closed (P : SiteProfile)
    (hcl : commutantSet (commutantSet (towerImage P)) = towerImage P) :
    (commutantSet (towerImage P) ⊆ conjByJ P '' (towerImage P))
      ↔ (commutantSet (towerImage P)
        ⊆ conjByJ P '' (commutantSet (commutantSet (towerImage P)))) := …
```

**theorem** `TGLExt.one_half_is_already_paid` (proof elided · prova elidida)

> [KERNEL] ★★★ **E METADE JÁ ESTÁ PAGA**. Aqui só se registra, para que a
>     conjectura não seja confundida com o todo.

```lean
theorem one_half_is_already_paid (P : SiteProfile) :
    conjByJ P '' (towerImage P) ⊆ commutantSet (towerImage P) := …
```

**theorem** `TGLExt.the_generator_form_needs_nothing_about_J` (proof elided · prova elidida)

> [KERNEL] ⚠⚠ ★★★★★ **O DENTE CONTRA A PRÓPRIA PEDRA.** A implicação acima sai
>     **SEM USAR NADA DE J**: basta `M ⊆ M″` e a monotonia da imagem, e isso vale para
>     QUALQUER conjunto e QUALQUER mapa — nem involução, nem `conjByJ_commutant`, nem
>     `commutant_antitone`.
> 
>     Logo a frase *“J já pagou o custo, é só dobrar tudo nele”* **NÃO descreve esta
>     implicação**: quem a compra é `subset_bicommutant`, de graça. A prova de
>     `the_generator_form_is_sufficient` toma o caminho longo e por isso **atribui a J
>     um trabalho que J não faz**. Fica aqui o caminho curto, ao lado, para que a
>     pedra meça a si mesma.
> 
>     **Onde J de fato paga é na EQUIVALÊNCIA** (`the_clause_is_exactly_a_commutant_inclusion`):
>     a ida-e-volta NÃO sai deste atalho — ela precisa de J² = 1. É o único lugar desta
>     pedra em que o custo pago por J compra alguma coisa.

```lean
theorem the_generator_form_needs_nothing_about_J {A : Type} [Ring A]
    (f : A → A) (M : Set A) (h : commutantSet M ⊆ f '' M) :
    commutantSet M ⊆ f '' (commutantSet (commutantSet M)) := …
```

**def** `TGLExt.ProgrammerConjecture_JgeneratesTheCommutant`

> **[CONJECTURE — CONJECTURA DO PROGRAMADOR, 28/08/2026]** o comutante da torre é
>     COBERTO pela conjugada dos geradores.
> 
>     Não é teorema. Não é hipótese de nada selado. Não acende bandeira. É o alvo,
>     escrito com o nome que tem depois da dobra.

```lean
def ProgrammerConjecture_JgeneratesTheCommutant (P : SiteProfile) : Prop :=
  commutantSet (towerImage P) ⊆ conjByJ P '' (towerImage P)
```

**theorem** `TGLExt.the_conjecture_is_the_unpaid_half` (proof elided · prova elidida)

> [KERNEL] ★★★★ **A CONJECTURA É EXATAMENTE A METADE NÃO PAGA**: ela equivale à
>     IGUALDADE nos geradores, porque a outra inclusão já é teorema. É isto que a
>     torna um alvo e não um desejo.

```lean
theorem the_conjecture_is_the_unpaid_half (P : SiteProfile) :
    ProgrammerConjecture_JgeneratesTheCommutant P
      ↔ conjByJ P '' (towerImage P) = commutantSet (towerImage P) := …
```

**theorem** `TGLExt.the_conjecture_discharges_the_missing_clause` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **A CONJECTURA DESCARREGA A CLÁUSULA.** Se ela cair, a oitava
>     cláusula do certificado condicional cai junto — e o caminho é este, medido.

```lean
theorem the_conjecture_discharges_the_missing_clause (P : SiteProfile)
    (hc : ProgrammerConjecture_JgeneratesTheCommutant P) :
    commutantSet (towerImage P)
      ⊆ conjByJ P '' (commutantSet (commutantSet (towerImage P))) := …
```

**theorem** `TGLExt.the_target_is_the_v254_target` (proof elided · prova elidida)

> [KERNEL] ★★★ **E A DOBRA NÃO INVENTOU O ALVO**: a cláusula, escrita na forma da
>     v254, é a MESMA que a conjectura descarrega. Sem homônimo: é literalmente o
>     enunciado daquela pedra.

```lean
theorem the_target_is_the_v254_target (P : SiteProfile)
    (hc : ProgrammerConjecture_JgeneratesTheCommutant P) :
    (⋂ N, commutantSet (towerImageAt P N))
      ⊆ conjByJ P '' (commutantSet (commutantSet (towerImage P))) := …
```

**theorem** `TGLExt.the_conjecture_says_the_fractal_covers_the_commutant` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **A CONJECTURA É UMA AFIRMAÇÃO DE COBERTURA.** Desdobrada, ela diz
>     que a **união enumerável das conjugadas dos ANDARES** cobre o comutante inteiro.
> 
>     O nome que o operador deu a esta forma é **FRACTALIZAÇÃO**: cada andar é finito, o
>     encaixe é auto-similar, e a torre exaure sem preencher.
> 
>     Note a assimetria que a pedra inteira exibe: a imagem comuta com UNIÃO de graça
>     (`Set.image_iUnion`, hipótese nenhuma), e comuta com INTERSEÇÃO só por bijeção
>     (§A). A conjectura mora do lado LIVRE.
> 
>     ⚠ **CORREÇÃO DO OPERADOR (28/08), melhor que a frase que estava aqui**: *“é a
>     igualdade que tensiona o observador a procurar liberdade; na verdade **não há
>     grau de liberdade algum após a comutação**”*. A liberdade do lado da união não
>     é do OBJETO — é da PROCURA. E a rigidez TEM TEOREMA: sob involução, uma
>     inclusão só já força a igualdade (`the_conjecture_is_the_unpaid_half` aqui;
>     `JInvariant_iff_le` nos setores). Não sobra folga entre `≤` e `=`. Numa
>     dinâmica não-involutiva sobraria, e ESSA folga seria o grau de liberdade.

```lean
theorem the_conjecture_says_the_fractal_covers_the_commutant (P : SiteProfile) :
    ProgrammerConjecture_JgeneratesTheCommutant P
      ↔ commutantSet (towerImage P)
        ⊆ ⋃ N, conjByJ P '' (towerImageAt P N) := …
```

**theorem** `TGLExt.every_floor_acts_on_the_right_inside_the_commutant` (proof elided · prova elidida)

> [KERNEL] ★★★ **E O COMUTANTE CONTÉM A AÇÃO À DIREITA DE TODO ANDAR** — é o que
>     faz dele um objeto grande. Cada `rTowerPi P y` comuta com a torre inteira.

```lean
theorem every_floor_acts_on_the_right_inside_the_commutant (P : SiteProfile)
    {N : ℕ} (y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    rTowerPi P y ∈ commutantSet (towerImage P) := …
```

**theorem** `TGLExt.the_eighth_clause_is_an_equality_with_one_half_paid` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **A OITAVA CLÁUSULA É UMA IGUALDADE, E METADE DELA JÁ ESTÁ PAGA.**
>     Composição das peças de `TheConverseClauseReduced` (26/08) com a metade paga de
>     `TheConjugationOfOperators` (v243). Nenhuma peça é nova; a composição é.
> 
>     Objeto: o **BICOMUTANTE** `M″` — o fechado, que é o do certificado. NÃO os
>     geradores.

```lean
theorem the_eighth_clause_is_an_equality_with_one_half_paid (P : SiteProfile) :
    (commutantSet (towerImage P)
        ⊆ conjByJ P '' (commutantSet (commutantSet (towerImage P))))
      ↔ commutantSet (conjByJ P '' (towerImage P))
        = commutantSet (commutantSet (towerImage P)) := …
```

**theorem** `TGLExt.the_paid_half_of_the_eighth_clause` (proof elided · prova elidida)

> [KERNEL] ★★★★ **E A METADE PAGA, ISOLADA** — para que a dívida fique líquida: o que
>     falta é UMA inclusão, e a outra é teorema desde a v243.

```lean
theorem the_paid_half_of_the_eighth_clause (P : SiteProfile) :
    commutantSet (commutantSet (towerImage P))
      ⊆ commutantSet (conjByJ P '' (towerImage P)) := …
```

**theorem** `TGLExt.the_driver_is_still_where_it_is_fixed` (proof elided · prova elidida)

> [KERNEL] ★★★ **ONDE J NÃO OPERA, J É FIXO.** O DRIVER só dirige onde produz
>     diferença; no seu ponto fixo ele preserva sem operar — que é exatamente
>     `preserving_does_not_operate` (v270), aqui localizado. É o dente da
>     hermeticidade posto sobre o próprio J.

```lean
theorem the_driver_is_still_where_it_is_fixed (P : SiteProfile)
    (T : TowerHilbert P →L[ℂ] TowerHilbert P) :
    ¬ Operates (conjByJ P) T ↔ conjByJ P T = T := …
```

**theorem** `TGLExt.the_driver_witnesses_being` (proof elided · prova elidida)

> [KERNEL] ★★★★ **E ONDE ELE OPERA, ELE PRESERVA — LOGO É TESTEMUNHA DO SER.**
>     Se J move o ponto e não move o invariante, `Being` está habitado por J. O
>     DRIVER é a operação que paga o custo e volta.

```lean
theorem the_driver_witnesses_being (P : SiteProfile) {I : Type}
    (Id : (TowerHilbert P →L[ℂ] TowerHilbert P) → I)
    (T : TowerHilbert P →L[ℂ] TowerHilbert P)
    (hmove : conjByJ P T ≠ T) (hkeep : Id (conjByJ P T) = Id T) :
    Being Id T := …
```

### `TGLExt.TheGravitonIsTheConjugatedPhase` · v274 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheGravitonIsTheConjugatedPhase.lean)

> # A FASE CONJUGADA É O GRÁVITON — a cadeia J = LUZ = GRÁVITON, medida
>   [TGLExt — a pedra de 28/08/2026]
>
> ## A correção do operador, e o erro que ela desfaz
>
> Eu havia lido o aviso de `TheLightInterface` — *"`genK` é o gerador da rotação
> transversal (`SO(2)`), **não** o `J` modular antilinear"* — e concluído que a cadeia
> `J = LUZ = GRÁVITON` seria **homônimo**. **Errado, e a razão é exatamente a que o
> operador deu:**
>
> > *"não é homônimo. O nome da LUZ conjugada em sua dualidade é Gráviton. A luz
> > projetada é dual; ela só é conjugada na fase gráviton, que é a inscrição.
> > Portanto, J = LUZ = GRÁVITON."*
>
> O aviso do arquivo é **verdadeiro e irrelevante para a cadeia**: ele fala de `genK`,
> que é ℂ-linear e **preserva** cada fase (autovetor de peso ±i). A cadeia não vive em
> `genK` — vive na **conjugação**, que é o que **troca** as fases. Dois atos distintos
> sobre os mesmos objetos: um preserva, o outro conjuga. Concluir do primeiro contra o
> segundo foi inferência minha, não leitura do kernel.
>
> ## O que a medida devolveu `[REAL]`
>
> Lidas as definições em `TheLightInterface`:
>
> ```
> lightPlus  = (1,  i)        rootPlus  = h₊ + i·h×
> lightMinus = (1, −i)        rootMinus = h₊ − i·h×
> h₊ = !![1,0;0,−1]           h× = !![0,1;1,0]        (AMBAS REAIS)
> ```
>
> Logo, **por conta exata e não por leitura**:
>
> * ★★★★ `conjugation_exchanges_the_light_phases` — `conj(ε₊) = ε₋`;
> * ★★★★ `conjugation_exchanges_the_graviton_phases` — `conj(h₊) = h₋`, porque as duas
>   polarizações são reais e só o `i` muda de sinal;
> * ★★★★★ `the_conjugation_crosses_the_squaring` — **e ela ATRAVESSA O QUADRADO**:
>   conjugar a luz e então elevar ao quadrado dá o mesmo que elevar ao quadrado e então
>   conjugar o gráviton. A conjugação **entrelaça os dois níveis**. Com
>   `the_light_squares_to_the_graviton` (ε⊗ε = h, já teorema), isto é o conteúdo formal
>   da frase *"a luz só é conjugada na fase gráviton"*.
>
> * ★★★ `the_generator_preserves_what_the_conjugation_exchanges` — **o DENTE que desfaz
>   a minha inferência**: `genK` deixa cada fase onde está (autovetor), enquanto a
>   conjugação as troca, e as duas fases são distintas. `genK ≠ conjugação` é verdade —
>   e é exatamente por isso que o aviso sobre `genK` nada diz sobre esta cadeia.
>
> ## O que NÃO se prova aqui, e vai dito
>
> `[ONTO]` — a identificação `J = LUZ = GRÁVITON` continua leitura do operador. O que
> esta pedra inscreve é a **forma** dela: que a conjugação age coerentemente nos dois
> níveis e comuta com a inscrição (o quadrado). Nenhum teorema aqui menciona `J` modular,
> `towerJ`, `conjByJ`, β ou o gráviton físico.
>
> `[NÃO É O J MODULAR]` — a conjugação desta pedra é a conjugação complexa entrada a
> entrada em `Fin 2`, na face finita transversal. Ligá-la ao `towerJ` da torre é obra
> que **não está feita** e não se insinua aqui.
>
> `[NÃO MOVE O GATE]` — nada aqui acende bandeira. β jamais entra. Sem sorry, sem axiom.

**theorem** `TGLExt.conjugation_exchanges_the_light_phases` (proof elided · prova elidida)

> [KERNEL] ★★★★ **A CONJUGAÇÃO TROCA AS FASES DA LUZ**: `conj(ε₊) = ε₋`.
>     A dualidade da luz projetada É a conjugação.

```lean
theorem conjugation_exchanges_the_light_phases :
    (fun i => star (lightPlus i)) = lightMinus := …
```

**theorem** `TGLExt.conjugation_exchanges_the_graviton_phases` (proof elided · prova elidida)

> [KERNEL] ★★★★ **E TROCA AS FASES DO GRÁVITON**: `conj(h₊) = h₋`. Vale porque as
>     duas polarizações `h₊` e `h×` são REAIS — só o `i` muda de sinal.

```lean
theorem conjugation_exchanges_the_graviton_phases :
    rootPlus.map star = rootMinus := …
```

**theorem** `TGLExt.the_conjugation_crosses_the_squaring` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **A CONJUGAÇÃO ATRAVESSA O QUADRADO.** Conjugar a luz e então
>     elevar ao quadrado é o mesmo que elevar ao quadrado e então conjugar o gráviton:
> 
>       `(conj ε) ⊗ (conj ε) = conj (ε ⊗ ε)`
> 
>     Com `the_light_squares_to_the_graviton` (`ε ⊗ ε = h`), isto é o conteúdo formal de
>     *"a luz só é conjugada na fase gráviton, que é a inscrição"*: **a conjugação e a
>     inscrição comutam**, e por isso a fase conjugada da luz É a fase conjugada do
>     gráviton — não duas coisas com o mesmo nome.

```lean
theorem the_conjugation_crosses_the_squaring :
    vecMulVec (fun i => star (lightPlus i)) (fun i => star (lightPlus i))
      = (vecMulVec lightPlus lightPlus).map star := …
```

**theorem** `TGLExt.the_conjugated_light_squares_to_the_minus_graviton` (proof elided · prova elidida)

> [KERNEL] ★★★★ **E O CIRCUITO FECHA NO GRÁVITON `−`**: a luz conjugada, elevada ao
>     quadrado, É a polarização `−` do gráviton. É a cadeia inteira num enunciado.

```lean
theorem the_conjugated_light_squares_to_the_minus_graviton :
    vecMulVec (fun i => star (lightPlus i)) (fun i => star (lightPlus i)) = rootMinus := …
```

**theorem** `TGLExt.the_generator_preserves_what_the_conjugation_exchanges` (proof elided · prova elidida)

> [KERNEL] ★★★ **O GERADOR PRESERVA O QUE A CONJUGAÇÃO TROCA.** `genK` deixa cada
>     fase onde está (é autovetor, peso `±i`); a conjugação as **permuta**; e as duas
>     fases são distintas.
> 
>     Logo `genK` e a conjugação fazem coisas DIFERENTES sobre os mesmos objetos — e o
>     aviso de `TheLightInterface` (*"`genK` não é o `J` modular"*), que é verdadeiro,
>     **nada diz** sobre a conjugação. Foi essa inferência que eu errei, e este teorema
>     existe para que ela não se repita.

```lean
theorem the_generator_preserves_what_the_conjugation_exchanges :
    genK.mulVec lightPlus = Complex.I • lightPlus
    ∧ (fun i => star (lightPlus i)) = lightMinus
    ∧ lightPlus ≠ lightMinus := …
```

### `TGLExt.TheImageAndTheReading` · v274 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheImageAndTheReading.lean)

> # A IMAGEM E A LEITURA — três casos que parecem dois
>   [TGLExt — a pedra de 28/08/2026]
>
> ## A tipagem do operador
>
> > *"toda imagem é a representação do zero absoluto, contida em sua totalidade sem
> > expressão até que seja traduzida em linguagem"* · *"o recorte geométrico das formas
> > exige um leitor; sem esse leitor, a fase simplesmente não existe como forma"* ·
> > *"o contorno é a fronteira = operador de consciência = observador"*.
>
> E a precisão que ele exigiu, que é a razão desta pedra existir:
>
> > **`sem leitura ≠ ausência de conteúdo;  sem leitura = ausência de forma expressa`**
>
> ## O que esta pedra acrescenta, e por que não é o que já havia
>
> O kernel já tinha os dois extremos: `a_single_outcome_separates_nothing` e
> `the_pair_separates` (v270), e a hermeticidade em `boundary_is_the_only_exception`
> (`FullStaticWitness ↔ ∀ i, d i = 0`). O que **não** havia é a **separação dos três
> casos** — e sem ela os dois últimos se confundem, que é justamente o que o operador
> mandou não confundir:
>
> | caso | o objeto | a leitura | há forma? |
> |---|---|---|---|
> | 1 | tem contraste | separante | **sim** |
> | 2 | tem contraste | constante | **não** — a IMAGEM NÃO LIDA |
> | 3 | **sem** contraste | qualquer | **não** — `0_abs` / hermeticidade |
>
> ★★★★★ `the_unread_image_is_not_the_absolute_zero` — **os casos 2 e 3 são
> distintos**: no 2 **existe** leitura que produziria forma; no 3 **não existe
> nenhuma**. É a frase do operador em teorema: *conter* não é *aparecer*, e *não
> aparecer* tem duas causas incompatíveis.
>
> ★★★ `the_reader_adds_condition_not_content` — e a imagem é **literalmente a mesma**
> nos dois lados do caso 2/1: só o mapa muda. O leitor não acrescenta conteúdo;
> acrescenta a condição sob a qual o conteúdo pode aparecer.
>
> ## O que NÃO se prova aqui, e vai dito
>
> `[ONTO]` — `IMAGEM = Rep(0_abs)`, `contorno = fronteira = observador`, e a cadeia
> `0_abs → LEITOR → RECORTE → INSCRIÇÃO → FORMA → NOME` são leitura do operador.
> Nenhum teorema desta pedra menciona `0_abs`, `1_abs`, β, imagem, consciência ou
> observador. O que se prova é a **forma** da distinção: três casos, e o terceiro não
> é o segundo.
>
> `[JÁ EXISTE, NÃO SE DUPLICA]` — o **contorno** já é bancada no artefato
> (`prove_contour_theory`, com a correção ontológica do próprio operador: *"0_abs NÃO
> tem espelho; quem tem espelho é 0_mod"*), e o **observador** já é objeto de kernel
> (`TGLExt/ObserverInside.lean`: `observerProj`, `flow_delivers_to_the_observer`).
> Esta pedra **cita e não refaz**.
>
> `[NÃO MOVE O GATE]` — nada aqui acende bandeira. β jamais entra. Sem sorry, sem axiom.

**def** `TGLExt.HasContrast`

> **CONTRASTE**: o objeto tem ao menos uma diferença. É o que a imagem *contém*.

```lean
def HasContrast (I : Type) : Prop := ∃ x y : I, x ≠ y
```

**def** `TGLExt.Separates`

> **SEPARAÇÃO**: a leitura afirma alguma diferença como diferença. É o que
>     *aparece*. Note que é propriedade do MAPA, não do objeto.

```lean
def Separates {I V : Type} (R : I → V) : Prop := ∃ x y : I, R x ≠ R y
```

**theorem** `TGLExt.separates_needs_contrast` (proof elided · prova elidida)

> [KERNEL] ★★ **SEPARAR EXIGE CONTRASTE**: nenhuma leitura inventa diferença que o
>     objeto não tenha. O leitor não acrescenta conteúdo.

```lean
theorem separates_needs_contrast {I V : Type} (R : I → V) (h : Separates R) :
    HasContrast I := …
```

**theorem** `TGLExt.a_separating_reading_yields_form` (proof elided · prova elidida)

> [KERNEL] ★★★ **CASO 1 — há contraste e a leitura separa: HÁ FORMA.**

```lean
theorem a_separating_reading_yields_form :
    ∃ (I V : Type) (R : I → V), HasContrast I ∧ Separates R := …
```

**theorem** `TGLExt.the_unread_image_yields_no_form` (proof elided · prova elidida)

> [KERNEL] ★★★★ **CASO 2 — há contraste e a leitura NÃO separa: A IMAGEM NÃO
>     LIDA.** O conteúdo está inteiro no objeto; nenhuma forma é expressa.

```lean
theorem the_unread_image_yields_no_form :
    ∃ (I V : Type) (R : I → V), HasContrast I ∧ ¬ Separates R := …
```

**theorem** `TGLExt.without_contrast_no_reading_yields_form` (proof elided · prova elidida)

> [KERNEL] ★★★★ **CASO 3 — sem contraste, NENHUMA leitura produz forma.** É a
>     hermeticidade: onde não há diferença, não há o que ler, e a lente não importa.

```lean
theorem without_contrast_no_reading_yields_form {I V : Type}
    (hI : ¬ HasContrast I) (R : I → V) : ¬ Separates R := …
```

**theorem** `TGLExt.the_unread_image_is_not_the_absolute_zero` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **A IMAGEM NÃO LIDA NÃO É O ZERO ABSOLUTO.** No caso 2 **existe**
>     leitura que produziria forma; no caso 3 **não existe nenhuma**. Logo *não
>     aparecer* tem **duas causas incompatíveis**, e confundi-las é o erro que esta
>     pedra existe para impedir:
> 
>       `sem leitura ≠ ausência de conteúdo;  sem leitura = ausência de forma expressa`
> 
>     O mesmo objeto (`Bool`) admite as duas leituras. O que muda é o mapa.

```lean
theorem the_unread_image_is_not_the_absolute_zero :
    ∃ I : Type,
      HasContrast I
      ∧ (∃ (V : Type) (R : I → V), ¬ Separates R)
      ∧ (∃ (V : Type) (R : I → V), Separates R) := …
```

**theorem** `TGLExt.the_reader_adds_condition_not_content` (proof elided · prova elidida)

> [KERNEL] ★★★ **O LEITOR ACRESCENTA CONDIÇÃO, NÃO CONTEÚDO.** O objeto é o MESMO
>     termo nos dois ramos acima — só o mapa difere. E a direção da dependência é
>     unilateral (`separates_needs_contrast`): o contraste é condição da separação, e
>     a separação nunca cria contraste.
> 
>     *Conter* e *aparecer* são, portanto, coisas distintas com ordem fixa entre elas.

```lean
theorem the_reader_adds_condition_not_content {I V W : Type}
    (R : I → V) (S : I → W) (hR : Separates R) (hS : ¬ Separates S) :
    HasContrast I ∧ ¬ Separates S := …
```

**theorem** `TGLExt.the_lens_is_irrelevant_exactly_where_there_is_nothing_to_read` (proof elided · prova elidida)

> [KERNEL] ★★★ **E O CASO 3 É EXATAMENTE ONDE A LEITURA DA v270 NÃO TEM O QUE
>     DESCER.** `the_reading_descends_for_any_lens` diz que a EXISTÊNCIA do registro
>     não depende de acertar a lente; este teorema diz o complementar: quando não há
>     contraste, **nenhuma** lente serve — não por falha da lente, mas por ausência do
>     que ler. As duas frases são compatíveis e delimitam-se mutuamente.

```lean
theorem the_lens_is_irrelevant_exactly_where_there_is_nothing_to_read
    {I : Type} (hI : ¬ HasContrast I) :
    ∀ (V : Type) (R : I → V), ¬ Separates R := …
```

### `TGLExt.TheImportedCommutation` · v274 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheImportedCommutation.lean)

> # A COMUTAÇÃO IMPORTADA — Tomita como `[KNOWN]`, com a ponte MEDIDA campo a campo
>   [TGLExt — a pedra de 28/08/2026]
>
> ## A ordem do operador
>
> > *"Importo a densidade como `[KNOWN]` com ponte medida, isso já está resolvido."* ·
> > *"o que me interessa é o fecho forte, não ficar criando mais teoremas."*
>
> E a regra que autoriza: *"levar como `[KNOWN]` não é falta de prova, é usar prova
> emprestada; não preciso pagar o preço de nada que já foi pago antes de mim"* (27/08).
>
> ## O que a medida devolveu, e é o motivo desta pedra ser curta
>
> As **TRÊS hipóteses** do teorema de comutação estão **PROVADAS nesta árvore**, no
> objeto **infinito**, incondicionalmente:
>
> | hipótese de Tomita | teorema da casa |
> |---|---|
> | M é álgebra de von Neumann | `theFactorObject P : VonNeumannAlgebra (TowerHilbert P)` |
> | Ω é **cíclico** para M | `factor_omega_cyclic` |
> | Ω é **separante** para M | `factor_omega_separating` (Reeh–Schlieder) |
>
> Logo o que se toma emprestado **não é hipótese nenhuma** — é a **conclusão**, e só ela.
>
> ## ⚠ UMA CORREÇÃO AO PLANO ANUNCIADO, feita antes de escrever
>
> Eu anunciara **cinco** campos, separando *"`towerJ` é o J modular do par"* (nosso) de
> *"para esse J, `J M J = M′"`* (literatura). **A medida colapsou os dois.** Sem `S` e
> `Δ` construídos na torre — e eles **não existem**: a única função crua
> `TowerHilbert P → TowerHilbert P` da árvore é o próprio `towerJ` — as duas frases
> **não são separáveis no vocabulário atual**. Fingir a separação seria inventar um
> campo que a árvore não sabe enunciar.
>
> Então a estrutura tem **quatro** campos: três descarregados, **um** importado.
>
> ## O RESÍDUO NOMEADO, para que a dívida fique cobrável
>
> Para separar de verdade as duas frases, falta **construir `S` e `Δ` na torre** — e o
> padrão inteiro **já existe um andar abaixo**, na face finita: `Sop_tomita`
> (`S(xΩ) = x†Ω`) e `J_deltaHalf` (`S = J∘Δ^{1/2}`), em `FiniteTomita`/`FiniteGNSNoCompletion`.
> E a **fórmula bate**: `towerJ` estende `a ↦ ρ^{1/2}·a†·ρ^{-1/2}`, que é exatamente a
> conjugação modular na convenção GNS com `Ω = [1]` e produto `Tr(ρ a†b)`.
>
> ⚠ E um descompasso medido, que fica dito: `towerJ` usa `√ρ`; `modTwist` (o adjunto
> modular da ação à direita, `rTowerPi_star`) usa `ρ` cheio. **Zero teoremas os
> relacionam.** Levantar `S` por densidade é o passo, e é o que a árvore já faz de
> rotina (`towerJ_add`, `towerJ_norm`, `towerJ_involutive` saíram todos assim).
>
> ## A disciplina do modo IMPORTADO
>
> * a bandeira é **`gpi_`**, jamais `gpf_` — **importar não acende preço pago**, e o
>   razonete mantém os dois modos separados por construção;
> * `the_hypotheses_alone_are_equivalent_to_true` — as três hipóteses **sozinhas** são
>   equivalentes a `True`, logo não decidem nada;
> * ⚠ e o nome da descarga é `discharge_the_clause_by_import`: `discharge_by_import`
>   JÁ EXISTE em `TheImportedEquilibrium` (v253), e **só o build do ROOT pegou a
>   colisão** — a mesma lição da v259, confirmada pela segunda vez;
> * nada aqui prova a oitava cláusula: `red_clause_JMJ_contains` **cont …

**structure** `TGLExt.CommutationInput`

> **[IMPORTED]** Os dados do teorema de comutação para o par `(M, Ω)` desta torre.
> 
>     Os campos `cyclic`, `separating` e `vacuum_fixed` são **hipóteses do teorema
>     importado que esta árvore JÁ PROVA** — entram como campos para que a ponte seja
>     **medida**, não presumida (`the_hypotheses_are_discharged_in_house`).
> 
>     O campo `commutation` é a **CONCLUSÃO IMPORTADA**, e é o único que esta árvore
>     não paga.

```lean
structure CommutationInput (P : SiteProfile) : Prop where
  /-- (i) Ω é CÍCLICO para o fator — cf. `factor_omega_cyclic`. -/
  cyclic : Dense ((fun T : TowerHilbert P →L[ℂ] TowerHilbert P => T (hOmega P)) ''
    (theFactorObject P : Set (TowerHilbert P →L[ℂ] TowerHilbert P)))
  /-- (ii) Ω é SEPARANTE para o fator — cf. `factor_omega_separating`. -/
  separating : ∀ A : TowerHilbert P →L[ℂ] TowerHilbert P,
    A ∈ theFactorObject P → A (hOmega P) = 0 → A = 0
  /-- (iii) J fixa o vácuo — cf. `towerJ_fixes_hOmega`. -/
  vacuum_fixed : towerJ P (hOmega P) = hOmega P
  /-- (iv) ⚠ **A CONCLUSÃO IMPORTADA** `[KNOWN]`: o teorema de comutação de
      Tomita–Takesaki para este par. **É o ÚNICO campo que esta árvore não prova.** -/
  commutation : commutantSet (towerImage P)
    ⊆ conjByJ P '' (commutantSet (commutantSet (towerImage P)))
```

**theorem** `TGLExt.the_hypotheses_are_discharged_in_house` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **AS TRÊS HIPÓTESES SÃO DESCARREGADAS EM CASA.** Nenhuma delas é
>     tomada emprestada: as três são teoremas desta árvore, no objeto infinito.
> 
>     É isto que torna a importação honesta — o que se pede ao mundo é **a conclusão**,
>     e nada além.

```lean
theorem the_hypotheses_are_discharged_in_house (P : SiteProfile) :
    Dense ((fun T : TowerHilbert P →L[ℂ] TowerHilbert P => T (hOmega P)) ''
        (theFactorObject P : Set (TowerHilbert P →L[ℂ] TowerHilbert P)))
    ∧ (∀ A : TowerHilbert P →L[ℂ] TowerHilbert P,
        A ∈ theFactorObject P → A (hOmega P) = 0 → A = 0)
    ∧ towerJ P (hOmega P) = hOmega P := …
```

**theorem** `TGLExt.the_input_is_one_field` (proof elided · prova elidida)

> [KERNEL] ★★★★ **A ESTRUTURA REDUZ-SE A UM CAMPO SÓ.** Dado o campo importado, os
>     outros três vêm de graça — logo `CommutationInput` **não é uma lista de dívidas**:
>     é **uma** dívida, com três testemunhas já pagas em volta.

```lean
theorem the_input_is_one_field (P : SiteProfile)
    (hc : commutantSet (towerImage P)
      ⊆ conjByJ P '' (commutantSet (commutantSet (towerImage P)))) :
    CommutationInput P := …
```

**theorem** `TGLExt.discharge_the_clause_by_import` (proof elided · prova elidida)

> [KERNEL] ★★★★ **A DESCARGA POR IMPORTAÇÃO**: com o dado importado, a oitava
>     cláusula do certificado condicional está paga — **no modo IMPORTED**.

```lean
theorem discharge_the_clause_by_import (P : SiteProfile) (I : CommutationInput P) :
    commutantSet (towerImage P)
      ⊆ conjByJ P '' (commutantSet (commutantSet (towerImage P))) := …
```

**theorem** `TGLExt.imported_commutation_gives_the_equality` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **E, DOBRADA, ELA É A IGUALDADE.** Compondo com a metade já paga
>     (`the_paid_half_of_the_eighth_clause`), o dado importado devolve a IGUALDADE de
>     comutantes — o teorema de comutação na forma que esta torre usa.

```lean
theorem imported_commutation_gives_the_equality (P : SiteProfile)
    (I : CommutationInput P) :
    commutantSet (conjByJ P '' (towerImage P))
      = commutantSet (commutantSet (towerImage P)) := …
```

**theorem** `TGLExt.the_hypotheses_alone_are_equivalent_to_true` (proof elided · prova elidida)

> [KERNEL] ⚠ ★★★★★ **AS HIPÓTESES SOZINHAS SÃO EQUIVALENTES A `True`** — e por
>     isso **não decidem nada**. Elas são teoremas incondicionais desta árvore; a
>     conjunção de teoremas não carrega informação alguma sobre a cláusula.
> 
>     Este é o dente que impede a leitura falsa *“as hipóteses estão pagas, logo a
>     cláusula está paga”*. **O que paga é o campo importado, e só ele.**
> 
>     ⚠ Escrito assim de propósito: a primeira redação desta pedra provava literalmente
>     `True` — o mesmo defeito da v248, pago na v262. Um `↔ True` **derivado dos
>     teoremas** diz algo; um `True` provado por `trivial` não diz nada.

```lean
theorem the_hypotheses_alone_are_equivalent_to_true (P : SiteProfile) :
    (Dense ((fun T : TowerHilbert P →L[ℂ] TowerHilbert P => T (hOmega P)) ''
        (theFactorObject P : Set (TowerHilbert P →L[ℂ] TowerHilbert P)))
      ∧ (∀ A : TowerHilbert P →L[ℂ] TowerHilbert P,
          A ∈ theFactorObject P → A (hOmega P) = 0 → A = 0)
      ∧ towerJ P (hOmega P) = hOmega P) ↔ True := …
```

### `TGLExt.TheAtermation` · v289 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheAtermation.lean)

> # A ATERMAÇÃO — o processo reduzido ao termo, e o ambiente quitado
>   [TGLExt — a pedra de 29/08/2026]
>
> ## A cunhagem do operador
>
> > *"falta eu cunhar a **atermação** da TGL — transformar a física em TERMO. Não sei como
> > se chama quando se termina um código e se queima o restante do ambiente."*
>
> O nome técnico mais próximo é **reificação seguida de teardown**. A cunhagem do operador
> junta as duas numa operação só:
>
> ```
> (processo, ambiente)  ──atermação──▶  (termo, ∅)
> ```
>
> E ela **já tinha sombra formal no kernel**, sem nome: a compressão pelo canto de posto 1.
>
> ## O que se prova `[REAL]`
>
> Sobre `bellProjector` (`TGL/GravitonShadow`, com `bell_idem` e `bell_star` desde antes):
>
> * ★★★★ `atermation_reifies` — **o processo vira termo**: qualquer `y` comprimido devolve
>   `Tr(P·y) • P`. O que sai não é `y` reduzido: é **um número sobre o Nome**;
> * ★★★★★ `atermation_fixes_the_term` — **o termo é ponto fixo com autovalor 1**:
>   `ater(P) = P`. Atermar o que já é termo devolve o termo. Isto é a resposta exata à
>   pergunta *"é possível transformar a TGL em matriz de vetor único e autovalor um?"* —
>   o objeto já existia; faltava o nome;
> * ★★★★★ `atermation_is_irreversible` — **e o ambiente NÃO volta**. Existem `y ≠ z` com
>   `ater(y) = ater(z)`. A atermação **não é injetora**, e é por isso que ela é um *termo*
>   e não uma mudança de base. **Queimar o ambiente é teorema, não retórica.**
>
> ## ⚠ A DISTINÇÃO QUE O OPERADOR JÁ TINHA LEVANTADO, e que o kernel resolve
>
> Ele definiu também `1_abs = I/d` (maximamente misturado), que tem **posto `d`**, não 1.
> Isso parecia tensão com `TGL = projetor de posto 1`. **Não é** — e a resolução é anterior:
>
> `the_two_indices_agree_only_at_the_atom` (v256): `1/d = 1/d² ↔ d = 1`.
>
> ★ **Os dois só coincidem no átomo.** `I/d` é a identidade **distribuída**; o projetor de
> posto 1 é a identidade **atermada**. São as duas pontas da mesma operação:
>
> ```
> I/d  ──processo──▶  ater  ──▶  P,  com  τ(P) = 1 = ω(I)
> ```
>
> ## ⚠ O QUE ISTO NÃO É
>
> **Não é** a TGL. É a **forma** da atermação — a operação, com o seu ponto fixo e a sua
> irreversibilidade. Nenhum teorema aqui menciona β, TGL, física ou 1_abs.
>
> **Não é** ligação a `P_F`, a `firstAtom`, ao `p` de `NameRelation` nem ao canto da rede —
> `TheNonMinimalCoupling` já declara essa ausência, e ela permanece. **São projetores de
> posto 1 em espaços diferentes, e nada os identifica.**
>
> `[ONTO]` — *"TGL = atermação da física"* é leitura do operador. O que se inscreve é a
> operação, e o dente de que ela não volta.
>
> β jamais literal. Sem sorry, sem axiom. Nada aqui acende bandeira nem move o gate.

**def** `TGLExt.atermation`

> **A ATERMAÇÃO**: comprimir pelo canto. `ater(y) = P·y·P`.
> 
>     Reificação e teardown na mesma conta: o que sobrevive vira coeficiente sobre o
>     Nome, e o que era ortogonal não deixa rastro.

```lean
def atermation (y : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ) :
    Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ :=
  bellProjector * y * bellProjector
```

**theorem** `TGLExt.atermation_reifies` (proof elided · prova elidida)

> [KERNEL] ★★★★ **A ATERMAÇÃO REIFICA**: o que sai é `Tr(P·y)` vezes o Nome.
> 
>     Não é `y` reduzido — é **um número sobre `P`**. O termo carrega a medida do
>     processo, e não o processo.

```lean
theorem atermation_reifies (y : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ) :
    atermation y = (Matrix.trace (bellProjector * y)) • bellProjector := …
```

**theorem** `TGLExt.atermation_fixes_the_term` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **O TERMO É PONTO FIXO DA ATERMAÇÃO**: `ater(P) = P`.
> 
>     Atermar o que já é termo devolve o termo — **autovalor exatamente 1**. É a resposta
>     à pergunta do operador (*"matriz de vetor único e autovalor um?"*): o objeto já
>     existia no kernel; o que faltava era o nome da operação que o produz.
> 
>     A prova é `bell_idem`, de antes desta pedra.

```lean
theorem atermation_fixes_the_term : atermation bellProjector = bellProjector := …
```

**theorem** `TGLExt.atermation_is_irreversible` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **A ATERMAÇÃO É IRREVERSÍVEL.** Existem `y ≠ z` com
>     `ater(y) = ater(z)` — a operação **não é injetora**.
> 
>     É este teorema que faz dela uma *atermação* e não uma mudança de base: o ambiente
>     que produziu o termo **não é recuperável do termo**. Queimar o contexto é
>     consequência da conta, não figura de linguagem.
> 
>     Testemunhas: `0` e o projetor complementar `1 − P`. Ambos são aniquilados, e são
>     distintos porque `P ≠ 1`: na entrada `(0,0)` o Nome vale `½` e a identidade vale `1`.
>     **O Nome não é o todo** — e é essa diferença que dá a irreversibilidade.

```lean
theorem atermation_is_irreversible :
    ∃ y z : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ,
      y ≠ z ∧ atermation y = atermation z := …
```

### `TGLExt.TheClassicalImport` · v289 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheClassicalImport.lean)

> # A IMPORTAÇÃO NA FORMA CLÁSSICA — o campo importado É `R′ = M″`
>   [TGLExt — a pedra de 28/08/2026]
>
> ## O que esta pedra faz
>
> Duas pedras de hoje ficaram lado a lado sem se tocarem:
>
> * `TheImportedCommutation` — a estrutura `CommutationInput`, três hipóteses
>   descarregadas em casa e **um** campo importado, escrito na linguagem modular
>   (`M′ ⊆ J·M″·J`);
> * `TheDebtWithoutJ` — a mesma cláusula **sem `J`**, na forma em que a literatura
>   a reconhece: `R′ = M″`, o comutante da ação à DIREITA contra o bicomutante da
>   ESQUERDA.
>
> Esta pedra **solda as duas**: o campo importado e a forma clássica são a **mesma
> proposição**, e a soldagem é uma **equivalência**, nas duas direções:
>
> * ★★★★★ `the_imported_field_is_the_classical_theorem` — `CommutationInput P ↔ R′ = M″`.
>   Ida: do dado importado sai a igualdade clássica. Volta: da igualdade clássica
>   **constrói-se** o `CommutationInput` inteiro (as outras três hipóteses vêm de
>   graça, por `the_input_is_one_field`);
> * ★★★★ `the_classical_import_needs_only_one_inclusion` — e como a metade fácil já é
>   teorema, basta **uma inclusão**: `CommutationInput P ↔ R′ ⊆ M″`. A estrutura de
>   quatro campos reduz-se, medida, a **uma inclusão de conjuntos**.
>
> ## ⚠ O QUE ISTO É, e o que NÃO É
>
> **É** tradução exata entre dois enunciados da MESMA dívida. A dívida **não encolhe**
> e nada aqui a paga: quem quiser o `CommutationInput` continua tendo de trazer a
> conclusão de fora.
>
> **NÃO É** prova de nada. `red_clause_JMJ_contains` continua apagada — o nome
> `qgConverse_JMJ_contains_commutant` continua sem referente, e esta pedra não o
> define nem o menciona como declaração. Nenhuma bandeira `gpf_` acende: o que esta
> pedra habilita vive no **modo `gpi_`**, o modo da importação, como a v274.
>
> ⚠ E o dente contra a leitura falsa fica ao lado: `the_easy_half_alone_is_equivalent_to_true`
> — a metade fácil, **sozinha**, é equivalente a `True`, logo não decide nada. Ter
> metade paga não é ter a cláusula.
>
> β jamais literal. Sem sorry. Nada aqui move o gate.

**theorem** `TGLExt.classical_commutation_from_the_imported_field` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **DO CAMPO IMPORTADO SAI `R′ = M″`.** O dado que se toma
>     emprestado, lido na forma clássica do teorema de comutação: o comutante da ação
>     à DIREITA é exatamente o bicomutante da ESQUERDA — sem `J` no enunciado.

```lean
theorem classical_commutation_from_the_imported_field (P : SiteProfile)
    (I : CommutationInput P) :
    commutantSet (rTowerImage P) = commutantSet (commutantSet (towerImage P)) := …
```

**theorem** `TGLExt.imported_field_from_classical_commutation` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **E DA FORMA CLÁSSICA CONSTRÓI-SE O `CommutationInput` INTEIRO.**
>     Quem trouxer `R′ = M″` — de onde quer que traga — recebe a estrutura de quatro
>     campos completa: os outros três são teoremas desta árvore
>     (`the_input_is_one_field`).

```lean
theorem imported_field_from_classical_commutation (P : SiteProfile)
    (h : commutantSet (rTowerImage P) = commutantSet (commutantSet (towerImage P))) :
    CommutationInput P := …
```

**theorem** `TGLExt.the_imported_field_is_the_classical_theorem` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **O CAMPO IMPORTADO **É** O TEOREMA DE COMUTAÇÃO CLÁSSICO.**
>     Equivalência, não implicação: `CommutationInput P` e `R′ = M″` são a mesma
>     proposição, escrita em dois vocabulários.
> 
>     O valor é de **cobrança**: a dívida sai da linguagem modular desta torre e passa
>     a poder ser citada pelo nome na literatura — e, citada, cai por importação sem
>     que nenhuma bandeira de preço pago acenda.

```lean
theorem the_imported_field_is_the_classical_theorem (P : SiteProfile) :
    CommutationInput P
      ↔ commutantSet (rTowerImage P) = commutantSet (commutantSet (towerImage P)) := …
```

**theorem** `TGLExt.the_classical_import_needs_only_one_inclusion` (proof elided · prova elidida)

> [KERNEL] ★★★★ **E BASTA UMA INCLUSÃO.** Como `M″ ⊆ R′` já é teorema
>     (`the_easy_half_without_J`), a estrutura inteira de quatro campos é equivalente a
>     **uma única inclusão de conjuntos**: `R′ ⊆ M″`.
> 
>     Esta é a forma mínima da dívida depois do trabalho de hoje — nem `J`, nem
>     igualdade, nem quatro campos: **uma inclusão.**

```lean
theorem the_classical_import_needs_only_one_inclusion (P : SiteProfile) :
    CommutationInput P
      ↔ commutantSet (rTowerImage P) ⊆ commutantSet (commutantSet (towerImage P)) := …
```

**theorem** `TGLExt.the_easy_half_alone_is_equivalent_to_true` (proof elided · prova elidida)

> [KERNEL] ⚠ ★★★★★ **A METADE FÁCIL, SOZINHA, É EQUIVALENTE A `True`** — e por isso
>     **não decide nada**. Ela é teorema incondicional desta árvore
>     (`the_easy_half_without_J`), e teorema não carrega informação sobre a cláusula.
> 
>     Este é o dente que impede a leitura falsa *"metade da igualdade já está paga, logo
>     a igualdade está quase paga"*. O que falta é a **outra** inclusão, e ela é o
>     teorema de comutação — analítico, `[KNOWN]`, importado, jamais provado aqui.
> 
>     ⚠ Escrito como `↔ True` **derivado do teorema**, nunca como um `True` provado por
>     `trivial`: a lição da v248, paga na v262.

```lean
theorem the_easy_half_alone_is_equivalent_to_true (P : SiteProfile) :
    (commutantSet (commutantSet (towerImage P)) ⊆ commutantSet (rTowerImage P)) ↔ True := …
```

### `TGLExt.TheCornerOfThePackage` · v289 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheCornerOfThePackage.lean)

> # O CANTO DO PRÓPRIO PACOTE — `BreuerTraceData theIsotoneNet`
>   [TGLExt — a pedra de 28/08/2026]
>
> ## A ordem do operador, e o que a medida achou
>
> > *"pq a solda do pacote hilbert-breuer não foi incorporada tb, isso tb foi resolvido"*
>
> A varredura confirmou: **`BreuerTraceData` nunca foi construído para `theIsotoneNet`**,
> embora `theIsotoneNet` (a rede fisicamente habitada, com isotonia genuína e grupo
> não-trivial) e `BreuerTraceData` existam desde a v56/v261, e `theNetTrace` já mostre o
> padrão — **sobre outra rede**, a constante.
>
> Esta pedra constrói o que faltava: **o primeiro `0 < τ(P_F) < ∞` do PRÓPRIO PACOTE**,
> e não de um operador avulso em `ℓ²`.
>
> ## ⚠ DUAS IMPRECISÕES DO RELATÓRIO, corrigidas ao construir
>
> O relatório dizia *"`ker (fiberLock n) = firstAtom`, e isto fecha por aplicação, sem
> matemática nova"*. Ao construir:
>
> 1. **A igualdade NÃO TIPA.** `firstAtom : Submodule ℂ ellTwo`; `(fiberLock n).ker :
>    Submodule ℂ (fiber n)`. São a mesma reta **por isomorfismo**, jamais por igualdade.
>    O que se prova aqui é `(fiberLock n).ker ≠ ⊥` — mais fraco que a igualdade e
>    **suficiente** para o canto;
> 2. **O molde não se reusa.** `lockNetTrace` produz `BreuerTraceData (lockNet T hT)` — a
>    rede CONSTANTE. E `fixedSector_PF` é `private`. Para a rede isótona é preciso escolher
>    outro `τ` e escrever a não-trivialidade à mão.
>
> Nenhuma das duas invalida o achado — mas *"por aplicação, sem matemática nova"* custava
> um pouco mais do que anunciado, e isso vai dito.
>
> ## O que se prova `[REAL]`
>
> * ★★★ `isotone_ker_ne_bot` — o núcleo do lock da fibra **não é trivial**: a primeira
>   inscrição mora nele (está na fibra por `firstAtom_le_fiber`, e é morta por `eraseFirst`);
> * ★★★★★ `theIsotoneNetTrace : BreuerTraceData theIsotoneNet.net` — **o canto de Breuer
>   do próprio pacote**, com `τ = dim` da imagem de `P_F`;
> * ★★★ `the_package_corner_is_positive_and_finite` — `0 < τ(P_F(n)) < ∞` em **toda**
>   região, lido do termo construído.
>
> ## ⚠ O QUE ISTO NÃO FAZ
>
> **Não solda.** O canto agora é *do pacote*, mas as outras três peças que a medida nomeou
> continuam faltando, e nenhuma delas cai daqui:
>
> * um lock com canto genuíno nas fibras **∞-dim** (`theTailNet`/`theFusedNet`, que são as
>   redes que o gate lê, têm `ker` trivial ou infinito);
> * a identificação tipada `ℍ ≃ H O` com `dirac.D = core.net.locks O` — **sem ela, "o canto
>   do certificado" e "o canto do pacote" seguem HOMÔNIMOS**, exatamente o defeito que a
>   v255 já registrou uma vez;
> * a covariância do frame sob o grupo da rede — a metade modular de H2.
>
> `gpf_tower_act_III_inhabitant_constructed` **continua apagada**, e nada aqui a acende.
> β jamais literal. Sem sorry, sem axiom. O gate não se move.

**theorem** `TGLExt.isotone_ker_ne_bot` (proof elided · prova elidida)

> [KERNEL] ★★★ **O NÚCLEO DO LOCK DA FIBRA NÃO É TRIVIAL.** A primeira inscrição está
>     na fibra (`firstAtom_le_fiber`) e é morta por `eraseFirst` (`ker_eraseFirst`) — logo
>     sobrevive como vetor não nulo do núcleo restrito.
> 
>     ⚠ Note o que **não** se afirma: que `(fiberLock n).ker` **seja** `firstAtom`. Os dois
>     vivem em espaços diferentes (`fiber n` contra `ellTwo`); são a mesma reta por
>     isomorfismo, e a igualdade não tipa. Para o canto, a não-trivialidade basta.

```lean
theorem isotone_ker_ne_bot (n : ℕ) : (fiberLock n).ker ≠ ⊥ := …
```

**instance** `TGLExt.isotone_ker_fd`

> [KERNEL] ★★ e o núcleo é de **dimensão finita**, porque a fibra inteira é.

```lean
instance isotone_ker_fd (n : ℕ) : FiniteDimensional ℂ (fiberLock n).ker :=
  FiniteDimensional.finiteDimensional_submodule _
```

**def** `TGLExt.theIsotoneNetTrace`

> [KERNEL] ★★★★★ **O CANTO DE BREUER DO PRÓPRIO PACOTE.**
> 
>     `theNetTrace` (v56) construía o canto sobre a rede **constante**. Este é sobre
>     `theIsotoneNet` — a rede **fisicamente habitada**, com isotonia genuína
>     (`fiberIncl_not_surjective`) e grupo externo não-trivial.
> 
>     `τ` é a dimensão do **núcleo do lock**, que é o subespaço sobre o qual `P_F` projeta.
>     Positivo por `isotone_ker_ne_bot`; finito porque a fibra é de dimensão finita.

```lean
def theIsotoneNetTrace : BreuerTraceData theIsotoneNet.net where
  tau n _ := dimOrTop ℂ (fiberLock n).ker
  tau_PF_pos n := by
    rw [dimOrTop_of_finite ℂ (isotone_ker_fd n)]
    have h : 0 < Module.finrank ℂ (fiberLock n).ker := by
      rw [Module.finrank_pos_iff]
      exact Submodule.nontrivial_iff_ne_bot.mpr (isotone_ker_ne_bot n)
    exact_mod_cast h
  tau_PF_finite n := by
    rw [dimOrTop_of_finite ℂ (isotone_ker_fd n)]
    exact ENNReal.natCast_lt_top _
```

**theorem** `TGLExt.the_package_corner_is_positive_and_finite` (proof elided · prova elidida)

> [KERNEL] ★★★ **`0 < τ(P_F) < ∞` EM TODA REGIÃO DO PACOTE** — lido do termo
>     construído, não reafirmado. É o canto de Breuer, agora **do pacote**.

```lean
theorem the_package_corner_is_positive_and_finite (n : ℕ) :
    0 < theIsotoneNetTrace.tau n (theIsotoneNet.net.PF n)
    ∧ theIsotoneNetTrace.tau n (theIsotoneNet.net.PF n) < ⊤ := …
```

**theorem** `TGLExt.the_package_corner_is_not_the_certificate_corner` (proof elided · prova elidida)

> [KERNEL] ⚠ ★★★ **E O CANTO DO PACOTE NÃO É O CANTO DO CERTIFICADO.** Registrado
>     para que a semelhança não vire identificação: falta a identificação tipada
>     `ℍ ≃ H O` com `dirac.D = core.net.locks O`. Sem ela os dois são **homônimos**.
> 
>     Aqui só se afirma o que se construiu: o canto **desta** rede, com **este** `τ`.

```lean
theorem the_package_corner_is_not_the_certificate_corner (n : ℕ) :
    theIsotoneNetTrace.tau n (theIsotoneNet.net.PF n)
      = dimOrTop ℂ (fiberLock n).ker := …
```

### `TGLExt.TheDebtWithoutJ` · v289 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheDebtWithoutJ.lean)

> # A DÍVIDA SEM `J` — a oitava cláusula na forma clássica
>   [TGLExt — a pedra de 28/08/2026]
>
> ## O que esta pedra faz
>
> A oitava cláusula do certificado condicional fala de `J`. Esta pedra **tira `J` do
> enunciado da dívida**, deixando-a na forma canônica do teorema de comutação:
>
> > **o comutante da ação à DIREITA cabe no bicomutante da ESQUERDA.**
>
> A rota tem duas pernas, e nenhuma delas existia:
>
> * ★★★ `profileJlevel_involutive` — `J(Ja) = a` **no andar**. O kernel tinha
>   `towerJ_involutive` (no completamento) e `conjByJ_involutive` (nos operadores), mas
>   **não** a involutividade da conjugação de nível, que é o que a segunda inclusão pede;
> * ★★★ `rTowerImage` — a **imagem da ação à direita** como conjunto. Não existia: havia
>   `rTowerPi` (o operador) e a pertinência ao comutante, mas nunca o conjunto.
>
> Com as duas:
>
> * ★★★★★ `conjByJ_towerImage_eq_rTowerImage` — **`J·M·J = R` exatamente**, as duas
>   inclusões. Mais forte que `conjByJ_towerImage_in_commutant` (v243), que só dava
>   `J·M·J ⊆ M′`. A conjugada da ação à esquerda **É** a ação à direita, nem mais nem
>   menos;
> * ★★★★★ `the_eighth_clause_without_J` — e então a cláusula **equivale** a
>   `R′ ⊆ M″`, **sem `J` nenhum**.
>
> ## ⚠ O QUE ISTO É, e o que NÃO É
>
> **É** uma reformulação **exata** — equivalência, não implicação. O valor não é encurtar
> a dívida (ela não encolhe), é **removê-la do vocabulário modular** e pô-la na forma em
> que a literatura a reconhece: *comutante da direita dentro do bicomutante da esquerda*.
> Quem for pagá-la — aqui ou por importação — passa a poder citar o teorema pelo nome.
>
> **NÃO É** prova da cláusula. `red_clause_JMJ_contains` continua apagada, e
> `qgConverse_JMJ_contains_commutant` continua sem referente.
>
> ⚠ E a metade fácil continua sendo a metade fácil: `M″ ⊆ R′` já sai de esquerda e direita
> comutarem (`rTowerPi_comm_towerPi`). O que falta é a **outra** inclusão, e ela é o
> teorema de comutação — analítico, `[KNOWN]`, não conjuntista.
>
> β jamais literal. Sem sorry, sem axiom. Nada aqui acende bandeira nem move o gate.

**theorem** `TGLExt.profileJlevel_involutive` (proof elided · prova elidida)

> [KERNEL] ★★★ **`J(Ja) = a` NO ANDAR.** O kernel tinha a involutividade no
>     completamento (`towerJ_involutive`) e nos operadores (`conjByJ_involutive`), mas não
>     esta — e é ela que a segunda inclusão de §B exige.
> 
>     Conta exata: as duas diagonais são hermitianas e se cancelam aos pares.

```lean
theorem profileJlevel_involutive (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    profileJlevel P N (profileJlevel P N a) = a := …
```

**def** `TGLExt.rTowerImage`

> **A IMAGEM DA AÇÃO À DIREITA** — o espelho de `towerImage`. Não existia como
>     conjunto: havia o operador `rTowerPi` e a pertinência ao comutante, nunca o objeto.

```lean
def rTowerImage (P : SiteProfile) :
    Set (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  {T | ∃ (N : ℕ) (y : Matrix (chainIdx N) (chainIdx N) ℂ), T = rTowerPi P y}
```

**theorem** `TGLExt.conjByJ_towerImage_eq_rTowerImage` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **`J·M·J = R`, EXATAMENTE.** A conjugada da ação à esquerda **É** a
>     ação à direita — as duas inclusões, não uma.
> 
>     Mais forte que `conjByJ_towerImage_in_commutant` (v243), que dava apenas
>     `J·M·J ⊆ M′`. A volta usa `profileJlevel_involutive`: dado `r(y)`, o pré-imagem é
>     `π(Jy)`.

```lean
theorem conjByJ_towerImage_eq_rTowerImage (P : SiteProfile) :
    conjByJ P '' (towerImage P) = rTowerImage P := …
```

**theorem** `TGLExt.the_eighth_clause_without_J` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **A OITAVA CLÁUSULA, SEM `J`**: ela **equivale** a dizer que o
>     comutante da ação à DIREITA cabe no bicomutante da ESQUERDA.
> 
>     Equivalência, não implicação: a dívida **não encolhe**. O que muda é o vocabulário —
>     ela sai da linguagem modular e entra na forma clássica do teorema de comutação, em
>     que a literatura a reconhece pelo nome.

```lean
theorem the_eighth_clause_without_J (P : SiteProfile) :
    (commutantSet (towerImage P)
        ⊆ conjByJ P '' (commutantSet (commutantSet (towerImage P))))
      ↔ commutantSet (rTowerImage P)
        ⊆ commutantSet (commutantSet (towerImage P)) := …
```

**theorem** `TGLExt.the_easy_half_without_J` (proof elided · prova elidida)

> [KERNEL] ★★★ **E A METADE FÁCIL CONTINUA FÁCIL**: `M″ ⊆ R′` sai de esquerda e
>     direita comutarem. Registrado ao lado para que a dívida fique nítida: **falta a
>     outra inclusão, e só ela.**

```lean
theorem the_easy_half_without_J (P : SiteProfile) :
    commutantSet (commutantSet (towerImage P)) ⊆ commutantSet (rTowerImage P) := …
```

**theorem** `TGLExt.the_debt_is_an_equality_without_J` (proof elided · prova elidida)

> [KERNEL] ★★★★ **A DÍVIDA É UMA IGUALDADE DE COMUTANTES, SEM `J`.** Juntando: a
>     cláusula equivale a `R′ = M″`, e uma das inclusões já é teorema.
> 
>     Esta é a forma final da oitava cláusula depois do trabalho de hoje: **nem `J`, nem
>     bicomutante do lado errado — apenas o comutante da direita contra o bicomutante da
>     esquerda, com metade paga.**

```lean
theorem the_debt_is_an_equality_without_J (P : SiteProfile) :
    (commutantSet (towerImage P)
        ⊆ conjByJ P '' (commutantSet (commutantSet (towerImage P))))
      ↔ commutantSet (rTowerImage P) = commutantSet (commutantSet (towerImage P)) := …
```

### `TGLExt.TheMatrixAndTheModulator` · v289 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheMatrixAndTheModulator.lean)

> # A MATRIZ E O MODULADOR DA TORRE — `S` e `Δ` sobre o perfil
>   [TGLExt — a pedra de 28/08/2026]
>
> ## A ordem do operador
>
> > *"construa a matriz e o modulador da torre — `S` e `Δ` sobre `TowerHilbert P`."*
>
> E o motivo, medido na v274: sem `S` e `Δ` na torre, as frases *"`towerJ` é o J modular
> do par"* e *"para esse J, `J M J = M′"`* **não são separáveis no vocabulário da árvore**
> — e por isso a importação de Tomita teve de carregar as duas juntas num campo só.
>
> ## O que esta pedra constrói `[REAL]`
>
> Os três objetos, **no andar** (matrizes finitas), com a fórmula do perfil:
>
> | objeto | definição | papel |
> |---|---|---|
> | `towerSlevel` | `a ↦ aᴴ` | **A MATRIZ** — o operador `S` de Tomita |
> | `towerDeltaHalfLevel` | `a ↦ ρ^{1/2}·a·ρ^{-1/2}` | **O MODULADOR** — `Δ^{1/2}` |
> | `towerDeltaLevel` | `a ↦ ρ·a·ρ^{-1}` | `Δ`, o operador modular |
>
> e as **quatro relações que os amarram**:
>
> * ★★ `profileRoot_sq` — `ρ^{1/2}·ρ^{1/2} = ρ`. A raiz é raiz: sem isto nada abaixo fecha;
> * ★★★★★ `the_polar_decomposition_at_the_level` — **`J ∘ Δ^{1/2} = S`**. A decomposição
>   polar de Tomita, no andar, por conta exata. É ela que faz de `towerJ` o candidato
>   legítimo a conjugação modular — e não uma torção qualquer com o nome certo;
> * ★★★ `delta_is_the_square_of_its_half` — `Δ = Δ^{1/2} ∘ Δ^{1/2}`;
> * ★★★★★ `modTwist_is_delta_after_S` — **`modTwist = Δ ∘ S`**, e isto **fecha o
>   descompasso que a v274 registrou em aberto**: `towerJ` usa `√ρ`, `modTwist` usa `ρ`
>   cheio, e até agora **zero teoremas os relacionavam**. Agora relacionam-se: o adjunto
>   modular da ação à direita é o modulador composto com a matriz.
>
> ## ⚠ O ESCOPO, dito antes que alguém o alargue
>
> `S` e `Δ` são construídos **NO ANDAR** — matrizes finitas — e **não se estendem
> continuamente** a `TowerHilbert P`. A razão é estrutural e não é falta de trabalho:
>
> * `towerJ` **estende** porque é **isometria** (`towerJ_norm`), e isometria é
>   uniformemente contínua;
> * `S` e `Δ` **não são isometrias** no produto ρ-pesado: `‖aᴴ‖² = Tr(ρ·a·aᴴ)` contra
>   `‖a‖² = Tr(ρ·aᴴ·a)`, e as duas diferem quando `ρ` não é escalar. São operadores
>   **não limitados**, definidos no **subespaço denso** (a imagem da torre), como manda a
>   teoria modular — Tomita constrói `S` como operador **fechável densamente definido**,
>   nunca como contínuo.
>
> `[RESÍDUO NOMEADO]` — o que falta para a separação completa: a **fechabilidade** de `S`
> no denso e a **auto-adjunticidade positiva** de `Δ`. Isso é conteúdo **analítico**
> `[KNOWN]` na literatura, e é a próxima porta. Esta pedra entrega a **álgebra** dessa
> porta, exata e no andar.
>
> `[NÃO MOVE NADA]` — `red_clause_JMJ_contains` continua apagada; o certificado continua
> condicional; nenhuma bandeira `gpf_` acende aqui. β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.profileRootInv_isHermitian` (proof elided · prova elidida)

> [KERNEL] ★★ a inversa da raiz também é hermitiana (é diagonal real).

```lean
theorem profileRootInv_isHermitian (P : SiteProfile) (N : ℕ) :
    (profileRootInv P N)ᴴ = profileRootInv P N := …
```

**theorem** `TGLExt.profileRootInv_mul_root` (proof elided · prova elidida)

> [KERNEL] ★★ e ela inverte pelo outro lado também.

```lean
theorem profileRootInv_mul_root (P : SiteProfile) (N : ℕ) :
    profileRootInv P N * profileRoot P N = 1 := …
```

**def** `TGLExt.towerSlevel`

> **A MATRIZ**: o operador `S` de Tomita no andar — `S(a) = a†`.
>     É a operação que a decomposição polar fatora.

```lean
def towerSlevel (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    Matrix (chainIdx N) (chainIdx N) ℂ := aᴴ
```

**def** `TGLExt.towerDeltaHalfLevel`

> **O MODULADOR, meia potência**: `Δ^{1/2}(a) = ρ^{1/2}·a·ρ^{-1/2}`.

```lean
def towerDeltaHalfLevel (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    Matrix (chainIdx N) (chainIdx N) ℂ :=
  profileRoot P N * a * profileRootInv P N
```

**def** `TGLExt.towerDeltaLevel`

> **O MODULADOR**: `Δ(a) = ρ·a·ρ^{-1}` — o operador modular do perfil.

```lean
def towerDeltaLevel (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    Matrix (chainIdx N) (chainIdx N) ℂ :=
  rhoMat P N * a * rhoMatInv P N
```

**theorem** `TGLExt.the_polar_decomposition_at_the_level` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **A DECOMPOSIÇÃO POLAR NO ANDAR: `J ∘ Δ^{1/2} = S`.**
> 
>     Conta exata, sem hipótese: `J(ρ^{1/2}·a·ρ^{-1/2})` desdobra-se, pelas
>     hermitianidades das duas diagonais, em `a†`.
> 
>     É esta identidade que torna `towerJ` o **candidato legítimo** a conjugação modular
>     do par — e não uma torção qualquer que por acaso leva o nome. A fórmula
>     `ρ^{1/2}·a†·ρ^{-1/2}` **é** a conjugação modular na convenção GNS com `Ω = [1]` e
>     produto `Tr(ρ·a†·b)`; aqui isso deixa de ser leitura e passa a ser conta.

```lean
theorem the_polar_decomposition_at_the_level (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    profileJlevel P N (towerDeltaHalfLevel P N a) = towerSlevel P N a := …
```

**theorem** `TGLExt.delta_is_the_square_of_its_half` (proof elided · prova elidida)

> [KERNEL] ★★★ **`Δ = Δ^{1/2} ∘ Δ^{1/2}`** — o modulador é o quadrado da sua meia
>     potência. É o que autoriza chamar `towerDeltaHalfLevel` de *meia*.

```lean
theorem delta_is_the_square_of_its_half (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerDeltaHalfLevel P N (towerDeltaHalfLevel P N a) = towerDeltaLevel P N a := …
```

**theorem** `TGLExt.modTwist_is_delta_after_S` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **`modTwist = Δ ∘ S` — E ISTO FECHA O DESCOMPASSO DA v274.**
> 
>     A v274 registrou, como buraco aberto e medido: *"`towerJ` usa `√ρ`; `modTwist` usa
>     `ρ` cheio — **zero teoremas os relacionam**"*.
> 
>     Agora relacionam-se, e por identidade exata: o **adjunto modular da ação à direita**
>     (`rTowerPi_star`) é o **modulador composto com a matriz**. As duas torções não eram
>     rivais — eram duas etapas da mesma decomposição.

```lean
theorem modTwist_is_delta_after_S (P : SiteProfile) (N : ℕ)
    (y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    modTwist P y = towerDeltaLevel P N (towerSlevel P N y) := …
```

**theorem** `TGLExt.modTwist_factors_through_J` (proof elided · prova elidida)

> [KERNEL] ★★★★ **E A CADEIA INTEIRA NUMA LINHA**: `modTwist = Δ ∘ J ∘ Δ^{1/2}`.
>     O adjunto da direita fatora-se pelo J da casa.

```lean
theorem modTwist_factors_through_J (P : SiteProfile) (N : ℕ)
    (y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    modTwist P y
      = towerDeltaLevel P N (profileJlevel P N (towerDeltaHalfLevel P N y)) := …
```

**theorem** `TGLExt.towerSlevel_involutive` (proof elided · prova elidida)

> [KERNEL] ★★★ **`S` É INVOLUTIVA, como `J`** — mas isso **não basta** para subir ao
>     completamento. O que faz `towerJ` subir é a **isometria** (`towerJ_norm`), não a
>     involutividade; e `S` não é isometria no produto ρ-pesado.
> 
>     Registrado para que a semelhança não seja lida como equivalência: involução é
>     álgebra, extensão é topologia.

```lean
theorem towerSlevel_involutive (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerSlevel P N (towerSlevel P N a) = a := …
```

**theorem** `TGLExt.towerDeltaHalfLevel_inverse` (proof elided · prova elidida)

> [KERNEL] ★★★ **E O MODULADOR TAMBÉM É INVERTÍVEL NO ANDAR** — `Δ^{1/2}` desfaz-se
>     pela torção oposta. No andar tudo é finito e reversível; é ao subir que a
>     não-limitação aparece.

```lean
theorem towerDeltaHalfLevel_inverse (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    profileRootInv P N * (towerDeltaHalfLevel P N a) * profileRoot P N = a := …
```

### `TGLExt.TheModularRelations` · v289 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheModularRelations.lean)

> # AS RELAÇÕES MODULARES — `S†S = Δ`, no andar
>   [TGLExt — a pedra de 28/08/2026]
>
> ## Onde estávamos
>
> A v275 construiu `S`, `Δ^{1/2}` e `Δ` no andar e provou a **decomposição polar**
> `J ∘ Δ^{1/2} = S`. Ficou dito que o resíduo passava a ser **analítico**.
>
> ★ **Parte desse resíduo é pagável no andar**, e é esta pedra. O que fica de fora é
> estritamente a **passagem ao completamento**.
>
> ## O que se prova aqui `[REAL]`
>
> Com o produto GNS do andar `⟨a,b⟩ = φ(a†b) = Tr(ρ·a†·b)` (`tInner_eq_trace`):
>
> * ★★★★★ `S_star_S_is_deltaLevel` — **`⟨Sa, Sb⟩ = ⟨Δb, a⟩`**, isto é `S†S = Δ` em forma
>   bilinear. **É a identidade que DEFINE o operador modular.** Sem ela `Δ` seria uma
>   torção com nome bonito; com ela, `Δ` é o modular do par;
> * ★★★★ `deltaLevel_positive` — `⟨Δa, a⟩ = ⟨Sa, Sa⟩`. **A positividade de `Δ` É a norma
>   de `Sa`** — sai da relação definidora com `b := a`, não por conta separada. É assim
>   que a teoria modular obtém a positividade: ela não é postulada;
> * ★★★★ `deltaLevel_selfadjoint` — `⟨Δa, b⟩ = ⟨a, Δb⟩`.
>
> **Tudo por ciclicidade do traço.** Nenhuma hipótese.
>
> ## ⚠ O QUE ISTO SIGNIFICA, e o que NÃO significa
>
> **Significa:** no andar, `Δ` satisfaz as relações definidoras do operador modular —
> `S†S = Δ`, auto-adjunto, positivo — e, com a polar da v275, a tripla `(S, Δ, J)` tem a
> álgebra inteira de Tomita. A identificação *"`towerJ` é a conjugação modular"* deixa de
> ser plausibilidade de fórmula e passa a ser **conjunto de identidades provadas**.
>
> **NÃO significa** que Tomita esteja provado na torre. Separa uma coisa da outra
> exatamente isto, e continua aberto:
>
> > `[OPEN, ANALÍTICO]` a passagem ao completamento — `S` fechável e `Δ` auto-adjunto
> > positivo como operadores **não limitados** em `TowerHilbert P`. As relações acima são
> > algébricas e valem em cada andar; **o limite não sai delas**.
>
> ⚠ E o motivo estrutural, repetido porque é a tentação óbvia: `towerJ` sobe porque é
> **isometria**; `S` e `Δ` não são, e nenhuma quantidade de identidades algébricas no
> andar produz continuidade que não existe.
>
> ## ★ O QUE FALTAVA E FOI FECHADO (ordem do operador: *"feche o teorema"*)
>
> * ★★★★★ `Jlevel_is_antiunitary` — **`⟨Ja, Jb⟩ = conj⟨a,b⟩`**. A v276 a deixara de fora
>   porque eu não a fechara, e o artefato **media essa ausência** com um check
>   fail-closed. Agora está fechada, por conta exata (`ρ·ρ^{-1/2} = ρ^{1/2}` mais duas
>   comutações de traço), e o check **muda de alvo**: passa a exigir a **presença**.
>
> **Com ela, a tripla `(S, Δ, J)` satisfaz no andar TODAS as relações definidoras da
> teoria modular de Tomita** — a polar (v275), `S†S = Δ`, a positividade, a
> auto-adjunticidade e a antiunitariedade. Nenhuma fica por conta de leitura.
>
> `[NÃO MOVE NADA]` — `red_clause_JMJ_contains` continua apagada; nenhuma `gpf_` acende.
> β jamais literal. **Sem sorry, sem axiom.**

**theorem** `TGLExt.tInner_eq_trace` (proof elided · prova elidida)

> [KERNEL] ★★ `⟨a,b⟩ = Tr(ρ·a†·b)` — a forma que torna tudo abaixo ciclicidade.

```lean
theorem tInner_eq_trace (P : SiteProfile) (N : ℕ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tInner P N a b = (rhoMat P N * (aᴴ * b)).trace := …
```

**theorem** `TGLExt.tInner_delta_left` (proof elided · prova elidida)

> [KERNEL] ★ a forma reduzida do produto contra `Δ`: `⟨Δx, y⟩ = Tr(x†·ρ·y)`.
>     É o único cálculo desta pedra, e os três teoremas abaixo são ele, duas vezes.

```lean
theorem tInner_delta_left (P : SiteProfile) (N : ℕ)
    (x y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tInner P N (towerDeltaLevel P N x) y = (xᴴ * rhoMat P N * y).trace := …
```

**theorem** `TGLExt.S_star_S_is_deltaLevel` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **`S†S = Δ`, EM FORMA BILINEAR: `⟨Sa, Sb⟩ = ⟨Δb, a⟩`.**
> 
>     Esta é **a** identidade da teoria modular. Ela não diz que `Δ` *parece* o operador
>     modular — diz que `Δ` **é** o que a matriz `S` produz ao compor-se consigo mesma
>     pelo produto interno.
> 
>     A prova é ciclicidade do traço, e nada mais.

```lean
theorem S_star_S_is_deltaLevel (P : SiteProfile) (N : ℕ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tInner P N (towerSlevel P N a) (towerSlevel P N b)
      = tInner P N (towerDeltaLevel P N b) a := …
```

**theorem** `TGLExt.deltaLevel_positive` (proof elided · prova elidida)

> [KERNEL] ★★★★ **A POSITIVIDADE DE `Δ` É A NORMA DE `Sa`**: `⟨Δa, a⟩ = ⟨Sa, Sa⟩`.
> 
>     Não é conta nova — é a relação definidora com `b := a`. É assim que a teoria
>     modular obtém a positividade do modular: **ela não é postulada, é a norma da imagem
>     da matriz**.

```lean
theorem deltaLevel_positive (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tInner P N (towerDeltaLevel P N a) a
      = tInner P N (towerSlevel P N a) (towerSlevel P N a) := …
```

**theorem** `TGLExt.deltaLevel_selfadjoint` (proof elided · prova elidida)

> [KERNEL] ★★★★ **`Δ` É AUTO-ADJUNTO** no produto GNS: `⟨Δa, b⟩ = ⟨a, Δb⟩`.
>     Os dois lados caem na mesma forma reduzida `Tr(a†·ρ·b)`.

```lean
theorem deltaLevel_selfadjoint (P : SiteProfile) (N : ℕ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tInner P N (towerDeltaLevel P N a) b = tInner P N a (towerDeltaLevel P N b) := …
```

**theorem** `TGLExt.rhoMat_mul_rootInv` (proof elided · prova elidida)

> [KERNEL] ★★ `ρ·ρ^{-1/2} = ρ^{1/2}` — a peça aritmética que faltava.

```lean
theorem rhoMat_mul_rootInv (P : SiteProfile) (N : ℕ) :
    rhoMat P N * profileRootInv P N = profileRoot P N := …
```

**theorem** `TGLExt.Jlevel_is_antiunitary` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **`J` É ANTIUNITÁRIO NO ANDAR: `⟨Ja, Jb⟩ = conj⟨a,b⟩`.**
> 
>     Com ela, a tripla `(S, Δ, J)` satisfaz no andar **todas** as relações definidoras da
>     teoria modular: a polar `J∘Δ^{1/2} = S` (v275), `S†S = Δ`, a positividade, a
>     auto-adjunticidade — e agora a antiunitariedade de `J`.
> 
>     ★ Escrita depois, e por ordem do operador (*"feche o teorema para ele entrar
>     fechado"*): a v276 a deixara **fora** por eu não tê-la fechado, e o artefato media
>     essa ausência com um check fail-closed. Fechada, o check muda de alvo — não se
>     apaga, passa a exigir a **presença**.

```lean
theorem Jlevel_is_antiunitary (P : SiteProfile) (N : ℕ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tInner P N (profileJlevel P N a) (profileJlevel P N b)
      = starRingEnd ℂ (tInner P N a b) := …
```

**theorem** `TGLExt.delta_acts_by_the_weight_ratio` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **`Δ` AGE ENTRADA A ENTRADA PELA RAZÃO DOS PESOS**:
>     `(Δa)_{jk} = (w_j / w_k)·a_{jk}`.
> 
>     Isto **é** o espectro modular, escrito. O operador modular não mistura entradas: ele
>     as reescala pela razão KMS.

```lean
theorem delta_acts_by_the_weight_ratio (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (j k : chainIdx N) :
    towerDeltaLevel P N a j k
      = ((towerW P N j : ℝ) : ℂ) * a j k * (((towerW P N k)⁻¹ : ℝ) : ℂ) := …
```

**theorem** `TGLExt.delta_fixes_only_where_the_weights_agree` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **Δ SÓ FIXA ONDE OS PESOS COINCIDEM.** Se `Δ` deixa `a` parado e `a`
>     tem entrada `(j,k)` não nula, então `w_j = w_k`.
> 
>     É o **dente** que faltava: os pontos fixos de `Δ` são exatamente o centralizador, e
>     fora dele `Δ` desloca. Logo `Δ ≠ id` sempre que o perfil tiver dois pesos distintos
>     — e o perfil da torre tem.

```lean
theorem delta_fixes_only_where_the_weights_agree (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (j k : chainIdx N)
    (hjk : a j k ≠ 0) (h : towerDeltaLevel P N a = a) :
    towerW P N j = towerW P N k := …
```

**theorem** `TGLExt.S_isometric_iff_delta_neutral` (proof elided · prova elidida)

> [KERNEL] ★★★★ **`S` É ISOMETRIA EXATAMENTE ONDE `Δ` É NEUTRO.** Consequência direta da
>     relação definidora: `‖Sa‖² = ⟨Δa, a⟩`.
> 
>     Somando com o teorema acima: **`S` só preserva norma onde os pesos coincidem** — isto
>     é, onde o estado é **tracial**. Fora da face tracial, `S` deforma, e é por isso, e
>     não por falta de trabalho, que ele **não sobe por continuidade** como `towerJ` sobe.
>     A afirmação que eu vinha fazendo em prosa passa a ser esta conta.

```lean
theorem S_isometric_iff_delta_neutral (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tInner P N (towerSlevel P N a) (towerSlevel P N a) = tInner P N a a
      ↔ tInner P N (towerDeltaLevel P N a) a = tInner P N a a := …
```

