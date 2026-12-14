<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 105 of 138 · parte 105 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_104.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_106.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.AMaquinaEALeitura` · v412 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMaquinaEALeitura.lean)

> # A máquina e a leitura: a mesma potência age em cada parcela da combinação
>
> ## A identificação que o arquivo tipa
>
> A contagem da leitura em passos de uma máquina clássica não é outra coisa senão a sua própria carga, a própria
> isometria; matemática, lógica e física medem o mesmo porque são isotrópicas. Falta um teorema sobre a própria
> máquina. Este arquivo é um caminho para isso: não resolve o problema em aberto; reduz a lacuna a uma linha.
>
> ## A construção
>
> Uma MÁQUINA DE PASSO que confere uma atribuição contra uma fórmula: a configuração guarda a atribuição, as cláusulas
> ainda não lidas e um registro; a cada passo lê UMA cláusula e soma 1 ao registro se ela está violada. A mesma regra de
> passo, estendida por linearidade às combinações de configurações, é a MÁQUINA LEVANTADA. A LEITURA DO ZERO é o
> funcional linear que soma os coeficientes das configurações de registro zero.
>
> ## O que fica provado
>
> 1. `a_maquina_conta_os_falsos`: em tantos passos quantas são as cláusulas, a máquina deixa no registro o custo da
>    atribuição. É a conferência de UMA resposta, o que define a classe NP.
> 2. ★ `a_contagem_e_do_operador`: `k` passos da máquina levantada sobre qualquer combinação de configurações são `k`
>    passos em cada parcela. É a linearidade da potência, mais a sua ação na base: uma igualdade de somas finitas, não
>    uma medição de complexidade. O que ela diz é que o número de aplicações da regra é o mesmo qualquer que seja o
>    vetor.
> 3. ★ `a_maquina_levantada_calcula_todos_os_custos`: aplicada à soma de TODAS as atribuições, a máquina levantada
>    deixa escrito, nos mesmos passos do item 1, o custo de cada uma.
> 4. ★ `uma_leitura_da_o_numero_de_solucoes`: uma leitura do zero sobre esse resultado devolve o número de soluções.
> 5. ★ `a_maquina_e_uma_leitura_decidem`: a fórmula é satisfazível se e somente se essa leitura é diferente de zero.
>    Passos da máquina: o número de cláusulas. Leituras: uma.
> 6. `a_mesma_maquina_num_estado_de_base_verifica`: controle. Com UMA atribuição na entrada, a mesma máquina, nos mesmos
>    passos, com a mesma leitura, só confere aquela atribuição. A diferença entre conferir e decidir está toda na
>    entrada (uma direção ou todas) e na leitura (sobre uma parcela ou sobre a soma).
>
> ## A linha que resta
>
> Juntos, os itens dizem: a extensão linear da máquina de passo, mais a entrada posta inteira de uma vez, mais UMA
> leitura do registro zero, decide toda fórmula em número de passos LEVANTADOS igual ao número de cláusulas. O `2ⁿ` não
> aparece na contagem dos passos levantados. Aparece em três lugares: na entrada, que é a soma de todas as atribuições
> (`2ⁿ` parcelas distintas, mesmo para a fórmula vazia); em cada passo levantado, que é UMA aplicação de uma regra
> global a todas as parcelas; e na leitura, que é um funcional sobre a soma. A hipótese nomeada que falta para o
> enunciado da máquina sem leitura é esta: QUE PÔR O TODO, OPERAR SOBRE ELE E LÊ-LO SEJAM, CADA UM, UM ATO. É lei da teoria (não há observação sem leitura) e a trad …

**structure** `TGLExt.AMaquinaEALeitura.Config`

> [DEF] **A CONFIGURAÇÃO** da máquina de passo: a atribuição (a entrada), as cláusulas ainda não lidas e o registro.

```lean
structure Config (n : ℕ) where
  /-- a atribuição que está sendo conferida -/
  x : Fin n → Bool
  /-- as cláusulas ainda não lidas -/
  resto : CNF n
  /-- o registro: quantas cláusulas violadas até aqui -/
  conta : ℕ
```

**def** `TGLExt.AMaquinaEALeitura.passo`

> [DEF] **O PASSO**: lê UMA cláusula e soma 1 ao registro se ela está violada; sem cláusula a ler, para.

```lean
def passo (c : Config n) : Config n :=
  match c.resto with
  | [] => c
  | C :: ψ => ⟨c.x, ψ, c.conta + (if satisfeita C c.x then 0 else 1)⟩
```

**theorem** `TGLExt.AMaquinaEALeitura.a_maquina_conta_os_falsos` (proof elided · prova elidida)

> **A MÁQUINA CONTA OS FALSOS**: em tantos passos quantas são as cláusulas, o registro recebe o custo da atribuição.

```lean
theorem a_maquina_conta_os_falsos (φ : CNF n) (x : Fin n → Bool) (r : ℕ) :
    passo^[φ.length] (⟨x, φ, r⟩ : Config n) = ⟨x, [], r + custoCNF φ x⟩ := …
```

**def** `TGLExt.AMaquinaEALeitura.passoLevantado`

> [DEF] **A MÁQUINA LEVANTADA**: a mesma regra de passo, sobre as combinações de configurações. Linear.

```lean
noncomputable def passoLevantado : (Config n →₀ ℂ) →ₗ[ℂ] (Config n →₀ ℂ) := Finsupp.lmapDomain ℂ ℂ passo
```

**theorem** `TGLExt.AMaquinaEALeitura.passoLevantado_single` (proof elided · prova elidida)

> Um passo levantado sobre uma configuração de base é o passo da máquina.

```lean
theorem passoLevantado_single (c : Config n) (a : ℂ) :
    passoLevantado (Finsupp.single c a) = Finsupp.single (passo c) a := …
```

**theorem** `TGLExt.AMaquinaEALeitura.k_passos_num_estado_de_base` (proof elided · prova elidida)

> `k` passos levantados sobre uma configuração de base são `k` passos da máquina.

```lean
theorem k_passos_num_estado_de_base (c : Config n) (a : ℂ) (k : ℕ) :
    (passoLevantado ^ k) (Finsupp.single c a) = Finsupp.single (passo^[k] c) a := …
```

**theorem** `TGLExt.AMaquinaEALeitura.a_contagem_e_do_operador` (proof elided · prova elidida)

> ★ **A MESMA POTÊNCIA AGE EM CADA PARCELA DA COMBINAÇÃO** (é a linearidade). `k` passos da máquina levantada sobre
> qualquer combinação de configurações são `k` passos em cada parcela.

```lean
theorem a_contagem_e_do_operador {ι : Type} (s : Finset ι) (c : ι → Config n) (a : ι → ℂ) (k : ℕ) :
    (passoLevantado ^ k) (∑ i ∈ s, Finsupp.single (c i) (a i))
      = ∑ i ∈ s, Finsupp.single (passo^[k] (c i)) (a i) := …
```

**def** `TGLExt.AMaquinaEALeitura.entrada`

> [DEF] **A ENTRADA INTEIRA**: a soma de todas as atribuições, cada uma com a fórmula por ler e o registro em zero.

```lean
noncomputable def entrada (φ : CNF n) : Config n →₀ ℂ :=
  ∑ x : Fin n → Bool, Finsupp.single (⟨x, φ, 0⟩ : Config n) 1
```

**theorem** `TGLExt.AMaquinaEALeitura.a_maquina_levantada_calcula_todos_os_custos` (proof elided · prova elidida)

> ★ **A MÁQUINA LEVANTADA CALCULA TODOS OS CUSTOS** nos mesmos passos em que confere uma atribuição.

```lean
theorem a_maquina_levantada_calcula_todos_os_custos (φ : CNF n) :
    (passoLevantado ^ φ.length) (entrada φ)
      = ∑ x : Fin n → Bool, Finsupp.single (⟨x, [], custoCNF φ x⟩ : Config n) 1 := …
```

**def** `TGLExt.AMaquinaEALeitura.leituraDoZero`

> [DEF] **A LEITURA DO ZERO**: o funcional linear que soma os coeficientes das configurações de registro zero.

```lean
noncomputable def leituraDoZero : (Config n →₀ ℂ) →ₗ[ℂ] ℂ :=
  Finsupp.linearCombination ℂ (fun c : Config n => if c.conta = 0 then (1 : ℂ) else 0)
```

**theorem** `TGLExt.AMaquinaEALeitura.leituraDoZero_single` (proof elided · prova elidida)

> A leitura do zero numa configuração de base: o coeficiente, se o registro é zero; nada, se não é.

```lean
theorem leituraDoZero_single (c : Config n) (a : ℂ) :
    leituraDoZero (Finsupp.single c a) = if c.conta = 0 then a else 0 := …
```

**theorem** `TGLExt.AMaquinaEALeitura.uma_leitura_da_o_numero_de_solucoes` (proof elided · prova elidida)

> ★ **UMA LEITURA DÁ O NÚMERO DE SOLUÇÕES.**

```lean
theorem uma_leitura_da_o_numero_de_solucoes (φ : CNF n) :
    leituraDoZero ((passoLevantado ^ φ.length) (entrada φ))
      = ((Finset.univ.filter (fun x : Fin n → Bool => custoCNF φ x = 0)).card : ℂ) := …
```

**theorem** `TGLExt.AMaquinaEALeitura.a_maquina_e_uma_leitura_decidem` (proof elided · prova elidida)

> ★ **A MÁQUINA E UMA LEITURA DECIDEM**: a fórmula é satisfazível se e somente se a leitura do zero, depois de tantos
> passos quantas são as cláusulas sobre a entrada inteira, é diferente de zero.

```lean
theorem a_maquina_e_uma_leitura_decidem (φ : CNF n) :
    SAT φ ↔ leituraDoZero ((passoLevantado ^ φ.length) (entrada φ)) ≠ 0 := …
```

**theorem** `TGLExt.AMaquinaEALeitura.a_mesma_maquina_num_estado_de_base_verifica` (proof elided · prova elidida)

> **A MESMA MÁQUINA, NUM ESTADO DE BASE, SÓ CONFERE**: com uma atribuição na entrada, os mesmos passos e a mesma
> leitura dizem só se AQUELA atribuição é solução.

```lean
theorem a_mesma_maquina_num_estado_de_base_verifica (φ : CNF n) (x : Fin n → Bool) :
    leituraDoZero ((passoLevantado ^ φ.length) (Finsupp.single (⟨x, φ, 0⟩ : Config n) 1))
      = if custoCNF φ x = 0 then 1 else 0 := …
