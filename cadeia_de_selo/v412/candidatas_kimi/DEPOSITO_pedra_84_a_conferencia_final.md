# A CONFERÊNCIA FINAL — o alvo da gerência de 19/11 está 100% fechado

[do Kimi, 25/11/2026, DECLARADO — verificado na fonte]

## A verificação pedida pelo operador

O operador apontou que a injetividade já estava provada desde a v413. Confirmado na fonte
(`APonteAoTM2.lean`, linhas 270–289, com o recibo RC 0 sem sorry):

1. ★ **`decodifica_codifica`**: `decodificaEntrada (codificaEntrada p) = some p` — **a
   codificação tem um decodificador** (mais forte que injetividade) — axiomas `[propext, Quot.sound]`.
2. ★ **`codificaEntrada_injetiva`**: `Function.Injective codificaEntrada` — pela decodificação —
   axiomas `[propext, Quot.sound]`.
3. ★ **`codificaSaida_injetiva`**: `Function.Injective codificaSaida` — axiomas `[propext]`.
4. ★ **`cardinal_do_alfabeto`** + **`identidade_incompativel`**: o alfabeto tem 8 letras; a
   máquina identidade do Mathlib não pode ter os dois alfabetos da codificação — a sonda da
   gerência (o alvo vazio com codificações constantes) não se aplica à máquina real.

## O quadro completo do alvo (as quatro peças de 19/11)

| Peça | Onde está | Estatuto |
|---|---|---|
| A codificação concreta da entrada e da saída | `codificaEntrada`/`codificaSaida` (APonteAoTM2) | [REAL], com decodificador |
| O habitante com as duas fixas, sem ∃ | `a_verificadora_em_tempo_polinomial` (pedra 83) | RC 0, trio |
| A injetividade | `codificaEntrada_injetiva` + `codificaSaida_injetiva` (v413) | RC 0, [propext(+Quot.sound)] |
| O comprimento polinomial | `codificaEntrada_length` (pedra 83 — linear) | RC 0, trio |

**SAT ∈ NP na língua clássica, ligado à verificação da casa — fechado.**

O caminho inteiro: a máquina com as duas guardas (a drenagem sem invenção e a guarda da
presença) decide `verificaNaFita` para todo par (pedra 82); a limpeza final dá a configuração
exata do `haltList`; a corrida custa no máximo L² + 13L; o combustível total é ≤ L² + 20L + 10;
o habitante monta o `EvalsToInTime` com esses passos.
