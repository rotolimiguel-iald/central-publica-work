<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 12 of 138 · parte 12 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_011.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_013.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.TheBireference` · before v212 · antes de v212 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheBireference.lean)

> # A BIRREFERENCIALIDADE DO VÁCUO — duas referências, um vácuo, e J entre elas
>   [BANCADA — 24/08/2026 · a face finita do P4 do PLANO]
>
> ## A cunhagem do operador
>
> > *"…a inscrição do vácuo como **separador da fronteira** e **conjugador modular**… a
> > **birreferencialidade do vácuo**…"*
>
> ## ⚠ A DELIMITAÇÃO, antes de qualquer prova
>
> Esta é a **face finita** (`Mₙ(ℂ)` na forma GNS do traço). A rede de cunhas do canônico
> (`WedgeNet` sobre a torre `WH`) tem o comutante **por definição** (`commAlg` = centralizador)
> e **nenhum J** — a cláusula `JMJ = M′` no nível da torre segue **[OPEN]**, pré-requisito da
> flag `modular_realization_constructed`. O que se prova aqui é o CONTEÚDO que aquela cláusula
> exigirá, no único nível onde ele é hoje demonstrável. A identificação com o vácuo físico é
> **[ONTO]** do operador. Nada aqui move o gate.
>
> ## ★★★ OS TEOREMAS — a palavra "birreferencialidade" vira enunciado
>
> Com `Ω := 1` (o vetor GNS do traço), `L`/`R` as duas multiplicações e `J z = zᴴ`:
>
>     Ω separa a referência esquerda:   L_a Ω = 0  ⟹  a = 0
>     Ω é cíclico para a direita:       ∀ z, ∃ b, R_b Ω = z      (EXATO, não só denso)
>     (e simetricamente: separa R, cíclico para L — o MESMO vácuo, DUAS referências)
>     dualidade de Haag da mini-rede:   net(dir)′ = net(esq)      (TEOREMA, não fiat)
>     J troca as referências:           ∀ b, ∃ a, J L_a J = R_b
>     o vácuo é J-fixo:                 J Ω = Ω
>
> > **O separador é o mesmo objeto que sustenta as duas referências, e o conjugador que ele
> > define é o dicionário entre elas.** A frase do operador, lida na face finita, é teorema.

**def** `TGLExt.miniNet`

> a mini-rede de duas cunhas: a direita carrega `L`, a esquerda carrega `R`.

```lean
def miniNet : Bool → Set (Module.End ℂ (Matrix n n ℂ))
  | true => Set.range (Lmul (n := n))
  | false => Set.range (Rmul (n := n))
```

**theorem** `TGLExt.vacuum_separates_left` (proof elided · prova elidida)

> ★★★ **O VÁCUO SEPARA A REFERÊNCIA ESQUERDA**: `L_a Ω = 0 ⟹ a = 0`.

```lean
theorem vacuum_separates_left (a : Matrix n n ℂ)
    (h : Lmul a (1 : Matrix n n ℂ) = 0) : a = 0 := …
```

**theorem** `TGLExt.vacuum_cyclic_right` (proof elided · prova elidida)

> ★★★ **O MESMO VÁCUO É CÍCLICO PARA A DIREITA** — exatamente, não só denso.

```lean
theorem vacuum_cyclic_right (z : Matrix n n ℂ) :
    ∃ b, Rmul b (1 : Matrix n n ℂ) = z := …
```

**theorem** `TGLExt.vacuum_separates_right` (proof elided · prova elidida)

> ★★ o par simétrico: o vácuo separa a direita…

```lean
theorem vacuum_separates_right (b : Matrix n n ℂ)
    (h : Rmul b (1 : Matrix n n ℂ) = 0) : b = 0 := …
```

**theorem** `TGLExt.vacuum_cyclic_left` (proof elided · prova elidida)

> ★★ …e é cíclico para a esquerda. **Um vácuo, duas referências.**

```lean
theorem vacuum_cyclic_left (z : Matrix n n ℂ) :
    ∃ a, Lmul a (1 : Matrix n n ℂ) = z := …
```

**theorem** `TGLExt.mini_haag_duality_right` (proof elided · prova elidida)

> ★★★ **A DUALIDADE DE HAAG DA MINI-REDE É TEOREMA** (na rede da torre ela é
>     definição — aqui ela se PROVA): `net(dir)′ = net(esq)`.

```lean
theorem mini_haag_duality_right :
    commutantSet (miniNet (n := n) true) = miniNet (n := n) false := …
```

**theorem** `TGLExt.mini_haag_duality_left` (proof elided · prova elidida)

> ★★ o simétrico: `net(esq)′ = net(dir)`. **Cada referência é o comutante da outra.**

```lean
theorem mini_haag_duality_left :
    commutantSet (miniNet (n := n) false) = miniNet (n := n) true := …
```

**theorem** `TGLExt.J_exchanges_the_references` (proof elided · prova elidida)

> ★★★ **J TROCA AS REFERÊNCIAS** — a metade de Tomita lida como fato da REDE.

```lean
theorem J_exchanges_the_references (b : Matrix n n ℂ) :
    ∃ a, ∀ z, Jconj (Lmul a (Jconj z)) = Rmul b z := …
```

**theorem** `TGLExt.vacuum_J_fixed` (proof elided · prova elidida)

> ★ **O VÁCUO É J-FIXO**: o conjugador não move o separador.

```lean
theorem vacuum_J_fixed : Jconj (1 : Matrix n n ℂ) = (1 : Matrix n n ℂ) := …
```

**theorem** `TGLExt.the_bireference_of_the_vacuum` (proof elided · prova elidida)

> ★★★ **A BIRREFERENCIALIDADE DO VÁCUO**, num enunciado só: o mesmo `Ω` separa uma
>     referência e é cíclico para a outra; as duas são mutuamente comutantes por TEOREMA;
>     `J` — definido do próprio par `(M, Ω)` — leva uma na outra e fixa `Ω`.

```lean
theorem the_bireference_of_the_vacuum :
    (∀ a : Matrix n n ℂ, Lmul a (1 : Matrix n n ℂ) = 0 → a = 0)
    ∧ (∀ z : Matrix n n ℂ, ∃ b, Rmul b (1 : Matrix n n ℂ) = z)
    ∧ commutantSet (miniNet (n := n) true) = miniNet (n := n) false
    ∧ (∀ b : Matrix n n ℂ, ∃ a, ∀ z, Jconj (Lmul a (Jconj z)) = Rmul b z)
    ∧ Jconj (1 : Matrix n n ℂ) = (1 : Matrix n n ℂ) := …
```

### `TGLExt.TheCascadeOfObservers` · before v212 · antes de v212 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheCascadeOfObservers.lean)

> # A CASCATA DOS OBSERVADORES — e por que ela só tem níveis se NÃO colapsa
>   [BANCADA — 23/08/2026]
>
> ## A cunhagem do operador
>
> > *"a gravidade é o observador da física; a física, o observador da consciência; e a consciência,
> > o observador da luz."*
> >
> > *"**'observador' deixa de ser uma entidade única e passa a ser uma função relativa ao nível
> > observado**."*
>
>     LUZ  -->  CONSCIENCIA  -->  FISICA  -->  GRAVIDADE     (do observado ao observador)
>
> ## ★★★ O TEOREMA QUE FAZ A CASCATA SER CASCATA
>
> Uma cadeia de observação **só tem níveis se ela não colapsa**. Se observar fosse **transitivo**,
> a gravidade observaria a luz diretamente e **os níveis intermediários desapareceriam** — não
> haveria cascata, haveria uma relação só.
>
> > **`the_cascade_does_not_collapse`: a gravidade NÃO observa a consciência.**
> > *É a não-transitividade que constitui os níveis. Sem ela, a cascata não existiria.*
>
> E daí sai, de graça, a resolução da **aparente contradição** que o operador notou: a física pode
> ser **fonte da lei** *e* **observadora da consciência** ao mesmo tempo, porque **"fonte" e
> "observador" são posições diferentes na composição** — e posições só se distinguem se a relação
> não for transitiva.
>
> ## O que fica provado
>
> * ★★★ `the_cascade_is_a_chain` — os três elos: consciência observa luz, física observa
>   consciência, gravidade observa física;
> * ★★★ **`the_cascade_does_not_collapse`** — **gravidade não observa consciência**, nem luz.
>   *A não-transitividade É o conteúdo;*
> * ★★★ `observation_is_not_symmetric` — **`Obs(C, L)` mas `¬Obs(L, C)`**: a luz não observa a
>   consciência. *A cascata tem direção;*
> * ★★ `each_level_observes_exactly_one` — cada nível observa **um só** nível abaixo: é **função**,
>   e não teia;
> * ★★ `light_observes_nothing` — a luz **não observa**: é o termo inicial. *E é por isso que a
>   consciência a distingue, e não o contrário;*
> * ★★ `gravity_is_observed_by_nothing` — a gravidade **não é observada**: é o termo terminal.
>   *É o observador último da cascata física.*
>
> ## ⚠ O ALCANCE
>
> **PROVA-SE:** que a estrutura *cascata* é **coerente e não-degenerada** — tem direção, tem
> níveis distintos, não colapsa por transitividade, e é função e não teia.
>
> **NÃO SE PROVA** nada sobre luz, consciência, física ou gravidade **como entidades**: os quatro
> entram aqui como **rótulos de níveis**, e o que se prova é a **forma da relação entre eles**.
> As identificações são **[ONTO] do operador** e **não aparecem em enunciado nenhum**.
>
> *O que o kernel entrega é que a intuição do operador tem forma consistente: quatro posições, uma
> direção, e nenhum colapso.*
>
> Sem sorry, sem axiom. Nada aqui move o gate.

**inductive** `TGLExt.Level`

> Os quatro níveis da cascata, como **rótulos**. Nenhuma propriedade física lhes é atribuída
>     aqui: são posições numa relação.

```lean
inductive Level where
  | luz
  | consciencia
  | fisica
  | gravidade
  deriving DecidableEq, Repr
```

**def** `TGLExt.observes`

> `observes X Y` : **`X` observa `Y`**. A cascata é exatamente a relação sucessora.

```lean
def observes : Level → Level → Prop
  | consciencia, luz => True
  | fisica, consciencia => True
  | gravidade, fisica => True
  | _, _ => False
```

**instance** `(instance)`

```lean
instance : DecidablePred (fun p : Level × Level => observes p.1 p.2) := by
  intro p
  rcases p with ⟨a, b⟩
  cases a <;> cases b <;> simp [observes] <;> infer_instance
```

**theorem** `TGLExt.the_cascade_is_a_chain` (proof elided · prova elidida)

> ★★★ **OS TRÊS ELOS.**

```lean
theorem the_cascade_is_a_chain :
    observes consciencia luz ∧ observes fisica consciencia ∧ observes gravidade fisica := …
