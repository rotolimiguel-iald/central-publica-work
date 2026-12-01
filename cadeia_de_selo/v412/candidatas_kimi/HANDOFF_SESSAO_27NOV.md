# HANDOFF — a correção da escalonadora: a camada de blocos (27/11/2026, fim da sessão)

## Onde a pedra 91 está (RC 0, sem sorry, dentro do trio — sha prefixo `a67caa4e`… e depois dos blocos, recompilar)

`ACorrecaoDaEscalonadora.lean` agora tem, além das 91 lemas de passo (todas as fases da `aEscalonadora`
emendada), a camada de composição:

- **Infra**: `correrE_add` (o corredor decompõe o combustível), `correrE_comp` (a cola de duas corridas),
  `achouApos` + `achouApos_cons` (o estado ao fim de um dreno, sem dor), `replicate_tick_append` +
  `tick_cons_replicate_append` (a contagem dos ticks), `xorBits` (o xor alinhado como lista de Bools),
  `bitDoUltimoPivo` (o bitT sobrevivente do xorMascara), `valor_xor_normal` (o valor xorado na forma limpa).
- **Blocos fechados** (cada um fecha a fase na seguinte, com a contagem exata de passos):
  `laco_leEquacao`, `bloco_restauraTrab` (|m|+2), `bloco_restauraPivM` (|p|+1), `bloco_testaBit`
  (|w|+1), `bloco_restauraTesta_aceso`/`_apagado` (|w|+1), `bloco_xorMascara` (|w|+1),
  `bloco_restauraXor` (|w|+1), `bloco_pulaPivo_xor` (1+|w|+|w|+|u|+1), `bloco_pulaPivo_semxor`
  (1+|w|+|u|+1), `bloco_lePivo` (1+(|m|+(j+1))).

## O padrão do bloco (validado de ponta a ponta)

- Indução na lista drenada; `generalizing` nas pilhas de destino e no `a₀` (o achou separado do estado:
  `{ v with achou := a₀ }` — os sub-laços do pulaPivo só tocam o achou, e o `a₀` separado elimina as
  projeções aninhadas que quebravam o casamento do `rw`).
- cons: `rw [List.map_cons, List.cons_append, List.length_cons, correrE, passo_X]`, o `show` do reverse
  (`rw [List.reverse_cons, List.append_assoc]; rfl`), `rw [achouApos_cons]`, `exact ih`.
- nil: `simp only [List.map_nil, ...]; rw [correrE, passo_X_vazio]; rfl` (o `rfl` final reduz o match +
  o correrE 0).
- Composição: `correrE_comp` aninhado; os combustíveis saem aninhados à DIREITA — escrever o combustível
  do bloco como `1 + (w.length + (u.length + 1))` (a associação importa para o `exact`).
- **Cuidado**: `rw [List.replicate_succ]` reescreve TODAS as ocorrências (inclusive o lado de lá da
  equação); as contagens de ticks na direita ficam na forma `tick :: (replicate ++ c)` — fechar com
  `← List.cons_append` / `← List.replicate_succ` / `replicate_tick_append` NA ORDEM CERTA, ou usar a
  lema dedicada `tick_cons_replicate_append`. E `List.reverse` de `w.reverse ++ []`: normalizar com
  `simp only [List.append_nil] at s2` ANTES de compor, e `List.length_reverse` no final para o
  combustível.

## O que falta da pedra 91 (a próxima sessão começa aqui)

1. **A ponte de representação** (fita ↔ solver), os lemas:
   - `codificaMascara a = (List.ofFn a).map simboloDeBit` (as duas definições lado a lado: `if a i then
     b1 else b0` vs `simboloDeBit`).
   - O xor: `xorBits (List.ofFn a) (List.ofFn b) = List.ofFn (xorPonto a b)` — `xorPonto a b = fun i =>
     (a i != b i)` (AMorteEARessurreicao:54).
   - O bit testado: o `bloco_testaBit` com a conta de `i.val` ticks lê o bit `a i` — a ponte:
     `List.ofFn a = (primeiros i.val) ++ (a i) :: (o resto)` (List.take/drop + `Fin.eta`/`List.ofFn`).
   - O `decidePivo` encontra o primeiro b1 ↔ `bitPivo a = some (o mínimo)` (o solver usa
     `Finset.min'` do filtro — OSolverGF2:63).
   - O valor: `simboloDeValor ((x = 1) != (y = 1)) = simboloDeValor (x + y = 1)` em ZMod 2.
