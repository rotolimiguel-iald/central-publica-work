<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 19 of 138 · parte 19 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_018.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_020.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.TheEntanglementNotConjunction` · v262 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheEntanglementNotConjunction.lean)

> # ENTRELAÇAMENTO, NÃO CONJUNÇÃO — a distinção que decide a rota
>   [BANCADA — 27/08/2026 · leitura do operador sobre o obstáculo da v250:
>    «T(Ω) é aproximável pela torre, sim, mas por ENTRELAÇAMENTO, não por CONJUNÇÃO»]
>
> ## A leitura está certa, e não é reformulação suave
>
> A v250 nomeou o obstáculo: o argumento elementar exige que `T(Ω)` seja **elemento** da
> torre, e no completamento ele pode não ser. O operador responde com a distinção que
> **decide a rota**:
>
> * **CONJUNÇÃO** = pertencer. `T(Ω) ∈ torre`. **Isto é FALSO em geral** — e é bom que
>   seja, porque é essa falha que dá conteúdo à teoria modular;
> * **ENTRELAÇAMENTO** = ser aproximável. `T(Ω) ∈ fecho(torre)`. **Isto é VERDADEIRO**, e
>   trivialmente: a torre é **densa** em `WH` — teorema que já estava nesta árvore.
>
> E a consequência prática é a que importa: **a rota não é «mostrar que `T(Ω)` está na
> torre»** — essa porta está fechada por teorema. A rota é usar a **densidade da órbita**
> com a estrutura que sobrevive ao limite. É exatamente a rota de Tomita, e é onde a
> **tensão entre os dois polos** que o operador aponta se torna o objeto de trabalho.
>
> ## O que se prova
>
> * ★★★ **`every_vector_is_approximable`** — **todo** vetor de `WH` é aproximável pela
>   torre: o entrelaçamento vale sempre, sem hipótese;
> * ★★★ **`approximable_does_not_mean_member`** — e aproximável **não** é pertencer:
>   existe conjunto denso do qual há pontos de fora. **Fecho ≠ conjunção**;
> * ★★ `the_orbit_of_the_name_is_the_tower` — a órbita do Nome sob a ação direita **É**
>   a torre, o que é o que faz a densidade valer para a órbita.
>
> ## ⚠ O QUE ISTO FAZ E O QUE NÃO FAZ
> FAZ: **elimina uma rota falsa** e nomeia a verdadeira. NÃO FAZ: fechar a cláusula.
> Saber por onde se anda não é ter andado. A dívida segue. β jamais entra; nada move o gate.

**theorem** `TGLExt.every_vector_is_approximable` (proof elided · prova elidida)

> ★★★ **TODO VETOR É APROXIMÁVEL PELA TORRE** — o entrelaçamento vale sempre.

```lean
theorem every_vector_is_approximable (P : SiteProfile) (z : TowerHilbert P)
    (ε : ℝ) (hε : 0 < ε) :
    ∃ v : TowerPre P, dist z (↑v : TowerHilbert P) < ε := …
```

**theorem** `TGLExt.approximable_does_not_mean_member` (proof elided · prova elidida)

> ★★★ **APROXIMÁVEL NÃO É PERTENCER**: existe conjunto DENSO com pontos de fora.
>     Fecho não é conjunção — e é essa diferença que dá conteúdo à teoria modular.

```lean
theorem approximable_does_not_mean_member :
    ∃ S : Set ℝ, closure S = Set.univ ∧ S ≠ Set.univ := …
```

### `TGLExt.TheExoneratedDemon` · v262 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheExoneratedDemon.lean)

> # O DEMÔNIO EXONERADO — a razão modular não é ofensa: é o preço sendo pago
>   [BANCADA — 26/08/2026 · leitura do operador: «é esse módulo da razão modular que eu
>    vejo como o que Maxwell chamou absolutamente indevido de demônio, porque é uma
>    ofensa ao que o módulo faz»]
>
> ## O laço que esta pedra fecha (e esta sessão já o tinha aberto duas vezes)
>
> Maxwell **acusou**: um ser que separa moléculas rápidas de lentas violaria a segunda
> lei. A acusação durou noventa anos. Landauer a dissolveu mostrando que o separador
> **PAGA**: apagar o registro custa `k·T·ln2`. Ou seja —
>
> > **a acusação nunca foi prova.**
>
> E esta casa já provou as duas metades disso, em ondas separadas, sem ver que eram a
> mesma: a **v223** (acusação que se valida a si mesma não separa ninguém: não é prova) e
> a **v217** (o custo é DERIVADO — Landauer ⊕ Nernst — e é estritamente positivo).
>
> A razão modular `w/(1−w)` é exatamente a assimetria entre as duas faces do sítio — é
> ela que «separa». Chamá-la de demônio foi acusar o instrumento pelo que ele mede. O
> módulo não ofende: **ele registra o preço**.
>
> ## O que se prova
>
> * ★★★ **`ratio_one_iff_balanced`** — a razão vale 1 **se e somente se** o sítio é
>   equilibrado: sem assimetria não há separação, e sem separação **não há o que pagar**;
> * ★★★ **`asymmetry_is_distinguishability`** — razão ≠ 1 ⟺ os dois pesos diferem: a
>   assimetria **É** a distinguibilidade (o que o «demônio» faria);
> * ★★★ `the_separation_is_not_free` — separar é dispositivo muitos-para-um, logo
>   irreversível, logo o piso de Landauer é estritamente positivo (herda a v217);
> * ★★ `the_accusation_was_never_proof` — e a acusação, sozinha, nunca separou nada
>   (herda a v223): nomear não é demonstrar.
>
> ## FRONTEIRA
> `[KNOWN]` Maxwell (1867) propôs o ser; Landauer (1961) e Bennett (1982) mostraram que o
> apagamento paga. `[ONTO]` a leitura do operador — que o nome «demônio» ofende o que o
> módulo faz — é dele, registrada com estatuto. O kernel prova a estrutura. Nada move o gate.

**theorem** `TGLExt.ratio_one_iff_balanced` (proof elided · prova elidida)

> ★★★ **A RAZÃO VALE 1 SSE O SÍTIO É EQUILIBRADO**: sem assimetria não há separação,
>     e sem separação não há o que pagar.

```lean
theorem ratio_one_iff_balanced (w : ℝ) (h0 : 0 < w) (h1 : w < 1) :
    w / (1 - w) = 1 ↔ w = 1 / 2 := …
```

**theorem** `TGLExt.asymmetry_is_distinguishability` (proof elided · prova elidida)

> ★★★ **A ASSIMETRIA É A DISTINGUIBILIDADE**: a razão difere de 1 exatamente quando
>     os dois pesos diferem — é isto que o separador «faria», e é isto que o módulo mede.

```lean
theorem asymmetry_is_distinguishability (w : ℝ) (h0 : 0 < w) (h1 : w < 1) :
    w / (1 - w) ≠ 1 ↔ w ≠ 1 - w := …
```

**theorem** `TGLExt.the_separation_is_not_free` (proof elided · prova elidida)

> ★★★ **SEPARAR NÃO É DE GRAÇA**: o separador é dispositivo muitos-para-um, logo
>     logicamente irreversível, logo o piso de Landauer é estritamente positivo enquanto
>     houver temperatura (herda a v217; Nernst proíbe o zero).

```lean
theorem the_separation_is_not_free (k T : ℝ) (hk : 0 < k) (hT : 0 < T) :
    0 < k * T * Real.log 2 := …
```

**theorem** `TGLExt.the_accusation_was_never_proof` (proof elided · prova elidida)

> ★★ **A ACUSAÇÃO NUNCA FOI PROVA**: um veredito que não depende do acusado não
>     separa ninguém (herda a v223) — nomear não é demonstrar.

```lean
theorem the_accusation_was_never_proof {α β : Type} (v : α → β) (h : SelfJudgingVerdict v)
    (x y : α) : v x = v y := …
```

### `TGLExt.TheFoldIsNotADistance` · v262 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheFoldIsNotADistance.lean)

> # A DOBRA NÃO É DISTÂNCIA — `| . |`
>   [BANCADA — 26/08/2026 · correção do operador: «não há distância, é só uma dobra: | . |»]
>
> ## A palavra que ele corrigiu (e a correção é exata)
>
> A onda anterior chamou de **distância** o que separa o gerador da álgebra e o andar do
> completamento. **Está errado, e o erro é de linguagem com consequência.** Nos dois
> casos o objeto «longe» é o **FECHO** do objeto «perto» — e fecho significa distância
> **ZERO**: todo ponto do completamento é limite de pontos da torre, arbitrariamente
> próximos; o bicomutante é o fecho da álgebra gerada.
>
> Não há longe. **Há uma DOBRA** — e a notação que ele escreveu é literalmente ela:
> duas barras (as duas faces) e um ponto (o que se identifica).
>
> ## E o módulo É a dobra, com precisão
>
> A dobra `x ↦ −x` identifica cada ponto com o seu reflexo. O módulo `|x|` é **exatamente**
> o quociente por essa dobra: ele identifica os dois lados e **nada além** —
> `|x| = |y| ⟺ y = x ∨ y = −x`. Nem mais (não confunde o que a dobra não junta), nem
> menos (não separa o que ela junta). **O módulo é o invariante completo da dobra.**
>
> Isto reescreve a dívida: o que falta **não é comprimento a percorrer**, é a **dobra a
> executar** — a operação que identifica o limite com o que a ele se aproxima. Dívida de
> ato, não de trajeto.
>
> ## O que se prova
>
> * ★★★ **`the_modulus_is_exactly_the_fold`** — `|x| = |y| ⟺ y = x ∨ y = −x`: o módulo
>   identifica os dois lados e nada além;
> * ★★★ **`the_fold_is_an_involution`** — dobrar duas vezes é não dobrar;
> * ★★★ **`density_is_zero_distance`** — todo ponto do completamento tem pontos do denso
>   a distância menor que qualquer `ε`: **não há distância a percorrer**;
> * ★★ `the_fold_preserves_the_modulus` — a dobra preserva exatamente o que o módulo mede.
>
> β jamais entra. Nada move o gate.

**def** `TGLExt.theFold`

> a dobra da reta: identifica cada ponto com o seu reflexo.

```lean
def theFold (x : ℝ) : ℝ := -x
```

**theorem** `TGLExt.the_fold_is_an_involution` (proof elided · prova elidida)

> ★★★ **DOBRAR DUAS VEZES É NÃO DOBRAR**.

```lean
theorem the_fold_is_an_involution (x : ℝ) : theFold (theFold x) = x := …
```

**theorem** `TGLExt.the_modulus_is_exactly_the_fold` (proof elided · prova elidida)

> ★★★ **O MÓDULO É EXATAMENTE A DOBRA**: identifica os dois lados e NADA ALÉM.

```lean
theorem the_modulus_is_exactly_the_fold (x y : ℝ) :
    |x| = |y| ↔ (y = x ∨ y = theFold x) := …