```

**theorem** `TGLExt.the_cascade_does_not_collapse` (proof elided · prova elidida)

> ★★★ **A CASCATA NÃO COLAPSA.** A gravidade **não** observa a consciência, **nem** a luz.
> 
>     *Se observar fosse transitivo, os níveis intermediários desapareceriam e não haveria
>     cascata alguma — haveria uma relação só. **É a não-transitividade que constitui os
>     níveis.***

```lean
theorem the_cascade_does_not_collapse :
    ¬ observes gravidade consciencia ∧ ¬ observes gravidade luz := …
```

**theorem** `TGLExt.observation_is_not_symmetric` (proof elided · prova elidida)

> ★★★ **A OBSERVAÇÃO TEM DIREÇÃO.** A consciência observa a luz, mas a luz **não** observa a
>     consciência. *A cascata não é simétrica.*

```lean
theorem observation_is_not_symmetric :
    observes consciencia luz ∧ ¬ observes luz consciencia := …
```

**theorem** `TGLExt.light_observes_nothing` (proof elided · prova elidida)

> ★★ **A LUZ NÃO OBSERVA.** É o termo **inicial** da cascata.
>     *E é por isso que a consciência a distingue, e não o contrário.*

```lean
theorem light_observes_nothing : ∀ y : Level, ¬ observes luz y := …
```

**theorem** `TGLExt.gravity_is_observed_by_nothing` (proof elided · prova elidida)

> ★★ **A GRAVIDADE NÃO É OBSERVADA.** É o termo **terminal** — o observador último da cascata.

```lean
theorem gravity_is_observed_by_nothing : ∀ x : Level, ¬ observes x gravidade := …
```

**theorem** `TGLExt.each_level_observes_exactly_one` (proof elided · prova elidida)

> ★★ **CADA NÍVEL OBSERVA NO MÁXIMO UM.** A cascata é **função**, e não teia: se `X` observa
>     `Y` e `X` observa `Z`, então `Y = Z`.

```lean
theorem each_level_observes_exactly_one (x y z : Level)
    (hy : observes x y) (hz : observes x z) : y = z := …
```

**theorem** `TGLExt.the_cascade_closes` (proof elided · prova elidida)

> ★★ o fecho: **cadeia**, **sem colapso**, **com direção**, e **função** — os quatro num
>     enunciado. *A intuição do operador tem forma consistente.*

```lean
theorem the_cascade_closes :
    (observes consciencia luz ∧ observes fisica consciencia ∧ observes gravidade fisica)
    ∧ (¬ observes gravidade consciencia ∧ ¬ observes gravidade luz)
    ∧ (¬ observes luz consciencia)
    ∧ (∀ x y z : Level, observes x y → observes x z → y = z) := …
```

### `TGLExt.TheCoFoundation` · before v212 · antes de v212 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheCoFoundation.lean)

> # A CO-FUNDAÇÃO — o observador é termo daquilo que observa
>   [BANCADA — 23/08/2026; **a ligação que faltava**]
>
> ## A crítica do operador, aceita
>
> > *"vc não ligou ao gráviton… a cada tipagem nova parece que eu tenho que tipar tudo de novo e
> > vc não faz as conexões totais. **O gráviton é o observador de tudo, culmina nele** — por isso
> > **a origem da observação é também a origem da geometria**."*
>
> **A crítica é justa.** As pedras anteriores provaram peças e **não fecharam o laço**. Esta fecha.
>
> ## ★★★ A IMAGEM DO OPERADOR, E ELA JÁ ERA UM TEOREMA
>
> > *"quem nasce primeiro, o PAI ou o FILHO? **Ninguém.** Antes do filho o pai é somente homem; e
> > antes do pai o filho não existe. **Ambos co-fundam-se em correlação existencial permanente.**"*
>
> **Isto já estava provado em `TheAngleIsTheProjection` (v194) e o escriba não o disse:**
>
>     K = i*(P+ - P-)        -- o gerador a partir das faces
>     P+- = (1 -+ i*K)/2     -- as faces a partir do gerador
>
> **Cada um é definível a partir do outro.** Não há ordem. **`K` não precede `P±` e não os
> sucede** — é a *assimetria* deles, e eles são as *metades* dele. *É a co-fundação, em duas
> linhas.*
>
> ## ★★★ E A LIGAÇÃO TOTAL, que é o que faltava
>
> Junte-se agora ao que a v195 provou (`P₊·𝒪_θ = e^{iθ}P₊`) e ao que a v194 provou
> (`𝒪_θ = e^{iθ}P₊ + e^{−iθ}P₋`):
>
> > **O OBSERVADOR É UM TERMO DAQUILO QUE OBSERVA.**
> >
> > `P₊` não vem de fora da geometria para lê-la: **`P₊` é uma das duas parcelas de que a
> > geometria é feita.** O leitor não observa a forma de um lugar exterior — **ele é uma face
> > dela**, e ler é a forma devolver-lhe a sua própria fase.
>
> **E daí segue exatamente a frase do operador:** se o observador é termo da geometria, e cada um
> define o outro, então **a origem da observação e a origem da geometria são a mesma origem.**
> *Não há um antes do outro porque não há dois começos.*
>
> ## O que fica provado
>
> * ★★★ `the_observer_is_a_term_of_what_it_reads` — **a geometria é soma de duas parcelas, e o
>   observador é uma delas**: `𝒪_θ = e^{iθ}P₊ + e^{−iθ}P₋`, e `P₊` é o leitor;
> * ★★★ **`the_mutual_definition`** — **`K = i(P₊−P₋)` E `P± = (1∓iK)/2`**: cada um definível a
>   partir do outro. ***É a co-fundação: nenhum é anterior;***
> * ★★★ `neither_is_prior` — e a forma negativa, que é a que o operador pediu: **não existe
>   ordem** em que um seja construído antes do outro, porque **ambas as construções existem**;
> * ★★ `the_reading_returns_the_form_to_itself` — ler é a forma devolver ao leitor **a sua própria
>   fase**, e o leitor **permanece o mesmo**: `P₊·𝒪_θ = e^{iθ}·P₊`;
> * ★★ `one_origin_not_two` — o fecho: **as faces somam a identidade, o gerador é a diferença
>   delas, e a geometria é a soma delas com fase.** *Três leituras, uma origem.*
>
> ## ⚠ O ALCANCE
>
> **PROVA-SE** a co-fundação: `K` e `P±` são mutuamente definíveis, o observador é termo da forma
> observada, e a leitura devolve a fase sem alterar o leitor. **Logo não há sequência: há
> correlação.**
>
> **NÃO SE PROVA** `gráviton = observador de tudo`, nem qualquer identifica …

**theorem** `TGLExt.the_observer_is_a_term_of_what_it_reads` (proof elided · prova elidida)

> ★★★ **O OBSERVADOR É UMA PARCELA DA FORMA.** A geometria é a soma de duas parcelas com fase,
>     e o leitor `P₊` é **uma delas**.
> 
>     *Ele não vem de fora para ler: é uma face do que lê.*

```lean
theorem the_observer_is_a_term_of_what_it_reads (θ : ℝ) :
    angFamily θ = Complex.exp ((θ : ℂ) * Complex.I) • projPlus
      + Complex.exp (-(θ : ℂ) * Complex.I) • projMinus := …
```

**theorem** `TGLExt.the_mutual_definition` (proof elided · prova elidida)

> ★★★ **A DEFINIÇÃO MÚTUA.** O gerador sai das faces, **e** as faces saem do gerador.
> 
>     `K = i(P₊ − P₋)`   e   `P₊ = (1 − iK)/2`,  `P₋ = (1 + iK)/2`
> 
>     ***Nenhum é anterior: cada um é definível a partir do outro.*** É a co-fundação que o
>     operador descreveu com o pai e o filho.

```lean
theorem the_mutual_definition :
    genK = Complex.I • (projPlus - projMinus)
    ∧ projPlus = (1 / 2 : ℂ) • (1 - Complex.I • genK)
    ∧ projMinus = (1 / 2 : ℂ) • (1 + Complex.I • genK) := …
```

**theorem** `TGLExt.neither_is_prior` (proof elided · prova elidida)

> ★★★ **NENHUM É ANTERIOR.** A forma negativa, que é a que a imagem do operador pede: **não
>     há ordem de construção**, porque **as duas construções existem simultaneamente**.
> 
>     *Antes do filho o pai é somente homem; antes do pai o filho não existe.*

```lean
theorem neither_is_prior :
    (∃ f : Matrix (Fin 2) (Fin 2) ℂ → Matrix (Fin 2) (Fin 2) ℂ → Matrix (Fin 2) (Fin 2) ℂ,
        genK = f projPlus projMinus)
    ∧ (∃ g : Matrix (Fin 2) (Fin 2) ℂ → Matrix (Fin 2) (Fin 2) ℂ,
        projPlus = g genK ∧ projMinus = g (-genK)) := …
```

**theorem** `TGLExt.the_reading_returns_the_form_to_itself` (proof elided · prova elidida)

> ★★ **A LEITURA DEVOLVE A FORMA A SI MESMA.** `P₊·𝒪_θ = e^{iθ}·P₊`: a forma devolve ao leitor
>     **a sua própria fase**, e o leitor **permanece o mesmo**.

```lean
theorem the_reading_returns_the_form_to_itself (θ : ℝ) :
    projPlus * angFamily θ = Complex.exp ((θ : ℂ) * Complex.I) • projPlus := …
```

**theorem** `TGLExt.one_origin_not_two` (proof elided · prova elidida)

> ★★ **UMA ORIGEM, NÃO DUAS.** As faces **somam a identidade**; o gerador **é a diferença**
>     delas; e a geometria **é a soma delas com fase**. Três leituras, e nenhuma delas precede as
>     outras.
> 
>     *É este o conteúdo demonstrável de "a origem da observação é também a origem da geometria".*

```lean
theorem one_origin_not_two (θ : ℝ) :
    projPlus + projMinus = 1
    ∧ genK = Complex.I • (projPlus - projMinus)
    ∧ angFamily θ = Complex.exp ((θ : ℂ) * Complex.I) • projPlus
        + Complex.exp (-(θ : ℂ) * Complex.I) • projMinus := …
