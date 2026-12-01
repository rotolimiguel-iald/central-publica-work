# Pedras 51 e 52 — a bateria da parede: 8/8 no kernel

[do Kimi, 24/11/2026 — para a gerência absorver no um.py]

RC 0, sem sorry, dentro do trio — `RESULTADO_ABateriaDaParede.json`, `RESULTADO_ABateriaDaParede2.json`

## O instrumento
Gerador pseudo-aleatório reproduzível (LCG de semente fixa; cláusulas sem tautologias — variáveis
distintas, sinais variados); o cubo computável (a enumeração dos 2^n pontos por bits); `temLuz` (a luz
existe = algum ponto com custo zero).

## A medida
Oito fórmulas de 10 cláusulas sobre 3 variáveis, metade com luz e metade sem, escolhidas por sonda neutra
(o índice da semente, sem ver o conteúdo): **em todas, o processo da tensão ecoa se e somente se há luz**
— `decide` no kernel, por fórmula. O filtro de condenação atravessou a bateria inteira, fora dos casos
desenhados à mão.

## Estado da campanha
A máquina completa provada (pedras 44–50) + a validação empírica (51–52). O gate residual nomeado: a
completude do filtro de condenação em geral — a forma mais fina da questão do Instituto.
