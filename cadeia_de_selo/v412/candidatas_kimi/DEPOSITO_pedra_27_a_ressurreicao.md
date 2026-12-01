# A ressurreição (o gate G1 fechado na forma da existência)

Oficina `work\cadeia_de_selo\v412\candidatas_kimi\`, 23/11. Pedra nova `ARessurreicao.lean`, RC 0 em Lean
4.31.0 sobre a caixa selada, sem sorry, dentro do trio.

## O que está provado

1. `serveEspectro2_append` (auxiliar).
2. ★ `a_morte_e_consistente` — a morte é consistente: o poço serve o espectro acrescentado da equação lida
   na sua própria morte — o espectro pós-morte é sempre habitado pelo ponto morto.
3. `ressurreicaoEscolha` (não-computável — o preço honesto da forma da existência) e ★
   `a_ressurreicao_fiel_existe` — G1 na forma da existência.
4. ★★ `o_g1_fecha_com_o_g0` — o G1 fechado pelo G0: a hipótese `hfiel` da montagem, provada.

## O mapa depois do G1

Provados: a arquitetura (i–iv) + o eco fiel por construção + G0 + G1 (existência). Restam nomeados: G2 (a
leitura divide — a transversalidade), V-vem (quando há luz, o eco vem), e o transporte T (o solver GF(2)
construtivo e polinomial + os atos na fita).

Recibo: `RESULTADO_ARessurreicao.json`; sha256
`d199d6a57aa33a19ddaf006dee2386a23b6b3e92702b1ca2e1343b028b7c51a9`; log `build\ARessurreicao.log`. Índice
da oficina atualizado (item 27).