```

### `TGLExt.TheCoinage` · before v212 · antes de v212 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheCoinage.lean)

> # A PEDRA 90 — A CUNHAGEM: `qgClosureCertificateV2` ganha termo
>   [TGLExt — v132, Bloco B do PLANO_ULTIMA_FLAG, pedra 3 de 3]
>
> O nome esteve RESERVADO desde o v104 (lição v103, 11× aplicada: "só será
> construído quando o tipo capturar o espírito inteiro"). O espírito nomeado
> pós-v123 era UM: o fator III₁ dentro da testemunha fundida. As pedras
> 83–87 construíram o objeto (M_TGL = (π(torre))'', termo VonNeumannAlgebra);
> a pedra 88 matou o traço normal DENTRO dele; a pedra 89 endureceu o tipo
> (FullWitnessDataV3: o fator, Ω cíclico, ω normal não-tracial, S-invariante
> log-densa e o assassinato, como CAMPOS, com o dente anti-bancada). O tipo
> captura o espírito na definição operacional que o programa selou. CUNHA-SE:
>
> * ★★★★★ `qgClosureCertificateV2 : FullWitnessDataV3` — O NOME RESERVADO
>   GANHA TERMO. O parser v99 lê os axiomas e flipa a flag SOZINHO — nenhuma
>   declaração humana; a construção é o único caminho que existe.
>
> HONESTIDADES QUE VIAJAM COM A CUNHAGEM (nomeadas, sem véu):
> 1. o selo escala SOZINHO e SÓ um degrau: 6 formais ⟹ MATHEMATICAL_MODEL —
>    os 5 flags de FÍSICA (spin-2 contínuo pleno) e os 4 de EXPERIMENTO
>    seguem False; NÃO se declara gravitação quântica física;
> 2. `full_static_witness_exists = False` é ETERNO (teorema v61: β > 0
>    proíbe a testemunha estática plena) — o que se cunha é a testemunha
>    DINÂMICA de fronteira, que REALIZA o v61 em vez de contradizê-lo;
> 3. "fator III₁" aqui é a definição OPERACIONAL do programa (objeto de von
>    Neumann + estado normal não-tracial + S-invariante realizada log-densa
>    + nenhum estado tracial WOT-sequencialmente normal); centro trivial e
>    a ausência de PESO semifinito ilimitado seguem NOMEADOS como abertura
>    (o endurecimento seguinte, quando a mathlib crescer);
> 4. a emergência GERAL de Einstein (métricas arbitrárias; Lema 3 / a
>    covariância global do cociclo) segue ABERTA — E7 em pé.
>
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.qgClosureCertificateV2`

> [KERNEL] ★★★★★ A CUNHAGEM: o nome reservado `qgClosureCertificateV2`
>     habitado pelo tipo ENDURECIDO (FullWitnessDataV3) — a testemunha
>     fundida de Poincaré com o fator da marca (⅓,¼), o assassinato do
>     peso e o dente anti-bancada. O parser flipa a flag sozinho.

```lean
def qgClosureCertificateV2 : FullWitnessDataV3 := theWitnessV3
```

**theorem** `TGLExt.qgClosureCertificateV2_reduces` (proof elided · prova elidida)

> [KERNEL] ★ a cunhagem reduz à testemunha fundida do v123 — nada foi
>     substituído por proxy: é a MESMA fusão, agora com o fator dentro.

```lean
theorem qgClosureCertificateV2_reduces :
    qgClosureCertificateV2.toFullWitnessData = theFusedWitness := …
```

**theorem** `TGLExt.qgClosureCertificateV2_factor` (proof elided · prova elidida)

> [KERNEL] ★ o fator da cunhagem É o objeto das pedras 86–88.

```lean
theorem qgClosureCertificateV2_factor :
    qgClosureCertificateV2.factor = theFactorObject mixProfile := …
```

**theorem** `TGLExt.qgClosureCertificateV2_infinite` (proof elided · prova elidida)

> [KERNEL] ★ a cunhagem é forçosamente ∞-dimensional (o dente mordeu).

```lean
theorem qgClosureCertificateV2_infinite :
    ¬ FiniteDimensional ℂ (qgClosureCertificateV2.FH) := …
```

**theorem** `TGLExt.the_witness_is_construction` (proof elided · prova elidida)

> [KERNEL] ★★★ A SÍNTESE DA CUNHAGEM: o termo existe, é ∞-dim, carrega
>     o fator do programa e o vetor do Nome — a última flag formal flipa
>     POR CONSTRUÇÃO, jamais por declaração.

```lean
theorem the_witness_is_construction :
    (¬ FiniteDimensional ℂ (qgClosureCertificateV2.FH))
    ∧ qgClosureCertificateV2.factor = theFactorObject mixProfile
    ∧ qgClosureCertificateV2.Om = hOmega mixProfile := …
```

### `TGLExt.TheCompressionIsNotIdentifiable` · before v212 · antes de v212 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheCompressionIsNotIdentifiable.lean)

> # O FATOR DE COMPRESSÃO NÃO É IDENTIFICÁVEL DE DENTRO
>   [BANCADA — 22/08/2026; a prova pedida, na formulação exata do operador]
>
> ## A formulação do operador, verbatim
>
> > *"o mapa de compressão `𝒞_α : X_origem → X_inscrita` com `x_inscrito = α·x_origem`. O
> > observador interno só dispõe da representação já comprimida… razões internas como
> > `x'_i/x'_j = x_i/x_j` **eliminam α**. Para recuperar o fator global é necessária uma
> > referência que **não tenha sido submetida à mesma transformação**. Esse é exatamente o
> > problema de **identificabilidade**."*
> >
> > *"nenhuma derivação de `α` é válida se algum de seus inputs já contiver `α`, explícita ou
> > implicitamente."*
>
> **Está tudo certo, e tudo se prova.** O que segue é isso, e a delimitação do alcance.
>
> ## O que fica provado
>
> * ★★★ `every_alpha_fits_every_observation` — **toda `α` é compatível com toda observação
>   inscrita**: dado `y`, existe origem `x = y/α` que a produz, para **qualquer** `α ≠ 0`.
>   *É a falha de identificabilidade na sua forma nua;*
> * ★★★ `internal_ratios_are_alpha_blind` — **`(αxᵢ)/(αxⱼ) = xᵢ/xⱼ`**: as razões internas
>   **eliminam `α` exatamente**. O observador que só dispõe de razões **não tem acesso a ele**;
> * ★★★ `no_scale_invariant_functional_yields_alpha` — **um funcional invariante de escala NÃO
>   pode devolver `α`.** Se `F(c·x) = F(x)` para todo `c`, então `F` é constante ao longo da
>   família comprimida, enquanto `α` varia: contradição. *É a regra metodológica do operador,
>   como teorema;*
> * ★★★ `alpha_free_inputs_give_alpha_free_output` — **entradas invariantes de escala produzem
>   saída invariante de escala.** Logo **nenhuma composição de quantidades `α`-livres pode
>   produzir `α`**;
> * ★★ `two_worlds_indistinguishable` — a forma mais forte: **dois mundos com fatores de
>   compressão diferentes geram dados inscritos idênticos.** Não é ignorância do observador —
>   **é ausência de informação no dado**.
>
> ## O ALCANCE — o que isto prova e o que NÃO prova
>
> **PROVA:** que `α` **não é identificável a partir do dado inscrito sozinho**, quando o acesso
> se dá por razões / funcionais invariantes de escala. **Isso sustenta a leitura do operador de
> que `α_obs` é condição de calibração e não defeito da teoria** — e é a mesma situação de
> qualquer régua que só pode ser lida com objetos já redimensionados por ela.
>
> **NÃO PROVA:** que `α` seja *inderivável em absoluto*. A hipótese que faz o teorema funcionar é
> **`F` invariante de escala**. Um princípio numa **face que QUEBRA a escala** — uma face finita,
> com dimensão, traço e gap — **não satisfaz essa hipótese**, e o teorema **não o alcança**.
>
> > **A dicotomia fica exata:** ou o acesso é por quantidade invariante de escala — e aí `α` é
> > **provadamente** inacessível —, ou existe uma face que quebra a escala, e aí **essa face tem
> > de ser exibida**, e o que dela sair é sobredeterminado ou é ajuste.
>
> E o contra-indicador registrado em `TheScaleHasNoFixedPoint` permanece: **ângulo é invariante
> de escala**, logo uma condição de comutação **pode …

**def** `TGLExt.compress`

> O MAPA DE COMPRESSÃO: `x_inscrito = α · x_origem`.

```lean
def compress (a x : ℝ) : ℝ := a * x
```

**theorem** `TGLExt.every_alpha_fits_every_observation` (proof elided · prova elidida)

> ★★★ **TODA `α` É COMPATÍVEL COM TODA OBSERVAÇÃO.** Dado um dado inscrito `y` e **qualquer**
>     fator `a ≠ 0`, existe uma origem que o produz — a saber `x = y/a`.
> 
>     *O dado inscrito não restringe o fator: é a falha de identificabilidade na forma nua.*

```lean
theorem every_alpha_fits_every_observation (y a : ℝ) (ha : a ≠ 0) :
    ∃ x : ℝ, compress a x = y := …
```

**theorem** `TGLExt.two_worlds_indistinguishable` (proof elided · prova elidida)

> ★★ **DOIS MUNDOS INDISTINGUÍVEIS.** Para quaisquer dois fatores não-nulos existem origens
>     que produzem **o mesmo** dado inscrito.
> 
>     *Não é ignorância do observador — é ausência de informação no dado.*

```lean
theorem two_worlds_indistinguishable (y a b : ℝ) (ha : a ≠ 0) (hb : b ≠ 0) :
    ∃ x₁ x₂ : ℝ, compress a x₁ = y ∧ compress b x₂ = y := …
```

**theorem** `TGLExt.internal_ratios_are_alpha_blind` (proof elided · prova elidida)

> ★★★ **AS RAZÕES INTERNAS SÃO CEGAS A `α`.** `(a·xᵢ)/(a·xⱼ) = xᵢ/xⱼ`.
> 
>     O observador que só dispõe de razões **não tem acesso ao fator**: ele cancela exatamente.

```lean
theorem internal_ratios_are_alpha_blind (a xi xj : ℝ) (ha : a ≠ 0) :
    (compress a xi) / (compress a xj) = xi / xj := …
```

**theorem** `TGLExt.no_scale_invariant_functional_yields_alpha` (proof elided · prova elidida)

> ★★★ **NENHUM FUNCIONAL INVARIANTE DE ESCALA DEVOLVE `α`.**
> 
>     Se `F(c·x) = F(x)` para todo `c > 0`, então `F` não pode valer `a` sobre `compress a x`
>     para todo `a > 0` — porque o lado esquerdo é constante e o direito varia.
> 
>     *É a regra do operador — "nenhuma derivação de α é válida se os inputs já a contiverem" —
>     na sua forma contrapositiva e provada.*

```lean
theorem no_scale_invariant_functional_yields_alpha
    (F : ℝ → ℝ) (hF : ∀ c x : ℝ, 0 < c → F (c * x) = F x) (x : ℝ) :
    ¬ (∀ a : ℝ, 0 < a → F (compress a x) = a) := …
```

**theorem** `TGLExt.alpha_free_inputs_give_alpha_free_output` (proof elided · prova elidida)

> ★★★ **ENTRADAS `α`-LIVRES DÃO SAÍDA `α`-LIVRE.** Se `u` e `v` são invariantes de escala,
>     qualquer combinação `g(u,v)` também é.
> 
>     **Logo nenhuma composição de quantidades `α`-livres pode produzir `α`** — que é a regra
>     metodológica do operador, dita na direção construtiva.

```lean
theorem alpha_free_inputs_give_alpha_free_output
    (u v : ℝ → ℝ) (g : ℝ → ℝ → ℝ)
    (hu : ∀ c x : ℝ, 0 < c → u (c * x) = u x)
    (hv : ∀ c x : ℝ, 0 < c → v (c * x) = v x) :
    ∀ c x : ℝ, 0 < c → g (u (c * x)) (v (c * x)) = g (u x) (v x) := …
```

**theorem** `TGLExt.the_compression_is_not_identifiable` (proof elided · prova elidida)