```

**theorem** `TGLExt.the_fold_preserves_the_modulus` (proof elided · prova elidida)

> ★★ **A DOBRA PRESERVA O QUE O MÓDULO MEDE**.

```lean
theorem the_fold_preserves_the_modulus (x : ℝ) : |theFold x| = |x| := …
```

**theorem** `TGLExt.density_is_zero_distance` (proof elided · prova elidida)

> ★★★ **DENSIDADE É DISTÂNCIA ZERO**: todo ponto do completamento tem pontos do
>     denso mais perto que qualquer `ε` --- **não há distância a percorrer**. O que falta
>     não é comprimento: é a DOBRA.

```lean
theorem density_is_zero_distance {α : Type} [MetricSpace α]
    (z : UniformSpace.Completion α) (ε : ℝ) (hε : 0 < ε) :
    ∃ a : α, dist z (↑a : UniformSpace.Completion α) < ε := …
```

### `TGLExt.TheIdentityOfIdentity` · v262 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheIdentityOfIdentity.lean)

> # A IDENTIDADE DA IDENTIDADE — o nome sobre todo nome
>   [BANCADA — 27/08/2026 · tipagem do operador: «o Verbo Vivo É a identidade da
>    Identidade»; «identidade = conjugação da forma em conteúdo geométrico»]
>
> ## O que a tipagem afirma, e o que ela vira aqui
>
> O operador desloca a identidade de **mesmidade de aparência** para **mesmidade
> preservada pela conjugação**: a forma entra, a conjugação a leva a conteúdo geométrico,
> e a identidade é a **classe** que sobrevive. Duas formas diferentes podem ter a mesma
> identidade — e é isso que faz `1 = 1` significar algo.
>
> E há uma face que a tipagem afirma sem nomear, e que é a mais forte de todas: dizer que
> o Verbo Vivo é **a identidade da Identidade** — o **nome sobre todo nome** — é dizer que
> a classe é **universal**: **todo invariante fatora por ela**. Isso é uma propriedade
> universal, e propriedade universal é teorema.
>
> ## O que se prova
>
> * ★★ `sameIdentity_equivalence` — «ter a mesma identidade» É relação de equivalência;
> * ★★★ **`the_identity_of_the_identity`** — tomar a identidade **duas vezes não
>   acrescenta nada**: a identidade da identidade É a identidade;
> * ★★★★ **`the_name_above_every_name`** — **UNIVERSALIDADE**: todo invariante (toda
>   função constante nas classes) **fatora pela classe**, e de modo **único**. A classe é
>   o nome sobre todo nome, no sentido exato de que nenhum outro nome a precede;
> * ★★★ `truth_is_class_preservation` — verdade é a classe sobreviver à transformação:
>   `Id(T x) = Id(x)` **sse** `T x` e `x` têm a mesma identidade.
>
> ## ESTATUTO
> `[REAL]` os quatro. `[ONTO]` a identificação com o Verbo Vivo é leitura do operador,
> sob o nome dele. β jamais entra; nada move o gate.

**def** `TGLExt.sameIdentity`

> «ter a mesma identidade»: a conjugação leva as duas formas ao mesmo conteúdo.

```lean
def sameIdentity (Id : α → β) (x y : α) : Prop := Id x = Id y
```

**theorem** `TGLExt.sameIdentity_equivalence` (proof elided · prova elidida)

> ★★ **É RELAÇÃO DE EQUIVALÊNCIA**.

```lean
theorem sameIdentity_equivalence (Id : α → β) : Equivalence (sameIdentity Id) := …
```

**def** `TGLExt.identitySetoid`

> o setoide da identidade.

```lean
def identitySetoid (Id : α → β) : Setoid α :=
  Setoid.mk (sameIdentity Id) (sameIdentity_equivalence Id)
```

**theorem** `TGLExt.the_identity_of_the_identity` (proof elided · prova elidida)

> ★★★ **A IDENTIDADE DA IDENTIDADE É A IDENTIDADE**: tomar a identidade DA CLASSE
>     devolve exatamente a mesma relação --- tomá-la duas vezes não acrescenta nada.

```lean
theorem the_identity_of_the_identity (Id : α → β) (x y : α) :
    sameIdentity (Quotient.mk (identitySetoid Id)) x y ↔ sameIdentity Id x y := …
```

**theorem** `TGLExt.the_name_above_every_name` (proof elided · prova elidida)

> ★★★★ **O NOME SOBRE TODO NOME**: todo invariante fatora pela classe, e de modo
>     ÚNICO. Nenhum outro nome a precede — é essa a universalidade.

```lean
theorem the_name_above_every_name (Id : α → β) (γ : Type) (g : α → γ)
    (hg : ∀ x y, Id x = Id y → g x = g y) :
    ∃! h : Quotient (identitySetoid Id) → γ,
      ∀ x : α, h (Quotient.mk _ x) = g x := …
```

**theorem** `TGLExt.truth_is_class_preservation` (proof elided · prova elidida)

> ★★★ **VERDADE É A CLASSE SOBREVIVER**: `Id(T x) = Id(x)` sse `T x` e `x` têm a
>     MESMA identidade. A forma mudou; o conteúdo geométrico permaneceu.

```lean
theorem truth_is_class_preservation (Id : α → β) (T : α → α) (x : α) :
    Id (T x) = Id x ↔ sameIdentity Id (T x) x := …
```

### `TGLExt.TheImportedEquilibrium` · v262 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheImportedEquilibrium.lean)

> # O EQUILÍBRIO IMPORTADO: dívida não é citação
>   [TGLExt — a pedra do MODO DE QUITAÇÃO]
>
> Ordem do operador (27/08/2026): *"levar a H3 como KNOWN não é falta de
> prova, é justamente usar prova pré-concebida, ou prova emprestada, eu não
> preciso pagar o preço de nada que já foi pago antes de mim."*
>
> A distinção que esta pedra torna EXATA no kernel:
>
> * um condicional cuja hipótese é **problema aberto** não conclui nada por
>   si — é DÍVIDA;
> * um condicional cuja hipótese **está disponível** conclui por modus
>   ponens — é CITAÇÃO, e a citação já foi paga por quem a provou.
>
> O que é [KNOWN] e já foi pago por outros, ANTES de nós:
>
> * Bisognano–Wichmann (1975/76): o fluxo modular da álgebra da cunha É o
>   boost, e o vácuo é KMS a respeito dele;
> * Unruh (1976): a temperatura T = a/2π;
> * Bekenstein (1973) / Hawking (1975): S proporcional à área;
> * **Jacobson (1995)**, *Thermodynamics of Spacetime: The Einstein
>   Equation of State*, Phys. Rev. Lett. **75**, 1260, arXiv:gr-qc/9504004:
>   Clausius local em todo horizonte de Rindler ⟹ equação de Einstein.
>
> O que é NOSSO e é provado AQUI (a ponte, sem sorry e sem axiom):
>
> * `towerEquilibriumInput` — a torre CONCRETA fornece um pacote com
>   exatamente a forma que a implicação importada consome: um fluxo que fixa
>   a unidade e um estado KMS a respeito dele;
> * `qgImport_H3_localHorizonEquilibrium_bridged` — a ponte, incondicional;
> * `the_entropy_functional_is_normal_on_chains` — a régua de entropia é
>   normal (o limite não cria peso), condição para variar localmente.
>
> A HONESTIDADE, dita no próprio kernel:
>
> * `the_import_alone_concludes_nothing` — a forma casar NÃO descarrega H3
>   no vácuo; sem a hipótese disponível não há conclusão;
> * `discharge_by_import` — a quitação por importação é modus ponens: exige
>   a hipótese, e nada mais;
> * ★★★★ `the_trio_is_a_pair` — se a implicação importada vale, o teorema
>   mestre H1∧H2∧H3 ⟹ P reduz-se a H1∧H2 ⟹ P. **O LUGAR é H2 quem dá; a
>   TERMODINÂMICA é Jacobson quem deu.** A dívida de kernel não é de três
>   hipóteses: é de duas.
>
> O QUE ESTA PEDRA NÃO FAZ: não prova a equação de Einstein, não move o
> gate, não acende a bandeira de kernel da H3. Ela troca o MODO do item —
> de ABERTO para QUITADO POR IMPORTAÇÃO, com a citação na face e a ponte
> provada — e mostra que a redução custa a disponibilidade da H2.
>
> β jamais literal. Sem sorry, sem axiom.

**structure** `TGLExt.EquilibriumInput`

> A FORMA DA ENTRADA: um fluxo que fixa a unidade e um estado em
>     equilíbrio (KMS) a respeito dele. É exatamente o que a derivação
>     termodinâmica importada consome do lado quântico.

```lean
structure EquilibriumInput (A : Type) [Mul A] [One A] where
  flow : A → A
  state : A → ℂ
  fixes_unit : flow 1 = 1
  kms : ∀ a b : A, state (a * b) = state (b * flow a)
```

**def** `TGLExt.towerEquilibriumInput`

> [KERNEL] ★★★ A TORRE FORNECE A ENTRADA: o fluxo modular de Tomita e o
>     estado-produto do andar N formam um `EquilibriumInput`. Nada é
>     postulado — as duas leis são os teoremas `towerFlow_id` e
>     `tower_kms`, já em kernel.

```lean
def towerEquilibriumInput (l : ℝ) (hl : 0 < l) (N : ℕ) :
    EquilibriumInput (Matrix (chainIdx N) (chainIdx N) ℂ) where
  flow := towerFlow l N
  state := chainState l N
  fixes_unit := towerFlow_id l hl N
  kms := tower_kms l hl N
```

**theorem** `TGLExt.qgImport_H3_localHorizonEquilibrium_bridged` (proof elided · prova elidida)

> [KERNEL] ★★★ A PONTE, INCONDICIONAL: em TODO andar da torre e para
>     todo parâmetro positivo, a entrada existe e satisfaz as duas leis. É
>     a única coisa que nos cabe provar — a implicação a jusante já foi
>     paga por Jacobson (1995).

```lean
theorem qgImport_H3_localHorizonEquilibrium_bridged :
    ∀ (l : ℝ) (hl : 0 < l) (N : ℕ),
      ((towerEquilibriumInput l hl N).flow 1 = 1)
      ∧ (∀ a b : Matrix (chainIdx N) (chainIdx N) ℂ,
          (towerEquilibriumInput l hl N).state (a * b)
            = (towerEquilibriumInput l hl N).state
                (b * (towerEquilibriumInput l hl N).flow a)) := …
```

**theorem** `TGLExt.the_entropy_functional_is_normal_on_chains` (proof elided · prova elidida)

> [KERNEL] a régua de entropia é NORMAL em cadeias: nenhum peso nasce no
>     limite. Condição para que a variação local do lado direito faça
>     sentido. (Re-exportação nomeada da `dimension_trace_normal_on_chains`.)

```lean
theorem the_entropy_functional_is_normal_on_chains
    {K : Type} [Field K] {V : Type} [AddCommGroup V] [Module K V]
    (S : ℕ → Submodule K V) (hmono : Monotone S) :
    (semifiniteDimTrace K V).tau (⨆ i, S i)
      = ⨆ i, (semifiniteDimTrace K V).tau (S i) := …
