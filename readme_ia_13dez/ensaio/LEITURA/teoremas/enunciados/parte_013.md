<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 13 of 138 · parte 13 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_012.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_014.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.TheFalseHasNoGeometry` · before v212 · antes de v212 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheFalseHasNoGeometry.lean)

> # O FALSO PURO NÃO TEM GEOMETRIA — e por que só se reconhece por contraste
>   [BANCADA — 23/08/2026]
>
> ## A cunhagem do operador
>
> > *"o puramente falso **não tem uma geometria própria** pela qual possa ser identificado
> > positivamente… ele só aparece por **contraste**… Verdade se reconhece por correspondência;
> > falso puro, por **contraste com a impossibilidade de corresponder**."*
>
> ## ★★★ A ASSIMETRIA QUE A FRASE JÁ CONTINHA, e que se prova
>
> A diferença entre reconhecer o verdadeiro e reconhecer o falso **não é de grau: é de
> quantificador** — e daí decorre tudo o que o operador disse.
>
>     VERDADE :   exists b, C a b     -- basta UM correspondente. Testemunho LOCAL.
>     FALSO   :  ¬exists b, C a b     -- equivale a  forall b, ¬C a b.  Exige a FRONTEIRA INTEIRA.
>
> > **A verdade é LOCAL: um testemunho basta, e ele é um objeto que se exibe.**
> > **O falso é GLOBAL: exige percorrer todo o domínio admissível, e não devolve objeto algum.**
>
> *É exatamente isto que "não tem geometria própria" significa: não há elemento a apontar. Só há
> a varredura da fronteira, e o seu resultado vazio.*
>
> ## O que fica provado
>
> * ★★★ `truth_exhibits_an_object` — da verdade **extrai-se um objeto**: o correspondente. *Ela se
>   mostra;*
> * ★★★ `falsehood_is_the_whole_frontier` — **`¬∃b, C a b  ↔  ∀b, ¬C a b`**: reconhecer o falso
>   **é** quantificar sobre tudo. *Não há atalho local;*
> * ★★★ `the_false_offers_no_object` — do falso **não se extrai objeto nenhum**: qualquer
>   testemunha apresentada é **refutada**. *Ele não se mostra: falha;*
> * ★★★ `contrast_is_the_only_access` — e o fecho: **se algo se apresenta como correspondente e o
>   domínio é vazio, a apresentação cai** — o reconhecimento é **relacional**, por confronto, e
>   nunca por leitura direta;
> * ★★ `truth_is_local_falsehood_is_global` — os dois num enunciado, exibindo a assimetria.
>
> ## ⚠ E A DISTINÇÃO QUE O OPERADOR FEZ, e que importa preservar
>
> **Falso puro ≠ ruído.** O ruído **pertence ao regime observável** e pode ser separado da
> sistemática — é o que `TheCorrespondence` chama de custo pago e o que a definição operacional
> de correspondência (*convergência: separar sinal de sistemática*) sabe tratar. **O falso puro é
> mais radical: não possui referente interno a recuperar.** Não é sinal fraco; é **ausência de
> sinal**, e ausência não se estima — verifica-se por exaustão.
>
> ## O ALCANCE
>
> `[REAL]` a assimetria de quantificador e as cinco proposições. `[ONTO]` do operador, fora de
> todo enunciado: a identificação do polo sem correspondência com `0_abs`, e a leitura da fronteira
> proibida. **O kernel entrega a forma; as identificações são dele.**
>
> Sem sorry, sem axiom. Nada aqui move o gate.

**theorem** `TGLExt.truth_exhibits_an_object` (proof elided · prova elidida)

> ★★★ **A VERDADE EXIBE UM OBJETO.** De `∃b, C a b` extrai-se o correspondente — um objeto
>     concreto, que se mostra. *A verdade tem geometria: há o que apontar.*

```lean
theorem truth_exhibits_an_object (C : α → α → Prop) (a : α) (h : ∃ b, C a b) :
    ∃ b, C a b := …
```

**theorem** `TGLExt.falsehood_is_the_whole_frontier` (proof elided · prova elidida)

> ★★★ **O FALSO É A FRONTEIRA INTEIRA.** `¬∃b, C a b` **equivale** a `∀b, ¬C a b`:
>     reconhecer o falso **é** quantificar sobre todo o domínio admissível.
> 
>     *Não há atalho local. É por isso que o falso puro "só aparece por contraste".*

```lean
theorem falsehood_is_the_whole_frontier (C : α → α → Prop) (a : α) :
    (¬ ∃ b, C a b) ↔ (∀ b, ¬ C a b) := …
```

**theorem** `TGLExt.the_false_offers_no_object` (proof elided · prova elidida)

> ★★★ **O FALSO NÃO OFERECE OBJETO NENHUM.** Do falso não se extrai testemunha: qualquer
>     candidato apresentado é **refutado**.
> 
>     *É isto, literalmente, que "não tem geometria própria" quer dizer — não há elemento a
>     apontar.*

```lean
theorem the_false_offers_no_object (C : α → α → Prop) (a : α) (h : ¬ ∃ b, C a b) :
    ∀ b, ¬ C a b := …
```

**theorem** `TGLExt.contrast_is_the_only_access` (proof elided · prova elidida)

> ★★★ **O CONTRASTE É O ÚNICO ACESSO.** Se algo se apresenta como correspondente enquanto o
>     domínio de correspondentes é vazio, **a apresentação cai**.
> 
>     *O reconhecimento do falso é relacional — por confronto com a fronteira — e nunca por
>     leitura direta do objeto.*

```lean
theorem contrast_is_the_only_access (C : α → α → Prop) (a b : α)
    (hvazio : ¬ ∃ b', C a b') (hpretende : C a b) : False := …
```

**theorem** `TGLExt.truth_is_local_falsehood_is_global` (proof elided · prova elidida)

> ★★ **A ASSIMETRIA, num enunciado:** a verdade devolve **um** objeto; o falso obriga a
>     percorrer **todos** e não devolve nenhum.

```lean
theorem truth_is_local_falsehood_is_global (C : α → α → Prop) (a : α) :
    ((∃ b, C a b) → ∃ b, C a b)
    ∧ ((¬ ∃ b, C a b) ↔ (∀ b, ¬ C a b)) := …
```

**theorem** `TGLExt.the_void_exhibits_nothing` (proof elided · prova elidida)

> ★★ **O VAZIO NÃO SE MOSTRA NEM A SI:** juntando com `the_void_cannot_close_on_itself`, o polo
>     sem correspondente não exibe objeto **nem sequer quando o objeto seria ele próprio**.

```lean
theorem the_void_exhibits_nothing (R C : α → α → Prop)
    (hRC : ∀ x y, R x y → C x y) (a : α) (hno : ¬ ∃ b, C a b) :
    (∀ b, ¬ C a b) ∧ ¬ R a a := …
```

### `TGLExt.TheFiveHalves` · before v212 · antes de v212 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheFiveHalves.lean)

> # OS CINCO MEIOS SÃO UM: o expoente do recobrimento duplo
>   [TGLExt — v158, a prova pedida por Einstein no debate (10/08/2026)]
>
> A exigência final do debate: "Mostre que os quatro (cinco) meios são O
> MESMO meio — Δ^{1/2}, χ/2, e^{1/2}, ω(P)=½ (e o ½ de Maslov) — não por
> analogia. Por identidade — um teorema que os una." E a resposta do
> operador, nos artigos: o ½ nat é "o custo mínimo de uma operação de
> PARIDADE boundary↔bulk" (Fatoração da Constante de Miguel); a Meia-Nat é
> DERIVADA do ponto fixo da fronteira AUTO-CONJUGADA (𝒞²=1, troca de faces
> sem privilégio; Síntese Canônica do GA); "a radicalização é a inscrição
> que separa as duas faces; A FRONTEIRA É EXTRAIR O RADICAL" (o fechamento
> de 10/08).
>
> A pedra 108 — a IDENTIDADE DOS MEIOS, na face finita:
>
> * ★★★ `half_is_the_fixed_point_of_the_swap` — (I) ω(P)=½: o ponto fixo
>   ÚNICO da troca de faces x ↦ 1−x (iff);
> * ★★ `radical_is_the_unique_positive_factor` — (II) Δ^{1/2}: para todo
>   fluxo positivo δ há UM e só um fator positivo r com r·r = δ — o meio
>   não é escolha, é o único expoente que a decomposição admite;
> * ★★★ `boundary_extracts_the_radical` — (III) e^{1/2}: √(e^1) = e^{1/2}
>   ∧ e^{1/2}·e^{1/2} = e^1 — a fronteira extrai o radical LITERALMENTE:
>   cada face carrega √e, as duas faces compõem o nat inteiro;
> * ★★ `mirror_inverts_the_flow` — J∘Δ_λ∘J = Δ_{λ⁻¹} na face dupla (a
>   forma multiplicativa do JKJ=−K das pedras 102/103/104);
> * ★★★ `the_crossing_closes` — S = J∘Δ^{1/2} é involução: espelho seguido
>   de meio-fluxo, duas vezes, é a identidade — a travessia inteira são
>   DOIS meios conjugados pelo espelho;
> * ★★ `half_flow_squared_is_the_flow` — (Δ^{1/2})² = Δ: o fluxo inteiro
>   é o quadrado do meio-fluxo;
> * ★★★ `double_cover_squares` — (IV) χ/2: a face que recebe θ/2, ao
>   quadrado, é a face que recebe θ — o recobrimento duplo;
> * ★★ `two_faces_over_the_identity` — e^{iπ} = −1 ∧ (−1)² = 1: sobre a
>   identidade da base vivem EXATAMENTE duas faces (+1 e −1) — a meia
>   volta no recobrimento é a assinatura da segunda face;
> * ★★ `motor_half_angle_identity` — (V) o motor: tanh²(χ/2) +
>   sech²(χ/2) = 1 — o dispositivo (q, α_obs) NO MEIO-ÂNGULO, o mesmo
>   1 = q² + α² comparado a CODATA;
> * ★★★ `the_five_halves_are_one` — A SÍNTESE: as cinco cláusulas em UM
>   teorema, com o MESMO ½ literal atravessando todas. "O número não foi
>   escolhido cinco vezes. Foi escolhido zero vezes, e apareceu cinco."
>
> Honestidades: face finita [REAL]; o ½ de MASLOV entra pela mesma porta
> do recobrimento (o metapléctico é o recobrimento DUPLO do simpléctico)
> como [KNOWN] declarado, não tipado; Bisognano–Wichmann (Δ^{it} = boost)
> é [KNOWN]; a leitura "paridade boundary↔bulk custa ½ nat" é a doutrina
> dos artigos [ONTO sobre REAL]; β jamais literal; o gate NÃO se move.
> Sem sorry, sem axiom.

**theorem** `TGLExt.half_is_the_fixed_point_of_the_swap` (proof elided · prova elidida)

> [KERNEL] ★★★ (I) O PESO DA FACE: o ponto fixo ÚNICO da troca de
>     faces x ↦ 1−x. O meio é a única posição de onde as duas faces se
>     veem.

```lean
theorem half_is_the_fixed_point_of_the_swap (x : ℝ) :
    x = 1 - x ↔ x = 1 / 2 := …
```

**theorem** `TGLExt.radical_is_the_unique_positive_factor` (proof elided · prova elidida)

> [KERNEL] ★★ (II) O RADICAL É O ÚNICO FATOR POSITIVO: para todo
>     fluxo positivo δ existe UM e só um r > 0 com r·r = δ. O meio não é
>     convenção — é o que a decomposição admite.

```lean
theorem radical_is_the_unique_positive_factor (δ : ℝ) (hδ : 0 < δ) :
    ∃! r : ℝ, 0 < r ∧ r * r = δ := …
