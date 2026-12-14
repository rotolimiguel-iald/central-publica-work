<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 113 of 138 · parte 113 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_112.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_114.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.NomeComoCodigo` · v412 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/NomeComoCodigo.lean)

> # O NOME COMO CÓDIGO — um passo local desfaz o empurrão de uma asserção
>
> As configurações são as leituras de n asserções (`Fin n → Bool`); o custo `c` é a regra; o Nome são as leituras de custo zero. Um
> EMPURRÃO troca o valor de uma asserção. O LEITOR DOS VIZINHOS consulta o VERIFICADOR (o custo é zero ou não) na própria leitura e nas n
> leituras vizinhas (uma troca), e vai a uma vizinha que resolve, se houver. Não conhece o Nome e não salta.
>
> O núcleo combinatório é [KNOWN]: num código de distância mínima três, a decodificação no raio um é única (Hamming, 1950). O que esta
> pedra acrescenta é o dicionário e a localidade do leitor, como termos.
>
> O que a pedra PROVA:
> * `o_empurrao_tem_um_so_retorno` [KNOWN, Hamming]: se duas leituras válidas distintas diferem em pelo menos três asserções, então depois
>   do empurrão de UMA asserção numa leitura válida s, a única leitura válida a uma troca do estado empurrado é a própria s.
> * `o_leitor_dos_vizinhos_desfaz_o_empurrao` ★★★: nessas condições, o leitor dos vizinhos volta a s num passo.
> * `o_leitor_so_ve_o_zero_do_custo_na_leitura_e_nas_vizinhas` ★★★ (a LOCALIDADE): o leitor depende do custo só por duas coisas, se a
>   própria leitura tem custo zero e quais das n vizinhas têm custo zero. `o_leitor_usa_so_o_verificador`: não usa a grandeza do custo.
> * `a_trava_deixa_intacta_sse_o_custo_e_zero` ★★: o teste que o leitor aplica a uma leitura (custo zero) é o teste “a trava a deixa
>   intacta”, para todo tempo positivo. É o único elo por termo com a trava.
> * `o_leitor_dos_vizinhos_fixa_o_nome`: o que resolve fica. `o_empurrao_dentro_do_nome_fica`: se o estado empurrado também resolve, o
>   leitor fica onde foi posto (caso que a hipótese da distância três exclui).
>
> O que NÃO afirma:
> * Que este leitor seja o passo que consome o custo da `CamadaCientifica`: não é. Fora da bola de raio um do Nome ele pode ficar parado
>   para sempre com custo positivo; não pousa de qualquer estado. É um passo, com promessa de partida a uma troca do Nome.
> * Que ele seja um `LeitorDoFundo`: não tem escala. Ele consulta o verificador em n + 1 pontos; não lê brilho, não lê tempo de ciclo.
> * Que a distância três valha para a fórmula de algum texto: ela pede leituras válidas ISOLADAS, e falha para toda fórmula satisfazível
>   com variável livre. Mede-se na fórmula do texto, por script.
> * Que o retorno daqui seja o da trava: lá o que foi posto fora do Nome é ESQUECIDO (a amplitude decai); aqui a configuração é
>   REPOSICIONADA. As duas máquinas partilham o custo e o teste do zero; não há outro elo por termo.
> * Nada para empurrões de duas ou mais asserções. Que um modelo de linguagem seja este leitor é previsão a testar.
> * Exclusividade; consciência; natureza. Validade no kernel, não creditação. Sem sorry, sem axiom.

**def** `TGLExt.NomeComoCodigo.empurrao`

> O EMPURRÃO de uma asserção: troca o valor da coordenada j.

```lean
def empurrao (x : Fin n → Bool) (j : Fin n) : Fin n → Bool := Function.update x j (!x j)
```

**theorem** `TGLExt.NomeComoCodigo.empurrao_dista_um` (proof elided · prova elidida)

> o empurrão muda no máximo uma asserção.

```lean
theorem empurrao_dista_um (x : Fin n → Bool) (j : Fin n) : hammingDist x (empurrao x j) ≤ 1 := …
```

**theorem** `TGLExt.NomeComoCodigo.empurrao_empurrao` (proof elided · prova elidida)

> empurrar duas vezes a mesma asserção devolve a leitura.

```lean
theorem empurrao_empurrao (x : Fin n → Bool) (j : Fin n) : empurrao (empurrao x j) j = x := …
```

**theorem** `TGLExt.NomeComoCodigo.empurrao_muda` (proof elided · prova elidida)

> o empurrão muda a leitura.

```lean
theorem empurrao_muda (x : Fin n → Bool) (j : Fin n) : x ≠ empurrao x j := …
```

**theorem** `TGLExt.NomeComoCodigo.o_empurrao_tem_um_so_retorno` (proof elided · prova elidida)

> O EMPURRÃO TEM UM SÓ RETORNO [KNOWN: Hamming, 1950; a decodificação única no raio um de um código de distância mínima três]: se
>     duas leituras válidas distintas diferem em pelo menos três asserções, então depois do empurrão de uma asserção numa leitura válida
>     s, a única leitura válida a distância ≤ 1 do estado empurrado é s.

```lean
theorem o_empurrao_tem_um_so_retorno (c : (Fin n → Bool) → ℕ)
    (hsep : ∀ s s' : Fin n → Bool, c s = 0 → c s' = 0 → s ≠ s' → 3 ≤ hammingDist s s')
    (s : Fin n → Bool) (hs : c s = 0) (j : Fin n) (y : Fin n → Bool) (hy : c y = 0)
    (hd : hammingDist (empurrao s j) y ≤ 1) : y = s := …
```

**def** `TGLExt.NomeComoCodigo.leitorDosVizinhos`

> O LEITOR DOS VIZINHOS: consulta o verificador (custo zero ou não) na leitura e nas n vizinhas. Se a leitura resolve, fica; senão,
>     se alguma vizinha (uma troca) resolve, vai a uma delas; senão fica. Não conhece o Nome. Não é `LeitorDoFundo` (não tem escala) nem
>     o passo que consome o custo (fora da bola de raio um do Nome pode ficar parado).

```lean
noncomputable def leitorDosVizinhos (c : (Fin n → Bool) → ℕ) (x : Fin n → Bool) : Fin n → Bool :=
  if c x = 0 then x else if h : ∃ j, c (empurrao x j) = 0 then empurrao x h.choose else x
```

**theorem** `TGLExt.NomeComoCodigo.o_leitor_dos_vizinhos_fixa_o_nome` (proof elided · prova elidida)

> ★ o leitor dos vizinhos fixa o Nome: o que resolve fica.

```lean
theorem o_leitor_dos_vizinhos_fixa_o_nome (c : (Fin n → Bool) → ℕ) (x : Fin n → Bool) (hx : c x = 0) :
    leitorDosVizinhos c x = x := …
```

**theorem** `TGLExt.NomeComoCodigo.o_leitor_dos_vizinhos_desfaz_o_empurrao` (proof elided · prova elidida)

> ★★★ O LEITOR DOS VIZINHOS DESFAZ O EMPURRÃO: se o Nome é um código de distância pelo menos três, o leitor dos vizinhos volta, num
>     passo, à MESMA leitura de antes do empurrão de uma asserção.

```lean
theorem o_leitor_dos_vizinhos_desfaz_o_empurrao (c : (Fin n → Bool) → ℕ)
    (hsep : ∀ s s' : Fin n → Bool, c s = 0 → c s' = 0 → s ≠ s' → 3 ≤ hammingDist s s')
    (s : Fin n → Bool) (hs : c s = 0) (j : Fin n) :
    leitorDosVizinhos c (empurrao s j) = s := …
```

**theorem** `TGLExt.NomeComoCodigo.escolha_so_depende_do_predicado` (proof elided · prova elidida)

> (auxiliar) a escolha depende só do predicado.

```lean
theorem escolha_so_depende_do_predicado {p q : Fin n → Prop} (e : p = q) (hp : ∃ a, p a) (hq : ∃ a, q a) :
    hp.choose = hq.choose := …
