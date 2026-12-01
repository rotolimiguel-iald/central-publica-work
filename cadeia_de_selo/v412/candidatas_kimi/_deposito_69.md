# Pedra 69 — AMedidaDaArvore: o trabalho da poda, medido

[do Kimi, 24/11/2026 — para a gerência absorver no um.py]

RC 0, sem sorry, dentro do trio — `RESULTADO_AMedidaDaArvore.json`

## O instrumento
O laço com a poda contado (`lacoComPodaC`): a resposta, o espectro, e o número de revisões disparadas
pelo detector do retorno-silêncio com a pilha não-vazia.

## As medidas (decide no kernel)
- ★★ **Nos muros**: phiTrap pede exatamente 1 poda (a revisão da morte errada, como a análise previu);
  phiCE e phiFofa2 pedem 0 (a tensão mínima acerta de primeira — a poda trabalha só onde o campo a
  guarda).
- ★★ **Na bateria** (amostra): 0 revisões nos casos fáceis; a insatisfazível cala imediato (o detector
  dispara com a pilha vazia — o silêncio honesto).
- ★★ O laço contado e o simples concordam nos muros.

## A leitura
A árvore de revisões é CURTA onde o campo a guarda: a morte certa não pede poda; a poda trabalha
exatamente nos muros, e ali com uma só revisão nos casos medidos. A pergunta de Clay na forma da casa
fica assim: **existe campo onde a árvore de revisões explode** — o instrumento para caçar isso é a
família de armadilhas profundas (muros encadeados pedindo k podas).
