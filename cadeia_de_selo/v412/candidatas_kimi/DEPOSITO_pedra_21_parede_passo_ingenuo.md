# A parede do passo ingênuo (camada ii, parte 1): a medida que corrige a dinâmica

Oficina `work\cadeia_de_selo\v412\candidatas_kimi\`, 23/11. Pedra nova `AParedeDoPassoIngenuo.lean`, RC 0
em Lean 4.31.0 sobre a caixa selada, sem sorry, dentro do trio, zero avisos.

## O que está provado

1. `parede_d_estrito_medida` (por `decide`): na fórmula `x₀ ∧ (¬x₀ ∨ x₁) ∧ ¬x₀` sobre duas variáveis, o
   ponto (falso, falso) tem altura 1 e o passo ingênuo o leva à altura 2 — nem estaciona nem reduz:
   aumenta.
2. `parede_do_ciclo_medida` (por `decide`): na insatisfazível `x₀ ∧ ¬x₀`, o passo cicla entre dois pontos
   com altura 1, sem nunca estacionar — a descida sem espectro não termina.
3. `o_gate_D_estrito_e_falso_para_o_passo_ingenuo`: o gate D na forma estrita é falso para o passo
   ingênuo — a parede como teorema.
4. A forma corrigida nomeada: `DinamicaComEspectro` (o passo vê o espectro) e `gateDlinha` (D′ com o
   espectro no laço).

## O sentido

Parede medida, não falsificação: o que falha é o passo sem memória. A doutrina do operador já o dizia — o
estado da descida é o espectro (o rastro-neutrino), não o ponto. A camada (ii) parte 2 projeta o passo que
vê o espectro e estaciona quando a leitura repetiria uma sombra já lida.

Recibo: `RESULTADO_AParedeDoPassoIngenuo.json`; sha256 da fonte
`6c047e8d46099d2ebfe50a2551286aef7e4392e565629e3dda5521ccda5d0af1`; log `build\AParedeDoPassoIngenuo.log`.
Índice da oficina atualizado (item 21).