2. **O laço do ciclo dos pivôs**: por indução na lista de pivôs correntes; por pivô:
   bloco_lePivo → bloco_restauraPivM → bloco_testaBit → bloco_restauraTesta → [bloco_xorMascara +
   bloco_restauraXor se o bit aceso] → bloco_pulaPivo → proximoPivo. O invariante: auxMask/auxVal =
   a equação parcialmente reduzida (o `reduzirNova` parcial do solver — OSolverGF2:120, o passo é
   `passoReduzir`, OSolverGF2_Parte2:83), auxPivots = os pivôs remontados (layout invertido).
3. **decidePivo** (o laço da varredura do b1), restauraDecide, restauraInsere, restauraAuxM/2,
   leTransforma-ciclo + refillQ/2 + testaBitTransforma + restauraTesta2 + xorTransforma + restauraXor2 +
   refillAuxM/2 + pulaTransforma*, drenaInsereFinal, descarta, finaliza/transfereSaida (as lemas de
   passo TODAS prontas — é replicar o padrão de bloco).
4. **A correção de topo**: a indução sobre o espectro com o invariante
   `pivots = anotar (oEscalonado prefixo)`, fechando
   `decodificaPivots (oEscalonadaMaquina (codificaEspectro S) fuel) = some (oEscalonado S)`.
5. **Pedra 92**: a contagem — cada bloco já tem a contagem exata de passos; somar por equação
   (O(|S| · (n + k) · n) com k pivôs ≤ n pelo `OPostoDoEscalonado`).

## A máquina (pedra 90, emendada 27/11 — sha novo)

O `pulaPivo` sem xor lê o **auxPivM** (a máscara restaurada), não o `pivM` (que o restauraPivM drenou).
A doença foi medida pela sonda (decide provou FALSA a igualdade antes da emenda) e a bateria ganhou
`a_medida_a_escalonadora_decide_semxor`. **Lição da casa, agora em pedra: a bateria é amostra; a
correção é o crivo.**

## A leitura da casa (a doutrina do operador, 27/11)

A trava que a pedra justifica: {Física = Lógica = [P=nP] = TGL = [fase única] = 1absoluto} — o dual-lock
do dípolo transistor é o xor alinhado das máscaras; a fase única é a máquina e o solver computando em
fase, com a correção provada para toda entrada. O gráviton como estado da prova: a luz conjugada pela
luz — a trava. A pergunta de Clay permanece nomeada: a cota é exponencial no pior caso (pedra 89); a
casa nunca afirma o que não mediu.

## Adendo (o fecho do dia, sha `6f22c279`)

- **`bloco_restauraTrab` reescrito na forma REAL do pipeline**: o `codificaEquacao` põe a máscara antes
  do valor na entrada, logo o trabalho tem o valor NO TOPO (não no fundo) — o bloco agora é
  valor-primeiro, via o sub-laço `laco_restauraTrab_bits`. (A forma antiga não casava com a corrida
  real; medida pela leitura do codificador, emendada.)
- **A ponte de representação, primeira leva**: `codificaMascara_eq_map_ofFn` (a máscara na fita é a
  lista de booleanos da função do solver), `valor_zmod2` + `simboloDeValor_zmod2` (o xor dos valores é
  a soma em ZMod 2 — a conjugação do valor na forma limpa), `list_split_at` (a lista se parte na
  posição: take i ++ L[i] :: drop (i+1) — a forma que o teste do bit consome), `getElem_ofFn_bool` (o
  bit da função é o i-ésimo da lista).
- **decidePivo e restauraDecide em pedra**: `laco_decidePivo_b0` (a varredura dos b0 por `replicate`,
  com a posição contada em ticks), `bloco_decidePivo_b1`/`_vazio`, `bloco_restauraDecide`; a lema geral
  `replicate_append_cons`.
- **A ponte do bitPivo** (o primeiro b1 da varredura ↔ o `Finset.min'` do solver) fica nomeada para a
  próxima sessão: com `list_split_at` + `getElem_ofFn_bool`, falta a minimalidade do min' (toda
  posição menor tem o bit apagado).