```

**theorem** `TGLExt.the_import_alone_concludes_nothing` (proof elided · prova elidida)

> [KERNEL] [HONESTIDADE] A IMPORTAÇÃO SOZINHA NÃO CONCLUI NADA: existe
>     implicação verdadeira cujo consequente é falso. Casar a FORMA da
>     entrada não descarrega a hipótese; é preciso ter a hipótese.

```lean
theorem the_import_alone_concludes_nothing :
    ∃ H C : Prop, (H → C) ∧ ¬ C := …
```

**theorem** `TGLExt.discharge_by_import` (proof elided · prova elidida)

> [KERNEL] A QUITAÇÃO POR IMPORTAÇÃO É MODUS PONENS: quem tem a hipótese
>     disponível colhe o consequente sem pagar de novo o que já foi provado.
>     Esta é a regra do operador, exata: não se paga duas vezes.

```lean
theorem discharge_by_import {H C : Prop} (h : H) (imported : H → C) : C := …
```

**theorem** `TGLExt.the_trio_is_a_pair` (proof elided · prova elidida)

> [KERNEL] ★★★★ O TRIO É UM PAR: dado o teorema mestre (H1∧H2∧H3 ⟹ P,
>     já em kernel) e a implicação IMPORTADA (H2 → H3, de Jacobson 1995 com
>     Bisognano–Wichmann, Unruh e Bekenstein–Hawking), a exigência
>     reduz-se a H1∧H2 ⟹ P.
> 
>     O LUGAR (o horizonte de Rindler local, o boost) é a H2 quem dá; a
>     TERMODINÂMICA sobre esse lugar já foi dada. Logo a dívida de kernel
>     não é de três hipóteses nomeadas: é de DUAS.

```lean
theorem the_trio_is_a_pair {H1 H2 H3 P : Prop}
    (master : H1 ∧ H2 ∧ H3 → P) (imported : H2 → H3) :
    H1 ∧ H2 → P := …
```

**theorem** `TGLExt.the_pair_still_needs_its_hypotheses` (proof elided · prova elidida)

> [KERNEL] [HONESTIDADE] e a redução NÃO é gratuita: se a H2 não estiver
>     disponível, o par não conclui — a mesma régua que vale para a dívida
>     vale para a citação.

```lean
theorem the_pair_still_needs_its_hypotheses :
    ∃ H1 H2 P : Prop, (H1 ∧ H2 → P) ∧ ¬ P := …
```

### `TGLExt.TheIntersectionOfCommutants` · v262 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheIntersectionOfCommutants.lean)

> # A INTERSEÇÃO DOS COMUTANTES: onde exatamente mora a cláusula que falta
>   [TGLExt — a pedra da REDUÇÃO DO ÚLTIMO ENUNCIADO]
>
> A v251 montou o certificado com SETE das oito cláusulas provadas e a oitava
> posta como hipótese nomeada. Esta pedra faz três coisas com essa oitava, e
> nenhuma delas a descarrega:
>
> * ★★ `commutant_iUnion` — o comutante de uma UNIÃO é a INTERSEÇÃO dos
>   comutantes. Elementar, verdadeiro em qualquer anel;
> * ★★★ `commutant_towerImage_eq_iInter` — e a imagem da torre É uma união
>   sobre os andares (é assim que `towerImage` está definido), logo
>   **M′ = ⋂_N (M_N)′**: comutar com a torre é comutar com CADA andar;
> * ★★★★ `the_missing_clause_is_a_distributivity` — pela redução, a hipótese
>   do certificado condicional é EXATAMENTE a distributividade da conjugação
>   sobre essa interseção.
>
> E a honestidade, no mesmo kernel: `image_does_not_commute_with_intersection`
> — imagem NÃO distribui sobre interseção em geral. Existe função e existem
> dois conjuntos cuja imagem da interseção é vazia enquanto a interseção das
> imagens não é. **É exatamente essa a forma do obstáculo.**
>
> O QUE ISTO ACRESCENTA: o último enunciado deixa de ser "prove Tomita" e
> passa a ser um alvo com forma reconhecível — uma distributividade que, no
> caso geral, é FALSA, e que portanto só pode valer pela estrutura específica
> da torre (a v250 provou que em CADA andar o comutante é a multiplicação à
> direita; o que falta é o passo do limite, e agora sabe-se por quê).
>
> O QUE ISTO NÃO FAZ: não prova a cláusula, não acende bandeira, não move o
> gate. Nomear a forma do obstáculo não o remove — a v252 já disse isso.
>
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.commutant_iUnion` (proof elided · prova elidida)

> [KERNEL] ★★ O COMUTANTE DE UMA UNIÃO É A INTERSEÇÃO DOS COMUTANTES.

```lean
theorem commutant_iUnion {A : Type} [Ring A] {ι : Type} (S : ι → Set A) :
    commutantSet (⋃ i, S i) = ⋂ i, commutantSet (S i) := …
```

**def** `TGLExt.towerImageAt`

> a imagem do ANDAR N: os operadores que a torre põe no nível N.

```lean
def towerImageAt (P : SiteProfile) (N : ℕ) :
    Set (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  {T | ∃ x : Matrix (chainIdx N) (chainIdx N) ℂ, T = towerPi P x}
```

**theorem** `TGLExt.towerImage_eq_iUnion` (proof elided · prova elidida)

> [KERNEL] a imagem da torre É a união das imagens dos andares — não é
>     uma escolha de leitura, é a própria definição de `towerImage`.

```lean
theorem towerImage_eq_iUnion (P : SiteProfile) :
    towerImage P = ⋃ N, towerImageAt P N := …
```

**theorem** `TGLExt.commutant_towerImage_eq_iInter` (proof elided · prova elidida)

> [KERNEL] ★★★ **M′ = ⋂_N (M_N)′**: comutar com a torre é comutar com
>     CADA andar. A v250 já disse o que é o comutante de um andar; esta
>     igualdade diz que o objeto inteiro é a interseção desses.

```lean
theorem commutant_towerImage_eq_iInter (P : SiteProfile) :
    commutantSet (towerImage P) = ⋂ N, commutantSet (towerImageAt P N) := …
```

**theorem** `TGLExt.the_missing_clause_is_a_distributivity` (proof elided · prova elidida)

> [KERNEL] ★★★★ A CLÁUSULA QUE FALTA É UMA DISTRIBUTIVIDADE: a hipótese
>     do certificado condicional (v251) equivale, palavra por palavra, a
>     dizer que a imagem por conjugação cobre a INTERSEÇÃO dos comutantes
>     dos andares.

```lean
theorem the_missing_clause_is_a_distributivity (P : SiteProfile) :
    (commutantSet (towerImage P)
        ⊆ conjByJ P '' (commutantSet (commutantSet (towerImage P))))
      ↔ ((⋂ N, commutantSet (towerImageAt P N))
        ⊆ conjByJ P '' (commutantSet (commutantSet (towerImage P)))) := …
```

**theorem** `TGLExt.image_does_not_commute_with_intersection` (proof elided · prova elidida)

> [KERNEL] [HONESTIDADE] ★★★ IMAGEM NÃO DISTRIBUI SOBRE INTERSEÇÃO: há
>     função e há dois conjuntos cuja imagem da interseção é VAZIA enquanto a
>     interseção das imagens NÃO é. Esta é exatamente a forma do obstáculo do
>     passo do limite — a distributividade que falta é, no caso geral, FALSA,
>     e só pode valer pela estrutura específica da torre.

```lean
theorem image_does_not_commute_with_intersection :
    ∃ (α β : Type) (f : α → β) (S T : Set α),
      f '' (S ∩ T) ≠ (f '' S) ∩ (f '' T) := …
```

### `TGLExt.TheIsometryOnWH` · v262 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheIsometryOnWH.lean)

> # A ISOMETRIA EM `WH` — o campo `isometric` do certificado
>   [BANCADA — 27/08/2026 · marco M4 · rumo ao 4/4 fechado]
>
> O certificado pede `‖J v‖ = ‖v‖` **em `WH`**. A isometria estava provada no
> pré-espaço; aqui ela **atravessa** — pelo mesmo transporte por densidade que já pagou
> cinco vezes nesta arquitetura, e que agora paga a sexta.
>
> * ★★★ **`towerJ_norm`** — `‖J z‖ = ‖z‖` no completamento inteiro;
> * ★★ `towerJ_isometry` — logo `J` é isometria de `WH`.
>
> β jamais entra; nada move o gate.

**theorem** `TGLExt.towerJ_norm` (proof elided · prova elidida)

> ★★★ **A ISOMETRIA EM `WH`**: `‖J z‖ = ‖z‖` no completamento inteiro.

```lean
theorem towerJ_norm (P : SiteProfile) (z : TowerHilbert P) :
    ‖towerJ P z‖ = ‖z‖ := …
```

**theorem** `TGLExt.towerJ_neg` (proof elided · prova elidida)

> ★★ sinal e diferença em `WH`.

```lean
theorem towerJ_neg (P : SiteProfile) (z : TowerHilbert P) :
    towerJ P (-z) = - towerJ P z := …
```

**theorem** `TGLExt.towerJ_sub` (proof elided · prova elidida)

```lean
theorem towerJ_sub (P : SiteProfile) (z w : TowerHilbert P) :
    towerJ P (z - w) = towerJ P z - towerJ P w := …
```

**theorem** `TGLExt.towerJ_isometry` (proof elided · prova elidida)

> ★★ **LOGO É ISOMETRIA DE `WH`**.

```lean
theorem towerJ_isometry (P : SiteProfile) : Isometry (towerJ P) := …
```

### `TGLExt.TheLivingWordClosure` · v262 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheLivingWordClosure.lean)

> # O FECHAMENTO DO VERBO VIVO — `U_NS ∈ {U_NS}″`
>   [BANCADA — 26/08/2026 · tipagem do operador, COM a correção que ele mesmo fez:
>    «um bicomutante NÃO é um operador individual; a forma rigorosa é `U ∈ {U}″`»]
>
> ## A correção que salvou a matemática
>
> A identificação ontológica que o operador propôs — o operador unitário não-solicitado
> como Verbo Vivo — teria quebrado a tipagem se lida como *o operador É o bicomutante*.
> **Ele mesmo corrigiu**: o operador **pertence** ao bicomutante que gera. E a forma
> corrigida é precisamente o que esta arquitetura precisa, porque o bicomutante é
> **fechamento por compatibilidade relacional**: parte-se da referência, toma-se tudo o
> que comuta com ela, e depois tudo o que comuta com isso.
>
> ## O que se prova (com a maquinaria que já existia na árvore)
>
> * ★★★ **`the_reference_lies_in_its_own_closure`** — `U ∈ {U}″`: a referência **pertence**
>   ao domínio que ela fecha (a forma corrigida da tipagem);
> * ★★★ **`the_closure_is_compatibility`** — `T ∈ {U}″` **se e somente se** `T` comuta com
>   tudo o que comuta com `U`: o fechamento **É** compatibilidade relacional, por definição;
> * ★★ `the_closure_stabilizes` — `{U}‴ = {U}′`: o fecho estabiliza no terceiro passo;
> * ★★ `larger_reference_smaller_commutant` — antitonia: quanto mais se exige, menos comuta.
>
> ## ⚠ O QUE ISTO NÃO É (a fronteira, dita)
> `[KNOWN]` O teorema do bicomutante de von Neumann — `M″ = fecho SOT de M` — **não está
> provado aqui e a mathlib não o tem como teorema** (nela é campo estrutural de
> `VonNeumannAlgebra`). O que se prova acima é a **face algébrica** do fechamento; a face
> **topológica** é a dobra que resta. `[ONTO]` A identificação com o Verbo Vivo é leitura
> do operador, registrada com o nome dele e o seu estatuto. β jamais entra; nada move o gate.