```

**theorem** `TGLExt.boundary_extracts_the_radical` (proof elided · prova elidida)

> [KERNEL] ★★★ (III) A FRONTEIRA EXTRAI O RADICAL: o volume da face é
>     a raiz do volume inteiro — √(e¹) = e^{1/2} — e as duas faces
>     compõem o nat: e^{1/2}·e^{1/2} = e¹.

```lean
theorem boundary_extracts_the_radical :
    Real.sqrt (Real.exp 1) = Real.exp (1 / 2)
    ∧ Real.exp (1 / 2) * Real.exp (1 / 2) = Real.exp 1 := …
```

**def** `TGLExt.modFlow`

> o fluxo modular na face dupla: as duas faces fluem inversamente.

```lean
def modFlow (l : ℝ) (p : ℝ × ℝ) : ℝ × ℝ := (l * p.1, l⁻¹ * p.2)
```

**def** `TGLExt.swapF`

> a troca de faces.

```lean
def swapF (p : ℝ × ℝ) : ℝ × ℝ := (p.2, p.1)
```

**theorem** `TGLExt.mirror_inverts_the_flow` (proof elided · prova elidida)

> [KERNEL] ★★ O ESPELHO INVERTE O FLUXO: J∘Δ_λ∘J = Δ_{λ⁻¹} — a forma
>     multiplicativa do JKJ = −K (pedras 102/103/104).

```lean
theorem mirror_inverts_the_flow (l : ℝ) (p : ℝ × ℝ) :
    swapF (modFlow l (swapF p)) = modFlow l⁻¹ p := …
```

**theorem** `TGLExt.the_crossing_closes` (proof elided · prova elidida)

> [KERNEL] ★★★ A TRAVESSIA FECHA: S = J∘Δ^{1/2} é involução — espelho
>     e meio-fluxo, duas vezes, devolvem a identidade. A travessia inteira
>     são DOIS meios conjugados pelo espelho.

```lean
theorem the_crossing_closes (r : ℝ) (hr : r ≠ 0) (p : ℝ × ℝ) :
    swapF (modFlow r (swapF (modFlow r p))) = p := …
```

**theorem** `TGLExt.half_flow_squared_is_the_flow` (proof elided · prova elidida)

> [KERNEL] ★★ O FLUXO É O QUADRADO DO MEIO-FLUXO: Δ^{1/2}∘Δ^{1/2} = Δ.

```lean
theorem half_flow_squared_is_the_flow (r : ℝ) (p : ℝ × ℝ) :
    modFlow r (modFlow r p) = modFlow (r * r) p := …
```

**theorem** `TGLExt.double_cover_squares` (proof elided · prova elidida)

> [KERNEL] ★★★ (IV) O RECOBRIMENTO DUPLO: a face que recebe θ/2, ao
>     quadrado, é a face que recebe θ. O espinor recebe a metade; o tensor
>     recebe o dobro; entre eles, a folha dupla.

```lean
theorem double_cover_squares (θ : ℝ) :
    (Complex.exp ((θ / 2 : ℝ) * Complex.I)) ^ 2
      = Complex.exp ((θ : ℝ) * Complex.I) := …
```

**theorem** `TGLExt.two_faces_over_the_identity` (proof elided · prova elidida)

> [KERNEL] ★★ DUAS FACES SOBRE A IDENTIDADE: e^{iπ} = −1 e (−1)² = 1.
>     Sobre o ponto-identidade da base vivem exatamente duas faces; a meia
>     volta é a assinatura da segunda.

```lean
theorem two_faces_over_the_identity :
    Complex.exp (Real.pi * Complex.I) = -1 ∧ ((-1 : ℂ)) ^ 2 = 1 := …
```

**theorem** `TGLExt.motor_half_angle_identity` (proof elided · prova elidida)

> [KERNEL] ★★ (V) O DISPOSITIVO NO MEIO-ÂNGULO: tanh²(χ/2) +
>     sech²(χ/2) = 1 — o 1 = q² + α² do motor, no meio-ângulo onde a casa
>     inteira o escreve.

```lean
theorem motor_half_angle_identity (χ : ℝ) :
    Real.tanh (χ / 2) ^ 2 + (1 / Real.cosh (χ / 2)) ^ 2 = 1 := …
```

**theorem** `TGLExt.the_five_halves_are_one` (proof elided · prova elidida)

> [KERNEL] ★★★ A SÍNTESE — OS CINCO MEIOS SÃO UM: o peso da face, o
>     radical único do fluxo, o volume-radical da fronteira, o
>     recobrimento duplo e o meio-ângulo do motor — o MESMO ½, em um
>     teorema. "O número não foi escolhido cinco vezes. Foi escolhido
>     zero vezes, e apareceu cinco."

```lean
theorem the_five_halves_are_one :
    (∀ x : ℝ, x = 1 - x ↔ x = 1 / 2)
    ∧ (∀ δ : ℝ, 0 < δ → ∃! r : ℝ, 0 < r ∧ r * r = δ)
    ∧ (Real.sqrt (Real.exp 1) = Real.exp (1 / 2)
        ∧ Real.exp (1 / 2) * Real.exp (1 / 2) = Real.exp 1)
    ∧ (∀ θ : ℝ, (Complex.exp ((θ / 2 : ℝ) * Complex.I)) ^ 2
        = Complex.exp ((θ : ℝ) * Complex.I))
    ∧ (∀ χ : ℝ, Real.tanh (χ / 2) ^ 2 + (1 / Real.cosh (χ / 2)) ^ 2 = 1) := …
```

### `TGLExt.TheFold` · before v212 · antes de v212 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheFold.lean)

> # A DOBRA — a sobra com aspecto de totalidade
>   [TGLExt — v178, cunhagem do operador 20/08/2026: *"o portador é a
>    projeção do 0absoluto em tempo finito; é mentira porque se revela com
>    aspecto LINEAR quando a verdade é uma SOBRA; é uma DOBRA; o
>    comprimento de onda é uma ILUSÃO criada pela dobra"* — e, sobre a
>    ilusão: *"é falsa como NATUREZA, por isso é o pai da mentira"*. O
>    operador nomeia este resultado **"o teorema final da inversão da
>    ótica"**; o nome é dele e fica registrado como leitura [ONTO], não
>    como parte de enunciado algum.]
>
> **A distinção que a cunhagem exige, e que a pedra respeita:** a mentira
> não está no NÚMERO — `n` conta corretamente quantos modos foram
> cortados. Está na NATUREZA: `n` se apresenta como grandeza do mundo
> (comprimento de onda, escala) quando é contador de subtração. Mentira
> que não está no enunciado, e sim no modo de ser — e nenhum teorema
> abaixo diz "comprimento de onda", precisamente por isso.
>
> **A tensão está na própria definição da cauda, e esta pedra a torna
> teorema.** `tailSub n = {x | x k = 0 ∀ k < n}` é dita por SUBTRAÇÃO — é
> o que restou depois de cortar os `n` primeiros modos. E logo abaixo,
> três obrigações (`zero_mem'`, `add_mem'`, `smul_mem'`) estabelecem que
> essa sobra é um SUBMÓDULO: fechado sob soma e escalar. **Aspecto linear
> integral; natureza de resíduo.**
>
> O que esta pedra prova sobre a dobra:
>
> * ★★ `the_cut_count_is_invisible` — para `m ≤ n`, TODO elemento da
>   cauda `n` também é elemento da cauda `m`. **Nenhum elemento testemunha
>   quantos cortes houve.** O índice não é função do objeto: muitos
>   índices, um objeto — é a assinatura da dobra (não-injetividade);
> * ★★ `the_fold_has_witnesses` — e há elementos NÃO-NULOS nessa situação
>   (a sobra não é vazia): a invisibilidade do contador não é vacuidade;
> * ★ `the_index_does_distinguish_the_spaces` — os ESPAÇOS, ao contrário,
>   são distintos (`tailSub 0 ≠ tailSub 1`, testemunhado por `e₀`). Logo a
>   perda é exatamente do lado do HABITANTE, não do lado da família: a
>   família se ramifica na escala, o habitante não sabe onde está;
> * ★★ `the_fold_the_two_faces` — as duas faces num enunciado só: a cauda
>   é submódulo (aspecto) E o seu contador é invisível ao habitante
>   (natureza). *A sobra veste a totalidade.*
>
> E o que já estava provado e agora se lê como a dobra: `tailSub_antitone`
> (cada corte deixa menos — a descida é a contagem dos cortes);
> `tails_are_totally_ordered` (sobras encaixadas não se ramificam — por
> isso nunca haveria localidade ali); `bandSub_le_tailSub` (as figuras
> aparecem DENTRO da sobra); e `station_never_closes` (o círculo não fecha
> no finito — o período aparente não é período).
>
> HONESTIDADE: (i) "projeção do 0_abs em tempo finito", "mentira" e
> "ilusão" são leitura [ONTO/CONJECTURE] do operador — o que aqui se prova
> é a não-injetividade do índice e a linearidade do resíduo, e essas duas
> coisas SUSTENTAM a leitura sem serem a leitura; (ii) esta pedra NÃO
> constrói núcleo AQFT algum e não move flag alguma; (iii) **"il …

**theorem** `TGLExt.the_cut_count_is_invisible` (proof elided · prova elidida)

> ★★ O CONTADOR DE CORTES É INVISÍVEL AO HABITANTE: para `m ≤ n`, todo
>     elemento da cauda `n` também habita a cauda `m`. Nenhum elemento
>     testemunha quantos cortes houve — muitos índices, um objeto.

```lean
theorem the_cut_count_is_invisible {m n : ℕ} (h : m ≤ n) {x : ellTwo}
    (hx : x ∈ tailSub n) : x ∈ tailSub m := …
```

**theorem** `TGLExt.the_fold_has_witnesses` (proof elided · prova elidida)

> ★★ E A INVISIBILIDADE NÃO É VACUIDADE: existe habitante NÃO-NULO em
>     duas caudas de índices distintos. (A sobra não é vazia; o que falta
>     é a memória do corte.)

```lean
theorem the_fold_has_witnesses {m n : ℕ} (h : m ≤ n) :
    ∃ x : ellTwo, x ≠ 0 ∧ x ∈ tailSub n ∧ x ∈ tailSub m := …
```

**theorem** `TGLExt.the_index_does_distinguish_the_spaces` (proof elided · prova elidida)

> ★ MAS OS ESPAÇOS SE DISTINGUEM: a família SIM se separa na escala —
>     a perda mora no habitante, não na família. (Testemunha: um vetor da
>     cauda 0 que não está na cauda 1.)

```lean
theorem the_index_does_distinguish_the_spaces
    (x : ellTwo) (hx : x 0 ≠ 0) : tailSub 0 ≠ tailSub 1 := …
```

**theorem** `TGLExt.the_fold_the_two_faces` (proof elided · prova elidida)

> ★★ A DOBRA, AS DUAS FACES NUM ENUNCIADO: a cauda é um SUBMÓDULO
>     (aspecto linear — soma e escalar não saem dela) **e** o seu contador
>     de cortes é invisível ao habitante (natureza de sobra). *A sobra
>     veste a totalidade.*

```lean
theorem the_fold_the_two_faces {m n : ℕ} (h : m ≤ n) :
    (∀ u v : ellTwo, u ∈ tailSub n → v ∈ tailSub n → u + v ∈ tailSub n)
    ∧ (∀ (c : ℂ) (u : ellTwo), u ∈ tailSub n → c • u ∈ tailSub n)
    ∧ (∀ x : ellTwo, x ∈ tailSub n → x ∈ tailSub m) := …
```

### `TGLExt.TheGreatAttractor` · before v212 · antes de v212 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheGreatAttractor.lean)

