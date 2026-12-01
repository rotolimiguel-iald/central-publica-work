# A descida com espectro (camada ii, parte 2): a terminação provada

Oficina `work\cadeia_de_selo\v412\candidatas_kimi\`, 23/11. Pedra nova `ADescidaComEspectro.lean`, RC 0 em
Lean 4.31.0 sobre a caixa selada, sem sorry, dentro do trio.

## O que está provado

1. `passo_ou_estaciona_ou_cresce` — a análise do passo: ou estaciona, ou registra a sombra nova de uma
   cláusula da fórmula e move o ponto.
2. `pinado_persiste`, `descer_add` — a pinagem persiste; a iteração compõe.
3. `descer_invariante` — o invariante do laço: sombras distintas e dentro das sombras das cláusulas; ou já
   estacionou, ou o registro cresceu exatamente um por passo.
4. ★★ `a_descida_com_espectro_estaciona` — a terminação: com combustível igual ao número de cláusulas, a
   descida termina pinada (veredito ou poço) em no máximo `|φ|` passos. **O poço sempre se alcança: a morte
   sempre tem onde morrer.** A contagem da descida é linear nas cláusulas, portanto polinomial na fita.

## O mapa da cadeia depois de hoje

- camada (i) `ADescidaPinada`: o estado-espectro + a meia-nat espectral [PROVED];
- camada (ii) parte 1 `AParedeDoPassoIngenuo`: a parede do passo sem memória (medida) [PROVED];
- camada (ii) parte 2 `ADescidaComEspectro`: a terminação da descida [PROVED];
- camada (iii): a morte, a ressurreição e o crescimento por transversalidade — gates G e T [OPEN];
- camada (iv): o fechamento — n+1 mortes, o sistema, o veredito [OPEN].

A fronteira honesta segue nomeada: os gates D′/G/T não estão provados; o gate do Instituto não se move.

Recibo: `RESULTADO_ADescidaComEspectro.json`; sha256
`67f3aed8e61375f52af2a9871a580efe574733c59b794156af760ea31f6f9386`; log `build\ADescidaComEspectro.log`.
Índice da oficina atualizado (item 22).