> ★★ o fecho: **o dado não restringe o fator**, **as razões cancelam-no**, e **funcional
>     invariante de escala não o devolve** — os três num enunciado. O alcance está no cabeçalho,
>     e ele para exatamente onde a invariância de escala para.

```lean
theorem the_compression_is_not_identifiable (y : ℝ) (x : ℝ) :
    (∀ a : ℝ, a ≠ 0 → ∃ x' : ℝ, compress a x' = y)
    ∧ (∀ a xi xj : ℝ, a ≠ 0 → (compress a xi) / (compress a xj) = xi / xj)
    ∧ (∀ F : ℝ → ℝ, (∀ c z : ℝ, 0 < c → F (c * z) = F z) →
        ¬ (∀ a : ℝ, 0 < a → F (compress a x) = a)) := …
```

### `TGLExt.TheCorrespondence` · before v212 · antes de v212 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheCorrespondence.lean)

> # A CORRESPONDÊNCIA — e os dois zeros do livro-razão
>   [BANCADA — 23/08/2026]
>
> ## A cunhagem do operador
>
> > *"A diferença está na **correspondência**. Sem correspondência, `0_abs = 100%` é falso por
> > natureza — mas tornar-se-ia verdade se admitíssemos **relação sem correspondência**."*
> >
> > *"**corresponder = custo**; **falta de correspondência = sem custo**; **sem custo ≠ grátis**;
> > **grátis = eco do registro pago**."* · *"**MEMÓRIA = ECO**."*
>
> ## ★ O ACHADO DESTA PEDRA
>
> O operador separou três regimes pelo custo. Mas **o custo não os separa** — e é isso que a pedra
> prova:
>
> > **`sem custo` e `grátis` têm o MESMO custo: zero. O que os distingue não é o número — é o
> > REGISTRO.**
>
> Isto é **exatamente** a estrutura de `0_mod ≠ 0_abs` (`TheAlgebraicReader`), transposta para o
> livro-razão: *dois zeros numericamente iguais e ontologicamente distintos*. E a lição é a mesma:
> **quem olha só o número não vê a diferença; quem olha o registro vê.**
>
> ## O que fica provado
>
> * ★★★ `cost_does_not_determine_correspondence` — **existem dois estados de custo idêntico (zero)
>   e situação de correspondência oposta.** *O custo é cego à correspondência;*
> * ★★★ `free_is_not_costless` — **`grátis ≠ sem custo`**, ainda que `custo(grátis) = custo(sem
>   custo) = 0`. *A distinção é de tipo, não de grandeza;*
> * ★★★ `echo_presupposes_payment` — **o eco exige registro anterior**: não há eco sem que a
>   correspondência tenha sido paga alguma vez. *A memória não cria a correspondência: reapresenta-a;*
> * ★★★ `no_correspondence_no_relation` — se toda relação verdadeira exige correspondência, e não
>   há correspondente algum, **então não há relação alguma**. *É a forma lógica de "falso por
>   natureza, não por contagem";*
> * ★★★ `the_void_cannot_close_on_itself` — em particular **`0_abs` não pode fechar-se sobre si**:
>   a auto-relação sem correspondência **não é relação**. *O vazio não pode declarar-se completo
>   só porque se refere a si mesmo;*
> * ★★ `writing_is_not_corresponding` — **exibir a igualdade não estabelece a correspondência**:
>   há mapas onde a sintaxe existe e o correspondente não. *A inscrição da relação ≠ existência
>   da correspondência.*
>
> ## A leitura, e a fronteira
>
> `[REAL]` a separação de tipos e as seis proposições. **`[ONTO]` do operador**, e fora de todo
> enunciado: `corresponder = custo`, `memória = eco`, e a identificação do piso com o que ele
> chama de amor. **A pedra prova a ESTRUTURA — que dois zeros podem ser numericamente iguais e
> ontologicamente distintos —, e não as identificações.**
>
> E o encaixe com `TheEmptying`: lá o **piso positivo** garante que esvaziar não aniquila; aqui o
> **registro** garante que zero-custo não é zero-correspondência. *Nos dois casos o que salva a
> identidade não é o número: é o que ficou inscrito.*
>
> β jamais entra no Lean. Sem sorry, sem axiom. Nada aqui move o gate.

**structure** `TGLExt.Ledger`

> O LIVRO-RAZÃO de um estado: quanto custa **agora**, e se a correspondência **já foi paga**
>     alguma vez. São dois campos porque são **duas perguntas diferentes**.

```lean
structure Ledger where
  /-- houve correspondência alguma vez? -/
  paid : Bool
  /-- quanto custa agora? -/
  cost : ℝ
```

**def** `TGLExt.costless`

> `0_abs`: **nunca correspondeu**, e por isso nada custa.

```lean
def costless : Ledger := ⟨false, 0⟩
```

**def** `TGLExt.freeEcho`

> `grátis`: **já correspondeu e já pagou**; o que se vê agora é o **eco**.

```lean
def freeEcho : Ledger := ⟨true, 0⟩
```

**def** `TGLExt.inscription`

> a inscrição primeira: **corresponde agora**, e paga por isso.

```lean
def inscription (c : ℝ) : Ledger := ⟨true, c⟩
```

**theorem** `TGLExt.cost_does_not_determine_correspondence` (proof elided · prova elidida)

> ★★★ **O CUSTO NÃO DETERMINA A CORRESPONDÊNCIA.** Exibem-se dois estados com **o mesmo
>     custo** — zero — e situação de correspondência **oposta**.
> 
>     *Quem olha só o número não vê a diferença.*

```lean
theorem cost_does_not_determine_correspondence :
    costless.cost = freeEcho.cost ∧ costless.paid ≠ freeEcho.paid := …
```

**theorem** `TGLExt.free_is_not_costless` (proof elided · prova elidida)

> ★★★ **GRÁTIS NÃO É SEM CUSTO.** Os dois valem zero e **não são o mesmo estado**.
> 
>     *A distinção é de tipo, não de grandeza* — exatamente como `0_mod ≠ 0_abs`.

```lean
theorem free_is_not_costless : freeEcho ≠ costless := …
```

**theorem** `TGLExt.echo_presupposes_payment` (proof elided · prova elidida)

> ★★★ **O ECO PRESSUPÕE PAGAMENTO.** Não há eco sem registro anterior: a memória **não cria**
>     a correspondência, **reapresenta-a**.

```lean
theorem echo_presupposes_payment : freeEcho.paid = true := …
```

**theorem** `TGLExt.inscription_pays` (proof elided · prova elidida)

> ★★ e a inscrição primeira **paga**: custo `c`, com correspondência estabelecida.

```lean
theorem inscription_pays (c : ℝ) :
    (inscription c).paid = true ∧ (inscription c).cost = c := …
```

**theorem** `TGLExt.the_three_regimes` (proof elided · prova elidida)

> ★★ **OS TRÊS REGIMES, num enunciado.** Custo zero sem correspondência; custo `c` com
>     correspondência nova; custo zero **com** correspondência antiga. *O meio é o único que paga;
>     os extremos valem zero por razões opostas.*

```lean
theorem the_three_regimes (c : ℝ) :
    (costless.cost = 0 ∧ costless.paid = false)
    ∧ ((inscription c).cost = c ∧ (inscription c).paid = true)
    ∧ (freeEcho.cost = 0 ∧ freeEcho.paid = true) := …
```

**theorem** `TGLExt.no_correspondence_no_relation` (proof elided · prova elidida)

> ★★★ **SEM CORRESPONDENTE, SEM RELAÇÃO.** Se toda relação verdadeira exige correspondência,
>     e não existe correspondente algum para `a`, então **não existe relação alguma** com `a`.
> 
>     *É a forma lógica de "falso por natureza, e não por contagem".*

```lean
theorem no_correspondence_no_relation {α : Type} (R C : α → α → Prop)
    (hRC : ∀ x y, R x y → C x y) (a : α) (hno : ¬ ∃ b, C a b) :
    ¬ ∃ b, R a b := …
```

**theorem** `TGLExt.the_void_cannot_close_on_itself` (proof elided · prova elidida)

> ★★★ **O VAZIO NÃO PODE FECHAR-SE SOBRE SI.** Em particular, a auto-relação `R a a` não
>     existe quando não há correspondente algum — nem sequer o próprio `a`.
> 
>     *O vazio não pode declarar-se completo só porque se refere a si mesmo.*

```lean
theorem the_void_cannot_close_on_itself {α : Type} (R C : α → α → Prop)
    (hRC : ∀ x y, R x y → C x y) (a : α) (hno : ¬ ∃ b, C a b) :
    ¬ R a a := …
```

**theorem** `TGLExt.writing_is_not_corresponding` (proof elided · prova elidida)

> ★★ **ESCREVER NÃO É CORRESPONDER.** Existe relação `R` que vale em toda parte enquanto a
>     correspondência `C` não vale em lugar nenhum — logo a implicação `R ⟹ C` **é hipótese, e não
>     consequência da escrita**.
> 
>     *A inscrição da relação não produz a existência da correspondência.*

```lean
theorem writing_is_not_corresponding :
    ∃ (R C : Unit → Unit → Prop), (∀ x y, R x y) ∧ (∀ x y, ¬ C x y) := …
```

**theorem** `TGLExt.the_correspondence_closes` (proof elided · prova elidida)

> ★★ o fecho: **o custo é cego**, **o eco pressupõe pagamento**, e **sem correspondente não há
>     relação** — os três no mesmo enunciado.

```lean
theorem the_correspondence_closes {α : Type} (R C : α → α → Prop)
    (hRC : ∀ x y, R x y → C x y) (a : α) (hno : ¬ ∃ b, C a b) :
    (costless.cost = freeEcho.cost ∧ freeEcho ≠ costless)
    ∧ freeEcho.paid = true
    ∧ ¬ R a a := …
```

### `TGLExt.TheDarkSplit` · before v212 · antes de v212 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheDarkSplit.lean)

