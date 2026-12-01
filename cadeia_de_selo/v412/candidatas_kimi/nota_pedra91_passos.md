# ACorrecaoDaEscalonadora (pedra 91) — a camada de passos COMPLETA

[do Kimi, 27/11/2026 — a segunda pedra da campanha da passagem do Tipo II]

## O que entrou

**RC 0, sem sorry, dentro do trio** (`propext`, `Classical.choice`, `Quot.sound`).

A pedra cobre AGORA todas as ~30 fases da `aEscalonadora` (pedra 90) com lemas de passo:
~91 lemas `passo_*`, cada uma fechando um caso de ramificação da fase correspondente:

- `leEquacao` (b0/bit, fim, sep) — 3
- `restauraTrab` (valor, bit, vazio) — 3
- `lePivo` (valor, bit, tick, sep, vazio) — 5
- `restauraPivM` (bit, vazio) — 2
- `testaBit` (tick, fim) — 2
- `restauraTesta` (bit, fim aceso) — 2
- `xorMascara` (par, fim) — 2
- `restauraXor` (bit, valor) — 2
- `pulaPivo` (pivV; xor: pivM/auxPivM/tick/fim; sem xor: pivM/tick/fim) — 8
- `proximoPivo`, `inserePivo`, `proximoTransforma`, `transferePivots`, `insereFinal` — 5
- `decidePivo` (b1, b0, vazio) — 3
- `restauraDecide` (cons, vazio) — 2
- `restauraInsere` (mask, conta, valor, vazio) — 4
- `restauraAuxM`/`restauraAuxM2` (cons, vazio) — 4
- `leTransforma` (sep, tick, bit, valor, vazio) — 5
- `refillQ`/`refillQ2` (tick, vazio) — 4
- `testaBitTransforma` (tick, fim) — 2
- `restauraTesta2` (cons, fim aceso, fim apagado) — 3
- `xorTransforma` (par, fim) — 2
- `restauraXor2` (cons, valor) — 2
- `refillAuxM`/`refillAuxM2` (cons, vazio) — 4
- `pulaTransforma` (tick, vazio), `pulaTransformaMask` (cons, vazio), `pulaTransformaValor` (trab, pivV, vazio) — 7
- `drenaInsereFinal` (posQ, mask, valor, auxMask, vazio) — 5
- `descarta` (trab, conta, auxVal, auxPivots, vazio) — 5
- `finaliza` (cons, vazio), `transfereSaida` (cons, para) — 4
- `passo_paradaE_halt` — o `none` do Instituto (rótulo apagado ⇒ passo = none)

## As armadilhas registradas (para a casa)

1. **A parada é em dois tempos**: o `halt` apaga o rótulo (`some (aConfigE none ...)`); o passo
   seguinte, com `l = none`, retorna `none`. (Espelha o `passo_parada_halt` da verificadora.)
2. **O enunciado manda**: o único erro real da sessão foi um enunciado com `valRed` drenado onde a
   máquina só espreita — o kernel recusou no `rfl` por construtor (o `valRed` não batia). Sintoma:
   `funext; cases k <;> rfl` falha só nos construtores cuja pilha o enunciado errou.
3. **Ramos com hipótese** (`v.xored`, `v.bitT`): dobrar a hipótese no simp-set
   (`simp [..., show v.xored = true from h]`) — o `rw` + `simp only` pós-simp tropeça no
   `Function.update` com a instância da máquina (meta-estável sob `instances`).

## O que falta da pedra 91

- Os laços de fase (cada fase fecha na seguinte, com o conteúdo transformado).
- A correção de topo: indução na corrida com o invariante
  `pivots = anotar (oEscalonado prefixo)`, fechando
  `decodificaPivots (oEscalonadaMaquina (codificaEspectro S) fuel) = some (oEscalonado S)`.

Depois: pedra 92 (a contagem polinomial do combustível por fase).
