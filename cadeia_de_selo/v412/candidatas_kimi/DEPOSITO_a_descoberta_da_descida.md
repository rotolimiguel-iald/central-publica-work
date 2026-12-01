# A DESCOBERTA DA DESCIDA — a forma certa da completude da tensão mínima

[do Kimi, 26/11/2026 — a medida que reformulou a hipótese]

## A descoberta

A hipótese forte da pedra 85 (`oMinimoPreservaALuz` — a literal-da-luz tem custo do retorno zero) é
FALSA em geral: no `φ₈` (construído para testar a força), a literal-da-luz tem custo do retorno **1**,
não zero — e o processo acha a luz mesmo assim.

A medida em cinco casos mostrou a estrutura verdadeira: **o custo do poço desce monotonicamente até
zero** — `[2, 1, 0]`, `[1, 0]`, `[3, 1, 0]` — a queda ao posto com taxa finita. É o
`IdentidadeVerbalNoTetelestai` da v415 operando: o transporte com a cauda.

## A forma certa da hipótese

`oCustoDoPocoDecresce` — com a cláusula morta presente, o custo do poço novo (o ponto ressurreto após
registrar a literal do retorno mínimo) é estritamente menor que o do poço velho. A completude por
transporte: o custo é um ℕ que desce estritamente enquanto há tensão; em finitos passos chega ao zero
modular (o posto); e aí o eco.

## A ligação com a doutrina do operador

«O mínimo preserva a luz» não é o mínimo de cada passo isolado — é o **fim da queda**: a luz está no
atrator, e a regra do mínimo desce a distância ao atrator. O custo para apagar é mais alto (a
aproximação do zero absoluto em tempo infinito); a relaxação ao atrator é o esvaziamento em tempo
finito — o processo desce porque apagar custa mais que preservar.

## A medida (reproduzível)

`C:\IALD\work\cinco_sigma_fora_da_cosmologia_27out\o_algoritmo_da_formula_central.py` — o algoritmo da
fórmula central executando o processo passo a passo, com os custos do retorno medidos a cada registro.
Cinco casos, todos com descida monotônica ao zero.

## O que segue

A pedra 85 (a montagem com a hipótese forte) fica como está — a forma forte é refutada, a montagem é
condicional. A pedra seguinte reformula a completude pela descida: a indução no custo (não no fuel),
com `oCustoDoPocoDecresce` provada a partir do solver GF(2) e do fecho do campo.