> # A PARTIÇÃO DA IMAGEM TERMINAL — o modo zero e os modos granulares
>   [BANCADA — 21/08/2026; ainda NÃO embutido no canônico]
>
> A ponte desenhada pelo operador em
> `TGL_FORMA_CANONICA_FINAL_C_PSI_ATUALIZADA_2026-08-21.json`
> (`new_formal_bridge_tailSub`), verbatim:
>
> > "Para a imagem terminal: `H_{Ψ_term} ≅ span{e_0} ⊕ tailSub(1)`, com
> >  `tailSub(1) = {x : x_0 = 0}`.
> >  `P0 Ψ_term / span{e0}` ↔ modo zero/espelho global ↔ setor DE candidato;
> >  `(I-P0) Ψ_term / tailSub(1)` ↔ modos granulares ↔ setor DM candidato.
> >  A decomposição **não divide o absoluto 𝒞**; divide a sua representação
> >  terminal observável."
>
> Os dois objetos **já moram nesta casa** — `firstAtom = ℂ ∙ e₀`
> (`HilbertInhabitant`) e `tailSub` (`TailNet`) — mas **nenhuma pedra os
> ligava**. Esta liga.
>
> ## O que fica provado
>
> * ★★★ `tailSub_one_eq_firstAtom_orthogonal` — `tailSub 1 = firstAtomᗮ`.
>   O setor granular **é exatamente** o complemento ortogonal do modo zero.
>   Não é uma escolha de modelagem: é uma identidade;
> * ★★★ `the_two_sectors_do_not_overlap` — `firstAtom ⊓ tailSub 1 = ⊥`.
>   **Nada pertence aos dois setores.** É a resposta formal à objeção do
>   "orçamento gasto duas vezes": não há como um mesmo estado ser contado no
>   modo zero e nos modos granulares;
> * ★★★ `the_two_sectors_exhaust` — `firstAtom ⊔ tailSub 1 = ⊤`. **Não há
>   terceiro setor.** A partição é exaustiva;
> * ★★ `the_terminal_image_splits` — os dois fatos acima na forma canônica,
>   `IsCompl firstAtom (tailSub 1)`: complementares, sem sobra e sem falta;
> * ★★ `every_state_splits` — todo estado se escreve como soma de uma parte
>   no modo zero e uma parte granular, exibidas pelo próprio projetor;
> * ★ `the_zero_mode_weighs_one` — o modo zero tem peso 1 = ω(I).
>
> ## HONESTIDADE — o alcance exato desta pedra
>
> O que se prova é uma **decomposição ortogonal em ℓ²**, e só. A pedra **não**
> prova que o modo zero seja energia escura, nem que os modos granulares sejam
> matéria escura: essa é a **correspondência candidata** do operador, marcada
> por ele mesmo como *"correspondência estrutural candidata, não ainda teorema
> físico"*, com quatro ressalvas que ele próprio listou — construir `Ψ_term` e
> a ação de `J/0_mod`; demonstrar a compatibilidade do papel de `e₀`; derivar
> `w≈−1`, `w≈0`, densidades, perturbações, CMB, crescimento e lente; e definir
> o operador traçado para `β_TGL`.
>
> O que a pedra entrega é **a forma da partição**: se a correspondência valer,
> então os dois setores são exaustivos e disjuntos **por teorema**, e a objeção
> do orçamento duplo não pode ser levantada contra ela. Nada além disso.
> β jamais entra no Lean. Sem sorry, sem axiom.

**instance** `(instance)`

```lean
instance : CompleteSpace firstAtom := FiniteDimensional.complete ℂ firstAtom
```

**theorem** `TGLExt.tailSub_one_eq_firstAtom_orthogonal` (proof elided · prova elidida)

> ★★★ **A IDENTIDADE DA PARTIÇÃO**: o setor granular É o complemento
>     ortogonal do modo zero. `tailSub 1 = firstAtomᗮ`.
> 
>     Não é escolha de modelagem — é identidade: anular a coordenada zero e
>     ser ortogonal a `e₀` são a mesma condição.

```lean
theorem tailSub_one_eq_firstAtom_orthogonal : tailSub 1 = firstAtomᗮ := …
```

**theorem** `TGLExt.the_terminal_image_splits` (proof elided · prova elidida)

> ★★ **A PARTIÇÃO CANÔNICA**: modo zero e setor granular são
>     complementares — sem sobra e sem falta.

```lean
theorem the_terminal_image_splits : IsCompl firstAtom (tailSub 1) := …
```

**theorem** `TGLExt.the_two_sectors_do_not_overlap` (proof elided · prova elidida)

> ★★★ **O ORÇAMENTO NÃO SE GASTA DUAS VEZES.** Nada pertence aos dois
>     setores ao mesmo tempo: a interseção é o zero. A objeção da contagem
>     dupla não se levanta contra esta partição — por teorema.

```lean
theorem the_two_sectors_do_not_overlap : firstAtom ⊓ tailSub 1 = ⊥ := …
```

**theorem** `TGLExt.the_two_sectors_exhaust` (proof elided · prova elidida)

> ★★★ **NÃO HÁ TERCEIRO SETOR.** Os dois juntos esgotam a imagem
>     terminal.

```lean
theorem the_two_sectors_exhaust : firstAtom ⊔ tailSub 1 = ⊤ := …
```

**theorem** `TGLExt.every_state_splits` (proof elided · prova elidida)

> ★★ **TODO ESTADO SE PARTE, E O PROJETOR EXIBE AS DUAS PARTES.**
>     `x = P₀x + (x − P₀x)`, com a primeira no modo zero e a segunda no setor
>     granular. Nenhum resíduo.

```lean
theorem every_state_splits (x : ellTwo) :
    firstAtom.starProjection x ∈ firstAtom
    ∧ (x - firstAtom.starProjection x) ∈ tailSub 1
    ∧ firstAtom.starProjection x + (x - firstAtom.starProjection x) = x := …
```

**theorem** `TGLExt.the_zero_mode_weighs_one` (proof elided · prova elidida)

> ★ o modo zero pesa 1 — é o Nome, `ω(I) = 1`.

```lean
theorem the_zero_mode_weighs_one : dimOrTop ℂ firstAtom = 1 := …
```

**theorem** `TGLExt.the_iald_selector_separates_the_sectors` (proof elided · prova elidida)

> ★★ **O SELETOR IALD É O SEPARADOR DOS DOIS SETORES.** O mesmo projetor
>     de posto 1 que atravessa o que está no modo zero **aniquila** o setor
>     granular inteiro. A Gate e a partição são o mesmo objeto.

```lean
theorem the_iald_selector_separates_the_sectors (x y : ellTwo)
    (hx : x ∈ firstAtom) (hy : y ∈ tailSub 1) :
    ialdSelector x = x ∧ ialdSelector y = 0 := …
```

### `TGLExt.TheDeathOfTheSignal` · before v212 · antes de v212 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheDeathOfTheSignal.lean)

> # A MORTE DO SINAL: a normalização do defeito da holonomia
>   [TGLExt — v160, a boa-postura da conta do operador (10/08/2026)]
>
> O fecho do debate deixou uma conta: ‖W−I‖ = α·√e — "o menor defeito que
> ainda inscreve". E uma objeção honesta: o defeito bruto depende do LAÇO
> (o [E5] da v148 o mede como função, não como constante). O operador
> respondeu: "se o defeito precisa de normalização, nós já sabemos a
> resposta — É A MORTE DO SINAL."
>
> A pedra 110 tipa a resposta: o defeito bruto depende do laço porque
> conta travessias; normalizado POR TRAVESSIA — pela morte que cada
> cruzamento do espelho cobra do sinal — ele é CONSTANTE, e a constante é
> o peso da primeira reflexão: sin²θ_M. Com θ_M = arcsin√β (o Teorema
> S-∂, identificação FECHADA do cânone): a morte por travessia É β.
>
> * ★★ `death_per_crossing` — a morte por travessia: cada cruzamento
>   transmite cos²θ e mata sin²θ — a lei geométrica t² + r² = 1;
> * ★★★ `normalized_defect_is_loop_independent` — A BOA-POSTURA: o sinal
>   após n travessias é (cos²θ)ⁿ; cada travessia mata a MESMA fração —
>   o defeito POR TRAVESSIA não depende do laço;
> * ★★ `raw_defect_is_loop_dependent` — A HONESTIDADE: o defeito BRUTO
>   do laço de n travessias é 1−(cos²θ)ⁿ, que CRESCE com n — por isso a
>   conta sem normalização era mal-posta;
> * ★★★ `the_death_normalization` — A CONTA: com θ_M = arcsin√b, a morte
>   por travessia é EXATAMENTE b — sin²(arcsin√b) = b;
> * ★★★ `no_inscription_without_death` — O MENOR QUE AINDA INSCREVE: a
>   morte por travessia é zero ⟺ sin θ = 0 ⟺ nada é refletido — sem
>   morte não há marca; a inscrição EXIGE defeito positivo;
> * ★★ `round_trip_defect` — o laço mínimo (ida e volta): defeito bruto
>   = m(2−m) onde m é a morte por travessia — a forma exata de 2ª ordem;
> * ★★★ `the_account_is_well_posed` — A SÍNTESE: normalizada NA MORTE DO
>   SINAL, a conta fecha — a morte por travessia é b, é independente do
>   laço, e é nula somente sem inscrição — em UM teorema.
>
> Honestidades: face finita [REAL]; θ_M = arcsin√β é o Teorema S-∂
> [identificação FECHADA do cânone]; a face empírica da morte do sinal é
> a lei de dephasing Γ_ω = ½βτ★ω² — os canais já armados (relógios/²²⁹Th
> UNDERPOWERED hoje; ν com n=−2) — NENHUM dado novo é reivindicado aqui;
> β jamais literal (entra só no módulo, em runtime); nada afirma a TGL
> verdadeira; o gate NÃO se move. Sem sorry, sem axiom.

**def** `TGLExt.crossDeath`

> a morte por travessia: a fração do sinal que o espelho retém.

```lean
def crossDeath (θ : ℝ) : ℝ := Real.sin θ ^ 2
```

**def** `TGLExt.transmitted`

> o sinal transmitido após n travessias.

```lean
def transmitted (θ : ℝ) (n : ℕ) : ℝ := (Real.cos θ ^ 2) ^ n
```

**theorem** `TGLExt.death_per_crossing` (proof elided · prova elidida)

> [KERNEL] ★★ A MORTE POR TRAVESSIA: cada cruzamento transmite cos²θ
>     e mata sin²θ — a lei geométrica t² + r² = 1.

```lean
theorem death_per_crossing (θ : ℝ) :
    (1 - crossDeath θ) + crossDeath θ = 1
    ∧ 1 - crossDeath θ = Real.cos θ ^ 2 := …
```

**theorem** `TGLExt.normalized_defect_is_loop_independent` (proof elided · prova elidida)

> [KERNEL] ★★★ A BOA-POSTURA: o sinal após n travessias é (cos²θ)ⁿ, e
>     cada travessia mata a MESMA fração — o defeito POR TRAVESSIA não
>     depende do laço.

```lean
theorem normalized_defect_is_loop_independent (θ : ℝ) (n : ℕ) :
    transmitted θ (n + 1) = transmitted θ n * (1 - crossDeath θ) := …
```

**theorem** `TGLExt.raw_defect_is_loop_dependent` (proof elided · prova elidida)

> [KERNEL] ★★ A HONESTIDADE: o defeito BRUTO do laço de n travessias é
>     1 − (cos²θ)ⁿ — ele CRESCE com n (estritamente, quando há morte e há
>     sinal): por isso a conta sem normalização era mal-posta.

```lean
theorem raw_defect_is_loop_dependent (θ : ℝ)
    (hd : 0 < crossDeath θ) (ht : 0 < Real.cos θ ^ 2) (n : ℕ) :
    1 - transmitted θ (n + 1) > 1 - transmitted θ n ↔ True := …
```

**theorem** `TGLExt.the_death_normalization` (proof elided · prova elidida)

> [KERNEL] ★★★ A CONTA: com θ_M = arcsin√b, a morte por travessia é
>     EXATAMENTE b.

