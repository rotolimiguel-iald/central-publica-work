<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 128 of 138 · parte 128 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_127.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_129.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.OCampoFalaPrimeiro` · v415 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OCampoFalaPrimeiro.lean)

> # O campo fala primeiro: as cláusulas unitárias, e o silêncio do retorno
>
> ## O que é
>
> Uma cláusula de uma literal só força o bit dessa literal em toda solução. O processo com o campo primeiro
> (`processoComCampoPrimeiro`) registra no espectro inicial as equações dessas cláusulas (`oCampoFala`) e corre a partir
> daí o laço com retorno (`OSinalDeRetorno.lacoComRetorno`).
>
> ## O que fica provado [REAL]
>
> 1. ★ `a_unitaria_e_leitura_forcada`: toda solução serve a equação de uma cláusula unitária da fórmula.
> 2. ★★ `o_campo_fala_e_gratuito`: toda solução serve o espectro das cláusulas unitárias.
> 3. ★★ `o_silencio_do_retorno_e_a_ausencia_da_luz`: se o ponto `w` serve o espectro e falha uma cláusula da fórmula, e
>    nenhuma literal dessa cláusula tem equação nova e consistente com o espectro, então nenhuma solução serve o espectro.
> 4. As medidas, por `decide`: a equação unitária de `phiFofa2` é servida pela solução dela; com o campo primeiro, o
>    processo responde com a solução em `phiFofa`, cala na fórmula «x₀» e «não x₀», e cala em `phiFofa2`, que tem solução.
>
> ## O que NÃO se afirma
>
> * Que o processo responda com eco quando a fórmula tem solução: `phiFofa2` mede o contrário. O silêncio do retorno diz
>   que nenhuma solução serve o espectro daquele momento, não que a fórmula não tenha solução.
> * O valor da morte com o eixo fora do span segue [OPEN]; a propagação iterada das cláusulas unitárias não é feita aqui.
> * Nada aqui diz que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial. Isso segue [OPEN].
> * Nada sobre a natureza. O gate não se move.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.OCampoFalaPrimeiro.unitariasDoCampo`

> [DEF] As cláusulas unitárias do campo: as de uma literal só.

```lean
def unitariasDoCampo {n : ℕ} (φ : CNF n) : List (Literal n) :=
  φ.filterMap (fun C => match C with | [l] => some l | _ => none)
```

**def** `TGLExt.OCampoFalaPrimeiro.oCampoFala`

> [DEF] O campo fala primeiro: o espectro das leituras forçadas.

```lean
def oCampoFala {n : ℕ} (φ : CNF n) : Espectro2 n :=
  (unitariasDoCampo φ).map (fun l => (mascaraDeLiteral l, valorDeLiteral l))
```

**theorem** `TGLExt.OCampoFalaPrimeiro.a_unitaria_e_leitura_forcada` (proof elided · prova elidida)

> ★ **A UNITÁRIA É LEITURA FORÇADA**: a cláusula de uma literal só força o bit — toda luz serve a
> equação dela. Registrar a unitária não é escolha: é o campo falando.

```lean
theorem a_unitaria_e_leitura_forcada {n : ℕ} (φ : CNF n) (l : Literal n)
    (hl : [l] ∈ φ) (y : Fin n → Bool) (hy : custoCNF φ y = 0) :
    serveEq y (mascaraDeLiteral l, valorDeLiteral l) := …
```

**theorem** `TGLExt.OCampoFalaPrimeiro.o_campo_fala_e_gratuito` (proof elided · prova elidida)

> ★★ **O CAMPO FALA DE GRAÇA**: o espectro das unitárias é servido por toda luz — as leituras forçadas
> não perdem luz nenhuma.

```lean
theorem o_campo_fala_e_gratuito {n : ℕ} (φ : CNF n) (y : Fin n → Bool)
    (hy : custoCNF φ y = 0) : serveEspectro2 y (oCampoFala φ) = true := …
```

**theorem** `TGLExt.OCampoFalaPrimeiro.o_silencio_do_retorno_e_a_ausencia_da_luz` (proof elided · prova elidida)

> ★★ Se o ponto serve o espectro e falha uma cláusula da fórmula, e nenhuma literal dessa cláusula retorna, então
> nenhuma solução serve o espectro. Não diz que a fórmula não tenha solução: uma morte anterior pode ter excluído do
> espectro todas as soluções.

```lean
theorem o_silencio_do_retorno_e_a_ausencia_da_luz {n : ℕ} (φ : CNF n) (S : Espectro2 n)
    (w : Fin n → Bool) (C : Clausula n) (hCφ : C ∈ φ)
    (hpoco : serveEspectro2 w S = true) (hfalha : satisfeita C w = false)
    (hsem : literalDeRetorno S C = none) :
    ¬ ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true := …
```

**def** `TGLExt.OCampoFalaPrimeiro.processoComCampoPrimeiro`

> [DEF] O processo com o campo falando primeiro: as leituras forçadas entram no espectro inicial; o
> laço com retorno corre a partir daí.

```lean
def processoComCampoPrimeiro {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :
    (Option (Fin n → Bool)) × Espectro2 n :=
  lacoComRetorno φ fuel (oCampoFala φ) (ressurreicaoConstrutiva (oCampoFala φ))
```

**theorem** `TGLExt.OCampoFalaPrimeiro.a_medida_o_campo_da_fofa2_e_servido_pela_luz` (proof elided · prova elidida)

> A medida: a leitura forçada da fofa2 (o campo diz x₂ = falso) é servida pela luz.

```lean
theorem a_medida_o_campo_da_fofa2_e_servido_pela_luz :
    serveEspectro2 luzFofa2 (oCampoFala phiFofa2) = true := …
```

**theorem** `TGLExt.OCampoFalaPrimeiro.a_medida_o_campo_primeiro_ecoa_na_fofa` (proof elided · prova elidida)

> A medida: com o campo falando primeiro, a fofa segue ecoando com a própria luz.

```lean
theorem a_medida_o_campo_primeiro_ecoa_na_fofa :
    (processoComCampoPrimeiro phiFofa 5 (fun _ => false)).1 = some (fun _ => true) := …
```

**theorem** `TGLExt.OCampoFalaPrimeiro.a_medida_o_campo_primeiro_cala_na_insatisfazível` (proof elided · prova elidida)

> A medida da honestidade: a insatisfazível cala mesmo com o campo falando primeiro.

```lean
theorem a_medida_o_campo_primeiro_cala_na_insatisfazível :
    (processoComCampoPrimeiro ([[⟨0, true⟩], [⟨0, false⟩]] : CNF 1) 3 (fun _ => false)).1 = none := …
```

**theorem** `TGLExt.OCampoFalaPrimeiro.a_medida_o_gate_final_e_o_valor_da_morte_transversal` (proof elided · prova elidida)

> ★★ A medida: mesmo com as cláusulas unitárias registradas primeiro, o processo cala em `phiFofa2`, que tem solução:
> a morte com o eixo fora do span e a paridade oposta exclui a solução.

```lean
theorem a_medida_o_gate_final_e_o_valor_da_morte_transversal :
    (processoComCampoPrimeiro phiFofa2 6 (fun _ => false)).1 = none := …
```

### `TGLExt.OCustoDoProcesso` · v415 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OCustoDoProcesso.lean)

> # O custo do processo: o fecho é finito e o processo registra no máximo 2n equações
>
> ## O que é
>
> A contagem das equações que o processo da tensão registra. O laço registra no máximo n equações (cada registro gasta um pivô
> novo); o fecho do campo também só registra literais livres, isto é, de eixo novo, e por isso também não passa de n. O custo da
> leitura da fórmula não passa do tamanho dela.
>
> ## O que fica provado [REAL]
>
> 1. `custoCNF_le_length`: o custo da leitura da fórmula não passa do número de cláusulas.
> 2. ★ `passoDePropagacao_nova`: a literal propagada é sempre pivô novo (nem proibida nem implicada pelo espectro).
> 3. ★ `o_fecho_conta`: o fecho do campo registra no máximo n leituras forçadas.
> 4. ★★ `o_processo_registra_no_maximo_2n`: o processo inteiro registra no máximo 2n equações, o fecho mais o laço, cada um
>    limitado pelo posto.
>
> ## O que NÃO se afirma
>
> * O custo de cada passo na fita da máquina padrão: segue [OPEN].
> * Que o processo responda com eco em toda fórmula que tem solução.
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.OCustoDoProcesso.custoCNF_le_length` (proof elided · prova elidida)

> O custo da leitura da fórmula não passa do tamanho dela.

```lean
theorem custoCNF_le_length {n : ℕ} (φ : CNF n) (x : Fin n → Bool) :
    custoCNF φ x ≤ φ.length := …
```

**theorem** `TGLExt.OCustoDoProcesso.passoDePropagacao_nova` (proof elided · prova elidida)

> ★ **A LITERAL PROPAGADA É PIVÔ NOVO**: o passo de propagação só devolve literais livres — nem
> proibidas nem implicadas — logo a sua equação cresce o posto de um.

```lean
theorem passoDePropagacao_nova {n : ℕ} (S : Espectro2 n) (C : Clausula n) (l : Literal n)
    (h : passoDePropagacao S C = some l) : retornoUtil S l = true := …
```

**theorem** `TGLExt.OCustoDoProcesso.o_fecho_conta` (proof elided · prova elidida)

> ★ **O FECHO DO CAMPO É FINITO**: a propagação registra no máximo n leituras forçadas — cada uma é um
> pivô novo.

```lean
theorem o_fecho_conta {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n),
      (fechoDoCampo φ fuel S).length + (oEscalonado S).length ≤ S.length + n := …