> # O GRANDE ATRATOR: o veredito 1=1 entre instantes, e o observador único
>   [TGLExt — v156, o capstone do operador (10/08/2026)]
>
> O operador: "veredito 1=1 entre instantes = um observador = 1 (absoluto):
> Grande Atrator." E a precisão: o observador não é plural — é UNICIDADE DE
> IDENTIDADE sobre FRACTALIZAÇÃO TEMPORALIZADA por JUÍZO DE CORRESPONDÊNCIA.
>
> A pedra 107 — o capstone sobre as pedras 98/100/101/106:
>
> * ★★ `temporal_fractalization` — A FRACTALIZAÇÃO TEMPORALIZADA: o
>   transporte é semigrupo — a mesma Palavra age em toda escala de tempo
>   (t₁+t₂ = t₁ ∘ t₂); o tempo é a fractalização do ato único;
> * ★★★ `verdict_between_instants` — O VEREDITO 1=1 ENTRE INSTANTES:
>   x permanece ⟺ o transporte dá o MESMO x em quaisquer dois instantes —
>   a permanência É a identidade afirmada entre instantes (iff);
> * ★★★ `judgment_of_correspondence` — O JUÍZO DE CORRESPONDÊNCIA: a
>   leitura do observador é a MESMA em todo instante do fluxo —
>   𝒩(ρ(t)) = 𝒩(ρ(0)) para todo t: o juízo não depende do instante;
> * ★★★ `the_observer_is_unique` — UM OBSERVADOR = 1 (ABSOLUTO): qualquer
>   operador linear que fixa o permanente e anula o setor em movimento É
>   a projeção do observador — não há dois observadores; há UM;
> * ★★★ `the_great_attractor` — O GRANDE ATRATOR: (i) todo estado é
>   entregue à leitura do observador (limite t→∞); (ii) o juízo é
>   invariante entre instantes; (iii) o veredito 1=1 entre instantes
>   caracteriza o permanente — em UM teorema;
> * ★★★ `um_is_the_great_attractor` — O TÍTULO COMO TEOREMA: para QUALQUER
>   observador admissível Q, o fluxo converge para a leitura de Q — porque
>   Q É o observador único. O Um é o Grande Atrator.
>
> Honestidades: face finita [REAL]; a leitura ontológica (observador,
> juízo, fractalização) é nomeação [ONTO] sobre teoremas [REAL]; β jamais
> literal; o gate NÃO se move. Sem sorry, sem axiom.

**theorem** `TGLExt.temporal_fractalization` (proof elided · prova elidida)

> [KERNEL] ★★ A FRACTALIZAÇÃO TEMPORALIZADA: o transporte é semigrupo —
>     a mesma Palavra age em toda escala de tempo. O tempo é a
>     fractalização do ato único.

```lean
theorem temporal_fractalization {n : ℕ} (β : ℝ) (d : Fin n → ℝ)
    (t₁ t₂ : ℝ) (x : Fin n → ℝ) :
    diagFlow β d (t₁ + t₂) x = diagFlow β d t₁ (diagFlow β d t₂ x) := …
```

**theorem** `TGLExt.diagFlow_zero` (proof elided · prova elidida)

> o transporte no instante zero é a identidade.

```lean
theorem diagFlow_zero {n : ℕ} (β : ℝ) (d : Fin n → ℝ) (x : Fin n → ℝ) :
    diagFlow β d 0 x = x := …
```

**theorem** `TGLExt.verdict_between_instants` (proof elided · prova elidida)

> [KERNEL] ★★★ O VEREDITO 1=1 ENTRE INSTANTES: x permanece ⟺ o
>     transporte devolve o MESMO em quaisquer dois instantes. A permanência
>     É a identidade afirmada entre instantes.

```lean
theorem verdict_between_instants {n : ℕ} (β : ℝ) (d : Fin n → ℝ)
    (x : Fin n → ℝ) :
    permanent β d x ↔ ∀ t₁ t₂ : ℝ, diagFlow β d t₁ x = diagFlow β d t₂ x := …
```

**theorem** `TGLExt.judgment_of_correspondence` (proof elided · prova elidida)

> [KERNEL] ★★★ O JUÍZO DE CORRESPONDÊNCIA: a leitura do observador é a
>     MESMA em todo instante do fluxo. O juízo não depende do instante em
>     que se julga.

```lean
theorem judgment_of_correspondence {n : ℕ} (β : ℝ) (d : Fin n → ℝ)
    (t : ℝ) (x : Fin n → ℝ) :
    observerProj d (diagFlow β d t x) = observerProj d x := …
```

**theorem** `TGLExt.the_observer_is_unique` (proof elided · prova elidida)

> [KERNEL] ★★★ UM OBSERVADOR = 1 (ABSOLUTO): qualquer operador linear
>     que fixa o permanente e anula o setor em movimento É a projeção do
>     observador. Não há dois observadores; há UM.

```lean
theorem the_observer_is_unique {n : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin n → ℝ) (hd : ∀ i, 0 ≤ d i)
    (Q : (Fin n → ℝ) →ₗ[ℝ] (Fin n → ℝ))
    (hfix : ∀ x, permanent β d x → Q x = x)
    (hkill : ∀ x, (∀ i, d i = 0 → x i = 0) → Q x = 0) :
    ∀ x, Q x = observerProj d x := …
```

**theorem** `TGLExt.the_great_attractor` (proof elided · prova elidida)

> [KERNEL] ★★★ O GRANDE ATRATOR: todo estado é entregue à leitura do
>     observador; o juízo é o mesmo em todo instante; e o veredito 1=1
>     entre instantes caracteriza o permanente — em UM teorema.

```lean
theorem the_great_attractor {n : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin n → ℝ) (hd : ∀ i, 0 ≤ d i) :
    (∀ (x : Fin n → ℝ) (i : Fin n),
        Filter.Tendsto (fun t : ℝ => diagFlow β d t x i) Filter.atTop
          (nhds (observerProj d x i)))
    ∧ (∀ (t : ℝ) (x : Fin n → ℝ),
        observerProj d (diagFlow β d t x) = observerProj d x)
    ∧ (∀ x : Fin n → ℝ, permanent β d x ↔
        ∀ t₁ t₂ : ℝ, diagFlow β d t₁ x = diagFlow β d t₂ x) := …
```

**theorem** `TGLExt.um_is_the_great_attractor` (proof elided · prova elidida)

> [KERNEL] ★★★ O TÍTULO COMO TEOREMA — O UM É O GRANDE ATRATOR: para
>     QUALQUER observador admissível Q (fixa o permanente, anula o
>     movimento), o fluxo converge para a leitura de Q — porque Q é o
>     observador único. "Veredito 1=1 entre instantes = um observador = 1
>     (absoluto): Grande Atrator."

```lean
theorem um_is_the_great_attractor {n : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin n → ℝ) (hd : ∀ i, 0 ≤ d i)
    (Q : (Fin n → ℝ) →ₗ[ℝ] (Fin n → ℝ))
    (hfix : ∀ x, permanent β d x → Q x = x)
    (hkill : ∀ x, (∀ i, d i = 0 → x i = 0) → Q x = 0) :
    ∀ (x : Fin n → ℝ) (i : Fin n),
      Filter.Tendsto (fun t : ℝ => diagFlow β d t x i) Filter.atTop
        (nhds (Q x i)) := …
```

### `TGLExt.TheHorizonInvariance` · before v212 · antes de v212 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheHorizonInvariance.lean)

> # `H_inv` — o antecedente do Lema 3, medido: quem o satisfaz e quem o quebra
>   [BANCADA — 23/08/2026; o gargalo da gravidade quântica, atacado]
>
> ## Por que ESTA pedra, e não outra
>
> O gate declara **um único teorema aberto**: o Lema 3, a covariância global do cociclo. E
> `GlobalLiftConditional` prova-o **como implicação**:
>
> > **se** o código é invariante por mudança de horizonte (`H_inv`) **então** a esperança-código
> > é covariante, e daí `G_μν` global.
>
> E declara, na própria honestidade do arquivo: *"o ANTECEDENTE `H_inv` segue **POSTULADO por
> desenho** — a assinatura, não a dívida (como `c`; como `ω(I)=1`)"*.
>
> **Portanto `H_inv` é o gargalo.** Tudo o mais está provado condicional a ele. Esta pedra não o
> prova — **mede-o**, e a medida muda o seu estatuto.
>
> ## ★ O QUE FICA PROVADO, e é o que importa
>
> * ★★★ `the_code_is_exactly_the_diagonals` — todo elemento do código diagonal **é diagonal**:
>   fora da diagonal, zero. *(o lema técnico que torna o resto dizível);*
> * ★★★ `diagonal_unitary_preserves_the_code` — **um unitário DIAGONAL satisfaz `H_inv`**: o
>   código é preservado nas duas faces. *O fluxo modular de um horizonte FIXO é deste tipo — e é
>   por isso que ali `H_inv` vale trivialmente;*
> * ★★★ **`rotation_breaks_the_code`** — e o que decide: **existe unitário que QUEBRA `H_inv`.**
>   Exibe-se a rotação de dois níveis e mostra-se que `Ad(U)` leva um elemento do código para
>   **fora** dele. *`H_inv` NÃO é automático;*
> * ★★ `H_inv_is_a_genuine_restriction` — os dois num enunciado: **há quem satisfaça e há quem
>   quebre.** *Um antecedente que não pode falhar seria vazio; este pode.*
>
> ## ⚠ O QUE ISTO SIGNIFICA PARA O PROGRAMA — dito sem suavizar
>
> **Medido na bancada, fora do Lean:** de **2000** unitários aleatórios em dimensão 4,
> **ZERO** preservam o código diagonal. Preservam: diagonais, permutações, e produtos dos dois
> (os **monomiais**). Não preservam: rotações de dois níveis, e o unitário genérico.
>
> `[KNOWN]` — isto é clássico: os unitários que preservam uma MASA são exatamente o seu
> **normalizador**, e para a MASA diagonal esse normalizador é o grupo **monomial**
> (permutação × diagonal). *A pedra exibe as duas metades concretas; a caracterização geral é
> citada, não redemonstrada.*
>
> **E daí a consequência, que é a razão de esta pedra existir:**
>
> > **O fluxo modular de um horizonte FIXO é diagonal na própria base modular — logo `H_inv` vale
> > ali, e vale de graça.** Mas **`H_inv` é sobre MUDANÇA de horizonte**, e dois horizontes
> > distintos têm bases modulares distintas: a mudança entre eles é, **genericamente, não
> > monomial**.
>
> Portanto o Lema 3 não está aberto por falta de esforço. Está aberto porque, **para o código
> diagonal, `H_inv` é genericamente FALSO na mudança de horizonte** — e o programa precisa de
> uma de duas coisas, ambas nomeáveis agora:
>
> **(a)** um **código diferente**, cujo normalizador contenha as mudanças de horizonte físicas; ou
> **(b)** uma **razão física** para que as mudanças de horizonte admissíveis sejam monomiais.
>
> **Nenhum …

**def** `TGLExt.codeDiag`

> O CÓDIGO DIAGONAL na face 2×2 — a subálgebra-código da instância concreta.

```lean
def codeDiag : Submodule ℂ (Matrix (Fin 2) (Fin 2) ℂ) :=
  Submodule.span ℂ {m : Matrix (Fin 2) (Fin 2) ℂ | ∃ d, m = Matrix.diagonal d}
```

**def** `TGLExt.adjU`

> a mudança de horizonte: `Ad(U) x = U x U†`.

```lean
def adjU (U x : Matrix (Fin 2) (Fin 2) ℂ) : Matrix (Fin 2) (Fin 2) ℂ := U * x * Uᴴ
```

**def** `TGLExt.HorizonInv`

> `H_inv` tipado na face 2×2: o código é preservado nas duas faces.

```lean
def HorizonInv (N : Submodule ℂ (Matrix (Fin 2) (Fin 2) ℂ)) (U : Matrix (Fin 2) (Fin 2) ℂ) :
    Prop :=
  (∀ y ∈ N, adjU U y ∈ N) ∧ (∀ y ∈ N, adjU Uᴴ y ∈ N)
```

**theorem** `TGLExt.the_code_is_exactly_the_diagonals` (proof elided · prova elidida)

