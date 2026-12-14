<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 133 of 138 · parte 133 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_132.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_134.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.ACotaDaPoda` · v416 · 26 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ACotaDaPoda.lean)

> # A cota da poda
>
> O peso da árvore de revisões da poda definitiva não passa de (a cláusula máxima + 1) elevado à profundidade restante + 1. A cota é exponencial no pior caso.

**def** `TGLExt.ACotaDaPoda.filhosDaPoda`

> [DEF] Os filhos do nó: as portas limpas da primeira cláusula sem par do poço ressurreto.

```lean
def filhosDaPoda {n : ℕ} (φ : CNF n) (S : Espectro2 n) : List (Literal n) :=
  let w := (descerGenerico passoFiel φ S φ.length ([], ressurreicaoConstrutiva S)).2
  if custoCNF φ w = 0 then []
  else match primeiraSemPar φ w with
    | none => []
    | some C => limpasDe φ S C
```

**def** `TGLExt.ACotaDaPoda.pesoDaPoda`

> [DEF] ★ O PESO DO NÓ: 1 + a soma dos filhos. Bem-fundado: a porta é sempre eixo novo.

```lean
def pesoDaPoda {n : ℕ} (φ : CNF n) (S : Espectro2 n) : ℕ :=
  1 + ((filhosDaPoda φ S).attach.map (fun ⟨l, _⟩ =>
    pesoDaPoda φ (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))).sum
```

**theorem** `TGLExt.ACotaDaPoda.mesmaLiteral_refl` (proof elided · prova elidida)

> A mesma literal é reflexiva.

```lean
theorem mesmaLiteral_refl {n : ℕ} (a : Literal n) : mesmaLiteral a a = true := …
```

**theorem** `TGLExt.ACotaDaPoda.map_attach_peso` (proof elided · prova elidida)

> O attach com a prova esquecida é o map simples.

```lean
theorem map_attach_peso {n : ℕ} (φ : CNF n) (S : Espectro2 n) (D : List (Literal n)) :
    (D.attach.map (fun x => pesoDaPoda φ (S ++ [(mascaraDeLiteral x.1, valorDeLiteral x.1)]))).sum
      = (D.map (fun l => pesoDaPoda φ (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))).sum := …
```

**def** `TGLExt.ACotaDaPoda.pesoDosFilhos`

> [DEF] O peso dos filhos de uma lista de portas: a soma dos pesos das subárvores.

```lean
def pesoDosFilhos {n : ℕ} (φ : CNF n) (S : Espectro2 n) (D : List (Literal n)) : ℕ :=
  (D.map (fun l => pesoDaPoda φ (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))).sum
```

**theorem** `TGLExt.ACotaDaPoda.pesoDosFilhos_cons` (proof elided · prova elidida)

> O peso dos filhos na cabeça: a cons soma.

```lean
theorem pesoDosFilhos_cons {n : ℕ} (φ : CNF n) (S : Espectro2 n) (a : Literal n)
    (D : List (Literal n)) :
    pesoDosFilhos φ S (a :: D) =
      pesoDaPoda φ (S ++ [(mascaraDeLiteral a, valorDeLiteral a)]) + pesoDosFilhos φ S D := …
```

**theorem** `TGLExt.ACotaDaPoda.pesoDosFilhos_nil` (proof elided · prova elidida)

> O peso dos filhos da lista vazia é nulo.

```lean
theorem pesoDosFilhos_nil {n : ℕ} (φ : CNF n) (S : Espectro2 n) : pesoDosFilhos φ S [] = 0 := …
```

**theorem** `TGLExt.ACotaDaPoda.pesoDaPoda_eq` (proof elided · prova elidida)

> ★ A recorrência do peso na forma simples (sem o attach).

```lean
theorem pesoDaPoda_eq {n : ℕ} (φ : CNF n) (S : Espectro2 n) :
    pesoDaPoda φ S = 1 + pesoDosFilhos φ S (filhosDaPoda φ S) := …