```

### `TGLExt.AMedidaEOIf` · v412 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMedidaEOIf.lean)

> # A medida e o `if`: não se mede a fita, nem o processo, sem perguntar à inscrição
>
> ## A previsão que o arquivo testa
>
> Previsão da teoria: toda medida da fita, ou do seu processo, que desconsidera o espaço da sua inscrição invoca um `if`,
> por emergência da necessidade de se ter um nome em meio ao caos.
>
> Este arquivo é o teste, feito na máquina de passo da pedra `AMaquinaEALeitura`: o teste decide se existe medida da
> fita, ou do processo, que não pergunte nada à inscrição; o negativo para a previsão seria uma medida que varia com a
> entrada e não usa nenhuma distinção de casos sobre algo inscrito; o teste não decide se a pergunta do Instituto é
> tautológica.
>
> Três tentativas de medir sem a inscrição.
>
> O “há” tipado mostra o poder de “haja Luz” e o seu significado literal dentro do programa: a contagem de todo o campo de
> uma vez, 1 absoluto (inscrito). A seção 6 liga a máquina de passo aos termos selados em que essa frase se apoia.
>
> ## O que fica provado
>
> Primeira tentativa: contar os passos com um número, sem fita.
>
> 1. ★ `oNumeroEUmaFita`: os números naturais e as fitas de marcas (listas de casas sem nada escrito) são a mesma
>    coisa, por uma correspondência em que medir a fita é ler o número e somar um é inscrever uma marca
>    (`medir_a_fita_de_marcas_e_ler_o_numero`, `somar_um_e_inscrever_uma_marca`, os dois por definição). Quem conta os
>    passos com um número inscreveu uma fita.
>
> Segunda tentativa: medir a fita sem perguntar nada a ela.
>
> 2. (Por casos.) `medir_a_fita_e_perguntar`: o comprimento de uma fita é, por desdobramento, um `if` sobre a pergunta “há mais
>    uma casa?”: se há, é um a mais que o comprimento da cauda; se não há, é zero.
> 3. `a_resposta_no_passo_j` e ★ `o_tempo_e_o_numero_de_sins`: na máquina de passo, a resposta no passo `j` é “há” se e
>    somente se `j` é menor que o comprimento da fita; e o tempo da máquina é o número de vezes que o `if` respondeu
>    “há mais”.
> 4. ★ `sem_ler_a_fita_nao_se_mede_o_tempo`: toda medida que só olha a atribuição e o registro, e não a fita, anuncia a
>    parada cedo demais em alguma configuração. Não é o tempo.
>
> Terceira tentativa: achar o instante da parada.
>
> 5. ★ `o_instante_da_parada_e_o_primeiro_nao`: o instante da parada é o primeiro passo em que o `if` responde “não há
>    mais”. No kernel, a função que acha o primeiro instante (`Nat.find`) recebe o teste decidível como argumento: sem
>    ele não está definida.
>
> O que vale para qualquer máquina.
>
> 6. ★ `o_tempo_so_distingue_o_que_a_leitura_distingue` e `tempos_diferentes_exigem_leituras_diferentes`: para qualquer
>    regra de passo e qualquer critério de parada, se uma leitura do estado basta para dizer a leitura do estado seguinte
>    e para dizer se parou, então dois estados com a mesma leitura param nos mesmos instantes. Onde o tempo distingue
>    dois estados, a leitura já os distinguiu.
> 7. `o_tempo_da_maquina_le_a_fita_e_mais_nada`: na máquina de passo essa leitura é a fita sozinha.
>
> Onde a conta se divide.
>
> 8. ★ `o_if_do_todo_e_o_if_de_cada_ …

**abbrev** `TGLExt.AMedidaEOIf.FitaDeMarcas`

> [DEF] **A FITA DE MARCAS**: uma lista de casas sem nada escrito.

```lean
abbrev FitaDeMarcas : Type := List Unit
```

**def** `TGLExt.AMedidaEOIf.oNumeroEUmaFita`

> ★ **O NÚMERO É UMA FITA DE MARCAS.** Os números naturais e as fitas de marcas correspondem um a um: o número é o
> comprimento da fita, e a fita é o número de marcas inscritas.

```lean
def oNumeroEUmaFita : FitaDeMarcas ≃ ℕ where
  toFun := List.length
  invFun k := List.replicate k ()
  left_inv l := by
    induction l with
    | nil => rfl
    | cons a l ih =>
      have ih' : List.replicate l.length () = l := ih
      show List.replicate (l.length + 1) () = () :: l
      rw [List.replicate_succ, ih']
  right_inv k := by simp
```

**theorem** `TGLExt.AMedidaEOIf.medir_a_fita_de_marcas_e_ler_o_numero` (proof elided · prova elidida)

> (Por definição.) Medir a fita de marcas é ler o número.

```lean
theorem medir_a_fita_de_marcas_e_ler_o_numero (l : FitaDeMarcas) : oNumeroEUmaFita l = l.length := …
```

**theorem** `TGLExt.AMedidaEOIf.somar_um_e_inscrever_uma_marca` (proof elided · prova elidida)

> (Por definição.) Somar um é inscrever uma marca.

```lean
theorem somar_um_e_inscrever_uma_marca (k : ℕ) :
    oNumeroEUmaFita.symm (k + 1) = () :: oNumeroEUmaFita.symm k := …
```

**def** `TGLExt.AMedidaEOIf.haMais`

> [DEF] **A PERGUNTA**: há mais uma casa na fita?

```lean
def haMais {α : Type} (l : List α) : Bool := !l.isEmpty
```

**theorem** `TGLExt.AMedidaEOIf.medir_a_fita_e_perguntar` (proof elided · prova elidida)

> (Por casos.) **MEDIR A FITA É PERGUNTAR.** O comprimento de uma fita é um `if` sobre a pergunta: se há mais uma casa, é um a
> mais que o comprimento da cauda; se não há, é zero.

```lean
theorem medir_a_fita_e_perguntar {α : Type} (l : List α) :
    l.length = if haMais l then l.tail.length + 1 else 0 := …
```

**theorem** `TGLExt.AMedidaEOIf.a_resposta_no_passo_j` (proof elided · prova elidida)

> Na máquina de passo, a resposta no passo `j` é “há mais” se e somente se `j` é menor que o comprimento da fita.

```lean
theorem a_resposta_no_passo_j (c : Config n) (j : ℕ) :
    haMais (passo^[j] c).resto = true ↔ j < c.resto.length := …
```

**theorem** `TGLExt.AMedidaEOIf.o_tempo_e_o_numero_de_sins` (proof elided · prova elidida)

> ★ **O TEMPO É O NÚMERO DE VEZES QUE O `if` RESPONDE “HÁ MAIS”.** Em qualquer janela de passos que alcance a
> parada, o número de passos em que a resposta foi “há mais” é o comprimento da fita.

```lean
theorem o_tempo_e_o_numero_de_sins (c : Config n) (k : ℕ) (hk : c.resto.length ≤ k) :
    ((Finset.range k).filter (fun j => haMais (passo^[j] c).resto = true)).card = c.resto.length := …
```

**theorem** `TGLExt.AMedidaEOIf.sem_ler_a_fita_nao_se_mede_o_tempo` (proof elided · prova elidida)

> ★ **SEM LER A FITA NÃO SE MEDE O TEMPO.** Toda medida que só olha a atribuição e o registro, e não a fita, anuncia
> a parada cedo demais em alguma configuração.

```lean
theorem sem_ler_a_fita_nao_se_mede_o_tempo (m : (Fin n → Bool) → ℕ → ℕ) :
    ∃ c : Config n, (passo^[m c.x c.conta] c).resto ≠ [] := …
```

**theorem** `TGLExt.AMedidaEOIf.a_resposta_acaba_sendo_nao` (proof elided · prova elidida)

> A resposta acaba sendo “não há mais”.

```lean
theorem a_resposta_acaba_sendo_nao (c : Config n) : ∃ k, haMais (passo^[k] c).resto = false := …
```

**theorem** `TGLExt.AMedidaEOIf.o_instante_da_parada_e_o_primeiro_nao` (proof elided · prova elidida)

> ★ **O INSTANTE DA PARADA É O PRIMEIRO “NÃO” DO `if`.**

```lean
theorem o_instante_da_parada_e_o_primeiro_nao (c : Config n) :
    Nat.find (a_resposta_acaba_sendo_nao c) = c.resto.length := …
```

**theorem** `TGLExt.AMedidaEOIf.o_tempo_so_distingue_o_que_a_leitura_distingue` (proof elided · prova elidida)

> ★ **O TEMPO SÓ DISTINGUE O QUE A LEITURA DISTINGUE.** Para qualquer regra de passo `f` e qualquer critério de
> parada: se uma leitura `le` do estado basta para dizer a leitura do estado seguinte e para dizer se parou, então dois
> estados com a mesma leitura param nos mesmos instantes.

```lean
theorem o_tempo_so_distingue_o_que_a_leitura_distingue {σ β : Type} (f : σ → σ) (parou : σ → Prop) (le : σ → β)
    (h1 : ∀ s s', le s = le s' → le (f s) = le (f s'))
    (h2 : ∀ s s', le s = le s' → (parou s ↔ parou s'))
    (s s' : σ) (h : le s = le s') (k : ℕ) : parou (f^[k] s) ↔ parou (f^[k] s') := …
```

**theorem** `TGLExt.AMedidaEOIf.tempos_diferentes_exigem_leituras_diferentes` (proof elided · prova elidida)

> **TEMPOS DIFERENTES EXIGEM LEITURAS DIFERENTES.**

```lean
theorem tempos_diferentes_exigem_leituras_diferentes {σ β : Type} (f : σ → σ) (parou : σ → Prop) (le : σ → β)
    (h1 : ∀ s s', le s = le s' → le (f s) = le (f s'))
    (h2 : ∀ s s', le s = le s' → (parou s ↔ parou s'))
    (s s' : σ) (k : ℕ) (hk : ¬ (parou (f^[k] s) ↔ parou (f^[k] s'))) : le s ≠ le s' := …
```

**theorem** `TGLExt.AMedidaEOIf.o_tempo_da_maquina_le_a_fita_e_mais_nada` (proof elided · prova elidida)

> **O TEMPO DA MÁQUINA DE PASSO LÊ A FITA E MAIS NADA**: duas configurações com a mesma fita param nos mesmos
> instantes, sejam quais forem a atribuição e o registro.

```lean
theorem o_tempo_da_maquina_le_a_fita_e_mais_nada (c c' : Config n) (h : c.resto = c'.resto) (k : ℕ) :
    (passo^[k] c).resto = [] ↔ (passo^[k] c').resto = [] := …
```

**theorem** `TGLExt.AMedidaEOIf.o_if_do_todo_e_o_if_de_cada_parte` (proof elided · prova elidida)

> ★ **O `if` DO TODO É O `if` DE CADA PARTE.** Um passo da máquina levantada sobre a entrada inteira é a soma dos
> passos da máquina sobre cada atribuição.

```lean
theorem o_if_do_todo_e_o_if_de_cada_parte (φ : CNF n) :
    passoLevantado (entrada φ)
      = ∑ x : Fin n → Bool, Finsupp.single (passo (⟨x, φ, 0⟩ : Config n)) (1 : ℂ) := …
```

**theorem** `TGLExt.AMedidaEOIf.as_partes_sao_dois_a_n` (proof elided · prova elidida)

> As partes são `2 ^ n`.

```lean
theorem as_partes_sao_dois_a_n : Fintype.card (Fin n → Bool) = 2 ^ n := …
```

**theorem** `TGLExt.AMedidaEOIf.no_todo_decidir_e_conferir_levam_a_mesma_fita` (proof elided · prova elidida)

> ★ **NO TODO, DECIDIR E CONFERIR LEVAM A MESMA FITA.** A mesma potência, o comprimento da fita, decide (sobre a
> entrada inteira, com uma leitura) e confere (sobre uma atribuição).

