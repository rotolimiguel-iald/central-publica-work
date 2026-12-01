# AVerificadoraTM2 — a máquina da casa na língua padrão (pedra 79 do Kimi, 25/11)

## O pedido

A ponte ao TM2 (a nota da gerência de 19/11): com a codificação concreta, injetiva e de comprimento
polinomial fechada (pedra `APonteAoTM2` revisada), construir a máquina padrão que verifica o
certificado. Está de pé: `AVerificadoraTM2.lean` na oficina, RC 0, sem sorry, dentro do trio.

## O que está construído e provado

**A máquina** (`aVerificadora : Turing.FinTM2`, do Mathlib): seis pilhas (entrada, saída, fórmula,
testemunha, contagem, restauração), doze fases, o estado interno finito (a fase, a falha da cláusula, a
polaridade do marcador, o último símbolo lido, o bit lido). O programa: copia a entrada invertendo (os
bits da testemunha ficam na frente), colhe a testemunha, e percorre a fórmula invertida — cada literal
vem como ticks-then-marcador na ordem invertida: conta os ticks na pilha de contagem, lê o marcador,
procura o bit na testemunha (deslocando e restaurando), compara; a cláusula sem acerto é a falha; a
fórmula servida é o veredito.

**Provado:**

- ★★ `aAuxDaVerificadora` — o auxiliar de alfabetos montado (`Turing.TM2ComputableAux Simbolo Bool`):
  as pilhas de entrada e saída têm os alfabetos da especificação da gerência.
- ★★ `a_medida_a_verificadora_decide` — **a medida: cinco casos decididos por execução** (`decide` no
  corredor): φ₂ trivial nos dois sentidos, o literal unitário nos dois, e a phiCE com a luz (`[true]`)
  e com a não-luz (`[false]`) — os vereditos da máquina batem com a verificação da casa
  (`verificaNaFita`).

## O que falta (nomeado, com a forma)

1. **A correção geral** (`a_maquina_verifica`): para toda fórmula e testemunha, a máquina para com o
   veredito — o invariante por fase, na mesma disciplina da pedra 77 (a manutenção por passo).
2. **A cota polinomial do tempo**: a contabilidade por fase (cópia ≤ L; por literal ≤ 4n+2; saltos ≤
   L) dá O(L·n) ⊆ O(L²) — a energia do passo, na forma da pedra 76.

Com as duas, o habitante de `ObjetivoTM2Polinomial` (a especificação fixa da gerência): SAT em NP na
língua clássica, ligado à máquina da casa.