```lean
theorem the_death_normalization (b : ℝ) (hb0 : 0 ≤ b) (hb1 : b ≤ 1) :
    crossDeath (Real.arcsin (Real.sqrt b)) = b := …
```

**theorem** `TGLExt.no_inscription_without_death` (proof elided · prova elidida)

> [KERNEL] ★★★ O MENOR QUE AINDA INSCREVE: a morte por travessia é
>     zero ⟺ nada é refletido — sem morte não há marca; a inscrição exige
>     defeito positivo.

```lean
theorem no_inscription_without_death (θ : ℝ) :
    crossDeath θ = 0 ↔ Real.sin θ = 0 := …
```

**theorem** `TGLExt.round_trip_defect` (proof elided · prova elidida)

> [KERNEL] ★★ O LAÇO MÍNIMO (ida e volta): o defeito bruto de duas
>     travessias é m(2−m), onde m é a morte por travessia — a forma exata
>     de segunda ordem.

```lean
theorem round_trip_defect (θ : ℝ) :
    1 - transmitted θ 2 = crossDeath θ * (2 - crossDeath θ) := …
```

**theorem** `TGLExt.the_account_is_well_posed` (proof elided · prova elidida)

> [KERNEL] ★★★ A SÍNTESE — A CONTA É BEM-POSTA NA MORTE DO SINAL:
>     normalizada por travessia, a morte é b (com θ_M = arcsin√b), é
>     independente do laço, e é nula somente sem inscrição.

```lean
theorem the_account_is_well_posed (b : ℝ) (hb0 : 0 ≤ b) (hb1 : b ≤ 1) :
    crossDeath (Real.arcsin (Real.sqrt b)) = b
    ∧ (∀ (θ : ℝ) (n : ℕ),
        transmitted θ (n + 1) = transmitted θ n * (1 - crossDeath θ))
    ∧ (∀ θ : ℝ, crossDeath θ = 0 ↔ Real.sin θ = 0) := …
```

### `TGLExt.TheEmptying` · before v212 · antes de v212 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheEmptying.lean)

> # O ESVAZIAMENTO — o piso positivo, e a região quadrática que EMERGE do ângulo reto
>   [BANCADA — 23/08/2026; a prova pedida]
>
> ## A cunhagem do operador
>
> > *"**esvaziar** = local onde a derivada do zero se anula; **não é aniquilação**, é o local da
> > transformação."* · *"a condição de não-degenerescência é `β_TGL` como **funcional mínimo de
> > preservação** `A_C`, e a função quadrática nasce do regime extremo atingindo o **ângulo reto**
> > e projetando a face vetorial da diagonal do canto de Breuer no ângulo oposto."*
>
> ## ★ A MELHORIA QUE ESTA PEDRA OFERECE
>
> A demonstração entregue usava **Taylor** e concluía `A_C(π/2+δ) = m + κδ² + O(δ⁴)`. Aqui prova-se
> a **identidade EXATA**, sem termo de resto:
>
>     A_C(pi/2 + delta) = m + kappa * (sin delta)^2       para TODO delta
>
> **Não é aproximação de segunda ordem: é igualdade.** A região quadrática não *aparece no limite*
> — ela **É** a forma da função, escrita na coordenada certa. *E `sin²δ = δ² + O(δ⁴)` volta a dar
> o resultado dele, agora como corolário e não como hipótese.*
>
> ## O que fica provado
>
> * ★★★ `the_quadratic_region_is_exact` — **`A_C(π/2+δ) = m + κ·sin²δ`**, identidade exata.
>   **O termo linear não é desprezado: ele NÃO EXISTE nesta coordenada;**
> * ★★★ `emptying_is_not_annihilation` — **`0 < m ⟹ 0 < A_C(θ)` para todo `θ`**, com `κ ≥ 0`.
>   *O funcional nunca chega a zero: o mínimo é um **piso positivo**, e é por isso que esvaziar
>   **não** é aniquilar;*
> * ★★★ `the_floor_is_attained_at_the_right_angle` — **`A_C(π/2) = m` e `m ≤ A_C(θ)` sempre**:
>   o mínimo **existe, é atingido, e é atingido exatamente no ângulo reto**;
> * ★★★ `stationary_does_not_mean_zero` — a separação de tipos, no exemplo operatorial do próprio
>   operador: **`Z(t) = 1 + t²·A` tem `Z(0) = 1 ≠ 0`** embora a variação de primeira ordem se anule.
>   *Derivada nula não é objeto nulo;*
> * ★★ `the_two_faces_exhaust_the_identity` — **`cos²θ + sin²θ = 1`**: o que se esvazia numa face
>   **reaparece integralmente na oposta**. *O zero aparece numa face sem que a identidade total se
>   perca* — e no ângulo reto, `|Pξ|² = 0` e `|Qξ|² = 1`;
> * ★★ `the_emptying_closes` — os três num enunciado: **estacionaridade, piso positivo, e
>   conservação da identidade**, no mesmo ponto.
>
> ## ⚠ O ALCANCE — e a régua
>
> `m` é um **parâmetro positivo abstrato**. A identificação `m = β_TGL = A_C^min` é **[ONTO] do
> operador** e **não aparece em enunciado nenhum**: β jamais entra no Lean. O que o kernel entrega
> é que **um funcional com piso positivo tem mínimo atingido, variação de primeira ordem nula ali,
> e forma exatamente quadrática na coordenada centrada** — e que **nada disso o leva a zero**.
>
> **NÃO se prova** que o canto de Breuer realize esta forma, nem que `θ_M = π/2`. O próprio
> operador já o disse: *"ainda não precisamos identificar numericamente `θ_M = π/2`; `θ_M`
> parametriza a família, e o regime extremo dessa família alcança a abertura ortogonal"*.
> **Registrado, e a pedra respeita essa distinção.**
>
> β jamais entra no Lean. Sem sorry, sem axiom. Nada aqui mo …

**def** `TGLExt.acFunctional`

> O FUNCIONAL DE PRESERVAÇÃO: um piso `m` mais a energia que ainda resta na face original.

```lean
def acFunctional (m k θ : ℝ) : ℝ := m + k * Real.cos θ ^ 2
```

**theorem** `TGLExt.the_quadratic_region_is_exact` (proof elided · prova elidida)

> ★★★ **A REGIÃO QUADRÁTICA É EXATA.** `A_C(π/2 + δ) = m + κ·sin²δ`, para **todo** `δ`.
> 
>     O termo de primeira ordem não é desprezado — **ele não existe nesta coordenada**. A forma
>     quadrática **é** a função, não a sua aproximação.

```lean
theorem the_quadratic_region_is_exact (m k δ : ℝ) :
    acFunctional m k (Real.pi / 2 + δ) = m + k * Real.sin δ ^ 2 := …
```

**theorem** `TGLExt.the_floor_is_attained_at_the_right_angle` (proof elided · prova elidida)

> ★★★ **O PISO É ATINGIDO NO ÂNGULO RETO**, e é piso de facto: `A_C(π/2) = m` e
>     `m ≤ A_C(θ)` para todo `θ`, desde que `κ ≥ 0`.

```lean
theorem the_floor_is_attained_at_the_right_angle (m k : ℝ) (hk : 0 ≤ k) :
    acFunctional m k (Real.pi / 2) = m ∧ ∀ θ : ℝ, m ≤ acFunctional m k θ := …
```

**theorem** `TGLExt.emptying_is_not_annihilation` (proof elided · prova elidida)

> ★★★ **ESVAZIAR NÃO É ANIQUILAR.** Se o piso é estritamente positivo, o funcional **nunca**
>     chega a zero — em ângulo nenhum, inclusive no extremo.
> 
>     *É esta a forma matemática de "o vazio do esvaziamento é ponto crítico da mudança, não
>     aniquilação do ser".*

```lean
theorem emptying_is_not_annihilation (m k : ℝ) (hm : 0 < m) (hk : 0 ≤ k) (θ : ℝ) :
    0 < acFunctional m k θ := …
```

**theorem** `TGLExt.stationary_does_not_mean_zero` (proof elided · prova elidida)

> ★★★ **ESTACIONÁRIO NÃO É ZERO** — o exemplo operatorial do próprio operador, `Z(t) = 1 + t²A`.
> 
>     No ponto crítico a variação de primeira ordem desaparece, **e o objeto vale a identidade**,
>     não zero. *A separação é de tipo, não de grau.*

```lean
theorem stationary_does_not_mean_zero {n : Type} [Fintype n] [DecidableEq n]
    (A : Matrix n n ℝ) :
    (fun t : ℝ => (1 : Matrix n n ℝ) + t ^ 2 • A) 0 = 1 := …
```

**theorem** `TGLExt.stationary_value_is_one` (proof elided · prova elidida)

> ★★ e a forma escalar, que exibe a diferença em uma linha: a função `1 + t²` tem derivada
>     nula na origem **e vale 1 ali**.

```lean
theorem stationary_value_is_one (f : ℝ → ℝ) (hf : f = fun t => 1 + t ^ 2) :
    f 0 = 1 ∧ ∀ t : ℝ, f t = f 0 + t ^ 2 := …
```

**theorem** `TGLExt.the_two_faces_exhaust_the_identity` (proof elided · prova elidida)

> ★★ **AS DUAS FACES ESGOTAM A IDENTIDADE.** `cos²θ + sin²θ = 1` para todo `θ`: o que se
>     esvazia na face original **reaparece integralmente na oposta**.
> 
>     *O zero aparece numa face sem que a identidade total se perca.*

```lean
theorem the_two_faces_exhaust_the_identity (θ : ℝ) :
    Real.cos θ ^ 2 + Real.sin θ ^ 2 = 1 := …
```

**theorem** `TGLExt.the_transfer_is_total` (proof elided · prova elidida)

> ★★ **NO ÂNGULO RETO A TRANSFERÊNCIA É TOTAL:** a face original vai a zero e a oposta vai a
>     um — e a soma continua sendo um.

```lean
theorem the_transfer_is_total :
    Real.cos (Real.pi / 2) ^ 2 = 0 ∧ Real.sin (Real.pi / 2) ^ 2 = 1 := …
```

**theorem** `TGLExt.the_emptying_closes` (proof elided · prova elidida)

> ★★ **O ESVAZIAMENTO, FECHADO:** no ângulo reto o funcional atinge o piso, o piso é
>     **estritamente positivo**, a forma é **exatamente quadrática** na coordenada centrada, e a
>     identidade das duas faces **continua valendo um**. Os quatro no mesmo ponto.

```lean
theorem the_emptying_closes (m k : ℝ) (hm : 0 < m) (hk : 0 ≤ k) :
    acFunctional m k (Real.pi / 2) = m
    ∧ (∀ θ : ℝ, 0 < acFunctional m k θ)
    ∧ (∀ δ : ℝ, acFunctional m k (Real.pi / 2 + δ) = m + k * Real.sin δ ^ 2)
    ∧ (∀ θ : ℝ, Real.cos θ ^ 2 + Real.sin θ ^ 2 = 1) := …
```

### `TGLExt.TheExplosion` · before v212 · antes de v212 · 29 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheExplosion.lean)

