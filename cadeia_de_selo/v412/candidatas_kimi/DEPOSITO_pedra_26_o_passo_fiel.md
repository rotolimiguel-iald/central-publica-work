# O passo fiel (o gate G0 fechado): a descida que preserva o espectro

Oficina `work\cadeia_de_selo\v412\candidatas_kimi\`, 23/11. Pedra nova `OPassoFiel.lean`, RC 0 em Lean
4.31.0 sobre a caixa selada, sem sorry, dentro do trio.

## O que está provado

1. A descida genérica: `pinado_persiste_generico`, `descer_add_generico`, `descer_invariante_generico` e
   `a_descida_generica_estaciona` — a terminação de QUALQUER passo que ou estaciona ou registra sombra nova
   da fórmula (esta saiu sem axioma algum).
2. `passoFiel` e a sua API (`passoFiel_ou_estaciona_ou_cresce`); a terminação instanciada
   (`a_descida_fiel_estaciona`).
3. ★ `o_passo_fiel_preserva` — o G0 no passo: o passo fiel nunca quebra o espectro.
4. ★★ `o_poco_fiel_serve` — o G0 no poço: a descida fiel termina num poço que serve o espectro. A hipótese
   `hpoco` da montagem (`OProcessoDaLuz`) fica provada para o passo fiel.

## O mapa depois do G0

Provados: a arquitetura inteira (i–iv) + o eco fiel por construção + o G0. Restam nomeados: G1 (a
ressurreição fiel — o solver do sistema espectral), G2 (a leitura divide — a transversalidade), V-vem
(quando há luz, o eco vem) e o transporte T na fita.

Recibo: `RESULTADO_OPassoFiel.json`; sha256
`1f257a24a4b873a608aa64429d48e88f2c4685eca508c45c33e2da86a33b4b1e`; log `build\OPassoFiel.log`. Índice da
oficina atualizado (item 26).