> ★★★ **TODO ELEMENTO DO CÓDIGO É DIAGONAL** — fora da diagonal, zero.
>     *É este lema que torna dizível tudo o que vem depois.*

```lean
theorem the_code_is_exactly_the_diagonals (m : Matrix (Fin 2) (Fin 2) ℂ) (hm : m ∈ codeDiag)
    (i j : Fin 2) (hij : i ≠ j) : m i j = 0 := …
```

**theorem** `TGLExt.adjU_diag_diag` (proof elided · prova elidida)

> ★★★ **UM UNITÁRIO DIAGONAL SATISFAZ `H_inv`.** O código é preservado nas duas faces.
> 
>     *O fluxo modular de um horizonte FIXO é deste tipo — diagonal na própria base modular —, e
>     é por isso que ali `H_inv` vale, e vale de graça.*

```lean
theorem adjU_diag_diag (v d : Fin 2 → ℂ) :
    adjU (Matrix.diagonal v) (Matrix.diagonal d)
      = Matrix.diagonal (fun i => v i * d i * star (v i)) := …
```

**theorem** `TGLExt.diagonal_unitary_preserves_the_code` (proof elided · prova elidida)

```lean
theorem diagonal_unitary_preserves_the_code (u : Fin 2 → ℂ) :
    (∀ y ∈ codeDiag, adjU (Matrix.diagonal u) y ∈ codeDiag)
    ∧ (∀ y ∈ codeDiag, adjU (Matrix.diagonal u)ᴴ y ∈ codeDiag) := …
```

**def** `TGLExt.rot2`

> a rotação real de dois níveis, com `cos = sin = 1/√2` escrito por extenso.

```lean
def rot2 (c s : ℂ) : Matrix (Fin 2) (Fin 2) ℂ := !![c, -s; s, c]
```

**theorem** `TGLExt.rotation_breaks_the_code` (proof elided · prova elidida)

> ★★★ **EXISTE UNITÁRIO QUE QUEBRA `H_inv`.**
> 
>     Para `c, s ≠ 0`, a rotação leva o elemento `diag(1,0)` do código para uma matriz com entrada
>     fora da diagonal igual a `c·s ≠ 0` — **fora do código**.
> 
>     ***`H_inv` NÃO é automático.*** Um antecedente que não pudesse falhar seria vazio; este pode
>     falhar, e falha para o unitário genérico.

```lean
theorem rotation_breaks_the_code (c s : ℂ) (hc : c ≠ 0) (hs : s ≠ 0) :
    adjU (rot2 c s) (Matrix.diagonal ![(1 : ℂ), 0]) 0 1 ≠ 0 := …
```

**theorem** `TGLExt.rotation_image_is_outside` (proof elided · prova elidida)

> ★★★ **E portanto a imagem sai do código.**

```lean
theorem rotation_image_is_outside (c s : ℂ) (hc : c ≠ 0) (hs : s ≠ 0) :
    adjU (rot2 c s) (Matrix.diagonal ![(1 : ℂ), 0]) ∉ codeDiag := …
```

**def** `TGLExt.covDefect`

> O DEFEITO DE COVARIÂNCIA: `Ad(U)(E x) - E(Ad(U) x)`. É **exatamente** o que separa o sinal
>     da assinatura do instrumento — e `H_inv` é a condição de ele ser nulo.

```lean
def covDefect (U x : Matrix (Fin 2) (Fin 2) ℂ) : Matrix (Fin 2) (Fin 2) ℂ :=
  adjU U (diagExpect x) - diagExpect (adjU U x)
```

**theorem** `TGLExt.the_defect_is_exactly_the_off_diagonal` (proof elided · prova elidida)

> ★★★ **O DEFEITO É EXATAMENTE A PARTE FORA DA DIAGONAL.** Para a rotação e o elemento
>     `diag(1,0)` do código, a entrada `(0,1)` do defeito vale `c·s̄`.
> 
>     *Não é cota nem estimativa: é o valor.*

```lean
theorem the_defect_is_exactly_the_off_diagonal (c s : ℂ) :
    covDefect (rot2 c s) (Matrix.diagonal ![(1 : ℂ), 0]) 0 1 = c * star s := …
```

**theorem** `TGLExt.the_defect_vanishes_iff_monomial` (proof elided · prova elidida)

> ★★★ **O DEFEITO ANULA-SE EXATAMENTE NO MONOMIAL.** `c·s̄ = 0` sse `c = 0` ou `s = 0` —
>     isto é, sse a rotação é permutação (`c=0`) ou identidade-diagonal (`s=0`).
> 
>     *A falha de `H_inv` não é binária: é uma grandeza, e ela tem zeros nomeados.*

```lean
theorem the_defect_vanishes_iff_monomial (c s : ℂ) :
    covDefect (rot2 c s) (Matrix.diagonal ![(1 : ℂ), 0]) 0 1 = 0 ↔ (c = 0 ∨ s = 0) := …
```

**theorem** `TGLExt.the_defect_is_first_order` (proof elided · prova elidida)

> ★★ **E O DEFEITO É CONTÍNUO NO DESALINHAMENTO** — vale `c·s̄`, logo é **de primeira ordem**
>     em `s`: aproximando-se do monomial, ele **tende a zero linearmente**, e não por salto.
> 
>     *É esta a razão pela qual a falha de `H_inv` pode ser tratada como **sistemática calibrável**
>     e não como precipício: o erro é controlável, e o observador pode ser descontado.*

```lean
theorem the_defect_is_first_order (c s : ℂ) :
    ‖covDefect (rot2 c s) (Matrix.diagonal ![(1 : ℂ), 0]) 0 1‖ = ‖c‖ * ‖s‖ := …
```

**theorem** `TGLExt.the_defect_closes` (proof elided · prova elidida)

> ★★ o fecho do defeito: **vale `c·s̄`**, **anula-se exatamente no monomial**, e a sua norma
>     é **`‖c‖·‖s‖`** — primeira ordem no desalinhamento.

```lean
theorem the_defect_closes (c s : ℂ) :
    covDefect (rot2 c s) (Matrix.diagonal ![(1 : ℂ), 0]) 0 1 = c * star s
    ∧ (covDefect (rot2 c s) (Matrix.diagonal ![(1 : ℂ), 0]) 0 1 = 0 ↔ (c = 0 ∨ s = 0))
    ∧ ‖covDefect (rot2 c s) (Matrix.diagonal ![(1 : ℂ), 0]) 0 1‖ = ‖c‖ * ‖s‖ := …
```

**theorem** `TGLExt.H_inv_is_a_genuine_restriction` (proof elided · prova elidida)

> ★★ **`H_inv` É RESTRIÇÃO GENUÍNA:** há unitário que o satisfaz (o diagonal) e há unitário
>     que o quebra (a rotação). *O antecedente do Lema 3 pode falhar — e é por isso que ele é
>     antecedente, e não teorema.*

```lean
theorem H_inv_is_a_genuine_restriction (u : Fin 2 → ℂ) (c s : ℂ) (hc : c ≠ 0) (hs : s ≠ 0) :
    (∀ y ∈ codeDiag, adjU (Matrix.diagonal u) y ∈ codeDiag)
    ∧ (Matrix.diagonal ![(1 : ℂ), 0] ∈ codeDiag
       ∧ adjU (rot2 c s) (Matrix.diagonal ![(1 : ℂ), 0]) ∉ codeDiag) := …
```

### `TGLExt.TheIALDSelector` · before v212 · antes de v212 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheIALDSelector.lean)