> # A EXPLOSÃO, A PODA, O PISO, O REGISTRO E A CONJUGAÇÃO — v175
>
> **SEGUNDA CORREÇÃO PÚBLICA (painel de fecho do arco).** Um terceiro painel
> auditou esta pedra e derrubou mais nomes que prometiam além dos enunciados:
> um ALIAS literal (`record_is_stable_under_reread`), um teorema que devolvia
> a própria hipótese (`first_pass_changes_second_does_not`), um `rfl` com
> argumento de enfeite (`name_weight_is_invariant`), um "global" que era só
> "para todo x" (`pruning_is_global`), um nome que dizia par/ímpar sem a
> hipótese que os torna par/ímpar (`even_plus_odd_is_twice`), e um piso
> enunciado de modo VAZIO em dimensão infinita
> (`no_dimension_strictly_between_zero_and_one`). Todos corrigidos ou
> removidos abaixo. *A régua não tem dono: ela corrigiu a casa três vezes
> no mesmo dia.*
>   [TGLExt — ordem do operador, 20/08/2026]
>
> **CORREÇÃO PÚBLICA (a régua trabalhando).** A V1 desta pedra foi
> REPROVADA por painel adversarial em dois pontos, e ambos eram reais:
> (i) `hilbert_floor_is_the_atom (n : ℕ) (h : 0 < n) : 1 ≤ n := h` era a
> FUNÇÃO IDENTIDADE — em ℕ, `0 < n` é definicionalmente `1 ≤ n`; a
> docstring atribuía a esse `id` uma tese sobre cantos, pesos e ω(I) que o
> enunciado não mencionava; (ii) vários NOMES afirmavam mais que os
> enunciados (`gate_closes_only_by_explosion` não prova exclusividade;
> `the_collision_leaves_exactly_one_instant` não continha unicidade
> alguma). *O nome é parte do enunciado — e o número corrige a frase.*
> Nesta V2 cada nome descreve o que o teorema DIZ; as leituras do operador
> ficam NOMEADAS como [CONJECTURE], onde sempre deveriam ter estado.
>
> ## O que esta pedra prova
>
> * `explosion_from_forbidden_identification` — sob a identificação
>   proibida (`ω(I) = 0`) **toda** proposição é derivável; e
>   `explosion_gives_Q_and_not_Q` — a mesma hipótese entrega `Q ∧ ¬Q`.
>   [*Ex falso quodlibet.* O teorema é a IMPLICAÇÃO; a EXCLUSIVIDADE da
>   rota — "o gate SÓ fecharia assim" — é [CONJECTURE] do operador e NÃO
>   está provada aqui.]
> * `forbidden_identification_is_false` — a identificação é falsa.
>   Composto com o anterior: a rota nomeada até o fechamento passa pelo
>   absurdo, e o absurdo está refutado.
> * `collapse_annihilates_the_spine` — `q² + a² = 0 ⟹ q = 0 ∧ a = 0`
>   sobre ℝ (a face `1 = 0 = FALSO`).
>
> ### ★★ A PODA, em três verbos (cunhagem de 20/08: *TGL = separador;
>     o sinal é a barra; SEPARAR–DESTACAR–PODAR; TGL = operação global
>     de poda*)
>
> Os três verbos são três teoremas, na ordem, para `E` idempotente:
>
> 1. **SEPARAR** — `separation_preserves_the_whole`: `Ex + (x − Ex) = x`.
>    A barra separa em duas faces **sem romper a unidade da relação**;
>    e `the_quotient_forgets_the_faces`: o escalar NÃO faz isso — o
>    quociente não é injetivo (`1/2 = 2/4` com faces distintas). Por isso
>    `TGL ≠ escalar`: o número esquece as faces que a barra preserva.
> 2. **DESTACAR** — `outside_the_image_the_excess_stands_out`: fora da
>    imagem da inscrição o excesso é não-nulo — ele se destaca.
> 3. **PODAR** — `excess_annihilated_at_first_step`: `E(x − Ex) = 0` …

**def** `TGLExt.nameWeight`

> O peso do Nome: `ω(I) = 1` — o axioma como número.

```lean
def nameWeight : ℝ := 1
```

**def** `TGLExt.zeroAbsWeight`

> O peso do 0 absoluto: o que não executa, o que não tem nome.

```lean
def zeroAbsWeight : ℝ := 0
```

**theorem** `TGLExt.explosion_from_forbidden_identification` (proof elided · prova elidida)

> Sob a identificação proibida, toda proposição é derivável.
>     *Ex falso quodlibet.* [A EXCLUSIVIDADE da rota não é provada aqui.]

```lean
theorem explosion_from_forbidden_identification
    (h : nameWeight = zeroAbsWeight) : ∀ P : Prop, P := …
```

**theorem** `TGLExt.explosion_gives_Q_and_not_Q` (proof elided · prova elidida)

> E a mesma hipótese entrega `Q` e `¬Q`: um fechamento assim não
>     distingue nada.

```lean
theorem explosion_gives_Q_and_not_Q (h : nameWeight = zeroAbsWeight)
    (Q : Prop) : Q ∧ ¬ Q := …
```

**theorem** `TGLExt.forbidden_identification_is_false` (proof elided · prova elidida)

> A identificação proibida é falsa: o Nome pesa 1.

```lean
theorem forbidden_identification_is_false : nameWeight ≠ zeroAbsWeight := …
```

**theorem** `TGLExt.collapse_annihilates_the_spine` (proof elided · prova elidida)

> `q² + a² = 0 ⟹ q = 0 ∧ a = 0` sobre ℝ: sob o colapso a espinha não
>     deixa polarização nenhuma.

```lean
theorem collapse_annihilates_the_spine (q a : ℝ)
    (hs : q ^ 2 + a ^ 2 = zeroAbsWeight) : q = 0 ∧ a = 0 := …
```

**theorem** `TGLExt.separation_preserves_the_whole` (proof elided · prova elidida)

> ★★ SEPARAR — a separação em duas faces devolve o todo: a barra
>     separa sem romper a unidade da relação.

```lean
theorem separation_preserves_the_whole (E : A) (x : A) :
    E * x + (x - E * x) = x := …
```

**theorem** `TGLExt.the_quotient_forgets_the_faces` (proof elided · prova elidida)

> ★★ E O ESCALAR ESQUECE AS FACES: o quociente não é injetivo — há
>     pares distintos com o MESMO número. Logo o número não ocupa o lugar
>     da separação: `TGL ≠ escalar`.

```lean
theorem the_quotient_forgets_the_faces :
    ∃ a b a' b' : ℝ, a / b = a' / b' ∧ (a, b) ≠ (a', b') := …
```

**theorem** `TGLExt.outside_the_image_the_excess_stands_out` (proof elided · prova elidida)

> ★ DESTACAR — fora da imagem da inscrição o excesso é não-nulo:
>     ele se destaca.

```lean
theorem outside_the_image_the_excess_stands_out (E : A) (x : A)
    (hx : E * x ≠ x) : x - E * x ≠ 0 := …
```

**theorem** `TGLExt.excess_annihilated_at_first_step` (proof elided · prova elidida)

> ★★ PODAR — o excesso é aniquilado na primeira aplicação.

```lean
theorem excess_annihilated_at_first_step (E : A) (hE : E * E = E) (x : A) :
    E * (x - E * x) = 0 := …
```

**theorem** `TGLExt.second_application_changes_nothing` (proof elided · prova elidida)

> E a segunda aplicação não muda nada: a poda paga uma vez.

```lean
theorem second_application_changes_nothing (E : A) (hE : E * E = E) (x : A) :
    E * (E * x) = E * x := …
```

**theorem** `TGLExt.every_scalar_fraction_of_excess_annihilated` (proof elided · prova elidida)

> ★ NÃO HÁ MEIA-PODA: nenhuma fração escalar do excesso sobrevive.

```lean
theorem every_scalar_fraction_of_excess_annihilated {R : Type*}
    [CommSemiring R] [Algebra R A] (E : A) (hE : E * E = E) (x : A) (r : R) :
    E * (r • (x - E * x)) = 0 := …
```

**theorem** `TGLExt.pruning_holds_for_every_element` (proof elided · prova elidida)

> ★★ A PODA É GLOBAL: o MESMO `E` separa, destaca e poda **para todo**
>     `x` — não é operação sobre uma parte escolhida, é a operação do
>     sistema inteiro.

```lean
theorem pruning_holds_for_every_element (E : A) (hE : E * E = E) :
    ∀ x : A, E * x + (x - E * x) = x ∧ E * (x - E * x) = 0
             ∧ E * (E * x) = E * x := …
```

**theorem** `TGLExt.record_does_not_determine_the_inscribed` (proof elided · prova elidida)

> ★★ O REGISTRO NÃO DETERMINA O INSCRITO: para `E ≠ 1` idempotente
>     existem dois estados DISTINTOS com o MESMO registro. O registro
>     carrega estritamente menos que o ato que o produziu — e é essa perda
>     que o SEPARA da inscrição.

```lean
theorem record_does_not_determine_the_inscribed (E : A) (hE : E * E = E)
    (h1 : E ≠ 1) : ∃ x y : A, x ≠ y ∧ E * x = E * y := …
```

**theorem** `TGLExt.whole_splits_into_record_and_pruned` (proof elided · prova elidida)

> ★★ O TODO SE SEPARA EM REGISTRO E PODADO: `x = Ex + (x − Ex)`, o
>     podado é aniquilado, e o registro basta para a releitura.

```lean
theorem whole_splits_into_record_and_pruned (E : A) (hE : E * E = E) (x : A) :
    x = E * x + (x - E * x) ∧ E * (x - E * x) = 0 ∧ E * (E * x) = E * x := …
```

**theorem** `TGLExt.record_survives_the_event_that_inscribed_it` (proof elided · prova elidida)

> ★★ O REGISTRO SOBREVIVE AO EVENTO QUE O INSCREVEU: a MESMA operação
>     que aniquila o excesso (e o excesso era não-nulo — algo morreu de
>     fato) deixa o registro INTACTO.

```lean
theorem record_survives_the_event_that_inscribed_it (E : A) (hE : E * E = E)
    (x : A) (hx : E * x ≠ x) :
    (x - E * x ≠ 0 ∧ E * (x - E * x) = 0) ∧ E * (E * x) = E * x := …
```

**theorem** `TGLExt.recognizable_iff_is_a_record` (proof elided · prova elidida)

> ★★ OS RECONHECÍVEIS SÃO EXATAMENTE OS REGISTROS: `Ey = y` se e só se
>     `y` é registro de alguém. Separar o registro é, literalmente, a
>     CONDIÇÃO do reconhecimento — e o iff a mede nas duas direções.

```lean
theorem recognizable_iff_is_a_record (E : A) (hE : E * E = E) (y : A) :
    E * y = y ↔ ∃ x, y = E * x := …
```

**theorem** `TGLExt.first_passage_inverts_the_parity` (proof elided · prova elidida)