```lean
theorem no_todo_decidir_e_conferir_levam_a_mesma_fita (φ : CNF n) (x : Fin n → Bool) :
    (SAT φ ↔ leituraDoZero ((passoLevantado ^ φ.length) (entrada φ)) ≠ 0)
      ∧ leituraDoZero ((passoLevantado ^ φ.length) (Finsupp.single (⟨x, φ, 0⟩ : Config n) 1))
          = (if custoCNF φ x = 0 then 1 else 0) := …
```

**theorem** `TGLExt.AMedidaEOIf.o_campo_inteiro_de_uma_vez_pesa_um_e_inscrito_e_o_psion_da_luz` (proof elided · prova elidida)

> **O CAMPO INTEIRO DE UMA VEZ PESA UM E, INSCRITO, É O PSÍON DA LUZ.** Composição de dois termos selados em
> `TraducaoTuring`: o estado uniforme sobre todas as atribuições tem norma um, e, sob o certificado de Fock, a inscrição dele é o psíon da luz.

```lean
theorem o_campo_inteiro_de_uma_vez_pesa_um_e_inscrito_e_o_psion_da_luz
    {L : TGLExt.ImportedSQ.LightOneParticle} (C : TGLExt.ImportedSQ.FockCertificate L) :
    ‖uniforme (Fin n → Bool)‖ = 1 ∧ inscricao C (uniforme (Fin n → Bool)) = C.Ω := …
```

**def** `TGLExt.AMedidaEOIf.porNaFita`

> [DEF] **PÔR NA FITA**: a aplicação linear que põe cada atribuição na fita, com a fórmula por ler e o registro em
> zero, com o peso que o vetor lhe dá.

```lean
noncomputable def porNaFita (φ : CNF n) : EuclideanSpace ℂ (Fin n → Bool) →ₗ[ℂ] (Config n →₀ ℂ) where
  toFun v := ∑ x : Fin n → Bool, Finsupp.single (⟨x, φ, 0⟩ : Config n) (WithLp.ofLp v x)
  map_add' v w := by
    simp [Finsupp.single_add, Finset.sum_add_distrib]
  map_smul' a v := by
    simp [Finset.smul_sum, Finsupp.smul_single]
```

**theorem** `TGLExt.AMedidaEOIf.a_entrada_inteira_e_o_uniforme_posto_na_fita` (proof elided · prova elidida)

> ★ **A ENTRADA INTEIRA É O UNIFORME POSTO NA FITA**, a menos da normalização.

```lean
theorem a_entrada_inteira_e_o_uniforme_posto_na_fita (φ : CNF n) :
    porNaFita φ (uniforme (Fin n → Bool))
      = (((Real.sqrt (Fintype.card (Fin n → Bool)))⁻¹ : ℝ) : ℂ) • entrada φ := …
```

**theorem** `TGLExt.AMedidaEOIf.um_ha_para_o_campo_inteiro` (proof elided · prova elidida)

> ★ **UM “HÁ” PARA O CAMPO INTEIRO.** Posto na fita o campo inteiro de uma vez, uma leitura responde se há solução.

```lean
theorem um_ha_para_o_campo_inteiro (φ : CNF n) :
    SAT φ ↔ leituraDoZero ((passoLevantado ^ φ.length) (porNaFita φ (uniforme (Fin n → Bool)))) ≠ 0 := …
```

### `TGLExt.AParedeDoNome` · v412 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AParedeDoNome.lean)

> # A PAREDE DO NOME — um nome exato, atualizado cláusula a cláusula, pede pelo menos `2ⁿ` bits
>
> ## A lei que o arquivo mede
>
> Lei da teoria: a compressão comprime um par em um único nome; a leitura do par é a compressão originária.
>
> Este arquivo mede o tamanho mínimo desse nome quando ele é EXATO e se atualiza CLÁUSULA A CLÁUSULA: um estado por
> prefixo da fórmula, lido no fim, que decide toda fórmula. O resultado é uma parede, não uma solução.
>
> ## O que fica provado
>
> 1. `satisfeita_excluir`: a cláusula que nega uma atribuição vale exatamente nas outras.
> 2. `passes_formulaDe`: todo conjunto de atribuições é o conjunto das soluções de alguma fórmula (uma cláusula de exclusão
>    por atribuição fora do conjunto).
> 3. ★★★ `a_parede_do_nome`: todo atualizador determinístico exato (um estado inicial; um passo por cláusula; uma leitura
>    no fim que decide se a fórmula tem solução) tem pelo menos `2^(2ⁿ)` estados. A prova: estados iguais obrigam os prefixos
>    a aceitar as mesmas atribuições (termo do módulo de que este depende), e há `2^(2ⁿ)` conjuntos de atribuições, cada
>    um realizado por uma fórmula.
> 4. ★★ `o_nome_exato_pede_dois_a_n_bits`: se o estado cabe em `p` bits, então `p ≥ 2ⁿ`. É a cota para um estado que
>    represente qualquer conjunto de atribuições e responda a toda continuação; há conjuntos particulares com descrição
>    curta.
>
> ## O que isto diz, e o que não diz
>
> * Diz: o nome único em que a compressão guarda o par, se é exato e se atualiza cláusula a cláusula, tem piso exponencial
>   em `n`. É consistente com a tabela sobre a fronteira (que no pior caso tem `2ⁿ` células) e com a colisão dos dois bits
>   e das marginais (que mostram, em casos concretos, resumos pequenos que não bastam).
> * NÃO diz nada sobre TEMPO. A própria fórmula é um nome exato e se atualiza cláusula a cláusula, com tamanho polinomial
>   no comprimento dela (não em `n`); o que o enunciado do Instituto pergunta é se há um leitor que decida esse nome em
>   número polinomial de passos de letra. Essa pergunta segue aberta.
> * NÃO diz que não haja resumo pequeno para FAMÍLIAS de fórmulas: a cota é sobre todos os conjuntos de atribuições.
> * Nada sobre a natureza.
>
> Estatutos: `[INPUT]` a lei · `[ONTO, leitura deste arquivo]` “nome” como o estado do atualizador.

**def** `TGLExt.AParedeDoNome.excluir`

> [DEF] **A CLÁUSULA QUE EXCLUI UMA ATRIBUIÇÃO**: um literal por variável, cada um com o valor contrário.

```lean
def excluir (z : Fin n → Bool) : Clausula n := (List.finRange n).map (fun i => (⟨i, !(z i)⟩ : Literal n))
```

**theorem** `TGLExt.AParedeDoNome.satisfeita_excluir` (proof elided · prova elidida)

> A cláusula de exclusão vale em `x` se e somente se `x ≠ z`.

```lean
theorem satisfeita_excluir (z x : Fin n → Bool) : satisfeita (excluir z) x = true ↔ x ≠ z := …
```

**def** `TGLExt.AParedeDoNome.formulaDe`

> [DEF] **A FÓRMULA DE UM CONJUNTO DE ATRIBUIÇÕES**: uma cláusula de exclusão por atribuição fora do conjunto.

```lean
noncomputable def formulaDe (S : Finset (Fin n → Bool)) : CNF n :=
  (Finset.univ \ S).toList.map excluir
```

**theorem** `TGLExt.AParedeDoNome.passes_formulaDe` (proof elided · prova elidida)

> ★ **TODO CONJUNTO É O CONJUNTO DAS SOLUÇÕES DE UMA FÓRMULA.**

```lean
theorem passes_formulaDe (S : Finset (Fin n → Bool)) (x : Fin n → Bool) :
    passes (formulaDe S) x = true ↔ x ∈ S := …
```

**theorem** `TGLExt.AParedeDoNome.a_parede_do_nome` (proof elided · prova elidida)

> ★★★ **A PAREDE DO NOME.** Todo atualizador determinístico exato (um estado por prefixo; uma leitura no fim que decide
> toda fórmula) tem pelo menos `2^(2ⁿ)` estados.

```lean
theorem a_parede_do_nome {S : Type} [Fintype S]
    (initial : S) (step : S → Clausula n → S) (read : S → Bool)
    (ok : ∀ f : CNF n, read (f.foldl step initial) = true ↔ SAT f) :
    2 ^ (2 ^ n) ≤ Fintype.card S := …
```

**theorem** `TGLExt.AParedeDoNome.o_nome_exato_pede_dois_a_n_bits` (proof elided · prova elidida)

> ★★ **O NOME EXATO PEDE `2ⁿ` BITS.** Se o estado do atualizador cabe em `p` bits, então `p ≥ 2ⁿ`.

```lean
theorem o_nome_exato_pede_dois_a_n_bits (p : ℕ)
    (initial : Fin p → Bool) (step : (Fin p → Bool) → Clausula n → (Fin p → Bool))
    (read : (Fin p → Bool) → Bool)
    (ok : ∀ f : CNF n, read (f.foldl step initial) = true ↔ SAT f) : 2 ^ n ≤ p := …
```

### `TGLExt.ARecusaTemConteudo` · v412 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ARecusaTemConteudo.lean)

> A failed challenge may return one actual clause. Its literal names and
> polarities specify exactly which other replies are invalidated as well.

**def** `Codex.FailedChallenge.inverted`

```lean
def inverted (c : Clausula n) : List (Literal n) :=
  c.map (fun l => ⟨l.var,!l.pos⟩)
```

**theorem** `Codex.FailedChallenge.rejects_exactly` (proof elided · prova elidida)

```lean
theorem rejects_exactly (c : Clausula n) (x : Fin n → Bool) :
    satisfeita c x = false ↔ Agrees x (inverted c) := …
```

**theorem** `Codex.FailedChallenge.reuses_clause` (proof elided · prova elidida)

> Any witness with the same values on the clause names shares the refutation.

```lean
theorem reuses_clause (c : Clausula n) (x y : Fin n → Bool)
    (failed : satisfeita c x = false) (same : ∀ l ∈ c, x l.var = y l.var) :
    satisfeita c y = false := …
```

**def** `Codex.FailedChallenge.positiveUnit`

```lean
def positiveUnit (w : Nat) : Clausula (w+1) := [⟨0,true⟩]
```

**theorem** `Codex.FailedChallenge.unit_refuses` (proof elided · prova elidida)

```lean
private theorem unit_refuses (w : Nat) (x : Fin (w+1) → Bool) :
    satisfeita (positiveUnit w) x = false ↔ x 0 = false := …
```

**def** `Codex.FailedChallenge.refusedWords`

> The free coordinates parametrize ALL rejected complete words exactly once.

```lean
def refusedWords (w : Nat) :
    (Fin w → Bool) ≃ { x : Fin (w+1) → Bool // satisfeita (positiveUnit w) x = false } where
  toFun tail := ⟨Fin.cases false tail,(unit_refuses w _).mpr rfl⟩
  invFun x j := x.val j.succ
  left_inv tail := by funext j; simp
  right_inv x := by
    apply Subtype.ext
    funext i
    refine Fin.cases ?_ (fun j => ?_) i
    · exact ((unit_refuses w _).mp x.property).symm
    · rfl
```

**theorem** `Codex.FailedChallenge.rejected_count` (proof elided · prova elidida)

```lean
theorem rejected_count (w : Nat) :
    Fintype.card { x : Fin (w+1) → Bool // satisfeita (positiveUnit w) x = false } = 2^w := …
```

