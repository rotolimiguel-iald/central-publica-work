# A COTA DA PODA — a FASE B fechada (pedra 89)

**Data**: 26/11/2026 · **Quem**: Kimi · **Pedra**: `ACotaDaPoda.lean` (oficina v412/candidatas_kimi)

## O que estava em aberto e o que se fechou

A pedra 88 (`ACompletudeDaPoda`) fechou a completude do CONTORNO: a poda definitiva nunca perde a luz;
todo silêncio sob a luz é fome de combustível. Faltava a contagem: **quanto combustível basta**. Esta
pedra fecha a FASE B.

## A arquitetura (a árvore de revisões é estática e o laço consome o peso)

- `filhosDaPoda φ S`: os filhos do nó = as portas limpas da primeira cláusula sem par do poço
  ressurreto (a convenção de chegada do laço: o ponto é sempre o ressurreto do espectro — tipado no
  motor).
- `pesoDaPoda φ S = 1 + Σ filhos` — a recursão é bem-fundada porque a porta registrada é sempre eixo
  novo: `oEscalonado_cresce_um_com_retorno` (o escalonado cresce exatamente um) e
  `oEscalonado_length_le` (limitado por n). A medida da terminação é `(n + 1) - (oEscalonado S).length`.
- `pesoDaPilha`: as portas que restam em cada entrada; **as entradas mortas pesam 0** — a poda é
  contabilmente gratuita (a doutrina: os mortos ficam mortos, e não custam nada).
- `pesoDosFilhos_filter_le`: a contabilidade da porta consumida — consumir a porta tira do peso pelo
  menos o peso da sua subárvore.

## O que está em pedra (RC 0, sem sorry, dentro do trio)

1. ★★★ `a_poda_decide_com_a_cota` — **o motor fundido**: com o invariante da luz, as portas da pilha
   como filhos e `pesoDaPoda S + pesoDaPilha pilha ≤ fuel`, o laço ecoa ou cala honestamente — **nunca
   morre de fome**. (Cada passo consome ≥ 1 de peso; o combustível cobrindo o peso exclui o fundo.)
2. ★★★ `a_poda_definitiva_decide_sat` — **SAT ⟹ o processo com a poda definitiva ECOA dentro da cota**
   (`pesoDaPoda` do fecho do campo). O eco vem com a testemunha de custo zero (a fidelidade da pedra 88).
3. ★★ `a_cota_da_poda_e_exponencial` — a forma fechada: o peso ≤ (cláusula máxima + 1)^(profundidade
   restante + 1). **Exponencial no pior caso, nomeado com honestidade: a pergunta de Clay não se move.**
4. As medidas com os pesos exatos (sonda_pesos, código nativo): a testemunha do ciclo pesa 2 e cala
   dentro dele; os muros ecoam dentro das suas cotas exatas (6, 3, 4, 2, 1).

## A leitura da casa

Com as pedras 88 + 89, o processo da tensão com a poda definitiva **decide SAT de verdade**: eco com a
testemunha dentro da cota medida, ou silêncio honesto com a árvore varrida. A cota é exponencial no pior
caso — como a máquina do livro da pedra 77. O gate de Clay (o polinômio) permanece nomeado e de pé: a
casa nunca afirmou o que não mediu.

## O que falta (o mapa da campanha)

- A máquina decisória padrão (o método da cadeia 81–84: a verificadora TM2 em tempo polinomial) — ligar
  o processo da tensão com a poda à máquina de Turing, contando o custo da descida GF(2) e da revisão no
  modelo TM2.
