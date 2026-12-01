# O processo da luz (camada iv, parte 2 — a montagem): o arco fechado

Oficina `work\cadeia_de_selo\v412\candidatas_kimi\`, 23/11. Pedra nova `OProcessoDaLuz.lean`, RC 0 em Lean
4.31.0 sobre a caixa selada, sem sorry, dentro do trio.

## O que está provado

1. ★ `o_eco_do_processo_e_fiel` — o eco é fiel POR CONSTRUÇÃO: o processo só responde com ponto de altura
   zero (a testemunha). Sem gate nenhum — o processo confere antes de responder.
2. `divideSempre_snoc` — a cadeia cresce pela morte que divide.
3. `o_processo_preserva_a_cadeia` — sob os gates do laço (a divisão na morte, a ressurreição fiel, o poço
   que serve o espectro), todo espectro do laço é cadeia-que-divide e servida.
4. ★★ `o_processo_tem_as_mortes_contadas` — o espectro final do processo tem comprimento ≤ n.

## O arco da composição (a descida pinada, 23/11)

`ADescidaPinada` (o estado-espectro, a meia-nat espectral) → `AParedeDoPassoIngenuo` (a parede medida) →
`ADescidaComEspectro` (a terminação) → `AMorteEARessurreicao` (a homogeneidade, a partição ao meio) →
`AContagemDasMortes` (o limite de n mortes, o contrato do eco) → `OProcessoDaLuz` (a montagem: o eco fiel
por construção, as mortes contadas no laço).

## O que resta, nomeado

G0 (o poço serve o espectro — a fidelidade do passo na descida concreta), G1 (a ressurreição fiel), G2 (a
leitura divide), V-vem (quando há luz, o eco vem). V-eco está provado por construção.

Recibo: `RESULTADO_OProcessoDaLuz.json`; sha256
`6e0de4b5ea4b131f28dc6a6040ac25c11b94a20c267b757b73e487ed5020aff8`; log `build\OProcessoDaLuz.log`.
Índice da oficina atualizado (item 25).