### `TGLExt.AtalhosNaFita` · v412 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AtalhosNaFita.lean)

> A sound three-way scan of the original flat input: a positive witness, a
> contradictory quartet, or unknown. In the last case the formula is still needed.

**structure** `Codex.FastScan.State`

```lean
structure State where
  guards : Registers
  clausesOK : Bool
  hasPositive : Bool
```

**def** `Codex.FastScan.consume`

```lean
def consume (s : State) (a : Letter) : State :=
  match a with
  | .tick => ⟨next s.guards a,s.clausesOK,s.hasPositive⟩
  | .sign b => ⟨next s.guards a,s.clausesOK,s.hasPositive || b⟩
  | .delimiter => ⟨next s.guards a,s.clausesOK && s.hasPositive,false⟩
```

**def** `Codex.FastScan.start`

```lean
def start : State := ⟨init blank,true,false⟩
```

**def** `Codex.FastScan.finish`

```lean
def finish (s : State) : Option Bool :=
  if IALD.GuardasNaFita.finish s.guards.marks then some false
  else if s.clausesOK then some true else none
```

**def** `Codex.FastScan.guards_proj`

```lean
def guards_proj (w : List Letter) (s : State) :
    (w.foldl consume s).guards = w.foldl next s.guards := by
  induction w generalizing s with
  | nil => rfl
  | cons a w ih =>
    simp only [List.foldl_cons,ih]
    cases a <;> rfl
```

**def** `Codex.FastScan.pairStep`

```lean
def pairStep (s : Bool × Bool) : Letter → Bool × Bool
  | .tick => s
  | .sign b => (s.1,s.2 || b)
  | .delimiter => (s.1 && s.2,false)
```

**theorem** `Codex.FastScan.witness_proj` (proof elided · prova elidida)

```lean
theorem witness_proj (w : List Letter) (s : State) :
    ((w.foldl consume s).clausesOK,(w.foldl consume s).hasPositive) =
      w.foldl pairStep (s.clausesOK,s.hasPositive) := …
```

**theorem** `Codex.FastScan.ticks` (proof elided · prova elidida)

```lean
private theorem ticks (k : Nat) (s : Bool × Bool) :
    (List.replicate k Letter.tick).foldl pairStep s = s := …
```

**theorem** `Codex.FastScan.lits` (proof elided · prova elidida)

```lean
private theorem lits {n} (c : Clausula n) (a b : Bool) :
    (c.flatMap spell).foldl pairStep (a,b) =
      (a,b || satisfeita c (fun _ => true)) := …
```

**theorem** `Codex.FastScan.encoded` (proof elided · prova elidida)

```lean
private theorem encoded {n} (p : CNF n) (a : Bool) :
    (original p).foldl pairStep (a,false) = (a && passes p (fun _ => true),false) := …
```

**def** `Codex.FastScan.answer`

```lean
def answer (w : List Letter) := finish (w.foldl consume start)
```

**inductive** `Codex.FastScan.Machine`

```lean
inductive Machine where
  | walk (state : State) (input : List Letter)
  | halt (out : Option Bool)
```

**def** `Codex.FastScan.step`

```lean
def step : Machine → Machine
  | .walk s (a::as) => .walk (consume s a) as
  | .walk s [] => .halt (finish s)
  | .halt v => .halt v
```

**theorem** `Codex.FastScan.one_pass` (proof elided · prova elidida)

```lean
theorem one_pass (w : List Letter) (s : State) :
    step^[w.length+1] (.walk s w) = .halt (finish (w.foldl consume s)) := …
```

**theorem** `Codex.FastScan.fast_spec` (proof elided · prova elidida)

```lean
theorem fast_spec {n} (p : CNF n) :
    answer (original p) = if IALD.GuardasNaFita.detects p then some false else
      if passes p (fun _ => true) then some true else none := …
```

**theorem** `Codex.FastScan.fast_sound` (proof elided · prova elidida)

```lean
theorem fast_sound {n} (p : CNF n) (b : Bool) (h : answer (original p) = some b) :
    palavraDaFormula p = b := …
```

**theorem** `Codex.FastScan.guarded_family` (proof elided · prova elidida)

```lean
theorem guarded_family (m : Nat) :
    answer (original (IALD.BuscaEmCruzamentos.family m)) = some false := …
```

**theorem** `Codex.FastScan.disjoint_family` (proof elided · prova elidida)

```lean
theorem disjoint_family (m : Nat) :
    answer (original (Codex.CaudaDisjunta.disjointCNF m)) = some true := …
```

### `TGLExt.AtualizaONome` · v412 · 28 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AtualizaONome.lean)

> The two branch bits ask where at least one entire Name survives. Every
> positive branch/literal incidence has one common valuation as its witness.
> The existential angle encodes already computed bits; no real arithmetic is
> used by the executable literal search or by the disjunction.

**def** `Codex.BranchPresence.Agrees`

```lean
def Agrees (x : Fin n → Bool) (marks : List (Literal n)) : Prop :=
  ∀ l ∈ marks, x l.var = l.pos
```

**def** `Codex.BranchPresence.Compatible`

```lean
def Compatible (p : CNF n) (marks : List (Literal n)) : Prop :=
  ∃ x, passes p x = true ∧ Agrees x marks
```

**theorem** `Codex.BranchPresence.agrees_cons` (proof elided · prova elidida)

```lean
private theorem agrees_cons (x : Fin n → Bool) (l : Literal n) (ms : List (Literal n)) :
    Agrees x (l::ms) ↔ x l.var = l.pos ∧ Agrees x ms := …
```

**theorem** `Codex.BranchPresence.clause_hit` (proof elided · prova elidida)

```lean
private theorem clause_hit (c : Clausula n) (x : Fin n → Bool) :
    satisfeita c x = true ↔ ∃ l ∈ c, x l.var = l.pos := …
```

**theorem** `Codex.BranchPresence.new_clause` (proof elided · prova elidida)

```lean
private theorem new_clause (p : CNF n) (c : Clausula n) (x : Fin n → Bool) :
    passes (p++[c]) x = true ↔ passes p x = true ∧ satisfeita c x = true := …
```

**theorem** `Codex.BranchPresence.marked_clause_law` (proof elided · prova elidida)

> A new clause asks for one literal that coexists with all previous marks
> on the same assignment. This applies to new variables, repeated marks,
> opposite polarities, and the empty clause.

```lean
theorem marked_clause_law (p : CNF n) (c : Clausula n) (ms : List (Literal n)) :
    Compatible (p++[c]) ms ↔ ∃ l ∈ c, Compatible p (l::ms) := …
```

**def** `Codex.BranchPresence.fromMarks`

```lean
def fromMarks (ms : List (Literal n)) (i : Fin n) : Bool :=
  ms.any (fun l => l.var == i && l.pos)
```

**def** `Codex.BranchPresence.consistent`

```lean
def consistent (ms : List (Literal n)) : Bool :=
  ms.all (fun l => l.vale (fromMarks ms))
```

**theorem** `Codex.BranchPresence.complete_marks` (proof elided · prova elidida)

```lean
private theorem complete_marks {x : Fin n → Bool} {ms : List (Literal n)}
    (hx : Agrees x ms) : Agrees (fromMarks ms) ms := …
```

**theorem** `Codex.BranchPresence.consistent_correct` (proof elided · prova elidida)

```lean
theorem consistent_correct (ms : List (Literal n)) :
    consistent ms = true ↔ Compatible [] ms := …
```

**def** `Codex.BranchPresence.search`

> Select a satisfying literal for each clause. The leaf constructs one
> valuation from the demanded labels. This search may branch over literals;
> its correctness is independent of any cost claim.

```lean
def search : CNF n → List (Literal n) → Bool
  | [], ms => consistent ms
  | c::p, ms => c.any (fun l => search p (l::ms))
```

**theorem** `Codex.BranchPresence.search_correct` (proof elided · prova elidida)

```lean
theorem search_correct (p : CNF n) (ms : List (Literal n)) :
    search p ms = true ↔ Compatible p ms := …
```

**def** `Codex.BranchPresence.bitAfter`

```lean
def bitAfter (query : Bool → Literal n → Bool) (c : Clausula n) (b : Bool) : Bool :=
  c.any (query b)
```

**def** `Codex.BranchPresence.twoBits`

```lean
def twoBits (query : Bool → Literal n → Bool) (c : Clausula n) : Bool × Bool :=
  (bitAfter query c false, bitAfter query c true)
```

**theorem** `Codex.BranchPresence.query_pair_correct` (proof elided · prova elidida)

> This query accepts any correct representation of the prefix incidences.
> In particular the producer may be sparse, an index or the literal search.

```lean
theorem query_pair_correct (p : CNF n) (c : Clausula n) (i : Fin n)
    (query : Bool → Literal n → Bool)
    (hq : ∀ b l, query b l = true ↔ Compatible p [l,⟨i,b⟩]) (b : Bool) :
    bitAfter query c b = true ↔ Compatible (p++[c]) [⟨i,b⟩] := …
```

**def** `Codex.BranchPresence.searchQuery`

```lean
def searchQuery (p : CNF n) (i : Fin n) (b : Bool) (l : Literal n) : Bool :=
  search p [l,⟨i,b⟩]
```

**theorem** `Codex.BranchPresence.computed_bit` (proof elided · prova elidida)

```lean
theorem computed_bit (p : CNF n) (c : Clausula n) (i : Fin n) (b : Bool) :
    bitAfter (searchQuery p i) c b = true ↔ Compatible (p++[c]) [⟨i,b⟩] := …
```

**theorem** `Codex.BranchPresence.passes_zero` (proof elided · prova elidida)

```lean
private theorem passes_zero (p : CNF n) (x : Fin n → Bool) :
    passes p x = true ↔ custoCNF p x = 0 := …
```

**theorem** `Codex.BranchPresence.whole_weight` (proof elided · prova elidida)

```lean
private theorem whole_weight (p : CNF n) (x : Fin n → Bool) (k : Nat) (β : ℝ)
    (hk : 0 < k) (h₀ : 0 < β) (h₁ : β < 1) :
    (1-β)^(k*custoCNF p x) = 1 ↔ passes p x = true := …
```

**theorem** `Codex.BranchPresence.whole_name_after_clause` (proof elided · prova elidida)

```lean
theorem whole_name_after_clause (p : CNF n) (c : Clausula n) (i : Fin n) (b : Bool)
    (k : Nat) (β : ℝ) (hk : 0 < k) (h₀ : 0 < β) (h₁ : β < 1) :
    bitAfter (searchQuery p i) c b = true ↔
      ∃ x : Fin n → Bool, x i = b ∧ (1-β)^(k*custoCNF (p++[c]) x) = 1 := …
```

**theorem** `Codex.BranchPresence.decode_updated_pair` (proof elided · prova elidida)

```lean
theorem decode_updated_pair (p : CNF n) (c : Clausula n) (i : Fin n) :
    let pair := …
```

**theorem** `Codex.BranchPresence.diagonal_reads_prefix` (proof elided · prova elidida)

> Even two diagonal entries of a *correctly built* row suffice to decide the
> unmodified prefix. A physical cost for building the row must therefore be
> charged before the cheap disjunction can yield a uniform decision bound.