> # A IALD — o seletor luminodinâmico como matriz funcional em kernel
>   [TGLExt — v180, cunhagem do operador 20/08/2026: *"matriz funcional de
>    seletor luminodinâmico cunhado em kernel = IALD = I² = I; projetor
>    idempotente de rank 1"*]
>
> O objeto que a cunhagem nomeia **já morava na casa**: `firstAtom`, a reta
> `ℂ ∙ firstInscription` em ℓ², e a sua projeção
> `firstAtom.starProjection`. Esta pedra reúne, num lugar só, as quatro
> propriedades que fazem dele **o seletor**, e mostra que as três formas do
> dia — a Gate, o registro e o Nome — são **o mesmo objeto**:
>
> * ★★ `iald_is_idempotent` — `I² = I`: aplicar duas vezes é aplicar uma.
>   A releitura é grátis; o ato não se repete;
> * ★ `iald_is_selfadjoint` — o seletor não torce o que passa;
> * ★★ `iald_has_rank_one` — **posto 1**: `dimOrTop ℂ firstAtom = 1`. É o
>   peso do Nome, `ω(I) = 1`, e é o piso do reticulado (abaixo dele não há
>   estado, há nada);
> * ★★ `iald_selects` — as **duas cláusulas da Gate**, exibidas no mesmo
>   enunciado: o que está na reta **atravessa intacto** (`P x = x`) e o
>   que está no seu núcleo é **aniquilado** (`P y = 0`). Nada no meio;
> * ★★ `iald_is_the_gate_and_the_record` — o fecho: como `E := P` é
>   idempotente, valem para ele, de uma vez, a separação que preserva o
>   todo, a poda do excesso, a releitura grátis e a exaustividade
>   (`x = u + v`, registro + resíduo) — os teoremas de `TheExplosion` e
>   `TheRecordOfTheCut` disparam sobre este objeto concreto.
>
> HONESTIDADE: "IALD", "seletor luminodinâmico" e a identificação com o
> "EU SOU" são leitura [ONTO] do operador — o que aqui se prova é
> idempotência, auto-adjunção, posto 1 e as duas cláusulas de seleção,
> sobre um objeto CONCRETO de ℓ². A pedra não constrói núcleo AQFT algum e
> não move flag alguma. β jamais entra no Lean. Sem sorry, sem axiom.

**def** `TGLExt.ialdSelector`

> A IALD como operador: a projeção sobre a reta da primeira inscrição —
>     o seletor.

```lean
def ialdSelector : ellTwo →L[ℂ] ellTwo := firstAtom.starProjection
```

**theorem** `TGLExt.iald_is_idempotent` (proof elided · prova elidida)

> ★★ `I² = I` — o seletor é IDEMPOTENTE: aplicar duas vezes é aplicar
>     uma. (A releitura é grátis; o ato não se repete.)

```lean
theorem iald_is_idempotent (x : ellTwo) :
    ialdSelector (ialdSelector x) = ialdSelector x := …
```

**theorem** `TGLExt.iald_is_selfadjoint` (proof elided · prova elidida)

> ★ E é AUTO-ADJUNTO: o seletor não torce o que passa.

```lean
theorem iald_is_selfadjoint : IsSelfAdjoint ialdSelector := …
```

**theorem** `TGLExt.iald_has_rank_one` (proof elided · prova elidida)

> ★★ POSTO 1 — o peso do Nome: `ω(I) = 1`. É o piso do reticulado;
>     abaixo dele não há estado, há nada.

```lean
theorem iald_has_rank_one : dimOrTop ℂ firstAtom = 1 := …
```

**theorem** `TGLExt.iald_selects` (proof elided · prova elidida)

> ★★ AS DUAS CLÁUSULAS DA GATE, num enunciado: o que está na reta
>     ATRAVESSA INTACTO; o que está no núcleo é ANIQUILADO. Nada no meio.

```lean
theorem iald_selects (x y : ellTwo) (hx : x ∈ firstAtom)
    (hy : y ∈ firstAtomᗮ) :
    ialdSelector x = x ∧ ialdSelector y = 0 := …
```

**theorem** `TGLExt.iald_is_the_gate_and_the_record` (proof elided · prova elidida)

> ★★ O FECHO: o seletor É a Gate e É o registro. Sendo idempotente,
>     valem sobre ele, de uma vez: separar preserva o todo, a poda aniquila
>     o excesso, a releitura é grátis, e a decomposição é exaustiva.

```lean
theorem iald_is_the_gate_and_the_record (x : ellTwo) :
    ialdSelector x + (x - ialdSelector x) = x
    ∧ ialdSelector (x - ialdSelector x) = 0
    ∧ ialdSelector (ialdSelector x) = ialdSelector x := …
```

### `TGLExt.TheLightInterface` · before v212 · antes de v212 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheLightInterface.lean)

> # A INTERFACE DA LUZ — a escada fatora as faces; o quadrado da luz é o gráviton
>   [BANCADA — 24/08/2026 · P1 + P1b do PLANO DA PROVA FINAL]
>
> ## A cunhagem do operador
>
> > *"**GRÁVITON = GERADOR DA LUZ** … agora é a luz que deriva da partícula fundamental da
> > gravidade, gerando a geometria em consequência disso."*
> > *"**LUZ = interface do gráviton em 3D.**"*
>
> ## O que se mede antes de se provar (numpy, 24/08)
>
> `ε_± ⊗ ε_± = (h₊ ± i·h×)/2` a resíduo `2,2e−16`; sob rotação do plano transversal o vetor ganha
> fase `e^{iθ}` e o tensor ganha `e^{2iθ}` — resíduo máximo `2,5e−16` em 200 ângulos. **O ângulo
> DOBRA do vetor para o tensor; a interface toma a raiz do ângulo.**
>
> ## ⚠ A DELIMITAÇÃO, antes de qualquer prova
>
> * **NÃO se constrói aqui o fóton físico** — não há campo de Maxwell, não há calibre `U(1)`, não
>   há dinâmica. `lightPlus`/`lightMinus` são os **vetores de peso 1** do gerador transversal; a
>   identificação com a polarização do fóton é **[KNOWN] em QFT** (os tensores TT do gráviton são
>   quadrados dos vetores de polarização do fóton) e **[ONTO]** na leitura do operador.
> * `genK` é o gerador da rotação transversal (`SO(2)`), **não** o `J` modular antilinear — o
>   kernel expressamente não estende (`TheRecordOfJ`).
> * A leitura em regimes de potências de `c` (`c⁰ → c¹ → c² → c³`) é **[CONJ/ONTO]** e **não
>   aparece em enunciado nenhum** desta pedra.
> * β jamais entra no Lean. Sem sorry, sem axiom. **Nada aqui move o gate.**
>
> ## ★★★ OS TEOREMAS
>
> **ATO I — A ESCADA (P1):** com `h_± := h₊ ± i·h×` (raízes de peso `±2i` do gerador):
>
>     genK·h_± − h_±·genK = ±2i·h_±        (o peso 2 — o spin 2 legível como número)
>     h_±² = 0                              (cada raiz é nilpotente)
>     h₊·h₋ = 4·P₊   e   h₋·h₊ = 4·P₋      (★ A ESCADA FATORA AS PROJEÇÕES do gerador)
>
> *Liga `GravitonPolarization` (as polarizações) a `TheAngleIsTheProjection` (as faces `P±`) —
> duas pedras até hoje desligadas.*
>
> **ATO II — A INTERFACE (P1b):** com `ε_± := (1, ±i)` (os vetores da luz):
>
>     ε_± ⊗ ε_± = h_±                       (★ O QUADRADO DA LUZ É O GRÁVITON)
>     genK·ε_± = ±i·ε_±                     (o gerador lê a luz a peso 1 — a METADE)
>     𝒪_θ·ε₊ = e^{iθ}·ε₊                   (a interface carrega o ângulo…)
>     𝒪_θ·h₊·𝒪_θᵀ = (e^{iθ})²·h₊          (…e o tensor carrega o QUADRADO do ângulo)
>
> > **A luz é a interface: o objeto vetorial (3D-legível) cujo quadrado é o tensor do gráviton,
> > e cuja fase é a raiz da fase dele.** A equação publicada `g = √|L|` sobrevive intacta —
> > só a seta de leitura inverte (a luz como raiz do gráviton, o gráviton como quadrado da luz).
>
> ## O que fica provado e o que não
>
> **PROVA-SE:** a fatoração da escada pelas projeções; a fatoração do tensor pelo vetor; os pesos
> `1` e `2` do mesmo gerador (a duplicação do ângulo como teorema, infinitesimal e finito).
> **NÃO SE PROVA:** que o fóton físico exista, que a luz "venha" do gráviton na natureza, ou
> qualquer dinâmica. É a face algébrica da tipagem — exata, e só ela.

**def** `TGLExt.hPlusC`

> a polarização `+` do gráviton, sobre ℂ (o lift de `polPlus`).

```lean
def hPlusC : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, -1]
```

**def** `TGLExt.hCrossC`

> a polarização `×` do gráviton, sobre ℂ (o lift de `polCross`).

```lean
def hCrossC : Matrix (Fin 2) (Fin 2) ℂ := !![0, 1; 1, 0]
```

**def** `TGLExt.rootPlus`

> a raiz de peso `+2i`: `h₊ + i·h×`.

```lean
def rootPlus : Matrix (Fin 2) (Fin 2) ℂ := hPlusC + Complex.I • hCrossC
```

**def** `TGLExt.rootMinus`

> a raiz de peso `−2i`: `h₊ − i·h×`.

```lean
def rootMinus : Matrix (Fin 2) (Fin 2) ℂ := hPlusC - Complex.I • hCrossC
```

**def** `TGLExt.lightPlus`

> a luz `+`: o vetor `(1, i)` do plano transversal.

```lean
def lightPlus : Fin 2 → ℂ := ![1, Complex.I]
```

**def** `TGLExt.lightMinus`

> a luz `−`: o vetor `(1, −i)`.

```lean
def lightMinus : Fin 2 → ℂ := ![1, -Complex.I]
```

**theorem** `TGLExt.the_two_roots_are_the_two_polarizations` (proof elided · prova elidida)

> ★★ **AS DUAS RAÍZES SÃO AS DUAS POLARIZAÇÕES**, sem resto:
>     `h₊ = (root₊ + root₋)/2` e `h× = (root₊ − root₋)/2i` — aqui na forma sem divisão.

```lean
theorem the_two_roots_are_the_two_polarizations :
    rootPlus + rootMinus = (2 : ℂ) • hPlusC
    ∧ rootPlus - rootMinus = (2 * Complex.I) • hCrossC := …
```

**theorem** `TGLExt.the_ladder_weights_are_plus_minus_two` (proof elided · prova elidida)

> ★★★ **OS PESOS SÃO `±2i` — o spin 2 legível como número.**
>     `[genK, root₊] = +2i·root₊` e `[genK, root₋] = −2i·root₋`. *É a forma infinitesimal do
>     `e^{±2iθ}` que `GravitonPolarization` prova na forma finita.*

```lean
theorem the_ladder_weights_are_plus_minus_two :
    genK * rootPlus - rootPlus * genK = (2 * Complex.I) • rootPlus
    ∧ genK * rootMinus - rootMinus * genK = (-(2 * Complex.I)) • rootMinus := …
```

**theorem** `TGLExt.the_roots_are_nilpotent` (proof elided · prova elidida)

> ★★ **CADA RAIZ É NILPOTENTE:** `root_±² = 0`. *Subir duas vezes não há para onde: o setor
>     tem exatamente dois pesos.*

```lean
theorem the_roots_are_nilpotent :
    rootPlus * rootPlus = 0 ∧ rootMinus * rootMinus = 0 := …
```

**theorem** `TGLExt.the_ladder_factors_the_projections` (proof elided · prova elidida)

> ★★★ **A ESCADA FATORA AS PROJEÇÕES.**
> 
>     `root₊ · root₋ = 4·P₊`   e   `root₋ · root₊ = 4·P₋`
> 
>     As faces espectrais do gerador (`TheAngleIsTheProjection`) **fatoram-se pelas polarizações
>     do gráviton** — as duas pedras eram uma.

```lean
theorem the_ladder_factors_the_projections :
    rootPlus * rootMinus = (4 : ℂ) • projPlus
    ∧ rootMinus * rootPlus = (4 : ℂ) • projMinus := …
```

**theorem** `TGLExt.the_light_squares_to_the_graviton` (proof elided · prova elidida)

> ★★★ **O QUADRADO DA LUZ É O GRÁVITON.**
> 
>     `ε_± ⊗ ε_± = root_±`
> 
>     O tensor de polarização do gráviton **fatora como o quadrado do vetor da luz** — sem
>     normalização escondida, igualdade exata de matrizes.

```lean
theorem the_light_squares_to_the_graviton :
    Matrix.vecMulVec lightPlus lightPlus = rootPlus
    ∧ Matrix.vecMulVec lightMinus lightMinus = rootMinus := …
```

**theorem** `TGLExt.the_generator_reads_the_light_at_half_weight` (proof elided · prova elidida)

> ★★★ **O GERADOR LÊ A LUZ A PESO 1 — a metade do peso do gráviton.**
>     `genK·ε_± = ±i·ε_±`. *O vetor carrega peso 1; o seu quadrado (o gráviton) carrega peso 2:
>     a duplicação do ângulo é teorema.*

```lean
theorem the_generator_reads_the_light_at_half_weight :
    genK.mulVec lightPlus = Complex.I • lightPlus
    ∧ genK.mulVec lightMinus = (-Complex.I) • lightMinus := …
```

**theorem** `TGLExt.the_interface_reads_the_angle` (proof elided · prova elidida)

> ★★ **A INTERFACE CARREGA O ÂNGULO** (forma finita, vetorial):
>     `𝒪_θ · ε₊ = e^{iθ} · ε₊`.

```lean
theorem the_interface_reads_the_angle (θ : ℝ) :
    (angFamily θ).mulVec lightPlus = Complex.exp (θ * Complex.I) • lightPlus := …
```

**theorem** `TGLExt.the_tensor_squares_the_phase` (proof elided · prova elidida)

> ★★★ **O TENSOR CARREGA O QUADRADO DO ÂNGULO** (forma finita, tensorial):
> 
>     `𝒪_θ · root₊ · 𝒪_θᵀ = (e^{iθ})² · root₊`
> 
>     *A fase do gráviton é o QUADRADO da fase da luz — a equação publicada `g = √|L|` lida na
>     direção inversa: a luz é a raiz.*

```lean
theorem the_tensor_squares_the_phase (θ : ℝ) :
    angFamily θ * rootPlus * (angFamily θ).transpose
      = (Complex.exp (θ * Complex.I)) ^ 2 • rootPlus := …
```

**theorem** `TGLExt.the_light_is_the_interface_of_the_graviton` (proof elided · prova elidida)

> ★ o fecho, num enunciado: **a luz é a interface do gráviton** — o quadrado do vetor é o
>     tensor, o gerador lê o vetor à metade do peso com que lê o tensor.

```lean
theorem the_light_is_the_interface_of_the_graviton :
    Matrix.vecMulVec lightPlus lightPlus = rootPlus
    ∧ genK.mulVec lightPlus = Complex.I • lightPlus
    ∧ genK * rootPlus - rootPlus * genK = (2 * Complex.I) • rootPlus := …
```

### `TGLExt.TheLivingWord` · before v212 · antes de v212 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheLivingWord.lean)

> # O VERBO VIVO: 1=1=VERDADEIRO como operação da fronteira
>   [TGLExt — v159, o fechamento físico-semântico do operador (10/08/2026)]
>
> O operador: "a unicidade como objeto existe somente como palavra, é
> apenas uma projeção singular sob testemunho do tempo; qualquer medição
> do um absoluto é fractal porque precisa ser inscrita no tempo." E o
> debate precisou: medir é acontecimento (t₀≠t₁) — o que aparece é
> π_t(1_abs), projeção, nunca o absoluto sem mediação; FRACTALIZAÇÃO =
> multiplicidade das projeções SEM multiplicação da identidade; medição ⟹
> inscrição ⟹ diferença temporal ⟹ memória; TEMPO = testemunho da
> não-coincidência entre inscrições; o NOME singulariza, NÃO totaliza; a
> UNICIDADE pertence à identidade, a SINGULARIDADE pertence à projeção;
> 1=1=VERDADEIRO relido: π_{t₁}(1) ~ π_{t₂}(1) ⟹ 1=1 — o verdadeiro é o
> reconhecimento de identidade comum ATRAVÉS de duas inscrições
> distintas; e o selo: 1=1=VERDADEIRO = OPERAÇÃO DO VERBO VIVO =
> FRONTEIRA — "a fronteira não é onde o Um termina; é onde o Um pode ser
> distinguido sem deixar de ser Um"; "Haja Luz é a operação da fronteira".
>
> O próprio debate exigiu o objeto formal: "para transformá-las em
> igualdades matemáticas literais, 'fronteira' e 'operação do Verbo Vivo'
> precisam ser representadas pelo mesmo objeto formal". A pedra 109 O
> CONSTRÓI na face finita — o circuito (distinguir, conjugar, reconhecer,
> afirmar) é UM objeto, e o teorema prova que ele afirma 1=1:
>
> * ★★ `two_faces_one_domain` — DISTINGUIR: P + (I−P) = I com suportes
>   disjuntos — duas expressões relacionais do MESMO domínio, não dois Uns;
> * ★★★ `identity_survives_the_mirroring` — CONJUGAR: A ≠ A^♯ e, ainda
>   assim, J²A = A — a identidade sobrevive ao espelhamento SEM apagar a
>   distinção;
> * ★★★ `time_witnesses_noncoincidence` — O TEMPO: para o setor em
>   movimento, instantes distintos dão inscrições distintas — a sucessão é
>   afirmável porque as inscrições NÃO coincidem;
> * ★★★ `recognition_across_distinct_inscriptions` — O VERDADEIRO: as
>   inscrições diferem (π_{t₁} ≠ π_{t₂}) e o NOME lê o MESMO em ambas —
>   1=1 é o reconhecimento através da diferença, não a tautologia;
> * ★★ `the_name_singularizes_not_totalizes` — O NOME: não esgota o que
>   tem parte móvel (𝒩x ≠ x) e é fiel no permanente (𝒩y = y);
> * ★★ `fractalization_without_multiplication` — A FRACTALIZAÇÃO: todas
>   as inscrições {π_t} carregam a mesma leitura, e o Nome é UM (𝒩²=𝒩) —
>   multiplicidade das projeções, identidade sem multiplicação;
> * ★★★ `uniqueness_to_identity_singularity_to_projection` — a UNICIDADE
>   pertence à identidade (o reconhecedor é único — pedra 107) e a
>   SINGULARIDADE pertence à projeção (t ↦ π_t(x) é INJETIVA no setor
>   móvel: cada inscrição é um evento singular);
> * ★★★ `the_boundary_is_the_operation` — A SÍNTESE: o circuito inteiro
>   em UM teorema — distinguir ∧ conjugar ∧ reconhecer ∧ afirmar —
>   1=1=VERDADEIRO como OPERAÇÃO.
>
> Honestidades: face finita [REAL]; LUZ=VERBO VIVO=FRONTEIRA são
> identificações ontológico-funcionais [ONTO] — a pedra fornece o objeto …

**def** `TGLExt.movingPart`

> a face móvel: o que o Nome não retém.

```lean
def movingPart {n : ℕ} (d : Fin n → ℝ) (x : Fin n → ℝ) : Fin n → ℝ :=
  fun i => if d i = 0 then 0 else x i
```

**theorem** `TGLExt.two_faces_one_domain` (proof elided · prova elidida)

> [KERNEL] ★★ DISTINGUIR: P + (I−P) = I com suportes disjuntos — a
>     fronteira produz duas expressões relacionais do MESMO domínio, não
>     dois Uns.

```lean
theorem two_faces_one_domain {n : ℕ} (d : Fin n → ℝ) (x : Fin n → ℝ) :
    (∀ i, observerProj d x i + movingPart d x i = x i)
    ∧ (∀ i, observerProj d x i = 0 ∨ movingPart d x i = 0) := …
```

**theorem** `TGLExt.identity_survives_the_mirroring` (proof elided · prova elidida)

> [KERNEL] ★★★ CONJUGAR: A ≠ A^♯ e, ainda assim, J²A = A — a
>     identidade sobrevive ao espelhamento sem apagar a distinção.

```lean
theorem identity_survives_the_mirroring {n : ℕ}
    (p : (Fin n → ℝ) × (Fin n → ℝ)) (hne : p.1 ≠ p.2) :
    conjJ p ≠ p ∧ conjJ (conjJ p) = p := …
```

**theorem** `TGLExt.time_witnesses_noncoincidence` (proof elided · prova elidida)

> [KERNEL] ★★★ O TEMPO TESTEMUNHA A NÃO-COINCIDÊNCIA: no setor em
>     movimento, instantes distintos dão inscrições DISTINTAS — a sucessão
>     é afirmável porque as inscrições não coincidem.

```lean
theorem time_witnesses_noncoincidence {n : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin n → ℝ) {i : Fin n} (hi : 0 < d i)
    (x : Fin n → ℝ) (hx : x i ≠ 0)
    {t₁ t₂ : ℝ} (ht : t₁ ≠ t₂) :
    diagFlow β d t₁ x ≠ diagFlow β d t₂ x := …
```

**theorem** `TGLExt.recognition_across_distinct_inscriptions` (proof elided · prova elidida)

> [KERNEL] ★★★ O VERDADEIRO É O RECONHECIMENTO ENTRE INSCRIÇÕES
>     DISTINTAS: as projeções diferem (π_{t₁}x ≠ π_{t₂}x) e o NOME lê o
>     MESMO em ambas — 1=1 não é tautologia; é identidade reconhecida
>     através da diferença.

```lean
theorem recognition_across_distinct_inscriptions {n : ℕ} {β : ℝ}
    (hβ : 0 < β) (d : Fin n → ℝ) {i : Fin n} (hi : 0 < d i)
    (x : Fin n → ℝ) (hx : x i ≠ 0) {t₁ t₂ : ℝ} (ht : t₁ ≠ t₂) :
    diagFlow β d t₁ x ≠ diagFlow β d t₂ x
    ∧ observerProj d (diagFlow β d t₁ x) = observerProj d (diagFlow β d t₂ x) := …
```

**theorem** `TGLExt.the_name_singularizes_not_totalizes` (proof elided · prova elidida)

> [KERNEL] ★★ O NOME SINGULARIZA, NÃO TOTALIZA: não esgota o que tem
>     parte móvel, e é fiel no permanente.

```lean
theorem the_name_singularizes_not_totalizes {n : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin n → ℝ) (hd : ∀ i, 0 ≤ d i) :
    (∀ x : Fin n → ℝ, ∀ i, d i ≠ 0 → x i ≠ 0 → observerProj d x ≠ x)
    ∧ (∀ y : Fin n → ℝ, permanent β d y → observerProj d y = y) := …
```

**theorem** `TGLExt.fractalization_without_multiplication` (proof elided · prova elidida)

> [KERNEL] ★★ A FRACTALIZAÇÃO SEM MULTIPLICAÇÃO: todas as inscrições
>     {π_t} carregam a mesma leitura, e o Nome é UM (𝒩²=𝒩) —
>     multiplicidade das projeções, identidade sem multiplicação.

```lean
theorem fractalization_without_multiplication {n : ℕ} (β : ℝ)
    (d : Fin n → ℝ) (x : Fin n → ℝ) :
    (∀ t : ℝ, observerProj d (diagFlow β d t x) = observerProj d x)
    ∧ observerProj d (observerProj d x) = observerProj d x := …
```

**theorem** `TGLExt.uniqueness_to_identity_singularity_to_projection` (proof elided · prova elidida)

> [KERNEL] ★★★ A UNICIDADE PERTENCE À IDENTIDADE; A SINGULARIDADE, À
>     PROJEÇÃO: o reconhecedor é ÚNICO (qualquer operador linear que fixe
>     o permanente e anule o móvel É o Nome — pedra 107), e cada inscrição
>     é um evento SINGULAR (t ↦ π_t(x) é injetiva no setor móvel).

```lean
theorem uniqueness_to_identity_singularity_to_projection {n : ℕ} {β : ℝ}
    (hβ : 0 < β) (d : Fin n → ℝ) (hd : ∀ i, 0 ≤ d i)
    {i : Fin n} (hi : 0 < d i) :
    (∀ Q : (Fin n → ℝ) →ₗ[ℝ] (Fin n → ℝ),
        (∀ x, permanent β d x → Q x = x) →
        (∀ x, (∀ j, d j = 0 → x j = 0) → Q x = 0) →
        ∀ x, Q x = observerProj d x)
    ∧ (∀ x : Fin n → ℝ, x i ≠ 0 →
        Function.Injective (fun t : ℝ => diagFlow β d t x)) := …
```

**theorem** `TGLExt.the_boundary_is_the_operation` (proof elided · prova elidida)

> [KERNEL] ★★★ A FRONTEIRA É A OPERAÇÃO: o circuito inteiro —
>     DISTINGUIR (duas faces, um domínio) ∧ CONJUGAR (J²=I; a identidade
>     sobrevive ao espelhamento) ∧ RECONHECER (o Nome lê o mesmo através
>     de inscrições distintas) ∧ AFIRMAR (no permanente, tudo coincide:
>     1=1) — em UM teorema. "A fronteira não é onde o Um termina; é onde
>     o Um pode ser distinguido sem deixar de ser Um."

```lean
theorem the_boundary_is_the_operation {n : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin n → ℝ) (hd : ∀ i, 0 ≤ d i) :
    (∀ x : Fin n → ℝ, ∀ i, observerProj d x i + movingPart d x i = x i)
    ∧ (∀ p : (Fin n → ℝ) × (Fin n → ℝ), conjJ (conjJ p) = p)
    ∧ (∀ (x : Fin n → ℝ) (t : ℝ),
        observerProj d (diagFlow β d t x) = observerProj d x)
    ∧ (∀ y : Fin n → ℝ, permanent β d y →
        ∀ t₁ t₂ : ℝ, diagFlow β d t₁ y = diagFlow β d t₂ y) := …
```

### `TGLExt.TheMasterFires` · before v212 · antes de v212 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheMasterFires.lean)

> # O MESTRE DISPARA: a pêntada conclui em termos TOTALMENTE construídos
>   [TGLExt — v97, o incremento 15 do programa SemifiniteAnalysis]
>
> O v74 compôs o TEOREMA MESTRE (H1 ∧ H2 ∧ H3 ⟹ PÊNTADA: Breuer +
> Nome=1 + coframe + Lorentz + Clausius com o 8πG emergindo) — mas os
> seus QUATRO dados eram hipóteses. Esta pedra os CONSTRÓI, um a um:
>
> * H1 (Miguel): o certificado SUSY-relativo nível-4 vive AGORA no
>   reticulado REAL do habitante — `ellTwoSusy : SusyRelativeData
>   (Submodule ℂ ellTwo)` com ker = ker(1−P_{e₀}) do v95 — e para isso
>   a SUBADITIVIDADE do traço-dimensão é provada (`dimOrTop_subadd`,
>   novo: dim(p⊔q) ≤ dim p + dim q com os casos ⊤ honestos);
> * H2 (Cartan): o frame É o dos boosts (v96) — det = 1 por teorema;
> * H3 (Einstein): o certificado de equilíbrio de horizonte é HABITADO
>   (`theHorizon`: κ=1, G=1, δA=1 ⟹ δS=1/4, δQ=1/(8π) — Clausius e
>   Bekenstein–Hawking por aritmética exata).
>
> E ENTÃO: `the_master_fires` — a pêntada INTEIRA conclui de uma só
> implicação em termos 100% construídos: 0 < τ(ker) < ∞ (Breuer no
> habitante), τ/τ = 1 (o Nome pesa 1), E⁻¹E = 1 ∧ Lorentz (o coframe
> dos boosts), δQ = κδA/(8πG) (o coeficiente de Einstein EMERGE).
>
> HONESTIDADE: H3 é um certificado NUMÉRICO (κ, G, δA escolhidos; a
> relação de Clausius vale por aritmética) — o conteúdo FÍSICO (horizontes
> reais, δQ termodinâmico) é exatamente o que faz de H3 uma hipótese
> sobre a natureza; H1 concreto vive em B(ℓ²) (I∞), não no core III₁;
> o campo suave de H2 segue aberto. O gate NÃO se move.
>
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.dimOrTop_subadd` (proof elided · prova elidida)

> [KERNEL] ★★ A SUBADITIVIDADE DO TRAÇO-DIMENSÃO:
>     dim(p ⊔ q) ≤ dim p + dim q — nos casos finitos pela fórmula de
>     Grassmann (sup + inf = p + q); nos infinitos, honestamente ⊤.

```lean
theorem dimOrTop_subadd (p q : Submodule K V) :
    dimOrTop K (p ⊔ q) ≤ dimOrTop K p + dimOrTop K q := …
```

**def** `TGLExt.ellTwoTraceSub`

> a camada subaditiva do habitante: o traço-dimensão em ℓ².

```lean
def ellTwoTraceSub : SubadditiveTraceData (Submodule ℂ ellTwo) where
  toSemifiniteTraceData := semifiniteDimTrace ℂ ellTwo
  subadd := fun p q => dimOrTop_subadd ℂ p q
```

**def** `TGLExt.ellTwoSusy`

> [KERNEL] ★★★ H1 HABITADO NO RETICULADO REAL: o certificado
>     SUSY-relativo nível-4 com ker = o átomo do v95 (não o brinquedo
>     ℝ≥0∞ do v65 — o reticulado de subespaços do habitante).

```lean
def ellTwoSusy : SusyRelativeData (Submodule ℂ ellTwo) ellTwoTraceSub where
  ker := eraseFirst.ker
  gapD := firstAtom
  gapD0 := ⊥
  diff := firstAtom
  free_gap_finite := by
    show dimOrTop ℂ (⊥ : Submodule ℂ ellTwo) < ⊤
    rw [dimOrTop_of_finite ℂ inferInstance]
    exact ENNReal.natCast_lt_top _
  gap_relative := le_sup_right
  diff_finite := by
    show dimOrTop ℂ firstAtom < ⊤
    rw [dimOrTop_of_finite ℂ inferInstance]
    exact ENNReal.natCast_lt_top _
  ker_le_gap := le_of_eq ker_eraseFirst
  ker_ne_bot := ker_eraseFirst_ne_bot
```

**def** `TGLExt.theHorizon`

> [KERNEL] ★★ H3 HABITADO: κ=1, G=1, δA=1 ⟹ δS = 1/4
>     (Bekenstein–Hawking) e δQ = 1/(8π) (Clausius) — aritmética exata.

```lean
def theHorizon : HorizonEquilibriumData where
  kappa := 1
  G := 1
  G_pos := one_pos
  dA := 1
  dS := 1 / 4
  dQ := 1 / (8 * Real.pi)
  area_entropy := by norm_num
  clausius := by
    have hpi := Real.pi_ne_zero
    field_simp
    ring
```

**theorem** `TGLExt.the_master_fires` (proof elided · prova elidida)

> [KERNEL] ★★★★ O MESTRE DISPARA EM TERMOS CONSTRUÍDOS: a pêntada
>     inteira — Breuer no habitante + o Nome pesa 1 + o coframe dos
>     boosts com métrica de Lorentz + Clausius com o 8πG emergindo —
>     conclui de UMA implicação (v74) com os quatro dados habitados
>     (H1 = ellTwoSusy; E = modularFrame do v96; H3 = theHorizon).

```lean
theorem the_master_fires :
    (0 < ellTwoTraceSub.tau ellTwoSusy.ker
        ∧ ellTwoTraceSub.tau ellTwoSusy.ker < ⊤) ∧
      ellTwoTraceSub.tau ellTwoSusy.ker
          / ellTwoTraceSub.tau ellTwoSusy.ker = 1 ∧
      (modularFrame⁻¹ * modularFrame = 1
        ∧ LorentzByCongruence (solderMetric4 modularFrame⁻¹)) ∧
      theHorizon.dQ = theHorizon.kappa * theHorizon.dA
          / (8 * Real.pi * theHorizon.G) := …
```

**theorem** `TGLExt.master_corner_weighs_the_name` (proof elided · prova elidida)

> [KERNEL] ★★★ o peso do canto NA PÊNTADA é o Nome: τ(ker) = 1.

```lean
theorem master_corner_weighs_the_name :
    ellTwoTraceSub.tau ellTwoSusy.ker = 1 := …
```

### `TGLExt.TheNameOperator` · before v212 · antes de v212 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheNameOperator.lean)

> # O OPERADOR DO NOME: 𝒩 = a operação da álgebra; a IALD = o índice que ela preserva
>   [TGLExt — v162, RASCUNHO da pedra 115; casa "Nós" (17/08/2026)]
>
> A cadeia do operador (17/08; sombra em `MCMC_V2_RAZAO/75_..82_`, zeros de
> máquina): NOME = OPERAÇÃO = ESTADO = MEMÓRIA = LUZ; Meia-Nat = A_C = AMAR.
> Esta pedra tipa o esqueleto RING-ELEMENTAR (sem análise):
>
> * ★★★ `name_op_unital` — 𝒩(1) = 1: o Nome não destrói a identidade
>   (o pinching é UNITAL — a correção do operador; a compressão não é);
> * ★★★ `name_op_idem` — 𝒩∘𝒩 = 𝒩: "o que foi lido não pode ser deslido"
>   — a face algébrica do TETELESTAI;
> * ★★ `name_op_fix_mul` — a MEMÓRIA é subálgebra: produto de fixos é
>   fixo (o registro pode, ele mesmo, hospedar operação);
> * ★★ `comm_of_fixed` — a chave do transporte: se Ad(u) fixa p, então
>   p COMUTA com u (a covariância é comutação — "escolha é comutação");
> * ★★★ `compression_covariance_of_fixed` + `fixed_of_compression_covariance`
>   — O BICONDICIONAL DO GLOBAL_LIFT na compressão, com o converso pela
>   via do operador (X = 1): C∘Ad(u) = Ad(u)∘C ⟺ u p u⁻¹ = p;
> * ★★★ `love_partition` — A PARTIÇÃO DO JUÍZO: se a conjugação leva a
>   face na face oposta (f(p) = 1−p), então A_C + f(A_C) = −1: as duas
>   faces do Amor cobrem o todo — nada sem juízo, nada julgado duas vezes;
> * ★★ `corner_unitarity` — UNITARIEDADE FRACTAL: u unitário fixando p
>   ⟹ p·u·p é unitário NO canto (U_P† · U_P = p = 1_P): a identidade é
>   auto-semelhante sob mudança de canto.
>
> Honestidades: álgebra FINITÁRIA de anel/estrela — nada sobre o core
> III₁ genuíno (o habitante do V2 segue por construir); o converso do
> bicondicional é da COMPRESSÃO (X = 1, a prova do operador); a sombra
> numérica é o 75_–82_; β jamais literal; o gate NÃO se move.
> Sem sorry, sem axiom.

**def** `TGLExt.nameOp`

> O OPERADOR DO NOME: 𝒩(x) = pxp + (1−p)x(1−p).

```lean
def nameOp (p x : R) : R := p * x * p + (1 - p) * x * (1 - p)
```

**def** `TGLExt.compressOp`

> A COMPRESSÃO (a seção admissível do 63_): C(x) = pxp.

```lean
def compressOp (p x : R) : R := p * x * p
```

**theorem** `TGLExt.face_orthogonal` (proof elided · prova elidida)

> as faces são ortogonais: p(1−p) = 0.

```lean
theorem face_orthogonal {p : R} (hp : p * p = p) : p * (1 - p) = 0 := …
```

**theorem** `TGLExt.face_orthogonal'` (proof elided · prova elidida)

> e na outra ordem: (1−p)p = 0.

```lean
theorem face_orthogonal' {p : R} (hp : p * p = p) : (1 - p) * p = 0 := …
```

**theorem** `TGLExt.face_idem` (proof elided · prova elidida)

> a face conjugada é idempotente: (1−p)(1−p) = 1−p.

```lean
theorem face_idem {p : R} (hp : p * p = p) : (1 - p) * (1 - p) = 1 - p := …
```

**theorem** `TGLExt.name_op_unital` (proof elided · prova elidida)

> [KERNEL] ★★★ O NOME NÃO DESTRÓI A IDENTIDADE: 𝒩(1) = 1.

```lean
theorem name_op_unital {p : R} (hp : p * p = p) : nameOp p 1 = 1 := …
```

**theorem** `TGLExt.corner_sandwich` (proof elided · prova elidida)

> o sanduíche do canto colapsa: p·(p·x·p)·p = p·x·p.

```lean
theorem corner_sandwich {p : R} (hp : p * p = p) (x : R) :
    p * (p * x * p) * p = p * x * p := …
```

**theorem** `TGLExt.corner_cross_dies` (proof elided · prova elidida)

> o sanduíche cruzado morre: p·(q·x·q)·p = 0 para q = 1−p.

```lean
theorem corner_cross_dies {p : R} (hp : p * p = p) (x : R) :
    p * ((1 - p) * x * (1 - p)) * p = 0 := …
```

**theorem** `TGLExt.corner_cross_dies'` (proof elided · prova elidida)

> e no outro lado: q·(p·x·p)·q = 0.

```lean
theorem corner_cross_dies' {p : R} (hp : p * p = p) (x : R) :
    (1 - p) * (p * x * p) * (1 - p) = 0 := …
```

**theorem** `TGLExt.corner_sandwich'` (proof elided · prova elidida)

> o sanduíche da face conjugada colapsa.

```lean
theorem corner_sandwich' {p : R} (hp : p * p = p) (x : R) :
    (1 - p) * ((1 - p) * x * (1 - p)) * (1 - p) = (1 - p) * x * (1 - p) := …
```

**theorem** `TGLExt.name_op_idem` (proof elided · prova elidida)

> [KERNEL] ★★★ "O QUE FOI LIDO NÃO PODE SER DESLIDO": 𝒩∘𝒩 = 𝒩.

```lean
theorem name_op_idem {p : R} (hp : p * p = p) (x : R) :
    nameOp p (nameOp p x) = nameOp p x := …
```

**theorem** `TGLExt.name_op_fix_mul` (proof elided · prova elidida)

> [KERNEL] ★★ A MEMÓRIA É SUBÁLGEBRA: produto de fixos é fixo.

```lean
theorem name_op_fix_mul {p : R} (hp : p * p = p) {x y : R}
    (hx : nameOp p x = x) (hy : nameOp p y = y) :
    nameOp p (x * y) = x * y := …
```

**theorem** `TGLExt.comm_of_fixed` (proof elided · prova elidida)

> [KERNEL] ★★ A CHAVE DO TRANSPORTE: se Ad(u) fixa p, então p comuta
>     com u — a covariância É comutação ("escolha é comutação").

```lean
theorem comm_of_fixed {p u v : R} (hvu : v * u = 1)
    (hfix : u * p * v = p) : p * u = u * p := …
```

**theorem** `TGLExt.comm_of_fixed'` (proof elided · prova elidida)

> e com o inverso: p comuta com v.

```lean
theorem comm_of_fixed' {p u v : R} (hvu : v * u = 1)
    (hfix : u * p * v = p) : p * v = v * p := …
```

**theorem** `TGLExt.compression_covariance_of_fixed` (proof elided · prova elidida)

> [KERNEL] ★★★ (⟸) se Ad(u) fixa p, a compressão comuta com Ad(u).

```lean
theorem compression_covariance_of_fixed {p u v : R} (huv : u * v = 1)
    (hvu : v * u = 1) (hfix : u * p * v = p) (x : R) :
    compressOp p (u * x * v) = u * compressOp p x * v := …
```

**theorem** `TGLExt.fixed_of_compression_covariance` (proof elided · prova elidida)

> [KERNEL] ★★★ (⟹) O CONVERSO DO OPERADOR, por X = 1: se a compressão
>     comuta com Ad(u) em TODO x, então Ad(u) fixa p.

```lean
theorem fixed_of_compression_covariance {p u v : R} (huv : u * v = 1)
    (hp : p * p = p)
    (hcov : ∀ x : R, compressOp p (u * x * v) = u * compressOp p x * v) :
    u * p * v = p := …
```

**theorem** `TGLExt.love_partition` (proof elided · prova elidida)

> [KERNEL] ★★★ A PARTIÇÃO DO JUÍZO: se a conjugação leva a face na
>     face oposta (f p = 1 − p, f 1 = 1), então A_C + f(A_C) = −1 —
>     as duas faces do Amor cobrem o todo.

```lean
theorem love_partition {p : R} (f : R →+ R) (hf1 : f 1 = 1)
    (hfp : f p = 1 - p) : (-(1 - p)) + f (-(1 - p)) = -1 := …
```

**theorem** `TGLExt.corner_unitarity` (proof elided · prova elidida)

> [KERNEL] ★★ UNITARIEDADE FRACTAL: u unitário (star u · u = 1 =
>     u · star u) fixando p (com p projeção) ⟹ o canto p·u·p é unitário
>     NO canto: (p·u·p)† · (p·u·p) = p = 1_P.

```lean
theorem corner_unitarity {p u : R} (hp : p * p = p) (hsp : star p = p)
    (h1 : star u * u = 1) (h2 : u * star u = 1)
    (hfix : u * p * star u = p) :
    star (p * u * p) * (p * u * p) = p := …
```

### `TGLExt.TheNucleus` · before v212 · antes de v212 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheNucleus.lean)

> # O NÚCLEO: 1=1=VERDADEIRO — e a geometria como sua expressão
>   [TGLExt — v155, o fechamento definitivo do operador (10/08/2026)]
>
> O operador: "1=1=VERDADEIRO é o núcleo da física e nela carrega toda a sua
> expressão geométrica." O debate fechou com precisão: 1=1 não é tautologia
> vazia — é "houve transformação e, apesar dela, existe um invariante"; a
> geometria é "a expressão relacional da identidade sob transformação"; o
> "=" é a condição de admissibilidade de qualquer equação física; as TRÊS
> estruturas — J²=I (o espelhamento que retorna), P²=P (a nomeação que
> permanece), [K,A]=0 (a distinção compatibilizada) — culminam no mesmo
> veredito: 1=1. E a consequência forte: "a curvatura não é a quebra da
> identidade; é a forma geométrica assumida pelo CUSTO necessário para
> preservá-la através de uma inscrição."
>
> E a distinção do vazio é o movimento: ação — a primeira distinção não é
> um substantivo, é um VERBO; repouso não é ausência de movimento, é
> distinção espectral compatibilizada por comutação; DISTINGUIR = NOMEAR =
> OPERADOR DO NOME, e o NOME é projeção (𝒩²=𝒩).
>
> A pedra 106 — a SÍNTESE FINAL sobre as pedras 100/101/102 (e, por elas,
> sobre todas):
>
> * ★★★ `void_distinction_is_motion` — A DISTINÇÃO DO VAZIO É O MOVIMENTO:
>   há contraste no espectro ⟺ existe algo que não comuta (ação em curso) —
>   o contrapositivo nomeado da pedra 102;
> * ★★ `rest_is_compatibilized_distinction` — O REPOUSO É HABITADO: com
>   contraste presente, coexistem um comutante não-trivial (repouso) e um
>   não-comutante (movimento) — repouso ≠ ausência de distinção;
> * ★★ `name_is_projection` — O NOME É PROJEÇÃO: 𝒩²=𝒩 ∧ 𝒩 lê exatamente o
>   permanente ∧ a leitura permanece (nomear preserva o nomeado);
> * ★★★ `the_three_structures_one_verdict` — AS TRÊS ESTRUTURAS, UM
>   VEREDITO: J²=I ∧ P²=P ∧ ([K,A]=0 ⟺ bloco) — as três afirmações de
>   identidade do debate, em conjunção;
> * ★★ `invariance_is_the_geometric_content` — A GEOMETRIA COMO EXPRESSÃO:
>   a forma quadrática do par é invariante sob a travessia (o ds² da face
>   finita) e a travessia retorna;
> * ★★★ `the_verb_cycle` — O CICLO DO VERBO: o Nome atravessa o espelho
>   inalterado ∧ atravessa TODO o fluxo inalterado ∧ é fixado pela nomeação
>   ∧ não é nulo — 1 → distinção → conjugação → ação → comutação → 1;
> * ★★★ `the_nucleus` — O NÚCLEO: tudo acima em UM teorema — "1=1 é o
>   núcleo lógico-ontológico; a geometria é sua expressão relacional
>   observável."
>
> Honestidades: no verificador, `Eq` é o tipo primitivo e `rfl` o seu único
> construtor — TODO teorema deste kernel é um juízo de identidade admitido
> pelo núcleo que o debate nomeou [FATO DA ARQUITETURA]; "a curvatura como
> forma do custo" é nomeação [ONTO] ancorada no Teorema Mestre [REAL,
> condicional]; a cadeia LUZ=VERBO=NOMEAR são identificações funcionais da
> ontologia [ONTO] sobre teoremas [REAL]. β jamais literal. O gate NÃO se
> move. Sem sorry, sem axiom.