```

**theorem** `TGLExt.OCustoDoProcesso.o_processo_registra_no_maximo_2n` (proof elided · prova elidida)

> ★★ **O PROCESSO REGISTRA NO MÁXIMO 2n EQUAÇÕES**: o fecho do campo não passa de n, e o laço da tensão
> adiciona no máximo n — a máquina inteira é finita no número de variáveis, duas vezes.

```lean
theorem o_processo_registra_no_maximo_2n {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :
    ((processoDaTensao φ fuel x).2).length ≤ 2 * n := …
```

### `TGLExt.ODentroOuMorto` · v415 · 36 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ODentroOuMorto.lean)

> # Dentro ou morto: a completude do veredito da busca com o livro
>
> ## O que é
>
> A busca com o livro consultado (`processoComLivro`) recebe aqui o invariante que a faz decidir (`EstadoDaLuzComLivro`): a luz serve o
> espectro corrente ou um ponto da pilha; o ponto é servo fiel; a casa é habitada; os espectros são de equações de literais; a pilha é
> encadeada; o livro é consistente; e o livro é sadio: toda porta registrada ou tem o seu ramo como prefixo do corrente (dentro) ou a sua
> subárvore não tem solução (morto). A correção do silêncio não vem de um atestado do «não»: vem da manutenção do invariante de que a luz
> nunca se perdeu.
>
> ## O que fica provado [REAL]
>
> 1. ★ `serve_transfer`: servir é do conteúdo; espectros de literais do mesmo ponto têm os mesmos servidores.
> 2. `Config`, `passoMaquina`, `aCorrida`, `dentroDoPonto`, `mortoNoPonto`, `livroSadio`, `pilhaEncadeada`, `EstadoDaLuzComLivro` [DEF].
> 3. ★ `o_estado_inicial_tem_luz`: com a fórmula satisfazível, a configuração inicial satisfaz o invariante.
> 4. ★ `existe_divergencia`: servindo um prefixo e não o todo, há o ponto onde a luz diverge.
> 5. ★★ `a_luz_exige_limpa_nova`: com a luz servida no espectro, o livro sadio e os registros consistentes, o detector do silêncio com o
>    livro consultado não dispara: há sempre porta nova.
> 6. ★★★ `a_manutencao`: o invariante sobrevive a cada passo da máquina do livro, na morte e na subida.
> 7. ★ `o_terminal_impossivel`: com o invariante e a pilha vazia, o detector do silêncio terminal não pode estar disparado.
> 8. ★★★ `a_luz_nunca_cala_o_veredito_final`: com o invariante, se o laço responde com silêncio, ou o silêncio é o terminal com o
>    invariante (que o item 7 exclui), ou o combustível foi pago em portas e pontos, com a luz intacta.
> 9. ★★★ `o_veredito_decide_com_a_cota`: se a fórmula tem solução e o combustível é pelo menos `2·aCotaDoLivro n + 1`, a busca com o
>    livro, partindo do ponto com todas as variáveis falsas, responde com um ponto.
> 10. ★★ `o_veredito_e_honesto`: a busca só responde com ponto de custo zero.
> 11. ★★ `a_medida_o_veredito_decide`: por `decide`, a busca responde com ponto em cinco fórmulas com solução e cala na fórmula sem
>     solução de uma variável.
>
> Com 9 e 10: com combustível de pelo menos `2·aCotaDoLivro n + 1`, a busca responde com ponto se e só se a fórmula tem solução; dentro
> dessa cota, o silêncio significa que não há solução.
>
> ## O que NÃO se afirma
>
> * Que combustível polinomial no tamanho da fórmula baste: a cota é `2·aCotaDoLivro n + 1`, exponencial no número de variáveis
>   (3ⁿ·2n pares); a cota polinomial segue [OPEN].
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.ODentroOuMorto.vale_de_serveEq` (proof elided · prova elidida)

> Servir a equação da literal é a literal valer (a volta).

```lean
theorem vale_de_serveEq {n : ℕ} (l : Literal n) (y : Fin n → Bool)
    (h : serveEq y (mascaraDeLiteral l, valorDeLiteral l)) : l.vale y = true := …
```

**theorem** `TGLExt.ODentroOuMorto.serveEq_sse_vale` (proof elided · prova elidida)

> Servir a equação da literal é a literal valer (a forma bicondicional).

```lean
theorem serveEq_sse_vale {n : ℕ} (l : Literal n) (y : Fin n → Bool) :
    serveEq y (mascaraDeLiteral l, valorDeLiteral l) ↔ l.vale y = true := …
```

**def** `TGLExt.ODentroOuMorto.soLiterais`

> [DEF] O espectro da máquina é só de equações de literais.

```lean
def soLiterais {n : ℕ} (S : Espectro2 n) : Prop :=
  ∀ e ∈ S, ∃ l : Literal n, e = (mascaraDeLiteral l, valorDeLiteral l)
```

**theorem** `TGLExt.ODentroOuMorto.serveEspectro2_literais_sse` (proof elided · prova elidida)

> Servir um espectro de literais é toda literal dele valer.

```lean
theorem serveEspectro2_literais_sse {n : ℕ} (S : Espectro2 n) (hlit : soLiterais S)
    (y : Fin n → Bool) :
    serveEspectro2 y S = true ↔ ∀ l : Literal n,
      (mascaraDeLiteral l, valorDeLiteral l) ∈ S → l.vale y = true := …
```

**theorem** `TGLExt.ODentroOuMorto.conteudoDe_some` (proof elided · prova elidida)

> O conteúdo alguma: há equação cobrindo a variável com aquele valor.

```lean
theorem conteudoDe_some {n : ℕ} (S : Espectro2 n) (j : Fin n) (v : ZMod 2)
    (h : conteudoDe S j = some v) :
    ∃ e ∈ S, e.1 j = true ∧ e.2 = v := …
```

**theorem** `TGLExt.ODentroOuMorto.o_valor_e_unico_no_ponto` (proof elided · prova elidida)

> O servidor único do conteúdo: num espectro de literais consistente, duas equações na mesma variável
> têm o mesmo valor.

```lean
theorem o_valor_e_unico_no_ponto {n : ℕ} (S : Espectro2 n) (hlit : soLiterais S)
    (hcons : ∃ z : Fin n → Bool, serveEspectro2 z S = true) (j : Fin n)
    (e₁ e₂ : (Fin n → Bool) × ZMod 2) (he₁ : e₁ ∈ S) (he₂ : e₂ ∈ S)
    (hj₁ : e₁.1 j = true) (hj₂ : e₂.1 j = true) : e₁.2 = e₂.2 := …
```

**theorem** `TGLExt.ODentroOuMorto.serve_transfer` (proof elided · prova elidida)

> ★ **SERVIR É DO CONTEÚDO**: dois espectros de literais do mesmo ponto, um consistente, têm os mesmos
> servidores.

```lean
theorem serve_transfer {n : ℕ} (S₁ S₂ : Espectro2 n) (y : Fin n → Bool)
    (hlit₁ : soLiterais S₁) (hlit₂ : soLiterais S₂)
    (hcons₂ : ∃ z : Fin n → Bool, serveEspectro2 z S₂ = true)
    (hmp : mesmoPonto S₁ S₂ = true)
    (hserve : serveEspectro2 y S₁ = true) :
    serveEspectro2 y S₂ = true := …
```

**def** `TGLExt.ODentroOuMorto.dentroDoPonto`

> [DEF] **DENTRO DO PONTO**: o ramo da porta registrada é prefixo do espectro corrente.

```lean
def dentroDoPonto {n : ℕ} (S : Espectro2 n) (p : Espectro2 n × Literal n) : Prop :=
  (p.1 ++ [(mascaraDeLiteral p.2, valorDeLiteral p.2)]) <+: S
```

**def** `TGLExt.ODentroOuMorto.mortoNoPonto`

> [DEF] **MORTO NO PONTO**: a subárvore da porta registrada não tem luz.

```lean
def mortoNoPonto {n : ℕ} (φ : CNF n) (p : Espectro2 n × Literal n) : Prop :=
  ¬ ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧
    serveEspectro2 y (p.1 ++ [(mascaraDeLiteral p.2, valorDeLiteral p.2)]) = true
```

**def** `TGLExt.ODentroOuMorto.livroSadio`

> [DEF] **O LIVRO SADIO** (a forma forte): toda porta registrada ou está dentro do ramo corrente,
> ou dentro de um ramo pendente da pilha, ou morreu sem luz.

```lean
def livroSadio {n : ℕ} (φ : CNF n) (S : Espectro2 n) (pilha : List (Espectro2 n))
    (livro : List (Espectro2 n × Literal n)) : Prop :=
  ∀ p ∈ livro, dentroDoPonto S p ∨ (∃ e ∈ pilha, dentroDoPonto e p) ∨ mortoNoPonto φ p
```

**def** `TGLExt.ODentroOuMorto.pilhaEncadeada`

> A pilha encadeada: cada entrada é prefixo de todas as anteriores (a mais recente é a mais
> profunda). (A forma que a subida consome.)

```lean
def pilhaEncadeada {n : ℕ} : List (Espectro2 n) → Prop
  | [] => True
  | a :: l => (∀ e ∈ l, e <+: a) ∧ pilhaEncadeada l
```

**theorem** `TGLExt.ODentroOuMorto.mesmaLiteral_eq` (proof elided · prova elidida)

> A mesma literal é a mesma: campos iguais, estruturas iguais.

```lean
theorem mesmaLiteral_eq {n : ℕ} (a b : Literal n) (h : mesmaLiteral a b = true) : a = b := …
```

**theorem** `TGLExt.ODentroOuMorto.membro_de_dentro` (proof elided · prova elidida)

> O prefixo é membro: o ramo registrado está no espectro, a porta é lida nele. (Auxiliar do
> bootstrap.)

```lean
theorem membro_de_dentro {n : ℕ} (S : Espectro2 n) (p : Espectro2 n × Literal n)
    (h : dentroDoPonto S p) :
    (mascaraDeLiteral p.2, valorDeLiteral p.2) ∈ S := …
```

**theorem** `TGLExt.ODentroOuMorto.falsificada_toda_falha` (proof elided · prova elidida)

> A cláusula falsificada: toda literal dela falha no ponto. (Auxiliar do bootstrap.)

```lean
theorem falsificada_toda_falha {n : ℕ} (C : Clausula n) (w : Fin n → Bool)
    (h : satisfeita C w = false) (l : Literal n) (hl : l ∈ C) : l.vale w = false := …
```

**theorem** `TGLExt.ODentroOuMorto.mesmoPonto_comm` (proof elided · prova elidida)

> O mesmo ponto é simétrico.

```lean
theorem mesmoPonto_comm {n : ℕ} (S₁ S₂ : Espectro2 n) :
    mesmoPonto S₁ S₂ = mesmoPonto S₂ S₁ := …
```

**structure** `TGLExt.ODentroOuMorto.Config`

> [DEF] **A configuração da máquina do livro**: o espectro, o ponto, a pilha de pontos, o livro de
> portas.

```lean
structure Config (n : ℕ) where
  esp : Espectro2 n
  ponto : Fin n → Bool
  pilha : List (Espectro2 n)
  livro : List (Espectro2 n × Literal n)
```

**def** `TGLExt.ODentroOuMorto.passoMaquina`

> [DEF] **O passo da máquina**: a transição — o eco (estaciona), o silêncio terminal (estaciona), a
> subida ao ponto mais recente, ou a morte com o registro no livro. `none` é a máquina estacionada.

```lean
def passoMaquina {n : ℕ} (φ : CNF n) (c : Config n) : Option (Config n) :=
  let w := (descerGenerico passoFiel φ c.esp φ.length ([], c.ponto)).2
  if custoCNF φ w = 0 then none
  else
    match primeiraSemPar φ w with
    | none => none
    | some C =>
      match limpasNoveisDe φ c.livro c.esp C with
      | [] =>
        match c.pilha with
        | [] => none
        | S₁ :: pilha₁ => some ⟨S₁, ressurreicaoConstrutiva S₁, pilha₁, c.livro⟩
      | novas =>
        match oMelhorDe φ c.esp novas with
        | some l => some ⟨c.esp ++ [(mascaraDeLiteral l, valorDeLiteral l)],
            ressurreicaoConstrutiva (c.esp ++ [(mascaraDeLiteral l, valorDeLiteral l)]),
            c.esp :: c.pilha, (c.esp, l) :: c.livro⟩
        | none => none
```

**def** `TGLExt.ODentroOuMorto.aCorrida`

> [DEF] **A corrida**: a iteração do passo — `none` depois de estacionar.

```lean
def aCorrida {n : ℕ} (φ : CNF n) (c₀ : Config n) : ℕ → Option (Config n)
  | 0 => some c₀
  | k + 1 => (aCorrida φ c₀ k).bind (passoMaquina φ)
```

**structure** `TGLExt.ODentroOuMorto.EstadoDaLuzComLivro`

> [DEF] **O ESTADO DA LUZ COM O LIVRO** — o invariante completo da busca com o livro: a luz no espectro ou na
> pilha; o ponto servo fiel; a casa habitada; os espectros de literais; a pilha encadeada; o livro
> consistente; e o livro sadio (dentro do corrente, dentro de um pendente, ou morto).

```lean
structure EstadoDaLuzComLivro {n : ℕ} (φ : CNF n) (c : Config n) : Prop where
  luz : (∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y c.esp = true) ∨
    (∃ S₁ : Espectro2 n, S₁ ∈ c.pilha ∧ ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧
      serveEspectro2 y S₁ = true)
  pocoServe : serveEspectro2 c.ponto c.esp = true
  habitada : ∃ z : Fin n → Bool, serveEspectro2 z c.esp = true
  literais : soLiterais c.esp ∧ (∀ S₁ : Espectro2 n, S₁ ∈ c.pilha → soLiterais S₁)
  pilhaHabitada : ∀ S₁ : Espectro2 n, S₁ ∈ c.pilha → ∃ z : Fin n → Bool, serveEspectro2 z S₁ = true
  encadeada : (∀ e : Espectro2 n, e ∈ c.pilha → e <+: c.esp) ∧
    pilhaEncadeada c.pilha
  livroConsistente : ∀ p : Espectro2 n × Literal n, p ∈ c.livro →
    soLiterais p.1 ∧ ∃ z : Fin n → Bool, serveEspectro2 z p.1 = true
  sadio : livroSadio φ c.esp c.pilha c.livro
  protegida : ∀ D : Espectro2 n, (∃ l : Literal n, (D, l) ∈ c.livro) →
    (∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y D = true) →
    D ∈ c.pilha ∨ D = c.esp
  aForma : (fechoDoCampo φ (n + 2) [] <+: c.esp) ∧
    (∀ e : Espectro2 n, e ∈ c.pilha → fechoDoCampo φ (n + 2) [] <+: e) ∧
    (∀ (D : Espectro2 n) (l : Literal n),
      (D ++ [(mascaraDeLiteral l, valorDeLiteral l)]) <+: c.esp →
      (fechoDoCampo φ (n + 2) []).length < (D ++ [(mascaraDeLiteral l, valorDeLiteral l)]).length →
      (D, l) ∈ c.livro)
```

**theorem** `TGLExt.ODentroOuMorto.prefixo_length` (proof elided · prova elidida)

> O prefixo tem comprimento limitado. (Auxiliar geral.)

```lean
theorem prefixo_length {n : ℕ} (a b : Espectro2 n) (h : a <+: b) : a.length ≤ b.length := …
```

**theorem** `TGLExt.ODentroOuMorto.prefixo_trans` (proof elided · prova elidida)

> O prefixo de prefixo é prefixo. (Auxiliar geral.)

```lean
theorem prefixo_trans {n : ℕ} (a b c : Espectro2 n) (h₁ : a <+: b) (h₂ : b <+: c) : a <+: c := …
```

**theorem** `TGLExt.ODentroOuMorto.serve_prefixo` (proof elided · prova elidida)

> Servir o todo é servir o prefixo. (Auxiliar geral.)

```lean
theorem serve_prefixo {n : ℕ} (S₁ S₂ : Espectro2 n) (y : Fin n → Bool)
    (h : S₁ <+: S₂) (hs : serveEspectro2 y S₂ = true) : serveEspectro2 y S₁ = true := …
```

**theorem** `TGLExt.ODentroOuMorto.prefixo_take` (proof elided · prova elidida)

> Todo espectro é o take do seu prefixo maior. (Auxiliar da comparabilidade.)

```lean
theorem prefixo_take {n : ℕ} (a b : Espectro2 n) (h : a <+: b) : b.take a.length = a := …
```

**theorem** `TGLExt.ODentroOuMorto.prefixo_comparavel` (proof elided · prova elidida)

> Prefixos do mesmo espectro são comparáveis por comprimento. (Auxiliar da região.)

```lean
theorem prefixo_comparavel {n : ℕ} (a b c : Espectro2 n) (ha : a <+: c) (hb : b <+: c)
    (hle : a.length ≤ b.length) : a <+: b := …
```

**theorem** `TGLExt.ODentroOuMorto.existe_divergencia` (proof elided · prova elidida)

> ★ **A DIVERGÊNCIA EXISTE**: servindo um prefixo mas não o todo, há o ponto onde a luz diverge —
> o último prefixo servido e a primeira porta que ela recusa. (Auxiliar da região.)

```lean
theorem existe_divergencia {n : ℕ} (y : Fin n → Bool) :
    ∀ (P₀ suf : Espectro2 n), serveEspectro2 y P₀ = true →
      ¬ serveEspectro2 y (P₀ ++ suf) = true → soLiterais (P₀ ++ suf) →
      ∃ (D : Espectro2 n) (l : Literal n) (rest : Espectro2 n),
        P₀ ++ suf = D ++ (mascaraDeLiteral l, valorDeLiteral l) :: rest ∧
        P₀ <+: D ∧
        serveEspectro2 y D = true ∧
        ¬ serveEspectro2 y (D ++ [(mascaraDeLiteral l, valorDeLiteral l)]) = true := …
```

**theorem** `TGLExt.ODentroOuMorto.fecho_so_literais` (proof elided · prova elidida)

> O fecho só acrescenta equações de literais. (Auxiliar do estado inicial.)

```lean
theorem fecho_so_literais {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n), soLiterais S → soLiterais (fechoDoCampo φ fuel S) := …
```

**theorem** `TGLExt.ODentroOuMorto.o_estado_inicial_tem_luz` (proof elided · prova elidida)

> ★ **O ESTADO INICIAL TEM LUZ**: com luz na fórmula, a configuração inicial satisfaz o invariante
> completo.

```lean
theorem o_estado_inicial_tem_luz {n : ℕ} (φ : CNF n)
    (hSAT : SAT φ) :
    EstadoDaLuzComLivro φ ⟨fechoDoCampo φ (n + 2) [],
      ressurreicaoConstrutiva (fechoDoCampo φ (n + 2) []), [], []⟩ := …
```

**theorem** `TGLExt.ODentroOuMorto.a_luz_exige_limpa_nova` (proof elided · prova elidida)

> ★★ **A LUZ EXIGE LIMPA NOVA** — o bootstrap: com a luz servida no espectro, o livro sadio e os
> registros de literais consistentes, o detector com o livro consultado NÃO dispara — há sempre porta
> nova. O dentro morre no poço; o morto morre na transferência. Uma subárvore com luz nunca é abandonada
> sem eco.

```lean
theorem a_luz_exige_limpa_nova {n : ℕ} (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool)
    (C : Clausula n) (hCφ : C ∈ φ)
    (hpoco : serveEspectro2 w S = true) (hfalha : satisfeita C w = false)
    (hlit : soLiterais S)
    (hluz : ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true)
    (livro : List (Espectro2 n × Literal n))
    (pilha : List (Espectro2 n))
    (hsadio : livroSadio φ S pilha livro)
    (henc : ∀ e ∈ pilha, e <+: S)
    (hlitLivro : ∀ p : Espectro2 n × Literal n, p ∈ livro →
      soLiterais p.1 ∧ ∃ z : Fin n → Bool, serveEspectro2 z p.1 = true) :
    limpasNoveisDe φ livro S C ≠ [] := …
```

**theorem** `TGLExt.ODentroOuMorto.eqLiteral_inj` (proof elided · prova elidida)

> A equação determina a literal: máscaras e valores iguais, literais iguais. (Auxiliar da
> aForma.)

```lean
theorem eqLiteral_inj {n : ℕ} (l₁ l₂ : Literal n)
    (h : (mascaraDeLiteral l₁, valorDeLiteral l₁) = (mascaraDeLiteral l₂, valorDeLiteral l₂)) :
    l₁ = l₂ := …
```

**theorem** `TGLExt.ODentroOuMorto.prefixo_de_mesmo_comprimento` (proof elided · prova elidida)

> Prefixo com o comprimento do todo é o todo. (Auxiliar da aForma.)

```lean
theorem prefixo_de_mesmo_comprimento {n : ℕ} (a b : Espectro2 n) (h : a <+: b)
    (hlen : a.length = b.length) : a = b := …
```

**theorem** `TGLExt.ODentroOuMorto.a_manutencao` (proof elided · prova elidida)

> ★★★ **A MANUTENÇÃO DO PASSO**: o invariante da luz sobrevive a cada passo da máquina do livro —
> na morte e na subida. Na subida, o livro sadio se mantém pelo argumento da região: o ramo com luz tem
> a sua divergência protegida na pilha (a protegida), e o detector não dispara onde há luz (o bootstrap).

```lean
theorem a_manutencao {n : ℕ} (φ : CNF n) (c : Config n) (hI : EstadoDaLuzComLivro φ c) :
    ∀ c', passoMaquina φ c = some c' → EstadoDaLuzComLivro φ c' := …
```

**theorem** `TGLExt.ODentroOuMorto.o_terminal_impossivel` (proof elided · prova elidida)

> ★ **O TERMINAL É IMPOSSÍVEL COM A LUZ**: com o invariante e a pilha vazia, o detector não pode
> estar disparado — a luz no espectro exige porta nova (o bootstrap).

```lean
theorem o_terminal_impossivel {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool)
    (livro : List (Espectro2 n × Literal n))
    (hI : EstadoDaLuzComLivro φ ⟨S, x, [], livro⟩)
    (hterm : oSilencioTerminal φ S x livro) : False := …
```

**theorem** `TGLExt.ODentroOuMorto.a_luz_nunca_cala_o_veredito_final` (proof elided · prova elidida)

> ★★★ **A LUZ NUNCA CALA: A FORMA FINAL** — com o invariante, o silêncio da máquina do livro ou é o
> veredito terminal COM o invariante (que o bootstrap mata), ou desce ao fundo do combustível COM a luz
> intacta E a contabilidade (cada passo pago em porta ou ponto). (A completude do veredito + a energia,
> numa só cadeia.)

```lean
theorem a_luz_nunca_cala_o_veredito_final {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool) (pilha : List (Espectro2 n))
      (livro : List (Espectro2 n × Literal n)) (S' : Espectro2 n)
      (livro' : List (Espectro2 n × Literal n)),
      EstadoDaLuzComLivro φ ⟨S, x, pilha, livro⟩ →
      lacoComLivro φ fuel S x pilha livro = (none, S', livro') →
      (∃ (S₀ : Espectro2 n) (x₀ : Fin n → Bool) (livro₀ : List (Espectro2 n × Literal n)),
        EstadoDaLuzComLivro φ ⟨S₀, x₀, [], livro₀⟩ ∧ oSilencioTerminal φ S₀ x₀ livro₀) ∨
      (∃ (S₀ : Espectro2 n) (x₀ : Fin n → Bool) (pilha₀ : List (Espectro2 n))
        (livro₀ : List (Espectro2 n × Literal n)),
        EstadoDaLuzComLivro φ ⟨S₀, x₀, pilha₀, livro₀⟩ ∧
          lacoComLivro φ 0 S₀ x₀ pilha₀ livro₀ = (none, S', livro') ∧
          2 * livro₀.length + pilha.length ≥ fuel + 2 * livro.length) := …
```

**theorem** `TGLExt.ODentroOuMorto.o_veredito_decide_com_a_cota` (proof elided · prova elidida)

> ★★★ **O VEREDITO DECIDE COM A COTA**: satisfazível, a máquina do livro com o combustível da luz
> ECOA — o silêncio é impossível dentro da cota: o terminal é morto pelo bootstrap (o invariante), e o
> fundo é morto pela contabilidade contra a cota do livro. A máquina do livro decide o lado do sim.

```lean
theorem o_veredito_decide_com_a_cota {n : ℕ} (φ : CNF n)
    (hSAT : SAT φ) (fuel : ℕ) (hcomb : 2 * aCotaDoLivro n + 1 ≤ fuel) :
    (processoComLivro φ fuel (fun _ => false)).1.isSome = true := …
```

**theorem** `TGLExt.ODentroOuMorto.o_veredito_e_honesto` (proof elided · prova elidida)

> ★★ **O VEREDITO É HONESTO**: a máquina do livro nunca inventa luz — o eco só sai do custo zero.

```lean
theorem o_veredito_e_honesto {n : ℕ} (φ : CNF n) (fuel : ℕ) (x w : Fin n → Bool)
    (h : (processoComLivro φ fuel x).1 = some w) : custoCNF φ w = 0 := …
```

**theorem** `TGLExt.ODentroOuMorto.a_medida_o_veredito_decide` (proof elided · prova elidida)

> ★★ **A MEDIDA FINAL**: os muros, a família e a honestidade — a máquina do livro decide
> o conjunto medido.

```lean
theorem a_medida_o_veredito_decide :
    (processoComLivro phiTrap 12 (fun _ => false)).1.isSome = true
    ∧ (processoComLivro phiCE 12 (fun _ => false)).1.isSome = true
    ∧ (processoComLivro phiFofa2 12 (fun _ => false)).1.isSome = true
    ∧ (processoComLivro phiTrap2 20 (fun _ => false)).1.isSome = true
    ∧ (processoComLivro phiCadeia 12 (fun _ => false)).1.isSome = true
    ∧ (processoComLivro ([[⟨0, true⟩], [⟨0, false⟩]] : CNF 1) 12 (fun _ => false)).1 = none := …
```

### `TGLExt.OFechoDoArco` · v415 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OFechoDoArco.lean)

> # O laço final sob a hipótese da morte útil
>
> ## O que é
>
> A morte útil (`AMorteUtil.morteUtil`) pede que o lado guardado guarde alguma solução que serve o espectro. Esta pedra
> toma como hipótese nomeada `hgates` que, em todo espectro e em todo ponto que não satisfaz e cujo eixo de morte está fora
> do span, a morte com a paridade oposta à do ponto seja útil, e tira dela duas propriedades do laço final (`ACompletude`).
>
> ## O que fica provado [REAL]
>
> 1. ★ `o_laco_preserva_a_luz_util`: sob `hgates`, se alguma solução serve o espectro inicial, alguma solução serve o
>    espectro final do laço.
> 2. ★ `o_fecho_do_arco`: sob `hgates` e havendo solução que serve o espectro inicial, quando o laço responde com um ponto,
>    esse ponto tem custo zero; e alguma solução serve o espectro final.
>
> ## O que NÃO se afirma
>
> * Que o laço responda com eco quando há solução: o enunciado não o diz.
> * A hipótese `hgates` desta pedra é falsa para toda fórmula que tenha um ponto de custo não nulo cujo eixo de morte não é
>   o eixo apagado (`AMedidaDaHipoteseDoLaco.a_hipotese_util_do_laco_e_insatisfazivel`); para essas fórmulas os dois
>   teoremas valem no vazio.
> * Nada aqui diz que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial. Isso segue [OPEN].
> * Nada sobre a natureza. O gate não se move.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.OFechoDoArco.o_laco_preserva_a_luz_util` (proof elided · prova elidida)

> Sob a hipótese `hgates`, se alguma solução serve o espectro inicial, alguma solução serve todo espectro que o
> laço alcança.

```lean
theorem o_laco_preserva_a_luz_util {n : ℕ} (φ : CNF n)
    (hgates : ∀ (S : Espectro2 n) (w : Fin n → Bool),
      custoCNF φ w ≠ 0 → ¬ (eixoNoSpanB (S.map Prod.fst) (eixoDaMorteDe φ w) = true) →
      morteUtil φ S (eixoDaMorteDe φ w) (paridade2 w (eixoDaMorteDe φ w) + 1)) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool),
      (∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) →
      ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧
        serveEspectro2 y (lacoFinal φ fuel S x).2 = true := …
