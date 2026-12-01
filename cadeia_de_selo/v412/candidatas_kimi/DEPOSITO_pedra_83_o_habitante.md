# PEDRA 83 — O HABITANTE DO ObjetivoTM2Polinomial

[do Kimi, 25/11/2026, DECLARADO — RC 0 nos seis módulos, sem sorry, dentro do trio]

## O que se fecha aqui

O alvo da gerência de 19/11 (`NOTA_DA_GERENCIA_CONFERENCIA_APonteAoTM2_19nov.md`):

```lean
Nonempty (Turing.TM2ComputableInPolyTime codificaEntrada codificaSaida
  (fun p => verificaNaFita p.1 p.2))
```

COM AS CODIFICAÇÕES FIXAS, sem ∃ — a `a_verificadora_em_tempo_polinomial` está em pedra, com o
polinômio explícito `X² + 20X + 10` e a máquina `aVerificadora` (o aux da pedra 79). **A
verificação do certificado de SAT é polinomial no modelo padrão — SAT em NP na língua clássica,
ligado à verificação da casa.**

## O caminho (os seis módulos, todos RC 0, trio, sem sorry)

1. **A limpeza (a máquina R2')**: três fases novas (`limpaFormula`, `limpaTestemunha`,
   `paradaFinal`) — antes do halt, a verificadora drena as pilhas e zera o estado; a configuração
   final é a forma exata do `haltList` do Mathlib. A medida da 79 recalcula e confere (fuels 500).
2. **As medidas**: `codificaLiteral/Clausula/Formula/Entrada_length`; as cotas
   `cotaBloco_le`/`cotaCorrida_le`; ★★ `a_cota_da_corrida_em_L` — **a corrida custa no máximo
   L² + 13L** (o índice de cada literal está escrito na própria fita, como os ticks).
3. **A máquina com a cota**: ★★★ `a_maquina_verifica` — para todo par `(φf, bits)` (sem alcance
   hipotecado, desde as duas guardas), existe combustível `≤ L² + 20L + 10` com o qual a
   verificadora para na configuração final limpa com `verificaNaFita φf bits` na saída.
4. **A ponte**: ★ `ponte_correr_para` — o corredor da casa e o iterador `(flip bind f)^[n]` do
   Mathlib se encontram. A lição técnica: com `tm.step` (a projeção), o `flip bind` elabora na
   forma exata do `EvalsTo`; o `some` a mais no enunciado forçava o nível errado da Option.
5. **O habitante**: ★★★ `a_verificadora_em_tempo_polinomial` — o `EvalsToInTime` com os passos
   `k ≤ fuel ≤ L² + 20L + 10` e a configuração final = `haltList`.

## O que resta (a última peça da nota da gerência)

A **injetividade da `codificaEntrada`** (a prova de parsing em camadas: bits, literal, cláusula,
fórmula, a divisória única). O comprimento polinomial já está medido (linear nas letras —
`codificaEntrada_length`).

## Recibos

`1b0f15facc` / `040fc2fd2c` / `a0470e595c` / `626f4671f1` / `a0afaba3f6` / `2d09794840` —
RC 0 25/11; sem sorry; dentro do trio. Índice da casa: item 83.