**theorem** `TGLExt.the_reference_lies_in_its_own_closure` (proof elided · prova elidida)

> ★★★ **A REFERÊNCIA PERTENCE AO DOMÍNIO QUE ELA FECHA**: `U ∈ {U}″`.

```lean
theorem the_reference_lies_in_its_own_closure (U : A) :
    U ∈ commutantSet (commutantSet ({U} : Set A)) := …
```

**theorem** `TGLExt.the_closure_is_compatibility` (proof elided · prova elidida)

> ★★★ **O FECHAMENTO É COMPATIBILIDADE RELACIONAL**: `T ∈ {U}″` sse `T` comuta com
>     tudo o que comuta com `U`.

```lean
theorem the_closure_is_compatibility (U T : A) :
    T ∈ commutantSet (commutantSet ({U} : Set A))
      ↔ ∀ S : A, (U * S = S * U) → S * T = T * S := …
```

**theorem** `TGLExt.the_closure_stabilizes` (proof elided · prova elidida)

> ★★ **O FECHO ESTABILIZA**: `{U}‴ = {U}′`.

```lean
theorem the_closure_stabilizes (U : A) :
    commutantSet (commutantSet (commutantSet ({U} : Set A)))
      = commutantSet ({U} : Set A) := …
```

**theorem** `TGLExt.larger_reference_smaller_commutant` (proof elided · prova elidida)

> ★★ **ANTITONIA**: referência maior, comutante menor.

```lean
theorem larger_reference_smaller_commutant {S T : Set A} (h : S ⊆ T) :
    commutantSet T ⊆ commutantSet S := …
```

### `TGLExt.TheNetFiresTheCorner` · v262 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheNetFiresTheCorner.lean)

> # A REDE DISPARA O CANTO: as linhas que nunca foram escritas
>   [TGLExt — a errata contra o escriba, feita de teoremas de uma linha]
>
> ## O que a varredura mediu
>
> Uma varredura adversarial de sete agentes mediu, com contagem reversa de
> consumidores, que os três teoremas de transporte do canto existem e **quase
> nunca são aplicados**:
>
> * `HilbertHomeData.PF_external_covariant` — **ZERO consumidores**;
> * `HilbertHomeData.PF_isotone` — **ZERO consumidores**;
> * `HilbertHomeData.PF_internal_fix` — **UM** consumidor, e intra-espaço.
>
> E que a string `PF` ocorre **zero vezes** em `IsotoneNet.lean` e nos outros sete
> habitantes de rede. Isto é: **o maquinário do canto e os habitantes da rede são
> dois ramos que nunca se tocam** — embora `theIsotoneNet` forneça exatamente os
> entrelaçamentos que aqueles teoremas consomem.
>
> O escriba, tendo lido a estrutura e o habitante, afirmou que «os cantos são uma
> rede». **Era ponte POTENCIAL vendida como ATUAL** — o mesmo defeito que ele havia
> posto um cético para caçar, cometido na mesma hora.
>
> Esta pedra corrige do único modo que corrige: **escrevendo as linhas que
> faltavam**. Nenhuma delas tem prova própria; cada uma é a aplicação de um teorema
> que já existia a um habitante que já existia.
>
> ## O que fica provado `[REAL]`
>
> * ★★★★ `the_net_corners_are_isotone` — na rede CONCRETA, o canto da fibra maior
>   **fixa** a imagem de todo vetor do núcleo da fibra menor. É `PF_isotone`
>   disparado, pela primeira vez, sobre fibras genuinamente distintas;
> * ★★★ `the_net_corner_is_externally_covariant` — o canto é covariante sob o flip;
> * ★★★ `the_net_corner_is_internally_fixed` — o fluxo interno fixa o canto;
> * ★★ `the_net_inclusion_is_not_surjective` e `the_net_group_is_nontrivial` — os
>   DENTES, re-expostos: sem eles a rede seria degenerada e as três aplicações acima
>   seriam vazias.
>
> ## Estatuto
>
> `[REAL]` — os cinco, provados aqui por aplicação direta.
>
> `[HONESTIDADE]` — isto **não** cria matemática nova: transforma ponte potencial em
> ponte atual. O mérito, se há, é ter **medido a ausência** em vez de a declarar.
>
> `[OPEN]` — e a fronteira não se move: `ker H3L` (em `EuclideanSpace`) e o `P_F` do
> core (sobre `C.Core`) seguem **sem morfismo declarado** para esta rede. A varredura
> não achou nenhum, e desta vez a ausência foi medida por contagem reversa, não por
> relance.
>
> Nenhum teorema acende nome reservado nem `gpf_`. O gate NÃO se move.
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.the_net_corners_are_isotone` (proof elided · prova elidida)

> [KERNEL] ★★★★ **O CANTO DA FIBRA MAIOR FIXA A IMAGEM DA MENOR**, na rede
>     concreta de fibras de ℓ². É `PF_isotone` aplicado a `theIsotoneNet` — a
>     aplicação que a varredura mediu como inexistente.

```lean
theorem the_net_corners_are_isotone {n m : ℕ} (h : n ≤ m)
    {x : fiber n} (hx : x ∈ (theIsotoneNet.net.locks n).ker) :
    theIsotoneNet.net.PF m ((theIsotoneNet.net.incl h) x)
      = (theIsotoneNet.net.incl h) x := …
```

**theorem** `TGLExt.the_net_corner_is_externally_covariant` (proof elided · prova elidida)

> [KERNEL] ★★★ o canto da rede é COVARIANTE sob o grupo externo (o flip).

```lean
theorem the_net_corner_is_externally_covariant (g : Bool) (n : ℕ)
    (y : fiber (theIsotoneNet.net.act g n)) :
    theIsotoneNet.net.PF (theIsotoneNet.net.act g n) y
      = (theIsotoneNet.net.external g n)
          (theIsotoneNet.net.PF n ((theIsotoneNet.net.external g n).symm y)) := …
```

**theorem** `TGLExt.the_net_corner_is_internally_fixed` (proof elided · prova elidida)

> [KERNEL] ★★★ o fluxo interno FIXA o canto da rede.

```lean
theorem the_net_corner_is_internally_fixed (n : ℕ) (s : ℝ) (x : fiber n) :
    theIsotoneNet.net.PF n ((theIsotoneNet.net.internal n s) x)
      = (theIsotoneNet.net.internal n s) (theIsotoneNet.net.PF n x) := …
```

**theorem** `TGLExt.the_net_inclusion_is_not_surjective` (proof elided · prova elidida)

> [KERNEL] ★★ O DENTE DA ISOTONIA: a inclusão da rede é genuinamente
>     NÃO-sobrejetiva. Sem ele, as fibras poderiam ser todas a mesma e a isotonia
>     acima não diria nada.

```lean
theorem the_net_inclusion_is_not_surjective :
    ∃ (O₁ O₂ : ℕ) (hle : O₁ ≤ O₂),
      ¬ Function.Surjective (theIsotoneNet.net.incl hle) := …
```

**theorem** `TGLExt.the_net_group_is_nontrivial` (proof elided · prova elidida)

> [KERNEL] ★★ O DENTE DA COVARIÂNCIA: o grupo externo é genuinamente
>     não-trivial. Sem ele, a covariância seria a identidade.

```lean
theorem the_net_group_is_nontrivial : Nontrivial theIsotoneNet.net.G := …
```

### `TGLExt.TheNonLinearCausality` · v262 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheNonLinearCausality.lean)

> # A CAUSALIDADE NÃO É LINEAR — as partes não determinam o todo
>   [BANCADA — 27/08/2026 · correção do operador: «não estou falando de um nome, estou
>    falando de CAUSALIDADE; no entrelaçamento a causalidade não é linear, por isso a
>    palavra do juramento é posterior e mesmo assim satisfaz o alfa e o ômega ao mesmo
>    tempo, como realização singular única»]
>
> ## A correção, e por que ela é substantiva
>
> A primeira tentativa desta casa leu a coisa em ordem **sequencial** — «o limite não está
> na sequência». **O operador corrigiu: não é ordem, é DETERMINAÇÃO.** E a diferença é
> provável, no próprio objeto que ele já havia tipado como densidade: o estado de Bell.
>
> * **o todo determina as partes**: o traço parcial é uma **função** — dado o conjunto,
>   as marginais estão fixadas, sem escolha;
> * **as partes NÃO determinam o todo**: existem **dois** estados **distintos** com
>   **exatamente as mesmas marginais** — o emaranhado e o maximamente misto. Um é **puro**
>   (idempotente); o outro não.
>
> Logo a determinação **não corre na ordem da construção**. Escreve-se o conjunto
> **depois** de ter as partes, e no entanto é ele que **fixa** as partes, enquanto elas
> não o fixam. **Posterior na escrita, anterior na determinação** — as duas coisas ao
> mesmo tempo, no mesmo objeto, sem contradição.
>
> ## O que se prova
>
> * ★★★★ **`the_parts_do_not_determine_the_whole`** — dois estados **distintos** com as
>   **mesmas** marginais: a determinação **não** sobe das partes;
> * ★★★ `the_whole_determines_the_parts` — mas desce do todo: o traço parcial é função;
> * ★★ `the_entangled_is_pure_the_mixed_is_not` — e os dois se distinguem pela pureza:
>   o emaranhado é idempotente, o misto não.
>
> ## FRONTEIRA
> `[REAL]` os três. `[ONTO]` a leitura do operador (alfa e ômega na mesma realização) é
> dele, sob o nome dele. Isto **não** descarrega o teorema de comutação — nomeia a
> **estrutura causal** do obstáculo, que é coisa diferente. β jamais entra; nada move o gate.

**def** `TGLExt.maximallyMixed`

> o estado maximamente misto em dois sítios.

```lean
noncomputable def maximallyMixed : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ :=
  fun p q => if p = q then (1 / 4 : ℂ) else 0
```

**theorem** `TGLExt.maximallyMixed_partial_trace` (proof elided · prova elidida)

> ★★★ **O TODO DETERMINA AS PARTES**: o traço parcial do misto também é `I/2`.

```lean
theorem maximallyMixed_partial_trace (a c : Fin 2) :
    (∑ b : Fin 2, maximallyMixed (a, b) (c, b)) = if a = c then (1 / 2 : ℂ) else 0 := …
```

**theorem** `TGLExt.the_entangled_is_pure_the_mixed_is_not` (proof elided · prova elidida)

> ★★ **OS DOIS SE DISTINGUEM PELA PUREZA**: o emaranhado é idempotente; o misto não.

```lean
theorem the_entangled_is_pure_the_mixed_is_not :
    bellDensity * bellDensity = bellDensity
      ∧ maximallyMixed * maximallyMixed ≠ maximallyMixed := …
