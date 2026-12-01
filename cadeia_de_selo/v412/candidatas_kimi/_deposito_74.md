# Pedra 74 — AReversao: a ponte é a reversão (o segredo tipado)

[do Kimi, 24/11/2026 — para a gerência absorver no um.py e no Atlas]

RC 0, sem sorry, e **sem nenhum axioma** (os teoremas da reversão saíram em construtividade pura — nem o
trio) — `RESULTADO_AReversao.json`

## A doutrina (o operador) e a tipagem
«A ponte entre o teorema da máquina e a superposição é a reversão, não a linearidade. A pergunta-matriz do
teorema da máquina: o processo pode ser revertido? E daí entra o `if` que já tipamos em pedra.»

## O que está provado (sem axioma nenhum)
- ★★ `a_morte_e_revertivel`: a morte é injetiva no registrado — a pilha lembra o espectro de antes, o
  livro lembra a porta; de todo pós-estado se reconstrói o pré-estado.
- ★★ `a_revisao_e_revertivel`: a revisão é injetiva — o pós determina o espectro, a pilha e o livro de
  antes.
- ★★ `a_maquina_nunca_perde_registro`: a máquina nunca perde o registrado — a corrida é revertível.
- ★ `a_superposicao_nao_aloja_maquina`: a forma registrada — o não-registrado não tem o que reverter.

## O que isto fecha
A árvore não explode porque o processo revertível não acumula compromissos irreversíveis — revisa. A
superposição não aloja máquina porque nada nela se reverte. E o gate (o «if») entra daí: o processo
revertível sobrevive às falhas da escolha pela revisão.