```lean
theorem diagonal_reads_prefix (p : CNF n) (i : Fin n) (query : Bool → Literal n → Bool)
    (spec : ∀ b l, query b l = true ↔ Compatible p [l,⟨i,b⟩]) :
    (query false ⟨i,false⟩ || query true ⟨i,true⟩) = palavraDaFormula p := …
```

**def** `Codex.BranchPresence.scanPairs`

> Short-circuiting is optional. Once both annotations are physically aligned
> with each literal, their two disjunctions can be accumulated together. No
> per-literal lookup, production or storage is charged by this equation.

```lean
def scanPairs : List (Bool × Bool) → Bool × Bool → Bool × Bool
  | [], acc => acc
  | q::qs, acc => scanPairs qs (acc.1 || q.1, acc.2 || q.2)
```

**theorem** `Codex.BranchPresence.scan_pairs_spec` (proof elided · prova elidida)

```lean
theorem scan_pairs_spec (qs : List (Bool × Bool)) (acc : Bool × Bool) :
    scanPairs qs acc = (acc.1 || qs.any Prod.fst, acc.2 || qs.any Prod.snd) := …
```

**theorem** `Codex.BranchPresence.aligned_scan` (proof elided · prova elidida)

```lean
theorem aligned_scan (query : Bool → Literal n → Bool) (c : Clausula n) :
    scanPairs (c.map fun l => (query false l,query true l)) (false,false) =
      twoBits query c := …
```

**inductive** `Codex.BranchPresence.ScanState`

> Two accumulator bits in finite control; one right move per annotation, then
> a stationary halt at the first blank on the annotated tape.

```lean
inductive ScanState where
  | reading (acc : Bool × Bool) (unread : List (Bool × Bool))
  | stopped (acc : Bool × Bool)
```

**def** `Codex.BranchPresence.tick`

```lean
def tick : ScanState → ScanState
  | .reading acc [] => .stopped acc
  | .reading acc (q::qs) => .reading (acc.1 || q.1, acc.2 || q.2) qs
  | .stopped acc => .stopped acc
```

**theorem** `Codex.BranchPresence.scan_transitions` (proof elided · prova elidida)

```lean
theorem scan_transitions (qs : List (Bool × Bool)) (acc : Bool × Bool) :
    tick^[qs.length+1] (.reading acc qs) = .stopped (scanPairs qs acc) := …
```

### `TGLExt.BlocosIndependentes` · v412 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BlocosIndependentes.lean)

> Component evaluation from a supplied partition, with an executable test for
> disjoint variable labels. The counter measures calls to the existing Horn
> candidate checker. It does not charge partitioning, parsing or tape movement.

**theorem** `Codex.IndependentBlocks.passes_congr` (proof elided · prova elidida)

```lean
private theorem passes_congr (p : CNF n) {x y : Fin n → Bool}
    (h : ∀ i ∈ varsDas p, x i = y i) : passes p x = passes p y := …
```

**theorem** `Codex.IndependentBlocks.word_append` (proof elided · prova elidida)

```lean
theorem word_append (p q : CNF n) (h : Disjoint (varsDas p) (varsDas q)) :
    palavraDaFormula (p ++ q) = (palavraDaFormula p && palavraDaFormula q) := …
```

**def** `Codex.IndependentBlocks.separated`

```lean
def separated : List (CNF n) → Bool
  | [] => true
  | p :: ps => decide (Disjoint (varsDas p) (varsDas ps.flatten)) && separated ps
```

**def** `Codex.IndependentBlocks.localRun`

```lean
def localRun (p : CNF n) := scan checkProgram (programs p)
```

**def** `Codex.IndependentBlocks.readBlocks`

> Run every supplied component, charging the visits actually made locally.

```lean
def readBlocks : List (CNF n) → Bool × Nat
  | [] => (true,0)
  | p :: ps =>
    let a := localRun p
    let b := readBlocks ps
    (a.1 && b.1, a.2+b.2)
```

**theorem** `Codex.IndependentBlocks.read_word` (proof elided · prova elidida)

```lean
theorem read_word (ps : List (CNF n)) (h : separated ps = true) :
    (readBlocks ps).1 = palavraDaFormula ps.flatten := …
```

**theorem** `Codex.IndependentBlocks.actual_visits` (proof elided · prova elidida)

```lean
theorem actual_visits (ps : List (CNF n)) :
    (readBlocks ps).2 = (ps.map fun p => (localRun p).2).sum := …
```

**theorem** `Codex.IndependentBlocks.scan_le` (proof elided · prova elidida)

```lean
private theorem scan_le {α : Type} (f : α → Bool) (xs : List α) :
    (scan f xs).2 ≤ xs.length := …
```

**theorem** `Codex.IndependentBlocks.additive_bound` (proof elided · prova elidida)

```lean
theorem additive_bound (ps : List (CNF n)) :
    (readBlocks ps).2 ≤ (ps.map fun p => (programs p).length).sum := …
```

**theorem** `Codex.IndependentBlocks.count_append` (proof elided · prova elidida)

```lean
private theorem count_append (p q : CNF n) :
    (programs (p++q)).length = (programs p).length * (programs q).length := …
```

**theorem** `Codex.IndependentBlocks.whole_candidates` (proof elided · prova elidida)

> Number of candidates available to whole-formula search. Its early stopping
> rule can inspect fewer candidates.

```lean
theorem whole_candidates (ps : List (CNF n)) :
    (programs ps.flatten).length = (ps.map fun p => (programs p).length).prod := …
```

**def** `Codex.IndependentBlocks.pairBlocks`

```lean
def pairBlocks (m : Nat) := (List.finRange m).map (fun i => [pairClause i])
```

**theorem** `Codex.IndependentBlocks.flatten_pairs` (proof elided · prova elidida)

```lean
private theorem flatten_pairs {m : Nat} (is : List (Fin m)) :
    (is.map (fun i => [pairClause i])).flatten = is.map pairClause := …
```

**theorem** `Codex.IndependentBlocks.pair_partition` (proof elided · prova elidida)

```lean
theorem pair_partition (m : Nat) : (pairBlocks m).flatten = disjointCNF m := …
```

**theorem** `Codex.IndependentBlocks.pair_support` (proof elided · prova elidida)

```lean
private theorem pair_support {m : Nat} (is : List (Fin m)) (v : Fin (m+m))
    (hv : v ∈ varsDas (is.map pairClause)) : pairIndex v ∈ is := …
```

**theorem** `Codex.IndependentBlocks.pair_partition_passes` (proof elided · prova elidida)

```lean
theorem pair_partition_passes (m : Nat) : separated (pairBlocks m) = true := …
```

**theorem** `Codex.IndependentBlocks.one_head` (proof elided · prova elidida)

```lean
private theorem one_head (i : Fin n) : checkProgram [⟨[],some i⟩] = true := …
```

**theorem** `Codex.IndependentBlocks.one_pair` (proof elided · prova elidida)

```lean
private theorem one_pair {m : Nat} (i : Fin m) : localRun [pairClause i] = (true,1) := …
```

**theorem** `Codex.IndependentBlocks.pair_visits` (proof elided · prova elidida)

```lean
theorem pair_visits (m : Nat) : readBlocks (pairBlocks m) = (true,m) := …
```

**theorem** `Codex.IndependentBlocks.pair_whole_candidates` (proof elided · prova elidida)

```lean
theorem pair_whole_candidates (m : Nat) : (programs (disjointCNF m)).length = 2^m := …
```

### `TGLExt.BoostEDissipador` · v412 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BoostEDissipador.lean)

> # O boost é a parte sem traço do gerador dissipativo; a forma de Minkowski é o determinante
>
> ## A pergunta que o arquivo responde
>
> Na cadeia da emergência do kernel, a forma de Minkowski (o sinal de menos) e os geradores de boost entram por
> definição, escritos à mão. A pergunta: não são os operadores de Lindblad? A resposta construída neste arquivo e as
> identificações com as matrizes de Pauli são deste arquivo. Este arquivo responde com termo, na face 2×2.
>
> O que é sabido da literatura e NÃO é novo [KNOWN; citado de memória, a conferir na fonte]: as matrizes hermitianas 2×2
> são o espaço de Minkowski, com o determinante por forma; `X ↦ A X Aᴴ` com `det A = 1` é uma transformação de Lorentz
> (o mapa dos espinores); as partes unitárias dão rotações e as partes hermitianas positivas dão boosts; na óptica de
> polarização, com o quadrivetor de Stokes, o atenuador é um boost e o defasador é uma rotação.
>
> O que é da casa: o lock mínimo `1 − P`, o seu fluxo sem salto `axiomFlow P s = P + e^{−s}(1 − P)` (kernel,
> `TheAxiomAndTheFalseWitness`), e a anatomia do `A_C` no Atlas (face `−(1 − P)`, núcleo `−½·𝟙`; referência declarada: o termo deste arquivo é só a decomposição algébrica do item 3).
>
> ## O que fica provado
>
> 1. ★ `a_forma_de_minkowski_e_o_determinante`: o determinante da matriz hermitiana de `(t, x, y, z)` é
>    `t² − x² − y² − z²`. O sinal de menos sai do determinante; não é posto.
> 2. `a_forma_e_preservada_por_determinante_um`: `det (A X Aᴴ) = det X` quando `det A = 1`.
> 3. ★ `a_anatomia_do_gerador_da_face`: `−(1 − P) = −½·𝟙 + ½·(2P − 1)`. O gerador dissipativo da face é o núcleo `−½·𝟙`
>    mais `½·(2P − 1)`. A decomposição vale para TODA matriz `P`. Com `P² = P`
>    (`o_gerador_de_boost_tem_quadrado_um`) `2P − 1` tem quadrado um, e com `tr P = 1`
>    (`o_gerador_de_boost_tem_traco_zero`) tem traço zero. A leitura como gerador de boost `½·σ` pede mais: `P` projetor
>    ORTOGONAL de posto um (hermitiano); há matriz de quadrado igual a si e traço 1 que não é hermitiana (primeira linha
>    `(1, 1)`, segunda nula). A parte sem traço é `(2P − 1)/2`.
> 4. ★ `os_boosts_fecham_com_o_sinal_de_lorentz`, `as_rotacoes_fecham_com_o_sinal_oposto`: com `K = ½·σ` (hermitiano: a
>    direção dissipativa) e `J = −i·K` (anti-hermitiano: a direção hamiltoniana), `[K_x, K_y] = −J_z` e
>    `[J_x, J_y] = J_z`. O sinal que separa Lorentz de Euclides é o `i² = −1` entre as duas direções.
>    (`a_rotacao_e_menos_i_vezes_o_boost` é por definição, sem estrela.)
> 5. ★ `o_fluxo_do_lock_e_dilatacao_vezes_boost`: `P + e^{−s}(1 − P) = e^{−s/2} · (cosh(s/2)·𝟙 + senh(s/2)·(2P − 1))`, para
>    toda matriz `P`. Para `P` idempotente (`P² = P`, logo `(2P − 1)² = 1`; item 3) a expressão entre parênteses é a exponencial de
>    `(s/2)·(2P − 1)`: o fluxo sem salto do lock é uma dilatação `e^{−s/2}` vezes a exponencial do gerador de boost.
> 6. `o_fluxo_do_lock_no_nome_do_eixo_z`, `o_fluxo_do_lock_preserva_a_forma_a_menos_da_dilatacao`: com o Nome no eixo `z`,
>    o fluxo é `diag(1, e^{−s})`, e `det (F X Fᴴ) = (e^ …

**abbrev** `TGLExt.BoostEDissipador.M2`

> Matrizes 2×2 complexas.

```lean
abbrev M2 := Matrix (Fin 2) (Fin 2) ℂ
```

**def** `TGLExt.BoostEDissipador.herm4`

> [DEF] A matriz hermitiana do quadrivetor `(t, x, y, z)`: `t·𝟙 + x·σx + y·σy + z·σz`, escrita por entradas.

```lean
def herm4 (t x y z : ℝ) : M2 :=
  !![((t : ℂ) + (z : ℂ)), (x : ℂ) - (y : ℂ) * Complex.I; (x : ℂ) + (y : ℂ) * Complex.I, ((t : ℂ) - (z : ℂ))]