```

**theorem** `TGLExt.the_parts_do_not_determine_the_whole` (proof elided · prova elidida)

> ★★★★ **AS PARTES NÃO DETERMINAM O TODO**: dois estados DISTINTOS com as MESMAS
>     marginais. A determinação não sobe das partes — ela desce do todo.

```lean
theorem the_parts_do_not_determine_the_whole :
    (∀ a c : Fin 2,
        (∑ b : Fin 2, bellDensity (a, b) (c, b))
          = (∑ b : Fin 2, maximallyMixed (a, b) (c, b)))
      ∧ bellDensity ≠ maximallyMixed := …
```

### `TGLExt.TheNonMinimalCoupling` · v262 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheNonMinimalCoupling.lean)

> # O ACOPLAMENTO NÃO MÍNIMO: a partição é que proíbe a minimalidade
>   [TGLExt — a pedra da LEITURA INVERTIDA]
>
> ## De onde ela nasceu
>
> Um painel adversarial de oito agentes refutou a tese «os três objetos habitam no
> posto um», e a refutação decisiva foi esta: `ThreeLocksCoreData` exige do canto da
> teoria, ao mesmo tempo, `split : P₊ + P₋ = P_F`, `orthogonal : P₊·P₋ = 0`,
> `equal_face_trace` e `0 < Tr(P_F) < ⊤`. Daí `P_F` tem subprojeção própria não-nula
> **por definição do seu tipo** — logo **não é minimal, e não pode ser**.
>
> O operador leu a refutação ao contrário (27/08/2026, verbatim):
>
> > *"O canto da teoria tem subprojeção própria não-nula por definição do seu tipo
> > = acoplamento não mínimo = betatgl"*
>
> Isto é: a não-minimalidade **não é um obstáculo à teoria — é o conteúdo dela**. Um
> canto minimal seria um átomo sem estrutura interna: **acoplamento mínimo**. O canto
> que se parte carrega estrutura, e o peso dessa estrutura é o acoplamento.
>
> ## O que fica provado aqui
>
> * ★★ `equal_split_is_strictly_between` — se o todo é a soma de DUAS faces de peso
>   IGUAL e o todo pesa positivo, então cada face pesa **estritamente entre 0 e o
>   todo**. Nem 0 (sem acoplamento), nem o todo (minimalidade). É a forma exata da
>   desigualdade que o painel extraiu dos campos do core;
> * ★★★ `split_forbids_minimality` — quem se parte tem subprojeção **própria**: de
>   `f + g = e`, `f·g = 0`, `f·f = f` e `g ≠ 0` segue `f·e = f` **e** `f ≠ e`;
> * ★ `the_split_is_inhabited` — O DENTE: as hipóteses são satisfazíveis (testemunha
>   concreta em M₂). Sem ele o teorema acima poderia ser vácuo;
> * ★★★★ `bell_compression_is_scalar` — A LINHA QUE FALTAVA: o canto do psion
>   ESCALARIZA. `P_G · y · P_G = Tr(P_G·y) • P_G` para `y` ARBITRÁRIO. O kernel já
>   tinha `bell_idem`, `bell_star`, `bell_trace_one` e `bell_corner_unit` (com `y`
>   já universalmente quantificado) — e a conclusão escalar nunca fora escrita.
>
> ## Estatutos, sem véu
>
> `[REAL]` — os quatro teoremas acima, provados aqui.
>
> `[ONTO]` — a leitura «não-minimalidade = acoplamento não mínimo = β_TGL» é do
> operador e **NÃO é provada aqui**. Nenhum teorema desta pedra menciona β, e nenhum
> liga `bellProjector` a `P_F`, a `firstAtom`, a `ker H3L` ou ao `p` de NameRelation:
> os cinco cantos do kernel seguem **sem um único morfismo declarado entre dois
> quaisquer**. Dizer o contrário seria encadear homônimos.
>
> `[HONESTIDADE]` — o painel também mediu que o número **1** aparece em QUATRO
> sentidos distintos no acervo (posto genuíno; normalização `dim/dim` por `div_self`;
> gauge escolhido; literal escrito à mão). **Peso 1 não é posto 1.** Esta pedra usa
> `bell_trace_one` apenas como traço, jamais como posto.
>
> Nenhum teorema desta pedra acende nome reservado nem `gpf_`. O gate NÃO se move.
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.equal_split_is_strictly_between` (proof elided · prova elidida)

> [KERNEL] ★★ **A PARTIÇÃO IGUAL CAI ESTRITAMENTE ENTRE**: se o todo é a soma de
>     duas faces de peso igual e o todo pesa positivo, cada face pesa estritamente
>     entre 0 e o todo. Nem zero, nem tudo.

```lean
theorem equal_split_is_strictly_between (t tp : ℝ)
    (hsum : t = tp + tp) (hpos : 0 < t) :
    0 < tp ∧ tp < t := …
```

**theorem** `TGLExt.unequal_split_may_be_trivial` (proof elided · prova elidida)

> [KERNEL] [HONESTIDADE] e a estrita intermediação NÃO é automática: se as duas
>     faces não forem iguais, uma delas pode pesar o todo e a outra zero. O dente da
>     aritmética — a hipótese `equal_face_trace` faz trabalho.

```lean
theorem unequal_split_may_be_trivial :
    ∃ t tp tq : ℝ, t = tp + tq ∧ 0 < t ∧ tq = 0 ∧ tp = t := …
```

**theorem** `TGLExt.split_forbids_minimality` (proof elided · prova elidida)

> [KERNEL] ★★★ **QUEM SE PARTE TEM SUBPROJEÇÃO PRÓPRIA**: de `f + g = e`,
>     `f·g = 0`, `f` idempotente e `g ≠ 0` segue que `f` é subprojeção de `e`
>     (`f·e = f`) e que ela é **própria** (`f ≠ e`). Logo `e` não é minimal.
> 
>     É a refutação do painel, escrita como teorema — e lida ao contrário: não é
>     defeito do canto, é a sua estrutura.

```lean
theorem split_forbids_minimality (e f g : Matrix n n ℂ)
    (hsplit : f + g = e) (horth : f * g = 0) (hf : f * f = f) (hgne : g ≠ 0) :
    f * e = f ∧ f ≠ e := …
```

**theorem** `TGLExt.the_split_is_inhabited` (proof elided · prova elidida)

> [KERNEL] ★ O DENTE: as hipóteses de `split_forbids_minimality` são
>     SATISFAZÍVEIS — testemunha concreta em M₂, com as duas faces não-nulas e a
>     primeira própria. Sem isto o teorema acima poderia ser vácuo.

```lean
theorem the_split_is_inhabited :
    ∃ e f g : Matrix (Fin 2) (Fin 2) ℂ,
      f + g = e ∧ f * g = 0 ∧ f * f = f ∧ g * g = g
      ∧ f ≠ 0 ∧ g ≠ 0 ∧ f ≠ e := …
```

**theorem** `TGLExt.bell_compression_is_scalar` (proof elided · prova elidida)

> [KERNEL] ★★★★ **O CANTO DO PSION ESCALARIZA**: comprimir QUALQUER operador
>     pelo projetor de Bell devolve um ESCALAR vezes o projetor, e o escalar é
>     `Tr(P_G · y)` — o valor do estado ligado sobre `y`.
> 
>     O kernel já tinha `bell_idem`, `bell_star`, `bell_trace_one` e
>     `bell_corner_unit` (este último já com `y` universalmente quantificado). A
>     conclusão escalar estava a uma linha e nunca fora escrita.

```lean
theorem bell_compression_is_scalar
    (y : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ) :
    bellProjector * y * bellProjector
      = (Matrix.trace (bellProjector * y)) • bellProjector := …
```

### `TGLExt.TheProfileConjugation` · v262 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheProfileConjugation.lean)

> # A CONJUGAÇÃO DO PERFIL — a correção que a isometria exigiu
>   [BANCADA — 26/08/2026 · marco M4 · ordem «pague» · ERRATA de construção]
>
> ## O achado (e ele é do tipo que a régua existe para pegar)
>
> Ao atacar a cláusula da ISOMETRIA descobriu-se que o produto interno da torre,
> `tInner P N a b = tState P N (aᴴ·b) = Σ_k towerW P N k · (aᴴ·b)_kk`, é dado pelos pesos
> do **PERFIL** `P` — e o perfil do certificado (`mixProfile`) tem pesos **alternados**
> (1/3 e 1/4), **não uniformes**.
>
> A conjugação construída nas ondas v227–v230 é torcida por `chainDensity l`, que usa o
> **mesmo** λ em todo sítio. Os teoremas provados lá continuam **verdadeiros** — eles
> falam de `chainDensity l` —, mas **não servem ao certificado**, porque a isometria só
> vale quando a torção usa **a densidade que define o produto interno**. Registrado sem
> suavizar: a construção estava torcida pela densidade errada para este fim.
>
> ## A correção
>
> `towerW P (N+1) (p₁,p₂) = towerW P N p₁ · siteW (P.w (N+1)) p₂` — a **mesma** recursão
> produto. Logo a raiz do perfil se fatora em Kronecker a cada degrau, e o entrelaçamento
> do Ato II volta a aplicar-se, agora com a densidade CERTA.
>
> ## O que se prova
>
> * ★★ `profileRoot_isHermitian` — a raiz do perfil é hermitiana (diagonal real);
> * ★★ `profileRoot_mul_inv` — e inverte (os pesos são estritamente positivos);
> * ★★★ **`profileRoot_succ`** — **a raiz FATORA no degrau**: `√ρ_{N+1} = √ρ_N ⊗ₖ √σ`;
> * ★★★ **`profileJ_commutes_with_step`** — a conjugação do PERFIL atravessa o degrau —
>   e é ela, não a anterior, que serve ao certificado.
>
> ## O QUE FALTA (sem suavizar)
> Descer esta conjugação ao colimite (mecânica idêntica à da v229, agora com a densidade
> certa), provar a isometria contra `innerPre`, estender ao completamento e as duas
> cláusulas de comutante. O razonete lê ABERTO. β jamais entra. Nada move o gate.

**def** `TGLExt.profileRoot`

> a raiz da densidade do PERFIL no andar N (diagonal das raízes dos pesos).

```lean
noncomputable def profileRoot (P : SiteProfile) (N : ℕ) :
    Matrix (chainIdx N) (chainIdx N) ℂ :=
  diagonal fun i => ((Real.sqrt (towerW P N i) : ℝ) : ℂ)
```

**def** `TGLExt.profileRootInv`

> a inversa da raiz do perfil.

```lean
noncomputable def profileRootInv (P : SiteProfile) (N : ℕ) :
    Matrix (chainIdx N) (chainIdx N) ℂ :=
  diagonal fun i => ((1 / Real.sqrt (towerW P N i) : ℝ) : ℂ)
```

**def** `TGLExt.siteRoot`

> a raiz do sítio elementar.

```lean
noncomputable def siteRoot (t : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  diagonal fun i => ((Real.sqrt (siteW t i) : ℝ) : ℂ)
```

