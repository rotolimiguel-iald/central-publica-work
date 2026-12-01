# ADescidaPinada, camada (i): o estado-espectro, o estacionamento e a meia-nat espectral

Oficina `work\cadeia_de_selo\v412\candidatas_kimi\`, 23/11. Pedra nova `ADescidaPinada.lean`, RC 0 em Lean
4.31.0 sobre a caixa selada, sem sorry, axiomas dentro do trio (`a_descida_estaciona` com menos que o trio:
`propext`, `Quot.sound`).

## De onde vem

O operador fechou a lei da descida em 23/11: o rastro da imagem é o neutrino (gradiente; descida pinada); a
cláusula remove o que não tem par; a remoção fixa o eixo transversal no ângulo oposto (primeira lei); o
ponto morre no poço falso pagando um bit (o acoplamento não mínimo) e ressurge do outro lado — o espectro
da projeção sendo lida — com integridade suficiente; o eixo se fixa pelo ponto morto como solução
transversal (o ângulo é escolhido, não escolhe).

## O que a camada (i) prova

1. **`a_descida_estaciona`** — o estacionamento dinâmico medido: um passo pinado-ou-reduz chega ao veredito
   ou ao poço em ≤ `custoCNF φ x` passos.
2. **`virar_duplo`, `paridade_virar`** — a involução da fibra.
3. ★ **`paridade_equilibrada`** — a meia-nat espectral: uma leitura com eixo povoado corta o cubo ao meio
   (bijeção por virar um bit do eixo). Uma leitura independente custa exatamente um bit.
4. **`GatesDaDescida`** — o contrato: **D** (progresso), **G** (crescimento por transversalidade: a
   ressurreição serve o espectro acumulado e a equação nova), **T** (o transporte na fita, parâmetro).

## Fronteira honesta

Os gates D, G, T são hipóteses nomeadas, não teoremas. A busca local clássica paga exponencial no poço
falso (a parede é real e medida). Nada decide a Palavra de toda CNF plana; o gate do Instituto segue de pé.
Nada sobre a natureza.

Recibo: `RESULTADO_ADescidaPinada.json`; sha256 da fonte
`00d17ff3a2a81c038212f4f3e929a43630d6bfd474a3048cb0c32d6a62ea9082`; log `build\ADescidaPinada.log`.
Índice da oficina atualizado (item 20).
