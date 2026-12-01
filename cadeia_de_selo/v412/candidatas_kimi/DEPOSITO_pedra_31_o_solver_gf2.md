# O solver GF(2) (o transporte T, parte 1): a eliminação sobre o cubo

Oficina `work\cadeia_de_selo\v412\candidatas_kimi\`, 23/11. Pedra nova `OSolverGF2.lean`, RC 0 em Lean
4.31.0 sobre a caixa selada, sem sorry, dentro do trio.

## O que está provado

1. `paridade2_symm` + ★ `paridade2_mask_xor` — a paridade é simétrica e aditiva também na máscara: o xor de
   máscaras soma as paridades — a correção de cada passo da redução.
2. `bitPivo`, `bitPivo_spec`, `bitPivo_none_spec` — o bit de pivô e as especificações.
3. A eliminação Gauss–Jordan sobre o cubo: `reduzirNova`, `inserirEscalonado`, `oEscalonado` — e a leitura
   direta: `pontoConstruido`, `ressurreicaoConstrutiva` (o ponto COMPUTADO, substituindo a escolha
   clássica).

## O que falta (a parte 2)

A cadeia de preservação (cada redução preserva o servir, nas duas direções — o passo é
`paridade2_mask_xor`, provado) e o teorema da forma isolada (o ponto construído serve o escalonado; o
escalonado preserva o espectro). Nomeada, não admitida.

Recibo: `RESULTADO_OSolverGF2.json`; sha256
`0952d65bc5e19676c9acb88fc45ac343105aede280a0cbcaef5bf927a61dd7bb`; log `build\OSolverGF2.log`. Índice da
oficina atualizado (item 31).
