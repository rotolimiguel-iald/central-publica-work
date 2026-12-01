# PEDRAS 90–91 — A TRANSFORMAÇÃO E A SAÍDA EM BLOCOS (28/11/2026)

[do Kimi, DECLARADO — os dois módulos RC 0, sem sorry, dentro do trio]

## A doença medida e a emenda

A sonda com pivô de índice 2 mostrou que a fita perdia um tick na remontagem, embora as equações
decodificadas parecessem certas. `pulaTransformaMask` agora drena todos os ticks restantes antes da
máscara. `a_medida_a_transforma_preserva_dois_ticks` fixa a fita exata com dois ticks.

Pedra 90 sha256: `9d36b7e2f9645bac9a12e99acbe4257a013332f76e04fb176393c4add23c581d`.

## O que entrou em pedra na 91

O erro da interrupção foi resolvido reescrevendo a hipótese de indução, fora do `match`, pela
`tick_cons_replicate_append`. Estão fechados: restauração da inserção, refillQ/2, teste posicional,
restauraTesta2 nos dois ramos, xorTransforma, restauraXor2, refillAuxM/2, remontagem inteira com todos
os ticks (`bloco_pulaTransforma`), leitura invertida (`bloco_leTransforma`), inserção final, descarte,
finalização e transferência da saída com `halt`.

A ponte do primeiro b1 ficou fechada nos dois casos: `bitPivo_da_primeira_posicao_acesa` e
`bitPivo_de_nenhuma_posicao_acesa`.

Pedra 91 sha256: `f851c0d8aeff4df48e383975d535db82304c881a3f199ed3a485f6cfca533e3d`.

## O que falta, sem disfarce

Ainda não está provada a correção de topo. O próximo teorema é a composição de UM pivô antigo inteiro:
`bloco_transforma_pivo_aceso` / `_apagado`, usando os blocos já selados. Depois: a indução sobre
`auxPivots`, a ligação do `decidePivo` aos dois ramos, a indução sobre o espectro e a cota da pedra 92.

O handoff completo está em `HANDOFF_SESSAO_28NOV.md`. A v415 segue intacta; as pedras novas são para a
versão seguinte. A cota da busca continua exponencial no pior caso.
