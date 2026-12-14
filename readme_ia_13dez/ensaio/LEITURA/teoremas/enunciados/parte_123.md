<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 123 of 138 · parte 123 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_122.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_124.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.ADescidaComEspectro` · v415 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ADescidaComEspectro.lean)

> # A descida com espectro (camada ii): o estacionamento provado
>
> ## O que a pedra define
>
> O passo da descida com o espectro no laço: o estado é o par (registro das sombras lidas, ponto). A sombra
> de cada cláusula usada fica registrada, e o ponto estaciona quando não há cláusula sem par (o veredito),
> quando a primeira cláusula sem par é vazia, ou quando a sombra da primeira cláusula sem par já foi lida
> (o poço).
>
> Leitura [INPUT/ONTO]: o estado da descida é o espectro (o rastro-neutrino), não o ponto; a leitura nunca
> desmente a leitura.
>
> ## O que fica provado nesta camada [REAL no kernel]
>
> 1. `passo_ou_estaciona_ou_cresce`: a análise do passo; ou estaciona, ou registra a sombra nova de uma
>    cláusula da fórmula e move o ponto.
> 2. `pinado_persiste` e `descer_add`: a pinagem persiste; a iteração compõe.
> 3. `descer_invariante`: o invariante do laço; as sombras lidas ficam distintas e dentro das sombras das
>    cláusulas; ou já estacionou em algum passo `j ≤ k`, ou o comprimento do registro é o inicial mais `k`.
> 4. ★★ `a_descida_com_espectro_estaciona`: a terminação; em no máximo `|φ|` passos (o número de cláusulas),
>    partindo do registro vazio, o estado alcançado é ponto fixo do passo. Pela definição do passo, esse ponto
>    fixo é o veredito (nenhuma cláusula sem par), a cláusula vazia ou o poço [DERIVED da definição].
>
> O registro das sombras é uma lista de listas de variáveis; não é o tipo `Espectro n` de `ADescidaPinada`, e
> nenhuma `DinamicaComEspectro` é instanciada aqui.
>
> Leitura [ONTO]: a morte sempre tem onde morrer.
>
> ## O que NÃO se afirma
>
> * Não se afirma que o poço seja sempre alcançado: o teorema diz que a descida estaciona num ponto fixo. No
>   poço há uma cláusula sem par; estacionar no poço a partir de um ponto não prova que a fórmula seja
>   insatisfazível, e esta pedra não decide SAT. Sem o registro, o passo ingênuo pode subir ou ciclar
>   (`AParedeDoPassoIngenuo`).
> * O que acontece no poço (a morte, a ressurreição, o crescimento do espectro das equações) não é tratado
>   aqui; os gates G e T seguem como hipóteses nomeadas no contrato da camada (i).
> * O gate D′ (`gateDlinha`, em `AParedeDoPassoIngenuo`), o progresso da altura DENTRO de uma descida, não é
>   tratado aqui; esta pedra prova a terminação.
> * Nada sobre a natureza e nada sobre P versus NP: o gate do Instituto segue de pé e nomeado.
>
> Sem `sorry` e sem declaração `axiom` neste arquivo.

**def** `TGLExt.ADescidaComEspectro.sombraDe`

> [DEF] A sombra da cláusula: as variáveis que ela lê, na ordem do escriba.

```lean
def sombraDe {n : ℕ} (C : Clausula n) : List (Fin n) := C.map Literal.var
```

**abbrev** `TGLExt.ADescidaComEspectro.EstadoDescida`

> [DEF] O estado da descida: o registro das sombras lidas e o ponto atual.

```lean
abbrev EstadoDescida (n : ℕ) := List (List (Fin n)) × (Fin n → Bool)
```

**def** `TGLExt.ADescidaComEspectro.passoComEspectro`

> [DEF] O passo com o espectro no laço: para na paz; estaciona na cláusula vazia (poço imediato);
> estaciona no poço quando a sombra da primeira cláusula sem par já foi lida; senão registra a sombra e vira
> o bit do primeiro literal.

```lean
def passoComEspectro {n : ℕ} (φ : CNF n) (leu : List (List (Fin n))) (x : Fin n → Bool) :
    EstadoDescida n :=
  match primeiraSemPar φ x with
  | none => (leu, x)
  | some [] => (leu, x)
  | some (l :: C') =>
    if sombraDe (l :: C') ∈ leu then (leu, x)
    else (sombraDe (l :: C') :: leu, virar l.var x)
```

**theorem** `TGLExt.ADescidaComEspectro.passo_ou_estaciona_ou_cresce` (proof elided · prova elidida)

> ★ A análise do passo: ou estaciona, ou registra a sombra nova de uma cláusula da fórmula e move.

```lean
theorem passo_ou_estaciona_ou_cresce {n : ℕ} (φ : CNF n) (leu : List (List (Fin n))) (x : Fin n → Bool) :
    passoComEspectro φ leu x = (leu, x) ∨
      ∃ (l : Literal n) (C' : Clausula n), (l :: C') ∈ φ ∧ sombraDe (l :: C') ∉ leu ∧
        passoComEspectro φ leu x = (sombraDe (l :: C') :: leu, virar l.var x) := …
```

**def** `TGLExt.ADescidaComEspectro.descerComEspectro`

> [DEF] A descida com combustível: `k` aplicações do passo (cada aplicação é o passo do estado anterior).

```lean
def descerComEspectro {n : ℕ} (φ : CNF n) : ℕ → EstadoDescida n → EstadoDescida n
  | 0, st => st
  | k + 1, st => passoComEspectro φ (descerComEspectro φ k st).1 (descerComEspectro φ k st).2
```

**theorem** `TGLExt.ADescidaComEspectro.pinado_persiste` (proof elided · prova elidida)

> A pinagem persiste: estacionado, o estado não sai mais do lugar.

```lean
theorem pinado_persiste {n : ℕ} (φ : CNF n) (st : EstadoDescida n)
    (hp : passoComEspectro φ st.1 st.2 = st) :
    ∀ k : ℕ, descerComEspectro φ k st = st := …
```

**theorem** `TGLExt.ADescidaComEspectro.descer_add` (proof elided · prova elidida)

> A iteração compõe: `b + a` passos são `a` passos depois de `b`.

```lean
theorem descer_add {n : ℕ} (φ : CNF n) (a b : ℕ) (st : EstadoDescida n) :
    descerComEspectro φ (b + a) st = descerComEspectro φ a (descerComEspectro φ b st) := …
```

**theorem** `TGLExt.ADescidaComEspectro.descer_invariante` (proof elided · prova elidida)

> ★ O invariante do laço: as sombras lidas ficam distintas e dentro das sombras das cláusulas; ou já
> estacionou em algum passo `j ≤ k`, ou o comprimento do registro é o inicial mais `k` (um por passo).

```lean
theorem descer_invariante {n : ℕ} (φ : CNF n) :
    ∀ (k : ℕ) (leu : List (List (Fin n))) (x : Fin n → Bool),
      leu.Nodup → leu ⊆ φ.map sombraDe →
      (descerComEspectro φ k (leu, x)).1.Nodup
        ∧ (descerComEspectro φ k (leu, x)).1 ⊆ φ.map sombraDe
        ∧ ((∃ j : ℕ, j ≤ k ∧
              passoComEspectro φ (descerComEspectro φ j (leu, x)).1 (descerComEspectro φ j (leu, x)).2
                = descerComEspectro φ j (leu, x))
            ∨ (descerComEspectro φ k (leu, x)).1.length = leu.length + k) := …
```

**theorem** `TGLExt.ADescidaComEspectro.a_descida_com_espectro_estaciona` (proof elided · prova elidida)

> ★★ **A DESCIDA COM ESPECTRO ESTACIONA**: com combustível igual ao número de cláusulas `|φ|`, partindo
> do registro vazio, o estado alcançado é ponto fixo do passo: a descida está pinada no veredito (nenhuma
> cláusula sem par) ou no poço (a primeira cláusula sem par é vazia ou tem a sombra já lida). Razão: cada
> passo que não estaciona registra uma sombra nova, e as sombras registradas são distintas e estão entre as
> sombras das cláusulas. Leitura [ONTO]: a morte sempre tem onde morrer.

```lean
theorem a_descida_com_espectro_estaciona {n : ℕ} (φ : CNF n) (x : Fin n → Bool) :
    passoComEspectro φ (descerComEspectro φ φ.length ([], x)).1
        (descerComEspectro φ φ.length ([], x)).2
      = descerComEspectro φ φ.length ([], x) := …
```

### `TGLExt.ADescidaPinada` · v415 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ADescidaPinada.lean)

> # A descida pinada: o estado-espectro, o estacionamento e a meia-nat espectral
>
> ## O que a pedra define
>
> O estado-espectro: uma equação espectral é um eixo (as variáveis lidas) e um valor lido; um ponto serve a
> equação quando a paridade dos seus bits acesos no eixo é o valor; o espectro é a lista das equações lidas,
> e um ponto serve o espectro quando serve cada equação. A iteração de um passo sobre os pontos, a involução
> que vira um bit, a dinâmica da descida (passo, eixo da morte, ressurreição) e o contrato `GatesDaDescida`.
>
> Leitura [INPUT/ONTO]: o rastro da imagem é o neutrino, o gradiente, a descida pinada; o passo remove o que
> não tem par; no poço o ponto morre pagando um bit e ressurge do outro lado, lido do espectro acumulado; o
> eixo da morte é lido do ponto morto, não escolhido. A remoção fixa o eixo da projeção transversal no
> ângulo oposto (a primeira lei); pagar um bit é o acoplamento não mínimo; a ressurreição se dá com
> integridade suficiente; a dinâmica é a máquina fixada antes da fórmula. Essas leituras não são teoremas.
>
> ## O que fica provado [REAL no kernel]
>
> 1. `serveEspectro_cons`: servir `e :: S` é servir `e` e servir `S`. Leitura [ONTO]: a leitura nunca
>    desmente a leitura.
> 2. `a_descida_estaciona` (com o auxiliar `a_descida_estaciona_aux`): sob a hipótese `hprog` (fora da altura
>    zero, o passo ou está pinado ou reduz `custoCNF φ` estritamente), existe `k ≤ custoCNF φ x` tal que o
>    ponto `iterar passo k x` tem altura zero ou é ponto fixo do passo (o poço).
> 3. `virar_duplo` e `paridade_virar`: virar duas vezes o bit `j` devolve o ponto; com `a j = true`, virar o
>    bit `j` troca a paridade no eixo `a`.
> 4. ★ `paridade_equilibrada`: com `a j = true` para algum `j`, os pontos do cubo `Fin n → Bool` com paridade
>    `true` no eixo `a` e os com paridade `false` têm o mesmo cardinal (a involução `virar j` é a bijeção).
>    Leitura [ONTO]: a meia-nat espectral; uma leitura com eixo povoado corta o cubo ao meio, vale um bit.
> 5. O contrato `GatesDaDescida`, com os campos D (`progresso`), G (`crescimento`) e T (`transporte`), é uma
>    estrutura de hipóteses; nenhum campo é provado aqui.
>
> ## O que NÃO se afirma
>
> * O contrato `GatesDaDescida`, como está escrito, não é cumprido por NENHUMA dinâmica e nenhum `T`:
>   `TGLExt.AVacuidadeDosContratos.gatesDaDescida_insatisfazivel` [REAL]. Na fórmula da cláusula vazia todo
>   ponto tem custo 1, o progresso obriga a pinagem, e o crescimento pede que a ressurreição sirva um espectro
>   contraditório. Logo um teorema que tome `GatesDaDescida` como hipótese vale no vazio e não diz nada sobre
>   fórmula alguma. Nenhum teorema deste arquivo o toma como hipótese.
> * `paridade_equilibrada` fala do cubo inteiro, não de um espaço residual recortado por um espectro: não se
>   prova aqui que uma equação nova divida ao meio os pontos que servem um espectro já lido.
> * A hipótese `hprog` de `a_descida_estaciona` é cumprida por qualquer passo que fique sempre pinado (por
>   exemplo a identidade), e então `k = 0` já …

**structure** `TGLExt.ADescidaPinada.EquacaoEspectral`

> [DEF] A equação espectral: o eixo (as variáveis lidas) e o valor lido. Leitura [ONTO]: é o que a morte
> lê no poço.

```lean
structure EquacaoEspectral (n : ℕ) where
  eixo : Fin n → Bool
  valor : Bool
```

**def** `TGLExt.ADescidaPinada.paridade`

> [DEF] A paridade do ponto no eixo: a paridade do número de bits acesos onde o eixo está aceso.

```lean
def paridade {n : ℕ} (x : Fin n → Bool) (a : Fin n → Bool) : Bool :=
  ((Finset.univ.filter fun i => a i && x i).card % 2 == 1)
```

**def** `TGLExt.ADescidaPinada.serveEquacao`

> [DEF] O ponto serve a equação: a paridade no eixo é o valor lido.

```lean
def serveEquacao {n : ℕ} (x : Fin n → Bool) (e : EquacaoEspectral n) : Bool :=
  paridade x e.eixo == e.valor
```

**abbrev** `TGLExt.ADescidaPinada.Espectro`

> [DEF] O espectro: a lista das leituras feitas. Leitura [ONTO]: cada morte acrescenta uma equação.

```lean
abbrev Espectro (n : ℕ) := List (EquacaoEspectral n)
```

**def** `TGLExt.ADescidaPinada.serveEspectro`

> [DEF] O ponto serve o espectro: serve cada equação. (O espaço residual é o conjunto dos que servem.)

```lean
def serveEspectro {n : ℕ} (x : Fin n → Bool) (S : Espectro n) : Bool :=
  S.all (serveEquacao x)
```

**theorem** `TGLExt.ADescidaPinada.serveEspectro_cons` (proof elided · prova elidida)

> [REAL] Servir mais uma equação é servir a equação e o espectro.

```lean
theorem serveEspectro_cons {n : ℕ} (x : Fin n → Bool) (e : EquacaoEspectral n) (S : Espectro n) :
    serveEspectro x (e :: S) = (serveEquacao x e && serveEspectro x S) := …
```

**def** `TGLExt.ADescidaPinada.iterar`

> [DEF] A iteração do passo: `k` aplicações do passo ao ponto.

```lean
def iterar (passo : (Fin n → Bool) → Fin n → Bool) : ℕ → (Fin n → Bool) → (Fin n → Bool)
  | 0, x => x
  | k + 1, x => iterar passo k (passo x)
```

**theorem** `TGLExt.ADescidaPinada.a_descida_estaciona_aux` (proof elided · prova elidida)

> [REAL] Auxiliar do estacionamento, por indução numa cota `m` da altura.

```lean
theorem a_descida_estaciona_aux (passo : (Fin n → Bool) → Fin n → Bool) (φ : CNF n)
    (hprog : ∀ x, custoCNF φ x ≠ 0 → passo x = x ∨ custoCNF φ (passo x) < custoCNF φ x) :
    ∀ m : ℕ, ∀ x : Fin n → Bool, custoCNF φ x ≤ m →
      ∃ k : ℕ, k ≤ custoCNF φ x ∧
        (custoCNF φ (iterar passo k x) = 0 ∨ passo (iterar passo k x) = iterar passo k x) := …
```

**theorem** `TGLExt.ADescidaPinada.a_descida_estaciona` (proof elided · prova elidida)

> ★ [REAL] **A DESCIDA ESTACIONA**: com um passo que, fora da altura zero, ou está pinado ou reduz a
> altura estritamente, existe `k ≤ custoCNF φ x` tal que o ponto `iterar passo k x` tem altura zero (o
> veredito) ou é ponto fixo do passo (o poço). A altura é o custo da fórmula do kernel.

```lean
theorem a_descida_estaciona (passo : (Fin n → Bool) → Fin n → Bool) (φ : CNF n)
    (hprog : ∀ x, custoCNF φ x ≠ 0 → passo x = x ∨ custoCNF φ (passo x) < custoCNF φ x)
    (x : Fin n → Bool) :
    ∃ k : ℕ, k ≤ custoCNF φ x ∧
      (custoCNF φ (iterar passo k x) = 0 ∨ passo (iterar passo k x) = iterar passo k x) := …
```

**def** `TGLExt.ADescidaPinada.virar`

> [DEF] A involução da fibra: virar o bit `j` do ponto.

```lean
def virar {n : ℕ} (j : Fin n) (x : Fin n → Bool) : Fin n → Bool := Function.update x j (! x j)
```

**theorem** `TGLExt.ADescidaPinada.virar_duplo` (proof elided · prova elidida)

> [REAL] Virar duas vezes devolve o ponto.

```lean
theorem virar_duplo {n : ℕ} (j : Fin n) (x : Fin n → Bool) : virar j (virar j x) = x := …
```

**theorem** `TGLExt.ADescidaPinada.filtro_virar` (proof elided · prova elidida)

> [REAL] O filtro da paridade sob a involução: com o bit `j` aceso no eixo, o filtro do ponto virado é o
> filtro do ponto menos `j` (se `x j`) ou mais `j` (se não). Auxiliar de `paridade_virar`.

```lean
theorem filtro_virar {n : ℕ} (x a : Fin n → Bool) (j : Fin n) (hj : a j = true) :
    (Finset.univ.filter fun i => a i && virar j x i)
      = (if x j then (Finset.univ.filter fun i => a i && x i).erase j
        else insert j (Finset.univ.filter fun i => a i && x i)) := …
```

**theorem** `TGLExt.ADescidaPinada.paridade_virar` (proof elided · prova elidida)

> ★ [REAL] Virar um bit do eixo troca a paridade.

```lean
theorem paridade_virar {n : ℕ} (x a : Fin n → Bool) (j : Fin n) (hj : a j = true) :
    paridade (virar j x) a = ! paridade x a := …
```

**theorem** `TGLExt.ADescidaPinada.paridade_equilibrada` (proof elided · prova elidida)

> ★★ [REAL] **A MEIA-NAT ESPECTRAL**: com um eixo povoado (`a j = true`), os pontos do cubo com paridade
> `true` e os com paridade `false` têm o mesmo cardinal; a involução de virar o bit `j` é a bijeção. O
> enunciado é sobre o cubo inteiro, não sobre o espaço residual de um espectro. Leitura [ONTO]: uma leitura
> com eixo povoado corta o cubo ao meio, vale um bit.

```lean
theorem paridade_equilibrada {n : ℕ} (a : Fin n → Bool) (j : Fin n) (hj : a j = true) :
    Fintype.card {x : Fin n → Bool // paridade x a = true}
      = Fintype.card {x : Fin n → Bool // paridade x a = false} := …
```

**structure** `TGLExt.ADescidaPinada.DinamicaDaDescida`

> [DEF] A dinâmica da descida: o passo, o eixo da morte e a ressurreição, como funções quaisquer da
> fórmula. Leitura [ONTO]: o passo é a remoção do que não tem par; o eixo da morte é a solução transversal no
> poço, lida do ponto morto; a ressurreição é o ponto do outro lado, lido do espectro acumulado.

```lean
structure DinamicaDaDescida (n : ℕ) where
  passo : CNF n → (Fin n → Bool) → Fin n → Bool
  eixoDaMorte : CNF n → (Fin n → Bool) → (Fin n → Bool)
  ressurreicao : CNF n → Espectro n → (Fin n → Bool)
```

**def** `TGLExt.ADescidaPinada.estaPinado`

> [DEF] O poço é o estacionamento dinâmico: o passo pinado não move o ponto.

```lean
def estaPinado {n : ℕ} (d : DinamicaDaDescida n) (φ : CNF n) (x : Fin n → Bool) : Prop :=
  d.passo φ x = x
```

**structure** `TGLExt.ADescidaPinada.GatesDaDescida`

> ★★ [DEF] **OS GATES DA DESCIDA**: um contrato de hipóteses nomeadas; nenhum campo é provado aqui.
> 
> - **D (`progresso`):** fora da altura zero, o passo ou está pinado ou reduz a altura estritamente.
> - **G (`crescimento`):** para todo espectro `S` e todo ponto pinado `x` de altura não nula, a ressurreição
>   em `S` serve `S` acrescido da equação nova (o eixo da morte de `x` e a paridade de `x` nesse eixo).
> - **T (`transporte`):** uma proposição dada como parâmetro; leitura [INPUT]: o custo de computar o passo,
>   o eixo e a ressurreição na fita.
> 
> Limite [REAL]: nenhuma dinâmica e nenhum `T` cumprem este contrato como está escrito
> (`TGLExt.AVacuidadeDosContratos.gatesDaDescida_insatisfazivel`); um teorema que o tome como hipótese vale
> no vazio e não diz nada sobre fórmula alguma.

```lean
structure GatesDaDescida {n : ℕ} (d : DinamicaDaDescida n) (T : Prop) : Prop where
  progresso : ∀ (φ : CNF n) (x : Fin n → Bool),
    custoCNF φ x ≠ 0 → estaPinado d φ x ∨ custoCNF φ (d.passo φ x) < custoCNF φ x
  crescimento : ∀ (φ : CNF n) (S : Espectro n) (x : Fin n → Bool),
    estaPinado d φ x → custoCNF φ x ≠ 0 →
    serveEspectro (d.ressurreicao φ S)
      (S ++ [⟨d.eixoDaMorte φ x, paridade x (d.eixoDaMorte φ x)⟩]) = true
  transporte : T
```

### `TGLExt.ADescidaPinadaEmMemoria` · v415 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ADescidaPinadaEmMemoria.lean)

> # A busca com a poda e o livro das portas
>
> ## O que é
>
> A busca com a poda (`APodaFechaOContorno`) com um quarto componente no estado: o livro das portas tentadas, o registro global
> de cada porta registrada, que só cresce.
>
> ## O que fica provado [REAL]
>
> 1. `lacoComPodaM`, `processoComPodaM` [DEF]: a busca com o livro.
> 2. ★ `lacoComPodaM_passo`: o passo ou termina com o livro intacto (eco ou silêncio), ou registra uma porta.
> 3. ★★ `a_memoria_so_cresce`: o livro ao fim nunca é menor que no início (por indução).
> 4. ★★ `a_medida_o_livro_e_fino`: o tamanho do livro ao fim, medido por `decide`: três portas em `phiTrap`, quatro e cinco nas
>    armadilhas encadeadas de profundidade dois e três, uma ou duas nas fórmulas pequenas.
> 5. ★★ `a_medida_a_memoria_e_fiel_e_honesta`: com o livro, a busca responde com eco em `phiTrap`, `phiCE`, `phiFofa2` e
>    `phiCadeia`, e com silêncio numa fórmula sem solução de uma variável (por `decide`).
>
> ## O que NÃO se afirma
>
> * Uma cota para o tamanho do livro em toda fórmula: segue [OPEN].
> * Que a busca responda com eco em toda fórmula que tem solução: segue [OPEN].
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.ADescidaPinadaEmMemoria.lacoComPodaM`

> [DEF] **O laço com a poda e o livro da memória**: o quarto componente do estado é o registro global
> das portas tentadas — só cresce. A descida pinada em forma de memória.

```lean
def lacoComPodaM {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → List (Espectro2 n × List (Literal n)) → List (Literal n) →
      (Option (Fin n → Bool)) × Espectro2 n × List (Literal n)
  | 0, S, x, _, mem => (if custoCNF φ x = 0 then some x else none, S, mem)
  | fuel + 1, S, x, pilha, mem =>
    let w := …
```

**def** `TGLExt.ADescidaPinadaEmMemoria.processoComPodaM`

> [DEF] O processo com a poda e o livro: o campo fala o fecho; o laço corre do livro vazio.

```lean
def processoComPodaM {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :=
  let S₀ := fechoDoCampo φ (n + 2) []
  lacoComPodaM φ fuel S₀ (ressurreicaoConstrutiva S₀) [] []
```

**theorem** `TGLExt.ADescidaPinadaEmMemoria.lacoComPodaM_passo` (proof elided · prova elidida)

> ★ **O PASSO COM MEMÓRIA, DE UMA VEZ**: o laço ou termina com a memória intacta (eco ou silêncio), ou
> sobe sem registrar (a subida sem porta), ou registra uma porta e segue (a morte ou a revisão).

```lean
theorem lacoComPodaM_passo {n : ℕ} (φ : CNF n) (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool)
    (pilha : List (Espectro2 n × List (Literal n))) (mem : List (Literal n)) :
    (∃ w : Fin n → Bool, lacoComPodaM φ (fuel + 1) S x pilha mem = (some w, S, mem))
    ∨ (∃ S₁ : Espectro2 n, lacoComPodaM φ (fuel + 1) S x pilha mem = (none, S₁, mem))
    ∨ (∃ (S₁ : Espectro2 n) (x₁ : Fin n → Bool) (pilha₁ : List (Espectro2 n × List (Literal n))),
        lacoComPodaM φ (fuel + 1) S x pilha mem = lacoComPodaM φ fuel S₁ x₁ pilha₁ mem)
    ∨ (∃ (r : Literal n) (S₁ : Espectro2 n) (x₁ : Fin n → Bool)
        (pilha₁ : List (Espectro2 n × List (Literal n))),
        lacoComPodaM φ (fuel + 1) S x pilha mem = lacoComPodaM φ fuel S₁ x₁ pilha₁ (r :: mem)) := …
```

**theorem** `TGLExt.ADescidaPinadaEmMemoria.a_memoria_so_cresce` (proof elided · prova elidida)

> ★★ **A MEMÓRIA SÓ CRESCE**: o livro das portas tentadas ao fim nunca é menor que no início — a
> descida pinada em forma de memória, por indução sobre o passo.

```lean
theorem a_memoria_so_cresce {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool)
      (pilha : List (Espectro2 n × List (Literal n))) (mem : List (Literal n)),
      ((lacoComPodaM φ fuel S x pilha mem).2.2).length ≥ mem.length := …
```

**def** `TGLExt.ADescidaPinadaEmMemoria.oLivroAoFim`

> [MEDIDA] O tamanho do livro ao fim.

```lean
def oLivroAoFim {n : ℕ} (φ : CNF n) (fuel : ℕ) : ℕ :=
  (processoComPodaM φ fuel (fun _ => false)).2.2.length
```

**theorem** `TGLExt.ADescidaPinadaEmMemoria.a_medida_o_livro_e_fino` (proof elided · prova elidida)

> ★★ **O LIVRO É FINO**: o número de portas tentadas nos muros e na família profunda — a memória fica
> fina onde o campo a guarda.

```lean
theorem a_medida_o_livro_e_fino :
    oLivroAoFim phiTrap 12 = 3
    ∧ oLivroAoFim phiTrap2 20 = 4
    ∧ oLivroAoFim phiTrap3 30 = 5
    ∧ oLivroAoFim phiCE 12 = 1
    ∧ oLivroAoFim phiFofa2 12 = 2
    ∧ oLivroAoFim phiFofa 12 = 1 := …
```

**theorem** `TGLExt.ADescidaPinadaEmMemoria.a_medida_a_memoria_e_fiel_e_honesta` (proof elided · prova elidida)

> ★★ **A MEMÓRIA É FIEL E HONESTA**: com o livro, o eco e o silêncio ficam certos — os três muros
> ecoam, a insatisfazível cala, a cadeia resolve.

```lean
theorem a_medida_a_memoria_e_fiel_e_honesta :
    (processoComPodaM phiTrap 12 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaM phiCE 12 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaM phiFofa2 12 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaM ([[⟨0, true⟩], [⟨0, false⟩]] : CNF 1) 12 (fun _ => false)).1 = none
    ∧ (processoComPodaM phiCadeia 12 (fun _ => false)).1.isSome = true := …
```

### `TGLExt.ADirecaoEDado` · v415 · 26 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ADirecaoEDado.lean)

> # A DIREÇÃO É DADO (fiação de conta elementar)
>
> O QUE É. A torção tracial do kernel (`TGLExt.TracialTorsion`) na métrica PLANA, com o vetor da torção
> tratado como DADO: um covetor A qualquer, CONSTANTE em x, e não a direção de uma onda escolhida. A
> métrica é plana; a conexão com torção NÃO é (tem curvatura). Três blocos:
> * para todo dado A, na geometria em coordenadas do kernel: Ricci = 2·(A⊗A − N·eta4), escalar = −6·N e
>   Einstein = 2·A⊗A + N·eta4, com N = A·A o tamanho do dado; o termo proporcional à métrica some se, e
>   só se, N = 0 (dado nulo, inclusive o dado zero). O conteúdo está em T5; T6 só lê uma entrada de eta4;
> * sem referente: escrito como amplitude vezes direção, um covetor tem todas as amplitudes positivas, e
>   só elas. Essa folga é de QUALQUER direção, não só da luz. O que distingue a
>   luz é que ela não tem tamanho próprio (N = 0 para toda reescala): quando a direção tem tamanho 1, a
>   métrica fixa a amplitude a menos do sinal (mu² = N); ao longo da onda não fixa. Com um referente n
>   que normaliza a direção (w·n = 1), a amplitude é uma só, A·n: é álgebra linear de uma linha, a
>   amplitude é RELATIVA ao n escolhido, e n é dado de fora, não derivado aqui (trocar n troca a
>   amplitude);
> * observador: reescalar a direção por s leva a amplitude a lam/s e a escala a s·ell; o produto fica.
>   É identidade de corpo: com a amplitude da Ponte, thetaMiguel β / (3·ell), o produto é
>   thetaMiguel β / 3 por DEFINIÇÃO da amplitude. Nenhum teorema liga a escala da direção ao ell da
>   Ponte, e a palavra fase não é definida neste arquivo.
>
> ANALOGIAS NO KERNEL (analogias de forma, não espelhos; nenhuma é usada nas provas, e não há lema
> que as ligue a este arquivo): `invariance_does_not_fix_area` (lote 045: sob as hipóteses de lá, a
> covariância sozinha não seleciona um valor comum de área; o teorema exibe a escala 2, e a família de
> todas as escalas positivas vem de `form_invariant_scale` e `scaled_form_areas_distinct`);
> `the_unit_is_the_axiom` (v334: o traço 1 no par fixa a forma e a área ½); `the_word_fixes_the_place`
> (v334) e `the_bireference_of_the_name` (v292), em que referente é a leitura que separa: aqui referente
> é só um vetor n com w·n = 1 (homônimo; não encadear); `the_angle_reaches_the_metric` (reescreve β como
> sen²θ_M no fator de entropia de FLRW; aqui o ângulo entra linear, pela amplitude).
>
> O QUE NÃO É.
> * Não trata os infinitos da teoria de campos nem renormalização: é álgebra elementar deste exemplo.
>   T8 a T10 são álgebra de corpo e linear; o que contam é o que é dado e o que é referente, não prova nova.
> * Não é o teorema de área (que não é torção: usa conexão simétrica e área métrica).
> * Não define o Hamiltoniano oculto: o dado é um covetor A (ou um vetor n) qualquer.
> * Não deriva o tamanho do dado nem o liga a β; o valor de thetaMiguel β só aparece como o produto
>   preservado, por definição da amplitude da Ponte.
> * Não prova a compatibilidade métrica da conexão (vem de `contortion_metric_compatible` do kernel);
>   que `eta4` é a próp …

**theorem** `TGLExt.ADirecaoEDado.eta4_simetrica` (proof elided · prova elidida)

> A métrica de Minkowski do kernel é simétrica (auxiliar; copiado do molde).

```lean
theorem eta4_simetrica (i j : Fin 4) : eta4 i j = eta4 j i := …
```

**def** `TGLExt.ADirecaoEDado.conexaoDoDadoNaMetricaPlana`

> D1. A conexão com a torção tracial ao longo de um DADO A (covetor qualquer, constante),
>     sobre a métrica plana: `Gamma x i r j` é Γ^r_{ij} (i é a direção da derivada),
>     `Γ^r_{ij} = δ^r_i A_j − eta4 i j · A^r` com `A^r = ∑ d, eta4 r d · A d`. É constante em x.
>     A métrica é plana; esta conexão não é: tem curvatura (T3).

```lean
def conexaoDoDadoNaMetricaPlana (A : Coordinate4) : ConnectionField4 :=
  fun _ i r j => TGLExt.TracialTorsion.kd r i * A j - eta4 i j * (∑ d, eta4 r d * A d)
```

**def** `TGLExt.ADirecaoEDado.tamanhoDoDado`

> D2. O tamanho do dado: `N = A·A = tensorQuad eta4 A`.

```lean
def tamanhoDoDado (A : Coordinate4) : ℝ := tensorQuad eta4 A
```

**theorem** `TGLExt.ADirecaoEDado.a_conexao_do_dado_e_a_contorcao_do_kernel` (proof elided · prova elidida)

> T0. A conexão do dado é, ponto a ponto, a contorção `Kmix` do kernel
>     (`TGLExt.TracialTorsion`) aplicada à métrica `eta4` e à sua inversa (que é a própria `eta4`:
>     `eta4_mul_self`, no kernel; citado, não usado).

```lean
theorem a_conexao_do_dado_e_a_contorcao_do_kernel (A : Coordinate4) (x : Coordinate4) (i r j : Fin 4) :
    conexaoDoDadoNaMetricaPlana A x i r j =
      TGLExt.TracialTorsion.Kmix (fun p q => eta4 p q) (fun p q => eta4 p q) A r i j := …
```

**theorem** `TGLExt.ADirecaoEDado.a_torcao_do_dado_e_a_tracial` (proof elided · prova elidida)

> T1. A torção da conexão do dado é a torção tracial do kernel:
>     `Γ^r_{ij} − Γ^r_{ji} = T^r_{ij}`.

```lean
theorem a_torcao_do_dado_e_a_tracial (A : Coordinate4) (x : Coordinate4) (i r j : Fin 4) :
    conexaoDoDadoNaMetricaPlana A x i r j - conexaoDoDadoNaMetricaPlana A x j r i =
      TGLExt.TracialTorsion.torsion A r i j := …
```

**theorem** `TGLExt.ADirecaoEDado.o_tamanho_do_dado_e_a_norma_do_kernel` (proof elided · prova elidida)

> T2. O tamanho do dado é a norma do kernel (`TGLExt.TracialTorsion.normSq`) com a métrica
>     inversa `eta4`.

```lean
theorem o_tamanho_do_dado_e_a_norma_do_kernel (A : Coordinate4) :
    tamanhoDoDado A = TGLExt.TracialTorsion.normSq (fun p q => eta4 p q) A := …
```

**theorem** `TGLExt.ADirecaoEDado.o_tamanho_do_dado_em_componentes` (proof elided · prova elidida)

> T2, em componentes: `N = A0² − A1² − A2² − A3²`.

```lean
theorem o_tamanho_do_dado_em_componentes (A : Coordinate4) :
    tamanhoDoDado A = A 0 ^ 2 - A 1 ^ 2 - A 2 ^ 2 - A 3 ^ 2 := …
```

**theorem** `TGLExt.ADirecaoEDado.o_tamanho_e_homogeneo` (proof elided · prova elidida)

> O tamanho é QUADRÁTICO na amplitude: `N(c • v) = c² · N(v)`.

```lean
theorem o_tamanho_e_homogeneo (c : ℝ) (v : Coordinate4) :
    tamanhoDoDado (c • v) = c ^ 2 * tamanhoDoDado v := …
```

**theorem** `TGLExt.ADirecaoEDado.o_jato_da_conexao_do_dado` (proof elided · prova elidida)

> Uma conexão constante tem jato nulo (copiado do molde, para o dado).

```lean
theorem o_jato_da_conexao_do_dado (A : Coordinate4) (x : Coordinate4) (k i : Fin 4) :
    connectionFirstJet (conexaoDoDadoNaMetricaPlana A) x k i = 0 := …
```

**theorem** `TGLExt.ADirecaoEDado.o_ricci_do_dado` (proof elided · prova elidida)

> T3 ★. O Ricci do dado: `2·(A⊗A − N·eta4)`.

```lean
theorem o_ricci_do_dado (A : Coordinate4) (x : Coordinate4) :
    coordinateRicci (conexaoDoDadoNaMetricaPlana A) x =
      (2 : ℝ) • (Matrix.vecMulVec A A - tamanhoDoDado A • eta4) := …
```

**theorem** `TGLExt.ADirecaoEDado.o_escalar_do_dado` (proof elided · prova elidida)

> T4. O escalar do dado: `−6·N`.

```lean
theorem o_escalar_do_dado (A : Coordinate4) (x : Coordinate4) :
    coordinateScalarCurvature (fun _ => eta4) (conexaoDoDadoNaMetricaPlana A) x =
      -6 * tamanhoDoDado A := …
```

**theorem** `TGLExt.ADirecaoEDado.o_einstein_do_dado` (proof elided · prova elidida)

> T5 ★★. O Einstein do dado em métrica plana: `2·A⊗A + N·eta4`.

```lean
theorem o_einstein_do_dado (A : Coordinate4) (x : Coordinate4) :
    geometricEinsteinTensor (fun _ => eta4) (fun _ => eta4) (conexaoDoDadoNaMetricaPlana A) x =
      (2 : ℝ) • Matrix.vecMulVec A A + tamanhoDoDado A • eta4 := …
```

**theorem** `TGLExt.ADirecaoEDado.o_termo_da_metrica_some_sse_o_dado_e_luz` (proof elided · prova elidida)

> T6 ★★. O termo proporcional à métrica some se, e só se, `N = 0` (dado nulo, inclusive o
>     dado zero): o Einstein do dado é `2·A⊗A` exatamente quando `tamanhoDoDado A = 0`.
>     O conteúdo é T5; aqui só se lê a entrada (0,0) de `eta4`.

```lean
theorem o_termo_da_metrica_some_sse_o_dado_e_luz (A : Coordinate4) (x : Coordinate4) :
    geometricEinsteinTensor (fun _ => eta4) (fun _ => eta4) (conexaoDoDadoNaMetricaPlana A) x =
        (2 : ℝ) • Matrix.vecMulVec A A ↔ tamanhoDoDado A = 0 := …
```

**def** `TGLExt.ADirecaoEDado.nTemporal`

> O covetor temporal `n = (1, 0, 0, 0)` (copiado do molde).

```lean
def nTemporal : Coordinate4 := ![1, 0, 0, 0]
```

**theorem** `TGLExt.ADirecaoEDado.o_dado_ao_longo_da_onda` (proof elided · prova elidida)

> T7. O dado ao longo da onda é luz (`N = 0`) e o Einstein é `2·lam²·w⊗w`.

```lean
theorem o_dado_ao_longo_da_onda (lam : ℝ) (x : Coordinate4) :
    tamanhoDoDado (lam • waveCovector) = 0 ∧
    geometricEinsteinTensor (fun _ => eta4) (fun _ => eta4)
      (conexaoDoDadoNaMetricaPlana (lam • waveCovector)) x =
        (2 * lam ^ 2) • Matrix.vecMulVec waveCovector waveCovector := …
```

**theorem** `TGLExt.ADirecaoEDado.o_dado_ao_longo_do_tempo` (proof elided · prova elidida)

> T7 (controle). O dado ao longo do tempo tem `N = alfa²` e o Einstein é
>     `2·alfa²·n⊗n + alfa²·eta4`: aparece o termo proporcional à métrica.

```lean
theorem o_dado_ao_longo_do_tempo (alfa : ℝ) (x : Coordinate4) :
    tamanhoDoDado (alfa • nTemporal) = alfa ^ 2 ∧
    geometricEinsteinTensor (fun _ => eta4) (fun _ => eta4)
      (conexaoDoDadoNaMetricaPlana (alfa • nTemporal)) x =
        (2 * alfa ^ 2) • Matrix.vecMulVec nTemporal nTemporal + alfa ^ 2 • eta4 := …
```

**theorem** `TGLExt.ADirecaoEDado.sem_referente_toda_amplitude_positiva_serve` (proof elided · prova elidida)

> T8. Sem referente: para qualquer amplitude positiva `mu` existe uma escala positiva `s`
>     tal que `mu • (s • w) = lam • w`: o MESMO covetor ao longo da onda tem todas as amplitudes.
>     A prova não usa que a direção é nula: vale para qualquer vetor no lugar de `waveCovector`. O
>     que é próprio da luz está em `a_luz_nao_tem_tamanho_proprio`, mais abaixo.

```lean
theorem sem_referente_toda_amplitude_positiva_serve (lam mu : ℝ) (hlam : 0 < lam) (hmu : 0 < mu) :
    ∃ s : ℝ, 0 < s ∧ mu • (s • waveCovector) = lam • waveCovector := …
```

**theorem** `TGLExt.ADirecaoEDado.as_amplitudes_sem_referente_nao_sao_limitadas` (proof elided · prova elidida)

> T8. Sem referente, o conjunto das amplitudes não é limitado superiormente.

```lean
theorem as_amplitudes_sem_referente_nao_sao_limitadas (lam : ℝ) (hlam : 0 < lam) :
    ¬ BddAbove {mu : ℝ | ∃ s : ℝ, 0 < s ∧ mu • (s • waveCovector) = lam • waveCovector} := …
```

**theorem** `TGLExt.ADirecaoEDado.as_amplitudes_sem_referente_chegam_perto_de_zero` (proof elided · prova elidida)

> T8. Sem referente, as amplitudes chegam perto de zero.

```lean
theorem as_amplitudes_sem_referente_chegam_perto_de_zero (lam : ℝ) (hlam : 0 < lam) :
    ∀ eps > 0, ∃ mu : ℝ, 0 < mu ∧ mu < eps ∧
      ∃ s : ℝ, 0 < s ∧ mu • (s • waveCovector) = lam • waveCovector := …
```

**theorem** `TGLExt.ADirecaoEDado.as_amplitudes_sem_referente_sao_os_positivos` (proof elided · prova elidida)

> O conjunto das amplitudes sem referente é EXATAMENTE o dos reais positivos.

```lean
theorem as_amplitudes_sem_referente_sao_os_positivos (lam : ℝ) (hlam : 0 < lam) :
    {mu : ℝ | ∃ s : ℝ, 0 < s ∧ mu • (s • waveCovector) = lam • waveCovector} = Set.Ioi 0 := …
```

**theorem** `TGLExt.ADirecaoEDado.a_metrica_fixa_a_amplitude_se_nao_e_luz` (proof elided · prova elidida)

> Quando a direção tem tamanho próprio (`N(v) = 1`), a MÉTRICA fixa a amplitude a
>     menos do sinal: `mu • v = A` implica `mu² = N(A)`. Não é preciso referente de fora.

```lean
theorem a_metrica_fixa_a_amplitude_se_nao_e_luz (v A : Coordinate4) (mu : ℝ)
    (hv : tamanhoDoDado v = 1) (h : mu • v = A) : mu ^ 2 = tamanhoDoDado A := …
```

**theorem** `TGLExt.ADirecaoEDado.a_luz_nao_tem_tamanho_proprio` (proof elided · prova elidida)

> A luz não tem tamanho próprio: toda reescala do covetor da onda tem `N = 0`; logo
>     nenhuma reescala dele tem tamanho 1, e a métrica não fixa a amplitude ao longo da onda.

```lean
theorem a_luz_nao_tem_tamanho_proprio (s : ℝ) :
    tamanhoDoDado (s • waveCovector) = 0 ∧ tamanhoDoDado (s • waveCovector) ≠ 1 := …
```

**theorem** `TGLExt.ADirecaoEDado.com_o_referente_a_amplitude_e_uma_so` (proof elided · prova elidida)

> T9. Com um referente `n` que normaliza a direção (`w'·n = 1`), a amplitude é única:
>     `mu • w' = A` implica `mu = A·n`. Álgebra linear de uma linha; a amplitude é relativa ao `n`
>     escolhido.

```lean
theorem com_o_referente_a_amplitude_e_uma_so (n w' A : Coordinate4) (mu : ℝ)
    (hn : w' ⬝ᵥ n = 1) (h : mu • w' = A) : mu = A ⬝ᵥ n := …
```

**theorem** `TGLExt.ADirecaoEDado.com_o_referente_a_amplitude_existe` (proof elided · prova elidida)

> T9. Com o referente, a amplitude existe quando `A·n ≠ 0`: há `w'` com `w'·n = 1` e
>     `(A·n) • w' = A`. Todo `n` com `A·n ≠ 0` serve, e a amplitude muda com `n`: a folga passou de
>     `s` para `n`, e `n` é dado de fora, não derivado aqui.

```lean
theorem com_o_referente_a_amplitude_existe (n A : Coordinate4) (hA : A ⬝ᵥ n ≠ 0) :
    ∃ w' : Coordinate4, w' ⬝ᵥ n = 1 ∧ (A ⬝ᵥ n) • w' = A := …
```

**theorem** `TGLExt.ADirecaoEDado.amplitude_e_escala_mudam_juntas` (proof elided · prova elidida)

> T10. Reescalar a direção por `s ≠ 0` leva a amplitude a `lam/s` e a escala a `s·ell`:
>     o produto fica, e o covetor fica. Identidade de corpo.

```lean
theorem amplitude_e_escala_mudam_juntas (lam s ell : ℝ) (hs : s ≠ 0) :
    (lam / s) * (s * ell) = lam * ell ∧ (lam / s) • (s • waveCovector) = lam • waveCovector := …
```

**theorem** `TGLExt.ADirecaoEDado.o_produto_amplitude_escala_e_theta_sobre_tres` (proof elided · prova elidida)

> T10. Com a amplitude da Ponte `thetaMiguel β / (3·ell)`, o produto da amplitude pela
>     escala reescalada é `thetaMiguel β / 3`, e a amplitude reescalada é a de `ell` dividida por `s`.
>     É identidade de corpo e vale por DEFINIÇÃO da amplitude; o valor de `thetaMiguel β` não é
>     usado; nenhum teorema liga a escala da direção ao `ell` da Ponte. O nome antigo dizia fase e ângulo,
>     mais do que o tipo prova, e foi trocado.

```lean
theorem o_produto_amplitude_escala_e_theta_sobre_tres (β s ell : ℝ) (hs : s ≠ 0) (hell : ell ≠ 0) :
    thetaMiguel β / (3 * (s * ell)) * (s * ell) = thetaMiguel β / 3 ∧
    thetaMiguel β / (3 * (s * ell)) = thetaMiguel β / (3 * ell) / s := …
```

### `TGLExt.ADualidade` · v415 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ADualidade.lean)

> # A dualidade em GF(2): o eixo fora do span toma os dois valores dentro de um resíduo habitado
>
> ## O que é
>
> O cubo booleano `Fin n → Bool` lido como o espaço vetorial `Fin n → ZMod 2`; o eixo como funcional linear (a forma
> bilinear simétrica de GF(2), o produto escalar `∑ a i * x i`; não é produto interno no sentido estrito, porque em
> GF(2) não é definida positiva); a paridade de um ponto num eixo como o valor desse funcional; e o teorema do
> aniquilador duplo do Mathlib (`Subspace.dualCoannihilator_dualAnnihilator_eq`) [KNOWN, álgebra linear em dimensão
> finita] trazido ao vocabulário de `AMorteEARessurreicao` e `AParedeDoSpan` (`paridade2`, `leitura2`, `xorComb`,
> `eixoNoSpan`).
>
> ## O que fica provado [REAL]
>
> 1. `comoVetor`, `comoPonto` [INPUT, definições] e `comoVetor_ida_e_volta`, `comoPonto_ida_e_volta`: as duas
>    traduções entre o cubo booleano e `Fin n → ZMod 2` são inversas uma da outra.
> 2. `funcDe` [INPUT, definição: o funcional do eixo, soma de `a i • proj i`], `funcDe_apply` (o valor é
>    `∑ a i * x i`), `funcDe_zero`, `funcDeMap` (a ida do eixo ao funcional é linear), `funcDe_inj` (é injetiva) e
>    ★ `paridade2_e_o_funcional`: `paridade2 x a = funcDe (comoVetor a) (comoVetor x)`, isto é, a paridade é o
>    funcional do eixo `a` aplicado a `x`.
> 3. `funcDe_xorPonto`: a tradução leva o xor de pontos à soma em GF(2). `xorPonto_zero`: o ponto zero é neutro no
>    xor de pontos. `xorComb_nil`, `xorComb_de_iniciado`, `xorComb_append`, `xorComb_un`: a aritmética do xor de
>    listas. `leitura2_zeros_sse`: a leitura é toda zero sse cada eixo da lista lê zero.
> 4. `o_funcional_no_span_extrai_o_eixo`: se o funcional de `a` está no span dos funcionais dos eixos da lista,
>    então `eixoNoSpan axes a`.
> 5. ★★ `a_dualidade`: se o eixo `a` lê zero em todo ponto cuja leitura pela lista `axes` é toda zero (o núcleo da
>    leitura), então `eixoNoSpan axes a`. É a inclusão não trivial de «o aniquilador do núcleo é o span das linhas».
>    Na tradução, o núcleo da leitura é o coaniquilador `Φ.dualCoannihilator` do span `Φ` dos funcionais dos eixos da
>    lista: a prova põe o funcional de `a` em `Φ.dualCoannihilator.dualAnnihilator`, aplica a esse `Φ` o teorema
>    `Subspace.dualCoannihilator_dualAnnihilator_eq` (que dá `Φ`) e volta ao eixo por
>    `o_funcional_no_span_extrai_o_eixo`.
> 6. ★★ `o_eixo_transversal_divide`: com as hipóteses `¬ eixoNoSpan axes a` (o eixo fora do span) e
>    `leitura2 axes x₀ = vals` para algum `x₀` (o resíduo de valores `vals` é habitado), existe no resíduo um ponto
>    de paridade 0 no eixo `a` e outro de paridade 1.
>
> Leitura [ONTO]: o eixo transversal lido é a poda que divide o resíduo; é o tetelestai: opera o recibo, a
> transcrição. O teorema 6 dá condições suficientes para essa divisão.
>
> ## O que NÃO se afirma
>
> * O teorema 6 prova só a direção suficiente: eixo fora do span e resíduo habitado implicam que o eixo toma os dois
>   valores. A recíproca (com o eixo no span, a paridade é constante no resíduo `leitura2 axes x = vals`) não é
>   provad …

**def** `TGLExt.ADualidade.comoVetor`

> [DEF] O ponto como vetor GF(2).

```lean
def comoVetor {n : ℕ} (x : Fin n → Bool) : Fin n → ZMod 2 := fun i => if x i then 1 else 0
```

**def** `TGLExt.ADualidade.comoPonto`

> [DEF] O vetor como ponto.

```lean
def comoPonto {n : ℕ} (v : Fin n → ZMod 2) : Fin n → Bool := fun i => v i == 1
```

**theorem** `TGLExt.ADualidade.comoVetor_ida_e_volta` (proof elided · prova elidida)

> A ida e a volta do ponto. (Auxiliar da ponte.)

```lean
theorem comoVetor_ida_e_volta {n : ℕ} (x : Fin n → Bool) : comoPonto (comoVetor x) = x := …
```

**theorem** `TGLExt.ADualidade.comoPonto_ida_e_volta` (proof elided · prova elidida)

> A ida e a volta do vetor. (Auxiliar da ponte.)

```lean
theorem comoPonto_ida_e_volta {n : ℕ} (v : Fin n → ZMod 2) : comoVetor (comoPonto v) = v := …
```

**def** `TGLExt.ADualidade.funcDe`

> [DEF] O funcional do eixo: a forma bilinear de GF(2) (o produto escalar `∑ a i * x i`) com o eixo fixado.

```lean
def funcDe {n : ℕ} (a : Fin n → ZMod 2) : Module.Dual (ZMod 2) (Fin n → ZMod 2) :=
  ∑ i : Fin n, (a i) • LinearMap.proj i
```

**theorem** `TGLExt.ADualidade.funcDe_apply` (proof elided · prova elidida)

> O funcional aplicado é a soma dos produtos. (Auxiliar da ponte.)

```lean
theorem funcDe_apply {n : ℕ} (a x : Fin n → ZMod 2) : funcDe a x = ∑ i : Fin n, a i * x i := …
```

**theorem** `TGLExt.ADualidade.paridade2_e_o_funcional` (proof elided · prova elidida)

> ★ A paridade é o funcional: `paridade2 x a` é o funcional do eixo `a` (a forma bilinear de GF(2)) aplicado
> ao ponto `x`, pelas traduções `comoVetor`.

```lean
theorem paridade2_e_o_funcional {n : ℕ} (x a : Fin n → Bool) :
    paridade2 x a = funcDe (comoVetor a) (comoVetor x) := …
```

**theorem** `TGLExt.ADualidade.funcDe_zero` (proof elided · prova elidida)

> O funcional do eixo zero é zero. (Auxiliar do span.)

```lean
theorem funcDe_zero {n : ℕ} : funcDe (0 : Fin n → ZMod 2) = 0 := …
```

**def** `TGLExt.ADualidade.funcDeMap`

> O mapa do eixo ao funcional é linear (no eixo).

```lean
def funcDeMap {n : ℕ} : (Fin n → ZMod 2) →ₗ[ZMod 2] Module.Dual (ZMod 2) (Fin n → ZMod 2) where
  toFun := funcDe
  map_add' := fun a b => by
    apply LinearMap.ext
    intro x
    rw [funcDe_apply, LinearMap.add_apply, funcDe_apply, funcDe_apply, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    rw [Pi.add_apply, add_mul]
  map_smul' := fun r a => by
    apply LinearMap.ext
    intro x
    rw [funcDe_apply, LinearMap.smul_apply, smul_eq_mul, funcDe_apply, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    simp [Pi.smul_apply, smul_eq_mul, mul_assoc, RingHom.id_apply]
```

**theorem** `TGLExt.ADualidade.funcDe_inj` (proof elided · prova elidida)

> O mapa do eixo ao funcional é injetivo: o funcional determina o eixo (lendo a base). (Auxiliar da
> extração.)

```lean
theorem funcDe_inj {n : ℕ} (a b : Fin n → ZMod 2) (h : funcDe a = funcDe b) : a = b := …
```

**theorem** `TGLExt.ADualidade.funcDe_xorPonto` (proof elided · prova elidida)

> A tradução do xor de dois pontos é a soma, em GF(2), das traduções: a ponte da aditividade. (Auxiliar
> da extração.)

```lean
theorem funcDe_xorPonto {n : ℕ} (x y : Fin n → Bool) :
    comoVetor (xorPonto x y) = comoVetor x + comoVetor y := …
```

**theorem** `TGLExt.ADualidade.xorComb_nil` (proof elided · prova elidida)

> O xor da lista vazia é o ponto zero.

```lean
theorem xorComb_nil {n : ℕ} : xorComb ([] : List (Fin n → Bool)) = fun _ => false := …
```

**theorem** `TGLExt.ADualidade.xorPonto_zero` (proof elided · prova elidida)

> O ponto zero é neutro no xor; e dobrar com início é dobrar com a dobra pura em xor. (Auxiliares da
> extração.)

```lean
theorem xorPonto_zero {n : ℕ} (x : Fin n → Bool) : xorPonto x (fun _ => false) = x := …
```

**theorem** `TGLExt.ADualidade.xorComb_de_iniciado` (proof elided · prova elidida)

```lean
theorem xorComb_de_iniciado {n : ℕ} (b : Fin n → Bool) (l : List (Fin n → Bool)) :
    l.foldl xorPonto b = xorPonto b (l.foldl xorPonto (fun _ => false)) := …
```

**theorem** `TGLExt.ADualidade.xorComb_append` (proof elided · prova elidida)

> O xor da lista composta é o xor das dobras. (Auxiliar da extração.)

```lean
theorem xorComb_append {n : ℕ} (s₁ s₂ : List (Fin n → Bool)) :
    xorComb (s₁ ++ s₂) = xorPonto (xorComb s₁) (xorComb s₂) := …
```

**theorem** `TGLExt.ADualidade.xorComb_un` (proof elided · prova elidida)

> O xor de um eixo só é o próprio eixo. (Auxiliar da extração.)

```lean
theorem xorComb_un {n : ℕ} (m : Fin n → Bool) : xorComb [m] = m := …
```

**theorem** `TGLExt.ADualidade.leitura2_zeros_sse` (proof elided · prova elidida)

> A leitura zero sse cada eixo lê zero. (Auxiliar da ponte do núcleo.)

```lean
theorem leitura2_zeros_sse {n : ℕ} (axes : List (Fin n → Bool)) (x : Fin n → Bool) :
    leitura2 axes x = List.replicate axes.length 0 ↔ ∀ a ∈ axes, paridade2 x a = 0 := …
```

**theorem** `TGLExt.ADualidade.o_funcional_no_span_extrai_o_eixo` (proof elided · prova elidida)

> ★ A extração: o funcional no span dos funcionais dos eixos dá o eixo no span dos eixos (por indução no
> span, e `funcDe_inj` lendo a base).

```lean
theorem o_funcional_no_span_extrai_o_eixo {n : ℕ} (axes : List (Fin n → Bool)) (a : Fin n → Bool)
    (h : funcDe (comoVetor a)
      ∈ Submodule.span (ZMod 2) ((fun m => funcDe (comoVetor m)) '' {m | m ∈ axes})) :
    eixoNoSpan axes a := …
```

**theorem** `TGLExt.ADualidade.a_dualidade` (proof elided · prova elidida)

> ★★ **A DUALIDADE** — o eixo que se anula no núcleo da leitura está no span dos eixos (a inclusão não
> trivial de «o aniquilador do núcleo é o span das linhas»). O núcleo da leitura é, na tradução, o coaniquilador
> `Φ.dualCoannihilator` do span `Φ` dos funcionais dos eixos; a prova aplica a ele
> `Subspace.dualCoannihilator_dualAnnihilator_eq`.

```lean
theorem a_dualidade {n : ℕ} (axes : List (Fin n → Bool)) (a : Fin n → Bool)
    (h : ∀ k : Fin n → Bool, leitura2 axes k = List.replicate axes.length 0 → paridade2 k a = 0) :
    eixoNoSpan axes a := …
```

**theorem** `TGLExt.ADualidade.o_eixo_transversal_divide` (proof elided · prova elidida)

> ★★ **O EIXO TRANSVERSAL DIVIDE** — sob as hipóteses de que o eixo está fora do span (`hfora`) e de que o
> resíduo é habitado (`hx₀`), o eixo toma os dois valores dentro do resíduo. Não diz que o eixo da morte de
> alguma fórmula esteja fora do span.

```lean
theorem o_eixo_transversal_divide {n : ℕ} (axes : List (Fin n → Bool)) (vals : List (ZMod 2))
    (a : Fin n → Bool) (hfora : ¬ eixoNoSpan axes a)
    (x₀ : Fin n → Bool) (hx₀ : leitura2 axes x₀ = vals) :
    (∃ x : Fin n → Bool, leitura2 axes x = vals ∧ paridade2 x a = 0)
      ∧ (∃ x : Fin n → Bool, leitura2 axes x = vals ∧ paridade2 x a = 1) := …
```

### `TGLExt.AFamiliaProfunda` · v415 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AFamiliaProfunda.lean)

> # A família de armadilhas profundas: duas medidas
>
> ## O que é
>
> Armadilhas encadeadas: a k-ésima porta errada ativa o seu núcleo, que o fecho do campo não condena, a porta certa vem por último
> e os custos empatam para que a ordem escolha errado k vezes. As fórmulas `phiTrap2` (seis variáveis, profundidade dois) e
> `phiTrap3` (oito variáveis, profundidade três), com a solução conferida.
>
> ## O que fica provado [REAL] (por `decide`)
>
> 1. ★★ `a_medida_a_profundidade_dois`: a busca com a poda responde com eco em `phiTrap2` com exatamente duas revisões.
> 2. ★★ `a_medida_a_profundidade_tres`: a busca responde com eco em `phiTrap3` com exatamente três revisões.
>
> ## O que NÃO se afirma
>
> * Que o número de revisões cresça linearmente com a profundidade em geral: são duas medidas, de uma família em que as portas de
>   cada ponto se esgotam.
> * Uma cota para o número de revisões em toda fórmula: segue [OPEN].
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.AFamiliaProfunda.phiTrap2`

> [MEDIDA] A armadilha de profundidade 2: três portas na cláusula morta — x₀ ativa o núcleo A (em
> x₃,x₄), x₁ ativa o núcleo B (em x₄,x₅), x₂ é a certa — mais o pino que força x₃ na luz. A luz: x₂ e x₃
> acesas.

```lean
def phiTrap2 : CNF 6 :=
  [[⟨0, true⟩, ⟨1, true⟩, ⟨2, true⟩],
   [⟨0, false⟩, ⟨3, true⟩, ⟨4, true⟩],
   [⟨0, false⟩, ⟨3, true⟩, ⟨4, false⟩],
   [⟨0, false⟩, ⟨3, false⟩, ⟨4, true⟩],
   [⟨0, false⟩, ⟨3, false⟩, ⟨4, false⟩],
   [⟨1, false⟩, ⟨4, true⟩, ⟨5, true⟩],
   [⟨1, false⟩, ⟨4, true⟩, ⟨5, false⟩],
   [⟨1, false⟩, ⟨4, false⟩, ⟨5, true⟩],
   [⟨1, false⟩, ⟨4, false⟩, ⟨5, false⟩],
   [⟨0, true⟩, ⟨1, true⟩, ⟨3, true⟩, ⟨5, true⟩],
   [⟨0, true⟩, ⟨1, true⟩, ⟨3, true⟩, ⟨5, false⟩]]
```

**def** `TGLExt.AFamiliaProfunda.phiTrap3`

> [MEDIDA] A armadilha de profundidade 3: quatro portas — x₀, x₁, x₂ ativam os seus núcleos, x₃ é a
> certa — mais o pino que força x₄ na luz. A luz: x₃ e x₄ acesas.

```lean
def phiTrap3 : CNF 8 :=
  [[⟨0, true⟩, ⟨1, true⟩, ⟨2, true⟩, ⟨3, true⟩],
   [⟨0, false⟩, ⟨4, true⟩, ⟨5, true⟩], [⟨0, false⟩, ⟨4, true⟩, ⟨5, false⟩],
   [⟨0, false⟩, ⟨4, false⟩, ⟨5, true⟩], [⟨0, false⟩, ⟨4, false⟩, ⟨5, false⟩],
   [⟨1, false⟩, ⟨5, true⟩, ⟨6, true⟩], [⟨1, false⟩, ⟨5, true⟩, ⟨6, false⟩],
   [⟨1, false⟩, ⟨5, false⟩, ⟨6, true⟩], [⟨1, false⟩, ⟨5, false⟩, ⟨6, false⟩],
   [⟨2, false⟩, ⟨6, true⟩, ⟨7, true⟩], [⟨2, false⟩, ⟨6, true⟩, ⟨7, false⟩],
   [⟨2, false⟩, ⟨6, false⟩, ⟨7, true⟩], [⟨2, false⟩, ⟨6, false⟩, ⟨7, false⟩],
   [⟨0, true⟩, ⟨1, true⟩, ⟨2, true⟩, ⟨4, true⟩, ⟨7, true⟩],
   [⟨0, true⟩, ⟨1, true⟩, ⟨2, true⟩, ⟨4, true⟩, ⟨7, false⟩]]
```

**theorem** `TGLExt.AFamiliaProfunda.a_medida_a_profundidade_dois` (proof elided · prova elidida)

> ★★ **A PROFUNDIDADE 2**: a luz existe; a poda ecoa com exatamente 2 revisões — uma por porta
> errada.

```lean
theorem a_medida_a_profundidade_dois :
    custoCNF phiTrap2 (fun i => decide (i = 2) || decide (i = 3)) = 0
    ∧ (processoComPodaC phiTrap2 20 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaC phiTrap2 20 (fun _ => false)).2.2 = 2 := …
```

**theorem** `TGLExt.AFamiliaProfunda.a_medida_a_profundidade_tres` (proof elided · prova elidida)

> ★★ **A PROFUNDIDADE 3**: a luz existe; a poda ecoa com exatamente 3 revisões — a escalada é linear
> nesta família.

```lean
theorem a_medida_a_profundidade_tres :
    custoCNF phiTrap3 (fun i => decide (i = 3) || decide (i = 4)) = 0
    ∧ (processoComPodaC phiTrap3 30 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaC phiTrap3 30 (fun _ => false)).2.2 = 3 := …
```

### `TGLExt.AFasesDaMaquina` · v415 · 30 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AFasesDaMaquina.lean)

> # A simulação da máquina TM2: as fases elementares — passos, laços de movimento, partida e parada
>
> ## O que é
>
> A máquina `aMaquinaTM2` (pedra `AMaquinaTM2DaVerificacao`) é a máquina TM2 de cinco pilhas desenhada para
> verificar uma CNF com uma testemunha dada na entrada (`codificaEntrada p`: a fórmula `p.1` e os bits `p.2`, nas
> codificações fixas de `APonteAoTM2`). Em `AMaquinaTM2DaVerificacao`, a simulação geral é a proposição
> `ASimulacaoCompleta`, usada como hipótese em `o_objetivo_se_reduz_a_simulacao`; a sua prova está em
> `OLacoDasClausulas` (e, por outro caminho, em `SimTM2.simulacao_completa`). Esta pedra prova as fases elementares dessa simulação: o
> passo de cada rótulo dos laços de movimento, os laços que movem símbolos entre pilhas (`preparar`, `reverter`,
> `limparFormula`, `limparEntrada`), a partida (da configuração inicial ao laço das cláusulas) e a parada (da
> limpeza ao `halt` com o bit da resposta).
>
> ## A forma da prova
>
> As configurações se escrevem com as cinco pilhas nomeadas (`cfgStacks`, `cfg`, `cfgH`), e os laços raciocinam
> por componente. Cada lema de passo reescreve a cabeça da pilha lida e fecha a igualdade de configurações ponto
> a ponto (`cfg_fecha` + `fin_cases`). Os lemas de laço são `def` (o `EvalsToInTime` do Mathlib é uma estrutura
> em `Type`, não uma proposição), cada um uma indução na lista movida, com a cota de uma invocação de rótulo por
> símbolo, mais a detecção do fim. A composição é por `StateTransition.EvalsToInTime.trans`; a igualdade das
> configurações finais, por `evals_congr`; a folga da cota, por `custo_mono`. Nenhum laço é provado por
> `decide`: as listas são variáveis (pilhas simbólicas). O estado é (carregador, bandeira, rota); a bandeira
> atravessa as limpezas intacta, porque, no estado, elas alteram só a rota.
>
> ## O que fica provado
>
> 1. Os passos elementares: `passo_preparar_sep`, `passo_preparar_move`, `passo_reverter_move`,
>    `passo_reverter_vazio`, `passo_limparFormula_move`, `passo_limparFormula_vazio`, `passo_limparEntrada_move`,
>    `passo_limparEntrada_vazio`, `passo_escrever`.
> 2. Os laços: `fase_preparar` (a fórmula vai à pilha de trabalho, invertida, e a divisória é consumida),
>    `fase_reverter` (a inversão da inversão: a fórmula fica na pilha própria, na ordem original),
>    `fase_limparFormula`, `fase_limparEntrada` (esvaziam as pilhas preservando a bandeira). Cada um com a cota
>    de passos `comprimento da lista + 1`.
> 3. `sep_nao_entra_na_formula`: a divisória nunca aparece na fórmula codificada.
> 4. ★ `a_partida`: da configuração inicial do modelo, em no máximo `2·(Lf + 1)` passos (`Lf` = comprimento da
>    fórmula codificada) a máquina está no laço das cláusulas — a fórmula na pilha própria, os bits da
>    testemunha na entrada, as demais pilhas vazias.
> 5. ★ `a_parada`: do início da limpeza, com a pilha de trabalho, o depósito e a saída vazios, em no máximo
>    `F + E + 3` passos a máquina para exatamente na configuração final do modelo (`haltList`), com a bandeira
>    na pilha de saída.
>
> As cotas d …

**abbrev** `TGLExt.AFasesDaMaquina.Pilhas`

> O tipo das cinco pilhas (a saída é booleana; as demais, do alfabeto).

```lean
abbrev Pilhas := ∀ k : PilhaK, List (stackAlphabet k)
```

**def** `TGLExt.AFasesDaMaquina.cfgStacks`

> [DEF] As pilhas por nome — a forma em que a simulação raciocina.

```lean
def cfgStacks (e fo t d : List Simbolo) (sa : List Bool) : Pilhas
  | .entrada => e
  | .saida => sa
  | .formula => fo
  | .trabalho => t
  | .deposito => d
```

**def** `TGLExt.AFasesDaMaquina.cfg`

> [DEF] A configuração corrente com as pilhas nomeadas.

```lean
def cfg (l : Rotulo) (v : Estado) (e fo t d : List Simbolo) (sa : List Bool) :
    Turing.TM2.Cfg stackAlphabet Rotulo Estado :=
  ⟨some l, v, cfgStacks e fo t d sa⟩
```

**def** `TGLExt.AFasesDaMaquina.cfgH`

> [DEF] A configuração de parada com as pilhas nomeadas.

```lean
def cfgH (e fo t d : List Simbolo) (sa : List Bool) : Turing.TM2.Cfg stackAlphabet Rotulo Estado :=
  ⟨none, (none, false, false), cfgStacks e fo t d sa⟩
```

**theorem** `TGLExt.AFasesDaMaquina.algum_inj` (proof elided · prova elidida)

> A igualdade de configurações passa ao `some` (congruência). (Auxiliar.)

```lean
theorem algum_inj {A B : Turing.TM2.Cfg stackAlphabet Rotulo Estado} (h : A = B) :
    (some A : Option (Turing.TM2.Cfg stackAlphabet Rotulo Estado)) = some B := …
```

**theorem** `TGLExt.AFasesDaMaquina.cfg_fecha` (proof elided · prova elidida)

> O fechamento da igualdade de configurações, ponto a ponto: rótulo, estado, e as pilhas por `fin_cases`.
> (Auxiliar.)

```lean
theorem cfg_fecha {l₁ l₂ : Option Rotulo} {v₁ v₂ : Estado} {S₁ S₂ : Pilhas}
    (hl : l₁ = l₂) (hv : v₁ = v₂) (h : ∀ k, S₁ k = S₂ k) :
    (⟨l₁, v₁, S₁⟩ : Turing.TM2.Cfg stackAlphabet Rotulo Estado) = ⟨l₂, v₂, S₂⟩ := …
```

**def** `TGLExt.AFasesDaMaquina.custo_mono`

> Folga na cota: os passos são os mesmos, o teto cresce. (Auxiliar da composição.)

```lean
def custo_mono {a : Turing.TM2.Cfg stackAlphabet Rotulo Estado}
    {c : Option (Turing.TM2.Cfg stackAlphabet Rotulo Estado)} {m m' : ℕ}
    (h : EvalsToInTime aMaquinaTM2.step a c m) (hm : m ≤ m') : EvalsToInTime aMaquinaTM2.step a c m' :=
  ⟨h.toEvalsTo, Nat.le_trans h.steps_le_m hm⟩
```

**def** `TGLExt.AFasesDaMaquina.passo_unico`

> Um passo é uma avaliação em tempo 1. (Auxiliar da composição.)

```lean
def passo_unico {a b : Turing.TM2.Cfg stackAlphabet Rotulo Estado}
    (h : aMaquinaTM2.step a = some b) : EvalsToInTime aMaquinaTM2.step a (some b) 1 :=
  ⟨⟨1, h⟩, Nat.le_refl 1⟩
```

**def** `TGLExt.AFasesDaMaquina.evals_congr`

> Igualdade de configuração final: os passos são os mesmos, o destino é reescrito. (Auxiliar da composição.)

```lean
def evals_congr {a : Turing.TM2.Cfg stackAlphabet Rotulo Estado}
    {c₁ c₂ : Option (Turing.TM2.Cfg stackAlphabet Rotulo Estado)} {m : ℕ}
    (h : c₁ = c₂) (hE : EvalsToInTime aMaquinaTM2.step a c₁ m) : EvalsToInTime aMaquinaTM2.step a c₂ m :=
  h ▸ hE
```

**theorem** `TGLExt.AFasesDaMaquina.cabeca_reverse_cons` (proof elided · prova elidida)

> A cabeça da lista invertida como primeira escolha. (Auxiliar dos estados dos laços.)

```lean
theorem cabeca_reverse_cons (v : Option Simbolo) (s : Simbolo) (F : List Simbolo) :
    (F.reverse.head? <|> some s) = ((s :: F).reverse.head? <|> v) := …
```

**theorem** `TGLExt.AFasesDaMaquina.sep_nao_entra_na_formula` (proof elided · prova elidida)

> ★ A divisória nunca aparece na fórmula codificada: a preparação para no lugar certo.

```lean
theorem sep_nao_entra_na_formula (φf : List (List (ℕ × Bool))) :
    Simbolo.sep ∉ codificaFormula φf := …
```

**theorem** `TGLExt.AFasesDaMaquina.passo_preparar_sep` (proof elided · prova elidida)

> O passo da preparação ao ver a divisória: consome-a e vai reverter.

```lean
theorem passo_preparar_sep (v : Estado) (rest fo t d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .preparar v (Simbolo.sep :: rest) fo t d sa)
      = some (cfg .reverter (v.1, true, v.2.2) rest fo t d sa) := …
```

**theorem** `TGLExt.AFasesDaMaquina.passo_preparar_move` (proof elided · prova elidida)

> O passo da preparação ao ver um símbolo da fórmula: move-o à pilha de trabalho.

```lean
theorem passo_preparar_move (v : Estado) (s : Simbolo) (rest fo t d : List Simbolo) (sa : List Bool)
    (hs : s ≠ Simbolo.sep) :
    aMaquinaTM2.step (cfg .preparar v (s :: rest) fo t d sa)
      = some (cfg .preparar (some s, false, v.2.2) rest fo (s :: t) d sa) := …
```

**theorem** `TGLExt.AFasesDaMaquina.passo_reverter_vazio` (proof elided · prova elidida)

> O passo da reversão com a pilha de trabalho vazia: vai ao laço das cláusulas.

```lean
theorem passo_reverter_vazio (v : Estado) (e fo d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .reverter v e fo [] d sa)
      = some (cfg .lerClausula (v.1, true, v.2.2) e fo [] d sa) := …
```

**theorem** `TGLExt.AFasesDaMaquina.passo_reverter_move` (proof elided · prova elidida)

> O passo da reversão com símbolo: move-o à pilha da fórmula.

```lean
theorem passo_reverter_move (v : Estado) (e fo : List Simbolo) (s : Simbolo) (rest d : List Simbolo)
    (sa : List Bool) :
    aMaquinaTM2.step (cfg .reverter v e fo (s :: rest) d sa)
      = some (cfg .reverter (some s, false, v.2.2) e (s :: fo) rest d sa) := …
```

**theorem** `TGLExt.AFasesDaMaquina.passo_limparFormula_move` (proof elided · prova elidida)

> O passo da limpeza da fórmula com símbolo: descarta-o, com a bandeira intacta.

```lean
theorem passo_limparFormula_move (v : Estado) (e : List Simbolo) (s : Simbolo) (rest t d : List Simbolo)
    (sa : List Bool) :
    aMaquinaTM2.step (cfg .limparFormula v e (s :: rest) t d sa)
      = some (cfg .limparFormula (v.1, v.2.1, false) e rest t d sa) := …
```

**theorem** `TGLExt.AFasesDaMaquina.passo_limparFormula_vazio` (proof elided · prova elidida)

> O passo da limpeza da fórmula vazia: vai limpar a entrada, com a bandeira intacta.

```lean
theorem passo_limparFormula_vazio (v : Estado) (e t d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .limparFormula v e [] t d sa)
      = some (cfg .limparEntrada (v.1, v.2.1, true) e [] t d sa) := …
```

**theorem** `TGLExt.AFasesDaMaquina.passo_limparEntrada_move` (proof elided · prova elidida)

> O passo da limpeza da entrada com símbolo: descarta-o, com a bandeira intacta.

```lean
theorem passo_limparEntrada_move (v : Estado) (s : Simbolo) (rest fo t d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .limparEntrada v (s :: rest) fo t d sa)
      = some (cfg .limparEntrada (v.1, v.2.1, false) rest fo t d sa) := …
```

**theorem** `TGLExt.AFasesDaMaquina.passo_limparEntrada_vazio` (proof elided · prova elidida)

> O passo da limpeza da entrada vazia: vai escrever, com a bandeira intacta.

```lean
theorem passo_limparEntrada_vazio (v : Estado) (fo t d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .limparEntrada v [] fo t d sa)
      = some (cfg .escrever (v.1, v.2.1, true) [] fo t d sa) := …
```

**theorem** `TGLExt.AFasesDaMaquina.passo_escrever` (proof elided · prova elidida)

> O passo da escrita: a bandeira vai à pilha de saída, o estado inicial é reposto, e a máquina para.

```lean
theorem passo_escrever (v : Estado) (e fo t d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .escrever v e fo t d sa)
      = some (cfgH e fo t d (v.2.1 :: sa)) := …
```

**def** `TGLExt.AFasesDaMaquina.fase_preparar`

> ★ O LAÇO DA PREPARAÇÃO: a fórmula sai da entrada para a pilha de trabalho (invertida), a divisória é
> consumida, e a máquina vai reverter. Cota: `F.length + 1` passos (um por símbolo, mais a divisória).

```lean
def fase_preparar (v : Estado) (fo t d : List Simbolo) (sa : List Bool) (F B : List Simbolo)
    (hsep : Simbolo.sep ∉ F) :
    EvalsToInTime aMaquinaTM2.step (cfg .preparar v (F ++ [Simbolo.sep] ++ B) fo t d sa)
      (some (cfg .reverter (F.reverse.head? <|> v.1, true, v.2.2) B fo (F.reverse ++ t) d sa)) (F.length + 1) := …
```

**def** `TGLExt.AFasesDaMaquina.fase_reverter`

> ★ O LAÇO DA REVERSÃO: a inversão da inversão — a fórmula fica na pilha própria, na ordem original. Cota:
> `W.length + 1` passos (um por símbolo, mais a pilha vazia).

```lean
def fase_reverter (v : Estado) (e fo d : List Simbolo) (sa : List Bool) (W : List Simbolo) :
    EvalsToInTime aMaquinaTM2.step (cfg .reverter v e fo W d sa)
      (some (cfg .lerClausula (W.reverse.head? <|> v.1, true, v.2.2) e (W.reverse ++ fo) [] d sa))
      (W.length + 1) := …
```

**def** `TGLExt.AFasesDaMaquina.fase_limparFormula`

> ★ O LAÇO DA LIMPEZA DA FÓRMULA: esvazia a pilha da fórmula preservando a bandeira. Cota: `F.length + 1` passos.

```lean
def fase_limparFormula (v : Estado) (e t d : List Simbolo) (sa : List Bool) (F : List Simbolo) :
    EvalsToInTime aMaquinaTM2.step (cfg .limparFormula v e F t d sa)
      (some (cfg .limparEntrada (v.1, v.2.1, true) e [] t d sa)) (F.length + 1) := by
  induction F generalizing v with
  | nil => exact passo_unico (passo_limparFormula_vazio v e t d sa)
  | cons s F' ih =>
    have h1 := passo_limparFormula_move v e s F' t d sa
    have h2 := ih (v.1, v.2.1, false)
    exact EvalsToInTime.trans _ _ _ _ _ _ (passo_unico h1) h2
```

**def** `TGLExt.AFasesDaMaquina.fase_limparEntrada`

> ★ O LAÇO DA LIMPEZA DA ENTRADA: esvazia a entrada preservando a bandeira. Cota: `E.length + 1` passos.

```lean
def fase_limparEntrada (v : Estado) (fo t d : List Simbolo) (sa : List Bool) (E : List Simbolo) :
    EvalsToInTime aMaquinaTM2.step (cfg .limparEntrada v E fo t d sa)
      (some (cfg .escrever (v.1, v.2.1, true) [] fo t d sa)) (E.length + 1) := by
  induction E generalizing v with
  | nil => exact passo_unico (passo_limparEntrada_vazio v fo t d sa)
  | cons s E' ih =>
    have h1 := passo_limparEntrada_move v s E' fo t d sa
    have h2 := ih (v.1, v.2.1, false)
    exact EvalsToInTime.trans _ _ _ _ _ _ (passo_unico h1) h2
```

**theorem** `TGLExt.AFasesDaMaquina.initList_stacks` (proof elided · prova elidida)

> A configuração inicial do modelo é a forma nomeada da partida, pilha a pilha. (Auxiliar.)

```lean
theorem initList_stacks (l : List Simbolo) (k : PilhaK) :
    (Turing.initList aMaquinaTM2 l).stk k = cfgStacks l [] [] [] [] k := …
```

**theorem** `TGLExt.AFasesDaMaquina.initList_cfg` (proof elided · prova elidida)

> A configuração inicial do modelo é a forma nomeada da partida. (Auxiliar.)

```lean
theorem initList_cfg (l : List Simbolo) :
    Turing.initList aMaquinaTM2 l = cfg .preparar (none, false, false) l [] [] [] [] := …
```

**theorem** `TGLExt.AFasesDaMaquina.haltList_stacks` (proof elided · prova elidida)

> A configuração final da parada, com tudo vazio, é a do modelo, pilha a pilha. (Auxiliar.)

```lean
theorem haltList_stacks (b : Bool) (k : PilhaK) :
    (Turing.haltList aMaquinaTM2 [b]).stk k = cfgStacks [] [] [] [] [b] k := …
```

**theorem** `TGLExt.AFasesDaMaquina.cfgH_haltList` (proof elided · prova elidida)

> A configuração final da parada, com tudo vazio, é a do modelo. (Auxiliar.)

```lean
theorem cfgH_haltList (b : Bool) :
    cfgH [] [] [] [] [b] = Turing.haltList aMaquinaTM2 [b] := …
```

**def** `TGLExt.AFasesDaMaquina.a_partida`

> ★ **A PARTIDA**: da configuração inicial do modelo, em no máximo `2·(Lf + 1)` passos a máquina está pronta
> para o laço das cláusulas — a fórmula na pilha própria, a testemunha na entrada, as demais pilhas vazias.

```lean
def a_partida (p : List (List (ℕ × Bool)) × List Bool) :
    EvalsToInTime aMaquinaTM2.step (Turing.initList aMaquinaTM2 (codificaEntrada p))
      (some (cfg .lerClausula
        ((codificaFormula p.1).head? <|> ((codificaFormula p.1).reverse.head? <|> none), true, false)
        (codificaBits p.2) (codificaFormula p.1) [] [] []))
      (2 * ((codificaFormula p.1).length + 1)) := …
```

**def** `TGLExt.AFasesDaMaquina.a_parada`

> ★ **A PARADA**: do início da limpeza (com a resposta na bandeira), em no máximo `F + E + 3` passos a
> máquina para exatamente na configuração final do modelo — o `haltList` com a bandeira na saída e as
> demais pilhas vazias.

```lean
def a_parada (v : Estado) (E F : List Simbolo) :
    EvalsToInTime aMaquinaTM2.step (cfg .limparFormula v E F [] [] [])
      (some (Turing.haltList aMaquinaTM2 [v.2.1])) (F.length + E.length + 3) := by
  have h1 := fase_limparFormula v E [] [] [] F
  have h2 := fase_limparEntrada (v.1, v.2.1, true) [] [] [] [] E
  have h3 := passo_escrever (v.1, v.2.1, true) [] [] [] [] []
  have hcomp := EvalsToInTime.trans _ _ _ _ _ _ h1 (EvalsToInTime.trans _ _ _ _ _ _ h2 (passo_unico h3))
  refine custo_mono (evals_congr ?_ hcomp) ?_
  · apply algum_inj
    show cfgH [] [] [] [] [v.2.1] = Turing.haltList aMaquinaTM2 [v.2.1]
    exact cfgH_haltList v.2.1
  · omega
```

### `TGLExt.AFechamentoFinal` · v415 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AFechamentoFinal.lean)

> # O laço final: o eco fiel e a luz guardada, num só enunciado
>
> ## O que fica provado [REAL]
>
> 1. `a_morte_faz_o_espectro_crescer`: acrescentar uma equação ao espectro aumenta o seu comprimento em um.
> 2. ★ `o_fechamento`: sob a hipótese nomeada `hgates` (a condição por morte em todo poço que não satisfaz e cujo eixo de
>    morte está fora do span) e com o espectro inicial servido por toda solução, valem juntas as duas propriedades do laço
>    final (`ACompletude`): quando o laço responde com um ponto, esse ponto tem custo zero; e o espectro final é servido por
>    toda solução.
>
> ## O que NÃO se afirma
>
> * Que o laço responda com eco quando há solução: o enunciado não diz que o laço responda; ele pode parar em silêncio ou
>   esgotar o combustível. A completude do laço segue [OPEN].
> * Nenhuma cota sobre o comprimento do espectro final está neste enunciado.
> * A hipótese `hgates` não está provada.
> * Nada aqui diz que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial. Isso segue [OPEN].
> * Nada sobre a natureza. O gate não se move.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.AFechamentoFinal.a_morte_faz_o_espectro_crescer` (proof elided · prova elidida)

> ★ A morte faz o espectro crescer: o espectro acrescentado tem uma equação a mais. (Auxiliar da
> contagem colada.)

```lean
theorem a_morte_faz_o_espectro_crescer {n : ℕ} (S : Espectro2 n) (a : Fin n → Bool) (v : ZMod 2) :
    (S ++ [(a, v)]).length = S.length + 1 := …
```

**theorem** `TGLExt.AFechamentoFinal.o_fechamento` (proof elided · prova elidida)

> Sob a hipótese `hgates` e com o espectro inicial servido por toda solução (`hguarda`): quando o laço final
> responde com um ponto, esse ponto tem custo zero; e o espectro final é servido por toda solução. Não diz que o laço
> responda.

```lean
theorem o_fechamento {n : ℕ} (φ : CNF n)
    (hgates : ∀ (S : Espectro2 n) (w : Fin n → Bool),
      custoCNF φ w ≠ 0 → ¬ (eixoNoSpanB (S.map Prod.fst) (eixoDaMorteDe φ w) = true) →
      morteSadia φ S (eixoDaMorteDe φ w) (paridade2 w (eixoDaMorteDe φ w) + 1))
    (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool)
    (hguarda : ∀ y : Fin n → Bool, custoCNF φ y = 0 → serveEspectro2 y S = true) :
    (∀ w : Fin n → Bool, lacoFinal φ fuel S x = (some w, (lacoFinal φ fuel S x).2) →
      custoCNF φ w = 0)
      ∧ (∀ y : Fin n → Bool, custoCNF φ y = 0 →
          serveEspectro2 y (lacoFinal φ fuel S x).2 = true) := …
```

### `TGLExt.AFibraECoclasse` · v415 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AFibraECoclasse.lean)

> # A fibra é a coclasse: o resíduo é a translação do núcleo da leitura
>
> ## O que é
>
> A leitura `leitura2 axes` leva um ponto `x : Fin n → Bool` à lista das paridades de `x` nos eixos `axes`, em
> `ZMod 2`. Este módulo prova que, quando a fibra de um valor `vals` tem um ponto `x₀`, essa fibra é a translação
> por `x₀` (pelo xor `xorPonto`) do núcleo da leitura, o conjunto dos pontos de leitura zero: a estrutura de
> coclasse (afim) do resíduo.
>
> ## De onde vem
>
> O módulo `AParedeDoSpan` refina o G2 (a leitura divide) no contrato nomeado `gateG2linha` (G2′): a morte lê um eixo
> transversal, fora do span dos eixos lidos [INPUT, definição em `AParedeDoSpan`; contrato, não teorema]. O lema que
> fecharia essa leitura é a dualidade: um eixo fora do span toma os dois valores dentro do resíduo [OPEN]. Este módulo
> prova a peça que prepara o argumento da aniquilação: o resíduo habitado é a translação do núcleo da leitura, a
> estrutura de coclasse a partir da qual a álgebra linear clássica leria esse resultado.
>
> [INPUT/ONTO] Leitura do autor: a fibra habitada é o resíduo; o eixo se resolve com a morte e divide sempre porque
> realiza a poda; é o tetelestai: opera o recibo, a transcrição. Esta leitura não é teorema deste módulo: aqui não se
> prova que eixo algum divida o resíduo (ver «O que NÃO se afirma»).
>
> ## O que fica provado [REAL]
>
> 1. `zipAdd_self_zero`: a soma termo a termo de uma lista em `ZMod 2` consigo mesma é a lista de zeros do mesmo
>    comprimento. `zipAdd_zero_esq`: a lista de `m` zeros é neutra à esquerda na soma termo a termo com uma lista de
>    comprimento `m`.
> 2. `oNucleo` [INPUT, definição]: o núcleo da leitura, os pontos com leitura igual à lista de zeros.
>    `leitura2_length`: o comprimento da leitura é o número de eixos.
> 3. ★ `a_fibra_e_coclasse`: dado `x₀` com `leitura2 axes x₀ = vals`, o conjunto dos pontos com leitura `vals` é
>    igual à imagem de `oNucleo axes` pela translação `k ↦ xorPonto k x₀`. A prova usa a homomorfia da leitura
>    (`leitura2_xor`: a leitura do xor é a soma das leituras) e a involução do xor (`xorPonto_invol`).
>
> ## O que NÃO se afirma
>
> * Não se prova aqui a dualidade (que um eixo fora do span das linhas toma os dois valores dentro do resíduo). A
>   forma que ela teria a partir da coclasse: a paridade do eixo novo é constante na coclasse sse o eixo se anula no
>   núcleo, e o aniquilador do núcleo é o span das linhas. Esse conteúdo clássico de álgebra linear não está tipado
>   neste módulo [OPEN].
> * O teorema exige o ponto `x₀` como hipótese: não constrói nem encontra um ponto da fibra, e nada diz sobre fibras
>   vazias.
> * «Divide sempre», na leitura do autor, não é teorema. Como contrato, o campo `divide` (o G2) de `GatesDaMorte` e de
>   `AVerdadeFinal` não é cumprido por nenhuma dinâmica, tal como está escrito: medido em
>   `TGLExt.AVacuidadeDosContratos` (`gatesDaMorte_insatisfazivel`, `aVerdadeFinal_insatisfazivel`; o mesmo vale para
>   `GatesDaDescida`, `gatesDaDescida_insatisfazivel`). Em `OProcessoDaLuz`, as hipóteses `hdiv` e `h …

**theorem** `TGLExt.AFibraECoclasse.zipAdd_self_zero` (proof elided · prova elidida)

> A soma termo a termo de uma lista consigo mesma é a lista de zeros: `v ⊞ v = zeros`. (Auxiliar da coclasse.)

```lean
theorem zipAdd_self_zero : ∀ (v : List (ZMod 2)),
    List.zipWith (· + ·) v v = List.replicate v.length 0 := …
```

**theorem** `TGLExt.AFibraECoclasse.zipAdd_zero_esq` (proof elided · prova elidida)

> A lista de zeros é neutra à esquerda na soma termo a termo: `zeros ⊞ v = v`. (Auxiliar da coclasse.)

```lean
theorem zipAdd_zero_esq : ∀ (m : ℕ) (v : List (ZMod 2)), v.length = m →
    List.zipWith (· + ·) (List.replicate m 0) v = v := …
```

**def** `TGLExt.AFibraECoclasse.oNucleo`

> [INPUT] Definição: o núcleo da leitura, os pontos com leitura zero.

```lean
def oNucleo {n : ℕ} (axes : List (Fin n → Bool)) : Finset (Fin n → Bool) :=
  Finset.univ.filter fun k => leitura2 axes k = List.replicate axes.length 0
```

**theorem** `TGLExt.AFibraECoclasse.leitura2_length` (proof elided · prova elidida)

> O comprimento da leitura é o número de eixos. (Auxiliar da coclasse.)

```lean
theorem leitura2_length {n : ℕ} (axes : List (Fin n → Bool)) (x : Fin n → Bool) :
    (leitura2 axes x).length = axes.length := …
```

**theorem** `TGLExt.AFibraECoclasse.a_fibra_e_coclasse` (proof elided · prova elidida)

> ★ **A FIBRA É A COCLASSE**: dado um ponto `x₀` com leitura `vals`, os pontos com leitura `vals` são exatamente
> as translações por `x₀` (pelo xor) dos pontos do núcleo.

```lean
theorem a_fibra_e_coclasse {n : ℕ} (axes : List (Fin n → Bool)) (vals : List (ZMod 2))
    (x₀ : Fin n → Bool) (hx₀ : leitura2 axes x₀ = vals) :
    (Finset.univ.filter fun x => leitura2 axes x = vals)
      = (oNucleo axes).image (fun k => xorPonto k x₀) := …
```