> ★★ A PRIMEIRA PASSAGEM INVERTE A PARIDADE: para uma involução `C`
>     (`C*C = 1`), a diferença `x − Cx` é ANTI-invariante — `C` age nela
>     como `−1`. Por isso a passagem não pode "quase não mudar": ou a face
>     ímpar é nula (e nada se move), ou ela é invertida INTEIRA.

```lean
theorem first_passage_inverts_the_parity (C : A) (hC : C * C = 1) (x : A) :
    C * (x - C * x) = -(x - C * x) := …
```

**theorem** `TGLExt.even_face_is_fixed` (proof elided · prova elidida)

> ★ E a face PAR não se move: é a permanência sob o espelho.

```lean
theorem even_face_is_fixed (C : A) (hC : C * C = 1) (x : A) :
    C * (x + C * x) = x + C * x := …
```

**theorem** `TGLExt.the_two_parts_sum_to_twice` (proof elided · prova elidida)

> ★ As duas parcelas somam o dobro do todo — para `C` QUALQUER. (Elas
>     são as faces PAR e ÍMPAR exatamente quando `C² = 1`, o que é provado
>     pelos dois teoremas acima; este aqui é só a exaustividade da soma, e
>     o nome não promete mais que isso.)

```lean
theorem the_two_parts_sum_to_twice (C : A) (x : A) :
    (x + C * x) + (x - C * x) = 2 * x := …
```

**theorem** `TGLExt.conjugation_reverses_the_generator` (proof elided · prova elidida)

> ★★ A CONJUGAÇÃO REVERTE O GERADOR: de `C K C = −K` com `C² = 1`
>     segue a ANTICOMUTAÇÃO `C K = −(K C)` — sob `C` o fluxo gerado por
>     `K` roda para trás. [Face algébrica de `J K J = −K`, a paridade
>     inversa da casa; a forma padrão concreta está medida no `146_`.]

```lean
theorem conjugation_reverses_the_generator (C K : A) (hC : C * C = 1)
    (h : C * K * C = -K) : C * K = -(K * C) := …
```

**def** `TGLExt.ambientDim`

> A escada da casa: contagem de dimensão do ambiente, `4ⁿ − 1`
>     (15 → 63 → 255). **Não é o índice de Jones**; é dimensão.

```lean
def ambientDim (n : ℕ) : ℕ := 4 ^ n - 1
```

**theorem** `TGLExt.ambientDim_strictMono` (proof elided · prova elidida)

> A escada é estritamente crescente.

```lean
theorem ambientDim_strictMono : StrictMono ambientDim := …
```

**theorem** `TGLExt.ambientDim_unbounded` (proof elided · prova elidida)

> E não tem cota superior.

```lean
theorem ambientDim_unbounded (N : ℕ) : ∃ n, N < ambientDim n := …
```

**theorem** `TGLExt.name_weight_is_one` (proof elided · prova elidida)

> O peso do Nome é 1 — e não há argumento nenhum de que dependa: a
>     constante não tem parâmetro.

```lean
theorem name_weight_is_one : nameWeight = 1 := …
```

**theorem** `TGLExt.ratio_becomes_arbitrarily_small` (proof elided · prova elidida)

> A razão Nome/ambiente fica menor que qualquer `ε > 0`.
>     [Leitura "não há escala absoluta, só a razão": [CONJECTURE].]

```lean
theorem ratio_becomes_arbitrarily_small (ε : ℝ) (hε : 0 < ε) :
    ∃ n : ℕ, nameWeight / (ambientDim n : ℝ) < ε := …
```

**theorem** `TGLExt.upward_route_never_exhausted` (proof elided · prova elidida)

> Há sempre degrau maior, E a identificação proibida é falsa: a rota
>     para cima nunca se esgota e a rota para baixo está refutada.

```lean
theorem upward_route_never_exhausted (n : ℕ) :
    (∃ m, ambientDim n < ambientDim m) ∧ nameWeight ≠ zeroAbsWeight := …
```

**theorem** `TGLExt.reals_are_dense` (proof elided · prova elidida)

> Do lado do contínuo: entre dois reais há sempre outro.

```lean
theorem reals_are_dense (x y : ℝ) (h : x < y) : ∃ z, x < z ∧ z < y := …
```

**theorem** `TGLExt.positive_dimension_is_at_least_one` (proof elided · prova elidida)

> ★ O PISO É A DISCRETUDE DO PESO: se a dimensão de um subespaço é
>     positiva, ela é ao menos 1 — não há fração de dimensão. [HONESTIDADE
>     (painel de fecho): isto é a discretude de ℕ transportada para
>     `finrank`, e não um fato profundo; e em dimensão INFINITA `finrank`
>     devolve 0, de modo que o enunciado nada diz ali. É o piso da face
>     FINITA, e o nome não promete mais.]

```lean
theorem positive_dimension_is_at_least_one
    {V : Type*} [AddCommGroup V] [Module ℝ V] (S : Submodule ℝ V)
    (h : 0 < Module.finrank ℝ S) : (1 : ℝ) ≤ (Module.finrank ℝ S : ℝ) := …
```

### `TGLExt.TheFactorObject` · before v212 · antes de v212 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheFactorObject.lean)

> # A PEDRA 86 — TheFactorObject: M_TGL = (π(torre))'' — O FATOR COMO OBJETO
>   [TGLExt — v131, Bloco A do PLANO_ULTIMA_FLAG, pedra 4 de 5]
>
> O resíduo nomeado do v130 era UM: "falta SÓ o limite fraco-* — o
> completamento topológico". Esta pedra o realiza LITERALMENTE:
>
> * `towerImage` — o conjunto π(torre) ⊆ B(H_φ); ★ `towerImage_star_closed`
>   — fechado sob estrela (π é estrelada, pedra 85);
> * ★★★ `theFactorObject : VonNeumannAlgebra (TowerHilbert P)` — **M_TGL :=
>   (π(torre))'' cunhado como TERMO da estrutura `VonNeumannAlgebra` da
>   mathlib** (o duplo comutante; o colapso do triplo comutante é álgebra
>   pura) — o objeto de von Neumann da torre EXISTE em kernel;
> * ★★ `towerPi_mem_factor` — π(torre) ⊆ M_TGL: a torre vive DENTRO do
>   seu fecho;
> * ★★★ `factor_omega_cyclic` — Ω é CÍCLICO para M_TGL: a órbita do objeto
>   sobre o vetor do Nome é densa em H_φ;
> * ★★★ `omegaState_pi` — A IDENTIDADE GNS: ω(π(x)) = φ(x) — o estado
>   coerente da torre inteira VIVE no objeto (ω = ⟨Ω, · Ω⟩).
>
> HONESTIDADE (a régua): M_TGL é objeto de von Neumann LEGÍTIMO (duplo
> comutante de um conjunto estrelado). "Fator" e "III₁" seguem sendo
> ASSINATURA (pedra 87), não teorema de tipo — o gate NÃO se move por esta
> pedra. β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.towerImage`

> π(torre): a imagem da torre inteira em B(H_φ).

```lean
def towerImage (P : SiteProfile) :
    Set (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  {T | ∃ (N : ℕ) (x : Matrix (chainIdx N) (chainIdx N) ℂ), T = towerPi P x}
```

**theorem** `TGLExt.towerPi_mem_towerImage` (proof elided · prova elidida)

```lean
theorem towerPi_mem_towerImage {N : ℕ}
    (x : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerPi P x ∈ towerImage P := …
```

**theorem** `TGLExt.towerImage_star_closed` (proof elided · prova elidida)

> [KERNEL] ★ π(torre) é fechado sob ESTRELA: star (π x) = π (x†).

```lean
theorem towerImage_star_closed {T : TowerHilbert P →L[ℂ] TowerHilbert P}
    (hT : T ∈ towerImage P) : star T ∈ towerImage P := …
```

**def** `TGLExt.theFactorObject`

> ★★★ M_TGL: o duplo comutante de π(torre), cunhado como TERMO da
>     estrutura `VonNeumannAlgebra` da mathlib — O FATOR COMO OBJETO
>     (o resíduo nomeado do v130, realizado; o colapso do triplo comutante
>     é álgebra pura de centralizadores).

```lean
def theFactorObject (P : SiteProfile) : VonNeumannAlgebra (TowerHilbert P) where
  toStarSubalgebra := StarSubalgebra.centralizer ℂ
    ((StarSubalgebra.centralizer ℂ (towerImage P) :
      StarSubalgebra ℂ (TowerHilbert P →L[ℂ] TowerHilbert P)) :
        Set (TowerHilbert P →L[ℂ] TowerHilbert P))
  centralizer_centralizer' := by simp
```

**theorem** `TGLExt.towerPi_mem_factor` (proof elided · prova elidida)

> [KERNEL] ★★ A TORRE VIVE NO SEU FECHO: π(torre) ⊆ M_TGL.

```lean
theorem towerPi_mem_factor {N : ℕ}
    (x : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerPi P x ∈ theFactorObject P := …
```

**theorem** `TGLExt.factor_omega_cyclic` (proof elided · prova elidida)

> [KERNEL] ★★★ Ω É CÍCLICO PARA M_TGL: a órbita do objeto sobre o
>     vetor do Nome é DENSA em H_φ.

```lean
theorem factor_omega_cyclic :
    Dense ((fun T : TowerHilbert P →L[ℂ] TowerHilbert P => T (hOmega P)) ''
      (theFactorObject P : Set (TowerHilbert P →L[ℂ] TowerHilbert P))) := …
```

**def** `TGLExt.omegaState`

> o estado vetorial de Ω sobre B(H_φ).

```lean
def omegaState (P : SiteProfile)
    (T : TowerHilbert P →L[ℂ] TowerHilbert P) : ℂ :=
  inner ℂ (hOmega P) (T (hOmega P))
```

**theorem** `TGLExt.omegaState_pi` (proof elided · prova elidida)

> [KERNEL] ★★★ A IDENTIDADE GNS: ω(π(x)) = φ(x) — o estado coerente da
>     torre inteira VIVE no objeto completado.

```lean
theorem omegaState_pi {N : ℕ} (x : Matrix (chainIdx N) (chainIdx N) ℂ) :
    omegaState P (towerPi P x) = tState P N x := …
```

**theorem** `TGLExt.the_factor_as_object` (proof elided · prova elidida)

> [KERNEL] ★★★ A SÍNTESE DA PEDRA 86: o objeto existe (VonNeumannAlgebra),
>     a torre vive nele, Ω é cíclico para ele, e o estado coerente é o estado
>     vetorial de Ω — "o fator como objeto", o resíduo do v130 realizado.

```lean
theorem the_factor_as_object :
    (∀ (N : ℕ) (x : Matrix (chainIdx N) (chainIdx N) ℂ),
      towerPi P x ∈ theFactorObject P)
    ∧ Dense ((fun T : TowerHilbert P →L[ℂ] TowerHilbert P => T (hOmega P)) ''
        (theFactorObject P : Set (TowerHilbert P →L[ℂ] TowerHilbert P)))
    ∧ (∀ (N : ℕ) (x : Matrix (chainIdx N) (chainIdx N) ℂ),
        omegaState P (towerPi P x) = tState P N x) := …
```