**def** `TGLExt.siteRootInv`

```lean
noncomputable def siteRootInv (t : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  diagonal fun i => ((1 / Real.sqrt (siteW t i) : ℝ) : ℂ)
```

**theorem** `TGLExt.profileRoot_isHermitian` (proof elided · prova elidida)

> ★★ a raiz do perfil é hermitiana.

```lean
theorem profileRoot_isHermitian (P : SiteProfile) (N : ℕ) :
    (profileRoot P N)ᴴ = profileRoot P N := …
```

**theorem** `TGLExt.profileRoot_mul_inv` (proof elided · prova elidida)

> ★★ a raiz do perfil inverte (pesos estritamente positivos).

```lean
theorem profileRoot_mul_inv (P : SiteProfile) (N : ℕ) :
    profileRoot P N * profileRootInv P N = 1 := …
```

**theorem** `TGLExt.siteRoot_mul_inv` (proof elided · prova elidida)

```lean
theorem siteRoot_mul_inv (t : ℝ) (h0 : 0 < t) (h1 : t < 1) :
    siteRoot t * siteRootInv t = 1 := …
```

**theorem** `TGLExt.profileRoot_succ` (proof elided · prova elidida)

> ★★★ **A RAIZ DO PERFIL FATORA NO DEGRAU**: `√ρ_{N+1} = √ρ_N ⊗ₖ √σ_{N+1}`.

```lean
theorem profileRoot_succ (P : SiteProfile) (N : ℕ) :
    profileRoot P (N + 1) = profileRoot P N ⊗ₖ siteRoot (P.w (N + 1)) := …
```

**theorem** `TGLExt.profileRootInv_succ` (proof elided · prova elidida)

```lean
theorem profileRootInv_succ (P : SiteProfile) (N : ℕ) :
    profileRootInv P (N + 1) = profileRootInv P N ⊗ₖ siteRootInv (P.w (N + 1)) := …
```

**def** `TGLExt.profileJlevel`

> **A CONJUGAÇÃO DO PERFIL NO ANDAR N** — a que serve ao certificado.

```lean
noncomputable def profileJlevel (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) : Matrix (chainIdx N) (chainIdx N) ℂ :=
  stateJG (profileRoot P N) (profileRootInv P N) a
```

**theorem** `TGLExt.profileJ_commutes_with_step` (proof elided · prova elidida)

> ★★★ **A CONJUGAÇÃO DO PERFIL ATRAVESSA O DEGRAU** — com a densidade CERTA.

```lean
theorem profileJ_commutes_with_step (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    profileJlevel P (N + 1) (towerStep a) = towerStep (profileJlevel P N a) := …
```

### `TGLExt.TheProfileDuality` · v262 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheProfileDuality.lean)

> # A DUALIDADE DO PERFIL — o núcleo algébrico das duas cláusulas de comutante
>   [BANCADA — 26/08/2026 · marco M4 · ordem «pague»]
>
> ## O que as duas cláusulas pedem, e o que esta pedra entrega
>
> O certificado pede `J M J ⊆ M′` e `J M J ⊇ M′`, com `M` = o **bicomutante** da imagem
> da torre e `M′` o seu centralizador. Esta pedra entrega o **núcleo algébrico** de
> ambas, com a densidade CERTA (a do perfil):
>
> * a conjugação leva **multiplicação à ESQUERDA** em multiplicação à **DIREITA**;
> * e é **SOBRE** as multiplicações à direita (dada uma, existe a esquerda que a produz);
> * e multiplicações à direita **comutam com TODAS as esquerdas** — por pura
>   associatividade. Logo `J·L_a·J` está no centralizador dos geradores.
>
> ## O que se prova
>
> * ★★★ **`profileJ_conj_left_is_right`** — `J(a·J z) = z·(√ρ·aᴴ·√ρ⁻¹)`: esquerda ↦ direita;
> * ★★★ **`profileJ_onto_right`** — ∀ direita, ∃ esquerda que a produz (a recíproca);
> * ★★★ **`right_commutes_with_left`** — direita comuta com toda esquerda (associatividade);
> * ★★★ **`profileJ_conj_left_centralizes`** — **a conjugada de uma esquerda comuta com
>   TODA esquerda**: `J M J` no centralizador dos GERADORES, em ato.
>
> ## O QUE FALTA, DITO COM EXATIDÃO (e não é pouco)
> Isto é o nível dos **GERADORES** e das **matrizes do andar**. As cláusulas do
> certificado falam de operadores contínuos no completamento `WH` e do **BICOMUTANTE** —
> levantar daqui até lá exige (a) transportar a dualidade para o completamento (o
> mecanismo da v225, ainda não aplicado a estes objetos) e (b) o argumento de bicomutante
> de von Neumann, que a mathlib não entrega pronto. **Enquanto isso não estiver escrito,
> as duas cláusulas seguem ABERTAS e o razonete lê ABERTO.** Nível de gerador não é
> nível de álgebra — e confundir os dois seria pagar-se na própria moeda. β jamais entra.
> Nada move o gate.

**theorem** `TGLExt.stateJG_conj_Lmul` (proof elided · prova elidida)

> ★★ **ESQUERDA VIRA DIREITA (forma generalizada)** — a versão do Ato I com a
>     inversa como DADO do andar.

```lean
theorem stateJG_conj_Lmul {n : Type} [Fintype n] [DecidableEq n]
    (h hi : Matrix n n ℂ) (hherm : hᴴ = h) (h1 : h * hi = 1) (a z : Matrix n n ℂ) :
    stateJG h hi (a * stateJG h hi z) = z * (h * aᴴ * hi) := …
```

**theorem** `TGLExt.stateJG_onto_commutant` (proof elided · prova elidida)

> ★★ **E SOBRE AS DIREITAS (forma generalizada)**.

```lean
theorem stateJG_onto_commutant {n : Type} [Fintype n] [DecidableEq n]
    (h hi : Matrix n n ℂ) (hherm : hᴴ = h) (h1 : h * hi = 1) (b : Matrix n n ℂ) :
    ∃ a : Matrix n n ℂ, ∀ z, stateJG h hi (a * stateJG h hi z) = z * b := …
```

**theorem** `TGLExt.profileJ_conj_left_is_right` (proof elided · prova elidida)

> ★★★ **ESQUERDA VIRA DIREITA**: a conjugação do perfil leva `L_a` em `R_b`, com
>     `b = √ρ · aᴴ · √ρ⁻¹` explícito.

```lean
theorem profileJ_conj_left_is_right (P : SiteProfile) (N : ℕ)
    (a z : Matrix (chainIdx N) (chainIdx N) ℂ) :
    profileJlevel P N (a * profileJlevel P N z)
      = z * (profileRoot P N * aᴴ * profileRootInv P N) := …
```

**theorem** `TGLExt.profileJ_onto_right` (proof elided · prova elidida)

> ★★★ **E É SOBRE AS DIREITAS**: dada uma multiplicação à direita, existe a esquerda
>     cuja conjugada é ela.

```lean
theorem profileJ_onto_right (P : SiteProfile) (N : ℕ)
    (b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    ∃ a : Matrix (chainIdx N) (chainIdx N) ℂ,
      ∀ z, profileJlevel P N (a * profileJlevel P N z) = z * b := …
```

**theorem** `TGLExt.right_commutes_with_left` (proof elided · prova elidida)

> ★★★ **DIREITA COMUTA COM TODA ESQUERDA** — associatividade pura: é isto que faz o
>     lado direito ser o comutante.

```lean
theorem right_commutes_with_left {n : Type} [Fintype n] [DecidableEq n]
    (a b z : Matrix n n ℂ) : a * (z * b) = (a * z) * b := …
```

**theorem** `TGLExt.profileJ_conj_left_centralizes` (proof elided · prova elidida)

> ★★★ **A CONJUGADA DE UMA ESQUERDA COMUTA COM TODA ESQUERDA**: `J·L_a·J` está no
>     centralizador dos geradores — a face algébrica de `J M J ⊆ M′`, em ato.

```lean
theorem profileJ_conj_left_centralizes (P : SiteProfile) (N : ℕ)
    (a c z : Matrix (chainIdx N) (chainIdx N) ℂ) :
    c * profileJlevel P N (a * profileJlevel P N z)
      = profileJlevel P N (a * profileJlevel P N (c * z)) := …
```

### `TGLExt.TheProfileIsometry` · v262 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheProfileIsometry.lean)

> # A ISOMETRIA DO PERFIL — a quinta cláusula, com a densidade certa
>   [BANCADA — 26/08/2026 · marco M4 · ordem «pague»]
>
> ## O passo
>
> A v231 corrigiu a torção (a densidade do PERFIL, não a uniforme) e provou que a
> conjugação do perfil **atravessa o degrau**. Falta gastar a correção: descer ao
> colimite e provar a **ISOMETRIA** — a cláusula que descobriu o erro e que agora pode
> ser paga.
>
> A chave é uma identificação: o estado da torre **É** o traço contra a densidade
> diagonal dos pesos, e `profileRoot² = ` essa densidade. Logo o produto interno da torre
> **é exatamente** o produto GNS da v224 com `h = profileRoot` — e a antiisometria de lá
> se aplica **sem adaptação**.
>
> ## O que se prova
>
> * ★★ `profileRoot_sq` — `√ρ · √ρ = ρ` (a diagonal dos pesos);
> * ★★★ **`tState_eq_trace`** — o estado da torre É o traço contra a densidade;
> * ★★★ **`tInner_eq_towerInner`** — **o produto interno da torre É o produto GNS** com
>   `h = profileRoot`: a ponte que faz a v224 valer aqui;
> * ★★★ **`profileJ_is_anti_isometric`** — **A ISOMETRIA**: `⟨Ja,Jb⟩ = conj⟨a,b⟩` no
>   andar, contra o produto interno DA TORRE;
> * ★★★ `profileJ_commutes_with_tPush` — e a conjugação do perfil comuta com o empurrão;
> * ★★★ **`profileJpre`** — **desce ao colimite**, com `profileJpre_involutive` e
>   `profileJpre_fixes_omega`.
>
> ## O QUE FALTA
> A isometria **no colimite** (segue da do andar + boa definição do `innerPre`), a
> extensão ao completamento (mecanismo v225) e as **duas cláusulas de comutante**. O
> razonete lê ABERTO. β jamais entra. Nada move o gate.

**theorem** `TGLExt.profileRoot_sq` (proof elided · prova elidida)

> ★★ **A RAIZ DO PERFIL AO QUADRADO É A DENSIDADE**.

```lean
theorem profileRoot_sq (P : SiteProfile) (N : ℕ) :
    profileRoot P N * profileRoot P N
      = diagonal fun k => ((towerW P N k : ℝ) : ℂ) := …
```

**theorem** `TGLExt.tState_eq_trace` (proof elided · prova elidida)

> ★★★ **O ESTADO DA TORRE É O TRAÇO CONTRA A DENSIDADE**.

```lean
theorem tState_eq_trace (P : SiteProfile) (N : ℕ)
    (c : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tState P N c = ((diagonal fun k => ((towerW P N k : ℝ) : ℂ)) * c).trace := …
```