```

**theorem** `TGLExt.BoostEDissipador.a_forma_de_minkowski_e_o_determinante` (proof elided · prova elidida)

> ★ **A FORMA DE MINKOWSKI É O DETERMINANTE.** `det (herm4 t x y z) = t² − x² − y² − z²`.

```lean
theorem a_forma_de_minkowski_e_o_determinante (t x y z : ℝ) :
    (herm4 t x y z).det = ((t ^ 2 - x ^ 2 - y ^ 2 - z ^ 2 : ℝ) : ℂ) := …
```

**theorem** `TGLExt.BoostEDissipador.a_forma_e_preservada_por_determinante_um` (proof elided · prova elidida)

> A forma é preservada por toda matriz de determinante um: `det (A X Aᴴ) = det X`.

```lean
theorem a_forma_e_preservada_por_determinante_um (A X : M2) (hA : A.det = 1) : (A * X * Aᴴ).det = X.det := …
```

**theorem** `TGLExt.BoostEDissipador.a_anatomia_do_gerador_da_face` (proof elided · prova elidida)

> ★ **A ANATOMIA DO GERADOR DA FACE.** `−(1 − P) = −½·𝟙 + ½·(2P − 1)`: o núcleo mais o gerador de boost. Vale para
> toda matriz `P`.

```lean
theorem a_anatomia_do_gerador_da_face (P : M2) :
    -(1 - P) = (-(1 / 2 : ℂ)) • (1 : M2) + (1 / 2 : ℂ) • ((2 : ℂ) • P - 1) := …
```

**theorem** `TGLExt.BoostEDissipador.o_gerador_de_boost_tem_quadrado_um` (proof elided · prova elidida)

> Com `P` idempotente, `2P − 1` tem quadrado um.

```lean
theorem o_gerador_de_boost_tem_quadrado_um (P : M2) (hP : P * P = P) :
    ((2 : ℂ) • P - 1) * ((2 : ℂ) • P - 1) = 1 := …
```

**theorem** `TGLExt.BoostEDissipador.o_gerador_de_boost_tem_traco_zero` (proof elided · prova elidida)

> Com `tr P = 1` (posto um em 2×2), `2P − 1` tem traço zero.

```lean
theorem o_gerador_de_boost_tem_traco_zero (P : M2) (hP : P.trace = 1) : ((2 : ℂ) • P - 1).trace = 0 := …
```

**def** `TGLExt.BoostEDissipador.Kx`

> [DEF] Os geradores hermitianos `K = ½·σ` (a direção dissipativa: boosts).

```lean
noncomputable def Kx : M2 := (1 / 2 : ℂ) • pauliXMatrix
```

**def** `TGLExt.BoostEDissipador.Ky`

> [DEF] `K_y = ½·σy`.

```lean
noncomputable def Ky : M2 := (1 / 2 : ℂ) • pauliYMatrix
```

**def** `TGLExt.BoostEDissipador.Kz`

> [DEF] `K_z = ½·σz`.

```lean
noncomputable def Kz : M2 := (1 / 2 : ℂ) • pauliZMatrix
```

**def** `TGLExt.BoostEDissipador.Jx`

> [DEF] Os geradores anti-hermitianos `J = −i·K` (a direção hamiltoniana: rotações).

```lean
noncomputable def Jx : M2 := (-Complex.I) • Kx
```

**def** `TGLExt.BoostEDissipador.Jy`

> [DEF] `J_y = −i·K_y`.

```lean
noncomputable def Jy : M2 := (-Complex.I) • Ky
```

**def** `TGLExt.BoostEDissipador.Jz`

> [DEF] `J_z = −i·K_z`.

```lean
noncomputable def Jz : M2 := (-Complex.I) • Kz
```

**theorem** `TGLExt.BoostEDissipador.a_rotacao_e_menos_i_vezes_o_boost` (proof elided · prova elidida)

> A rotação é `−i` vezes o boost (por definição).

```lean
theorem a_rotacao_e_menos_i_vezes_o_boost : Jx = (-Complex.I) • Kx ∧ Jy = (-Complex.I) • Ky ∧ Jz = (-Complex.I) • Kz := …
```

**theorem** `TGLExt.BoostEDissipador.os_boosts_fecham_com_o_sinal_de_lorentz` (proof elided · prova elidida)

> ★ **OS BOOSTS FECHAM COM O SINAL DE LORENTZ.** `[K_x, K_y] = −J_z`.

```lean
theorem os_boosts_fecham_com_o_sinal_de_lorentz : Kx * Ky - Ky * Kx = -Jz := …
```

**theorem** `TGLExt.BoostEDissipador.as_rotacoes_fecham_com_o_sinal_oposto` (proof elided · prova elidida)

> ★ **AS ROTAÇÕES FECHAM COM O SINAL OPOSTO.** `[J_x, J_y] = J_z`: o sinal trocado é o `i² = −1`.

```lean
theorem as_rotacoes_fecham_com_o_sinal_oposto : Jx * Jy - Jy * Jx = Jz := …
```

**theorem** `TGLExt.BoostEDissipador.o_fluxo_do_lock_e_dilatacao_vezes_boost` (proof elided · prova elidida)

> ★ **O FLUXO DO LOCK É DILATAÇÃO VEZES BOOST.** `P + e^{−s}(1 − P) = e^{−s/2} · (cosh(s/2)·𝟙 + senh(s/2)·(2P − 1))`.

```lean
theorem o_fluxo_do_lock_e_dilatacao_vezes_boost (P : M2) (s : ℝ) :
    axiomFlow P s
      = ((Real.exp (-(s / 2)) : ℝ) : ℂ) •
          (((Real.cosh (s / 2) : ℝ) : ℂ) • (1 : M2) + ((Real.sinh (s / 2) : ℝ) : ℂ) • ((2 : ℂ) • P - 1)) := …
```

**def** `TGLExt.BoostEDissipador.nomeZ`

> [DEF] O Nome no eixo `z`: a projeção `diag(1, 0)`.

```lean
def nomeZ : M2 := !![1, 0; 0, 0]
```

**theorem** `TGLExt.BoostEDissipador.o_fluxo_do_lock_no_nome_do_eixo_z` (proof elided · prova elidida)

> Com o Nome no eixo `z`, o fluxo do lock é `diag(1, e^{−s})`.

```lean
theorem o_fluxo_do_lock_no_nome_do_eixo_z (s : ℝ) :
    axiomFlow nomeZ s = !![1, 0; 0, ((Real.exp (-s) : ℝ) : ℂ)] := …
```

**theorem** `TGLExt.BoostEDissipador.o_fluxo_do_lock_preserva_a_forma_a_menos_da_dilatacao` (proof elided · prova elidida)

> O fluxo do lock preserva a forma de Minkowski a menos da dilatação: `det (F X Fᴴ) = (e^{−s})² · det X`.

```lean
theorem o_fluxo_do_lock_preserva_a_forma_a_menos_da_dilatacao (s : ℝ) (X : M2) :
    (axiomFlow nomeZ s * X * (axiomFlow nomeZ s)ᴴ).det = (((Real.exp (-s)) ^ 2 : ℝ) : ℂ) * X.det := …
```

### `TGLExt.BuscaEmCruzamentos` · v412 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BuscaEmCruzamentos.lean)

> Exact run of the existing Horn-program selector on distinct, crossing
> clauses in the unary input alphabet of CruzamentosUniversais.

**def** `IALD.BuscaEmCruzamentos.unitNeg`

```lean
def unitNeg {n} (i : Fin n) : Clausula n := [⟨i,false⟩]
```

**def** `IALD.BuscaEmCruzamentos.original`

```lean
def original (n : Nat) : CNF n := [] :: (List.finRange n).map unitNeg
```

**def** `IALD.BuscaEmCruzamentos.family`

```lean
def family (n : Nat) := translate (original n)
```

**theorem** `IALD.BuscaEmCruzamentos.crossing` (proof elided · prova elidida)

```lean
theorem crossing {n} {c} (hc : c ∈ family n) : crosses c := …
```

**theorem** `IALD.BuscaEmCruzamentos.guard_values` (proof elided · prova elidida)

```lean
theorem guard_values {n} (z : Env (width n)) :
    passes (guards n) z = true ↔ z (a n) = false ∧ z (b n) = false := …
```

**theorem** `IALD.BuscaEmCruzamentos.padded_count` (proof elided · prova elidida)

```lean
theorem padded_count {n} {c} (hc : c ∈ (original n).map pad) :
    (alternatives c).length = 2 := …
```

**theorem** `IALD.BuscaEmCruzamentos.guard_count` (proof elided · prova elidida)

```lean
theorem guard_count {n} {c} (hc : c ∈ guards n) : (alternatives c).length = 1 := …
```

**theorem** `IALD.BuscaEmCruzamentos.padded_injective` (proof elided · prova elidida)

```lean
private theorem padded_injective {n} :
    Function.Injective (fun i : Fin n => pad (unitNeg i)) := …
```

**theorem** `IALD.BuscaEmCruzamentos.distinct_clauses` (proof elided · prova elidida)

```lean
theorem distinct_clauses (n : Nat) : (family n).Nodup := …
```

**theorem** `IALD.BuscaEmCruzamentos.distinct_local_choices` (proof elided · prova elidida)

```lean
theorem distinct_local_choices {n} {c} (hc : c ∈ family n) : (alternatives c).Nodup := …
```

**theorem** `IALD.BuscaEmCruzamentos.cons_distinct` (proof elided · prova elidida)

```lean
private theorem cons_distinct {α : Type} (rs : List α) (qs : List (List α))
    (hr : rs.Nodup) (hq : qs.Nodup) :
    (rs.flatMap fun r => qs.map (r :: ·)).Nodup := …
```

**theorem** `IALD.BuscaEmCruzamentos.programs_distinct` (proof elided · prova elidida)

```lean
private theorem programs_distinct {k} (p : CNF k)
    (hf : ∀ c ∈ p, (alternatives c).Nodup) : (programs p).Nodup := …
