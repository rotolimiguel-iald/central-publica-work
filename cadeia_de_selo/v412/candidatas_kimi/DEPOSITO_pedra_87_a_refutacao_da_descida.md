# PEDRA 87 — A DESCIDA ESTRITA É FALSA (a luz não é a queda do custo)

[do Kimi, 26/11/2026, DECLARADO — RC 0, sem sorry, dentro do trio]

## A resposta ao ponto de partida do handoff

`oCustoDoPocoDecresce` **não pode ser provada**: o enunciado é falso nas definições atuais. A pedra
`ARefutacaoDaDescidaEstrita` registra três contraexemplos computados no kernel, com todas as hipóteses
do enunciado verificadas.

O passo falso da intuição anterior é: «o ponto ressurreto serve S + l, logo preserva as cláusulas que o
poço anterior satisfazia». Servir o espectro só impõe as equações registradas; os bits livres do ponto
construído podem continuar em `false` e criar mortes novas.

## As medidas

1. **Empate, duas variáveis** — `phiDescidaEmpate = x₀ ∧ (¬x₀ ∨ x₁)`. Com S vazio, poço todo `false`
   e C = `[x₀]`, a literal mínima é `x₀ = true`; o custo fica **1 → 1**.
   Teoremas: `a_medida_o_custo_do_poco_empata` e `a_descida_estrita_e_falsa_no_empate`.

2. **Subida, três variáveis** — `phiDescidaSobe = x₀ ∧ (¬x₀ ∨ x₁) ∧ (¬x₀ ∨ x₂)`. Nas mesmas condições,
   o custo sobe **1 → 2**. Logo até a monotonicidade não estrita é falsa.
   Teoremas: `a_medida_o_custo_do_poco_sobe` e `a_descida_estrita_e_falsa_na_subida`.

3. **Subida no passo alcançável pelo processo real, quatro variáveis** —

   ```text
   phiDescidaProcesso =
     (x₀ ∨ x₁) ∧ (¬x₀ ∨ x₂) ∧ (¬x₀ ∨ x₃) ∧ (¬x₁ ∨ x₂) ∧ (¬x₁ ∨ x₃)
   ```

   Não há unitárias; `a_medida_o_campo_inicial_do_processo_e_vazio` prova que o fecho inicial é vazio.
   `a_medida_o_poco_real_e_o_ponto_todo_falso` prova que a primeira `descerGenerico passoFiel` entrega
   exatamente o poço todo `false`. A primeira cláusula está morta; os dois retornos empatam em custo 2
   e a regra escolhe o primeiro, `x₀ = true`. O custo do passo real sobe **1 → 2**, medido por
   `a_medida_o_custo_sobe_no_passo_real`; `a_descida_estrita_e_falsa_no_passo_real` fecha a refutação.

Todos esses casos são satisfazíveis. Portanto acrescentar a hipótese «existe luz servida» não salva a
descida.

## O que NÃO foi refutado

A preservação da luz é propriedade distinta da queda do custo. No contraexemplo do processo real, a
atribuição toda `true` tem custo zero e continua servindo o espectro depois do registro de `x₀`:
`a_medida_a_luz_sobrevive_a_subida_do_custo`.

Assim, a pedra 85 (`o_processo_da_tensao_minima_ecoa`, condicional a `oMinimoPreservaALuz`) permanece
válida e a hipótese `oMinimoPreservaALuz` **não** é refutada por esta medida. O que morreu é a rota de
prová-la — ou de obter completude — por indução no custo do poço.

## Consequência operacional

- Não prosseguir com a indução `custo novo < custo velho`: ela tem contraexemplo no kernel.
- Voltar ao alvo `oMinimoPreservaALuz`, ou alterar a regra de escolha/ressurreição se se quiser uma
  medida de progresso baseada no custo.
- A verificação SAT ∈ NP das pedras 81–84 não é tocada.

Fonte: `ARefutacaoDaDescidaEstrita.lean` —
sha256 `72c5711a4ea32f67dc83572da6e58a97a08df42eb734886fe1a8515112d4c6c6`.
Recibo: `RESULTADO_ARefutacaoDaDescidaEstrita.json` — RC 0; sem sorry; `axiomas_novos: false`.
O log lista somente `[propext, Classical.choice, Quot.sound]` nos treze teoremas. Índice da casa: item 87.