```

**theorem** `TGLExt.OFechoDoArco.o_fecho_do_arco` (proof elided · prova elidida)

> Sob a hipótese `hgates` e havendo solução que serve o espectro inicial: quando o laço final responde com um ponto,
> esse ponto tem custo zero; e alguma solução serve o espectro final. Não diz que o laço responda.

```lean
theorem o_fecho_do_arco {n : ℕ} (φ : CNF n)
    (hgates : ∀ (S : Espectro2 n) (w : Fin n → Bool),
      custoCNF φ w ≠ 0 → ¬ (eixoNoSpanB (S.map Prod.fst) (eixoDaMorteDe φ w) = true) →
      morteUtil φ S (eixoDaMorteDe φ w) (paridade2 w (eixoDaMorteDe φ w) + 1))
    (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool)
    (hluz : ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) :
    (∀ w : Fin n → Bool, ∀ S' : Espectro2 n, lacoFinal φ fuel S x = (some w, S') → custoCNF φ w = 0)
      ∧ (∃ y : Fin n → Bool, custoCNF φ y = 0 ∧
          serveEspectro2 y (lacoFinal φ fuel S x).2 = true) := …
```

### `TGLExt.OFechoDoCampo` · v415 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OFechoDoCampo.lean)

> # O fecho do campo: a propagação das literais forçadas
>
> ## O que é
>
> Contra um espectro, uma literal pode estar proibida (a equação dela é inconsistente com o espectro), implicada (já se lê
> dele) ou livre. Quando uma cláusula da fórmula tem todas as literais proibidas menos uma, e nenhuma implicada, a que resta
> está forçada. O fecho do campo (`fechoDoCampo`) acrescenta essas equações ao espectro, uma a uma, até não haver mais; é a
> propagação de cláusulas unitárias dos resolvedores conhecidos (Davis–Putnam–Logemann–Loveland, 1962) [KNOWN], escrita
> sobre o espectro de paridades. O processo com o fecho (`processoComFecho`) faz o fecho primeiro e depois corre o laço com
> retorno (`OSinalDeRetorno.lacoComRetorno`).
>
> ## O que fica provado [REAL]
>
> 1. `reducaoLiteral`, `literalProibida`, `literalImplicada`, `passoDePropagacao`, `passoDePropagacaoEm` [DEF].
> 2. ★ `proibida_falha_em_quem_serve`: uma literal proibida falha em todo ponto que serve o espectro.
> 3. ★ `passoDePropagacao_forcado`: a literal forçada de uma cláusula da fórmula é satisfeita por toda solução que serve o
>    espectro.
> 4. ★★ `o_fecho_e_gratuito`: toda solução que serve o espectro serve também o fecho do campo.
> 5. As medidas, por `decide`: na cadeia `phiCadeia`, cuja única solução é o próprio ponto de partida (todas as variáveis
>    falsas), o processo responde com ele; em `phiFofa` responde com a solução; na fórmula «x₀» e «não x₀» cala; em
>    `phiFofa2`, que tem solução, cala.
>
> ## O que NÃO se afirma
>
> * Que o processo responda com eco quando a fórmula tem solução: `phiFofa2` mede o contrário.
> * O valor da morte com o eixo fora do span segue [OPEN].
> * Nada aqui diz que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial. Isso segue [OPEN].
> * Nada sobre a natureza. O gate não se move.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.OFechoDoCampo.reducaoLiteral`

