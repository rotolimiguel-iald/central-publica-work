# PEDRA 81 — A MÁQUINA VERIFICA (a correção geral da verificadora TM2, fechada)

[do Kimi, 25/11/2026, DECLARADO — RC 0, sem sorry, dentro do trio, nas três partes]

## O que estava aberto e o que se fecha aqui

A pedra 79 tinha a máquina (`aVerificadora : Turing.FinTM2`) e a medida (cinco casos por
execução). A pedra 80 tinha os laços mecânicos (cópia, colheita, início) e os laços do ciclo
(procura, restaura, salto). **Faltava a correção geral**: a prova de que, para TODA fórmula e
testemunha com os índices no alcance, a máquina para com o veredito da casa. Fecha-se aqui, em
três módulos enfileirados, tudo no trio `[propext, Classical.choice, Quot.sound]`, sem sorry e
sem axioma novo.

## O enunciado principal (R3)

```lean
theorem a_maquina_verifica (φf : List (List (ℕ × Bool))) (bits : List Bool)
    (hφ : ∀ C ∈ φf, ∀ p ∈ C, p.1 < bits.length) :
    ∃ fuel : ℕ, oVeredito (codificaEntrada (φf, bits)) fuel
      = some [verificaNaFita φf bits]
```

O combustível existe e é COMPOSICIONAL (vem da corrida: por literal `3·(i+1)` passos, por
cláusula o salto, por fórmula a soma) — a matéria da cota polinomial, que é o passo seguinte.

## O caminho (os três módulos)

**R1 — `AMaquinaVerificaFinal.lean`** (RC 0): o corredor decompõe o combustível
(`correr_add`); o laço dos ticks na forma exata j+1 (`leMarcador_ticks_fecha`, com o estado do
último lido — o laço muda o `lido`, e a forma ingênua «i ticks, estado v» era FALSA para
i ≥ 1); a cauda do literal (`o_cauda_do_literal`: marcar → procurar → comparar → restaurar, com
a testemunha devolvida íntegra por `reverse_reverse` + `take_append_drop`); **`o_literal_verifica`**:
o casamento da máquina é o bit da variável batendo a polaridade do marcador. Os passos finais:
`passo_escreveVerdade/escreveMentira/parada` + `passo_parada_halt` (o halt do TM2 devolve
`⟨none, v, S⟩`; o `none` do Instituto vem um passo depois).

**R2 — `AMaquinaVerificaCorrida.lean`** (RC 0): a pilha da fita invertida (`litNaPilha`,
`clausulaNaPilha`, `pilhaDaCorrida`); **`o_bloco_casa_medio`** (o bloco no meio da pilha: o
casamento desarma a falha, salta o resto da cláusula e reabre o ciclo com a falha re-armada;
o descasamento integral escreve a mentira com o terminador intacto); **`o_bloco_casa_ultimo`**
(o bloco no fim: o salto encontra o vazio e escreve a verdade); **`a_corrida_verifica`** (a
corrida decide a lista das cláusulas: para com `[true]` se todas casam, `[false]` senão).

**R3 — `AMaquinaVerificaCompleta.lean`** (RC 0): a configuração inicial por nome
(`a_config_inicial`); a ponte das leituras (`o_bit_da_testemunha`: o símbolo «um» na posição é o
bit verdadeiro — **no alcance**: fora do alcance a condição da máquina diverge da da casa, por
isso a hipótese `p.1 < bits.length` entra na ponte); a fórmula invertida é a pilha da corrida
(`a_formula_na_pilha`, via `reverse_flatMap` e os reverses dos literais); e a composição
`a_maquina_verifica` (cópia → colheita → início → corrida → veredito, com os dois casos:
φf vazia decide a verdade em três passos; φf não-vazia corre as cláusulas na ordem invertida e
o veredito bate o `verificaNaFita`).

## Estatuto e o que resta

[REAL] nos três módulos. A correção da verificadora está fechada. Restam, nomeadas e já
preparadas: **(1)** a cota polinomial do tempo — a energia do passo na forma da pedra 76: por
literal `3·(i+1) ≤ 3n+3` passos (i < n), por bloco ≤ (símbolos da cláusula)+2, por corrida a
soma — o total é O(L·n) ⊆ O(L²) no tamanho L da fita; **(2)** o habitante do
`ObjetivoTM2Polinomial` na especificação da gerência de 19/11
(`work/cadeia_de_selo/v413/conferencia_c1_kimi/NOTA_DA_GERENCIA_CONFERENCIA_APonteAoTM2_19nov.md`):
a codificação da entrada fixada no enunciado (alfabeto finito, injetiva, comprimento polinomial
em letras φ), a saída `[b]`, sem ∃ nas codificações.

## Recibos

- `RESULTADO_AMaquinaVerificaFinal.json` — RC 0, sorry False, axiomas_novos False — `095d1ddf882faaf8…`
- `RESULTADO_AMaquinaVerificaCorrida.json` — RC 0, sorry False, axiomas_novos False — `2c78de831168332e…`
- `RESULTADO_AMaquinaVerificaCompleta.json` — RC 0, sorry False, axiomas_novos False — `f778ba3e092bb712…`

Índice da casa atualizado (item 81 em `INDICE_PEDRAS_KIMI.md`).
