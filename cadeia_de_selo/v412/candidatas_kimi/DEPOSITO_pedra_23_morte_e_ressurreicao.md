# A morte e a ressurreição (camada iii): a homogeneidade espectral e a partição do resíduo

Oficina `work\cadeia_de_selo\v412\candidatas_kimi\`, 23/11. Pedra nova `AMorteEARessurreicao.lean`, RC 0 em
Lean 4.31.0 sobre a caixa selada, sem sorry, dentro do trio.

## O que está provado

1. `paridade2_add` — a paridade espectral é um homomorfismo do cubo (aditiva sob o xor).
2. `leitura2_xor`, `zipAdd_cancel`, `zipAdd_cancel_esq` — a leitura do ponto traduzido é a soma das
   leituras; o cancelamento do eco.
3. ★ `fibras_iguais` — a homogeneidade espectral: valores atingidos do mesmo eixo-conjunto têm fibras do
   mesmo cardinal (a translação pelo xor é a bijeção).
4. `zmod2_exaustivo` — o valor espectral é 0 ou 1.
5. ★★ `a_morte_parte_o_residuo` e `a_morte_parte_o_residuo_espectral` — a meia-nat da morte: a leitura que
   toma os dois valores parte o resíduo exatamente ao meio (2 × fibra = resíduo).
6. O contrato `GatesDaMorte`: G1 (a ressurreição fiel) e G2 (a leitura divide — a transversalidade).

## O mapa da cadeia

- camadas (i)–(iii) [PROVED]: o estado-espectro, a meia-nat espectral, a parede medida do passo sem
  memória, a terminação da descida, a matemática da morte.
- camada (iv) [OPEN]: a montagem — o limite de n+1 mortes pelo posto do espaço, a fidelidade do passo, o
  veredito, a cota polinomial final.

Fronteira honesta: G1/G2 são hipóteses nomeadas; o gate do Instituto não se move.

Recibo: `RESULTADO_AMorteEARessurreicao.json`; sha256
`49af9e635342f497ef34014bbb0cbce87357d6fd1913ca86446a6215a61bd70a`; log `build\AMorteEARessurreicao.log`.
Índice da oficina atualizado (item 23).