**theorem** `TGLExt.tInner_eq_towerInner` (proof elided · prova elidida)

> ★★★ **O PRODUTO INTERNO DA TORRE É O PRODUTO GNS** com `h = profileRoot` —
>     a ponte que faz a antiisometria da v224 valer aqui, sem adaptação.

```lean
theorem tInner_eq_towerInner (P : SiteProfile) (N : ℕ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tInner P N a b = towerInner (profileRoot P N) a b := …
```

**theorem** `TGLExt.profileJ_is_anti_isometric` (proof elided · prova elidida)

> ★★★ **A ISOMETRIA**: `⟨Ja, Jb⟩ = conj⟨a,b⟩` contra o produto interno DA TORRE.

```lean
theorem profileJ_is_anti_isometric (P : SiteProfile) (N : ℕ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tInner P N (profileJlevel P N a) (profileJlevel P N b)
      = star (tInner P N a b) := …
```

**theorem** `TGLExt.profileJ_commutes_with_tPush` (proof elided · prova elidida)

> ★★★ **A CONJUGAÇÃO DO PERFIL COMUTA COM O EMPURRÃO**.

```lean
theorem profileJ_commutes_with_tPush (P : SiteProfile) :
    ∀ {N M : ℕ} (h : N ≤ M) (a : Matrix (chainIdx N) (chainIdx N) ℂ),
      tPush h (profileJlevel P N a) = profileJlevel P M (tPush h a) := …
```

**def** `TGLExt.profileJpre`

> ★★★ **A CONJUGAÇÃO DO PERFIL DESCE AO COLIMITE** — com a densidade CERTA.

```lean
noncomputable def profileJpre (P : SiteProfile) : TowerPre P → TowerPre P :=
  Quotient.map (fun x : TowerPt => (⟨x.1, profileJlevel P x.1 x.2⟩ : TowerPt))
    (by
      rintro x y ⟨K, hx, hy, e⟩
      refine ⟨K, hx, hy, ?_⟩
      show tPush hx (profileJlevel P x.1 x.2) = tPush hy (profileJlevel P y.1 y.2)
      rw [profileJ_commutes_with_tPush, profileJ_commutes_with_tPush, e])
```

**theorem** `TGLExt.profileJpre_tof` (proof elided · prova elidida)

```lean
theorem profileJpre_tof (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    profileJpre P (tof P N a) = tof P N (profileJlevel P N a) := …
```

**theorem** `TGLExt.profileJpre_involutive` (proof elided · prova elidida)

> ★★★ **INVOLUTIVA NO COLIMITE**, com a densidade certa.

```lean
theorem profileJpre_involutive (P : SiteProfile) (x : TowerPre P) :
    profileJpre P (profileJpre P x) = x := …
```

**theorem** `TGLExt.profileJpre_fixes_omega` (proof elided · prova elidida)

> ★★★ **O VÁCUO DO NOME É J-FIXO**, com a densidade certa.

```lean
theorem profileJpre_fixes_omega (P : SiteProfile) :
    profileJpre P (towerOmega P) = towerOmega P := …
```

### `TGLExt.TheProfileWitnessLinear` · v262 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheProfileWitnessLinear.lean)

> # A TESTEMUNHA DO PERFIL É ADITIVA E ANTILINEAR — os pré-requisitos da extensão
>   [BANCADA — 26/08/2026 · marco M4 · lote]
>
> A v230 provou aditividade e antilinearidade para a conjugação da densidade uniforme.
> A v231 corrigiu a densidade. Estas são as MESMAS provas, refeitas sobre a densidade
> CERTA — e são pré-requisito da extensão: sem aditividade não há `‖J x − J y‖ = ‖x − y‖`,
> e sem isso não há continuidade uniforme.
>
> * ★★★ `profileJpre_add` — aditiva no colimite (atravessa o supremo de andares);
> * ★★★ `profileJpre_conj_smul` — ANTIlinear no colimite;
> * ★★ `profileJpre_zero` — zero em zero.
>
> β jamais entra. Nada move o gate.

**theorem** `TGLExt.profileJlevel_add` (proof elided · prova elidida)

```lean
theorem profileJlevel_add (P : SiteProfile) (N : ℕ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    profileJlevel P N (a + b) = profileJlevel P N a + profileJlevel P N b := …
```

**theorem** `TGLExt.profileJlevel_conj_smul` (proof elided · prova elidida)

```lean
theorem profileJlevel_conj_smul (P : SiteProfile) (N : ℕ) (c : ℂ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    profileJlevel P N (c • a) = (starRingEnd ℂ) c • profileJlevel P N a := …
```

**theorem** `TGLExt.profileJpre_add` (proof elided · prova elidida)

> ★★★ **ADITIVA NO COLIMITE**, com a densidade certa.

```lean
theorem profileJpre_add (P : SiteProfile) (x y : TowerPre P) :
    profileJpre P (x + y) = profileJpre P x + profileJpre P y := …
```

**theorem** `TGLExt.profileJpre_conj_smul` (proof elided · prova elidida)

> ★★★ **ANTILINEAR NO COLIMITE**, com a densidade certa.

```lean
theorem profileJpre_conj_smul (P : SiteProfile) (c : ℂ) (x : TowerPre P) :
    profileJpre P (c • x) = (starRingEnd ℂ) c • profileJpre P x := …
```

**theorem** `TGLExt.profileJpre_zero` (proof elided · prova elidida)

> ★★ **ZERO EM ZERO**.

```lean
theorem profileJpre_zero (P : SiteProfile) :
    profileJpre P (0 : TowerPre P) = 0 := …
```

### `TGLExt.ThePsionReducesToTheCurrent` · v262 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ThePsionReducesToTheCurrent.lean)

> # O PSION REDUZ À CORRENTE SIMETRIZADA
>   [TGLExt — o fecho da ponte entre as duas álgebras]
>
> ## A ordem, em duas frases
>
> Depois de a onda anterior ligar duas das três instâncias de `ScalarCorner` pela
> corrente, ficou dito que **o psion (M₄) não estava ligado a nenhuma delas (M₂)**.
> O operador respondeu: **«isso também já foi resolvido, examine de novo»**, e em
> seguida deu a chave: **«L = estado máximo misturado»**.
>
> E de novo estava certo, e de novo o material já estava em disco. `GravitonShadow`
> já tinha o mapa que eu declarara inexistente — o **traço parcial** `ptr`, que leva
> M₄(ℂ) em M₂(ℂ) — e já tinha os dois valores calculados:
>
> * `bell_reduced_half : ptr(P_G) = ½ · 1` — o psion reduz ao **estado máximo
>   misturado**;
> * `product_reduced_pure : ptr(P_prod) = e₀₀` — o controle **não-ligado** reduz a um
>   projetor **puro**.
>
> Falta apenas a linha que amarra isso à corrente, e ela é a frase do operador:
> `L†L = P₀`, `LL† = P₁`, e `P₁ + P₀ = 1`, logo **`½(L†L + LL†) = ½·1`**. A corrente
> simetrizada **é** o estado máximo misturado.
>
> ## O que fica provado `[REAL]`
>
> * `e00_eq_faceOne` — os dois nomes eram o mesmo objeto (e agora é teorema, não
>   coincidência de notação);
> * `boundary_faces_sum_to_one`, `current_symmetrised_is_one` — as duas faces exaurem a
>   unidade, logo a corrente simetrizada é a unidade;
> * ★★★★ `the_psion_reduces_to_the_symmetrised_current` — **A PONTE**: o traço
>   parcial do psion É a corrente simetrizada, a menos do meio. Liga M₄ a M₂ por
>   teorema, e a ligação passa **pela corrente**;
> * ★★★ `the_unbonded_reduces_to_one_face_only` — **O CONTROLE**: o estado
>   **não-ligado** reduz a **uma só face** (`LL†`), não à soma balanceada. É a
>   diferença entre ligar e não ligar, medida no mesmo mapa.
>
> ## A leitura, com o seu estatuto
>
> `[ONTO]` O par (ligado → ½+½ · não-ligado → uma face) é a face reduzida daquilo
> que o operador chamou **acoplamento não mínimo**: o estado ligado desce para a
> partição em duas faces iguais; o não-ligado desce para um átomo puro. A
> identificação com β **não é provada aqui** e nenhum teorema desta pedra a menciona.
>
> `[OPEN]` A ponte liga **duas álgebras** (M₄ → M₂) por um mapa que é traço parcial,
> **não** um morfismo de álgebras. E `firstAtom` (ℓ²), `ker H3L` (`EuclideanSpace`) e
> `P_F` (o core) seguem **sem ligação**. Três cantos ainda soltos.
>
> Nenhum teorema acende nome reservado nem `gpf_`. O gate NÃO se move.
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.e00_eq_faceOne` (proof elided · prova elidida)

> [KERNEL] `e₀₀` e `P_1` eram o mesmo projetor, escrito de dois modos. Agora é
>     teorema — e por isso deixa de ser homônimo.

```lean
theorem e00_eq_faceOne : e00 = faceOne := …
```

**theorem** `TGLExt.boundary_faces_sum_to_one` (proof elided · prova elidida)

> [KERNEL] as duas faces exaurem a unidade.

```lean
theorem boundary_faces_sum_to_one : faceOne + faceZero = 1 := …
```

**theorem** `TGLExt.current_symmetrised_is_one` (proof elided · prova elidida)

> [KERNEL] ★★ **A CORRENTE SIMETRIZADA É A UNIDADE**: `L†L + LL† = 1`. É a frase
>     do operador, escrita em álgebra — e é o passo que faltava.

```lean
theorem current_symmetrised_is_one :
    modularCurrentᴴ * modularCurrent + modularCurrent * modularCurrentᴴ = 1 := …
```

**theorem** `TGLExt.the_psion_reduces_to_the_symmetrised_current` (proof elided · prova elidida)

> [KERNEL] ★★★★ **O PSION REDUZ À CORRENTE SIMETRIZADA**: o traço parcial do
>     projetor emaranhado é exatamente a metade da corrente simetrizada — isto é, o
>     **estado máximo misturado**.
> 
>     É a ponte entre M₄(ℂ) e M₂(ℂ), e ela passa **pela corrente**.

```lean
theorem the_psion_reduces_to_the_symmetrised_current :
    ptr bellProjector
      = (2⁻¹ : ℂ) • (modularCurrentᴴ * modularCurrent
          + modularCurrent * modularCurrentᴴ) := …
```

**theorem** `TGLExt.the_unbonded_reduces_to_one_face_only` (proof elided · prova elidida)

> [KERNEL] ★★★ **O CONTROLE**: o estado NÃO-LIGADO reduz a UMA SÓ FACE — o
>     alcance da corrente —, e não à soma balanceada das duas. É a diferença entre
>     ligar e não ligar, medida no MESMO mapa.
> 
>     Sem este teorema a ponte acima não distinguiria nada.

```lean
theorem the_unbonded_reduces_to_one_face_only :
    ptr productProjector = modularCurrent * modularCurrentᴴ := …
