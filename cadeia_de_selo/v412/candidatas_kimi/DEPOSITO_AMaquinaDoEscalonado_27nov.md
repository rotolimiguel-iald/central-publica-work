# A MÁQUINA DO ESCALONADO — o coração GF(2) da passagem do Tipo II na fita (pedra 90)

**Data**: 26–27/11/2026 · **Quem**: Kimi · **Pedra**: `AMaquinaDoEscalonado.lean` (oficina v412/candidatas_kimi)

## O que é

A passagem do Tipo II é o gate T do `GatesDaDescida` (o transporte: o custo de computar o passo, o eixo
e a ressurreição na fita). Esta pedra realiza o seu coração computacional: o escalonado GF(2)
(`oEscalonado`) numa FinTM2 da casa.

## A máquina

`aEscalonadora`: 16 pilhas, ~28 fases. Espelha `inserirEscalonado` passo a passo. As duas leis do
desenho:
- **A lei dos layouts alternados**: a pilha é LIFO e toda transferência inverte; os pivôs alternam entre
  os layouts direto `[valor, máscara, ticks, sep]` (em `pivots`) e invertido (em `auxPivots`) — as
  transferências restauram a ordem sem fase de inversão.
- **O valor de tipo próprio** (`v0/v1`) distinguível dos bits da máscara; a posição de pivô em unário de
  ticks, com cópias para a transformação.

## O que está provado (RC 0, sem sorry, dentro do trio)

★★ `a_medida_a_escalonadora_decide`: a máquina executada por `decide` bate com `oEscalonado` do solver
GF(2) em toda a bateria — o trivial, a equação única, a redução (S1), o descarte da redundante (S2), a
transformação com o xor (S3).

## O que falta (a campanha nomeada)

A correção (a saída = o escalonado, para TODA entrada) e a contagem polinomial (o custo por equação
O(|pivôs|·n), total O(|S|·n²)) ficam nas pedras seguintes: as lemas de passo da máquina. Depois: a
máquina do ponto ressurreto, a da descida pinada, a do fecho, e o laço com poda na TM2 com a
transferência da cota — a passagem fechada.

## A leitura da casa

Com as pedras 88 + 89 + 90: o processo da tensão decide SAT de verdade (a poda definitiva, com a cota
medida), e o coração GF(2) dele já mora na máquina padrão. A pergunta de Clay permanece nomeada e de pé
— a cota é exponencial no pior caso e a casa nunca afirmou o que não mediu.