```

**theorem** `TGLExt.ACotaDaPoda.pesoDaPoda_pos` (proof elided · prova elidida)

> ★ O peso é positivo.

```lean
theorem pesoDaPoda_pos {n : ℕ} (φ : CNF n) (S : Espectro2 n) : 1 ≤ pesoDaPoda φ S := …
```

**def** `TGLExt.ACotaDaPoda.pesoDaPilha`

> [DEF] O peso da pilha: a soma dos pesos das portas que restam em cada entrada. As entradas mortas
> (sem portas) pesam 0 — a poda é contabilmente gratuita.

```lean
def pesoDaPilha {n : ℕ} (φ : CNF n) : List (Espectro2 n × List (Literal n)) → ℕ
  | [] => 0
  | (S', D) :: p => pesoDosFilhos φ S' D + pesoDaPilha φ p
```

**theorem** `TGLExt.ACotaDaPoda.pesoDaPilha_morta` (proof elided · prova elidida)

> O peso da pilha de uma entrada morta é nulo.

```lean
theorem pesoDaPilha_morta {n : ℕ} (φ : CNF n) (S' : Espectro2 n)
    (p : List (Espectro2 n × List (Literal n))) :
    pesoDaPilha φ ((S', []) :: p) = pesoDaPilha φ p := …
```

**theorem** `TGLExt.ACotaDaPoda.pesoDaPilha_antes` (proof elided · prova elidida)

> As entradas mortas à frente não pesam: a pilha delas é a pilha do resto.

```lean
theorem pesoDaPilha_antes {n : ℕ} (φ : CNF n) :
    ∀ (antes resto : List (Espectro2 n × List (Literal n))),
      (∀ e ∈ antes, e.2 = []) → pesoDaPilha φ (antes ++ resto) = pesoDaPilha φ resto := …
```

**theorem** `TGLExt.ACotaDaPoda.pesoDosFilhos_sublist` (proof elided · prova elidida)

> O peso dos filhos de uma sublista não passa do da lista.

```lean
theorem pesoDosFilhos_sublist {n : ℕ} (φ : CNF n) (S : Espectro2 n) {D₁ D₂ : List (Literal n)}
    (h : List.Sublist D₁ D₂) : pesoDosFilhos φ S D₁ ≤ pesoDosFilhos φ S D₂ := …
```

**theorem** `TGLExt.ACotaDaPoda.pesoDosFilhos_filter_le` (proof elided · prova elidida)

> ★ A CONTABILIDADE DA PORTA CONSUMIDA: consumir a porta l (ela e as suas cópias saem no filtro) tira
> do peso dos filhos pelo menos o peso da subárvore de l.

```lean
theorem pesoDosFilhos_filter_le {n : ℕ} (φ : CNF n) (S : Espectro2 n) (D : List (Literal n))
    (l : Literal n) (hl : l ∈ D) :
    pesoDaPoda φ (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) +
      pesoDosFilhos φ S (D.filter (fun q => !mesmaLiteral q l)) ≤ pesoDosFilhos φ S D := …
```

**theorem** `TGLExt.ACotaDaPoda.filhosDaPoda_eq_limpas` (proof elided · prova elidida)

> O alinhamento: no ramo de morte, os filhos do nó são as limpas computadas pelo laço (a convenção de
> chegada é o ressurreto).

```lean
theorem filhosDaPoda_eq_limpas {n : ℕ} (φ : CNF n) (S : Espectro2 n) (C : Clausula n)
    (hcusto : custoCNF φ (descerGenerico passoFiel φ S φ.length ([], ressurreicaoConstrutiva S)).2 ≠ 0)
    (hC : primeiraSemPar φ (descerGenerico passoFiel φ S φ.length ([], ressurreicaoConstrutiva S)).2
      = some C) :
    filhosDaPoda φ S = limpasDe φ S C := …
```

**theorem** `TGLExt.ACotaDaPoda.a_poda_decide_com_a_cota` (proof elided · prova elidida)

> ★★★ **A PODA DECIDE COM A COTA** — o motor fundido: com o invariante da luz, as portas da pilha
> como filhos e o combustível cobrindo o peso, o laço ecoa ou cala honestamente (o terminal, com o
> invariante intacto). A fome é impossível: cada passo consome pelo menos 1 de peso.

```lean
theorem a_poda_decide_com_a_cota {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool)
      (pilha : List (Espectro2 n × List (Literal n))) (res : Option (Fin n → Bool)) (S' : Espectro2 n),
      x = ressurreicaoConstrutiva S →
      EstadoDaLuzComPoda φ S x pilha →
      (∀ e ∈ pilha, ∀ d ∈ e.2, d ∈ filhosDaPoda φ e.1) →
      pesoDaPoda φ S + pesoDaPilha φ pilha ≤ fuel →
      lacoComPodaDefinitiva φ fuel S x pilha = (res, S') →
      res.isSome = true ∨
      (∃ (S₀ : Espectro2 n) (pilha₀ : List (Espectro2 n × List (Literal n))) (C : Clausula n),
        EstadoDaLuzComPoda φ S₀ (ressurreicaoConstrutiva S₀) pilha₀ ∧ C ∈ φ ∧
        satisfeita C (descerGenerico passoFiel φ S₀ φ.length ([], ressurreicaoConstrutiva S₀)).2
          = false ∧
        limpasDe φ S₀ C = [] ∧ revisar φ pilha₀ = none) := …
```

**theorem** `TGLExt.ACotaDaPoda.a_poda_definitiva_decide_sat` (proof elided · prova elidida)

> ★★★ **A PODA DEFINITIVA DECIDE SAT COM A COTA**: com a luz na fórmula e o combustível cobrindo o
> peso da árvore do fecho, o processo com a poda definitiva ECOA. A fome é impossível (a cota), o terminal
> é impossível (o bootstrap) — resta o eco. A completude do contorno e a completude da contagem, fechadas
> juntas.

```lean
theorem a_poda_definitiva_decide_sat {n : ℕ} (φ : CNF n) (hSAT : SAT φ) (fuel : ℕ)
    (hcomb : pesoDaPoda φ (fechoDoCampo φ (n + 2) []) ≤ fuel) :
    (processoComPodaDefinitivo φ fuel (fun _ => false)).1.isSome = true := …
```

**def** `TGLExt.ACotaDaPoda.clausulaMax`

> [DEF] A cláusula máxima da fórmula.

```lean
def clausulaMax {n : ℕ} (φ : CNF n) : ℕ := φ.foldr (fun C acc => max C.length acc) 0
```

**theorem** `TGLExt.ACotaDaPoda.clausulaMax_cons` (proof elided · prova elidida)

> A cláusula máxima na cons.

```lean
theorem clausulaMax_cons {n : ℕ} (C₀ : Clausula n) (cs : CNF n) :
    clausulaMax (C₀ :: cs) = max C₀.length (clausulaMax cs) := …
```

**theorem** `TGLExt.ACotaDaPoda.clausulaMax_ge` (proof elided · prova elidida)

> A cláusula da fórmula não passa da máxima.

```lean
theorem clausulaMax_ge {n : ℕ} (φ : CNF n) (C : Clausula n) (hC : C ∈ φ) :
    C.length ≤ clausulaMax φ := …
```

**theorem** `TGLExt.ACotaDaPoda.filhosDaPoda_length` (proof elided · prova elidida)

> O número de filhos não passa da cláusula máxima.

```lean
theorem filhosDaPoda_length {n : ℕ} (φ : CNF n) (S : Espectro2 n) :
    (filhosDaPoda φ S).length ≤ clausulaMax φ := …
```

**theorem** `TGLExt.ACotaDaPoda.pesoDosFilhos_le_mul` (proof elided · prova elidida)

> A soma dos filhos limitada pela cota uniforme vezes o comprimento.

```lean
theorem pesoDosFilhos_le_mul {n : ℕ} (φ : CNF n) (S : Espectro2 n) (D : List (Literal n)) (X : ℕ)
    (h : ∀ l ∈ D, pesoDaPoda φ (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) ≤ X) :
    pesoDosFilhos φ S D ≤ D.length * X := …
```

**theorem** `TGLExt.ACotaDaPoda.a_cota_da_poda_e_exponencial` (proof elided · prova elidida)

> ★★ **A FORMA FECHADA**: o peso da árvore não passa de (a cláusula máxima + 1) elevado à profundidade
> restante + 1 — exponencial no pior caso. Não é cota polinomial: o que está provado é que a poda definitiva decide dentro desta cota. (Indução forte na medida do
> escalonado.)

```lean
theorem a_cota_da_poda_e_exponencial {n : ℕ} (φ : CNF n) :
    ∀ (m : ℕ) (S : Espectro2 n), (n + 1) - (oEscalonado S).length = m →
      pesoDaPoda φ S ≤ (clausulaMax φ + 1) ^ (m + 1) := …
```

**theorem** `TGLExt.ACotaDaPoda.a_cota_da_poda_fechada` (proof elided · prova elidida)

> A forma fechada no ponto: a cota em função do espectro.

```lean
theorem a_cota_da_poda_fechada {n : ℕ} (φ : CNF n) (S : Espectro2 n) :
    pesoDaPoda φ S ≤ (clausulaMax φ + 1) ^ ((n + 1) - (oEscalonado S).length + 1) := …
```

**theorem** `TGLExt.ACotaDaPoda.a_medida_a_cota_basta_na_testemunha` (proof elided · prova elidida)

> ★★ **A MEDIDA DA COTA NA TESTEMUNHA**: a árvore da testemunha do ciclo pesa 2 — e dentro do peso a
> poda definitiva cala (o silêncio honesto). Onde o laço velho girava para sempre, a poda definitiva
> decide com a cota exata.

```lean
theorem a_medida_a_cota_basta_na_testemunha :
    (processoComPodaDefinitivo phiCicloDaPoda 2 (fun _ => false)).1 = none := …
```

**theorem** `TGLExt.ACotaDaPoda.a_medida_a_cota_basta_nos_muros` (proof elided · prova elidida)

> ★★ **A MEDIDA DA COTA NOS MUROS**: os três muros e a sanidade ecoam dentro das suas cotas exatas
> (os pesos medidos: 6 na armadilha, 3 no contraexemplo, 4 na parede, 2 na fofa e 1 na cadeia).

```lean
theorem a_medida_a_cota_basta_nos_muros :
    (processoComPodaDefinitivo phiTrap 6 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaDefinitivo phiCE 3 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaDefinitivo phiFofa2 4 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaDefinitivo phiFofa 2 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaDefinitivo phiCadeia 1 (fun _ => false)).1.isSome = true := …
```

### `TGLExt.ADescidaDaTensaoMinima` · v416 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ADescidaDaTensaoMinima.lean)

> # A descida da tensão mínima
>
> A definição da descida estrita do custo ao longo do processo da tensão mínima, como hipótese nomeada.

**abbrev** `TGLExt.ADescidaDaTensaoMinima.oCustoDoPocoDecresce`

> [DEF] **A hipótese da descida estrita**: com a cláusula morta presente, o custo do ponto
> ressurreto do espectro acrescentado (o poço novo) é estritamente menor que o custo do poço. É hipótese nomeada: a pedra `ARefutacaoDaDescidaEstrita` mede três fórmulas em que ela é falsa.

```lean
abbrev oCustoDoPocoDecresce (n : ℕ) (φ : CNF n) : Prop :=
  ∀ (S : Espectro2 n) (w : Fin n → Bool) (C : Clausula n) (l : Literal n),
    serveEspectro2 w S = true → satisfeita C w = false → C ∈ φ → l ∈ C →
    retornoUtil S l = true → condenadaNoCampo φ S l = false →
    literalDoRetornoMinimo φ S C = some l →
    custoCNF φ (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))
      < custoCNF φ w
```

### `TGLExt.AMaquinaDoEscalonado` · v416 · 30 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMaquinaDoEscalonado.lean)

> # A máquina do escalonado
>
> A escalonadora como máquina de Turing de várias pilhas (TM2) concreta: lê o espectro codificado na fita e devolve os pivôs. As medidas conferem, por execução, que a saída é o escalonado do solver sobre GF(2) numa bateria de entradas.

**inductive** `TGLExt.AMaquinaDoEscalonado.SimboloE`

> O alfabeto do escalonado: os dois bits da máscara, os dois símbolos do valor, o separador, o
> terminador e o tick do unário.

```lean
inductive SimboloE where
  | b0 | b1 | v0 | v1 | sep | fim | tick
  deriving DecidableEq, Fintype
```

**def** `TGLExt.AMaquinaDoEscalonado.codificaMascara`

> [DEF] A máscara na fita: os bits em ordem (a posição i é a i-ésima célula).

```lean
def codificaMascara {n : ℕ} (a : Fin n → Bool) : List SimboloE :=
  (List.finRange n).map (fun i => if a i then SimboloE.b1 else SimboloE.b0)
```

**def** `TGLExt.AMaquinaDoEscalonado.simboloDeValor`

> [DEF] O valor na fita: o símbolo próprio.

```lean
def simboloDeValor (b : Bool) : SimboloE := if b then SimboloE.v1 else SimboloE.v0
```

**def** `TGLExt.AMaquinaDoEscalonado.codificaEquacao`

> [DEF] A equação na fita: a máscara, o valor, o separador.

```lean
def codificaEquacao {n : ℕ} (e : (Fin n → Bool) × ZMod 2) : List SimboloE :=
  codificaMascara e.1 ++ [simboloDeValor (e.2 = 1), SimboloE.sep]
```

**def** `TGLExt.AMaquinaDoEscalonado.codificaEspectro`

> [DEF] O espectro na fita: as equações em sequência, fechadas pelo terminador.

```lean
def codificaEspectro {n : ℕ} (S : Espectro2 n) : List SimboloE :=
  S.flatMap codificaEquacao ++ [SimboloE.fim]
```

**def** `TGLExt.AMaquinaDoEscalonado.codificaPosicao`

> [DEF] A posição de pivô na pilha: o índice em unário.

```lean
def codificaPosicao {n : ℕ} (i : Fin n) : List SimboloE := List.replicate i.val SimboloE.tick
```

**def** `TGLExt.AMaquinaDoEscalonado.simboloDeBit`

> [DEF] O bit como símbolo da máscara.

```lean
def simboloDeBit (b : Bool) : SimboloE := if b then SimboloE.b1 else SimboloE.b0
```

**def** `TGLExt.AMaquinaDoEscalonado.pivNaPilha`

> [DEF] O pivô na pilha: o valor, a máscara (ordem original no topo da célula), a posição, o
> separador — o layout estável lido do topo nesta ordem.

```lean
def pivNaPilha {n : ℕ} (p : (Fin n → Bool) × ZMod 2) (q : Fin n) : List SimboloE :=
  simboloDeValor (p.2 = 1) :: codificaMascara p.1 ++ codificaPosicao q ++ [SimboloE.sep]
```

**def** `TGLExt.AMaquinaDoEscalonado.decodificaPivotsAux`

> [DEF] A decodificação dos pivôs anotados (a correção consome): sem as posições, a lista de
> equações.

```lean
def decodificaPivotsAux {n : ℕ} : ℕ → List SimboloE → Espectro2 n
  | 0, _ => []
  | _ + 1, [] => []
  | k + 1, s :: resto =>
    let v : ZMod 2 := if s = SimboloE.v1 then 1 else 0
    let mascara : Fin n → Bool := fun j => resto[j.val]? = some SimboloE.b1
    let apos := resto.drop n
    let depois := (apos.dropWhile (fun t => t = SimboloE.tick)).drop 1
    (mascara, v) :: decodificaPivotsAux k depois
```

**def** `TGLExt.AMaquinaDoEscalonado.decodificaPivots`

> [DEF] A decodificação com o combustível do comprimento.

```lean
def decodificaPivots {n : ℕ} (l : List SimboloE) : Espectro2 n := decodificaPivotsAux l.length l
```

**inductive** `TGLExt.AMaquinaDoEscalonado.PVE`

> As pilhas da escalonadora.

```lean
inductive PVE where
  | entrada | saida | trabalho | auxMask | auxVal | pivots | auxPivots | conta | auxQ | posQ | auxQ2
  | ticksBuf | pivM | pivV | auxPivM | maskRed | auxM2 | valRed
  deriving DecidableEq, Fintype
```

**inductive** `TGLExt.AMaquinaDoEscalonado.FaseE`

> As fases da escalonadora.

```lean
inductive FaseE where
  | leEquacao | restauraTrab | lePivo | restauraPivM | testaBit | restauraTesta | xorMascara | restauraXor
  | pulaPivo | proximoPivo | decidePivo | restauraDecide | inserePivo | restauraInsere | restauraAuxM
  | leTransforma | refillQ | refillQ2 | testaBitTransforma | restauraTesta2 | xorTransforma | restauraXor2
  | restauraAuxM2 | refillAuxM | refillAuxM2 | pulaTransforma | pulaTransformaMask
  | pulaTransformaValor | proximoTransforma | insereFinal | drenaInsereFinal | transferePivots | descarta | finaliza
  | transfereSaida
  deriving DecidableEq, Fintype
```

**structure** `TGLExt.AMaquinaDoEscalonado.EstadoE`

> O estado interno: a fase, o símbolo lido, e o flag do bit testado.

```lean
structure EstadoE where
  fase : FaseE
  achou : Option SimboloE
  bitT : Bool
  xored : Bool
  deriving DecidableEq, Fintype
```

**def** `TGLExt.AMaquinaDoEscalonado.aEscalonadora`

> [DEF] **A ESCALONADORA** (TM2): a máquina do escalonado na língua padrão, pelos layouts alternados.

```lean
def aEscalonadora : Turing.FinTM2 where …
```

**def** `TGLExt.AMaquinaDoEscalonado.correrE`

> [DEF] O corredor: itera o passo até parar.

```lean
def correrE (tm : Turing.FinTM2) : tm.Cfg → ℕ → Option tm.Cfg
  | cfg, 0 => some cfg
  | cfg, k + 1 => match Turing.FinTM2.step tm cfg with
    | none => some cfg
    | some c' => correrE tm c' k
```

**def** `TGLExt.AMaquinaDoEscalonado.oEscalonadaMaquina`

> [DEF] O veredito da escalonadora: a pilha da saída da configuração parada.

```lean
def oEscalonadaMaquina (entrada : List SimboloE) (fuel : ℕ) : Option (List SimboloE) :=
  (correrE aEscalonadora (Turing.initList aEscalonadora entrada) fuel).map (fun c => c.stk PVE.saida)
```

**def** `TGLExt.AMaquinaDoEscalonado.e0_bat`

> Os espectros da bateria da passagem: a redução, o descarte, a transformação.

```lean
def e0_bat : Fin 2 → Bool := fun j => decide (j = (0 : Fin 2))
```

**def** `TGLExt.AMaquinaDoEscalonado.e01_bat`

```lean
def e01_bat : Fin 2 → Bool := fun j => (decide (j = (0 : Fin 2)) || decide (j = (1 : Fin 2)))
```

**def** `TGLExt.AMaquinaDoEscalonado.specRed`

```lean
def specRed : Espectro2 2 := [(e0_bat, 1), (e01_bat, 1)]
```

**def** `TGLExt.AMaquinaDoEscalonado.specDesc`

```lean
def specDesc : Espectro2 2 := [(e0_bat, 1), (e0_bat, 1)]
```

**def** `TGLExt.AMaquinaDoEscalonado.specTransf`

```lean
def specTransf : Espectro2 2 := [(e01_bat, 1), (e0_bat, 1)]
```

**def** `TGLExt.AMaquinaDoEscalonado.e1_bat`

> Os espectros do caminho sem xor: processar x₁=1 com o pivô {x₀,x₁} presente tem o bit apagado na posição do pivô — a remontagem sem xor.

```lean
def e1_bat : Fin 2 → Bool := fun j => decide (j = (1 : Fin 2))
```

**def** `TGLExt.AMaquinaDoEscalonado.specSemXor`

```lean
def specSemXor : Espectro2 2 := [(e01_bat, 1), (e1_bat, 1)]
```

**def** `TGLExt.AMaquinaDoEscalonado.specSemXor3`

```lean
def specSemXor3 : Espectro2 2 := [(e01_bat, 1), (e1_bat, 1), (e0_bat, 1)]
```

**theorem** `TGLExt.AMaquinaDoEscalonado.a_medida_a_escalonadora_decide` (proof elided · prova elidida)

> ★★ **A MEDIDA: A ESCALONADORA DECIDE** — a máquina executada por `decide` bate com o `oEscalonado`
> do solver GF(2), em toda a bateria: o trivial, a equação única, a redução, o descarte da redundante, e
> a transformação com o xor.

```lean
theorem a_medida_a_escalonadora_decide :
    (oEscalonadaMaquina (codificaEspectro ([] : Espectro2 1)) 400).map decodificaPivots
      = some ([] : Espectro2 1)
    ∧ (oEscalonadaMaquina (codificaEspectro ([(fun j => decide (j = (0 : Fin 1)), 1)] : Espectro2 1))
        1500).map decodificaPivots
      = some ([(fun j => decide (j = (0 : Fin 1)), 1)] : Espectro2 1)
    ∧ (oEscalonadaMaquina (codificaEspectro specRed) 4000).map decodificaPivots
      = some (oEscalonado specRed)
    ∧ (oEscalonadaMaquina (codificaEspectro specDesc) 4000).map decodificaPivots
      = some (oEscalonado specDesc)
    ∧ (oEscalonadaMaquina (codificaEspectro specTransf) 4000).map decodificaPivots
      = some (oEscalonado specTransf) := …
```

**theorem** `TGLExt.AMaquinaDoEscalonado.a_medida_a_escalonadora_decide_semxor` (proof elided · prova elidida)

> ★★ **A MEDIDA DO CAMINHO SEM XOR**: a máquina bate com o `oEscalonado` na remontagem do pivô sem redução, com a máscara viva.

```lean
theorem a_medida_a_escalonadora_decide_semxor :
    (oEscalonadaMaquina (codificaEspectro specSemXor) 8000).map decodificaPivots
      = some (oEscalonado specSemXor)
    ∧ (oEscalonadaMaquina (codificaEspectro specSemXor3) 12000).map decodificaPivots
      = some (oEscalonado specSemXor3) := …
```

**def** `TGLExt.AMaquinaDoEscalonado.e2_pos`

> A máscara `{x₂}` e a máscara `{x₀,x₂}`: a segunda equação reduz ao pivô zero e obriga a
> remontagem do pivô de índice 2 com os seus DOIS ticks.

```lean
def e2_pos : Fin 3 → Bool := fun j => decide (j = 2)
```

**def** `TGLExt.AMaquinaDoEscalonado.e02_pos`

```lean
def e02_pos : Fin 3 → Bool := fun j => decide (j = 0) || decide (j = 2)
```

**def** `TGLExt.AMaquinaDoEscalonado.specPos2`

```lean
def specPos2 : Espectro2 3 := [(e2_pos, 1), (e02_pos, 1)]
```

**theorem** `TGLExt.AMaquinaDoEscalonado.a_medida_a_transforma_preserva_dois_ticks` (proof elided · prova elidida)

> ★★ **A MEDIDA DA POSIÇÃO INTEIRA**: a fita final contém os dois ticks do
> pivô `{x₂}`, não apenas as equações certas com a posição perdida.

```lean
theorem a_medida_a_transforma_preserva_dois_ticks :
    oEscalonadaMaquina (codificaEspectro specPos2) 20000 =
      some [SimboloE.v0, SimboloE.b1, SimboloE.b0, SimboloE.b0, SimboloE.sep,
        SimboloE.v1, SimboloE.b0, SimboloE.b0, SimboloE.b1,
        SimboloE.tick, SimboloE.tick, SimboloE.sep]
    ∧ (oEscalonadaMaquina (codificaEspectro specPos2) 20000).map decodificaPivots =
      some (oEscalonado specPos2) := …
```

### `TGLExt.AProdutorIALD` · v416 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AProdutorIALD.lean)

> # O produtor efetivo
>
> Um produtor e um decisor computáveis, sem testemunha na entrada, corretos para toda fórmula: `decisorIALD φ = true ↔ SATcru φ`. O combustível é o da cota do livro, exponencial; não há cota polinomial aqui.

**def** `TGLExt.AProdutorIALD.combustivelIALD`

```lean
def combustivelIALD (φf : FormulaCrua) : ℕ :=
  2 * aCotaDoLivro (nomesDaFita φf) + 1
```

**def** `TGLExt.AProdutorIALD.produtorIALD`

```lean
def produtorIALD (φf : FormulaCrua) : ℕ :=
  if (processoComLivro (paraCNF φf) (combustivelIALD φf) (fun _ => false)).1.isSome = true then 2 else 0
```

**def** `TGLExt.AProdutorIALD.decisorIALD`

```lean
def decisorIALD (φf : FormulaCrua) : Bool :=
  decide (2 ≤ produtorIALD φf)
```

**theorem** `TGLExt.AProdutorIALD.produtorIALD_correto` (proof elided · prova elidida)

```lean
theorem produtorIALD_correto (φf : FormulaCrua) :
    2 ≤ produtorIALD φf ↔ SATcru φf := …
```

**theorem** `TGLExt.AProdutorIALD.decisorIALD_correto` (proof elided · prova elidida)

```lean
theorem decisorIALD_correto (φf : FormulaCrua) :
    decisorIALD φf = true ↔ SATcru φf := …
```

### `TGLExt.ARefutacaoDaDescidaEstrita` · v416 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ARefutacaoDaDescidaEstrita.lean)

> # A refutação da descida estrita
>
> A descida estrita do custo é falsa: há contraexemplos com as hipóteses satisfeitas em que o custo empata, em que o custo sobe, e no passo real do processo a partir do campo inicial. Nos contraexemplos a fórmula é satisfatível.

**def** `TGLExt.ARefutacaoDaDescidaEstrita.phiDescidaEmpate`

> [MEDIDA] `x₀ ∧ (¬x₀ ∨ x₁)`: no poço `(false,false)`, só a primeira cláusula morre; depois de
> registrar `x₀ = true`, o ponto construído `(true,false)` só serve a primeira.

```lean
def phiDescidaEmpate : CNF 2 :=
  [[⟨0, true⟩], [⟨0, false⟩, ⟨1, true⟩]]
```

**def** `TGLExt.ARefutacaoDaDescidaEstrita.phiDescidaSobe`

> [MEDIDA] `x₀ ∧ (¬x₀ ∨ x₁) ∧ (¬x₀ ∨ x₂)`: registrar `x₀ = true` repara a primeira cláusula, mas
> mata as duas cláusulas que o poço todo `false` satisfazia.

```lean
def phiDescidaSobe : CNF 3 :=
  [[⟨0, true⟩], [⟨0, false⟩, ⟨1, true⟩], [⟨0, false⟩, ⟨2, true⟩]]
```

**theorem** `TGLExt.ARefutacaoDaDescidaEstrita.a_medida_as_hipoteses_da_descida_valem_no_empate` (proof elided · prova elidida)

> ★ Todas as hipóteses da descida valem no caso de empate.

```lean
theorem a_medida_as_hipoteses_da_descida_valem_no_empate :
    serveEspectro2 (fun _ => false) ([] : Espectro2 2) = true ∧
    satisfeita ([⟨0, true⟩] : Clausula 2) (fun _ => false) = false ∧
    ([⟨0, true⟩] : Clausula 2) ∈ phiDescidaEmpate ∧
    (⟨0, true⟩ : Literal 2) ∈ ([⟨0, true⟩] : Clausula 2) ∧
    retornoUtil ([] : Espectro2 2) ⟨0, true⟩ = true ∧
    condenadaNoCampo phiDescidaEmpate [] ⟨0, true⟩ = false ∧
    literalDoRetornoMinimo phiDescidaEmpate [] [⟨0, true⟩] = some ⟨0, true⟩ := …
```

**theorem** `TGLExt.ARefutacaoDaDescidaEstrita.a_medida_o_custo_do_poco_empata` (proof elided · prova elidida)

> ★ A medida do empate: ressurgir depois do mínimo não reduz o custo (`1 → 1`).

```lean
theorem a_medida_o_custo_do_poco_empata :
    custoCNF phiDescidaEmpate
        (ressurreicaoConstrutiva ([] ++ [(mascaraDeLiteral (⟨0, true⟩ : Literal 2),
          valorDeLiteral (⟨0, true⟩ : Literal 2))])) = 1 ∧
    custoCNF phiDescidaEmpate (fun _ => false) = 1 := …
```

**theorem** `TGLExt.ARefutacaoDaDescidaEstrita.a_descida_estrita_e_falsa_no_empate` (proof elided · prova elidida)

> ★★ A hipótese da descida estrita é FALSA já no caso de empate.

```lean
theorem a_descida_estrita_e_falsa_no_empate :
    ¬ oCustoDoPocoDecresce 2 phiDescidaEmpate := …
```

**theorem** `TGLExt.ARefutacaoDaDescidaEstrita.a_medida_as_hipoteses_da_descida_valem_na_subida` (proof elided · prova elidida)

> ★ Todas as hipóteses da descida valem no caso em que o custo sobe.

```lean
theorem a_medida_as_hipoteses_da_descida_valem_na_subida :
    serveEspectro2 (fun _ => false) ([] : Espectro2 3) = true ∧
    satisfeita ([⟨0, true⟩] : Clausula 3) (fun _ => false) = false ∧
    ([⟨0, true⟩] : Clausula 3) ∈ phiDescidaSobe ∧
    (⟨0, true⟩ : Literal 3) ∈ ([⟨0, true⟩] : Clausula 3) ∧
    retornoUtil ([] : Espectro2 3) ⟨0, true⟩ = true ∧
    condenadaNoCampo phiDescidaSobe [] ⟨0, true⟩ = false ∧
    literalDoRetornoMinimo phiDescidaSobe [] [⟨0, true⟩] = some ⟨0, true⟩ := …
```

**theorem** `TGLExt.ARefutacaoDaDescidaEstrita.a_medida_o_custo_do_poco_sobe` (proof elided · prova elidida)

> ★★ A medida da subida: a morte removida não compensa as duas mortes novas (`1 → 2`). Logo até a
> monotonicidade não estrita `custo novo ≤ custo velho` é falsa.

```lean
theorem a_medida_o_custo_do_poco_sobe :
    custoCNF phiDescidaSobe
        (ressurreicaoConstrutiva ([] ++ [(mascaraDeLiteral (⟨0, true⟩ : Literal 3),
          valorDeLiteral (⟨0, true⟩ : Literal 3))])) = 2 ∧
    custoCNF phiDescidaSobe (fun _ => false) = 1 := …
```

**theorem** `TGLExt.ARefutacaoDaDescidaEstrita.a_descida_estrita_e_falsa_na_subida` (proof elided · prova elidida)

> ★★ A descida estrita também é falsa no caso de subida.

```lean
theorem a_descida_estrita_e_falsa_na_subida :
    ¬ oCustoDoPocoDecresce 3 phiDescidaSobe := …
```

**theorem** `TGLExt.ARefutacaoDaDescidaEstrita.a_medida_os_contraexemplos_tem_luz` (proof elided · prova elidida)

> ★ Os dois contraexemplos têm luz servida no espectro inicial: a atribuição toda `true` satisfaz
> as fórmulas. Portanto a descida continua falsa mesmo sob a hipótese adicional de existência de luz.

```lean
theorem a_medida_os_contraexemplos_tem_luz :
    (∃ y : Fin 2 → Bool, custoCNF phiDescidaEmpate y = 0 ∧
      serveEspectro2 y ([] : Espectro2 2) = true) ∧
    (∃ y : Fin 3 → Bool, custoCNF phiDescidaSobe y = 0 ∧
      serveEspectro2 y ([] : Espectro2 3) = true) := …
```

**def** `TGLExt.ARefutacaoDaDescidaEstrita.phiDescidaProcesso`

> [MEDIDA] O contraexemplo alcançável pelo processo real, sem cláusulas unitárias:
> `(x₀∨x₁) ∧ (¬x₀∨x₂) ∧ (¬x₀∨x₃) ∧ (¬x₁∨x₂) ∧ (¬x₁∨x₃)`. Os dois retornos têm custo 2;
> o empate escolhe o primeiro, `x₀`.

```lean
def phiDescidaProcesso : CNF 4 :=
  [[⟨0, true⟩, ⟨1, true⟩],
   [⟨0, false⟩, ⟨2, true⟩],
   [⟨0, false⟩, ⟨3, true⟩],
   [⟨1, false⟩, ⟨2, true⟩],
   [⟨1, false⟩, ⟨3, true⟩]]
```

**def** `TGLExt.ARefutacaoDaDescidaEstrita.pocoRealDaDescida`

> O poço que a primeira descida fiel efetivamente entrega ao laço da tensão mínima.

```lean
def pocoRealDaDescida : Fin 4 → Bool :=
  (descerGenerico passoFiel phiDescidaProcesso [] phiDescidaProcesso.length
    ([], fun _ => false)).2
```

**theorem** `TGLExt.ARefutacaoDaDescidaEstrita.a_medida_o_campo_inicial_do_processo_e_vazio` (proof elided · prova elidida)

> ★ Não há leitura forçada inicial: o fecho do campo permanece vazio. Logo o espectro do
> contraexemplo é exatamente o espectro inicial de `processoDaTensaoMinima`.

```lean
theorem a_medida_o_campo_inicial_do_processo_e_vazio :
    fechoDoCampo phiDescidaProcesso (4 + 2) [] = [] := …
```

**theorem** `TGLExt.ARefutacaoDaDescidaEstrita.a_medida_o_poco_real_e_o_ponto_todo_falso` (proof elided · prova elidida)

> ★ A primeira descida fiel real termina no ponto todo `false`: ela move `x₀` e volta, parando
> quando a sombra da primeira cláusula já foi lida.

```lean
theorem a_medida_o_poco_real_e_o_ponto_todo_falso :
    pocoRealDaDescida = (fun _ => false) := …
```

**theorem** `TGLExt.ARefutacaoDaDescidaEstrita.a_medida_as_hipoteses_valem_no_poco_real` (proof elided · prova elidida)

> ★ Todas as hipóteses da descida valem no poço entregue pela descida fiel real.

```lean
theorem a_medida_as_hipoteses_valem_no_poco_real :
    serveEspectro2 pocoRealDaDescida ([] : Espectro2 4) = true ∧
    satisfeita ([⟨0, true⟩, ⟨1, true⟩] : Clausula 4) pocoRealDaDescida = false ∧
    ([⟨0, true⟩, ⟨1, true⟩] : Clausula 4) ∈ phiDescidaProcesso ∧
    (⟨0, true⟩ : Literal 4) ∈ ([⟨0, true⟩, ⟨1, true⟩] : Clausula 4) ∧
    retornoUtil ([] : Espectro2 4) ⟨0, true⟩ = true ∧
    condenadaNoCampo phiDescidaProcesso [] ⟨0, true⟩ = false ∧
    literalDoRetornoMinimo phiDescidaProcesso [] [⟨0, true⟩, ⟨1, true⟩] = some ⟨0, true⟩ := …
```

**theorem** `TGLExt.ARefutacaoDaDescidaEstrita.a_medida_o_custo_sobe_no_passo_real` (proof elided · prova elidida)

> ★★ A subida acontece no passo real: o poço fiel tem custo 1; depois de registrar o mínimo, o
> ponto ressurreto tem custo 2.

```lean
theorem a_medida_o_custo_sobe_no_passo_real :
    custoCNF phiDescidaProcesso
        (ressurreicaoConstrutiva ([] ++ [(mascaraDeLiteral (⟨0, true⟩ : Literal 4),
          valorDeLiteral (⟨0, true⟩ : Literal 4))])) = 2 ∧
    custoCNF phiDescidaProcesso pocoRealDaDescida = 1 := …
```

**theorem** `TGLExt.ARefutacaoDaDescidaEstrita.a_descida_estrita_e_falsa_no_passo_real` (proof elided · prova elidida)

> ★★ A forma forte da descida é refutada mesmo restringindo `S` ao espectro inicial real e `w`
> ao poço entregue pela descida fiel.

```lean
theorem a_descida_estrita_e_falsa_no_passo_real :
    ¬ oCustoDoPocoDecresce 4 phiDescidaProcesso := …
```

**theorem** `TGLExt.ARefutacaoDaDescidaEstrita.a_medida_a_luz_sobrevive_a_subida_do_custo` (proof elided · prova elidida)

> ★ A subida do custo não mata toda luz: a atribuição toda `true` é luz antes e depois do registro
> de `x₀`. A preservação da luz e a descida do custo são propriedades distintas; a primeira pode valer
> nesta instância enquanto a segunda falha.

```lean
theorem a_medida_a_luz_sobrevive_a_subida_do_custo :
    (∃ y : Fin 4 → Bool, custoCNF phiDescidaProcesso y = 0 ∧
      serveEspectro2 y ([] : Espectro2 4) = true) ∧
    (∃ y : Fin 4 → Bool, custoCNF phiDescidaProcesso y = 0 ∧
      serveEspectro2 y ([] ++ [(mascaraDeLiteral (⟨0, true⟩ : Literal 4),
        valorDeLiteral (⟨0, true⟩ : Literal 4))]) = true) := …
```

### `TGLExt.AReleituraDoMerge` · v416 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AReleituraDoMerge.lean)

> # A releitura da identidade na eliminação
>
> Quando as duas ramificações do resumo são iguais, a eliminação fica com uma só (`mergeIALD`); `solveIALD` decide a satisfatibilidade e coincide com `solve`. Não dá cota polinomial para ramificações distintas.

**instance** `(instance)`

```lean
local instance {n : ℕ} : DecidableEq (Literal n) := fun a b => by
  cases a with | mk i s =>
    cases b with | mk j t =>
      exact decidable_of_iff (i = j ∧ s = t) (by simp)
```

**def** `TGLExt.AReleituraDoMerge.mergeIALD`

```lean
def mergeIALD {n : ℕ} (s : Summary n) : CNF n :=
  if s.1 = s.2 then s.1 else merge s
```

**def** `TGLExt.AReleituraDoMerge.eliminateIALD`

```lean
def eliminateIALD {n : ℕ} (f : CNF (n+1)) : CNF n :=
  mergeIALD (summarize f)
```

**def** `TGLExt.AReleituraDoMerge.solveIALD`

```lean
def solveIALD : (n : ℕ) → CNF n → Bool
  | 0, f => passes f Fin.elim0
  | n+1, f => solveIALD n (eliminateIALD f)
```

**theorem** `TGLExt.AReleituraDoMerge.mergeIALD_spec` (proof elided · prova elidida)

```lean
theorem mergeIALD_spec {n : ℕ} (s : Summary n) (x : Fin n → Bool) :
    passes (mergeIALD s) x = Bool.or (passes s.1 x) (passes s.2 x) := …
```

**theorem** `TGLExt.AReleituraDoMerge.eliminateIALD_spec` (proof elided · prova elidida)

```lean
theorem eliminateIALD_spec {n : ℕ} (f : CNF (n+1)) :
    SAT (eliminateIALD f) ↔ SAT f := …
```

**theorem** `TGLExt.AReleituraDoMerge.solveIALD_spec` (proof elided · prova elidida)

```lean
theorem solveIALD_spec (n : ℕ) (f : CNF n) :
    solveIALD n f = true ↔ SAT f := …
```

**theorem** `TGLExt.AReleituraDoMerge.solveIALD_eq_solve` (proof elided · prova elidida)

```lean
theorem solveIALD_eq_solve (n : ℕ) (f : CNF n) :
    solveIALD n f = solve n f := …
```

**theorem** `TGLExt.AReleituraDoMerge.mergeIALD_identico` (proof elided · prova elidida)

```lean
theorem mergeIALD_identico {n : ℕ} (s : Summary n) :
    s.1 = s.2 → mergeIALD s = s.1 := …
```

### `TGLExt.ATetelestaiNaTM2` · v416 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ATetelestaiNaTM2.lean)

> # O leitor na língua clássica
>
> O leitor como função da fórmula crua: `leitorTetelestai` decide SAT (`leitorTetelestai_correto`) e é, como função, o veredito que a fronteira pede à máquina (`leitorTetelestai_eq_decideSAT`). A igualdade é das funções: o módulo não constrói a máquina nem dá a cota do tempo.

**def** `TGLExt.ATetelestaiNaTM2.leitorTetelestai`

```lean
def leitorTetelestai (φf : FormulaCrua) : Bool :=
  solveIALD (nomesDaFita φf) (paraCNF φf)
```

**theorem** `TGLExt.ATetelestaiNaTM2.leitorTetelestai_correto` (proof elided · prova elidida)

```lean
theorem leitorTetelestai_correto (φf : FormulaCrua) :
    leitorTetelestai φf = true ↔ SATcru φf := …
```

**theorem** `TGLExt.ATetelestaiNaTM2.satisfazivel_iff_satcru` (proof elided · prova elidida)

```lean
theorem satisfazivel_iff_satcru (φf : FormulaCrua) :
    satisfazivel φf ↔ SATcru φf := …
```

**theorem** `TGLExt.ATetelestaiNaTM2.leitorTetelestai_eq_decideSAT` (proof elided · prova elidida)

```lean
theorem leitorTetelestai_eq_decideSAT :
    leitorTetelestai = decideSAT := …
```

### `TGLExt.BellBetaClock` · v416 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BellBetaClock.lean)

> # The existing beta clock read in the canonical Bell corner
>
> These identities connect the full formula operator to the normalized Bell
> reading.  The integer budget counts spectral updates.  No operation for
> computing the reading on a TM2, nor a cost bound for that operation, is assumed.

**def** `BellBetaClock.betaBellOperator`

```lean
def betaBellOperator (c : TGLCoupling) (k : ℕ) (φ : CNF n) :
    Matrix BellIndex BellIndex ℂ :=
  bellFormulaOperator φ (tempoPago c k)
```

**def** `BellBetaClock.bellReading`

```lean
def bellReading (c : TGLCoupling) (k : ℕ) (φ : CNF n) : ℝ :=
  (Matrix.trace (bellDensity * betaBellOperator c k φ)).re
```

**theorem** `BellBetaClock.betaBellOperator_eq_normalized` (proof elided · prova elidida)

```lean
theorem betaBellOperator_eq_normalized (c : TGLCoupling) (k : ℕ) (φ : CNF n) :
    betaBellOperator c k φ = ((normalizedSum c k φ : ℝ) : ℂ) • bellDensity := …
```

**theorem** `BellBetaClock.bellReading_eq_normalized` (proof elided · prova elidida)

```lean
theorem bellReading_eq_normalized (c : TGLCoupling) (k : ℕ) (φ : CNF n) :
    bellReading c k φ = normalizedSum c k φ := …
```

**theorem** `BellBetaClock.betaBellOperator_zero` (proof elided · prova elidida)

```lean
theorem betaBellOperator_zero (c : TGLCoupling) (φ : CNF n) :
    betaBellOperator c 0 φ = bellDensity := …
```

**theorem** `BellBetaClock.bellReading_zero` (proof elided · prova elidida)

```lean
theorem bellReading_zero (c : TGLCoupling) (φ : CNF n) : bellReading c 0 φ = 1 := …
```

**theorem** `BellBetaClock.bell_rational_reader_correct` (proof elided · prova elidida)

> The existing finite-precision comparator applies to this Bell reading.

```lean
theorem bell_rational_reader_correct (c : TGLCoupling) (m : ℕ)
    (hm : Real.log 2 / c.beta < (m : ℝ)) (φ : CNF n) (r : ℚ)
    (hr : |(r : ℝ) - bellReading c (clock m n) φ| ≤ 1 / (4 * (2 : ℝ)^n)) :
    normalizedReadBit n r = true ↔ SAT φ := …
```

**theorem** `BellBetaClock.bell_has_short_correct_word` (proof elided · prova elidida)

> This is a representability statement, not an algorithm for producing j.

```lean
theorem bell_has_short_correct_word (c : TGLCoupling) (m : ℕ)
    (hm : Real.log 2 / c.beta < (m : ℝ)) (φ : CNF n) :
    ∃ j : ℕ, j < 2^(n+3) ∧
      |(dyadic n j : ℝ) - bellReading c (clock m n) φ| ≤ 1 / (4 * (2 : ℝ)^n) ∧
      (decide (2 ≤ j) = true ↔ SAT φ) := …
```

**theorem** `BellBetaClock.uniform_bell_clock_and_word` (proof elided · prova elidida)

> One fixed beta slope suffices for all inputs for the spectral clock and
> word size.  This statement deliberately has no TM2 step bound.

```lean
theorem uniform_bell_clock_and_word (c : TGLCoupling) :
    ∃ m : ℕ, ∀ (n : ℕ) (φ : CNF n),
      clock m n ≤ (2*m)*(n+1) ∧
      ∃ j : ℕ, j < 2^(n+3) ∧
        |(dyadic n j : ℝ) - bellReading c (clock m n) φ| ≤ 1 / (4 * (2 : ℝ)^n) ∧
        (decide (2 ≤ j) = true ↔ SAT φ) := …
```

### `TGLExt.BellDiagonalRead` · v416 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BellDiagonalRead.lean)

> Semantic reading identities for the already sealed Bell density. The input
> observable is supplied explicitly. These theorems do not construct a SAT
> oracle, a TM2 implementation, or a bound on evaluating the observable.
> In particular, two correlated faces are not replaced by independent marginals.

**theorem** `TGLExt.BellDiagonalRead.bellDensity_eq_projector` (proof elided · prova elidida)

```lean
theorem bellDensity_eq_projector :
    bellDensity = TGL.GravitonShadow.bellProjector := …
```

**theorem** `TGLExt.BellDiagonalRead.correlated_diagonal_read` (proof elided · prova elidida)

> A joint diagonal observable reads the two correlated entries, not all four
> entries of a product distribution.

```lean
theorem correlated_diagonal_read (F : Fin 2 → Fin 2 → ℂ) :
    Matrix.trace (bellDensity * Matrix.diagonal (fun p : Fin 2 × Fin 2 => F p.1 p.2)) =
      (F 0 0 + F 1 1) / 2 := …
```

**theorem** `TGLExt.BellDiagonalRead.left_diagonal_read` (proof elided · prova elidida)

```lean
theorem left_diagonal_read (f : Fin 2 → ℂ) :
    Matrix.trace (bellDensity * Matrix.diagonal (fun p : Fin 2 × Fin 2 => f p.1)) =
      (f 0 + f 1) / 2 := …
```

**theorem** `TGLExt.BellDiagonalRead.right_diagonal_read` (proof elided · prova elidida)

```lean
theorem right_diagonal_read (f : Fin 2 → ℂ) :
    Matrix.trace (bellDensity * Matrix.diagonal (fun p : Fin 2 × Fin 2 => f p.2)) =
      (f 0 + f 1) / 2 := …
```

**theorem** `TGLExt.BellDiagonalRead.correlated_product_read` (proof elided · prova elidida)

```lean
theorem correlated_product_read (f g : Fin 2 → ℂ) :
    Matrix.trace (bellDensity * Matrix.diagonal (fun p : Fin 2 × Fin 2 => f p.1 * g p.2)) =
      (f 0 * g 0 + f 1 * g 1) / 2 := …
```

**theorem** `TGLExt.BellDiagonalRead.correlated_diagonal_compression` (proof elided · prova elidida)

> Reuses the canonical scalar-corner theorem after identifying the two
> already existing spellings of the same Bell projector.

```lean
theorem correlated_diagonal_compression (F : Fin 2 → Fin 2 → ℂ) :
    bellDensity * Matrix.diagonal (fun p : Fin 2 × Fin 2 => F p.1 p.2) * bellDensity =
      ((F 0 0 + F 1 1) / 2) • bellDensity := …
```

**theorem** `TGLExt.BellDiagonalRead.correlation_preserved_when_reading_one` (proof elided · prova elidida)

> The correlational reading remains the input Bell density when the
> observable has value one on its two correlated entries.

```lean
theorem correlation_preserved_when_reading_one (F : Fin 2 → Fin 2 → ℂ)
    (h00 : F 0 0 = 1) (h11 : F 1 1 = 1) :
    bellDensity * Matrix.diagonal (fun p : Fin 2 × Fin 2 => F p.1 p.2) * bellDensity =
      bellDensity := …
```

**theorem** `TGLExt.BellDiagonalRead.equality_correlation_read` (proof elided · prova elidida)

> Concrete fidelity check: agreement of the two faces reads one. It is not
> the one-half obtained by averaging the same predicate over four independent
> bit pairs. This comparison concerns representations, not a SAT time bound.

```lean
theorem equality_correlation_read :
    Matrix.trace (bellDensity * Matrix.diagonal
      (fun p : Fin 2 × Fin 2 => if p.1 = p.2 then (1 : ℂ) else 0)) = 1 := …
```

**theorem** `TGLExt.BellDiagonalRead.independent_equality_average` (proof elided · prova elidida)

```lean
theorem independent_equality_average :
    (∑ a : Fin 2, ∑ b : Fin 2, (if a = b then (1 : ℂ) else 0)) / 4 = 1 / 2 := …
```

### `TGLExt.BellFormulaInscription` · v416 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BellFormulaInscription.lean)

> # Finite Bell inscription of the formula operator
>
> This is a semantic identity for a rectangular matrix.  The domain retains the
> assignment space and the diagonal retains the formula.  No cost bound for
> constructing, applying, or reading this matrix is asserted.  In particular,
> the finite Bell space is not equipped with a FockCertificate.

**abbrev** `BellFormulaInscription.BellIndex`

```lean
abbrev BellIndex := Fin 2 × Fin 2
```

**def** `BellFormulaInscription.bellInscription`

> The rectangular rank-one inscription |Bell><uniform|.

```lean
def bellInscription : Matrix BellIndex X ℂ :=
  fun p x => bellVec p * star (WithLp.ofLp (uniforme X) x)
```

**def** `BellFormulaInscription.bellInscribedDiagonal`

> The full formula diagonal is transported before compression.

```lean
def bellInscribedDiagonal (w : X → ℂ) : Matrix BellIndex BellIndex ℂ :=
  bellInscription X * Matrix.diagonal w * (bellInscription X).conjTranspose
```

**lemma** `BellFormulaInscription.uniform_coordinate_square` (proof elided · prova elidida)

```lean
lemma uniform_coordinate_square (x : X) :
    star (WithLp.ofLp (uniforme X) x) * WithLp.ofLp (uniforme X) x =
      (Fintype.card X : ℂ)⁻¹ := …
```

**lemma** `BellFormulaInscription.bell_corner_eq_density` (proof elided · prova elidida)

```lean
lemma bell_corner_eq_density : cornerOf bellVec = bellDensity := …
```

**theorem** `BellFormulaInscription.bellInscribedDiagonal_eq_mean_bell` (proof elided · prova elidida)

```lean
theorem bellInscribedDiagonal_eq_mean_bell (w : X → ℂ) :
    bellInscribedDiagonal X w =
      ((∑ x, w x) / (Fintype.card X : ℂ)) • bellDensity := …
```

**def** `BellFormulaInscription.bellLockedOperator`

> The original spectral lock, inscribed on an actual Bell pair.

```lean
def bellLockedOperator (c : X → ℕ) (s : ℝ) : Matrix BellIndex BellIndex ℂ :=
  bellInscribedDiagonal X (fun x => ((Real.exp (-(s * (c x : ℝ)))) : ℂ))
```

**theorem** `BellFormulaInscription.bellLockedOperator_eq_partition` (proof elided · prova elidida)

```lean
theorem bellLockedOperator_eq_partition (c : X → ℕ) (s : ℝ) :
    bellLockedOperator X c s =
      ((particao c s / (Fintype.card X : ℝ) : ℝ) : ℂ) • bellDensity := …
```

**theorem** `BellFormulaInscription.bell_reads_partition` (proof elided · prova elidida)

> Reading the compressed operator on its Bell support returns the same
> normalized partition, with no assumption about a finite Fock certificate.

```lean
theorem bell_reads_partition (c : X → ℕ) (s : ℝ) :
    Matrix.trace (bellDensity * bellLockedOperator X c s) =
      ((particao c s / (Fintype.card X : ℝ) : ℝ) : ℂ) := …
```

**theorem** `BellFormulaInscription.bell_and_fock_read_the_same` (proof elided · prova elidida)

> Agreement of readings is a scalar equality across distinct spaces.
> It does not identify the Bell vector with the Fock vacuum.

```lean
theorem bell_and_fock_read_the_same [Nonempty X]
    {L : TGLExt.ImportedSQ.LightOneParticle}
    (C : TGLExt.ImportedSQ.FockCertificate L) (c : X → ℕ) (s : ℝ) :
    Matrix.trace (bellDensity * bellLockedOperator X c s) =
      TGLExt.TheKeyIsTheReader.reader C (travaInscrita C c s) := …
```

**def** `BellFormulaInscription.bellFormulaOperator`

> The input formula occurs in the operator, not in a choice of Bell vector.

```lean
def bellFormulaOperator {n : ℕ} (φ : CNF n) (s : ℝ) : Matrix BellIndex BellIndex ℂ :=
  bellLockedOperator (Fin n → Bool) (custoCNF φ) s
```

**theorem** `BellFormulaInscription.bellFormulaOperator_eq_partition` (proof elided · prova elidida)

```lean
theorem bellFormulaOperator_eq_partition {n : ℕ} (φ : CNF n) (s : ℝ) :
    bellFormulaOperator φ s =
      ((particao (custoCNF φ) s / (2 : ℝ)^n : ℝ) : ℂ) • bellDensity := …
```

**theorem** `BellFormulaInscription.bellFormulaOperator_zero` (proof elided · prova elidida)

```lean
theorem bellFormulaOperator_zero {n : ℕ} (φ : CNF n) :
    bellFormulaOperator φ 0 = bellDensity := …
```

### `TGLExt.BellIdentityTransport` · v416 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BellIdentityTransport.lean)

> # Identity-preserving diagonal transport
>
> The coordinate (x,x) retains the entire original amplitude at x. Recovery
> and diagonal dynamics are explicit finite operations. Reading a scalar is
> defined separately; no implementation on TM2 or operation count is claimed.
> Only the Fin 2 specialization is identified with the canonical Bell vector.

**def** `BellIdentityTransport.duplicate`

> Uncurrying the existing diagonal matrix preserves each named coordinate.

```lean
def duplicate (v : X → ℂ) : X × X → ℂ :=
  Function.uncurry (Matrix.diagonal v)
```

**theorem** `BellIdentityTransport.duplicate_apply` (proof elided · prova elidida)

```lean
theorem duplicate_apply (v : X → ℂ) (x y : X) :
    duplicate v (x, y) = if x = y then v x else 0 := …
```

**def** `BellIdentityTransport.recover`

```lean
def recover (z : X × X → ℂ) : X → ℂ := fun x => z (x, x)
```

**theorem** `BellIdentityTransport.recover_duplicate` (proof elided · prova elidida)

```lean
@[simp] theorem recover_duplicate (v : X → ℂ) : recover (duplicate v) = v := …
```

**theorem** `BellIdentityTransport.duplicate_injective` (proof elided · prova elidida)

> Reuses the injectivity of the canonical matrix diagonal.

```lean
theorem duplicate_injective : Function.Injective (duplicate : (X → ℂ) → _) := …
```

**def** `BellIdentityTransport.leftWeight`

```lean
def leftWeight (w : X → ℂ) (z : X × X → ℂ) : X × X → ℂ :=
  fun p => w p.1 * z p
```

**theorem** `BellIdentityTransport.duplicate_weight` (proof elided · prova elidida)

```lean
theorem duplicate_weight (w v : X → ℂ) :
    duplicate (fun x => w x * v x) = leftWeight w (duplicate v) := …
```

**theorem** `BellIdentityTransport.duplicate_diagonal_action` (proof elided · prova elidida)

> Transport of the actual matrix-vector diagonal action.

```lean
theorem duplicate_diagonal_action (w v : X → ℂ) :
    duplicate (Matrix.diagonal w *ᵥ v) = leftWeight w (duplicate v) := …
```

**def** `BellIdentityTransport.weightedRead`

> The joint reading uses the full correlated vector.

```lean
def weightedRead (w : X → ℂ) (z : X × X → ℂ) : ℂ :=
  ∑ p, star (z p) * (w p.1 * z p)
```

**theorem** `BellIdentityTransport.weightedRead_duplicate` (proof elided · prova elidida)

```lean
theorem weightedRead_duplicate (w v : X → ℂ) :
    weightedRead w (duplicate v) = ∑ x, star (v x) * (w x * v x) := …
```

**theorem** `BellIdentityTransport.duplicate_preserves_inner` (proof elided · prova elidida)

```lean
theorem duplicate_preserves_inner (u v : X → ℂ) :
    (∑ p, star (duplicate u p) * duplicate v p) = ∑ x, star (u x) * v x := …
```

**def** `BellIdentityTransport.pairedUniform`

> The semantic uniform vector uses the normalization already in the kernel.

```lean
noncomputable def pairedUniform (X : Type) [Fintype X] [DecidableEq X] : X × X → ℂ :=
  duplicate (WithLp.ofLp (uniforme X))
```

**theorem** `BellIdentityTransport.duplicated_uniform_reads_mean` (proof elided · prova elidida)

```lean
theorem duplicated_uniform_reads_mean (w : X → ℂ) :
    weightedRead w (pairedUniform X) = (∑ x, w x) / (Fintype.card X : ℂ) := …
```

**theorem** `BellIdentityTransport.duplicated_uniform_reads_partition` (proof elided · prova elidida)

```lean
theorem duplicated_uniform_reads_partition (c : X → ℕ) (s : ℝ) :
    weightedRead (fun x => ((Real.exp (-(s * (c x : ℝ)))) : ℂ)) (pairedUniform X) =
      ((particao c s / (Fintype.card X : ℝ) : ℝ) : ℂ) := …
```

**theorem** `BellIdentityTransport.duplicated_uniform_fin2_eq_bellVec` (proof elided · prova elidida)

```lean
theorem duplicated_uniform_fin2_eq_bellVec : pairedUniform (Fin 2) = bellVec := …
```

### `TGLExt.BellReadIdentity` · v416 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BellReadIdentity.lean)

> # Correlated identity, beta evolution and the decision reading
>
> The diagonal embedding preserves every input coordinate.  At finite beta time
> the diagonal weights are nonzero, so the transported vector is recoverable.
> The scalar decision reading agrees with the separately proved Bell reading.
> These are semantic equalities; evaluating a global sum is not counted as one
> TM2 instruction. Correctness of a supplied rational approximation is conditional;
> generating it on TM2 remains unimplemented.

**def** `BellReadIdentity.betaWeight`

```lean
def betaWeight (c : TGLCoupling) (k : ℕ) (φ : CNF n) (x : Fin n → Bool) : ℂ :=
  ((1 - c.beta) ^ (k * custoCNF φ x) : ℝ)
```

**theorem** `BellReadIdentity.betaWeight_ne_zero` (proof elided · prova elidida)

```lean
theorem betaWeight_ne_zero (c : TGLCoupling) (k : ℕ) (φ : CNF n) (x : Fin n → Bool) :
    betaWeight c k φ x ≠ 0 := …
```

**def** `BellReadIdentity.betaEvolve`

```lean
def betaEvolve (c : TGLCoupling) (k : ℕ) (φ : CNF n) (v : (Fin n → Bool) → ℂ) :
    ((Fin n → Bool) × (Fin n → Bool)) → ℂ :=
  leftWeight (betaWeight c k φ) (duplicate v)
```

**def** `BellReadIdentity.recoverBeta`

```lean
def recoverBeta (c : TGLCoupling) (k : ℕ) (φ : CNF n)
    (z : ((Fin n → Bool) × (Fin n → Bool)) → ℂ) : (Fin n → Bool) → ℂ :=
  fun x => recover z x / betaWeight c k φ x
```

**theorem** `BellReadIdentity.recover_betaEvolve` (proof elided · prova elidida)

```lean
theorem recover_betaEvolve (c : TGLCoupling) (k : ℕ) (φ : CNF n)
    (v : (Fin n → Bool) → ℂ) : recoverBeta c k φ (betaEvolve c k φ v) = v := …
```

**theorem** `BellReadIdentity.betaEvolve_injective` (proof elided · prova elidida)

```lean
theorem betaEvolve_injective (c : TGLCoupling) (k : ℕ) (φ : CNF n) :
    Function.Injective (betaEvolve c k φ) := …
```

**theorem** `BellReadIdentity.betaWeight_succ` (proof elided · prova elidida)

```lean
theorem betaWeight_succ (c : TGLCoupling) (k : ℕ) (φ : CNF n) (x : Fin n → Bool) :
    betaWeight c (k+1) φ x = betaWeight c 1 φ x * betaWeight c k φ x := …
```

**theorem** `BellReadIdentity.betaEvolve_succ` (proof elided · prova elidida)

```lean
theorem betaEvolve_succ (c : TGLCoupling) (k : ℕ) (φ : CNF n)
    (v : (Fin n → Bool) → ℂ) :
    betaEvolve c (k+1) φ v = leftWeight (betaWeight c 1 φ) (betaEvolve c k φ v) := …
```

**theorem** `BellReadIdentity.correlated_beta_read` (proof elided · prova elidida)

```lean
theorem correlated_beta_read (c : TGLCoupling) (k : ℕ) (φ : CNF n) :
    weightedRead (betaWeight c k φ) (pairedUniform (Fin n → Bool)) =
      ((bellReading c k φ : ℝ) : ℂ) := …
```

**theorem** `BellReadIdentity.correlated_reader_correct` (proof elided · prova elidida)

```lean
theorem correlated_reader_correct (c : TGLCoupling) (m : ℕ)
    (hm : Real.log 2 / c.beta < (m : ℝ)) (φ : CNF n) (r : ℚ)
    (hr : |(r : ℝ) -
      (weightedRead (betaWeight c (clock m n) φ) (pairedUniform (Fin n → Bool))).re| ≤
        1 / (4 * (2 : ℝ)^n)) :
    normalizedReadBit n r = true ↔ SAT φ := …
```

### `TGLExt.BootstrapBetaBridge` · v416 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapBetaBridge.lean)

> Proof-side bridge from the existing beta reading to reachable bootstrap states.
> No new implementation of the real-valued sum is introduced here. The equality
> of readings does not identify a global spectral step with a TM2 transition.

**theorem** `TGLExt.BootstrapReadStep.readable_samePoint_servers` (proof elided · prova elidida)

> The existing transfer theorem gives equality of all readers of the point.

```lean
theorem readable_samePoint_servers {n : ℕ} (S T : Espectro2 n)
    (hS : readableSpectrum S) (hT : readableSpectrum T)
    (hst : mesmoPonto S T = true) (x : Fin n → Bool) :
    serveEspectro2 x S = serveEspectro2 x T := …
```

**theorem** `TGLExt.BootstrapReadStep.samePoint_preserves_beta_read` (proof elided · prova elidida)

> Re-encountering the same point preserves the whole beta-weighted reading,
> not only the bit reconstructed at that point. Beta is fixed across both sides.

```lean
theorem samePoint_preserves_beta_read {n : ℕ} (φ : CNF n)
    (S T : Espectro2 n) (hS : readableSpectrum S) (hT : readableSpectrum T)
    (hst : mesmoPonto S T = true) (β : ℝ) (k : ℕ) :
    (∑ x : Fin n → Bool,
      if serveEspectro2 x S then (1 - β) ^ (k * custoCNF φ x) else 0) =
    ∑ x : Fin n → Bool,
      if serveEspectro2 x T then (1 - β) ^ (k * custoCNF φ x) else 0 := …
```

**theorem** `TGLExt.BootstrapReadStep.reachable_samePoint_preserves_beta_read` (proof elided · prova elidida)

> The invariant applies to actual reached states, without assuming SAT.

```lean
theorem reachable_samePoint_preserves_beta_read {n : ℕ} (φ : CNF n)
    (i j : ℕ) (c d : Config n)
    (hc : readRun φ (initialConfig φ) i = .inl c)
    (hd : readRun φ (initialConfig φ) j = .inl d)
    (hst : mesmoPonto c.esp d.esp = true) (β : ℝ) (k : ℕ) :
    (∑ x : Fin n → Bool,
      if serveEspectro2 x c.esp then (1 - β) ^ (k * custoCNF φ x) else 0) =
    ∑ x : Fin n → Bool,
      if serveEspectro2 x d.esp then (1 - β) ^ (k * custoCNF φ x) else 0 := …
```

**theorem** `TGLExt.BootstrapReadStep.bootstrap_agrees_beta_read` (proof elided · prova elidida)

> The operational bootstrap and the existing global beta reading have the
> same verdict. This theorem makes no claim about the bootstrap stopping at k.

```lean
theorem bootstrap_agrees_beta_read {n : ℕ} (φ : CNF n)
    (β : ℝ) (hβ0 : 0 < β) (hβ1 : β < 1) (k : ℕ)
    (hk : (n : ℝ) * Real.log 2 / β < k) :
    executeBootstrap φ = true ↔
      1 ≤ ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF φ x) := …
```

### `TGLExt.BootstrapBookEncoding` · v416 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapBookEncoding.lean)

> Concrete finite-alphabet serialization of the historical book. The size bound
> counts every record. It does not assume that the number of records is small.

**theorem** `TGLExt.BootstrapTM2Realization.book_entry_predecessor` (proof elided · prova elidida)

> A step retains old records or adds the spectrum at which it was taken.

```lean
theorem book_entry_predecessor {n : ℕ} (φ : CNF n) (c d : Config n)
    (h : readStep φ c = .inl d) (p : Espectro2 n × Literal n)
    (hp : p ∈ d.livro) : p ∈ c.livro ∨ p.1 = c.esp := …
```

**theorem** `TGLExt.BootstrapTM2Realization.reachable_book_frame_length_le_n` (proof elided · prova elidida)

> Every historical spectrum was once current, so its materialized size is
> bounded even when the whole history has no polynomial bound yet.

```lean
theorem reachable_book_frame_length_le_n {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (h : readRun φ (initialConfig φ) k = .inl c) :
    ∀ p ∈ c.livro, p.1.length ≤ n := …
```

**def** `TGLExt.BootstrapTM2Realization.encodeBookRecord`

> A record contains the actual literal, its spectrum and an external frame
> delimiter. Input-dependent data are symbols, not controller states.

```lean
def encodeBookRecord {n : ℕ} (p : Espectro2 n × Literal n) : List CelulaB :=
  celulas (codificaLiteral (p.2.var.val, p.2.pos) ++
    [Simbolo.sep] ++ encodeSpectrum p.1) ++ [CelulaB.fimQuadro]
```

**def** `TGLExt.BootstrapTM2Realization.encodeBook`

```lean
def encodeBook {n : ℕ} (book : List (Espectro2 n × Literal n)) : List CelulaB :=
  book.flatMap encodeBookRecord
```

**theorem** `TGLExt.BootstrapTM2Realization.encodeBookRecord_length` (proof elided · prova elidida)

```lean
theorem encodeBookRecord_length {n : ℕ} (p : Espectro2 n × Literal n) :
    (encodeBookRecord p).length = p.1.length * (n + 2) + p.2.var.val + 3 := …
```

**theorem** `TGLExt.BootstrapTM2Realization.encodeBook_length_bound` (proof elided · prova elidida)

```lean
theorem encodeBook_length_bound {n : ℕ} (book : List (Espectro2 n × Literal n))
    (h : ∀ p ∈ book, p.1.length ≤ n) :
    (encodeBook book).length ≤ book.length * (n * (n + 2) + n + 2) := …
```

**theorem** `TGLExt.BootstrapTM2Realization.reachable_book_encoding_bound` (proof elided · prova elidida)

```lean
theorem reachable_book_encoding_bound {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (h : readRun φ (initialConfig φ) k = .inl c) :
    (encodeBook c.livro).length ≤ c.livro.length * (n * (n + 2) + n + 2) := …
```

### `TGLExt.BootstrapBookShift` · v416 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapBookShift.lean)

> Exact transport of the implemented book key under disjoint coordinate padding.
> The prefix is shared on both sides of the comparison. This is not a claim that
> different prefixes have the same key or that the book has polynomial size.

**theorem** `TGLExt.BootstrapBookShift.conteudoDe_append` (proof elided · prova elidida)

```lean
theorem conteudoDe_append (P Q : Espectro2 m) (j : Fin m) :
    conteudoDe (P ++ Q) j = (conteudoDe P j).or (conteudoDe Q j) := …
```

**theorem** `TGLExt.BootstrapBookShift.conteudoDe_low_shift` (proof elided · prova elidida)

```lean
theorem conteudoDe_low_shift (h : n + 4 ≤ m) (P : Espectro2 m)
    (hP : lowSpectrum P) (i : Fin n) :
    conteudoDe P (shiftFin4 h i) = none := …
```

**theorem** `TGLExt.BootstrapBookShift.conteudoDe_lift` (proof elided · prova elidida)

```lean
theorem conteudoDe_lift (h : n + 4 ≤ m) (S : Espectro2 n) (i : Fin n) :
    conteudoDe (liftSpectrum h S) (shiftFin4 h i) = conteudoDe S i := …
```

**theorem** `TGLExt.BootstrapBookShift.conteudoDe_lift_outside` (proof elided · prova elidida)

```lean
theorem conteudoDe_lift_outside (h : n + 4 ≤ m) (S : Espectro2 n)
    (j : Fin m) (hj : j.val < 4 ∨ n + 4 ≤ j.val) :
    conteudoDe (liftSpectrum h S) j = none := …
```

**theorem** `TGLExt.BootstrapBookShift.conteudoDe_lowPrefix_lift` (proof elided · prova elidida)

```lean
theorem conteudoDe_lowPrefix_lift (h : n + 4 ≤ m) (P : Espectro2 m)
    (S : Espectro2 n) (hP : lowSpectrum P) (i : Fin n) :
    conteudoDe (P ++ liftSpectrum h S) (shiftFin4 h i) = conteudoDe S i := …
```

**theorem** `TGLExt.BootstrapBookShift.conteudoDe_lowPrefix_outside` (proof elided · prova elidida)

```lean
theorem conteudoDe_lowPrefix_outside (h : n + 4 ≤ m) (P : Espectro2 m)
    (S : Espectro2 n) (j : Fin m) (hj : j.val < 4 ∨ n + 4 ≤ j.val) :
    conteudoDe (P ++ liftSpectrum h S) j = conteudoDe P j := …
```

**theorem** `TGLExt.BootstrapBookShift.mesmoPonto_lowPrefix_lift` (proof elided · prova elidida)

```lean
theorem mesmoPonto_lowPrefix_lift (h : n + 4 ≤ m) (P : Espectro2 m)
    (S T : Espectro2 n) (hP : lowSpectrum P) :
    mesmoPonto (P ++ liftSpectrum h S) (P ++ liftSpectrum h T) =
      mesmoPonto S T := …
```

**theorem** `TGLExt.BootstrapBookShift.mesmaLiteral_shift` (proof elided · prova elidida)

```lean
theorem mesmaLiteral_shift (h : n + 4 ≤ m) (l r : Literal n) :
    mesmaLiteral (shiftLiteral4 h l) (shiftLiteral4 h r) = mesmaLiteral l r := …
```

**def** `TGLExt.BootstrapBookShift.liftRecord`

```lean
def liftRecord (h : n + 4 ≤ m) (P : Espectro2 m)
    (r : Espectro2 n × Literal n) : Espectro2 m × Literal m :=
  (P ++ liftSpectrum h r.1, shiftLiteral4 h r.2)
```

**def** `TGLExt.BootstrapBookShift.liftBook`

```lean
def liftBook (h : n + 4 ≤ m) (P : Espectro2 m)
    (B : List (Espectro2 n × Literal n)) : List (Espectro2 m × Literal m) :=
  B.map (liftRecord h P)
```

**theorem** `TGLExt.BootstrapBookShift.tentadaNoPonto_liftBook` (proof elided · prova elidida)

```lean
theorem tentadaNoPonto_liftBook (h : n + 4 ≤ m) (P : Espectro2 m)
    (B : List (Espectro2 n × Literal n)) (S : Espectro2 n) (l : Literal n)
    (hP : lowSpectrum P) :
    tentadaNoPonto (liftBook h P B) (P ++ liftSpectrum h S) (shiftLiteral4 h l) =
      tentadaNoPonto B S l := …
```

**theorem** `TGLExt.BootstrapBookShift.tentadaNoPonto_append_irrelevant` (proof elided · prova elidida)

```lean
theorem tentadaNoPonto_append_irrelevant (B irrelevant : List (Espectro2 m × Literal m))
    (S : Espectro2 m) (l : Literal m)
    (h : ∀ r ∈ irrelevant, (mesmoPonto r.1 S && mesmaLiteral r.2 l) = false) :
    tentadaNoPonto (B ++ irrelevant) S l = tentadaNoPonto B S l := …
```

### `TGLExt.BootstrapCanonicalDescentShift` · v416 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapCanonicalDescentShift.lean)

> Canonical-fuel form of the faithful descent transport.  The large formula
> uses its own list length as fuel, exactly as `readStep` does.  The small run is
> first extended to that same fuel and then collapsed back to `φ.length` using the fixed-point theorem.
>
> This module transports only the read point, first unsatisfied clause, and
> clause score.  It does not transport the rest of `readStep`, field closure,
> the book/stack transition, a recurrence, or a time bound.

**def** `TGLExt.BootstrapCanonicalDescentShift.canonicalDescent`

```lean
def canonicalDescent {r : ℕ} (φ : CNF r) (S : Espectro2 r)
    (x : Fin r → Bool) : EstadoDescida r :=
  descerGenerico passoFiel φ S φ.length ([], x)
```

**theorem** `TGLExt.BootstrapCanonicalDescentShift.faithful_descent_stable_after_length` (proof elided · prova elidida)

> Once the faithful descent has consumed `φ.length` steps, adding
> fuel cannot change either its read log or its point.

```lean
theorem faithful_descent_stable_after_length {r : ℕ}
    (φ : CNF r) (S : Espectro2 r) (x : Fin r → Bool) (extra : ℕ) :
    descerGenerico passoFiel φ S (φ.length + extra) ([], x) =
      canonicalDescent φ S x := …
```

**theorem** `TGLExt.BootstrapCanonicalDescentShift.canonicalDescent_prefix_shift` (proof elided · prova elidida)

> Exact transport when each side uses its own canonical formula-length
> fuel.  The prefix contributes extra large-side steps, but those are harmless
> on the already-fixed small state.

```lean
theorem canonicalDescent_prefix_shift (h : n + 4 ≤ m)
    (Ψ : CNF m) (φ : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (x : Fin n → Bool) (y : Fin m → Bool)
    (hLowCNF : lowCNF Ψ) (hSat : prefixSatisfied Ψ y)
    (hLowP : lowSpectrum P) (hyP : serveEspectro2 y P = true)
    (hxy : ∀ i, y (shiftFin4 h i) = x i) :
    let small := …
```

**theorem** `TGLExt.BootstrapCanonicalDescentShift.canonical_first_unsatisfied_prefix_shift` (proof elided · prova elidida)

> The first unsatisfied clause seen at the canonical large read point is
> exactly the renamed first unsatisfied suffix clause.

```lean
theorem canonical_first_unsatisfied_prefix_shift (h : n + 4 ≤ m)
    (Ψ : CNF m) (φ : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (x : Fin n → Bool) (y : Fin m → Bool)
    (hLowCNF : lowCNF Ψ) (hSat : prefixSatisfied Ψ y)
    (hLowP : lowSpectrum P) (hyP : serveEspectro2 y P = true)
    (hxy : ∀ i, y (shiftFin4 h i) = x i) :
    let small := …
```

**theorem** `TGLExt.BootstrapCanonicalDescentShift.canonical_cost_prefix_shift` (proof elided · prova elidida)

> Clause score at the canonical large read point is exactly the suffix
> score.  This is a clause count, not a transition or TM2 running time.

```lean
theorem canonical_cost_prefix_shift (h : n + 4 ≤ m)
    (Ψ : CNF m) (φ : CNF n) (P : Espectro2 m) (S : Espectro2 n)
    (x : Fin n → Bool) (y : Fin m → Bool)
    (hLowCNF : lowCNF Ψ) (hSat : prefixSatisfied Ψ y)
    (hLowP : lowSpectrum P) (hyP : serveEspectro2 y P = true)
    (hxy : ∀ i, y (shiftFin4 h i) = x i) :
    let small := …
```

### `TGLExt.BootstrapChoiceShift` · v416 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapChoiceShift.lean)

> The minimum-return choice preserves order, including first-option tie breaking, under the exact shifted clause cost. `custoDoRetorno` is the number
> of violated clauses at a reconstructed point, not machine running time.
> The low-prefix satisfaction premise is explicit and is not a SAT assumption
> for the suffix or a bound on the bootstrap's number of visits.

**theorem** `TGLExt.BootstrapChoiceShift.custoCNF_append` (proof elided · prova elidida)

```lean
theorem custoCNF_append (Ψ Φ : CNF m) (y : Fin m → Bool) :
    custoCNF (Ψ ++ Φ) y = custoCNF Ψ y + custoCNF Φ y := …
```

**theorem** `TGLExt.BootstrapChoiceShift.custoCNF_prefix_shift` (proof elided · prova elidida)

```lean
theorem custoCNF_prefix_shift (h : n + 4 ≤ m) (Ψ : CNF m) (φ : CNF n)
    (x : Fin n → Bool) (y : Fin m → Bool)
    (hxy : ∀ i, y (shiftFin4 h i) = x i) (hΨ : custoCNF Ψ y = 0) :
    custoCNF (Ψ ++ renameCNF (shiftFin4 h) φ) y = custoCNF φ x := …
```

**theorem** `TGLExt.BootstrapChoiceShift.lifted_spectrum_snoc_literal` (proof elided · prova elidida)

```lean
theorem lifted_spectrum_snoc_literal (h : n + 4 ≤ m)
    (P : Espectro2 m) (S : Espectro2 n) (l : Literal n) :
    (P ++ liftSpectrum h S) ++
        [(mascaraDeLiteral (shiftLiteral4 h l), valorDeLiteral (shiftLiteral4 h l))] =
      P ++ liftSpectrum h (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) := …
```

**theorem** `TGLExt.BootstrapChoiceShift.custoDoRetorno_prefix_shift` (proof elided · prova elidida)

```lean
theorem custoDoRetorno_prefix_shift (h : n + 4 ≤ m) (Ψ : CNF m) (φ : CNF n)
    (P : Espectro2 m) (S : Espectro2 n) (l : Literal n) (hP : lowSpectrum P)
    (hΨ : ∀ T : Espectro2 n,
      custoCNF Ψ (ressurreicaoConstrutiva (P ++ liftSpectrum h T)) = 0) :
    custoDoRetorno (Ψ ++ renameCNF (shiftFin4 h) φ)
        (P ++ liftSpectrum h S) (shiftLiteral4 h l) = custoDoRetorno φ S l := …
```

**theorem** `TGLExt.BootstrapChoiceShift.oMelhorDe_shift_of_scores` (proof elided · prova elidida)

> Exact transport of the implemented fold; list order and tie breaking are
> preserved. The hypothesis compares clause scores, not machine runtime.

```lean
theorem oMelhorDe_shift_of_scores (h : n + 4 ≤ m) (Φ : CNF m) (φ : CNF n)
    (Q : Espectro2 m) (S : Espectro2 n) (ls : List (Literal n))
    (hscores : ∀ l : Literal n,
      custoDoRetorno Φ Q (shiftLiteral4 h l) = custoDoRetorno φ S l) :
    oMelhorDe Φ Q (ls.map (shiftLiteral4 h)) =
      (oMelhorDe φ S ls).map (shiftLiteral4 h) := …
```

**theorem** `TGLExt.BootstrapChoiceShift.oMelhorDe_prefix_shift` (proof elided · prova elidida)

```lean
theorem oMelhorDe_prefix_shift (h : n + 4 ≤ m) (Ψ : CNF m) (φ : CNF n)
    (P : Espectro2 m) (S : Espectro2 n) (ls : List (Literal n))
    (hP : lowSpectrum P)
    (hΨ : ∀ T : Espectro2 n,
      custoCNF Ψ (ressurreicaoConstrutiva (P ++ liftSpectrum h T)) = 0) :
    oMelhorDe (Ψ ++ renameCNF (shiftFin4 h) φ) (P ++ liftSpectrum h S)
        (ls.map (shiftLiteral4 h)) =
      (oMelhorDe φ S ls).map (shiftLiteral4 h) := …
```

### `TGLExt.BootstrapClockObstruction` · v416 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapClockObstruction.lean)

> Diagnóstico da correspondência LOCAL de relógios, não de TETELESTAI em geral.
> Há uma subida alcançável cuja energia de base aumenta. Portanto, identificar
> cada transição dessa execução com um fator estrito de decaimento dessa mesma
> energia é falso. Nada aqui exclui outra medida nem prova tempo exponencial.

**def** `TGLExt.BootstrapReadStep.basisEnergy`

```lean
noncomputable def basisEnergy {n : ℕ} (φ : CNF n) (c : Config n) : ℝ :=
  let w := (descerGenerico passoFiel φ c.esp φ.length ([], c.ponto)).2
  RCLike.re ⟪EuclideanSpace.single w (1 : ℂ),
    penalty (fun j : Fin φ.length => opDaInstancia (custoDaOcorrencia φ j))
      (EuclideanSpace.single w (1 : ℂ))⟫_ℂ
```

**theorem** `TGLExt.BootstrapReadStep.basisEnergy_eq_readCost` (proof elided · prova elidida)

```lean
theorem basisEnergy_eq_readCost {n : ℕ} (φ : CNF n) (c : Config n) :
    basisEnergy φ c = (readCost φ c : ℝ) := …
```

**theorem** `TGLExt.BootstrapReadStep.reachable_local_decay_fails` (proof elided · prova elidida)

> A interpretação de um passo como decaimento estrito da energia local é
>     incompatível com uma transição real do bootstrap, para todo preço positivo.

```lean
theorem reachable_local_decay_fails (δ β g : ℝ) (hd : 0 < δ) (hb : 0 < β) (hg : 0 < g) :
    basisEnergy phiTrap trapStateTwo ≠
      Real.exp (-(δ * β * g)) * basisEnergy phiTrap trapStateOne := …
```

**theorem** `TGLExt.BootstrapReadStep.no_uniform_local_decay` (proof elided · prova elidida)

> Nem a política uniforme dessa mesma identificação local vale nas execuções
>     iniciadas pela configuração canônica.

```lean
theorem no_uniform_local_decay (δ β g : ℝ) (hd : 0 < δ) (hb : 0 < β) (hg : 0 < g) :
    ¬ (∀ k (c next : Config 4),
      readRun phiTrap (initialConfig phiTrap) k = .inl c →
      readStep phiTrap c = .inl next →
      basisEnergy phiTrap next = Real.exp (-(δ * β * g)) * basisEnergy phiTrap c) := …
```

### `TGLExt.BootstrapCostIsolation` · v416 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapCostIsolation.lean)

> Cost analysis of the bootstrap. This file does not claim a polynomial bound.  It proves that, on an actual
> nonterminal execution prefix, the number of high-level bootstrap transitions
> is accounted for exactly by additions to the consulted book and the current
> stack depth.  Consequently the missing asymptotic lemma is a bound on the book
> of *reachable* point/literal pairs, not a comparison with the cardinality of
> the ambient universe.

**theorem** `TGLExt.BootstrapReadStep.readRun_nonterminal_balance` (proof elided · prova elidida)

> Exact amortized identity for every nonterminal prefix of `readRun`.

```lean
theorem readRun_nonterminal_balance {n : ℕ} (φ : CNF n) (c next : Config n) (k : ℕ)
    (h : readRun φ c k = .inl next) :
    2 * next.livro.length + c.pilha.length =
      2 * c.livro.length + next.pilha.length + k := …
```

**theorem** `TGLExt.BootstrapReadStep.initial_nonterminal_balance` (proof elided · prova elidida)

> From the empty initial book/stack, elapsed nonterminal steps are exactly
>     twice the number of recorded doors minus the live stack depth.

```lean
theorem initial_nonterminal_balance {n : ℕ} (φ : CNF n) (next : Config n) (k : ℕ)
    (h : readRun φ (initialConfig φ) k = .inl next) :
    2 * next.livro.length = next.pilha.length + k := …
```

**theorem** `TGLExt.BootstrapReadStep.signal_time_reduces_to_reachable_book` (proof elided · prova elidida)

> A first signal at step `k` is paid by the book present immediately before
>     that signal.  This is an exact reachable-state reduction, not a global
>     cardinal bound.

```lean
theorem signal_time_reduces_to_reachable_book {n : ℕ} (φ : CNF n) (k : ℕ)
    (hk : 0 < k) (before : Config n)
    (hbefore : readRun φ (initialConfig φ) (k - 1) = .inl before) :
    k ≤ 2 * before.livro.length + 1 := …
```

### `TGLExt.BootstrapCrossContextBook` · v416 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BootstrapCrossContextBook.lean)

> The concrete memoization key retains the low-coordinate context. A difference
> in that context prevents reuse across the two lifted subproblems, irrespective
> of their remaining spectra. Reachability and recurrence are not assumed here.

**theorem** `TGLExt.BootstrapCrossContextBook.mesmoPonto_cross_context_false` (proof elided · prova elidida)

```lean
theorem mesmoPonto_cross_context_false (h : n + 4 ≤ m)
    (P Q : Espectro2 m) (S T : Espectro2 n) (j : Fin m)
    (hj : j.val < 4) (hne : conteudoDe P j ≠ conteudoDe Q j) :
    mesmoPonto (P ++ liftSpectrum h S) (Q ++ liftSpectrum h T) = false := …
```

**theorem** `TGLExt.BootstrapCrossContextBook.tentadaNoPonto_cross_context_false` (proof elided · prova elidida)

```lean
theorem tentadaNoPonto_cross_context_false (h : n + 4 ≤ m)
    (P Q : Espectro2 m) (B : List (Espectro2 n × Literal n))
    (S : Espectro2 n) (l : Literal n) (j : Fin m)
    (hj : j.val < 4) (hne : conteudoDe P j ≠ conteudoDe Q j) :
    tentadaNoPonto (liftBook h P B) (Q ++ liftSpectrum h S)
      (shiftLiteral4 h l) = false := …
```

**theorem** `TGLExt.BootstrapCrossContextBook.tentadaNoPonto_append` (proof elided · prova elidida)

```lean
theorem tentadaNoPonto_append (A B : List (Espectro2 m × Literal m))
    (S : Espectro2 m) (l : Literal m) :
    tentadaNoPonto (A ++ B) S l =
      (tentadaNoPonto A S l || tentadaNoPonto B S l) := …
```

**theorem** `TGLExt.BootstrapCrossContextBook.second_context_ignores_first_book` (proof elided · prova elidida)

> The second context sees only its own lifted book; records from the first
> context do not suppress any of its eligible ports. This is an exact identity
> of the book query, not a proof that the execution visits either context.

```lean
theorem second_context_ignores_first_book (h : n + 4 ≤ m)
    (P Q : Espectro2 m) (oldBook newBook : List (Espectro2 n × Literal n))
    (S : Espectro2 n) (l : Literal n) (j : Fin m)
    (hQ : lowSpectrum Q) (hj : j.val < 4)
    (hne : conteudoDe P j ≠ conteudoDe Q j) :
    tentadaNoPonto (liftBook h Q newBook ++ liftBook h P oldBook)
        (Q ++ liftSpectrum h S) (shiftLiteral4 h l) =
      tentadaNoPonto newBook S l := …
```