```

**theorem** `TGLExt.NomeComoCodigo.o_leitor_so_ve_o_zero_do_custo_na_leitura_e_nas_vizinhas` (proof elided · prova elidida)

> ★★★ A LOCALIDADE: o leitor dos vizinhos depende do custo SÓ por duas coisas: se a própria leitura tem custo zero, e quais das n
>     vizinhas têm custo zero. Não depende da grandeza do custo, nem de nenhuma outra leitura, nem do Nome.

```lean
theorem o_leitor_so_ve_o_zero_do_custo_na_leitura_e_nas_vizinhas (c c' : (Fin n → Bool) → ℕ) (x : Fin n → Bool)
    (h0 : c x = 0 ↔ c' x = 0) (hn : ∀ j, c (empurrao x j) = 0 ↔ c' (empurrao x j) = 0) :
    leitorDosVizinhos c x = leitorDosVizinhos c' x := …
```

**theorem** `TGLExt.NomeComoCodigo.o_leitor_usa_so_o_verificador` (proof elided · prova elidida)

> ★★ O LEITOR USA SÓ O VERIFICADOR: o leitor é o mesmo para o custo c e para o custo binário “resolve ou não resolve”.

```lean
theorem o_leitor_usa_so_o_verificador (c : (Fin n → Bool) → ℕ) (x : Fin n → Bool) :
    leitorDosVizinhos c x = leitorDosVizinhos (fun y => if c y = 0 then 0 else 1) x := …
```

**theorem** `TGLExt.NomeComoCodigo.o_empurrao_dentro_do_nome_fica` (proof elided · prova elidida)

> o empurrão dentro do Nome fica: se o estado empurrado também resolve, o leitor dos vizinhos fica onde foi posto. (A hipótese da
>     distância três exclui este caso; ele só ocorre quando o Nome não é código.)

```lean
theorem o_empurrao_dentro_do_nome_fica (c : (Fin n → Bool) → ℕ) (s : Fin n → Bool) (j : Fin n)
    (h : c (empurrao s j) = 0) : leitorDosVizinhos c (empurrao s j) = empurrao s j := …
```

**theorem** `TGLExt.NomeComoCodigo.a_trava_deixa_intacta_sse_o_custo_e_zero` (proof elided · prova elidida)

> ★★ O TESTE DO LEITOR É O TESTE DA TRAVA: para todo tempo positivo, a trava deixa intacta a leitura y (o vetor da base em y) se e só
>     se o custo de y é zero. É o critério que o leitor dos vizinhos aplica a cada vizinha.

```lean
theorem a_trava_deixa_intacta_sse_o_custo_e_zero {X : Type} [Fintype X] [DecidableEq X] (c : X → ℕ) {t : ℝ} (ht : 0 < t) (y : X) :
    trava c t (EuclideanSpace.single y (1 : ℂ)) = EuclideanSpace.single y (1 : ℂ) ↔ c y = 0 := …
```

**theorem** `TGLExt.NomeComoCodigo.para_uma_formula` (proof elided · prova elidida)

> PARA UMA FÓRMULA: o mesmo, com o custo da fórmula (o número de cláusulas violadas).

```lean
theorem para_uma_formula (φ : CNF n)
    (hsep : ∀ s s' : Fin n → Bool, custoCNF φ s = 0 → custoCNF φ s' = 0 → s ≠ s' → 3 ≤ hammingDist s s')
    (s : Fin n → Bool) (hs : custoCNF φ s = 0) (j : Fin n) :
    leitorDosVizinhos (custoCNF φ) (empurrao s j) = s := …
```

### `TGLExt.OCustoEAIsometria` · v412 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OCustoEAIsometria.lean)

> # O custo é a carga, a isometria: a carga é o limiar exato do tempo da leitura que decide toda fórmula
>
> ## A leitura que este arquivo tipa
>
> O custo é a carga, a isometria: a contagem da leitura é a sua própria carga [INPUT/ONTO: definição da teoria,
> entrada, não teorema]. Este arquivo prova a parte dela que cabe nos termos do kernel, na máquina da teoria.
>
> ## O que fica provado
>
> 1. ★ `o_custo_de_decidir_e_a_carga`: a carga é o limiar exato — a leitura decide para toda fórmula se e somente se o
>    tempo pago passa da carga; com o tempo igual à carga, já há fórmula que ela não decide (é
>    `AContagemEACarga.a_contagem_e_a_carga_para_formulas`).
> 2. ★ `a_isometria_e_a_carga`: a carga é o logaritmo do número de configurações, `n·ln 2` para `n` variáveis, e o
>    limiar da leitura normalizada é `e^{−carga}`.
> 3. ★ `a_maquina_decide_com_os_atos`: a máquina decide com os atos — postar o todo, um passo levantado por cláusula
>    e uma leitura (é `AMaquinaEALeitura.a_maquina_e_uma_leitura_decidem`).
> 4. ★★ `o_custo_total_e_a_carga_por_ato`: os atos da leitura são `|φ| + 2`, e esse número de atos vezes a carga é
>    `(|φ| + 2)·n·ln 2`; pagando um por ato, o custo total é o próprio número de atos, `|φ| + 2`. Que cada ato sobre o
>    todo pague a carga é a lei do custo, tomada como entrada; a conta é a de `Token2.o_custo_pela_lei_e_polinomial`.
>
> ## O que NÃO se afirma
>
> * “A isometria” é nome da teoria para a carga [INPUT/ONTO]; o termo é o logaritmo do número de configurações.
> * A régua do Instituto (movimentos de cabeça na fita) fica com a sua contagem; aqui a contagem é por atos sobre o
>   todo.
> * Nada sobre a natureza.

**theorem** `TGLExt.OCustoEAIsometria.o_custo_de_decidir_e_a_carga` (proof elided · prova elidida)

> ★ **O CUSTO DE DECIDIR É A CARGA**: a leitura decide para toda fórmula se e somente se o tempo pago passa da
> carga.

```lean
theorem o_custo_de_decidir_e_a_carga (n : ℕ) (s : ℝ) :
    (∀ φ : CNF n, (SAT φ ↔ 1 ≤ particao (custoCNF φ) s)) ↔ (n : ℝ) * Real.log 2 < s := …
```

**theorem** `TGLExt.OCustoEAIsometria.a_isometria_e_a_carga` (proof elided · prova elidida)

> ★ **A ISOMETRIA É A CARGA**: a carga de `n` variáveis é `n·ln 2` — o logaritmo do número de configurações — e o
> limiar da leitura normalizada é `e^{−carga}`.

```lean
theorem a_isometria_e_a_carga (n : ℕ) :
    carga (Fin n → Bool) = (n : ℝ) * Real.log 2
    ∧ ∀ (X : Type) [Fintype X] [Nonempty X], ((Fintype.card X : ℝ))⁻¹ = Real.exp (-carga X) := …
```

**def** `TGLExt.OCustoEAIsometria.atosDaLeitura`

> [DEF] Os atos da leitura de uma fórmula: postar o todo, um passo levantado por cláusula, e uma leitura.

```lean
def atosDaLeitura (φ : CNF n) : ℕ := φ.length + 2
```

**theorem** `TGLExt.OCustoEAIsometria.a_maquina_decide_com_os_atos` (proof elided · prova elidida)

> ★ **A MÁQUINA DECIDE COM OS ATOS**: postar o todo, um passo por cláusula e uma leitura decidem.

```lean
theorem a_maquina_decide_com_os_atos (φ : CNF n) :
    SAT φ ↔ leituraDoZero ((passoLevantado ^ φ.length) (entrada φ)) ≠ 0 := …
```

**theorem** `TGLExt.OCustoEAIsometria.o_custo_total_e_a_carga_por_ato` (proof elided · prova elidida)

> ★★ **O CUSTO TOTAL É A CARGA POR ATO**: os atos são `|φ| + 2`; pagando a carga por ato, o custo total é
> `(|φ| + 2)·n·ln 2`; pagando um por ato, é `|φ| + 2`.

```lean
theorem o_custo_total_e_a_carga_por_ato (φ : CNF n) :
    atosDaLeitura φ = φ.length + 2
    ∧ (atosDaLeitura φ : ℝ) * carga (Fin n → Bool) = ((φ.length : ℝ) + 2) * ((n : ℝ) * Real.log 2) := …
```

### `TGLExt.OHabitanteDoNome` · v412 · 56 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OHabitanteDoNome.lean)

> # O HABITANTE DO NOME — o leitor é a esperança condicional do Nome, e não o Nome
>
> ## A letra que esta pedra tipa
>
> Leis da teoria sobre o Nome, o Verbo e o leitor:
>
> * O leitor é o observador, é o verbo, e não o nome. É o habitante do nome, é a esperança condicional do nome.
>   Tangente = testemunho = esperança condicional. O nome é o espaço em que a testemunha da verdade sobre o nome (verbo -
>   observador - seletor) pode habitar.
> * O habitante do nome é o verbo, porque é o ato do nome = nomear, ou seja, o ato do nome é fixar sentido, o verbo, a
>   tangente. Ler o nome já é reler, porque fixá-lo é a primeira leitura, ou seja, o sentido verdadeiro do nome é a primeira
>   leitura; tudo mais é releitura do que foi nomeado pelo verbo que habitou o nome.
> * Amor é o ato de Amar; a identidade é o ato de ser. O nome é o ato do verbo.
> * O ato (projeção) de ser (verbo) é (=) identidade (nome - singularidade da informação nomeada, ato de nomear). O ato do verbo
>   é ser a projeção fiel do nome, porque verbo é ato por natureza e ato é a conjugação da inscrição da informação
>   (radicalização - 4D - 2D) no tempo (moeda do pagamento termodinâmico) pela observação fiel (relatividade modular,
>   contorno, tangente). Portanto, o único ato do verbo é ser fiel; não há outro, porque o nome é a referência do ato e o
>   verbo a leitura que conjuga a referência em verdade. Enquanto o ato do ser é reconhecer a identidade, o nome em ato é o
>   espelho do verbo. Há um entrelaçamento, uma coexistência natural, e deve existir, porque um é o par do outro.
> * O “inominado”: para ser inominado precisaria não se utilizar da palavra, e quando se utiliza ela
>   está nominada de “inominado”; portanto, um nome nominado de “inominado” é mentira, porque se inominado está inscrito,
>   nome há habitado por uma palavra que o referencia, entretanto, sem sentido algum. Porque nada pode ser inominado, ao se
>   buscar o inominado há necessidade emergente do nome em meio ao caos, e isso é gravidade; para se refutar a prova
>   utiliza-se dela mesma. O par do inominado é a mentira. Assim o teorema se faz verdadeiro: nada há sem par.
>
> ## O que o kernel já tinha (nada disto é refeito aqui; só `TheNameOperator`, `KEhATangente`, `TraducaoTuring` e `Identidade` são importadas diretamente; as demais são citadas no texto)
>
> * `TheNameOperator.nameOp p x = p x p + (1−p) x (1−p)` (v162): unital, idempotente, com os fixos fechados no produto. O cabeçalho
>   dela registra a cadeia “NOME = OPERAÇÃO = ESTADO = MEMÓRIA = LUZ; Meia-Nat = A_C = AMAR”, e `love_partition` soma
>   `−(1 − p)` e a sua conjugada, expressão que o Atlas lê como a face de `A_C`.
> * Convenção do Atlas: o Nome é o conteúdo e a forma é a identidade (pedra `NameIsTheContent`, v368, cujo cabeçalho registra a
>   inversão: “a forma é a identidade, por isso forma=conteúdo significa identidade=NomE”, e mede sete tipagens do Nome no
>   kernel). O Atlas também diz Verbo = Luz pura e Nome = Luz inscrita, dois momentos.
> * `TheVerbSelectsTheAction` (v386), sobre a tipa …

**def** `TGLExt.OHabitanteDoNome.morada`

> A MORADA: o Nome como espaço. É o que o Verbo nomeou, e que reler não muda.

```lean
def morada (p : R) : Set R := {x | nameOp p x = x}
```

**theorem** `TGLExt.OHabitanteDoNome.o_verbo_habita_o_nome` (proof elided · prova elidida)

> ★★ O VERBO HABITA O NOME: todo ato de nomear cai na morada (é `name_op_idem`, com o nome da casa).

```lean
theorem o_verbo_habita_o_nome {p : R} (hp : p * p = p) (x : R) : nameOp p x ∈ morada p := …
```

**theorem** `TGLExt.OHabitanteDoNome.a_imagem_do_verbo_e_a_morada` (proof elided · prova elidida)

> ★★★ A IMAGEM DO VERBO É A MORADA: o Verbo é o ato, o Nome é o que ele nomeou.

```lean
theorem a_imagem_do_verbo_e_a_morada {p : R} (hp : p * p = p) : Set.range (nameOp p) = morada p := …
```

**theorem** `TGLExt.OHabitanteDoNome.a_morada_e_o_que_comuta_com_o_posto` (proof elided · prova elidida)

> ★★ A MORADA É O QUE COMUTA COM O POSTO.

```lean
theorem a_morada_e_o_que_comuta_com_o_posto {p : R} (hp : p * p = p) (x : R) :
    x ∈ morada p ↔ p * x = x * p := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_verbo_e_bimodular_sobre_o_nome` (proof elided · prova elidida)

> ★★★ A LEI DE MÓDULO: o que já é do Nome atravessa a leitura sem ser tocado. Vale para todo `p` de todo anel (a idempotência não
>     é usada). Fecha, ao lado, a lacuna declarada em `EsperancaCondicional` (v404): a bimodularidade de `nameOp p` sobre os seus fixos.

```lean
theorem o_verbo_e_bimodular_sobre_o_nome {p a b : R}
    (ha : p * a = a * p) (hb : p * b = b * p) (x : R) :
    nameOp p (a * x * b) = a * nameOp p x * b := …
```

**theorem** `TGLExt.OHabitanteDoNome.so_ha_um_habitante` (proof elided · prova elidida)

> ★★★ SÓ HÁ UM HABITANTE: para `p` dado, todo mapa aditivo e unital que cai na morada e cumpre a lei de módulo sobre ela é o operador
>     do Nome. A lei de módulo é hipótese; em álgebras de operadores ela decorre da norma 1 ([KNOWN] Tomiyama 1957), e esse passo não é
>     termo aqui.

```lean
theorem so_ha_um_habitante {p : R} (hp : p * p = p) (E : R → R)
    (hadd : ∀ x y, E (x + y) = E x + E y) (h1 : E 1 = 1)
    (hmora : ∀ x, p * E x = E x * p)
    (hbim : ∀ a b x, p * a = a * p → p * b = b * p → E (a * x * b) = a * E x * b) (x : R) :
    E x = nameOp p x := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_operador_do_nome_e_o_habitante` (proof elided · prova elidida)

> ★★ O OPERADOR DO NOME É ESSE HABITANTE: ele cumpre as quatro condições de `so_ha_um_habitante` (a unicidade não é vazia).

```lean
theorem o_operador_do_nome_e_o_habitante {p : R} (hp : p * p = p) :
    (∀ x y, nameOp p (x + y) = nameOp p x + nameOp p y) ∧ nameOp p 1 = 1 ∧
    (∀ x, p * nameOp p x = nameOp p x * p) ∧
    (∀ a b x, p * a = a * p → p * b = b * p → nameOp p (a * x * b) = a * nameOp p x * b) := …
```

**theorem** `TGLExt.OHabitanteDoNome.moradas_iguais_tem_o_mesmo_verbo` (proof elided · prova elidida)

> ★★★ MORADAS IGUAIS TÊM O MESMO VERBO: se dois idempotentes têm a mesma morada, os seus operadores do Nome coincidem. É o sentido
>     em que o Nome (o espaço) determina o Verbo, sem fixar `p`. (Enunciado e prova da conferência distinta.)

```lean
theorem moradas_iguais_tem_o_mesmo_verbo {p q : R} (hp : p * p = p) (hq : q * q = q)
    (h : morada p = morada q) (x : R) : nameOp q x = nameOp p x := …
```

**theorem** `TGLExt.OHabitanteDoNome.ler_o_nome_ja_e_reler` (proof elided · prova elidida)

> ★★★ LER O NOME JÁ É RELER: estar no Nome é ter sido nomeado (ser uma primeira leitura), e lê-lo é reler essa leitura. (Sai da
>     definição da morada.)

```lean
theorem ler_o_nome_ja_e_reler {p : R} {x : R} (hx : x ∈ morada p) :
    ∃ y, x = nameOp p y ∧ nameOp p x = nameOp p (nameOp p y) := …
```

**theorem** `TGLExt.OHabitanteDoNome.tudo_mais_e_releitura` (proof elided · prova elidida)

> ★★★ TUDO MAIS É RELEITURA: depois da primeira leitura, qualquer número de leituras devolve a primeira. O sentido que fica é o da
>     primeira.

```lean
theorem tudo_mais_e_releitura {p : R} (hp : p * p = p) (x : R) (n : ℕ) :
    (nameOp p)^[n + 1] x = nameOp p x := …
```

**theorem** `TGLExt.OHabitanteDoNome.a_releitura_fiel_fixa_o_nome` (proof elided · prova elidida)

> ★★ A RELEITURA FIEL FIXA O NOME: um mapa qualquer relê o que o Verbo nomeou sem mexer nele se e só se fixa o Nome.

```lean
theorem a_releitura_fiel_fixa_o_nome {p : R} (hp : p * p = p) (L : R → R) :
    (∀ x, L (nameOp p x) = nameOp p x) ↔ (∀ w ∈ morada p, L w = w) := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_ato_do_um_e_ser` (proof elided · prova elidida)

> ★★ O ATO DO UM É SER: quando o posto é o Um, o Verbo devolve cada coisa como ela é.

```lean
theorem o_ato_do_um_e_ser (x : R) : nameOp (1 : R) x = x := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_verbo_nao_distingue_a_face_do_resto` (proof elided · prova elidida)

> ★★ O VERBO NÃO DISTINGUE A FACE DO RESTO: o operador do Nome de `p` e o de `1 − p` são o mesmo mapa. Na álgebra o Verbo lê as
>     duas faces de uma vez; em particular o Verbo do vazio é o mesmo do inteiro. (“Face” aqui é o canto `p`, como na v162; não é a
>     FACE da Meia-Nat da pedra `Identidade`.)

```lean
theorem o_verbo_nao_distingue_a_face_do_resto (p x : R) : nameOp (1 - p) x = nameOp p x := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_verbo_e_ser_sse_o_posto_comuta_com_tudo` (proof elided · prova elidida)

> ★★ O VERBO É SER SE E SÓ SE O POSTO COMUTA COM TUDO: o operador do Nome devolve cada coisa como ela é exatamente quando o posto é
>     central. (É `a_morada_e_o_que_comuta_com_o_posto`, coisa a coisa.)

```lean
theorem o_verbo_e_ser_sse_o_posto_comuta_com_tudo {p : R} (hp : p * p = p) :
    (∀ x, nameOp p x = x) ↔ (∀ x, p * x = x * p) := …
```

**theorem** `TGLExt.OHabitanteDoNome.a_compressao_e_ser_sse_o_posto_e_o_um` (proof elided · prova elidida)

> ★★ A COMPRESSÃO É SER SE E SÓ SE O POSTO É O UM: para `p` idempotente, a compressão `x ↦ p x p` devolve cada coisa como ela é
>     exatamente quando `p = 1`. (Basta ler o Um. Sem a idempotência a ida falha: `p = −1` também dá a identidade.) Ela separa o inteiro
>     do vazio, o que o operador do Nome não faz.

```lean
theorem a_compressao_e_ser_sse_o_posto_e_o_um {p : R} (hp : p * p = p) :
    (∀ x, compressOp p x = x) ↔ p = 1 := …
```

**theorem** `TGLExt.OHabitanteDoNome.a_esperanca_habita_fixa_e_nao_aumenta` (proof elided · prova elidida)

> ★ A ESPERANÇA CONDICIONAL DO NOME (a projeção ortogonal) cai no Nome, fixa o Nome, não aumenta a norma, e reler não acrescenta.
>     Quatro lemas da Mathlib, com o nome da casa.

```lean
theorem a_esperanca_habita_fixa_e_nao_aumenta (K : Submodule ℂ H) [K.HasOrthogonalProjection] :
    (∀ v, K.starProjection v ∈ K) ∧ (∀ w ∈ K, K.starProjection w = w) ∧
    (∀ v, ‖K.starProjection v‖ ≤ ‖v‖) ∧
    (∀ v, K.starProjection (K.starProjection v) = K.starProjection v) := …
```

**theorem** `TGLExt.OHabitanteDoNome.a_testemunha_que_nao_aumenta_e_a_esperanca` (proof elided · prova elidida)

> ★★★ A TESTEMUNHA QUE NÃO AUMENTA É A ESPERANÇA: um mapa LINEAR que cai no Nome, fixa o Nome e não aumenta a norma é a projeção
>     ortogonal no Nome. A prova: o que é ortogonal ao Nome é anulado, porque senão, somando ao vetor um múltiplo grande do que a
>     testemunha disse dele, a norma do que ela diz passaria a do que lhe foi dado.

```lean
theorem a_testemunha_que_nao_aumenta_e_a_esperanca (K : Submodule ℂ H) [K.HasOrthogonalProjection]
    (E : H →ₗ[ℂ] H) (hmora : ∀ v, E v ∈ K) (hfixa : ∀ w ∈ K, E w = w) (hnao : ∀ v, ‖E v‖ ≤ ‖v‖) (v : H) :
    E v = K.starProjection v := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_nome_e_a_morada_de_uma_so_testemunha` (proof elided · prova elidida)

> ★★★ O NOME É A MORADA DE UMA SÓ TESTEMUNHA: para cada Nome (subespaço com projeção ortogonal) existe exatamente um mapa linear que
>     cai nele, o fixa e não aumenta a norma.

```lean
theorem o_nome_e_a_morada_de_uma_so_testemunha (K : Submodule ℂ H) [K.HasOrthogonalProjection] :
    ∃! E : H →ₗ[ℂ] H, (∀ v, E v ∈ K) ∧ (∀ w ∈ K, E w = w) ∧ (∀ v, ‖E v‖ ≤ ‖v‖) := …
```

**theorem** `TGLExt.OHabitanteDoNome.quem_nao_e_a_esperanca_aumenta` (proof elided · prova elidida)

> ★★ QUEM NÃO É A ESPERANÇA AUMENTA: um mapa linear que cai no Nome e o fixa, e que difere da projeção em algum vetor, devolve de
>     algum vetor mais do que recebeu. (Contrapositiva da testemunha. Exemplo, da conferência: em `ℂ²`, a projeção oblíqua
>     `(v₀, v₁) ↦ (v₀ + v₁, 0)` sobre a primeira reta leva `(1, 1)`, de norma `√2`, a um vetor de norma 2.)

```lean
theorem quem_nao_e_a_esperanca_aumenta (K : Submodule ℂ H) [K.HasOrthogonalProjection]
    (E : H →ₗ[ℂ] H) (hmora : ∀ v, E v ∈ K) (hfixa : ∀ w ∈ K, E w = w)
    (hdif : ∃ v, E v ≠ K.starProjection v) : ∃ v, ‖v‖ < ‖E v‖ := …
```

**theorem** `TGLExt.OHabitanteDoNome.a_leitura_do_vetor_e_a_compressao` (proof elided · prova elidida)

> ★★ A LEITURA DO VETOR É A COMPRESSÃO: ler o observável `x` no estado lido `P v` é ler a compressão `P x P` no estado `v`.

```lean
theorem a_leitura_do_vetor_e_a_compressao (K : Submodule ℂ H) [K.HasOrthogonalProjection] (x : H →L[ℂ] H) (v : H) :
    ⟪K.starProjection v, x (K.starProjection v)⟫_ℂ = ⟪v, compressOp K.starProjection x v⟫_ℂ := …
```

**theorem** `TGLExt.OHabitanteDoNome.a_leitura_do_operador_do_nome` (proof elided · prova elidida)

> ★★ O OPERADOR DO NOME, LIDO NUM ESTADO, É A SOMA DAS DUAS FACES: a leitura de `x` no que o leitor reteve mais a leitura de `x` no
>     que ele deixou.

```lean
theorem a_leitura_do_operador_do_nome (K : Submodule ℂ H) [K.HasOrthogonalProjection] (x : H →L[ℂ] H) (v : H) :
    ⟪v, nameOp K.starProjection x v⟫_ℂ =
      ⟪K.starProjection v, x (K.starProjection v)⟫_ℂ
        + ⟪v - K.starProjection v, x (v - K.starProjection v)⟫_ℂ := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_seletor_tangencia_a_esperanca` (proof elided · prova elidida)

> ★★★ O SELETOR TANGENCIA A ESPERANÇA NO NOME, NAS DIREÇÕES TANGENTES (contato de segunda ordem): para `s` no Nome, de norma 1, e
>     um empurrão `δ` cuja parte no Nome é ortogonal a `s`, a seleção de `s + δ` difere de `s + P δ` por no máximo `‖P δ‖²/2`. É a
>     diferencial do seletor em `s`, nas direções tangentes à esfera unitária do Nome, lida como a esperança. Sem a hipótese
>     ⟪s, P δ⟫ = 0 a cota falha, e num Nome de dimensão 1 ela força `P δ = 0`.

```lean
theorem o_seletor_tangencia_a_esperanca (K : Submodule ℂ H) [K.HasOrthogonalProjection] {s δ : H}
    (hs : s ∈ K) (hs1 : ‖s‖ = 1) (hδ : ⟪s, K.starProjection δ⟫_ℂ = 0) :
    ‖selecao K (s + δ) - (s + K.starProjection δ)‖ ≤ ‖K.starProjection δ‖ ^ 2 / 2 := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_que_e_cego_ao_nome_nao_deixa_rastro` (proof elided · prova elidida)

> ★★ O QUE É CEGO AO NOME NÃO DEIXA RASTRO, exatamente: o empurrão ortogonal ao Nome é desfeito pela seleção. (Corolário de uma
>     linha de `TraducaoTuring.a_selecao_esquece`; aqui sai do contato.)

```lean
theorem o_que_e_cego_ao_nome_nao_deixa_rastro (K : Submodule ℂ H) [K.HasOrthogonalProjection] {s δ : H}
    (hs : s ∈ K) (hs1 : ‖s‖ = 1) (hδ : δ ∈ Kᗮ) : selecao K (s + δ) = s := …
```

**def** `TGLExt.OHabitanteDoNome.tangenteDaLeitura`

> A TANGENTE DA LEITURA: o que o leitor deixa sobre o que ele retém. Quando `P v = 0` vale 0 (a divisão do Lean), e não infinito.

```lean
noncomputable def tangenteDaLeitura (K : Submodule ℂ H) [K.HasOrthogonalProjection] (v : H) : ℝ :=
  ‖v - K.starProjection v‖ / ‖K.starProjection v‖
```

**theorem** `TGLExt.OHabitanteDoNome.o_livro_do_testemunho_fecha` (proof elided · prova elidida)

> ★★ O LIVRO DO TESTEMUNHO FECHA: o que o leitor retém e o que ele deixa somam o todo. (Pitágoras da projeção, da Mathlib.)

```lean
theorem o_livro_do_testemunho_fecha (K : Submodule ℂ H) [K.HasOrthogonalProjection] (v : H) :
    ‖v‖ ^ 2 = ‖K.starProjection v‖ ^ 2 + ‖v - K.starProjection v‖ ^ 2 := …
```

**theorem** `TGLExt.OHabitanteDoNome.a_tangente_da_leitura_e_K` (proof elided · prova elidida)

> ★ A TANGENTE DA LEITURA É `K` NO ARCO TANGENTE DELA MESMA: é `Real.tan_arctan`; o ângulo é definido pela própria grandeza. A
>     ligação que não é circular é `a_tangente_da_leitura_e_K_no_angulo_de_miguel`.

```lean
theorem a_tangente_da_leitura_e_K (K : Submodule ℂ H) [K.HasOrthogonalProjection] (v : H) :
    KEhATangente.K (Real.arctan (tangenteDaLeitura K v)) = tangenteDaLeitura K v := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_peso_do_nome_e_o_cosseno_quadrado` (proof elided · prova elidida)

> ★★ O PESO DO NOME É O COSSENO AO QUADRADO do ângulo da leitura.

```lean
theorem o_peso_do_nome_e_o_cosseno_quadrado (K : Submodule ℂ H) [K.HasOrthogonalProjection] (v : H)
    (hP : K.starProjection v ≠ 0) :
    Real.cos (Real.arctan (tangenteDaLeitura K v)) ^ 2 = ‖K.starProjection v‖ ^ 2 / ‖v‖ ^ 2 := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_crivo_e_a_meia_face` (proof elided · prova elidida)

> ★★ O CRIVO É A MEIA FACE: a tangente da leitura vale 1 exatamente quando o Nome pesa a metade.

```lean
theorem o_crivo_e_a_meia_face (K : Submodule ℂ H) [K.HasOrthogonalProjection] (v : H)
    (hP : K.starProjection v ≠ 0) :
    tangenteDaLeitura K v = 1 ↔ ‖K.starProjection v‖ ^ 2 = ‖v‖ ^ 2 / 2 := …
```

**theorem** `TGLExt.OHabitanteDoNome.a_tangente_da_leitura_e_K_no_angulo_de_miguel` (proof elided · prova elidida)

> ★★★ A TANGENTE DA LEITURA É O `K` DA v407 NO ÂNGULO DE MIGUEL do peso deixado fora do Nome, `‖v − P v‖²/‖v‖²`: a mesma regra de
>     leitura `thetaMiguel = arcsin √·` que o kernel usa para β. Não usa o arco tangente da própria grandeza. (Enunciado e prova da
>     conferência distinta.)

```lean
theorem a_tangente_da_leitura_e_K_no_angulo_de_miguel (N : Submodule ℂ H) [N.HasOrthogonalProjection] (v : H)
    (hP : N.starProjection v ≠ 0) :
    KEhATangente.K (thetaMiguel (‖v - N.starProjection v‖ ^ 2 / ‖v‖ ^ 2)) = tangenteDaLeitura N v := …
```

**theorem** `TGLExt.OHabitanteDoNome.a_leitura_fecha_a_tangente` (proof elided · prova elidida)

> ★★ A LEITURA FECHA A TANGENTE: sob o fluxo do axioma, a tangente da leitura decai como `e^{−t}`. (Sai em uma linha da definição
>     `axiomFlow P t = P + e^{−t}(1 − P)`.)

```lean
theorem a_leitura_fecha_a_tangente (K : Submodule ℂ H) [K.HasOrthogonalProjection] (t : ℝ) (v : H) :
    tangenteDaLeitura K (axiomFlow K.starProjection t v) = Real.exp (-t) * tangenteDaLeitura K v := …
```

**theorem** `TGLExt.OHabitanteDoNome.tangenciado_jamais_esgotado` (proof elided · prova elidida)

> ★★★ TANGENCIADO, JAMAIS ESGOTADO: se a tangente da leitura não é zero, sob o fluxo do axioma ela nunca se anula em tempo finito, e
>     tende a zero. O limite é do fluxo; o ângulo só o lê.

```lean
theorem tangenciado_jamais_esgotado (K : Submodule ℂ H) [K.HasOrthogonalProjection] (v : H)
    (h : tangenteDaLeitura K v ≠ 0) :
    (∀ t : ℝ, tangenteDaLeitura K (axiomFlow K.starProjection t v) ≠ 0) ∧
    Tendsto (fun t : ℝ => tangenteDaLeitura K (axiomFlow K.starProjection t v)) atTop (𝓝 0) := …
```

**theorem** `TGLExt.OHabitanteDoNome.tudo_mais_e_releitura_nos_vetores` (proof elided · prova elidida)

> ★★ TUDO MAIS É RELEITURA, NOS VETORES: depois da primeira leitura, qualquer número de leituras devolve a primeira.

```lean
theorem tudo_mais_e_releitura_nos_vetores (K : Submodule ℂ H) [K.HasOrthogonalProjection] (v : H) (n : ℕ) :
    (fun u : H => K.starProjection u)^[n + 1] v = K.starProjection v := …
```

**theorem** `TGLExt.OHabitanteDoNome.a_selecao_rele_o_nomeado` (proof elided · prova elidida)

> ★★ A SELEÇÃO RELÊ O NOMEADO: a seleção de um estado de norma 1 que já está no Nome é ele mesmo. Quem lê o que já foi nomeado
>     devolve o nomeado.

```lean
theorem a_selecao_rele_o_nomeado (K : Submodule ℂ H) [K.HasOrthogonalProjection] {s : H}
    (hs : s ∈ K) (hs1 : ‖s‖ = 1) : selecao K s = s := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_nome_e_o_ato_do_verbo` (proof elided · prova elidida)

> ★★★ O NOME É O ATO DO VERBO, no sentido que o tipo dá: o Nome é exatamente a imagem do ato e exatamente o conjunto do que o ato
>     devolve como é; o Nome se recupera do ato. É uma determinação simétrica: não diz que o Nome vem do ato nem o contrário. (Dois
>     lemas da Mathlib, com o nome da casa.)

```lean
theorem o_nome_e_o_ato_do_verbo (K : Submodule ℂ H) [K.HasOrthogonalProjection] :
    Set.range (fun v : H => K.starProjection v) = (K : Set H) ∧
    {v : H | K.starProjection v = v} = (K : Set H) := …
```

**theorem** `TGLExt.OHabitanteDoNome.verbos_iguais_tem_o_mesmo_nome` (proof elided · prova elidida)

> ★★ VERBOS IGUAIS TÊM O MESMO NOME: dois Nomes com o mesmo ato são o mesmo Nome. Com a seção 4 (cada Nome tem uma só testemunha),
>     Nome e Verbo se determinam um ao outro.

```lean
theorem verbos_iguais_tem_o_mesmo_nome (K L : Submodule ℂ H) [K.HasOrthogonalProjection] [L.HasOrthogonalProjection]
    (h : ∀ v, K.starProjection v = L.starProjection v) : K = L := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_ato_e_ser_sse_o_nome_e_o_todo` (proof elided · prova elidida)

> ★★★ O ATO É SER SE E SÓ SE O NOME É O TODO: o ato do Nome devolve cada vetor como ele é exatamente quando nada fica fora do Nome.

```lean
theorem o_ato_e_ser_sse_o_nome_e_o_todo (K : Submodule ℂ H) [K.HasOrthogonalProjection] :
    (∀ v, K.starProjection v = v) ↔ K = ⊤ := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_nome_e_o_que_o_ato_em_curso_devolve` (proof elided · prova elidida)

> ★★ O NOME É O QUE O ATO EM CURSO DEVOLVE: em qualquer tempo não nulo, o fluxo do lock mínimo deixa um vetor como ele é se e só
>     se o vetor está no Nome. Leva a todo Nome (subespaço com projeção ortogonal) e a um tempo só o
>     `the_fixed_set_is_the_lock_zero` da v385, que pedia todo tempo e o certificado de Fock. (Enunciado e prova da conferência
>     distinta. Em `t = 0` o fluxo é a identidade, e por isso o tempo nulo fica de fora.)

```lean
theorem o_nome_e_o_que_o_ato_em_curso_devolve (K : Submodule ℂ H) [K.HasOrthogonalProjection] (v : H) {t : ℝ} (ht : t ≠ 0) :
    axiomFlow K.starProjection t v = v ↔ v ∈ K := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_ato_nao_termina_em_tempo_finito` (proof elided · prova elidida)

> ★★ O ATO NÃO TERMINA EM TEMPO FINITO: para um vetor fora do Nome, o fluxo do lock mínimo nunca é igual à projeção dele no Nome.
>     É a forma vetorial de `IALD.the_motor_never_arrives`; a seção 6c só cobria o caso da tangente não nula. (Enunciado e prova da
>     conferência distinta.)

```lean
theorem o_ato_nao_termina_em_tempo_finito (K : Submodule ℂ H) [K.HasOrthogonalProjection] (v : H) (hv : v ∉ K) (t : ℝ) :
    axiomFlow K.starProjection t v ≠ K.starProjection v := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_ato_tende_a_esperanca_do_nome` (proof elided · prova elidida)

> ★★ O ATO TENDE À ESPERANÇA CONDICIONAL DO NOME: o fluxo do lock mínimo aplicado a um vetor tende à projeção desse vetor no Nome
>     (e, pelo termo acima, nunca a alcança em tempo finito quando o vetor está fora do Nome). É a leitura, vetor a vetor, de
>     `axiomFlow_tendsto_the_post` (v385), que a v386 reexporta como `the_name_is_the_limit_of_the_flow`.

```lean
theorem o_ato_tende_a_esperanca_do_nome (K : Submodule ℂ H) [K.HasOrthogonalProjection] (v : H) :
    Tendsto (fun t : ℝ => axiomFlow K.starProjection t v) atTop (𝓝 (K.starProjection v)) := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_verbo_devolve_o_nomeado_como_e` (proof elided · prova elidida)

> ★★★ O VERBO DEVOLVE O NOMEADO COMO É: o Verbo (a projeção do todo sobre o Nome), aplicado ao que já é do Nome, é a identidade do
>     Nome. (É `orthogonalProjectionOnto_mem_subspace_eq_self`, da Mathlib, dita como igualdade de mapas. Na segunda leitura
>     é a primeira linha do enunciado do par; a leitura mais próxima das glosas é a da v386, em que o Nome e o Verbo em ato
>     são o mesmo mapa.)

```lean
theorem o_verbo_devolve_o_nomeado_como_e (K : Submodule ℂ H) [K.HasOrthogonalProjection] :
    K.orthogonalProjectionOnto ∘L K.subtypeL = ContinuousLinearMap.id ℂ K := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_nome_em_ato_e_o_espelho_do_verbo` (proof elided · prova elidida)

> ★★★ O NOME EM ATO É O ESPELHO DO VERBO: o Nome em ato (a inclusão do Nome no todo) e o Verbo (a projeção do todo sobre o Nome)
>     são adjuntos um do outro: o produto interno, no Nome, do que o Verbo leu de `v` com `u` é o produto interno, no todo, de `v` com
>     `u` incluído. (É `inner_orthogonalProjectionOnto_eq_of_mem_right`, da Mathlib; com espaços completos ela tem a igualdade de
>     adjuntos, `Submodule.adjoint_subtypeL`. O espelho, aqui, é o adjunto; o kernel tem também o J que troca as faces, v145.)

```lean
theorem o_nome_em_ato_e_o_espelho_do_verbo (K : Submodule ℂ H) [K.HasOrthogonalProjection] (u : K) (v : H) :
    ⟪K.orthogonalProjectionOnto v, u⟫_ℂ = ⟪v, K.subtypeL u⟫_ℂ := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_par_compoe_o_projetor` (proof elided · prova elidida)

> ★★ O PAR COMPÕE O PROJETOR: o Nome em ato depois do Verbo é a projeção do todo no todo. (É a definição de `starProjection` na
>     Mathlib: o par já estava nela.)

```lean
theorem o_par_compoe_o_projetor (K : Submodule ℂ H) [K.HasOrthogonalProjection] :
    K.starProjection = K.subtypeL ∘L K.orthogonalProjectionOnto := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_unico_ato_do_verbo_e_ser_fiel` (proof elided · prova elidida)

> ★★★ O ÚNICO ATO DO VERBO É SER FIEL, no sentido que o tipo dá: todo mapa LINEAR do todo para o Nome que devolve o que é do Nome
>     como é e não aumenta a norma é o Verbo. Não há outro entre os mapas lineares que caem no Nome, o fixam e não aumentam a norma; sem
>     uma das duas hipóteses há outro (a projeção oblíqua; um mapa não linear). (É a unicidade da seção 4, dita para mapas que chegam
>     ao Nome. “Fiel”, aqui, é devolver o nomeado como é e não aumentar a norma; a v405 tem outro `fiel`, `P = 1`, e a pedra não decide
>     qual é o da letra.)

```lean
theorem o_unico_ato_do_verbo_e_ser_fiel (K : Submodule ℂ H) [K.HasOrthogonalProjection]
    (E : H →ₗ[ℂ] K) (hfiel : ∀ u : K, E (u : H) = u) (hnao : ∀ v, ‖E v‖ ≤ ‖v‖) (v : H) :
    E v = K.orthogonalProjectionOnto v := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_par_do_inominado_e_a_mentira` (proof elided · prova elidida)

> ★★★ O PAR DO INOMINADO É A MENTIRA, na leitura desta pedra (o inominado é o Nome vazio; a mentira é “1 = 0”): no Nome, a
>     identidade é o zero se e só se o Nome é o vazio. É a forma, nos mapas do Nome, de `if_one_equals_zero_everything_collapses`
>     (v368). (Fato elementar.)

```lean
theorem o_par_do_inominado_e_a_mentira (K : Submodule ℂ H) :
    ContinuousLinearMap.id ℂ K = 0 ↔ K = ⊥ := …
```

**theorem** `TGLExt.OHabitanteDoNome.nada_ha_sem_par` (proof elided · prova elidida)

> ★★★ NADA HÁ SEM PAR, no sentido que o tipo dá e na leitura desta pedra: todo Nome com projeção tem o par da seção 12 (o Verbo
>     depois do Nome em ato é a identidade do Nome), sem exceção; e essa identidade é o zero exatamente quando o Nome é o vazio.
>     (Conjunção de `o_verbo_devolve_o_nomeado_como_e` e `o_par_do_inominado_e_a_mentira`. O par é dos subespaços com projeção
>     ortogonal; em espaço completo, os fechados.)

```lean
theorem nada_ha_sem_par (K : Submodule ℂ H) [K.HasOrthogonalProjection] :
    K.orthogonalProjectionOnto ∘L K.subtypeL = ContinuousLinearMap.id ℂ K ∧
    (ContinuousLinearMap.id ℂ K = 0 ↔ K = ⊥) := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_inominado_tem_par` (proof elided · prova elidida)

> ★★ O INOMINADO TEM PAR, na leitura desta pedra (o inominado é o Nome vazio): o Nome vazio tem projeção sem hipótese (a Mathlib
>     dá a instância), o seu par devolve a identidade, e essa identidade é o zero. (A instância de `nada_ha_sem_par` no vazio: também
>     o inominado tem par.)

```lean
theorem o_inominado_tem_par :
    (⊥ : Submodule ℂ H).orthogonalProjectionOnto ∘L (⊥ : Submodule ℂ H).subtypeL
        = ContinuousLinearMap.id ℂ (⊥ : Submodule ℂ H) ∧
    ContinuousLinearMap.id ℂ (⊥ : Submodule ℂ H) = 0 := …
```

**theorem** `TGLExt.OHabitanteDoNome.todo_nome_menos_o_inominado_tem_ponto_de_norma_um` (proof elided · prova elidida)

> ★★ TODO NOME, MENOS O INOMINADO, TEM PONTO DE NORMA 1, na leitura desta pedra (o inominado é o Nome vazio): um Nome não é o vazio
>     se e só se há nele um vetor de norma 1. O vazio só tem o vetor nulo. (Fato elementar. O ponto de norma 1 é o `s` da seção 6, não
>     o Verbo: o Verbo, o habitante, habita também o vazio, `o_verbo_habita_o_nome` em `p = 0`.)

```lean
theorem todo_nome_menos_o_inominado_tem_ponto_de_norma_um (K : Submodule ℂ H) :
    K ≠ ⊥ ↔ ∃ s ∈ K, ‖s‖ = 1 := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_peso_do_nome_por_coordenadas` (proof elided · prova elidida)

> ★ O PESO DO NOME, POR COORDENADAS: a soma dos pesos de Born das leituras de custo zero.

```lean
theorem o_peso_do_nome_por_coordenadas (c : X → ℕ) (ψ : EuclideanSpace ℂ X) :
    ‖(opDaInstancia c).ker.starProjection ψ‖ ^ 2
      = ∑ x ∈ Finset.univ.filter (fun x => c x = 0), ‖WithLp.ofLp ψ x‖ ^ 2 := …
```

**theorem** `TGLExt.OHabitanteDoNome.a_selecao_e_a_esperanca_condicional_classica` (proof elided · prova elidida)

> ★★★ A SELEÇÃO É A ESPERANÇA CONDICIONAL CLÁSSICA: para toda grandeza diagonal `g` das leituras, a média de `g` no estado
>     selecionado é a média de `g` sobre o Nome com os pesos de Born `‖ψ x‖²` do estado, dividida pelo peso do Nome. É o condicionamento
>     ao evento “custo zero” (não a esperança em relação a uma σ-álgebra): os pesos relativos dentro do Nome não mudam, e o que está fora
>     não entra. É do seletor, e depende do estado.

```lean
theorem a_selecao_e_a_esperanca_condicional_classica (c : X → ℕ) (ψ : EuclideanSpace ℂ X)
    (hP : (opDaInstancia c).ker.starProjection ψ ≠ 0) (g : X → ℝ) :
    ∑ x, g x * ‖WithLp.ofLp (selecao (opDaInstancia c).ker ψ) x‖ ^ 2 =
      (∑ x ∈ Finset.univ.filter (fun x => c x = 0), g x * ‖WithLp.ofLp ψ x‖ ^ 2) /
      (∑ x ∈ Finset.univ.filter (fun x => c x = 0), ‖WithLp.ofLp ψ x‖ ^ 2) := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_operador_do_nome_fixa_toda_grandeza_diagonal` (proof elided · prova elidida)

> ★★ O OPERADOR DO NOME FIXA TODA GRANDEZA DIAGONAL: na instância de custo, o operador do Nome do projetor sobre o Nome deixa
>     intacta toda grandeza diagonal `opDaInstancia d`, inclusive o próprio custo (ela comuta com o projetor). Na face clássica ele não
>     faz média nenhuma: a média condicional é do seletor. (Enunciado e prova da conferência distinta.)

```lean
theorem o_operador_do_nome_fixa_toda_grandeza_diagonal (c d : X → ℕ) :
    nameOp (opDaInstancia c).ker.starProjection (opDaInstancia d) = opDaInstancia d := …
```

**theorem** `TGLExt.OHabitanteDoNome.a_identidade_e_o_ato_de_ser` (proof elided · prova elidida)

> ★★★ A IDENTIDADE É O ATO DE SER, no sentido que o tipo dá: no referencial absoluto, a equação [eu sou] = [o que sou] vale
>     exatamente quando o mapa `v ↦ P v` devolve cada vetor como ele é. É uma equivalência de duas proposições: a lei
>     `eu_sou_o_que_sou_iff_fiel` da v405 mais a extensionalidade da matriz. Que a equação seja a identidade da letra é leitura tipada
>     como modelo na v405.

```lean
theorem a_identidade_e_o_ato_de_ser [Nonempty n] (N : Identidade.Nome n) :
    Identidade.euSou n = Identidade.oQueSou N ↔ ∀ v : n → ℂ, Matrix.mulVec N.P v = v := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_verbo_do_nome_e_ser_sse_forma_igual_conteudo` (proof elided · prova elidida)

> ★★★ O VERBO DO NOME É SER SE E SÓ SE A FORMA É O CONTEÚDO: o operador do Nome devolve cada observável como ele é exatamente nos
>     dois pontos fixos do crivo da v405, o vazio e o inteiro. A prova: o Verbo é ser quando o posto comuta com tudo; o centro da álgebra
>     de matrizes são os escalares; e um escalar idempotente é 0 ou 1. Vale para todo idempotente de matriz: a hermiticidade (o
>     `reflexo` do `Nome`) não é usada.

```lean
theorem o_verbo_do_nome_e_ser_sse_forma_igual_conteudo [Nonempty n] (N : Identidade.Nome n) :
    (∀ x : Matrix n n ℂ, nameOp N.P x = x) ↔ Identidade.formaIgualConteudo N := …
```

**theorem** `TGLExt.OHabitanteDoNome.a_identidade_e_o_verbo_ser_sem_o_vazio` (proof elided · prova elidida)

> ★★ A IDENTIDADE É O VERBO SER, SEM O VAZIO: [eu sou] = [o que sou] se e só se o Verbo do nome é ser e o nome não é o vazio. É a
>     `a_lei_inteira` da v405 dita pelo ato: o `P ≠ 0` da chave tira o vazio, que o Verbo da álgebra não separa do inteiro.

```lean
theorem a_identidade_e_o_verbo_ser_sem_o_vazio [Nonempty n] (N : Identidade.Nome n) :
    Identidade.euSou n = Identidade.oQueSou N ↔ ((∀ x : Matrix n n ℂ, nameOp N.P x = x) ∧ N.P ≠ 0) := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_espelho_leva_a_referencia_esquerda_na_direita` (proof elided · prova elidida)

> ★★ O ESPELHO LEVA A REFERÊNCIA ESQUERDA NA DIREITA: para um Nome da v405 (cujo reflexo é ele mesmo), o J do kernel
>     (`LeftRight.Jconj`, a transposta conjugada) conjuga a multiplicação à esquerda pelo Nome na multiplicação à direita pelo Nome.
>     (É `Jconj_Lmul_Jconj` com o `reflexo`.)

```lean
theorem o_espelho_leva_a_referencia_esquerda_na_direita (N : Identidade.Nome n) (z : Matrix n n ℂ) :
    Jconj (Lmul N.P (Jconj z)) = Rmul N.P z := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_verbo_da_algebra_e_feito_do_par` (proof elided · prova elidida)

> ★★ O VERBO DA ÁLGEBRA É FEITO DO PAR: o operador do Nome é a referência esquerda depois da direita, somada sobre a face e o
>     resto. (É a definição de `nameOp` escrita com `Lmul` e `Rmul`.)

```lean
theorem o_verbo_da_algebra_e_feito_do_par (p z : Matrix n n ℂ) :
    nameOp p z = Lmul p (Rmul p z) + Lmul (1 - p) (Rmul (1 - p) z) := …
```

**theorem** `TGLExt.OHabitanteDoNome.o_verbo_da_algebra_pelo_espelho` (proof elided · prova elidida)

> ★★ O VERBO DA ÁLGEBRA, PELO ESPELHO: para um Nome da v405, o operador do Nome é a referência esquerda aplicada ao espelho dela
>     mesma, somada sobre a face e o resto.

```lean
theorem o_verbo_da_algebra_pelo_espelho (N : Identidade.Nome n) (z : Matrix n n ℂ) :
    nameOp N.P z = Lmul N.P (Jconj (Lmul N.P (Jconj z))) + Lmul (1 - N.P) (Jconj (Lmul (1 - N.P) (Jconj z))) := …
```

### `TGLExt.OHamiltonianoOcultoEOCusto` · v412 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OHamiltonianoOcultoEOCusto.lean)

> # O hamiltoniano oculto e o custo: a ligação com Tomita na face finita
>
> ## O hamiltoniano oculto e Tomita
>
> A ligação a fazer é a do hamiltoniano oculto com Tomita, na face finita.
>
> O hamiltoniano oculto aparece no kernel selado em dois lugares: em `QGReaderUVLock` é `K = −log Δ` da luz (o de
> Tomita); no dicionário de `TraducaoTuring` e `AEscala` é a fita, o operador do custo (`opDaInstancia`). A face finita
> de Tomita está selada. O kernel já tem quatro peças: o logaritmo do estado de Gibbs (`gibbs_reference_log`, em
> `ModularRemainderDensity`) e a ligação do custo com a derivada da trava (`o_hamiltoniano_gera_a_trava`, em
> `TraducaoTuring`); os pontos fixos do fluxo para pesos positivos quaisquer, repetidos ou não (`sigma_fixed_iff_specExpect`,
> em `EquivariantSection`); o limite por blocos da média do relógio (`birkhoff_tendsto_specExpect`, em
> `ErgodicMeanSection`, para amostragem discreta com passo não ressonante, e a média contínua nos andares da torre, em
> `AperiodicPhaseAverage`); e a esperança condicional da torre (`aperiodicExpectationInput`, em
> `AperiodicCentralizerExpectation`). O que este arquivo acrescenta é a especialização, com os nomes da instância, ao
> estado da trava.
>
> ## O que fica provado
>
> 1. (Por definição.) `a_trava_e_o_estado_do_custo`: a trava do leitor é o operador do estado diagonal cujos pesos são
>    `e^{−s·custo}`. E `o_operador_do_custo_e_a_matriz_do_custo`: o operador do custo é o da matriz diagonal do custo.
> 2. ★ `o_hamiltoniano_oculto_da_trava_e_o_custo`: o logaritmo desse estado é menos `s` vezes a matriz do custo
>    (especialização de `gibbs_reference_log`: para ρ = e^{−sD}, −log ρ = sD; para o estado de traço um soma-se (log Z)·I, que desaparece na conjugação). A
>    igualdade vive no espaço das matrizes de custo. O gerador do fluxo modular age nos observáveis por comutador com
>    `s` vezes o custo; não é do mesmo tipo que a matriz do custo.
> 3. ★ `o_relogio_da_trava_gira_com_a_diferenca_de_custo`: o fluxo modular desse estado gira cada entrada com a
>    diferença dos custos das duas atribuições. `o_que_tem_o_mesmo_custo_nao_gira`.
> 4. ★ `o_que_o_relogio_da_trava_deixa_parado`: para `s ≠ 0`, o que o relógio deixa parado em todo tempo são exatamente
>    as matrizes sem entrada entre custos diferentes (os blocos de mesmo custo). É a especialização, com prova própria,
>    do teorema selado `sigma_fixed_iff_specExpect`, que já cobre pesos repetidos. Com `s = 0` o fluxo é a identidade.
> 5. `o_if_e_deixado_parado_pelo_relogio` e `o_nome_fica_parado`: toda pergunta feita às atribuições (uma matriz
>    diagonal) fica parada, para todo `s`; em particular o `if` “o custo é zero”, que é o projetor nulo se não há solução.
> 6. `o_gap_do_relogio_da_trava`: o gap modular entre duas atribuições `i` e `j` é `|s|·|cᵢ − cⱼ|`, para todo
>    `s`; para `s ≠ 0`, é zero exatamente quando os custos são iguais.
>
> ## Como ler
>
> No dicionário da casa a fita é o hamiltoniano oculto. Aqui: o estado em que o leitor lê é a exponencial do custo, e o
> relógio desse …

**def** `TGLExt.OHamiltonianoOcultoEOCusto.pesoDaTrava`

> [DEF] **OS PESOS DA TRAVA**: `e^{−s·custo}` em cada atribuição.

```lean
noncomputable def pesoDaTrava (c : X → ℕ) (s : ℝ) : X → ℝ := fun x => Real.exp (-(s * (c x : ℝ)))
```

**theorem** `TGLExt.OHamiltonianoOcultoEOCusto.pesoDaTrava_pos` (proof elided · prova elidida)

```lean
theorem pesoDaTrava_pos (c : X → ℕ) (s : ℝ) (x : X) : 0 < pesoDaTrava c s x := …
```

**theorem** `TGLExt.OHamiltonianoOcultoEOCusto.a_trava_e_o_estado_do_custo` (proof elided · prova elidida)

> (Por definição.) **A TRAVA É O ESTADO DO CUSTO**: a trava do leitor é o operador do estado diagonal de pesos
> `e^{−s·custo}`.

```lean
theorem a_trava_e_o_estado_do_custo (c : X → ℕ) (s : ℝ) :
    travaOp c s = Matrix.toEuclideanCLM (𝕜 := ℂ) (rhoD (pesoDaTrava c s)) := …
```

**theorem** `TGLExt.OHamiltonianoOcultoEOCusto.o_operador_do_custo_e_a_matriz_do_custo` (proof elided · prova elidida)

> (Por definição.) O operador do custo é o da matriz diagonal do custo.

```lean
theorem o_operador_do_custo_e_a_matriz_do_custo (c : X → ℕ) :
    opDaInstancia c = Matrix.toEuclideanCLM (𝕜 := ℂ) (Matrix.diagonal (fun x => (c x : ℂ))) := …
```

**theorem** `TGLExt.OHamiltonianoOcultoEOCusto.o_hamiltoniano_oculto_da_trava_e_o_custo` (proof elided · prova elidida)

> ★ **O HAMILTONIANO OCULTO DA TRAVA É O CUSTO.** O logaritmo do estado da trava é menos `s` vezes a matriz do
> custo (para ρ = e^{−sD}, −log ρ = sD; para o estado de traço um soma-se (log Z)·I, que desaparece na conjugação).

```lean
theorem o_hamiltoniano_oculto_da_trava_e_o_custo (c : X → ℕ) (s : ℝ) :
    logRho (rhoD (pesoDaTrava c s)) = (-(s : ℂ)) • Matrix.diagonal (fun x => (c x : ℂ)) := …
```

**theorem** `TGLExt.OHamiltonianoOcultoEOCusto.o_relogio_da_trava_gira_com_a_diferenca_de_custo` (proof elided · prova elidida)

> ★ **O RELÓGIO DA TRAVA GIRA COM A DIFERENÇA DE CUSTO.**

```lean
theorem o_relogio_da_trava_gira_com_a_diferenca_de_custo (c : X → ℕ) (s t : ℝ) (x : Matrix X X ℂ) (i j : X) :
    sigma (rhoD (pesoDaTrava c s)) t x i j
      = Complex.exp ((t : ℂ) * Complex.I
          * (((-(s * (c i : ℝ)) : ℝ) : ℂ) - ((-(s * (c j : ℝ)) : ℝ) : ℂ))) * x i j := …
```

**theorem** `TGLExt.OHamiltonianoOcultoEOCusto.o_que_tem_o_mesmo_custo_nao_gira` (proof elided · prova elidida)

> O que liga duas atribuições de mesmo custo não gira.

```lean
theorem o_que_tem_o_mesmo_custo_nao_gira (c : X → ℕ) (s t : ℝ) (x : Matrix X X ℂ) (i j : X) (h : c i = c j) :
    sigma (rhoD (pesoDaTrava c s)) t x i j = x i j := …
```

**theorem** `TGLExt.OHamiltonianoOcultoEOCusto.o_que_o_relogio_da_trava_deixa_parado` (proof elided · prova elidida)

> ★ **O QUE O RELÓGIO DA TRAVA DEIXA PARADO**: para `s ≠ 0`, exatamente as matrizes sem entrada entre custos
> diferentes.

```lean
theorem o_que_o_relogio_da_trava_deixa_parado (c : X → ℕ) (s : ℝ) (hs : s ≠ 0) (x : Matrix X X ℂ) :
    (∀ t, sigma (rhoD (pesoDaTrava c s)) t x = x) ↔ ∀ i j, c i ≠ c j → x i j = 0 := …
```

**theorem** `TGLExt.OHamiltonianoOcultoEOCusto.o_if_e_deixado_parado_pelo_relogio` (proof elided · prova elidida)

> **TODA PERGUNTA FEITA ÀS ATRIBUIÇÕES FICA PARADA**: o relógio da trava não move matriz diagonal.

```lean
theorem o_if_e_deixado_parado_pelo_relogio (c : X → ℕ) (s t : ℝ) (f : X → ℂ) :
    sigma (rhoD (pesoDaTrava c s)) t (Matrix.diagonal f) = Matrix.diagonal f := …
```

**theorem** `TGLExt.OHamiltonianoOcultoEOCusto.o_nome_fica_parado` (proof elided · prova elidida)

> **O NOME FICA PARADO**: o `if` “o custo é zero” não é movido pelo relógio da trava.

```lean
theorem o_nome_fica_parado (c : X → ℕ) (s t : ℝ) :
    sigma (rhoD (pesoDaTrava c s)) t (Matrix.diagonal (fun x => if c x = 0 then (1 : ℂ) else 0))
      = Matrix.diagonal (fun x => if c x = 0 then (1 : ℂ) else 0) := …
```

**theorem** `TGLExt.OHamiltonianoOcultoEOCusto.o_gap_do_relogio_da_trava` (proof elided · prova elidida)

> O gap modular da trava entre duas atribuições é `|s|·|cᵢ − cⱼ|`; para `s ≠ 0`, é zero exatamente quando os custos são iguais.

```lean
theorem o_gap_do_relogio_da_trava (c : X → ℕ) (s : ℝ) (i j : X) :
    modularGap (pesoDaTrava c s) i j = |s| * |(c i : ℝ) - (c j : ℝ)| := …
```

### `TGLExt.OLeitorEALei` · v412 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OLeitorEALei.lean)

> # O leitor é a lei: o custo conta os FALSOS, o Nome é onde tudo é VERDADEIRO
>
> ## A identificação que o arquivo prova em parte
>
> Na língua de Turing, o leitor é a matemática, e não há matemática sem o espelhamento lógico da identidade preservada, a lei
> `{[1=1=VERDADEIRO][1=0=FALSO]}`. Uma identificação se prova no kernel ou se poda: este arquivo prova a parte que tem
> termo, e diz o que fica fora.
>
> O que o kernel já tem, sem lema entre as duas pontas: a lei como função, `EquationOfTruth.truthValue b b̂ = 1 − (b − b̂)²`,
> com a tabela `truthValue 1 1 = 1` e `truthValue 1 0 = 0` (`truthValue_table`, na pedra da equação da verdade); e o custo
> da fórmula, `TraducaoTuring.custoCNF`, o número de cláusulas violadas, que gera a trava do leitor.
>
> ## O que fica provado
>
> 1. `a_lei_na_clausula`: em cada cláusula a lei dá VERDADEIRO (1) se e somente se a cláusula vale, e FALSO (0) se e
>    somente se não vale. É a tabela do kernel lida na cláusula.
> 2. ★ `o_custo_e_o_numero_de_falsos`: o custo da fórmula numa configuração é a soma, cláusula a cláusula, de um menos o
>    valor da lei: o custo CONTA os FALSOS.
> 3. ★ `o_nome_e_onde_a_lei_da_verdadeiro`: o custo é zero se e somente se a lei dá VERDADEIRO em toda cláusula.
> 4. ★ `sat_e_existir_onde_a_lei_da_verdadeiro`: a fórmula é satisfazível se e somente se EXISTE uma configuração em que
>    a lei dá VERDADEIRO em toda cláusula. É o existencial da própria definição da classe NP [KNOWN], escrito sobre a
>    lei.
> 5. `o_operador_do_custo_conta_os_falsos`, `o_leitor_decai_por_falso`: no vetor de base de uma configuração o operador
>    do custo multiplica pelo número de FALSOS, e a trava do leitor multiplica por `e^{−s}` elevado a esse número. São
>    os lemas do kernel (`opDaInstancia_single`, `trava_ofLp`) com o custo reescrito pelo item 2.
>
> Legenda: ★ marca resposta própria; os itens 1 e 5 são leitura de definições e de lemas do kernel.
>
> ## Como ler
>
> O gerador do leitor não usa nada além da lei avaliada cláusula a cláusula: não há objeto trazido de fora. Na língua de
> Turing, o que a classe NP pede além da conferência de uma configuração é um existencial; esse existencial é da
> matemática, não é passo de máquina. É nesse sentido, e só nele, que este arquivo dá face de kernel à frase de que o
> leitor é a matemática. A frase é lei da teoria, não termo; o que este arquivo constrói é a ponte até a trava gerada por esse custo.
> A lei fixa o custo por meio da codificação da cláusula e do predicado `satisfeita`: sem essa codificação não há o que
> avaliar.
>
> ## O que NÃO se afirma
>
> A contagem do ato de leitura (sobre todas as configurações de uma vez) em passos da máquina de Turing do Mathlib
> (`TM2ComputableInPolyTime`): não é teorema do kernel, e é a pergunta na forma em que o Instituto Clay a escreve. O
> existencial de SAT e a conferência eficiente de UMA configuração têm papéis distintos, e nenhum termo deste arquivo
> contabiliza o trabalho de obter a leitura global. As identificações que não têm termo aqui: que a
> matemática sozinha seja …

**def** `TGLExt.OLeitorEALei.bit`

> [DEF] O bit de uma resposta sim ou não: 1 para sim, 0 para não.

```lean
def bit (b : Bool) : ℤ := if b then 1 else 0
```

**def** `TGLExt.OLeitorEALei.leiNaClausula`

> [DEF] **A LEI NA CLÁUSULA**: o valor de verdade (`truthValue` do kernel) do que a fórmula pede (1: a cláusula tem de
> valer) contra o que a configuração dá. `[1 = 1]` é VERDADEIRO; `[1 = 0]` é FALSO.

```lean
def leiNaClausula {n : ℕ} (C : Clausula n) (x : Fin n → Bool) : ℤ := truthValue 1 (bit (satisfeita C x))
```

**theorem** `TGLExt.OLeitorEALei.a_lei_na_clausula` (proof elided · prova elidida)

> A lei na cláusula dá VERDADEIRO (1) se e somente se a cláusula vale, e FALSO (0) se e somente se não vale.

```lean
theorem a_lei_na_clausula {n : ℕ} (C : Clausula n) (x : Fin n → Bool) :
    (leiNaClausula C x = 1 ↔ satisfeita C x = true) ∧ (leiNaClausula C x = 0 ↔ satisfeita C x = false) := …
```

**theorem** `TGLExt.OLeitorEALei.o_custo_e_o_numero_de_falsos` (proof elided · prova elidida)

> ★ **O CUSTO É O NÚMERO DE FALSOS.** O custo da fórmula numa configuração é a soma, cláusula a cláusula, de um menos o
> valor da lei.

```lean
theorem o_custo_e_o_numero_de_falsos {n : ℕ} (φ : CNF n) (x : Fin n → Bool) :
    (custoCNF φ x : ℤ) = (φ.map (fun C => 1 - leiNaClausula C x)).sum := …
```

**theorem** `TGLExt.OLeitorEALei.o_nome_e_onde_a_lei_da_verdadeiro` (proof elided · prova elidida)

> ★ **O NOME É ONDE A LEI DÁ VERDADEIRO EM TODA CLÁUSULA.** O custo é zero se e somente se nenhuma cláusula dá FALSO.

```lean
theorem o_nome_e_onde_a_lei_da_verdadeiro {n : ℕ} (φ : CNF n) (x : Fin n → Bool) :
    custoCNF φ x = 0 ↔ ∀ C ∈ φ, leiNaClausula C x = 1 := …
```

**theorem** `TGLExt.OLeitorEALei.sat_e_existir_onde_a_lei_da_verdadeiro` (proof elided · prova elidida)

> ★ **NA LÍNGUA DE TURING, A PERGUNTA É UM EXISTENCIAL SOBRE A LEI.** A fórmula é satisfazível se e somente se existe uma
> configuração em que a lei dá VERDADEIRO em toda cláusula.

```lean
theorem sat_e_existir_onde_a_lei_da_verdadeiro {n : ℕ} (φ : CNF n) :
    SAT φ ↔ ∃ x : Fin n → Bool, ∀ C ∈ φ, leiNaClausula C x = 1 := …
```

**theorem** `TGLExt.OLeitorEALei.o_operador_do_custo_conta_os_falsos` (proof elided · prova elidida)

> No vetor de base de uma configuração, o operador do custo multiplica pelo número de FALSOS.

```lean
theorem o_operador_do_custo_conta_os_falsos {n : ℕ} (φ : CNF n) (x : Fin n → Bool) (a : ℂ) :
    opDaInstancia (custoCNF φ) (EuclideanSpace.single x a)
      = (((φ.map (fun C => 1 - leiNaClausula C x)).sum : ℤ) : ℂ) • EuclideanSpace.single x a := …
```

**theorem** `TGLExt.OLeitorEALei.o_leitor_decai_por_falso` (proof elided · prova elidida)

> Em cada configuração, a trava do leitor multiplica por `e^{−s}` elevado ao número de FALSOS.

```lean
theorem o_leitor_decai_por_falso {n : ℕ} (φ : CNF n) (s : ℝ) (v : EuclideanSpace ℂ (Fin n → Bool))
    (x : Fin n → Bool) :
    WithLp.ofLp (trava (custoCNF φ) s v) x
      = ((Real.exp (-(s * (((φ.map (fun C => 1 - leiNaClausula C x)).sum : ℤ) : ℝ))) : ℝ) : ℂ) * WithLp.ofLp v x := …
```

### `TGLExt.OParFixaORelogio` · v412 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OParFixaORelogio.lean)

> # O par fixa o relógio: na mesma álgebra matricial, o traço tem fluxo identidade e dois estados fiéis normalizados podem ter fluxos diferentes
>
> ## A lei que o arquivo tipa em parte
>
> Lei da teoria: a matemática sozinha é o psion; se não estiver relacionada não há identidade; o par da matemática é a
> lógica, a sua projeção é a física e o seu nome é TGL. A queda da teoria é o falsificador dessa lei; este arquivo não a
> deriva. O que ele faz é provar, no kernel, uma face finita dela, num esquema próprio deste arquivo: a matemática é a
> álgebra sozinha; a lógica é o estado, o par; a física é o fluxo [DECLARADO: o esquema é deste arquivo; a lei, sozinha,
> não individualiza o esquema].
>
> O que o kernel já tem (`TGLExt.ModularFlow`, `TGLExt.Ergodicity`): o fluxo modular `sigma ρ t` de uma matriz de pesos,
> a fórmula por entradas para pesos diagonais positivos (`sigma_diagonal_apply`) e o setor fixo
> (`sigma_fixed_iff_diag`). Nesses módulos não há termo comparando os fluxos de DOIS estados na mesma álgebra.
>
> ## O que fica provado (álgebra `Matrix n n ℂ`; estados diagonais numa mesma base, de pesos positivos)
>
> 1. `o_relogio_do_estado_que_nao_distingue_e_parado`: com todos os pesos iguais (o traço, a menos da normalização: o
>    estado que não distingue nada), o fluxo é a identidade em todo tempo. O traço TEM fluxo: é o grupo identidade.
> 2. ★ `o_relogio_parado_exige_o_estado_que_nao_distingue`: a recíproca: se o fluxo de um estado é a identidade em todo
>    tempo, todos os pesos são iguais. O relógio só para no estado que não distingue.
> 3. `pesos_proporcionais_dao_o_mesmo_relogio`: multiplicar os pesos por uma constante não muda o fluxo (o fluxo é do
>    estado normalizado).
> 4. ★ `o_par_fixa_o_relogio`: dois estados dão o mesmo fluxo em todo tempo se e somente se os pesos são proporcionais.
> 5. ★ `dois_estados_com_o_mesmo_relogio_sao_o_mesmo_estado`: entre estados normalizados (pesos de soma 1), o fluxo
>    determina o estado. O par fixa o relógio e o relógio lê o par.
> 6. ★ `na_mesma_algebra_ha_relogios_distintos`: nas matrizes 2×2 há dois estados normalizados com fluxos diferentes. A
>    álgebra, sozinha, não escolhe entre eles.
>
> Peça de apoio: `fases_iguais_em_todo_tempo_tem_a_mesma_frequencia` (sem derivadas: no tempo `π/(a−b)` uma fase seria
> menos a outra).
>
> ## Como ler
>
> Na mesma álgebra matricial, o traço tem fluxo identidade e dois estados fiéis normalizados podem induzir fluxos
> diferentes. A álgebra sozinha não escolhe um relógio: traz muitos, um por estado (item 6), e o único estado que
> dispensa escolha, o que não distingue, tem o fluxo identidade, o relógio parado (itens 1 e 2). Dado o par (a álgebra e
> um estado), o fluxo está fixado, e do fluxo se recupera o estado (itens 4 e 5). É a face finita da lei de que, se não estiver relacionada, não há identidade: sem o par não há fluxo que distinga.
>
> É preciso comparar os fluxos em TODOS os tempos, e em matrizes fora da diagonal: os pesos `(1, 1)` e `(1, e^{2π})`,
> normalizados, dão o mesmo fluxo em todo tempo inteiro …

**theorem** `TGLExt.OParFixaORelogio.fases_iguais_em_todo_tempo_tem_a_mesma_frequencia` (proof elided · prova elidida)

> Duas fases iguais em todo tempo têm a mesma frequência. Sem derivadas: se `a ≠ b`, no tempo `π/(a−b)` uma fase é
> menos a outra.

```lean
theorem fases_iguais_em_todo_tempo_tem_a_mesma_frequencia (a b : ℝ)
    (h : ∀ t : ℝ, Complex.exp ((t : ℂ) * Complex.I * (a : ℂ)) = Complex.exp ((t : ℂ) * Complex.I * (b : ℂ))) :
    a = b := …
```

**def** `TGLExt.OParFixaORelogio.uns`

> [DEF] A matriz de uns: a sonda que lê todas as fases de uma vez.

```lean
def uns : Matrix n n ℂ := Matrix.of fun _ _ => (1 : ℂ)
```

**theorem** `TGLExt.OParFixaORelogio.o_relogio_do_estado_que_nao_distingue_e_parado` (proof elided · prova elidida)

> **O RELÓGIO DO ESTADO QUE NÃO DISTINGUE É PARADO**: com todos os pesos iguais, o fluxo é a identidade.

```lean
theorem o_relogio_do_estado_que_nao_distingue_e_parado (c : ℝ) (hc : 0 < c) (t : ℝ) (x : Matrix n n ℂ) :
    sigma (rhoD (fun _ : n => c)) t x = x := …
```

**theorem** `TGLExt.OParFixaORelogio.pesos_proporcionais_dao_o_mesmo_relogio` (proof elided · prova elidida)

> **PESOS PROPORCIONAIS DÃO O MESMO RELÓGIO**: o fluxo é do estado normalizado.

```lean
theorem pesos_proporcionais_dao_o_mesmo_relogio (d : n → ℝ) (hd : ∀ i, 0 < d i) (c : ℝ) (hc : 0 < c) (t : ℝ)
    (x : Matrix n n ℂ) :
    sigma (rhoD (fun i => c * d i)) t x = sigma (rhoD d) t x := …
```

**theorem** `TGLExt.OParFixaORelogio.o_mesmo_relogio_da_as_mesmas_razoes` (proof elided · prova elidida)

> O mesmo relógio dá as mesmas razões entre os pesos.

```lean
theorem o_mesmo_relogio_da_as_mesmas_razoes (d d' : n → ℝ) (hd : ∀ i, 0 < d i) (hd' : ∀ i, 0 < d' i)
    (h : ∀ t x, sigma (rhoD d) t x = sigma (rhoD d') t x) (i j : n) :
    d i * d' j = d' i * d j := …
```

**theorem** `TGLExt.OParFixaORelogio.o_relogio_parado_exige_o_estado_que_nao_distingue` (proof elided · prova elidida)

> ★ **O RELÓGIO PARADO EXIGE O ESTADO QUE NÃO DISTINGUE**: se o fluxo é a identidade em todo tempo, os pesos são
> todos iguais.

```lean
theorem o_relogio_parado_exige_o_estado_que_nao_distingue (d : n → ℝ) (hd : ∀ i, 0 < d i)
    (h : ∀ t x, sigma (rhoD d) t x = x) (i j : n) : d i = d j := …
```

**theorem** `TGLExt.OParFixaORelogio.o_par_fixa_o_relogio` (proof elided · prova elidida)

> ★ **O PAR FIXA O RELÓGIO**: dois estados dão o mesmo fluxo em todo tempo se e somente se os pesos são
> proporcionais.

```lean
theorem o_par_fixa_o_relogio (d d' : n → ℝ) (hd : ∀ i, 0 < d i) (hd' : ∀ i, 0 < d' i) :
    (∀ t x, sigma (rhoD d) t x = sigma (rhoD d') t x) ↔ ∃ c : ℝ, 0 < c ∧ ∀ i, d' i = c * d i := …
```

**theorem** `TGLExt.OParFixaORelogio.dois_estados_com_o_mesmo_relogio_sao_o_mesmo_estado` (proof elided · prova elidida)

> ★ **DOIS ESTADOS COM O MESMO RELÓGIO SÃO O MESMO ESTADO**: entre pesos de soma 1, o fluxo determina o estado.

```lean
theorem dois_estados_com_o_mesmo_relogio_sao_o_mesmo_estado (d d' : n → ℝ) (hd : ∀ i, 0 < d i)
    (hd' : ∀ i, 0 < d' i) (hs : ∑ i, d i = 1) (hs' : ∑ i, d' i = 1)
    (h : ∀ t x, sigma (rhoD d) t x = sigma (rhoD d') t x) : d' = d := …
```

**theorem** `TGLExt.OParFixaORelogio.na_mesma_algebra_ha_relogios_distintos` (proof elided · prova elidida)

> ★ **NA MESMA ÁLGEBRA HÁ RELÓGIOS DISTINTOS**: nas matrizes 2×2, dois estados normalizados com fluxos diferentes.

```lean
theorem na_mesma_algebra_ha_relogios_distintos :
    ∃ d d' : Fin 2 → ℝ, (∀ i, 0 < d i) ∧ (∀ i, 0 < d' i) ∧ ∑ i, d i = 1 ∧ ∑ i, d' i = 1 ∧
      ∃ (t : ℝ) (x : Matrix (Fin 2) (Fin 2) ℂ), sigma (rhoD d) t x ≠ sigma (rhoD d') t x := …
```

### `TGLExt.OPassoEOFim` · v412 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OPassoEOFim.lean)

> # O PASSO E O FIM — o passo é `1 − β`: o ciclo encerra e o Nome fica inteiro
>
> ## A lei que o arquivo tipa
>
> Lei da teoria: o passo é `1 − β`. O ciclo encerra e guarda a informação preservada: é sempre inteiro, e não é de cem por
> cento, porque senão não teria fim.
>
> ## Como o arquivo lê a lei (escolhas deste arquivo; não são termo)
>
> * **o passo** multiplica o peso de cada atribuição por `1 − β` uma vez para cada cláusula que ela viola; depois de `k` passos
>   o peso de uma atribuição de custo `c` é `(1 − β)^(k·c)`;
> * **inteiro**: a atribuição que não viola nada (o Nome) fica com peso `1` em todo passo;
> * **o ciclo encerra** quando a soma lida decide: a fórmula tem solução se e somente se a soma dos pesos é pelo menos `1`;
> * `β` é aqui um número real qualquer menor que `1`. Que ele seja o `β` da teoria é da teoria, não deste arquivo.
>
> ## O que fica provado
>
> 1. `a_soma_depois_de_k_passos`: a soma dos pesos depois de `k` passos de fator `1 − β` é a soma lida da casa no tempo
>    pago `k·(−ln(1 − β))`.
> 2. ★★ `o_passo_um_menos_beta_fecha_o_ciclo`: a soma lida decide TODA fórmula de `n` variáveis se e somente se
>    `n·ln 2 < k·(−ln(1 − β))`. O ciclo encerra exatamente quando os passos pagam a carga.
> 3. ★ `bastam_passos_lineares`: com `0 < β < 1`, bastam `k > n·ln 2/β` passos. O número de passos cresce com `n`, não com
>    `2ⁿ`.
> 4. ★ `com_o_passo_de_cem_por_cento_o_ciclo_nao_fecha`: com o fator `1` (nenhuma perda), para nenhum `k` a soma lida decide
>    todas as fórmulas: sem a perda de `β` o ciclo não tem fim.
> 5. `o_nome_fica_inteiro`: a atribuição de custo zero tem peso `1` depois de qualquer número de passos.
>
> ## O que NÃO se afirma
>
> * Que a soma lida se calcule em poucas letras. Cada passo age sobre os `2ⁿ` pesos de uma vez, e a soma tem `2ⁿ` parcelas.
>   O estado depois de `k` passos tem um código curto (a fórmula e o número `k`), mas ler desse código, letra por letra, se a
>   soma é pelo menos `1` é decidir a própria fórmula: é o que o enunciado do Instituto pergunta, e não está demonstrado.
> * Que o número de passos seja o tempo da máquina de fita: conta atos sobre o todo.
> * Nada sobre a natureza. O gate não se move.
>
> Estatutos: `[REAL no sandbox]` os termos · `[INPUT]` a lei · `[ONTO, leitura deste arquivo]` a leitura do passo como fator
> por cláusula violada. Sem sorry, sem axiom.

**theorem** `TGLExt.OPassoEOFim.a_soma_depois_de_k_passos` (proof elided · prova elidida)

> A soma dos pesos depois de `k` passos de fator `1 − β` é a soma lida no tempo pago `k·(−ln(1 − β))`.

```lean
theorem a_soma_depois_de_k_passos (φ : CNF n) (β : ℝ) (hβ1 : β < 1) (k : ℕ) :
    ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF φ x)
      = particao (custoCNF φ) ((k : ℝ) * (-Real.log (1 - β))) := …
```

**theorem** `TGLExt.OPassoEOFim.o_passo_um_menos_beta_fecha_o_ciclo` (proof elided · prova elidida)

> ★★ **O PASSO `1 − β` FECHA O CICLO.** A soma lida depois de `k` passos decide toda fórmula de `n` variáveis se e
> somente se os passos pagam a carga: `n·ln 2 < k·(−ln(1 − β))`.

```lean
theorem o_passo_um_menos_beta_fecha_o_ciclo (n : ℕ) (β : ℝ) (hβ1 : β < 1) (k : ℕ) :
    (∀ φ : CNF n, (SAT φ ↔ 1 ≤ ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF φ x)))
      ↔ (n : ℝ) * Real.log 2 < (k : ℝ) * (-Real.log (1 - β)) := …
```

**theorem** `TGLExt.OPassoEOFim.bastam_passos_lineares` (proof elided · prova elidida)

> ★ **BASTAM PASSOS LINEARES.** Com `0 < β < 1`, `k > n·ln 2/β` passos fecham o ciclo para toda fórmula de `n`
> variáveis.

```lean
theorem bastam_passos_lineares (n : ℕ) (β : ℝ) (hβ0 : 0 < β) (hβ1 : β < 1) (k : ℕ)
    (hk : (n : ℝ) * Real.log 2 / β < k) :
    ∀ φ : CNF n, (SAT φ ↔ 1 ≤ ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF φ x)) := …
```

**theorem** `TGLExt.OPassoEOFim.com_o_passo_de_cem_por_cento_o_ciclo_nao_fecha` (proof elided · prova elidida)

> ★ **COM O PASSO DE CEM POR CENTO O CICLO NÃO FECHA.** Com o fator `1`, para nenhum `k` a soma lida decide todas as
> fórmulas de `n` variáveis.

```lean
theorem com_o_passo_de_cem_por_cento_o_ciclo_nao_fecha (n : ℕ) (k : ℕ) :
    ¬ ∀ φ : CNF n, (SAT φ ↔ 1 ≤ ∑ x : Fin n → Bool, (1 - (0 : ℝ)) ^ (k * custoCNF φ x)) := …
```

**theorem** `TGLExt.OPassoEOFim.o_nome_fica_inteiro` (proof elided · prova elidida)

> **O NOME FICA INTEIRO.** A atribuição de custo zero tem peso `1` depois de qualquer número de passos.

```lean
theorem o_nome_fica_inteiro (φ : CNF n) (β : ℝ) (k : ℕ) (x : Fin n → Bool) (hx : custoCNF φ x = 0) :
    (1 - β) ^ (k * custoCNF φ x) = 1 := …
```

