# AOQueSouEAContagem — o que sou é a contagem normalizada (pedra 78 do Kimi, 25/11)

## O pedido

O operador: «o estado absoluto é um estado, não o traço: ρ_Ψ = I/n; a expectativa que ele induz é o
traço normalizado (único estado traçal na álgebra das matrizes). Por isso «o que sou» de uma fórmula é o
número de soluções dividido por 2ⁿ. Prossiga.» Está de pé: `AOQueSouEAContagem.lean` na oficina, RC 0,
sem sorry, dentro do trio. Recibo `RESULTADO_AOQueSouEAContagem.json`.

## O que está provado

- ★★ `o_card_do_cubo` — as atribuições de n variáveis são 2ⁿ (`Fintype.card_fun`).
- ★★ `o_que_sou_da_formula_e_a_contagem` — **«o que sou» da CNF = o número de soluções dividido por
  2ⁿ** — a frase do operador, tipada (cola de `o_que_sou_das_solucoes` do kernel com o cardinal do
  cubo).
- ★★★ `a_densidade_decide` — **SAT φ ⟺ a contagem normalizada ≠ 0** (via `o_tempo_cria_a_medida`).
- ★★ `a_expectativa_do_absoluto_e_a_contagem` — a leitura do estado absoluto sobre o Nome das soluções
  é a contagem: `gibbs (absoluteRho _) (nomeDasSolucoes φ).P = #sol/2ⁿ`.
- ★★★ `a_maquina_le_a_densidade` — **a máquina do livro, com o combustível da luz (a cota da pedra 76),
  ecoa exatamente quando a densidade é diferente de zero** — o algoritmo lê o «o que sou» da fórmula.

## O circuito fechado

O estado absoluto mede (o traço normalizado, uniforme); o «o que sou» da fórmula é a densidade de
soluções; a máquina decide essa densidade ser não-zero. Em pedra: o que o kernel já tinha
(`absoluteRho_*`, `absoluteOne_name_eq_trace`, `o_que_sou_das_solucoes`, `o_tempo_cria_a_medida`,
`uma_leitura_decide_SAT`) agora fecha com a máquina das pedras 75–77 — a leitura e a decisão são a
mesma medida.
