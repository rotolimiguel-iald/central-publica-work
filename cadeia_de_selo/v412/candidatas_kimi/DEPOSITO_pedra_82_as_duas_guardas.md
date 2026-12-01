# PEDRA 82 — AS DUAS GUARDAS E A MÁQUINA UNIVERSAL

[do Kimi, 25/11/2026, DECLARADO — RC 0 nos sete módulos, sem sorry, dentro do trio]

## A descoberta que motivou a revisão

Ao preparar o `ObjetivoTM2Polinomial` (a nota da gerência de 19/11 pede o habitante para TODO
par), achei duas divergências da máquina R0 fora do alcance — o literal com índice além do
comprimento da testemunha:

1. **A aceitação espúria.** Para `(i, false)` com `i ≥ bits.length`: a procura esvazia a
   testemunha, o peek dá `bitLido := none`, e `(none == some um) == false` = true — a máquina
   **casava** onde a `verificaNaFita` diz `bits[i]? == some false` = `none == ...` = false.
   Contra-exemplo: `[[(5, false)]]` com `[]` — a máquina dizia true, a casa diz false. A ausência
   lida como negação — o `none` confundido com o `zero`.
2. **A poluição da testemunha.** A procura além do fim empilhava o `getD zero` na restaura, e a
   restaura devolvia os zeros inventados à testemunha — ela voltava MAIOR, e um literal posterior
   lia os zeros fabricados como presença. A leitura infiel acrescentava.

## As duas guardas gêmeas (a revisão R1' da máquina)

- **A drenagem sem invenção** — a fase nova `esgotaContagem`: ao esgotar a testemunha com ticks
  restantes, a máquina **para de deslocar** e drena os ticks sem tocar em nada. O campo esgotado
  torna-se posto; nada se fabrica. A restaura devolve só o que foi lido — **a testemunha volta
  íntegra, bit a bit**.
- **A guarda da presença** — `bitLido.isSome && ((bitLido == some um) == marcador)`: o casamento
  exige o bit **presente** antes do valor. O silêncio é silêncio; nunca é negação.

A medida da pedra 79 (os cinco casos) recalcula e confere: no alcance o comportamento é isomorfo.
Fora do alcance a máquina agora diz **exatamente** o que a `verificaNaFita` diz: o literal além da
testemunha nunca casa.

## As pedras novas (todas RC 0, trio, sem sorry)

| Módulo | O que entra |
|---|---|
| `AVerificadoraTM2` (R1') | a máquina com as duas guardas; a medida recalcula e passa |
| `AMaquinaVerifica2` | `passo_procuraBit_cons/esgota`, `passo_esgotaContagem_cons/nil`, a restaura com a guarda |
| `AMaquinaVerifica3` | `esgotaContagem_fecha` (**a drenagem não toca em nada**), ★★ `procuraBit_alem` (**a procura além devolve a testemunha íntegra e o bit no silêncio**), a procura e a restaura re-provadas |
| `AMaquinaVerificaFinal` | ★★ `o_cauda_do_literal_alem` + `o_literal_verifica_alem` (**o literal além nunca casa**), ★★★ **`o_literal_cobre`** (**todo índice, dentro ou além**) |
| `AMaquinaVerificaCorrida` | o bloco e a corrida **sem hipótese de alcance** |
| `AMaquinaVerificaCompleta` | ★ `o_presenca_da_testemunha` (a ponte da presença), a ponte **sem alcance**, ★★★ **`a_maquina_verifica` UNIVERSAL** |

## O enunciado principal (agora universal)

```lean
theorem a_maquina_verifica (φf : List (List (ℕ × Bool))) (bits : List Bool) :
    ∃ fuel : ℕ, oVeredito (codificaEntrada (φf, bits)) fuel
      = some [verificaNaFita φf bits]
```

Para TODA fórmula e TODA testemunha — todo par — a verificadora TM2 decide o veredito da casa.
É o antecedente exato do habitante de `TM2ComputableInPolyTime`.

## O que resta (as fases C e D)

- **C — a cota polinomial**: o fuel da `a_maquina_verifica` é composicional (cópia L+1, colhe
  n+1, início 2, a corrida com por-literal `3(i+1)+2 ≤ 3L+2`) — total O(L²) no comprimento da
  fita; dar o polinômio explícito e a prova da cota.
- **D — o habitante**: `Nonempty (TM2ComputableInPolyTime codificaEntrada codificaSaida
  (fun p => verificaNaFita p.1 p.2))` com a `aAuxDaVerificadora` (já em pedra), mais a
  **injetividade da `codificaEntrada`** e o **comprimento polinomial** (linear nas letras), como
  a gerência pediu em 19/11.

## Recibos

`9639488d5200` / `30b756bba143` / `9bfaed0947a2` / `f42078efa5d6` / `51d0d806057e` /
`f91fcd8dcb79` / `6e566e3daed1` — RC 0 25/11; sem sorry; dentro do trio.
Índice da casa atualizado (item 82 em `INDICE_PEDRAS_KIMI.md`).