> [DEF] A redução da equação de uma literal contra o escalonado do espectro.

```lean
def reducaoLiteral {n : ℕ} (S : Espectro2 n) (l : Literal n) : (Fin n → Bool) × ZMod 2 :=
  reduzirNova (mascaraDeLiteral l) (valorDeLiteral l) (oEscalonado S)
```

**def** `TGLExt.OFechoDoCampo.literalProibida`

> [DEF] A literal está proibida pelo espectro: a sua equação é inconsistente com ele (reduz a 0 = 1).

```lean
def literalProibida {n : ℕ} (S : Espectro2 n) (l : Literal n) : Bool :=
  let r := reducaoLiteral S l
  (bitPivo r.1).isNone && decide (r.2 = 1)
```

**def** `TGLExt.OFechoDoCampo.literalImplicada`

> [DEF] A literal está implicada pelo espectro: a sua equação já é lida dele (reduz a 0 = 0).

```lean
def literalImplicada {n : ℕ} (S : Espectro2 n) (l : Literal n) : Bool :=
  let r := reducaoLiteral S l
  (bitPivo r.1).isNone && decide (r.2 = 0)
```

**def** `TGLExt.OFechoDoCampo.passoDePropagacao`

> [DEF] O passo de propagação numa cláusula: se alguma literal já está implicada, a cláusula já está
> servida (nada a fazer); senão, se todas menos uma estão proibidas, a que resta está forçada.

```lean
def passoDePropagacao {n : ℕ} (S : Espectro2 n) (C : Clausula n) : Option (Literal n) :=
  if C.any (fun l => literalImplicada S l) then none
  else
    match C.filter (fun l => !literalProibida S l) with
    | [l] => some l
    | _ => none
```

**def** `TGLExt.OFechoDoCampo.passoDePropagacaoEm`

> [DEF] O passo de propagação no campo: a primeira cláusula que força uma literal.

```lean
def passoDePropagacaoEm {n : ℕ} (S : Espectro2 n) : List (Clausula n) → Option (Literal n)
  | [] => none
  | C :: Cs => match passoDePropagacao S C with
    | some l => some l
    | none => passoDePropagacaoEm S Cs
```

**def** `TGLExt.OFechoDoCampo.fechoDoCampo`

> [DEF] O fecho do campo: a propagação iterada até estacionar (o fuel é a cota dos pivôs).

```lean
def fechoDoCampo {n : ℕ} (φ : CNF n) : ℕ → Espectro2 n → Espectro2 n
  | 0, S => S
  | fuel + 1, S =>
    match passoDePropagacaoEm S φ with
    | none => S
    | some l => fechoDoCampo φ fuel (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])
```

**theorem** `TGLExt.OFechoDoCampo.passoNoCampo_mem` (proof elided · prova elidida)

> O passo no campo vem de uma cláusula do campo. (Auxiliar da gratuidade.)

```lean
theorem passoNoCampo_mem {n : ℕ} (S : Espectro2 n) (Cs : List (Clausula n)) (l : Literal n)
    (h : passoDePropagacaoEm S Cs = some l) :
    ∃ C ∈ Cs, passoDePropagacao S C = some l := …
```

**theorem** `TGLExt.OFechoDoCampo.proibida_falha_em_quem_serve` (proof elided · prova elidida)

> ★ **A PROIBIDA FALHA EM QUEM SERVE**: a literal inconsistente com o espectro falha em todo ponto que
> o serve. (Auxiliar da força do passo.)

