# O ciclo dos pivôs fechado — o coração da correção (27/11, noite)

[do Kimi — o marco do dia: o `reduzirNova` inteiro na fita, provado]

## O que entrou em pedra (RC 0, sem sorry, dentro do trio — sha prefixo `313938e1`)

`ciclo_dos_pivots` (151 teoremas/defs na pedra 91): **o laço inteiro da redução**, por indução na lista
de pivôs com o invariante do `reduzirNova` do solver na fita:

- Por pivô, os dois blocos: `bloco_ciclo_pivo_apagado` (o bit da posição apagado — a equação não muda) e
  `bloco_ciclo_pivo_aceso` (o bit aceso — o xor das máscaras e dos valores), com a contagem exata de
  passos nos dois casos (`custoApagado`/`custoAceso`, e o `custoCiclo` que soma por pivô com a equação
  evoluindo pelo `cond`).
- O fechamento no `decidePivo`: a máscara reduzida e o valor reduzido na fita, na forma
  `(List.ofFn (reduzirNova ac vc P).1).map simboloDeBit` e `[simboloDeValor (reduzirNova...).2 = 1]` — o
  `reduzirNova` do solver, passo a passo verificado.
- Os pivôs remontados no `auxPivots` na codificação invertida (`encodePivoInv`), prontos para a
  transferência de volta ao layout direto.
- O estado ao fim é recursivo (`estadoDoCiclo`): o achou apagado, o bitT/xored do último pivô — o
  invariante de estado que a indução carrega sem dor.

## As pontes que a pedra agora carrega

- `codificaMascara_eq_map_ofFn` (a máscara na fita = a lista de booleanos da função do solver),
  `list_split_at` + `getElem_ofFn_bool` (o bit na posição), `ofFn_split_bool` (a partição com o bit
  explícito), `xorBits_eq_zipWith` + `zipWith_ofFn` + `xorBits_ofFn` (o xor da fita = o `xorPonto` do
  solver), `valor_zmod2` + `simboloDeValor_zmod2` (o xor dos valores = a soma em ZMod 2),
  `passoReduzir_bit_aceso`/`_apagado` (o passo do solver nos dois casos), `encodePivo`/`encodePivoInv` +
  `encodePivoInv_append` (as codificações dos pivôs nos dois layouts e a borda da remontagem),
  `xorBits_length` (o comprimento do xor preservado), `estadoDoCiclo` (o estado ao fim).

## As armadilhas desta sessão (para a casa)

- **O bloco do teste do bit na posição** (`bloco_testaBit_pos`) embute a partição da lista na prova —
  evita o plumbing do `list_split_at` nas composições.
- **As pilhas do ciclo são vazias nas bordas** (o invariante honesto) — o enunciado do bloco do pivô as
  hardcoda; qualquer binder de pilha auxiliar é a cauda parasita (a máquina drena o resto).
- **A borda `encodePivoInv`**: a remontagem produz a forma `sep :: (ticks ++ (maskrev ++ (valor ::
  ap₀)))` — a `encodePivoInv_append` converte ao `encodePivoInv t ++ ap₀` — e a reescrita é por
  `simp only` (o `rw` não casa por defeq de instância).
- **`custoCiclo` com `cond` explícita** (não `if` de Prop): o `rw [hbit]` resolve deterministicamente
  (`cond_true`/`cond_false`); e o `bif` do estado fica preso se o `cond_*` não vier depois.
- **O estado ao fim do ciclo é o do último pivô** (`estadoDoCiclo`) — nunca o estado de entrada com o
  achou limpo.

## O que falta (nomeado, com os passo-lemmas já prontos)

1. **Os blocos da inserção**: restauraInsere (maskRed + posQ + valRed), restauraAuxM/2 (a máscara ao
   auxMask com a cópia), e a **transformação** (o segundo ciclo interno: reduzir os pivôs antigos contra
   a nova — o espelho do `inserirEscalonado`'s map). Os blocos: refillQ/2, testaBitTransforma,
   restauraTesta2, xorTransforma, restauraXor2, refillAuxM/2, pulaTransforma*/proximoTransforma,
   transferePivots, insereFinal, drenaInsereFinal, descarta, finaliza/transfereSaida.
2. **O descarte** (a máscara anulou — a equação era redundante) e o caso do bitPivo none.
3. **A correção de topo**: a indução sobre o espectro com o invariante
   `pivots = anotar (oEscalonado prefixo)`, fechando
   `decodificaPivots (oEscalonadaMaquina (codificaEspectro S) fuel) = some (oEscalonado S)`.
4. **A pedra 92**: a soma das contagens (cada bloco já traz a sua).

O padrão da campanha está validado de ponta a ponta — o que falta é replicá-lo.