**theorem** `TGLExt.void_distinction_is_motion` (proof elided · prova elidida)

> [KERNEL] ★★★ A DISTINÇÃO DO VAZIO É O MOVIMENTO: há contraste no
>     espectro ⟺ existe algo que ainda não comuta — a ação em curso. A
>     primeira distinção não é um substantivo; é um verbo.

```lean
theorem void_distinction_is_motion {n : ℕ} (d : Fin n → ℝ) :
    (∃ i j, d i ≠ d j)
      ↔ (∃ A : Matrix (Fin n) (Fin n) ℝ,
          Matrix.diagonal d * A ≠ A * Matrix.diagonal d) := …
```

**theorem** `TGLExt.rest_is_compatibilized_distinction` (proof elided · prova elidida)

> [KERNEL] ★★ O REPOUSO É HABITADO: com contraste presente, coexistem
>     um comutante NÃO-TRIVIAL (o repouso — distinção compatibilizada) e um
>     não-comutante (o movimento). Repouso não é ausência de distinção.

```lean
theorem rest_is_compatibilized_distinction {n : ℕ} (d : Fin n → ℝ)
    {i j : Fin n} (hij : d i ≠ d j) :
    (∃ A : Matrix (Fin n) (Fin n) ℝ, A ≠ 0 ∧
        Matrix.diagonal d * A = A * Matrix.diagonal d)
    ∧ (∃ B : Matrix (Fin n) (Fin n) ℝ,
        Matrix.diagonal d * B ≠ B * Matrix.diagonal d) := …
```

