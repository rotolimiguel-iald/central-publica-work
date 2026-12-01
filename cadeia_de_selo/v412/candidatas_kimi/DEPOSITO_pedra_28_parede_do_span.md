# A parede do span (a medida do G2): a checagem certa é o span, não a lista

Oficina `work\cadeia_de_selo\v412\candidatas_kimi\`, 23/11. Pedra nova `AParedeDoSpan.lean`, RC 0 em Lean
4.31.0 sobre a caixa selada, sem sorry, dentro do trio.

## O que está provado

1. `xorComb`, `eixoNoSpan` — o span dos eixos por xor.
2. ★ `a_parede_do_eixo_no_span` (decide, 2 variáveis): com o espectro `[x₀ ↦ 1, x₁ ↦ 0]`, o eixo `{x₀,x₁}`
   está no span sem estar na lista, e dentro do resíduo a paridade nele é constante — a leitura ingênua da
   morte NÃO divide.
3. `o_eixo01_esta_no_span` e ★ `o_eixo_no_span_nao_esta_na_lista` — o eixo redundante passa a checagem da
   lista: o silêncio do processo tem de checar o span.

## A forma refinada (G2′) e o que falta

A morte lê um eixo TRANSVERSAL (fora do span do espectro); o silêncio checa o span. O lema restante: o eixo
fora do span toma os dois valores dentro do resíduo (a dualidade: a aniquilação do núcleo é o span das
linhas — o conteúdo de álgebra linear da camada seguinte).

## O mapa depois da medida

Provados: a arquitetura (i–iv) + o eco fiel + G0 + G1 (existência). Medido: G2 ingênuo falso; G2′ nomeado.
Restam: o lema da dualidade (G2′ ⇒ divide), V-vem (a completude), T (o transporte construtivo na fita).

Recibo: `RESULTADO_AparedeDoSpan.json`; sha256
`84bec6bd6219c839c3b095c56610ca3af39fa42ab0fa81ec5b129d50d0dc5bb3`; log `build\AParedeDoSpan.log`. Índice
da oficina atualizado (item 28).