```lean
theorem proibida_falha_em_quem_serve {n : ℕ} (S : Espectro2 n) (y : Fin n → Bool) (l : Literal n)
    (hys : serveEspectro2 y S = true) (hpro : literalProibida S l = true) :
    l.vale y = false := …
```

**theorem** `TGLExt.OFechoDoCampo.passoDePropagacao_forcado` (proof elided · prova elidida)

> ★ **O PASSO DE PROPAGAÇÃO É FORÇADO**: se a cláusula do campo tem todas as literais proibidas menos
> uma — e nenhuma implicada —, a que resta é servida por toda luz que serve o espectro. A propagação não
> escolhe: lê a força do campo.

```lean
theorem passoDePropagacao_forcado {n : ℕ} (φ : CNF n) (S : Espectro2 n) (C : Clausula n) (l : Literal n)
    (y : Fin n → Bool) (hCφ : C ∈ φ) (hy : custoCNF φ y = 0)
    (hys : serveEspectro2 y S = true)
    (h : passoDePropagacao S C = some l) :
    serveEq y (mascaraDeLiteral l, valorDeLiteral l) := …
```

**theorem** `TGLExt.OFechoDoCampo.o_fecho_e_gratuito` (proof elided · prova elidida)

> ★★ **O FECHO DO CAMPO É GRATUITO**: a propagação iterada das forças é servida por toda luz — o campo
> inteiro falando não perde luz nenhuma, sem gate e sem morte.

```lean
theorem o_fecho_e_gratuito {n : ℕ} (φ : CNF n) (y : Fin n → Bool)
    (hy : custoCNF φ y = 0) :
    ∀ (fuel : ℕ) (S : Espectro2 n), serveEspectro2 y S = true →
      serveEspectro2 y (fechoDoCampo φ fuel S) = true := …
```

**def** `TGLExt.OFechoDoCampo.processoComFecho`

> [DEF] O processo inteiro: o campo fala o seu fecho primeiro; o laço com retorno corre a partir daí.

```lean
def processoComFecho {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :
    (Option (Fin n → Bool)) × Espectro2 n :=
  let S₀ := fechoDoCampo φ (φ.length + 1) []
  lacoComRetorno φ fuel S₀ (ressurreicaoConstrutiva S₀)
```

**def** `TGLExt.OFechoDoCampo.phiCadeia`

> [MEDIDA] A cadeia de forças: «não x₂», «x₂ ou não x₁», «x₁ ou não x₀»; a única solução tem as três variáveis falsas.

```lean
def phiCadeia : CNF 3 := [[⟨2, false⟩], [⟨2, true⟩, ⟨1, false⟩], [⟨1, true⟩, ⟨0, false⟩]]
```

**theorem** `TGLExt.OFechoDoCampo.a_medida_a_cadeia_resolve_sem_morte` (proof elided · prova elidida)

> A medida: na cadeia de forças, partindo do ponto com as três variáveis falsas, que já é a solução, o processo
> responde com ele.

```lean
theorem a_medida_a_cadeia_resolve_sem_morte :
    (processoComFecho phiCadeia 4 (fun _ => false)).1 = some (fun _ => false) := …
```

**theorem** `TGLExt.OFechoDoCampo.a_medida_o_fecho_deixa_a_fofa_ecoar` (proof elided · prova elidida)

> A medida: a fofa segue ecoando com a própria luz, agora com o fecho antes.

```lean
theorem a_medida_o_fecho_deixa_a_fofa_ecoar :
    (processoComFecho phiFofa 5 (fun _ => false)).1 = some (fun _ => true) := …
```

**theorem** `TGLExt.OFechoDoCampo.a_medida_o_fecho_cala_na_insatisfazível` (proof elided · prova elidida)

> A medida da honestidade: a insatisfazível cala mesmo com o fecho do campo.

```lean
theorem a_medida_o_fecho_cala_na_insatisfazível :
    (processoComFecho ([[⟨0, true⟩], [⟨0, false⟩]] : CNF 1) 3 (fun _ => false)).1 = none := …
```

**theorem** `TGLExt.OFechoDoCampo.a_medida_o_gate_final_segue_sendo_o_valor_da_morte_transversal` (proof elided · prova elidida)

> ★★ A medida: com o fecho do campo primeiro, o processo ainda cala em `phiFofa2`, que tem solução.

```lean
theorem a_medida_o_gate_final_segue_sendo_o_valor_da_morte_transversal :
    (processoComFecho phiFofa2 6 (fun _ => false)).1 = none := …
```

### `TGLExt.OLacoDasClausulas` · v415 · 30 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OLacoDasClausulas.lean)