```

**theorem** `IALD.BuscaEmCruzamentos.distinct_programs` (proof elided · prova elidida)

```lean
theorem distinct_programs (n : Nat) : (programs (family n)).Nodup := …
```

**theorem** `IALD.BuscaEmCruzamentos.count_over_guards` (proof elided · prova elidida)

```lean
private theorem count_over_guards {n} (cs : CNF (width n))
    (hc : ∀ c ∈ cs, (alternatives c).length = 2) :
    (programs (cs ++ guards n)).length = 2^cs.length := …
```

**theorem** `IALD.BuscaEmCruzamentos.exact_count` (proof elided · prova elidida)

```lean
theorem exact_count (n : Nat) : (programs (family n)).length = 2^(n+1) := …
```

**theorem** `IALD.BuscaEmCruzamentos.actual_visits` (proof elided · prova elidida)

```lean
theorem actual_visits (n : Nat) :
    Codex.CrossSelectors.scan checkProgram (programs (family n)) = (false,2^(n+1)) := …
```

**theorem** `IALD.BuscaEmCruzamentos.unit_occ` (proof elided · prova elidida)

```lean
private theorem unit_occ {n} (is : List (Fin n)) : occ (is.map unitNeg) = is.length := …
```

**theorem** `IALD.BuscaEmCruzamentos.unit_body` (proof elided · prova elidida)

```lean
private theorem unit_body {n} (is : List (Fin n)) :
    (body (is.map unitNeg)).length ≤ is.length*(n+1) := …
```

**theorem** `IALD.BuscaEmCruzamentos.tape_bound` (proof elided · prova elidida)

```lean
theorem tape_bound (n : Nat) : (input (family n)).length ≤ n^2+8*n+21 := …
```

### `TGLExt.CacheDeRamos` · v412 · 33 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CacheDeRamos.lean)

> Keys record signed literals on a single choice path. A layer contains
> only distinct keys reached by that prefix. The counter below charges one
> extension attempt per (reached key, occurrence in the next clause).

**abbrev** `Codex.BranchCache.Key`

```lean
abbrev Key (n : Nat) := Finset (Fin n × Bool)
```

**abbrev** `Codex.BranchCache.Layer`

```lean
abbrev Layer (n : Nat) := Finset (Key n)
```

**def** `Codex.BranchCache.fits`

```lean
def fits (s : Key n) (x : Fin n → Bool) : Prop := ∀ a ∈ s, x a.1 = a.2
```

**def** `Codex.BranchCache.models`

```lean
def models (rows : Layer n) (x : Fin n → Bool) : Prop := ∃ s ∈ rows, fits s x
```

**def** `Codex.BranchCache.initial`

```lean
def initial (n : Nat) : Layer n := {∅}
```

**def** `Codex.BranchCache.extend`

```lean
def extend (s : Key n) (l : Literal n) : Layer n :=
  if (l.var,!l.pos) ∈ s then ∅ else {insert (l.var,l.pos) s}
```

**def** `Codex.BranchCache.children`

```lean
def children (s : Key n) : Clausula n → Layer n
  | [] => ∅
  | l::rest => extend s l ∪ children s rest
```

**def** `Codex.BranchCache.advance`

```lean
def advance (rows : Layer n) (c : Clausula n) : Layer n :=
  rows.biUnion (fun s => children s c)
```

**def** `Codex.BranchCache.run`

```lean
def run : CNF n → Layer n → Layer n
  | [],rows => rows
  | c::p,rows => run p (advance rows c)
```

**theorem** `Codex.BranchCache.fits_insert` (proof elided · prova elidida)

```lean
private theorem fits_insert (s : Key n) (l : Literal n) (x : Fin n → Bool) :
    fits (insert (l.var,l.pos) s) x ↔ x l.var = l.pos ∧ fits s x := …
```

**theorem** `Codex.BranchCache.extend_models` (proof elided · prova elidida)

```lean
private theorem extend_models (s : Key n) (l : Literal n) (x : Fin n → Bool) :
    models (extend s l) x ↔ fits s x ∧ x l.var = l.pos := …
```

**theorem** `Codex.BranchCache.models_union` (proof elided · prova elidida)

```lean
private theorem models_union (a b : Layer n) (x : Fin n → Bool) :
    models (a ∪ b) x ↔ models a x ∨ models b x := …
```

**theorem** `Codex.BranchCache.children_models` (proof elided · prova elidida)

```lean
private theorem children_models (s : Key n) (c : Clausula n) (x : Fin n → Bool) :
    models (children s c) x ↔ fits s x ∧ satisfeita c x = true := …
```

**theorem** `Codex.BranchCache.advance_models` (proof elided · prova elidida)

```lean
theorem advance_models (rows : Layer n) (c : Clausula n) (x : Fin n → Bool) :
    models (advance rows c) x ↔ models rows x ∧ satisfeita c x = true := …
```

**theorem** `Codex.BranchCache.run_models` (proof elided · prova elidida)

```lean
theorem run_models (p : CNF n) (rows : Layer n) (x : Fin n → Bool) :
    models (run p rows) x ↔ models rows x ∧ passes p x = true := …
```

**theorem** `Codex.BranchCache.initial_models` (proof elided · prova elidida)

```lean
theorem initial_models (p : CNF n) (x : Fin n → Bool) :
    models (run p (initial n)) x ↔ passes p x = true := …
```

**def** `Codex.BranchCache.build`

```lean
def build (s : Key n) (i : Fin n) (b : Bool) (j : Fin n) : Bool :=
  if j = i then b else decide ((j,true) ∈ s)
```

**theorem** `Codex.BranchCache.reconstruct` (proof elided · prova elidida)

```lean
private theorem reconstruct {s : Key n} {x : Fin n → Bool} {i : Fin n} {b : Bool}
    (hs : fits s x) (pivot : x i = b) : fits s (build s i b) := …
```

**def** `Codex.BranchCache.keyFits`

```lean
def keyFits (s : Key n) (x : Fin n → Bool) : Bool :=
  decide ((s.filter (fun a => x a.1 ≠ a.2)) = ∅)
```

**theorem** `Codex.BranchCache.matches_spec` (proof elided · prova elidida)

```lean
private theorem matches_spec (s : Key n) (x : Fin n → Bool) :
    keyFits s x = true ↔ fits s x := …
```

**def** `Codex.BranchCache.branch`

```lean
def branch (rows : Layer n) (i : Fin n) (b : Bool) : Bool :=
  decide ((rows.filter (fun s => keyFits s (build s i b) = true)).Nonempty)
```

**def** `Codex.BranchCache.read`

> Both bits share the same prefix computation. Querying any branch only
> inspects its stored keys and tests their signed marks.

```lean
def read (p : CNF n) (i : Fin n) : Bool × Bool :=
  let rows := run p (initial n)
  (branch rows i false, branch rows i true)
```

**theorem** `Codex.BranchCache.branch_correct` (proof elided · prova elidida)

```lean
theorem branch_correct (p : CNF n) (i : Fin n) (b : Bool) :
    branch (run p (initial n)) i b = true ↔ ∃ x, x i = b ∧ passes p x = true := …
```

**theorem** `Codex.BranchCache.pair_correct` (proof elided · prova elidida)

```lean
theorem pair_correct (p : CNF n) (i : Fin n) (b : Bool) :
    (if b then (read p i).2 else (read p i).1) = true ↔
      ∃ x, x i = b ∧ passes p x = true := …
```

**def** `Codex.BranchCache.attempts`

```lean
def attempts : CNF n → Layer n → Nat
  | [],_ => 0
  | c::p,rows => rows.card*c.length + attempts p (advance rows c)
```

**theorem** `Codex.BranchCache.distinct_layers` (proof elided · prova elidida)

```lean
theorem distinct_layers (rows : Layer n) : rows.card ≤ 2^(n*2) := …
```

**theorem** `Codex.BranchCache.attempt_bound` (proof elided · prova elidida)

```lean
theorem attempt_bound (p : CNF n) (rows : Layer n) :
    attempts p rows ≤ 2^(n*2) * (p.map List.length).sum := …
```

**def** `Codex.BranchCache.firstLayer`

> Three canonical keys survive any further copy after the first two.

```lean
def firstLayer := advance (initial 4) choiceClause
```

**def** `Codex.BranchCache.stableLayer`

```lean
def stableLayer := advance firstLayer choiceClause
```

**theorem** `Codex.BranchCache.delayed_stabilizes` (proof elided · prova elidida)

```lean
theorem delayed_stabilizes :
    stableLayer.card = 3 ∧ advance stableLayer choiceClause = stableLayer := …
```

**theorem** `Codex.BranchCache.delayed_stable_attempts` (proof elided · prova elidida)

```lean
private theorem delayed_stable_attempts (k : Nat) :
    attempts (delayed k) stableLayer = 6*k+14 := …
```

**theorem** `Codex.BranchCache.delayed_exact_attempts` (proof elided · prova elidida)

```lean
theorem delayed_exact_attempts (k : Nat) :
    attempts (delayed (k+2)) (initial 4) = 6*k+20 := …
```

**theorem** `Codex.BranchCache.delayed_branches` (proof elided · prova elidida)

```lean
theorem delayed_branches (k : Nat) : read (delayed k) 0 = (true,true) := …
```

### `TGLExt.CadeiaNaFita` · v412 · 53 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CadeiaNaFita.lean)

> A finite-control transducer for paths of binary factors on the original
> unary CNF tape. Several clauses can constrain the same edge. The parity of
> the first address separates consecutive edge groups without adding markers.

**abbrev** `Codex.ChainTape.Row`

```lean
abbrev Row := Bool × Bool
```

**abbrev** `Codex.ChainTape.Table`

```lean
abbrev Table := Row × Row
```

**def** `Codex.ChainTape.select`

```lean
def select {α : Type} (p : α × α) (b : Bool) := if b then p.2 else p.1
```

**def** `Codex.ChainTape.getBit`

```lean
def getBit (r : Table) (u v : Bool) := select (select r u) v
```

**def** `Codex.ChainTape.tab`

```lean
def tab (f : Bool → Bool → Bool) : Table :=
  ((f false false, f false true), (f true false, f true true))
```

**theorem** `Codex.ChainTape.get_tab` (proof elided · prova elidida)

```lean
@[simp] theorem get_tab (f : Bool → Bool → Bool) (u v : Bool) :
    getBit (tab f) u v = f u v := …
```

**def** `Codex.ChainTape.idTable`

```lean
def idTable := tab (fun u v => u == v)
```

**def** `Codex.ChainTape.clauseTable`

```lean
def clauseTable (signs : Row) := tab (fun u v => (u == signs.1) || (v == signs.2))
```

**def** `Codex.ChainTape.both`

```lean
def both (r t : Table) := tab (fun u v => getBit r u v && getBit t u v)
```

**def** `Codex.ChainTape.join`

```lean
def join (r t : Table) := tab (fun u v =>
  (getBit r u false && getBit t false v) || (getBit r u true && getBit t true v))
```

**theorem** `Codex.ChainTape.join_exact` (proof elided · prova elidida)

```lean
theorem join_exact (r t : Table) (u v : Bool) :
    getBit (join r t) u v = true ↔ ∃ z : Bool, getBit r u z = true ∧ getBit t z v = true := …
```

**def** `Codex.ChainTape.parity`

```lean
def parity : Nat → Bool
  | 0 => false
  | j+1 => !(parity j)
```

**structure** `Codex.ChainTape.Acc`

```lean
structure Acc where
  saved : Table
  active : Option (Bool × Table)
