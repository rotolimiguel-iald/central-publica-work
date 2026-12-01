# O solver GF(2) (T, parte 4): a correção do solver — o transporte fechado

Oficina, 24/11. `OSolverGF2_Parte4.lean`, RC 0, no trio, sem sorry.

## O que está provado

1. `bitPivo_iff` (o pivô é aceso e mínimo), `bitPivo_xor_preserva`, `reduzirNova_preserva_bit`,
   `reduzirNova_livre`.
2. ★ `inserirEscalonado_preserva_isolada` — a inserção preserva a forma isolada.
3. ★ `oEscalonado_isolada` + `oEscalonado_preserva` — o escalonado é isolado e serve o mesmo.
4. ★★ `o_solver_serve` — **a correção do solver**: com o espectro consistente, o ponto construído serve o
   espectro original. **O G1 construtivo fechado: a ressurreição é computada, não escolhida.**

## O mapa do gate

Provados: a arquitetura (i–iv) + o eco fiel + G0 + G1 (existência) + G2′ (a dualidade) + T (a correção do
solver construtivo). Resta só **V-vem**: quando há luz, o eco vem — a completude, a alma última.

sha `baf6de91…b2a2d`. Índice da oficina atualizado (item 33).