> # A simulação da máquina TM2: o laço das cláusulas e o verificador com testemunha em tempo polinomial
>
> ## Contexto
>
> O módulo usa a `AFasesDaMaquina` (partida e parada) e o `ACicloDoLiteral` (o ciclo do literal) e trata o laço
> das cláusulas: a varredura de uma cláusula (literal a literal, com saída antecipada no primeiro acerto), o
> `saltarResto` (o resto da cláusula satisfeita se descarta até o terminador) e a composição sobre a lista de
> cláusulas. Com isso habita a `ASimulacaoCompleta` da `AMaquinaTM2DaVerificacao` e, por ela, o
> `ObjetivoTM2Polinomial` da `APonteAoTM2`: a máquina TM2 concreta, no modelo `Turing.TM2ComputableInPolyTime` do
> Mathlib, que, dadas a fórmula e a testemunha codificadas, calcula `verificaNaFita` em tempo polinomial.
>
> ## O que fica provado [REAL]
>
> 1. Os passos de fronteira: `passo_lerClausula_fimF`, `passo_lerClausula_fimC`, `passo_lerClausula_literal`,
>    `passo_proximoLiteralCheck_fimC`, `passo_proximoLiteralCheck_literal`, `passo_saltarResto_fim`,
>    `passo_saltarResto_move`.
> 2. Os auxiliares de boa formação: `proximo_nao_tick` (depois de um literal nunca vem tick) e
>    `fimC_nao_esta_nos_literais` (o `saltarResto` para no terminador certo).
> 3. ★ As varreduras da cláusula: `varredura_falha_total` (nenhum literal serve: a máquina para com `false`) e
>    `varredura_acerto` (algum serve: a máquina volta a `lerClausula` com o resto da fórmula, a testemunha
>    intacta), cada uma dentro de uma cota explícita de passos.
> 4. ★ `fase_dasClausulas`: o laço inteiro, de `lerClausula` com a fórmula na pilha ao `haltList` com a resposta
>    `Cs.all (clausulaSatNaFita E)` (`true` SSE toda cláusula tem literal que serve), dentro de uma cota explícita
>    de passos.
> 5. ★★ `a_resposta_e_a_verificacao` (a resposta do laço, na testemunha codificada, é igual a `verificaNaFita`),
>    `a_simulacao_completa` (habita `ASimulacaoCompleta`: para todo par (fórmula, testemunha) a máquina imprime
>    `codificaSaida (verificaNaFita p.1 p.2)` em no máximo `contaFases p` passos) e `o_objetivo_cumprido`
>    (habita `ObjetivoTM2Polinomial` pelo `o_objetivo_se_reduz_a_simulacao` da irmã). O tipo de
>    `ObjetivoTM2Polinomial` afirma que existe um polinômio; na construção da irmã, o tempo é o `contaFases`, que
>    `a_forma_do_custo_e_polinomial` mantém em no máximo `20·L + 5` no comprimento `L` da entrada codificada.
>    A injetividade da codificação da entrada é o teorema `codificaEntrada_injetiva` da `APonteAoTM2`. O mesmo
>    `ObjetivoTM2Polinomial` também é habitado, por outro caminho, em `SimTM2.verificacao_tm2_polinomial`.
>
> ## A contabilidade (cotas superiores, dentro do `contaFases` da `AMaquinaTM2DaVerificacao`)
>
> Por literal de índice `i`, no máximo `4·i + 10` passos (`custoLiteral`: o ciclo do literal de `ACicloDoLiteral`
> e o roteamento); por cláusula, a fronteira, o resto saltado e o terminador; a partida e a parada vêm de
> `AFasesDaMaquina`. O total fica dentro do `contaFases` (em `a_simulacao_completa`, com
> `custo_total_das_clausulas` e `comprimento_das_cl …

**def** `TGLExt.OLacoDasClausulas.testLiteral`

> O teste de um literal na fita, como Bool: o que a máquina computa.

```lean
def testLiteral (E : List Simbolo) (p : ℕ × Bool) : Bool := decide (E[p.1]? = esperado p.2)
```

**def** `TGLExt.OLacoDasClausulas.clausulaSatNaFita`

> A satisfação de uma cláusula na fita.

```lean
def clausulaSatNaFita (E : List Simbolo) (C : List (ℕ × Bool)) : Bool :=
  C.any (testLiteral E)
```

**def** `TGLExt.OLacoDasClausulas.custoLiteral`

> O custo máximo de um literal no ciclo, com o roteamento (cobre os três desfechos).

```lean
def custoLiteral (i : ℕ) : ℕ := 4 * i + 10
```

**theorem** `TGLExt.OLacoDasClausulas.passo_lerClausula_fimF` (proof elided · prova elidida)

> lerClausula ao ver o fim da fórmula: bandeira verdadeira, vai limpar.

```lean
theorem passo_lerClausula_fimF (v : Estado) (e rest t d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .lerClausula v e (Simbolo.fimF :: rest) t d sa)
      = some (cfg .limparFormula (v.1, true, v.2.2) e (Simbolo.fimF :: rest) t d sa) := …
```

**theorem** `TGLExt.OLacoDasClausulas.passo_lerClausula_fimC` (proof elided · prova elidida)

> lerClausula ao ver o fim de cláusula (cláusula vazia na boca): bandeira falsa, vai limpar.

```lean
theorem passo_lerClausula_fimC (v : Estado) (e rest t d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .lerClausula v e (Simbolo.fimC :: rest) t d sa)
      = some (cfg .limparFormula (v.1, false, v.2.2) e (Simbolo.fimC :: rest) t d sa) := …
```

**theorem** `TGLExt.OLacoDasClausulas.passo_lerClausula_literal` (proof elided · prova elidida)

> lerClausula ao ver um marcador de literal: vai ler o literal (o marcador fica na pilha para o pop).

```lean
theorem passo_lerClausula_literal (v : Estado) (e : List Simbolo) (s : Simbolo) (rest t d : List Simbolo)
    (sa : List Bool) (hsF : s ≠ Simbolo.fimF) (hsC : s ≠ Simbolo.fimC) :
    aMaquinaTM2.step (cfg .lerClausula v e (s :: rest) t d sa)
      = some (cfg .lerLiteral (v.1, false, v.2.2) e (s :: rest) t d sa) := …
```

**theorem** `TGLExt.OLacoDasClausulas.passo_proximoLiteralCheck_fimC` (proof elided · prova elidida)

> proximoLiteralCheck ao ver o fim de cláusula: a cláusula morreu sem acerto — bandeira falsa, vai limpar.

```lean
theorem passo_proximoLiteralCheck_fimC (v : Estado) (e rest t d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .proximoLiteralCheck v e (Simbolo.fimC :: rest) t d sa)
      = some (cfg .limparFormula (v.1, false, v.2.2) e (Simbolo.fimC :: rest) t d sa) := …
```

**theorem** `TGLExt.OLacoDasClausulas.passo_proximoLiteralCheck_literal` (proof elided · prova elidida)

> proximoLiteralCheck ao ver um marcador: vai ler o próximo literal.

```lean
theorem passo_proximoLiteralCheck_literal (v : Estado) (e : List Simbolo) (s : Simbolo) (rest t d : List Simbolo)
    (sa : List Bool) (hs : s ≠ Simbolo.fimC) :
    aMaquinaTM2.step (cfg .proximoLiteralCheck v e (s :: rest) t d sa)
      = some (cfg .lerLiteral (v.1, false, v.2.2) e (s :: rest) t d sa) := …
```

**theorem** `TGLExt.OLacoDasClausulas.passo_saltarResto_fim` (proof elided · prova elidida)

> O saltarResto ao ver o terminador: consome-o e volta ao laço das cláusulas.

```lean
theorem passo_saltarResto_fim (v : Estado) (e rest t d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .saltarResto v e (Simbolo.fimC :: rest) t d sa)
      = some (cfg .lerClausula (v.1, true, v.2.2) e rest t d sa) := …
```

**theorem** `TGLExt.OLacoDasClausulas.passo_saltarResto_move` (proof elided · prova elidida)

> O saltarResto com símbolo de literal: descarta-o e segue.

```lean
theorem passo_saltarResto_move (v : Estado) (e : List Simbolo) (s : Simbolo) (rest t d : List Simbolo)
    (sa : List Bool) (hs : s ≠ Simbolo.fimC) :
    aMaquinaTM2.step (cfg .saltarResto v e (s :: rest) t d sa)
      = some (cfg .saltarResto (v.1, false, v.2.2) e rest t d sa) := …
```

**theorem** `TGLExt.OLacoDasClausulas.proximo_nao_tick` (proof elided · prova elidida)

> Depois de um literal nunca vem tick: vem marcador ou terminadores.

```lean
theorem proximo_nao_tick (C : List (ℕ × Bool)) (rest : List Simbolo) :
    (C.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest).head? ≠ some Simbolo.tick := …
```

**theorem** `TGLExt.OLacoDasClausulas.fimC_nao_esta_nos_literais` (proof elided · prova elidida)

> O terminador de cláusula não aparece dentro dos literais.

```lean
theorem fimC_nao_esta_nos_literais (C : List (ℕ × Bool)) :
    Simbolo.fimC ∉ C.flatMap codificaLiteral := …
```

**theorem** `TGLExt.OLacoDasClausulas.forma_na_leitura` (proof elided · prova elidida)

> A forma canônica da pilha da fórmula na boca de um literal: o marcador à frente.

```lean
theorem forma_na_leitura (i : ℕ) (b : Bool) (X rest : List Simbolo) :
    codificaLiteral (i, b) ++ X ++ [Simbolo.fimC] ++ rest
      = (if b then Simbolo.litT else Simbolo.litF)
          :: (List.replicate i Simbolo.tick ++ X ++ [Simbolo.fimC] ++ rest) := …
```

**def** `TGLExt.OLacoDasClausulas.fase_saltarResto`

> ★ O SALTARRESTO: o resto da cláusula satisfeita se descarta até o terminador (consumido), e a máquina volta
> a `lerClausula`. Cota: no máximo um passo por símbolo descartado, mais o do terminador (`X.length + 1`).

```lean
def fase_saltarResto (v : Estado) (e rest t d : List Simbolo) (sa : List Bool) (X : List Simbolo)
    (hX : Simbolo.fimC ∉ X) :
    EvalsToInTime aMaquinaTM2.step (cfg .saltarResto v e (X ++ [Simbolo.fimC] ++ rest) t d sa)
      (some (cfg .lerClausula (v.1, true, v.2.2) e rest t d sa)) (X.length + 1) := by
  induction X generalizing v e with
  | nil =>
    exact passo_unico (passo_saltarResto_fim v e rest t d sa)
  | cons s X' ih =>
    have hs : s ≠ Simbolo.fimC := fun hss => hX (hss ▸ List.mem_cons_self)
    have hX' : Simbolo.fimC ∉ X' := fun hm => hX (List.mem_cons_of_mem s hm)
    have h1 := passo_saltarResto_move v e s (X' ++ [Simbolo.fimC] ++ rest) t d sa hs
    have h2 := ih (v.1, false, v.2.2) e hX'
    exact EvalsToInTime.trans _ _ _ _ _ _ (passo_unico h1) h2
```

**theorem** `TGLExt.OLacoDasClausulas.a_cabeca_e_o_marcador` (proof elided · prova elidida)

> A cabeça do conteúdo de um literal é o seu marcador. (Auxiliar das junções.)

```lean
theorem a_cabeca_e_o_marcador (i : ℕ) (b : Bool) (X : List Simbolo) :
    codificaLiteral (i, b) ++ X
      = (if b then Simbolo.litT else Simbolo.litF) :: (List.replicate i Simbolo.tick ++ X) := …
```

**theorem** `TGLExt.OLacoDasClausulas.ponte_cfg` (proof elided · prova elidida)

> A ponte de configuração: mesmo rótulo, mesmo estado, a fórmula igual. (Auxiliar das junções.)

```lean
theorem ponte_cfg {l : Rotulo} {v : Estado} {e X Y t d : List Simbolo}
    (h : X = Y) : cfg l v e X t d [] = cfg l v e Y t d [] := …
```

**def** `TGLExt.OLacoDasClausulas.varredura_falha_total`

> ★ A VARREDURA SEM ACERTO: nenhum literal da cláusula serve — a máquina para com `false` na saída (a
> cláusula morreu, e com ela a fórmula).

```lean
def varredura_falha_total (v : Estado) (E : List Simbolo) (C : List (ℕ × Bool)) (rest : List Simbolo)
    (hnenhum : ∀ p ∈ C, testLiteral E p = false) (hC : C ≠ []) :
    EvalsToInTime aMaquinaTM2.step
      (cfg .lerLiteral v E (C.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest) [] [] [])
      (some (Turing.haltList aMaquinaTM2 [false]))
      ((C.map fun p => custoLiteral p.1).sum + rest.length + E.length + 5) := …
```

**def** `TGLExt.OLacoDasClausulas.varredura_acerto`

> ★ A VARREDURA COM ACERTO: algum literal serve — a máquina volta a `lerClausula` com o resto da fórmula e a
> testemunha intacta. O estado de chegada carrega o lixo do percurso (o registrador), devolvido com a corrida.

```lean
def varredura_acerto (v : Estado) (E : List Simbolo) (C : List (ℕ × Bool)) (rest : List Simbolo)
    (hsucesso : C.any (testLiteral E) = true) (hC : C ≠ []) :
    Σ' (junk : Estado), EvalsToInTime aMaquinaTM2.step
      (cfg .lerLiteral v E (C.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest) [] [] [])
      (some (cfg .lerClausula junk E rest [] [] []))
      ((C.map fun p => custoLiteral p.1).sum + (C.flatMap codificaLiteral).length + 2) := …
```

**theorem** `TGLExt.OLacoDasClausulas.de_toda_falha` (proof elided · prova elidida)

> A ponte da falha: a cláusula sem acerto tem todos os literais falsos. (Auxiliar do laço.)

```lean
theorem de_toda_falha (E : List Simbolo) (C : List (ℕ × Bool)) (h : clausulaSatNaFita E C = false) :
    ∀ p ∈ C, testLiteral E p = false := …
```

**theorem** `TGLExt.OLacoDasClausulas.decide_converte` (proof elided · prova elidida)

> O decide do teste é o bit da fita. (Auxiliar da ponte semântica.)

```lean
theorem decide_converte (P : Prop) [Decidable P] (q : Bool) (h : P ↔ q) : decide P = q := …
```

**theorem** `TGLExt.OLacoDasClausulas.teste_literal_converte` (proof elided · prova elidida)

> O teste do literal na fita codificada é o `==` da `verificaNaFita`. (Auxiliar da ponte semântica.)

```lean
theorem teste_literal_converte (bits : List Bool) (p : ℕ × Bool) :
    testLiteral (codificaBits bits) p = (bits[p.1]? == some p.2) := …
```

**theorem** `TGLExt.OLacoDasClausulas.clausula_converte` (proof elided · prova elidida)

> A cláusula satisfeita na fita codificada é o any da `verificaNaFita`. (Auxiliar da ponte semântica.)

```lean
theorem clausula_converte (bits : List Bool) (C : List (ℕ × Bool)) :
    clausulaSatNaFita (codificaBits bits) C = C.any fun p => (bits[p.1]? == some p.2) := …
```

**theorem** `TGLExt.OLacoDasClausulas.a_resposta_e_a_verificacao` (proof elided · prova elidida)

> ★★ **A RESPOSTA DA MÁQUINA É A VERIFICAÇÃO DA FITA.**

```lean
theorem a_resposta_e_a_verificacao (φf : List (List (ℕ × Bool))) (bits : List Bool) :
    φf.all (clausulaSatNaFita (codificaBits bits)) = verificaNaFita φf bits := …
```

**theorem** `TGLExt.OLacoDasClausulas.soma_custoLiteral` (proof elided · prova elidida)

> O custo dos literais de uma cláusula, desdobrado. (Auxiliar da contabilidade final.)

```lean
theorem soma_custoLiteral (C : List (ℕ × Bool)) :
    (C.map fun p => custoLiteral p.1).sum = 4 * (C.map Prod.fst).sum + 10 * C.length := …
```

**theorem** `TGLExt.OLacoDasClausulas.comprimento_da_clausula` (proof elided · prova elidida)

> O comprimento de uma cláusula na fita: os ticks, os marcadores. (Auxiliar da contabilidade final.)

```lean
theorem comprimento_da_clausula (C : List (ℕ × Bool)) :
    (C.flatMap codificaLiteral).length = (C.map Prod.fst).sum + C.length := …
```

**theorem** `TGLExt.OLacoDasClausulas.custo_total_das_clausulas` (proof elided · prova elidida)

> O custo total das cláusulas na forma fechada. (Auxiliar da contabilidade final.)

```lean
theorem custo_total_das_clausulas (Cs : List (List (ℕ × Bool))) :
    (Cs.map fun C => (C.map fun p => custoLiteral p.1).sum + (C.flatMap codificaLiteral).length + 2).sum
      = 5 * (Cs.flatten.map Prod.fst).sum + 11 * Cs.flatten.length + 2 * Cs.length := …
```

**theorem** `TGLExt.OLacoDasClausulas.comprimento_das_clausulas` (proof elided · prova elidida)

> O comprimento da fórmula pelas cláusulas, na forma fechada. (Auxiliar da contabilidade final.)

```lean
theorem comprimento_das_clausulas (Cs : List (List (ℕ × Bool))) :
    (Cs.flatMap codificaClausula).length
      = (Cs.flatten.map Prod.fst).sum + Cs.flatten.length + Cs.length := …
```

**def** `TGLExt.OLacoDasClausulas.fase_dasClausulas`

> ★ O LAÇO DAS CLÁUSULAS: de `lerClausula` com a fórmula na pilha ao `haltList` com a resposta — a
> resposta é `true` SSE toda cláusula tem literal que serve.

```lean
def fase_dasClausulas (v : Estado) (E : List Simbolo) (Cs : List (List (ℕ × Bool))) :
    EvalsToInTime aMaquinaTM2.step
      (cfg .lerClausula v E (Cs.flatMap codificaClausula ++ [Simbolo.fimF]) [] [] [])
      (some (Turing.haltList aMaquinaTM2 [Cs.all (clausulaSatNaFita E)]))
      ((Cs.map fun C => (C.map fun p => custoLiteral p.1).sum + (C.flatMap codificaLiteral).length + 2).sum
        + ((Cs.flatMap codificaClausula).length + E.length + 5)) := …
```

**def** `TGLExt.OLacoDasClausulas.a_simulacao_completa`

> ★★ **A SIMULAÇÃO COMPLETA** — habita a `ASimulacaoCompleta` da `AMaquinaTM2DaVerificacao`: para todo par
> (fórmula, testemunha), a máquina TM2 da verificação imprime o veredito da fita em no máximo `contaFases` passos.

```lean
def a_simulacao_completa : ASimulacaoCompleta := …
```

**theorem** `TGLExt.OLacoDasClausulas.o_objetivo_cumprido` (proof elided · prova elidida)

> ★★ **O OBJETIVO CUMPRIDO**: habita `ObjetivoTM2Polinomial` — a máquina TM2 concreta, no modelo padrão do
> Mathlib, que, dadas a fórmula e a testemunha codificadas, calcula `verificaNaFita` em tempo limitado pelo
> polinômio fixo `20·L + 5` no comprimento da entrada. É o verificador de SAT com testemunha; a NP-dificuldade de
> SAT (a outra metade de Cook–Levin) não se prova aqui.

```lean
theorem o_objetivo_cumprido : ObjetivoTM2Polinomial := …
```

### `TGLExt.OLivroConsultado` · v415 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OLivroConsultado.lean)

> # O livro consultado: nenhuma porta se tenta duas vezes no mesmo ponto
>
> ## O que é
>
> `processoComLivro` é a busca com a poda em que a pilha guarda só pontos e as portas moram no livro, e o livro é consultado: num
> ponto, só entram as portas limpas que o livro não registra naquele ponto (`limpasNoveisDe`). O ponto é o conteúdo do espectro
> (`conteudoDe`: em cada variável, o valor da primeira equação do espectro que a contém), não a ordem do registro. Quando não resta
> porta nova, a busca sobe ao ponto mais recente da pilha; a pilha vazia é o silêncio.
>
> ## O que fica provado [REAL]
>
> 1. `conteudoDe`, `mesmoPonto`, `tentadaNoPonto`, `limpasNoveisDe`, `lacoComLivro`, `processoComLivro` [DEF].
> 2. ★★ `o_eco_do_livro_e_fiel`: a busca só responde com ponto de custo zero.
> 3. ★★ `o_livro_nunca_repete`: os registros do livro (o conteúdo do ponto e a porta) são sempre distintos.
> 4. ★★ `a_cota_do_livro`: o tamanho do livro ao fim nunca passa de `aCotaDoLivro n`, o número de pares (conteúdo, porta), que é
>    3ⁿ·2n: finito e exponencial no número de variáveis.
> 5. ★★ `a_energia_do_combustivel`: se o laço responde com silêncio, ou existe um estado de silêncio terminal (`oSilencioTerminal`:
>    o ponto da descida tem custo, a primeira cláusula sem par existe e não resta porta nova), ou o combustível foi pago em portas e
>    pontos: `2·|livro ao fim| + |pilha| ≥ combustível + 2·|livro no início|`.
> 6. ★★ `o_combustivel_da_luz_basta`: com combustível de pelo menos `2·aCotaDoLivro n + 1`, se o processo responde com silêncio,
>    existe um estado de silêncio terminal.
> 7. ★★ `a_medida_a_maquina_do_livro_decide`: por `decide`, a busca com o livro responde com ponto nas mesmas sete fórmulas com
>    solução da medida de `OAlgoritmoPenP` e cala na fórmula sem solução de uma variável.
>
> ## O que NÃO se afirma
>
> * Os enunciados 5 e 6 afirmam que existe um estado de silêncio terminal, mas não que a corrida passou por ele. Como estão
>   escritos, não provam que a corrida termina pelo detector antes de o combustível acabar; provam que o livro nunca passa de
>   3ⁿ·2n registros e que, se a corrida responde com silêncio e não existe estado de silêncio terminal algum, ela registrou em
>   portas pelo menos metade do combustível.
> * Que o silêncio desta busca signifique que a fórmula não tem solução (a completude do veredito): não está provado neste módulo;
>   está provado em `ODentroOuMorto` (`o_veredito_decide_com_a_cota`), com combustível de pelo menos `2·aCotaDoLivro n + 1`, pelo
>   invariante do livro sadio (toda porta registrada está dentro do ramo corrente ou numa subárvore sem solução).
> * Que combustível polinomial no tamanho da fórmula baste: segue [OPEN]; a cota desta pedra é exponencial.
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.OLivroConsultado.conteudoDe`

> [DEF] O conteúdo do espectro na variável: o valor que o espectro fixa nela, se fixa. (O ponto da
> doutrina é o conteúdo, não a ordem do registro.)

```lean
def conteudoDe {n : ℕ} (S : Espectro2 n) (j : Fin n) : Option (ZMod 2) :=
  (S.find? (fun e => e.1 j)).map Prod.snd
```

**def** `TGLExt.OLivroConsultado.mesmoPonto`

> [DEF] O mesmo ponto: os dois espectros fixam o mesmo conteúdo.

```lean
def mesmoPonto {n : ℕ} (S₁ S₂ : Espectro2 n) : Bool :=
  (List.finRange n).all (fun j => decide (conteudoDe S₁ j = conteudoDe S₂ j))
```

**def** `TGLExt.OLivroConsultado.tentadaNoPonto`

> [DEF] O livro consultado: a porta foi tentada no ponto.

```lean
def tentadaNoPonto {n : ℕ} (livro : List (Espectro2 n × Literal n)) (S : Espectro2 n) (l : Literal n) :
    Bool :=
  livro.any (fun p => mesmoPonto p.1 S && mesmaLiteral p.2 l)
```

**def** `TGLExt.OLivroConsultado.limpasNoveisDe`

> [DEF] As portas novas do ponto: as limpas que o livro não registra no ponto.

```lean
def limpasNoveisDe {n : ℕ} (φ : CNF n) (livro : List (Espectro2 n × Literal n)) (S : Espectro2 n)
    (C : Clausula n) : List (Literal n) :=
  (limpasDe φ S C).filter (fun l => !tentadaNoPonto livro S l)
```

**def** `TGLExt.OLivroConsultado.lacoComLivro`

> [DEF] **O LAÇO COM O LIVRO CONSULTADO**: a pilha guarda só pontos; as portas moram no livro. A morte
> registra a porta nova do ponto e empilha o ponto; o detector (limpas novas vazia) dispara a subida ao
> ponto mais recente; de volta ao ponto, as portas tentadas não aparecem — nenhuma porta se tenta duas
> vezes no mesmo ponto.

```lean
def lacoComLivro {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → List (Espectro2 n) → List (Espectro2 n × Literal n) →
      (Option (Fin n → Bool)) × Espectro2 n × List (Espectro2 n × Literal n)
  | 0, S, x, _, livro => (if custoCNF φ x = 0 then some x else none, S, livro)
  | fuel + 1, S, x, pilha, livro =>
    let w := …
```

**def** `TGLExt.OLivroConsultado.processoComLivro`

> [DEF] O processo com o livro consultado: o campo fala o fecho; o laço corre do livro vazio.

```lean
def processoComLivro {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :=
  let S₀ := fechoDoCampo φ (n + 2) []
  lacoComLivro φ fuel S₀ (ressurreicaoConstrutiva S₀) [] []
```

**theorem** `TGLExt.OLivroConsultado.o_eco_do_livro_e_fiel` (proof elided · prova elidida)

> ★★ **O ECO DO LIVRO É FIEL**: o laço com o livro consultado só responde com ponto de custo zero.

```lean
theorem o_eco_do_livro_e_fiel {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x w : Fin n → Bool) (pilha : List (Espectro2 n))
      (livro : List (Espectro2 n × Literal n)) (S' : Espectro2 n)
      (livro' : List (Espectro2 n × Literal n)),
      lacoComLivro φ fuel S x pilha livro = (some w, S', livro') → custoCNF φ w = 0 := …
```

**def** `TGLExt.OLivroConsultado.imagemDoLivro`

> [DEF] A imagem do registro do livro: o conteúdo do ponto (como função) e a porta (como par).

```lean
def imagemDoLivro {n : ℕ} (p : Espectro2 n × Literal n) : (Fin n → Option (ZMod 2)) × (Fin n × Bool) :=
  (fun j => conteudoDe p.1 j, (p.2.var, p.2.pos))
```

**theorem** `TGLExt.OLivroConsultado.mesmoPonto_sse` (proof elided · prova elidida)

> O mesmo ponto, na forma da igualdade ponto a ponto.

```lean
theorem mesmoPonto_sse {n : ℕ} (S₁ S₂ : Espectro2 n) :
    mesmoPonto S₁ S₂ = true ↔ ∀ j : Fin n, conteudoDe S₁ j = conteudoDe S₂ j := …
```

**theorem** `TGLExt.OLivroConsultado.imagem_fiel` (proof elided · prova elidida)

> A imagem é fiel ao ponto e à porta: imagens iguais, mesmo ponto e mesma literal.

```lean
theorem imagem_fiel {n : ℕ} (p q : Espectro2 n × Literal n)
    (h : imagemDoLivro p = imagemDoLivro q) :
    mesmoPonto p.1 q.1 = true ∧ mesmaLiteral p.2 q.2 = true := …
```

**theorem** `TGLExt.OLivroConsultado.tentada_sse` (proof elided · prova elidida)

> O livro consultado, na forma testemunhada: a porta foi tentada no ponto sse algum registro do livro
> é daquele ponto e daquela porta.

```lean
theorem tentada_sse {n : ℕ} (livro : List (Espectro2 n × Literal n)) (S : Espectro2 n) (l : Literal n) :
    tentadaNoPonto livro S l = true ↔
      ∃ p : Espectro2 n × Literal n, p ∈ livro ∧ mesmoPonto p.1 S = true ∧ mesmaLiteral p.2 l = true := …
```

**theorem** `TGLExt.OLivroConsultado.o_livro_nunca_repete` (proof elided · prova elidida)

> ★★ **O LIVRO NUNCA REPETE**: as imagens do livro (ponto × porta) são sempre distintas — nenhuma
> porta se tenta duas vezes no mesmo ponto.

```lean
theorem o_livro_nunca_repete {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool) (pilha : List (Espectro2 n))
      (livro : List (Espectro2 n × Literal n)) (res : Option (Fin n → Bool)) (S' : Espectro2 n)
      (livro' : List (Espectro2 n × Literal n)),
      (livro.map imagemDoLivro).Nodup →
      lacoComLivro φ fuel S x pilha livro = (res, S', livro') →
      (livro'.map imagemDoLivro).Nodup := …
```

**def** `TGLExt.OLivroConsultado.aCotaDoLivro`

> [DEF] **A COTA DO LIVRO**: o universo dos pontos com porta — finito e explícito.

```lean
def aCotaDoLivro (n : ℕ) : ℕ := Fintype.card ((Fin n → Option (ZMod 2)) × (Fin n × Bool))
```

**theorem** `TGLExt.OLivroConsultado.a_cota_do_livro` (proof elided · prova elidida)

> ★★ **A COTA DO LIVRO**: o livro da máquina cabe sempre no universo dos pontos com porta.

```lean
theorem a_cota_do_livro {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool)
    (res : Option (Fin n → Bool)) (S' : Espectro2 n) (livro' : List (Espectro2 n × Literal n))
    (h : lacoComLivro φ fuel (fechoDoCampo φ (n + 2) [])
      (ressurreicaoConstrutiva (fechoDoCampo φ (n + 2) [])) [] [] = (res, S', livro')) :
    livro'.length ≤ aCotaDoLivro n := …
```

**def** `TGLExt.OLivroConsultado.oSilencioTerminal`

> [DEF] **O SILÊNCIO TERMINAL**: o estado do veredito — o custo fora do zero, a cláusula morta lida, e
> nenhuma porta nova no ponto (o detector disparado com o livro consultado).

```lean
def oSilencioTerminal {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool)
    (livro : List (Espectro2 n × Literal n)) : Prop :=
  custoCNF φ (descerGenerico passoFiel φ S φ.length ([], x)).2 ≠ 0 ∧
    ∃ C : Clausula n, primeiraSemPar φ (descerGenerico passoFiel φ S φ.length ([], x)).2 = some C ∧
      limpasNoveisDe φ livro S C = []
```

**theorem** `TGLExt.OLivroConsultado.a_energia_do_combustivel` (proof elided · prova elidida)

> ★★ **A ENERGIA DO COMBUSTÍVEL**: se o laço responde com silêncio, ou existe um estado de silêncio
> terminal (o enunciado não diz que a corrida passou por ele), ou o combustível se pagou em portas e pontos:
> cada passo ou registra uma porta nova no livro ou sobe um ponto da pilha.

```lean
theorem a_energia_do_combustivel {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool) (pilha : List (Espectro2 n))
      (livro : List (Espectro2 n × Literal n)) (S' : Espectro2 n)
      (livro' : List (Espectro2 n × Literal n)),
      lacoComLivro φ fuel S x pilha livro = (none, S', livro') →
      (∃ S₀ x₀ livro₀, oSilencioTerminal φ S₀ x₀ livro₀) ∨
        (2 * livro'.length + pilha.length ≥ fuel + 2 * livro.length) := …
```

**theorem** `TGLExt.OLivroConsultado.o_combustivel_da_luz_basta` (proof elided · prova elidida)

> ★★ **O COMBUSTÍVEL DA LUZ BASTA**: com combustível maior que o dobro do universo dos pares (conteúdo,
> porta), se o processo responde com silêncio, existe um estado de silêncio terminal. O enunciado não liga
> esse estado à corrida.

```lean
theorem o_combustivel_da_luz_basta {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool)
    (S' : Espectro2 n) (livro' : List (Espectro2 n × Literal n))
    (hcomb : 2 * aCotaDoLivro n + 1 ≤ fuel)
    (h : processoComLivro φ fuel x = (none, S', livro')) :
    ∃ (S₀ : Espectro2 n) (x₀ : Fin n → Bool) (livro₀ : List (Espectro2 n × Literal n)),
      oSilencioTerminal φ S₀ x₀ livro₀ := …
```

**theorem** `TGLExt.OLivroConsultado.a_medida_a_maquina_do_livro_decide` (proof elided · prova elidida)

> ★★ **A MEDIDA FINAL: A MÁQUINA DO LIVRO DECIDE** — os três muros, a família profunda, a sanidade e a
> honestidade, re-medidos na máquina que consulta o livro: idêntica à do algoritmo no conjunto medido.

```lean
theorem a_medida_a_maquina_do_livro_decide :
    (processoComLivro phiTrap 12 (fun _ => false)).1.isSome = true
    ∧ (processoComLivro phiCE 12 (fun _ => false)).1.isSome = true
    ∧ (processoComLivro phiFofa2 12 (fun _ => false)).1.isSome = true
    ∧ (processoComLivro phiTrap2 20 (fun _ => false)).1.isSome = true
    ∧ (processoComLivro phiTrap3 30 (fun _ => false)).1.isSome = true
    ∧ (processoComLivro phiCadeia 12 (fun _ => false)).1.isSome = true
    ∧ (processoComLivro phiFofa 12 (fun _ => false)).1.isSome = true
    ∧ (processoComLivro ([[⟨0, true⟩], [⟨0, false⟩]] : CNF 1) 12 (fun _ => false)).1 = none := …
```

### `TGLExt.OMapaDosMuros` · v415 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OMapaDosMuros.lean)

> # O mapa dos muros: três fórmulas, duas regras
>
> ## O que é
>
> A fórmula da armadilha do empate (`phiTrap`, quatro variáveis): as cinco cláusulas de `phiCE` mais (x₀ ∨ x₂ ∨ x₃) e
> (x₀ ∨ x₂ ∨ ¬x₃). Ela tem solução, e x₀ é falso em toda solução. Os custos de retorno das duas literais de (x₀ ∨ x₁) empatam, e
> a ordem da cláusula entrega a escolha a x₀. A regra da máscara com retorno (a morte transversal pela máscara da cláusula, com o
> lado trocado, e no span a literal limpa) é medida nas mesmas fórmulas.
>
> ## O que fica provado [REAL] (por `decide`)
>
> 1. ★★ `a_medida_a_tensao_minima_e_refutada_pela_armadilha`: a regra da tensão mínima responde com silêncio em `phiTrap`, que
>    tem solução.
> 2. ★★ `a_medida_a_mascara_atravessa_as_duas_armadilhas`: a regra da máscara com retorno responde com eco em `phiCE` e em
>    `phiTrap`.
> 3. ★★ `a_medida_a_mascara_mora_na_paridade_par`: a regra da máscara responde com silêncio na fórmula de paridade par
>    (`phiFofa2`), que tem solução.
> 4. ★★ `o_mapa_dos_muros`: a tabela inteira.
>
> ## O que NÃO se afirma
>
> * Que alguma das regras locais medidas responda com eco nas três fórmulas: nenhuma responde.
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.OMapaDosMuros.phiTrap`

> [MEDIDA] A armadilha do empate: o núcleo escondido guardado por ¬x₀ MAIS o pino por resolução que
> força x₂ na luz e empata os custos. A luz: (falso, verdadeiro, verdadeiro, falso).

```lean
def phiTrap : CNF 4 :=
  [[⟨0, true⟩, ⟨1, true⟩],
   [⟨0, false⟩, ⟨1, true⟩, ⟨2, true⟩],
   [⟨0, false⟩, ⟨1, true⟩, ⟨2, false⟩],
   [⟨0, false⟩, ⟨1, false⟩, ⟨2, true⟩],
   [⟨0, false⟩, ⟨1, false⟩, ⟨2, false⟩],
   [⟨0, true⟩, ⟨2, true⟩, ⟨3, true⟩],
   [⟨0, true⟩, ⟨2, true⟩, ⟨3, false⟩]]
```

**def** `TGLExt.OMapaDosMuros.lacoMascaraERetorno`

> [DEF] O laço da máscara com retorno limpo (a morte pela máscara com o filtro do campo): a morte
> transversal pela máscara com o lado flipado; no span, a literal limpa.

```lean
def lacoMascaraERetorno {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → (Option (Fin n → Bool)) × Espectro2 n
  | 0, S, x => (if custoCNF φ x = 0 then some x else none, S)
  | fuel + 1, S, x =>
    let w := (descerGenerico passoFiel φ S φ.length ([], x)).2
    if custoCNF φ w = 0 then (some w, S)
    else
      let a := eixoDaMorteDe φ w
      if eixoNoSpanB (S.map Prod.fst) a then
        match primeiraSemPar φ w with
        | none => (none, S)
        | some C =>
          match literalDoRetornoLimpo φ S C with
          | none => (none, S)
          | some l =>
            let S' := S ++ [(mascaraDeLiteral l, valorDeLiteral l)]
            lacoMascaraERetorno φ fuel S' (ressurreicaoConstrutiva S')
      else
        let S' := S ++ [(a, paridade2 w a + 1)]
        lacoMascaraERetorno φ fuel S' (ressurreicaoConstrutiva S')
```

**def** `TGLExt.OMapaDosMuros.processoMascara`

> [DEF] O processo da máscara: o campo fala o fecho primeiro; o laço da máscara corre a partir daí.

```lean
def processoMascara {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :=
  lacoMascaraERetorno φ fuel (fechoDoCampo φ (n + 2) [])
    (ressurreicaoConstrutiva (fechoDoCampo φ (n + 2) []))
```

**theorem** `TGLExt.OMapaDosMuros.a_medida_a_tensao_minima_e_refutada_pela_armadilha` (proof elided · prova elidida)

> ★★ A regra da tensão mínima responde com silêncio na armadilha do empate, que tem solução: os custos empatam e a
> ordem da cláusula entrega a escolha à literal que nenhuma solução aceita.

```lean
theorem a_medida_a_tensao_minima_e_refutada_pela_armadilha :
    (processoDaTensaoMinima phiTrap 6 (fun _ => false)).1 = none
    ∧ custoCNF phiTrap (fun i => decide (i = 1) || decide (i = 2)) = 0 := …
```

**theorem** `TGLExt.OMapaDosMuros.a_medida_a_mascara_atravessa_as_duas_armadilhas` (proof elided · prova elidida)

> ★★ **A MÁSCARA ATRAVESSA AS DUAS ARMADILHAS**: a regra da máscara com retorno ecoa no phiCE e no
> phiTrap.

```lean
theorem a_medida_a_mascara_atravessa_as_duas_armadilhas :
    (processoMascara phiCE 5 (fun _ => false)).1.isSome = true
    ∧ (processoMascara phiTrap 6 (fun _ => false)).1.isSome = true := …
```

**theorem** `TGLExt.OMapaDosMuros.a_medida_a_mascara_mora_na_paridade_par` (proof elided · prova elidida)

> ★★ **A MÁSCARA MORA NA PARIDADE PAR**: a mesma regra cala na fofa2 com a luz existente — o muro da
> paridade par.

```lean
theorem a_medida_a_mascara_mora_na_paridade_par :
    (processoMascara phiFofa2 6 (fun _ => false)).1 = none
    ∧ custoCNF phiFofa2 luzFofa2 = 0 := …
```

**theorem** `TGLExt.OMapaDosMuros.o_mapa_dos_muros` (proof elided · prova elidida)

> ★★ **O MAPA DOS MUROS**: a tabela medida inteira — cada regra tem o seu muro, e os muros são
> complementares: a máscara morre na paridade par (e atravessa as armadilhas); a tensão mínima morre no
> empate (e atravessa a paridade par e o núcleo escondido).

```lean
theorem o_mapa_dos_muros :
    ((processoMascara phiFofa2 6 (fun _ => false)).1 = none
      ∧ (processoMascara phiCE 5 (fun _ => false)).1.isSome = true
      ∧ (processoMascara phiTrap 6 (fun _ => false)).1.isSome = true)
    ∧ ((processoDaTensaoMinima phiFofa2 6 (fun _ => false)).1.isSome = true
      ∧ (processoDaTensaoMinima phiCE 5 (fun _ => false)).1.isSome = true
      ∧ (processoDaTensaoMinima phiTrap 6 (fun _ => false)).1 = none) := …
```