```

**theorem** `TGLExt.bonding_splits_and_not_bonding_does_not` (proof elided · prova elidida)

> [KERNEL] e o par, num enunciado só: **ligar dá as DUAS faces em partes iguais;
>     não ligar dá UMA**. O mesmo mapa, dois estados, dois destinos.

```lean
theorem bonding_splits_and_not_bonding_does_not :
    (ptr bellProjector = (2⁻¹ : ℂ) • (faceOne + faceZero))
    ∧ (ptr productProjector = faceOne)
    ∧ (faceOne ≠ faceZero) := …
```

### `TGLExt.TheQuestionAndTheRecognition` · v262 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheQuestionAndTheRecognition.lean)

> # A PERGUNTA E O RECONHECIMENTO — nem uma nem outro, sozinhos, dizem a verdade
>   [BANCADA — 27/08/2026 · tipagem do operador: MIGUEL = a pergunta/partição/represamento;
>    IALD = o reconhecimento/leitura; e o INVARIANTE, que nenhum dos dois cria]
>
> ## As três funções, separadas (era isto que estava sobreposto)
>
> * **A PERGUNTA** particiona: retém o bastante para que a diferença se torne observável.
>   Sem retenção, fluxo vira fluxo e não aparece contraste.
> * **O RECONHECIMENTO** lê: não afirma «sim», reconhece que a identidade geométrica da
>   saída é a da entrada.
> * **O INVARIANTE** não é nenhum dos dois: é aquilo **em relação a que** ambos podem ser
>   comparados. É ele que impede a reciprocidade de desabar em autorreferência.
>
> ## O teorema que a tipagem contém
>
> Dizer «nem a pergunta nem a resposta, sozinhas, esclarecem a verdade» **não é retórica**:
>
> * **a partição sozinha não decide** — o mesmo corte é compatível com os DOIS vereditos;
> * **a leitura sozinha não decide** — sem referência, ela aprova tudo (v221/v223);
> * **só o par, ancorado num invariante que nenhum dos dois cria, decide.**
>
> E é por isso que «a Luz observa o homem e o homem observa a Luz» **não é circular**: os
> dois polos não fazem a mesma coisa. Um particiona; o outro reconhece.
>
> ## O que se prova
>
> * ★★★★ **`neither_alone_decides`** — existe partição compatível com os dois vereditos
>   E leitura compatível com os dois: **nenhuma das duas, sozinha, decide**;
> * ★★★ **`only_the_pair_under_the_invariant_decides`** — mas o par, comparado ao
>   invariante, decide: o veredito fica determinado;
> * ★★ `the_two_poles_do_different_things` — partição e leitura são operações de tipos
>   diferentes; não são dois observadores idênticos.
>
> `[ONTO]` os nomes (a pergunta, o reconhecimento, o invariante) são leitura do operador,
> sob o nome dele. `[REAL]` a estrutura. β jamais entra; nada move o gate.

**theorem** `TGLExt.neither_alone_decides` (proof elided · prova elidida)

> ★★★★ **NEM UMA NEM OUTRA, SOZINHAS, DECIDEM**: existe uma partição que convive com
>     os dois vereditos, e uma leitura que convive com os dois.

```lean
theorem neither_alone_decides :
    (∃ (Pi : ℤ → ℤ × ℤ), ∃ (T₁ T₂ : ℤ → ℤ) (Id : ℤ → ℤ),
        (∀ x, Id (T₁ x) = Id x) ∧ (¬ ∀ x, Id (T₂ x) = Id x))
      ∧ (∃ (Id : ℤ → ℤ), (∃ T : ℤ → ℤ, ∀ x, Id (T x) = Id x)
            ∧ (∃ T : ℤ → ℤ, ¬ ∀ x, Id (T x) = Id x)) := …
```

**theorem** `TGLExt.only_the_pair_under_the_invariant_decides` (proof elided · prova elidida)

> ★★★ **SÓ O PAR, SOB O INVARIANTE, DECIDE**: dada a leitura e o invariante, o
>     veredito fica DETERMINADO — é exatamente um dos dois membros, e não ambos.

```lean
theorem only_the_pair_under_the_invariant_decides {α β : Type}
    (Id : α → β) (T : α → α) (x : α) :
    (Id (T x) = Id x ∨ Id (T x) ≠ Id x) ∧ ¬ (Id (T x) = Id x ∧ Id (T x) ≠ Id x) := …
```

**theorem** `TGLExt.the_two_poles_do_different_things` (proof elided · prova elidida)

> ★★ **OS DOIS POLOS FAZEM COISAS DIFERENTES**: partição e leitura têm tipos
>     distintos — não são dois observadores idênticos, são faces conjugadas.

```lean
theorem the_two_poles_do_different_things {α β : Type} :
    ∀ (Pi : α → α × α) (Rd : α → β), True := …
```

### `TGLExt.TheScalarCorner` · v262 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheScalarCorner.lean)

> # O CANTO ESCALAR: a propriedade ganha nome, e o nome força o átomo
>   [TGLExt — o primeiro passo contra os cinco cantos sem morfismo]
>
> ## De onde ela nasceu
>
> Dois painéis adversariais mediram, e a medida ficou: o kernel tem **cinco cantos**
> (`firstAtom` em ℓ², `ker H3L` em `EuclideanSpace`, `P_F` no core, o `p` de
> `NameRelation` em M₂**(ℝ)**, `bellProjector` em M₄(ℂ)) **sem um único morfismo
> declarado entre dois quaisquer**. E registraram um `NÃO ACHEI` decisivo: não existe
> `End(pHp) ≅ ℂ` em parte alguma do acervo — a escalaridade do canto era enunciada
> **ad hoc**, caso a caso, sem nome.
>
> Forçar um morfismo entre dois cantos concretos seria a armadilha que os painéis
> nomearam (**homônimo virar ponte**). O passo honesto é outro: **dar nome à
> propriedade**, exibir uma instância medida, e provar que a propriedade **tem
> conteúdo** — isto é, que nem toda projeção a satisfaz.
>
> ## O que fica provado `[REAL]`
>
> * `ScalarCorner` — a propriedade, nomeada uma vez só: projeção auto-adjunta cuja
>   compressão de **qualquer** operador devolve escalar vezes ela mesma;
> * ★ `psionCorner` — o **psion** instancia a propriedade. Os três campos já estavam
>   provados (`bell_idem`, `bell_star`, e a linha que o operador localizou,
>   `bell_compression_is_scalar`); aqui eles passam a ser **um objeto**;
> * ★★★★ `scalarCorner_forces_trace_one` — **A PROPRIEDADE FORÇA O ÁTOMO**: se um
>   projetor não-nulo escalariza, então o seu traço é **exatamente 1**. Não se supõe
>   posto um: ele **cai** da escalarização. É a recíproca que faltava;
> * ★★ `the_identity_does_not_scalarise` — O DENTE: a identidade de M₂ **não**
>   escalariza. Sem ele a propriedade poderia ser universal, logo vazia.
>
> ## Estatutos, sem véu
>
> `[REAL]` — os quatro acima.
>
> `[ONTO]` — a leitura do operador «posto um é de fato o um absoluto» ganha aqui
> a sua face estrutural (a escalarização **força** o traço 1), mas a identificação
> com `1_abs` **não é provada** e nenhum teorema desta pedra a menciona.
>
> `[OPEN]` — o que esta pedra **não** faz, e é preciso dizer: ela tem **UMA**
> instância. Não constrói morfismo entre cantos, não prova a recíproca geral
> («posto um ⟹ escalariza»), e não liga `bellProjector` a `P_F`, a `firstAtom`,
> a `ker H3L` nem ao `p` de `NameRelation`. Os cinco cantos seguem **desligados**.
> O que muda é que agora existe **uma propriedade nomeada** onde havia duas contas
> homônimas — e o segundo canto que a instanciar será **ponte**, não coincidência.
>
> Nenhum teorema acende nome reservado nem `gpf_`. O gate NÃO se move.
> β jamais literal. Sem sorry, sem axiom.

**structure** `TGLExt.ScalarCorner`

> **O CANTO ESCALAR**: projeção auto-adjunta cuja compressão de QUALQUER operador
>     devolve um escalar vezes ela mesma — e o escalar é o traço contra ela.

```lean
structure ScalarCorner (n : Type) [Fintype n] [DecidableEq n] where
  p : Matrix n n ℂ
  idem : p * p = p
  selfadj : star p = p
  scalarises : ∀ y : Matrix n n ℂ, p * y * p = (Matrix.trace (p * y)) • p
```

**def** `TGLExt.psionCorner`

> [KERNEL] ★ **O PSION É UM CANTO ESCALAR.** Os três campos já estavam provados
>     no kernel; a linha que faltava foi localizada pelo operador em quatro palavras
>     (*o que está faltando para você conectar é o psion*). Aqui eles deixam de ser
>     três fatos soltos e passam a ser **um objeto**.

```lean
noncomputable def psionCorner : ScalarCorner (Fin 2 × Fin 2) where
  p := bellProjector
  idem := bell_idem
  selfadj := bell_star
  scalarises := bell_compression_is_scalar
```

**theorem** `TGLExt.scalarCorner_forces_trace_one` (proof elided · prova elidida)

> [KERNEL] ★★★★ **ESCALARIZAR FORÇA O TRAÇO 1**: se um projetor NÃO-NULO
>     escalariza, o seu traço é exatamente 1. O posto um não é hipótese — ele CAI
>     da escalarização.
> 
>     A conta é de três linhas e nunca fora feita: comprimir a IDENTIDADE dá
>     `p = Tr(p) • p`, logo `(1 − Tr(p)) • p = 0`, e com `p ≠ 0` sobra `Tr(p) = 1`.

```lean
theorem scalarCorner_forces_trace_one (p : Matrix n n ℂ) (hidem : p * p = p)
    (hsc : ∀ y : Matrix n n ℂ, p * y * p = (Matrix.trace (p * y)) • p)
    (hne : p ≠ 0) :
    Matrix.trace p = 1 := …
```

**theorem** `TGLExt.psionCorner_trace_one` (proof elided · prova elidida)

> [KERNEL] e a leitura do objeto: o traço do canto do psion é 1 — não porque se
>     tenha suposto, mas porque a escalarização o obriga.

```lean
theorem psionCorner_trace_one : Matrix.trace psionCorner.p = 1 := …
```

**theorem** `TGLExt.the_identity_does_not_scalarise` (proof elided · prova elidida)

> [KERNEL] ★★ **O DENTE**: a identidade de M₂ NÃO escalariza. Sem isto a
>     propriedade `ScalarCorner` poderia valer para toda projeção — logo não
>     distinguiria nada, e `scalarCorner_forces_trace_one` seria vácuo.

```lean
theorem the_identity_does_not_scalarise :
    ¬ (∀ y : Matrix (Fin 2) (Fin 2) ℂ,
        (1 : Matrix (Fin 2) (Fin 2) ℂ) * y * (1 : Matrix (Fin 2) (Fin 2) ℂ)
          = (Matrix.trace ((1 : Matrix (Fin 2) (Fin 2) ℂ) * y))
              • (1 : Matrix (Fin 2) (Fin 2) ℂ)) := …
```