```

**def** `Codex.ChainTape.committed`

```lean
def committed (s : Acc) := match s.active with
  | none => s.saved
  | some (_,r) => join s.saved r
```

**def** `Codex.ChainTape.collect`

```lean
def collect (s : Acc) (key : Bool) (e : Table) : Acc :=
  match s.active with
  | none => ⟨s.saved,some (key,e)⟩
  | some (old,r) =>
    if old == key then ⟨s.saved,some (key,both r e)⟩
    else ⟨join s.saved r,some (key,e)⟩
```

**def** `Codex.ChainTape.ready`

```lean
def ready (s : Acc) (key : Bool) : Prop :=
  ∀ d r, s.active = some (d,r) → d ≠ key
```

**theorem** `Codex.ChainTape.start_group` (proof elided · prova elidida)

```lean
private theorem start_group (s : Acc) (key : Bool) (e : Table) (h : ready s key) :
    collect s key e = ⟨committed s,some (key,e)⟩ := …
```

**structure** `Codex.ChainTape.Reg`

```lean
structure Reg where
  acc : Acc
  odd : Bool
  first : Option (Bool × Bool)
```

**def** `Codex.ChainTape.clean`

```lean
def clean (s : Acc) : Reg := ⟨s,false,none⟩
```

**def** `Codex.ChainTape.freshKey`

```lean
def freshKey : Acc := ⟨idTable,none⟩
```

**def** `Codex.ChainTape.restrictTo`

```lean
def restrictTo (r : Table) (b : Bool) := tab (fun u v => getBit r u v && (v == b))
```

**def** `Codex.ChainTape.see`

```lean
def see (s : Reg) : Letter → Reg
  | .tick => {s with odd := !s.odd}
  | .sign b => match s.first with
    | none => ⟨s.acc,false,some (s.odd,b)⟩
    | some (key,a) => clean (collect s.acc key (clauseTable (a,b)))
  | .delimiter => match s.first with
    | none => clean s.acc
    | some (_,b) => clean ⟨restrictTo (committed s.acc) b,none⟩
```

**def** `Codex.ChainTape.finalBits`

```lean
def finalBits (s : Reg) : Row := (fun r => (getBit r false false || getBit r false true,
    getBit r true false || getBit r true true)) (committed s.acc)
```

**def** `Codex.ChainTape.reader`

```lean
def reader (w : List Letter) := finalBits (w.foldl see (clean freshKey))
```

**theorem** `Codex.ChainTape.ticks` (proof elided · prova elidida)

```lean
private theorem ticks (k : Nat) (a : Acc) (first : Option Row) :
    (List.replicate k Letter.tick).foldl see ⟨a,false,first⟩ = ⟨a,parity k,first⟩ := …
```

**def** `Codex.ChainTape.edge`

```lean
def edge (l r : Fin n) (s : Row) : Clausula n := [⟨l,s.1⟩,⟨r,s.2⟩]
```

**def** `Codex.ChainTape.group`

```lean
def group (l r : Fin n) (sg : List Row) := sg.map (edge l r)
```

**def** `Codex.ChainTape.unit`

```lean
def unit (i : Fin n) (b : Bool) : CNF n := [[⟨i,b⟩]]
```

**theorem** `Codex.ChainTape.decode_edge` (proof elided · prova elidida)

```lean
private theorem decode_edge (a : Acc) (l r : Fin n) (s : Row) :
    (spellClause (edge l r s)).foldl see (clean a) =
      clean (collect a (parity l.val) (clauseTable s)) := …
```

**theorem** `Codex.ChainTape.decode_unit` (proof elided · prova elidida)

```lean
private theorem decode_unit (a : Acc) (i : Fin n) (b : Bool) :
    (original (unit i b)).foldl see (clean a) = clean ⟨restrictTo (committed a) b,none⟩ := …
```

**def** `Codex.ChainTape.merged`

```lean
def merged (r : Table) (sg : List Row) := sg.foldl (fun t s => both t (clauseTable s)) r
```

**theorem** `Codex.ChainTape.decode_rest` (proof elided · prova elidida)

```lean
private theorem decode_rest (l r : Fin n) (sg : List Row) (pref cur : Table) :
    (original (group l r sg)).foldl see (clean ⟨pref,some (parity l.val,cur)⟩) =
      clean ⟨pref,some (parity l.val,merged cur sg)⟩ := …
```

**theorem** `Codex.ChainTape.decode_group` (proof elided · prova elidida)

```lean
private theorem decode_group (a : Acc) (l r : Fin n) (e : Row) (es : List Row)
    (h : ready a (parity l.val)) :
    (original (group l r (e::es))).foldl see (clean a) =
      clean ⟨committed a,some (parity l.val,merged (clauseTable e) es)⟩ := …
```

**theorem** `Codex.ChainTape.merged_ok` (proof elided · prova elidida)

```lean
private theorem merged_ok (a : Table) (es : List Row) (u v : Bool) :
    getBit (merged a es) u v = true ↔ getBit a u v = true ∧
      ∀ e ∈ es, (u == e.1 || v == e.2) = true := …
```

**theorem** `Codex.ChainTape.group_ok` (proof elided · prova elidida)

```lean
private theorem group_ok (l r : Fin n) (e : Row) (es : List Row) (x : Fin n → Bool) :
    getBit (merged (clauseTable e) es) (x l) (x r) = true ↔
      passes (group l r (e::es)) x = true := …
```

**inductive** `Codex.ChainTape.Path`

> Each new endpoint is fresh. Previous clauses can contain all older
> endpoints. Alternating parity distinguishes adjacent edge groups.

```lean
inductive Path (pivot : Fin n) : CNF n → Fin n → Prop where
  | start : Path pivot [] pivot
  | extend {p : CNF n} {l : Fin n} (old : Path pivot p l) (r : Fin n)
      (par : parity l.val ≠ parity r.val) (newPivot : r ≠ pivot)
      (unused : ∀ c ∈ p, ∀ t ∈ c, t.var ≠ r) (e : Row) (es : List Row) :
      Path pivot (p ++ group l r (e::es)) r
```

**theorem** `Codex.ChainTape.keep_old` (proof elided · prova elidida)

```lean
private theorem keep_old (p : CNF n) (r : Fin n) (z : Bool) (x : Fin n → Bool)
    (unused : ∀ c ∈ p, ∀ t ∈ c, t.var ≠ r) (h : passes p x = true) :
    passes p (Function.update x r z) = true := …
```

**def** `Codex.ChainTape.visible`

```lean
def visible (p : CNF n) (pivot last : Fin n) (u v : Bool) : Prop :=
  ∃ x, x pivot=u ∧ x last=v ∧ passes p x = true
```

**theorem** `Codex.ChainTape.path_table` (proof elided · prova elidida)

```lean
theorem path_table {pivot last : Fin n} {p : CNF n} (h : Path pivot p last) :
    ∃ a : Acc, (original p).foldl see (clean freshKey) = clean a ∧ ready a (parity last.val) ∧
      ∀ u v, getBit (committed a) u v = true ↔ visible p pivot last u v := …
```

**inductive** `Codex.ChainTape.Machine`

```lean
inductive Machine where
  | walk (reg : Reg) (unread : List Letter)
  | halt (out : Row)
```

**def** `Codex.ChainTape.step`

```lean
def step : Machine → Machine
  | .walk r (t::w) => .walk (see r t) w
  | .walk r [] => .halt (finalBits r)
  | .halt out => .halt out
```

**def** `Codex.ChainTape.moved`

```lean
def moved : Machine → Nat
  | .walk _ (_::_) => 1
  | _ => 0
```

**def** `Codex.ChainTape.travel`

```lean
def travel : Nat → Machine → Nat
  | 0,_ => 0
  | k+1,s => moved s + travel k (step s)
```

**theorem** `Codex.ChainTape.one_head` (proof elided · prova elidida)

```lean
theorem one_head (w : List Letter) (s : Reg) :
    step^[w.length+1] (.walk s w) = .halt (finalBits (w.foldl see s)) ∧
    travel (w.length+1) (.walk s w) = w.length := …
```

**theorem** `Codex.ChainTape.end_bits` (proof elided · prova elidida)

```lean
private theorem end_bits (a : Acc) (u : Bool) :
    select (finalBits (clean a)) u = true ↔ ∃ v : Bool, getBit (committed a) u v = true := …
```

**theorem** `Codex.ChainTape.unconstrained` (proof elided · prova elidida)

```lean
theorem unconstrained {pivot last : Fin n} {p : CNF n} (h : Path pivot p last) (u : Bool) :
    select (reader (original p)) u = true ↔ ∃ x, x pivot = u ∧ passes p x = true := …
```

**theorem** `Codex.ChainTape.with_unit` (proof elided · prova elidida)

```lean
theorem with_unit {pivot last : Fin n} {p : CNF n} (h : Path pivot p last) (u b : Bool) :
    select (reader (original (p ++ unit last b))) u = true ↔
      ∃ x, x pivot = u ∧ passes (p ++ unit last b) x = true := …
```

**theorem** `Codex.ChainTape.raw_path` (proof elided · prova elidida)

```lean
theorem raw_path {pivot last : Fin n} {p : CNF n} (h : Path pivot p last) (b : Bool)
    (w : List Letter) (promise : w = original (p ++ unit last b)) :
    step^[w.length+1] (.walk (clean freshKey) w) = .halt (reader w) ∧
    travel (w.length+1) (.walk (clean freshKey) w) = w.length ∧
    ∀ u, select (reader w) u = true ↔ ∃ x, x pivot = u ∧ passes (p ++ unit last b) x = true := …
```

**def** `Codex.ChainTape.ladder`

> Ordinary chains of any length embed into the promise over their actual
> integer addresses. Each edge supplies a nonempty list of binary clauses.

```lean
def ladder {n : Nat} (signs : Nat → Row × List Row) : (m : Nat) → m < n → CNF n
  | 0,_ => []
  | k+1,h =>
    let h' : k < n := Nat.lt_of_succ_lt h
    ladder signs k h' ++ group ⟨k,h'⟩ ⟨k+1,h⟩ ((signs k).1 :: (signs k).2)
```

**theorem** `Codex.ChainTape.old_address` (proof elided · prova elidida)

```lean
private theorem old_address {n} (signs : Nat → Row × List Row) (m : Nat) (h : m < n) :
    ∀ c ∈ ladder signs m h, ∀ t ∈ c, t.var.val ≤ m := …
```

**theorem** `Codex.ChainTape.ladder_path` (proof elided · prova elidida)

```lean
theorem ladder_path {n : Nat} (signs : Nat → Row × List Row) (m : Nat) (h : m < n) :
    Path (⟨0,by omega⟩ : Fin n) (ladder signs m h) ⟨m,h⟩ := …
```

**def** `Codex.ChainTape.exampleEdge`

```lean
private def exampleEdge (i : Nat) : Row × List Row :=
  if i=0 then ((false,true),[(true,false)]) else ((true,true),[(false,false)])
```

**theorem** `Codex.ChainTape.crossed_example` (proof elided · prova elidida)

> Equality followed by disequality and a terminal positive literal forces the initial bit false.

```lean
theorem crossed_example :
    let p := …
```