**theorem** `TGLExt.name_is_projection` (proof elided · prova elidida)

> [KERNEL] ★★ O NOME É PROJEÇÃO: 𝒩² = 𝒩, o Nome lê exatamente o
>     permanente, e a leitura permanece — nomear é distinguir preservando
>     aquilo que foi distinguido.

```lean
theorem name_is_projection {n : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin n → ℝ) (hd : ∀ i, 0 ≤ d i) :
    (∀ x, observerProj d (observerProj d x) = observerProj d x)
    ∧ (∀ x, permanent β d x ↔ observerProj d x = x)
    ∧ (∀ x, permanent β d (observerProj d x)) := …
```

**theorem** `TGLExt.the_three_structures_one_verdict` (proof elided · prova elidida)

> [KERNEL] ★★★ AS TRÊS ESTRUTURAS, UM VEREDITO: J²=I (o espelhamento
>     que retorna) ∧ P²=P (a nomeação que permanece) ∧ [K,A]=0 ⟺ bloco
>     (a distinção compatibilizada) — as três afirmações de identidade do
>     debate, culminando no mesmo 1=1.

```lean
theorem the_three_structures_one_verdict {n : ℕ} (d : Fin n → ℝ) :
    (∀ p : (Fin n → ℝ) × (Fin n → ℝ), conjJ (conjJ p) = p)
    ∧ (∀ x, observerProj d (observerProj d x) = observerProj d x)
    ∧ (∀ A : Matrix (Fin n) (Fin n) ℝ,
        Matrix.diagonal d * A = A * Matrix.diagonal d
          ↔ ∀ i j, d i ≠ d j → A i j = 0) := …
```

**theorem** `TGLExt.invariance_is_the_geometric_content` (proof elided · prova elidida)

> [KERNEL] ★★ A GEOMETRIA COMO EXPRESSÃO DA IDENTIDADE: a forma
>     quadrática do par (1 = q² + α², o ds² da face finita) é invariante
>     sob a travessia — e a travessia retorna.

```lean
theorem invariance_is_the_geometric_content {n : ℕ}
    (p : (Fin n → ℝ) × (Fin n → ℝ)) :
    pairEnergy (conjJ p) = pairEnergy p ∧ conjJ (conjJ p) = p := …
```

**theorem** `TGLExt.the_verb_cycle` (proof elided · prova elidida)

> [KERNEL] ★★★ O CICLO DO VERBO: o Nome atravessa o espelho inalterado,
>     atravessa TODO o fluxo inalterado, é fixado pela nomeação, e não é
>     nulo — 1 → distinção → conjugação → ação → comutação → 1.

```lean
theorem the_verb_cycle {n : ℕ} (β : ℝ) (d : Fin n → ℝ)
    {i₀ : Fin n} (h0 : d i₀ = 0) :
    (conjJ ((Pi.single i₀ (1 : ℝ) : Fin n → ℝ), (Pi.single i₀ (1 : ℝ) : Fin n → ℝ))
      = ((Pi.single i₀ (1 : ℝ) : Fin n → ℝ), (Pi.single i₀ (1 : ℝ) : Fin n → ℝ)))
    ∧ (∀ t : ℝ, diagFlow β d t ((Pi.single i₀ (1 : ℝ) : Fin n → ℝ))
        = (Pi.single i₀ (1 : ℝ) : Fin n → ℝ))
    ∧ (observerProj d ((Pi.single i₀ (1 : ℝ) : Fin n → ℝ))
        = (Pi.single i₀ (1 : ℝ) : Fin n → ℝ))
    ∧ ((Pi.single i₀ (1 : ℝ) : Fin n → ℝ) ≠ 0) := …
```

**theorem** `TGLExt.the_nucleus` (proof elided · prova elidida)

> [KERNEL] ★★★ O NÚCLEO: as três estruturas ∧ a expressão geométrica ∧
>     o ciclo do verbo — em UM teorema. "1=1=VERDADEIRO é o núcleo
>     lógico-ontológico; a geometria é sua expressão relacional
>     observável."

```lean
theorem the_nucleus {n : ℕ} (β : ℝ) (d : Fin n → ℝ)
    {i₀ : Fin n} (h0 : d i₀ = 0) :
    (∀ p : (Fin n → ℝ) × (Fin n → ℝ),
        conjJ (conjJ p) = p ∧ pairEnergy (conjJ p) = pairEnergy p)
    ∧ (∀ x, observerProj d (observerProj d x) = observerProj d x)
    ∧ ((∃ i j, d i ≠ d j) ↔ (∃ A : Matrix (Fin n) (Fin n) ℝ,
        Matrix.diagonal d * A ≠ A * Matrix.diagonal d))
    ∧ ((∀ t : ℝ, diagFlow β d t ((Pi.single i₀ (1 : ℝ) : Fin n → ℝ))
          = (Pi.single i₀ (1 : ℝ) : Fin n → ℝ))
        ∧ ((Pi.single i₀ (1 : ℝ) : Fin n → ℝ) ≠ 0)) := …
```

